#!/usr/bin/env python3
"""Reading inventory only: FINISH rows 600–1299, with source line provenance."""
import argparse, re
from pathlib import Path
lane = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument('--start', type=int, default=600)
ap.add_argument('--end', type=int, default=1299)
ap.add_argument('--rows', default='')
ap.add_argument('--full', action='store_true')
ap.add_argument('--width', type=int, default=600)
a = ap.parse_args()
rx = re.compile(r'kill(?:ed)?|refut|fails?\b|counterexample|obstruct|wrong|does not close|failed|failure|not proved|stopp?ed|cannot|no.go|false', re.I)
want = {int(x) for x in a.rows.split(',') if x}
rows = []
for ln, text in enumerate((lane / 'FINISH.md').read_text().splitlines(), 1):
    m = re.match(r'^\|\s*(\d+)\s*\|\s*([^|]+)\|', text)
    if m and a.start <= int(m[1]) <= a.end:
        rows.append((int(m[1]), ln, m[2].strip(), text))
flagged = [x for x in rows if rx.search(x[3])]
print(f'SCREENED {len(rows)}; FLAGGED {len(flagged)}; range {a.start}–{a.end}')
for n, ln, name, text in rows:
    if want and n not in want: continue
    if not want and not rx.search(text): continue
    if a.full:
        print(f'ROW {n} FINISH.md:{ln}\n{text}\n')
    else:
        parts = re.split(r'RESULT(?:\s*\([^)]*\))?\s*:', text, flags=re.I)
        result = parts[-1] if len(parts)>1 else '[NO RESULT MARKER] ' + text.split('|',3)[-1]
        print(f'{n} L{ln} {name}: {result[:a.width]}')
