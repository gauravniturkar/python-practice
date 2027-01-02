"""Rebuild the solutions table in README.md from the files in the repo.

Usage: python3 scripts/update_readme.py
"""

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- solutions:start -->", "<!-- solutions:end -->"


def field(text, name):
    match = re.search(rf"^(?:-- )?{name}:[ \t]*(.*)$", text, re.MULTILINE)
    return match.group(1).strip() if match else ""


def main():
    with open(ROOT / "scripts" / "problems.csv", newline="", encoding="utf-8") as f:
        problems = {int(row["number"]): row for row in csv.DictReader(f)}

    files = [p for p in ROOT.glob("[0-9][0-9]-*/*") if re.match(r"\d{4}_.+\.(py|sql)$", p.name)]
    rows = []
    for path in sorted(files, key=lambda p: p.name):
        number = int(path.name[:4])
        problem = problems.get(number)
        if problem is None:
            print(f"Skipped {path.name}: {number} isn't in scripts/problems.csv")
            continue
        text = path.read_text(encoding="utf-8")
        approach = field(text, "Approach")
        link = f"{path.parent.name}/{path.name}"
        rows.append(
            f"| {number} | [{problem['title']}](https://leetcode.com/problems/{problem['slug']}/) "
            f"| {problem['difficulty']} | [{'Solution' if approach else 'In progress'}]({link}) "
            f"| {approach or '–'} | {field(text, 'Time') or '–'} | {field(text, 'Space') or '–'} |"
        )

    table = "\n".join(
        ["| # | Problem | Difficulty | Solution | Approach | Time | Space |",
         "|---|---------|------------|----------|----------|------|-------|", *rows]
    )
    readme = ROOT / "README.md"
    before, rest = readme.read_text(encoding="utf-8").split(START)
    after = rest.split(END)[1]
    readme.write_text(f"{before}{START}\n{table}\n{END}{after}", encoding="utf-8")
    print(f"README.md lists {len(rows)} problems")


if __name__ == "__main__":
    main()
