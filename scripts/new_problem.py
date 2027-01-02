"""Create a solution file from its LeetCode number.

Usage: python3 scripts/new_problem.py 217
"""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PYTHON = '''"""
{number}. {title}
https://leetcode.com/problems/{slug}/

Difficulty: {difficulty}
Pattern: {pattern}
Approach:
Time:
Space:
"""


class Solution:
    pass  # Paste LeetCode's starter code here


def test_solution():
    raise NotImplementedError("Add the examples from the problem")
'''

SQL = """-- {number}. {title}
-- https://leetcode.com/problems/{slug}/
--
-- Difficulty: {difficulty}
-- Pattern: {pattern}
-- Approach:

"""


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit(__doc__.strip())
    number = str(int(sys.argv[1]))
    with open(ROOT / "scripts" / "problems.csv", newline="", encoding="utf-8") as f:
        problem = next((row for row in csv.DictReader(f) if row["number"] == number), None)
    if problem is None:
        sys.exit(f"{number} isn't in scripts/problems.csv. Add a row for it first.")

    is_sql = problem["folder"].endswith("-sql")
    name = f"{int(number):04d}_{problem['slug'].replace('-', '_')}"
    path = ROOT / problem["folder"] / f"{name}.{'sql' if is_sql else 'py'}"
    if path.exists():
        sys.exit(f"Already exists: {path.relative_to(ROOT)}")
    path.write_text((SQL if is_sql else PYTHON).format(**problem), encoding="utf-8")
    print(f"Created {path.relative_to(ROOT)}")
    print(f"Branch:  git switch -c solve/{int(number):04d}-{problem['slug']}")


if __name__ == "__main__":
    main()
