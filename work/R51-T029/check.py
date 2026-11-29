#!/usr/bin/env python3
"""Run the R51-T029 correctness, scaling, and repository test checks."""

import json
import platform
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = Path(__file__).resolve().parent


def run(command):
    completed = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    return {
        "command": " ".join(command),
        "exit_code": completed.returncode,
        "output": completed.stdout,
    }


def test_count(output):
    match = re.search(r"Tests:\s+(.+)", output)
    return match.group(1).strip() if match else "not reported"


def main():
    commands = [
        ["npm", "ci"],
        ["npm", "run", "lint"],
        [
            "npm", "test", "--", "--runInBand", "--runTestsByPath",
            "src/algorithms/graph/hamiltonian-cycle/__test__/hamiltonianCycle.test.js",
            "work/R51-T029/measure.test.js",
        ],
        ["npm", "test", "--", "--runInBand"],
    ]

    results = {
        "task": "R51-T029",
        "node_version": subprocess.run(
            ["node", "--version"], cwd=ROOT, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
        ).stdout.strip(),
        "npm_version": subprocess.run(
            ["npm", "--version"], cwd=ROOT, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
        ).stdout.strip(),
        "python_version": sys.version,
        "platform": platform.platform(),
        "commands": [],
    }

    for command in commands:
        result = run(command)
        if command[0:2] == ["npm", "test"]:
            result["reported_test_count"] = test_count(result["output"])
        results["commands"].append(result)
        print(f"$ {result['command']} (exit {result['exit_code']})")
        print(result["output"])
        if result["exit_code"] != 0:
            break

    measurements_path = EVIDENCE / "measurements.json"
    if measurements_path.exists():
        results["benchmark"] = json.loads(measurements_path.read_text())
    else:
        results["benchmark"] = None

    results["passed"] = (
        len(results["commands"]) == len(commands)
        and all(item["exit_code"] == 0 for item in results["commands"])
        and results["benchmark"] is not None
    )
    (EVIDENCE / "results.json").write_text(
        json.dumps(results, indent=2) + "\n"
    )
    print(f"Evidence written to {EVIDENCE / 'results.json'}")
    if not results["passed"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
