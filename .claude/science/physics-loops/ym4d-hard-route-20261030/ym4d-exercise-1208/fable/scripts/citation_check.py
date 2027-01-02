#!/usr/bin/env python3
"""Citation check of EXERCISE.md, SUMMARY.md and APPROACH_REGISTRY.md against the record (read only).
(1) every 3- or 4-digit number that follows "row(s)" or "check(s)" must be a FINISH.md table row;
(2) every double-quoted string of 30 or more characters (lines are split at the quote marks; lines with
    an odd number of marks are counted and skipped) is searched, with whitespace normalised, in
    FINISH.md, GOAL.md, the exercise folder's text files (not astra/) and library/**/*.md; strings found
    nowhere are printed. A string found somewhere is not proof that it is attributed to the right row.
Not a check by another model; bookkeeping by the author. Usage: python3 citation_check.py <LANE> <OUT>"""
import re, sys, os, glob
lane, out = sys.argv[1], sys.argv[2]
fin = open(os.path.join(lane, "FINISH.md"), errors="replace").read()
rows = set(int(m.group(1)) for m in re.finditer(r"^\|\s*(\d+)\s*\|", fin, re.M))
norm = lambda t: re.sub(r"\s+", " ", t)
corpus = [norm(fin)]
for f in [os.path.join(lane, "GOAL.md")] + sorted(glob.glob(os.path.join(lane, "ym4d-exercise-1208", "*.*"))) \
         + sorted(glob.glob(os.path.join(lane, "library", "**", "*.md"), recursive=True)) \
         + sorted(glob.glob(os.path.join(lane, "ym4d-cmteu-kernel-seed", "GapChain", "*.lean"))):
    if os.path.isfile(f):
        try: corpus.append(norm(open(f, errors="replace").read()))
        except Exception: pass
big = "\n".join(corpus)
for name in ("EXERCISE.md", "SUMMARY.md", "APPROACH_REGISTRY.md"):
    t = open(os.path.join(out, name)).read()
    nums = set()
    for m in re.finditer(r"(?:[Rr]ows?|[Cc]hecks?)\s+((?:\d{3,4}(?:\s*(?:-|to|and|,)\s*)?)+)", t):
        for a in re.finditer(r"\d{3,4}", m.group(1)): nums.add(int(a.group()))
    bad = sorted(n for n in nums if n not in rows)
    # quoted strings: split each line at the double-quote marks and take the odd segments
    quotes, odd_lines = [], 0
    for line in t.split("\n"):
        parts = line.split('"')
        if len(parts) % 2 == 0:
            odd_lines += 1
            continue
        quotes += [parts[i] for i in range(1, len(parts), 2) if len(parts[i]) >= 30]
    print(f"   ({name}: lines with an odd number of quote marks, skipped: {odd_lines})")
    missing = []
    for qt in quotes:
        q1 = norm(qt).strip()
        cands = [q1] + [seg.strip() for seg in re.split(r"\s*\.\.\.\s*|\s*\[[^\]]*\]\s*", q1) if len(seg.strip()) >= 25]
        if not any(c in big for c in cands[:1]) and not (len(cands) > 1 and all(c in big for c in cands[1:])):
            missing.append(q1)
    print(f"== {name}: row numbers cited {len(nums)}, not in FINISH: {bad}; quoted strings >= 30 chars: {len(quotes)}, not found in the record: {len(missing)}")
    for q1 in missing: print("   NOT FOUND:", q1[:230])
