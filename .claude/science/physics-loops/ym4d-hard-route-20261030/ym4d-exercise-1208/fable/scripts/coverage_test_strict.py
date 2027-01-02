#!/usr/bin/env python3
"""Follow-up search for coverage items 7, 14, 15 (step 8.2), run after the first search because the
first patterns of these items matched words in another sense. Dated follow-up, not a change of the
pre-registered reading. Usage: python3 coverage_test_strict.py <LANE>"""
import re, glob, sys, os
lane = sys.argv[1]
fin = open(os.path.join(lane, 'FINISH.md'), errors='replace').read().split('\n')
libs = sorted(glob.glob(os.path.join(lane, 'library', '**', '*.md'), recursive=True))
def scan(label, pat, maxn=4, before=200, after=300):
    rx = re.compile(pat, re.I); n = 0
    print('##', label, '/' + pat + '/')
    for line in fin:
        if line.startswith('|'):
            m = rx.search(line)
            if m:
                p = line.split('|'); a = max(0, m.start()-before); b = min(len(line), m.end()+after)
                print(f"  [row {p[1].strip()} {p[2].strip()}] ..." + line[a:b] + "...")
                n += 1
                if n >= maxn: return
    for f in libs:
        t = open(f, errors='replace').read()
        m = rx.search(t)
        if m:
            a = max(0, m.start()-before); b = min(len(t), m.end()+after)
            print(f"  [lib {os.path.relpath(f, lane)}] ..." + t[a:b].replace('\n', ' ') + "...")
            n += 1
            if n >= maxn: return
scan('item 15 strict', r'resurgen|renormalon|Borel[- ]summ')
scan('item 7 strict', r"\bTemple\b|Lehmann[-– ]Maehly|Temple.s inequality")
scan('item 7 related', r'trial state|Rayleigh[-– ]Ritz', 3)
scan('item 14 strict', r'\bFloer\b|Morse theory', 2)
