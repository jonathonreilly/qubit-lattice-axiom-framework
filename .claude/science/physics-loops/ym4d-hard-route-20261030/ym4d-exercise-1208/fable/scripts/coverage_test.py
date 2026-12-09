#!/usr/bin/env python3
"""Coverage test (step 8). Counts and shows record hits for the 15 pre-registered lens patterns.
Reads FINISH.md rows and library/*.md of the lane (read only). Prints, per item: number of FINISH rows,
number of library files, and up to 3 context snippets (FINISH first, then library) for human scoring.
Usage: python3 coverage_test.py <LANE>
"""
import re, sys, os, glob
lane = sys.argv[1]
items = [
 (1, r"diagonal reflection|oblique reflection|site-diagonal|diagonal plane"),
 (2, r"Gaussian domination|infrared bound"),
 (3, r"McBryan"),
 (4, r"Dobrushin[-– ]Shlosman|complete analyticity"),
 (5, r"roughening|random surface"),
 (6, r"Seiberg|supersymmetr"),
 (7, r"\bTemple\b|Lehmann[-– ]Maehly|variational lower bound"),
 (8, r"strong subadditivity|entanglement entropy|entropic"),
 (9, r"hypercontractiv"),
 (10, r"homogeniz|Gamma[- ]convergence"),
 (11, r"trivializing|trivialising|transport map"),
 (12, r"wavelet|finite[- ]range decomposition|Federbush"),
 (13, r"Lieb[-– ]Robinson|quasi-adiabatic|Hastings"),
 (14, r"\bMorse\b|\bFloer\b|moduli space"),
 (15, r"resurgen|\bBorel\b|renormalon"),
]
finish = open(os.path.join(lane, "FINISH.md"), errors="replace").read().split("\n")
libfiles = sorted(glob.glob(os.path.join(lane, "library", "**", "*.md"), recursive=True))
libtext = {}
for f in libfiles:
    try:
        libtext[f] = open(f, errors="replace").read()
    except Exception as e:
        libtext[f] = ""
for num, pat in items:
    rx = re.compile(pat, re.I)
    rows = []
    for line in finish:
        if line.startswith("|"):
            m = rx.search(line)
            if m:
                p = line.split("|")
                rows.append((p[1].strip(), p[2].strip() if len(p) > 2 else "", line, m))
    libs = []
    for f, t in libtext.items():
        m = rx.search(t)
        if m:
            libs.append((f, t, m))
    print(f"=== item {num}: /{pat}/ : FINISH rows {len(rows)} ; library files {len(libs)}")
    shown = 0
    for r in rows[:3]:
        line, m = r[2], r[3]
        a = max(0, m.start() - 160); b = min(len(line), m.end() + 200)
        print(f"  [row {r[0]} {r[1]}] ..." + line[a:b].replace("\n", " ") + "...")
        shown += 1
    for f, t, m in libs[: max(0, 3 - shown)]:
        a = max(0, m.start() - 160); b = min(len(t), m.end() + 200)
        print(f"  [lib {os.path.relpath(f, lane)}] ..." + t[a:b].replace("\n", " ") + "...")
