import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
def brief(): return (ROOT / "briefs/hw3-isso.tex").read_text()


def test_each_count_appears():
    counts = json.loads((ROOT / "briefs/scan/counts.json").read_text())
    text = brief()
    for name, n in counts.items():
        # Anchor each count to its row of the targets table.
        assert re.search(rf"{name}\.toml.*&\s*{n}\s*\\\\", text), name
    assert re.search(rf"^Total &.*&\s*{sum(counts.values())}\s*\\\\", text, re.M), "total"

def test_dates():
    text = brief()
    assert "December 2, 2026" in text
    assert "December 18, 2026" in text
    lines = [l for l in text.splitlines() if "December 21" in l]
    assert len(lines) == 1 and lines[0].lstrip().startswith("Late days &"), lines

def test_no_class_only_names():
    low = brief().lower()
    for word in ("bandit", "cldk", "owasp", "codeact", "remediation", "touches_flagged_line",
                 "clean_rescan", "expectedresults", "openshell sandbox exec"):
        assert word not in low, word

def test_open_comments():
    found = {f.strip().split(".")[0].strip().lower() for f in re.findall(r"%\s*OPEN:\s*(.+)", brief())}
    assert found == {"feasibility task 2", "feasibility task 5", "feasibility task 8"}

def test_isso_contracts_named():
    text = brief()
    for s in ("current_item_only", "grounded", "/work/runs/", "dev.worksheet.json", "PostgresSaver",
              "restore_packets", "no_progress_limit", "ledger.schema.json"):
        assert s in text, s

def test_mustbox_defined():
    assert r"\newtcolorbox{mustbox}" in brief()

def test_review_fixes():
    text = " ".join(brief().split())
    assert "/inputs/manifest.json" in text and "allowed:" in text
    assert "per-binary network rule" in text
    assert r"\code{set_alert} and \code{restore_packets} again" in text
    assert "The runtime accepts" in text
    for gone in ("the results, and the packets reconcile", "rest on the MCP server alone",
                 "Only the agent that you build writes"):
        assert gone not in text, gone

def test_examples_readme_names_runtime():
    notes = (ROOT / "examples/README.md").read_text()
    assert "The runtime accepts" in notes and "The server accepts" not in notes

def test_query_set_section_wording():
    text = brief()
    assert r"\section{The three query sets}" in text
    assert r"\lstinputlisting{scan/dev.toml}" in text
    assert "only selects the query set" in text
    assert r"\$25" not in text

def test_no_hashes():
    low = brief().lower()
    assert "sha-256" not in low and "f186563d6a1e70" not in low
    notes = (ROOT / "examples/README.md").read_text().lower()
    assert "hash" not in notes
