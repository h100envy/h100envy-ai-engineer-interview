"""Run the practice site's reference cases with the current Python interpreter."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys


def matches(actual, expected, tolerance):
    left, right = actual.split(), expected.split()
    if left == right:
        return True
    if tolerance is None or len(left) != len(right):
        return False
    try:
        return all(math.isclose(float(x), float(y), abs_tol=tolerance, rel_tol=0)
                   for x, y in zip(left, right))
    except ValueError:
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problem", nargs="?")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent / "coding"
    problems = sorted(p for p in base.iterdir() if (p / "cases.json").is_file())
    if args.problem:
        problems = [p for p in problems if p.name == args.problem]
        if not problems:
            parser.error("unknown problem")
    total = 0
    for problem in problems:
        data = json.loads((problem / "cases.json").read_text())
        for number, case in enumerate(data["cases"], 1):
            result = subprocess.run([sys.executable, str(problem / "solution.py")],
                                    input=case["stdin"], text=True, capture_output=True, timeout=10)
            if result.returncode or not matches(result.stdout, case["stdout"], data["tolerance"]):
                raise SystemExit(f"{problem.name} case {number} failed: {result.stderr or result.stdout}")
            total += 1
    print(f"{total} cases passed across {len(problems)} problems")


if __name__ == "__main__":
    main()
