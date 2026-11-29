#!/usr/bin/env python3
"""Install locked dependencies, run focused and full tests, and capture evidence."""

import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = Path(__file__).resolve().parent
FOCUSED_COMMAND = [
    "npm", "test", "--", "--runInBand",
    "src/algorithms/string/palindrome/__test__/isPalindrome.test.js",
    "src/algorithms/string/palindrome/__test__/isPalindrome.example.test.js",
]
FULL_COMMAND = ["npm", "test", "--", "--runInBand"]
INSTALL_COMMAND = ["npm", "ci"]
FIXTURE_MARKER = "PALINDROME_FIXTURE "

def run(command):
    print("\n$ " + " ".join(command), flush=True)
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
    output = result.stdout + result.stderr
    print(output, end="" if output.endswith("\n") else "\n", flush=True)
    return {"command": " ".join(command), "exit_code": result.returncode, "output": output}

def version(command):
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
    return (result.stdout + result.stderr).strip()

def main():
    versions = {
        "node": version(["node", "--version"]),
        "npm": version(["npm", "--version"]),
        "python": version(["python3", "--version"]),
    }
    install = run(INSTALL_COMMAND)
    focused = run(FOCUSED_COMMAND)
    full = run(FULL_COMMAND)

    fixture_results = []
    for line in focused["output"].splitlines():
        marker_index = line.find(FIXTURE_MARKER)
        if marker_index >= 0:
            payload = line[marker_index + len(FIXTURE_MARKER):].strip()
            try:
                fixture_results.append(json.loads(payload))
            except json.JSONDecodeError:
                pass

    test_count_match = re.search(r"Tests:\s+(\d+)\s+passed", full["output"])
    full_test_count = int(test_count_match.group(1)) if test_count_match else 0
    expected_inputs = ["", "a", "aba", "ab", "abba"]
    observed_inputs = [item.get("input") for item in fixture_results]
    fixtures_complete = len(fixture_results) == 5 and observed_inputs == expected_inputs
    all_passed = (
        install["exit_code"] == 0
        and focused["exit_code"] == 0
        and full["exit_code"] == 0
        and full_test_count > 0
        and fixtures_complete
        and all(item.get("expected") == item.get("actual") for item in fixture_results)
    )

    evidence = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "versions": versions,
        "install": install,
        "focused_checks": focused,
        "full_repository_tests": full,
        "full_repository_test_count_passed": full_test_count,
        "fixtures": fixture_results,
        "fixtures_complete": fixtures_complete,
        "success": all_passed,
    }
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    (EVIDENCE / "results.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print("\nEvidence saved to work/R51-T027/results.json", flush=True)
    return 0 if all_passed else 1

if __name__ == "__main__":
    raise SystemExit(main())
