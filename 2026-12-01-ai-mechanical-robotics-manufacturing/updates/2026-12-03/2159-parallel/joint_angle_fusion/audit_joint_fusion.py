from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parent
META = ROOT / "raw" / "metadata"

participants = pd.read_csv(META / "participants.csv")
recordings = pd.read_csv(META / "recordings.csv")
repetitions = pd.read_csv(META / "repetitions.csv")
signals = sorted((ROOT / "raw" / "representative" / "S01").glob("*.csv"))
methods = pd.read_csv(ROOT / "derived" / "methods_summary.csv")
stress = pd.read_csv(ROOT / "derived" / "stress_summary.csv")

assert len(participants) == 30
assert len(recordings) == 180
assert recordings["code"].nunique() == 30
assert recordings["class"].value_counts().to_dict() == {"valid": 162, "suspect": 16, "unusable": 2}
assert len(repetitions) == 754
assert len(signals) == 6
assert sum(len(pd.read_csv(p)) for p in signals) == 24607

def values(table, method, field):
    order = ["Knee", "Shoulder", "Elbow"]
    rows = table[table.method.eq(method)].set_index("joint")
    return [float(rows.loc[j, field]) for j in order]

summary = {
    "participants": 30,
    "recordings": 180,
    "valid_suspect_unusable": [162, 16, 2],
    "repetitions": 754,
    "representative_signal_rows": 24607,
    "fusion_rmse_deg": values(methods, "fusion + phase correction", "rmse_med"),
    "stress_fusion_rom_ratio": values(stress, "fusion + phase correction", "rom_ratio"),
    "stress_gradient_boosting_rom_ratio": values(stress, "gradient boosting fusion", "rom_ratio"),
    "stress_neural_network_rom_ratio": values(stress, "neural network fusion (1 s window)", "rom_ratio"),
}
print(json.dumps(summary, indent=2))
