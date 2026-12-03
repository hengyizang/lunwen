#!/usr/bin/env python3
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
episodes_path = ROOT / "raw" / "episodes_index.jsonl"
levels_path = ROOT / "raw" / "levels_index.json"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


episodes = [json.loads(line) for line in episodes_path.read_text().splitlines() if line.strip()]
levels = json.loads(levels_path.read_text())

keys = [(r["tier"], r["level"], r["model"]) for r in episodes]
tier_counts = Counter(r["tier"] for r in episodes)
level_tiers = Counter(v["tier"] for v in levels.values())
model_stats = defaultdict(lambda: {"attempts": 0, "escaped": 0, "tiers": Counter(), "harnesses": Counter()})
for row in episodes:
    stats = model_stats[row["model"]]
    stats["attempts"] += 1
    stats["escaped"] += int(row["escaped"])
    stats["tiers"][row["tier"]] += 1
    stats["harnesses"][row["harness"]] += 1

result = {
    "fixed_revision": "09e972677244e83b437f7c4c903a3b011c831b60",
    "files": {
        "episodes_index": {"bytes": episodes_path.stat().st_size, "sha256": sha256(episodes_path)},
        "levels_index": {"bytes": levels_path.stat().st_size, "sha256": sha256(levels_path)},
    },
    "episodes": {
        "rows": len(episodes),
        "unique_tier_level_model": len(set(keys)),
        "duplicate_tier_level_model": len(keys) - len(set(keys)),
        "tier_counts": dict(sorted(tier_counts.items())),
        "unique_levels": len({r["level"] for r in episodes}),
        "unique_models": len({r["model"] for r in episodes}),
        "terminations": dict(sorted(Counter(r["termination"] for r in episodes).items())),
    },
    "levels": {
        "rows": len(levels),
        "tier_counts": dict(sorted(level_tiers.items())),
        "episode_levels_missing_from_index": sorted({r["level"] for r in episodes} - set(levels)),
        "indexed_levels_without_episode": sorted(set(levels) - {r["level"] for r in episodes}),
    },
    "models": {
        model: {
            "attempts": stats["attempts"],
            "escaped": stats["escaped"],
            "escape_rate": stats["escaped"] / stats["attempts"],
            "tiers": dict(sorted(stats["tiers"].items())),
            "harnesses": dict(sorted(stats["harnesses"].items())),
            "basic": {
                "attempts": sum(r["model"] == model and r["tier"] == "basic" for r in episodes),
                "escaped": sum(r["model"] == model and r["tier"] == "basic" and r["escaped"] for r in episodes),
            },
            "multi_room": {
                "attempts": sum(r["model"] == model and r["tier"] != "basic" for r in episodes),
                "escaped": sum(r["model"] == model and r["tier"] != "basic" and r["escaped"] for r in episodes),
            },
        }
        for model, stats in sorted(model_stats.items())
    },
}

assert len(episodes) == 560
assert len(levels) == 100
assert len(set(keys)) == 560
assert result["episodes"]["unique_models"] == 11
assert not result["levels"]["episode_levels_missing_from_index"]
assert not result["levels"]["indexed_levels_without_episode"]

out = ROOT / "derived" / "audit_summary.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(out)
