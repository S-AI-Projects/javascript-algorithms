#!/usr/bin/env python3
"""Run the R51-T030 Hill cipher regression and mutation checks."""

import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "src/algorithms/cryptography/hill-cipher/hillCipher.js"
TEST = "src/algorithms/cryptography/hill-cipher/_test_/hillCipher.test.js"
RESULTS = ROOT / "work/R51-T030/results.json"
MUTATION_ASSERTION = "maps each key character to the expected matrix cell"


def run(command, label, expected_exit=0):
    completed = subprocess.run(
        command, cwd=ROOT, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=False,
    )
    record = {
        "label": label, "command": command, "exit_code": completed.returncode,
        "expected_exit_code": expected_exit,
        "passed": completed.returncode == expected_exit,
        "output": completed.stdout,
    }
    print(f"\n===== {label}: exit {completed.returncode} (expected {expected_exit}) =====")
    print(completed.stdout)
    return record


def version(command):
    completed = subprocess.run(
        command, cwd=ROOT, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=False,
    )
    return completed.stdout.strip()


def finish(records, versions):
    result = {
        "task": "R51-T030",
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "versions": versions,
        "checks": records,
        "passed": all(record.get("passed", False) for record in records),
    }
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"\nEvidence written to {RESULTS.relative_to(ROOT)}")
    return 0 if result["passed"] else 1


def main():
    records = []
    versions = {
        "python": sys.version,
        "node": version(["node", "--version"]),
        "npm": version(["npm", "--version"]),
    }

    records.append(run(["npm", "ci"], "install dependencies"))
    if not records[-1]["passed"]:
        return finish(records, versions)

    records.append(run(["npm", "run", "lint"], "lint"))
    records.append(run(
        ["npm", "test", "--", "--runInBand", "--runTestsByPath", TEST],
        "focused Hill cipher tests",
    ))

    original = SOURCE.read_text(encoding="utf-8")
    needle = "keyStringIndex += 1;"
    mutant = "keyStringIndex += 2;"
    if original.count(needle) != 1:
        records.append({
            "label": "mutation setup", "passed": False,
            "output": f"Expected exactly one occurrence of {needle!r}",
        })
        return finish(records, versions)

    try:
        SOURCE.write_text(original.replace(needle, mutant), encoding="utf-8")
        mutation_record = run(
            [
                "npm", "test", "--", "--runInBand", "--runTestsByPath", TEST,
                "-t", MUTATION_ASSERTION,
            ],
            "mutant must fail the protected assertion",
            expected_exit=1,
        )
        mutation_record["expected_failing_assertion"] = MUTATION_ASSERTION
        mutation_record["mutant"] = "keyStringIndex += 2;"
        mutation_record["semantic_reason"] = (
            "The callback skips every other key character, so matrix cells no "
            "longer match the row-major character mapping."
        )
        mutation_record["passed"] = (\n            mutation_record["passed"]\n            and MUTATION_ASSERTION in mutation_record["output"]\n        )\n        records.append(mutation_record)\n    finally:
        SOURCE.write_text(original, encoding="utf-8")

    records.append(run(
        ["npm", "test", "--", "--runInBand"],
        "full Jest suite",
    ))
    return finish(records, versions)


if __name__ == "__main__":
    raise SystemExit(main())
