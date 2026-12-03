import json, pathlib, tomllib
ROOT = pathlib.Path(__file__).resolve().parents[1]
SETS = ("dev", "heldout-a", "heldout-b")


def test_counts_match_candidates():
    counts = json.loads((ROOT / "briefs/scan/counts.json").read_text())
    assert counts == {"dev": 30, "heldout-a": 24, "heldout-b": 24}
    for name, n in counts.items():
        rows = json.loads((ROOT / f"examples/candidates.{name}.example.json").read_text())
        assert len(rows) == n, name
        assert all(r["alert_id"] == f'{r["query_id"]}::{r["chunk_id"]}' for r in rows), name
        ids = [r["alert_id"] for r in rows]
        assert len(ids) == len(set(ids)), name

def test_scan_blocks():
    for name in SETS:
        scan = tomllib.loads((ROOT / f"briefs/scan/{name}.toml").read_text())["scan"]
        assert scan == {"corpus_version": "f186563d6a1e", "k": 3, "query_set": name}
