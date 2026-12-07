"""Replay the ledger candidate search for row 2325. Run with --list for locators."""

import argparse
import re
from pathlib import Path


LANE = Path(__file__).resolve().parents[1]
ROW = re.compile(r"^\|\s*(\d+)\s*\|")
NOTE = re.compile(r"library/[\w./-]+\.md")
TERMS = (
    r"upper[ -]bound|excited|thermal|trace|phi[_ ]?2|purity|"
    r"partition.function ratio|twist|pressure|seed|state count|"
    r"minori[sz]ation|doeblin|dobrushin"
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="list matching rows and note locators")
    parser.add_argument("--pattern", default=TERMS, help="case-insensitive search expression")
    args = parser.parse_args()
    pattern = re.compile(args.pattern, re.IGNORECASE)
    all_rows = set()
    for name in ("QUEUE_DONE.md", "FINISH.md"):
        rows = set()
        hits = set()
        with (LANE / name).open() as ledger:
            for line_number, line in enumerate(ledger, start=1):
                match = ROW.match(line)
                if not match:
                    continue
                number = int(match[1])
                if number > 2324:
                    continue
                rows.add(number)
                if pattern.search(line):
                    hits.add(number)
                    if args.list:
                        notes = " ".join(sorted(set(NOTE.findall(line))))
                        print(f"{name}:{line_number}  {number}  {notes}")
        all_rows.update(rows)
        print(f"{name}  {len(rows)} numbered rows, {len(hits)} candidate rows")
    print(f"Union through 2324  {len(all_rows)} distinct numbered rows")


if __name__ == "__main__":
    main()
