#!/usr/bin/env python3
"""Reproducible checks for R51-T028."""
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "work" / "R51-T028"
FOCUSED = "src/algorithms/graph/depth-first-search/__test__/depthFirstSearch.test.js"


def run_command(label, command):
    print(f"\n== {label}: {' '.join(command)} ==", flush=True)
    completed = subprocess.run(
        command, cwd=ROOT, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=False,
    )
    print(completed.stdout, flush=True)
    return {
        "label": label, "command": command,
        "exit_code": completed.returncode, "output": completed.stdout,
    }


def main():
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    versions = {}
    for label, command in (
        ("python", ["python3", "--version"]),
        ("node", ["node", "--version"]),
        ("npm", ["npm", "--version"]),
    ):
        result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
        versions[label] = (result.stdout or result.stderr).strip()

    results = {
        "task": "R51-T028",
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "tool_versions": versions,
        "commands": [],
    }
    commands = [
        ("install", ["npm", "ci"]),
        ("focused_dfs_tests", ["npm", "test", "--", "--runInBand", FOCUSED]),
        ("full_repository_tests", ["npm", "test", "--", "--runInBand"]),
    ]
    for label, command in commands:
        result = run_command(label, command)
        results["commands"].append(result)
        if result["exit_code"] != 0:
            break

    full_result = next(
        (item for item in results["commands"] if item["label"] == "full_repository_tests"),
        None,
    )
    if full_result:
        matches = re.findall(r"Tests:\s+.*?(\d+) passed", full_result["output"])
        results["full_test_count_passed"] = int(matches[-1]) if matches else None

    results["success"] = (
        len(results["commands"]) == len(commands)
        and all(item["exit_code"] == 0 for item in results["commands"])
    )
    (EVIDENCE / "results.json").write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf-8",
    )
    print(f"\nEvidence written to {EVIDENCE / 'results.json'}", flush=True)
    return 0 if results["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
