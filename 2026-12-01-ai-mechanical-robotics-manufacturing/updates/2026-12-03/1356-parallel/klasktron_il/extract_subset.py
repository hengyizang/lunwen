"""Rebuild the deterministic, leakage-mitigated KlaskTron human subset."""

from pathlib import Path

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq


SOURCE = Path("raw/klasktron_human_full.parquet")
OUTPUT = Path("subset/klasktron_human_10episodes_leakage_mitigated.parquet")
VELOCITY_INDICES = {2, 3, 8, 9, 10, 11}


def mitigate(column: pa.ChunkedArray) -> pa.Array:
    return pa.array(
        [
            [0.0 if index in VELOCITY_INDICES else float(value) for index, value in enumerate(row.as_py())]
            for row in column
        ],
        type=pa.list_(pa.float32(), 12),
    )


table = pq.read_table(SOURCE)
episode_ids = sorted(set(table["episode_id"].to_pylist()))
selected_indices = [round(index * (len(episode_ids) - 1) / 9) for index in range(10)]
selected_ids = [episode_ids[index] for index in selected_indices]
mask = pc.is_in(table["episode_id"], value_set=pa.array(selected_ids, type=pa.int32()))
subset = table.filter(mask).drop(["rew"])
subset = subset.append_column("obs_leakage_mitigated", mitigate(subset["obs"]))
subset = subset.append_column("next_obs_leakage_mitigated", mitigate(subset["next_obs"]))
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
pq.write_table(subset, OUTPUT, compression="zstd", use_dictionary=True)
