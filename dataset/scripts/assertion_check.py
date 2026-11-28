"""Audit programmatic assertion and validation checkpoints across dataset.json.

Reads scenarios from `dataset/dataset.json`, counts requirement condition fields,
test assertions/tolerances, and signal range bounds, computes
`total_programmatic_assertions`, and saves tabular and JSON reports under
`dataset/result/`.
"""

import json
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATASET_DIR = SCRIPT_DIR.parent if SCRIPT_DIR.name == "scripts" else Path("dataset")
INPUT_PATH = DATASET_DIR / "dataset.json"
OUTPUT_DIR = DATASET_DIR / "result"

raw = json.loads(INPUT_PATH.read_text(encoding="utf-8"))
scenarios = raw if isinstance(raw, list) else raw.get("scenarios", [])

counts = {
    "scenarios": len(scenarios),
    "decomposition_targets": 0,
    "formal_requirements": 0,
    "req_condition_fields": 0,      # preconditions, trigger, postconditions, ftti, asil
    "verification_test_cases": 0,
    "test_assertion_entries": 0,    # expected_assertions + tolerance keys
    "signal_range_checks": 0,       # input + output signals with valid_range
}

for sc in scenarios:
    inp = sc.get("input_context", {}) or {}
    iface = inp.get("interface_signals", {}) or {}
    for s in (iface.get("input_signals", []) or []) + (iface.get("output_signals", []) or []):
        if "valid_range" in s:
            counts["signal_range_checks"] += 1

    gt = sc.get("ground_truth", {}) or {}
    counts["decomposition_targets"] += len(gt.get("decomposition_targets", []) or [])

    for req in gt.get("formal_requirements", []) or []:
        counts["formal_requirements"] += 1
        for k in ("preconditions", "trigger", "postconditions", "timing_ftti_ms", "asil_rating"):
            if req.get(k) not in (None, "", []):
                counts["req_condition_fields"] += 1

    for tc in gt.get("verification_test_cases", []) or []:
        counts["verification_test_cases"] += 1
        if tc.get("expected_assertions") not in (None, "", []):
            counts["test_assertion_entries"] += 1
        tol = tc.get("tolerances")
        if isinstance(tol, dict):
            counts["test_assertion_entries"] += len(tol)

counts["total_programmatic_assertions"] = (
    counts["req_condition_fields"]
    + counts["test_assertion_entries"]
    + counts["signal_range_checks"]
)

rows = [[k, str(v)] for k, v in counts.items()]
w0 = max(len("Metric"), *(len(r[0]) for r in rows))
w1 = max(len("Count"), *(len(r[1]) for r in rows))
sep = f"+-{'-' * w0}-+-{'-' * w1}-+"

table_lines = [
    "=== Programmatic Assertion Checkpoints Summary ===",
    sep,
    f"| {'Metric':<{w0}} | {'Count':<{w1}} |",
    sep,
    *(f"| {r[0]:<{w0}} | {r[1]:<{w1}} |" for r in rows[:-1]),
    sep,
    f"| {rows[-1][0]:<{w0}} | {rows[-1][1]:<{w1}} |",
    sep,
]
report_text = "\n".join(table_lines)
print(report_text)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
txt_out = OUTPUT_DIR / "assertion_checkpoints.txt"
json_out = OUTPUT_DIR / "assertion_checkpoints.json"

txt_out.write_text(report_text + "\n", encoding="utf-8")
json_out.write_text(json.dumps(counts, indent=2) + "\n", encoding="utf-8")

print(f"\nSaved text summary to: {txt_out}")
print(f"Saved JSON summary to: {json_out}")