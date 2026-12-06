"""Check a plain-text copy of the NIA Supported Interventions table for name matches."""

import argparse
import re
import unicodedata
from collections import Counter
from pathlib import Path


def normalize(value):
    value = unicodedata.normalize("NFKC", value).casefold()
    return re.sub(r"[^\w]+", " ", value).strip()


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("table", type=Path, help="Copied rows, with tab or pipe between cells")
parser.add_argument("aliases", nargs="+", help="Compound names or aliases, one argument per name")
args = parser.parse_args()
rows = []
for line in args.table.read_text(encoding="utf-8-sig").splitlines():
    cells = [cell.strip() for cell in re.split(r"\t|\|", line.strip().strip("|"))]
    if len(cells) >= 2 and re.fullmatch(r"20\d{2}", cells[1]):
        rows.append((cells[1], cells[0]))
if not rows:
    parser.error("No cohort rows found. Expected compound name followed by a four-digit cohort year.")
years = Counter(year for year, _ in rows)
print(f"{len(rows)} rows, cohort years {min(years)} through {max(years)}")
for alias in args.aliases:
    term = normalize(alias)
    if not term:
        parser.error(f"Empty search term after normalization: {alias!r}")
    hits = [(year, name) for year, name in rows if f" {term} " in f" {normalize(name)} "]
    print(f"{alias}: {len(hits)} matching rows")
    for year, name in hits:
        print(f"  {year}  {name}")
