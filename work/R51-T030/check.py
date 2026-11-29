#!/usr/bin/env python3
"""Run the R51-T030 Hill cipher regression and mutation checks."""

import json
import platform
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "src/algorithms/cryptography/hill-cipher/hillCipher.js"
TEST = "src/algorithms/cryptography/hill-cipher/_test_/hillCipher.test.js"
RESULTS = ROOT / "work/R51-T030/results.json"
TEST_NAME = "maps key characters to matrix cells in row-major order"
ORIGINAL_LINE = "keyStringIndex += 1;"
MUTANT_LINE = "keyStringIndex += 2;"
records = []


def run(label, command, expected_success=True):
    completed = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    record = {
        "label": label,
        "command": " ".join(command),
        "exit_code": completed.returncode,
        "expected_success": expected_success,
        "passed": (completed.returncode == 0) == expected_success,
        "output": completed.stdout,
    }
    records.append(record)
    print(f"\n===== {label}: exit {completed.returncode} =====")
    print(completed.stdout)
    return completed


def version(command):
    try:
        result = subprocess.run(
            command, cwd=ROOT, text=True, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, check=False,
        )
        return result.stdout.strip()
    except OSError as error:
        return str(error)


def save(status):
    full_output = next(
        (item["output"] for item in records if item["label"] == "full Jest suite"),
        "",
    )
    summary = re.findall(r"Tests:\s+([^\n]+)", full_output)
    data = {
        "task": "R51-T030",
        "status": status,
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "runtime": {
            "python": sys.version,
            "platform": platform.platform(),
            "node": version(["node", "--version"]),
            "npm": version(["npm", "--version"]),
        },
        "fixture_expectations": [
            {
                "key": "BCDE", "message": "AB", "expected_ciphertext": "CE",
                "calculation": "[[1, 2], [3, 4]] × [0, 1] = [2, 4]",
            },
            {
                "key": "D", "message": "C", "expected_ciphertext": "G",
                "calculation": "[[3]] × [2] = [6] (mod 26)",
            },
            {
                "key": "AABC", "message": "AB", "expected_ciphertext": "AC",
                "calculation": "[[0, 0], [1, 2]] × [0, 1] = [0, 2]",
            },
            {
                "key": "ABC", "message": "AB",
                "expected": "non-square key length error",
                "calculation": "The key string API accepts square matrices only.",
            },
        ],
        "full_suite_test_summary": summary,
        "commands": records,
    }
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Evidence written to {RESULTS.relative_to(ROOT)}")


def main():
    if not run("install", ["npm", "ci"]).returncode == 0:
        save("failed")
        return 1

    if not run("lint", ["npm", "run", "lint"]).returncode == 0:
        save("failed")
        return 1

    focused = [
        "npm", "test", "--", "--runInBand", "--runTestsByPath", TEST,
    ]
    if not run("original-focused-tests", focused).returncode == 0:
        save("failed")
        return 1

    original = SOURCE.read_text(encoding="utf-8")
    if original.count(ORIGINAL_LINE) != 1:
        records.append({
            "label": "mutation setup",
            "passed": False,
            "output": f"Expected exactly one occurrence of {ORIGINAL_LINE!r}.",
        })
        save("failed")
        return 1

    try:
        SOURCE.write_text(
            original.replace(ORIGINAL_LINE, MUTANT_LINE, 1),
            encoding="utf-8",
        )
        mutant = run(
            "mutant-targeted-test",
            focused + ["-t", TEST_NAME],
            expected_success=False,
        )
        mutant_output = mutant.stdout
        mutant_record = records[-1]
        mutant_record["expected_failing_test"] = TEST_NAME
        mutant_record["mutant_change"] = f"{ORIGINAL_LINE} -> {MUTANT_LINE}"
        mutant_record["semantic_reason"] = (
            "The mutant skips every other key character, breaking the "
            "row-major mapping."
        )
        mutant_record["passed"] = (
            mutant.returncode != 0
            and TEST_NAME in mutant_output
            and "Expected:" in mutant_output
        )
        if not mutant_record["passed"]:
            save("failed")
            return 1
    finally:
        SOURCE.write_text(original, encoding="utf-8")

    if SOURCE.read_text(encoding="utf-8") != original:
        records.append({
            "label": "source restoration",
            "passed": False,
            "output": "Original source was not restored after the mutation check.",
        })
        save("failed")
        return 1

    if not run("full Jest suite", ["npm", "test", "--", "--runInBand"]).returncode == 0:
        save("failed")
        return 1

    save("passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
