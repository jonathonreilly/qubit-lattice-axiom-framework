"""Bounded phrase search over the record (reading aid for batch R15).

usage: python3 -I srch.py [--max N] [--w W] [--x SUBSTR]... PHRASE [PHRASE ...]
Prints file:line and a window of W characters around each hit. Case-insensitive, plain substrings.
Reads: record/library/*.md, record/FINISH.md, record/committee-Y/*.md, record/ym4d-plan-*/**.md and the eight large run files.
"""
import os
import sys
import time

ROOT = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record"
BIG = [
    "ym4d-fresh-attack-astra63/build.md",
    "ym4d-method-transfer-astra63/transfer.md",
    "ym4d-method-transfer-1214-astra63/transfer.md",
    "ym4d-fresh-attack-b-astra63/build.md",
    "ym4d-two-slab-astra63/solution.md",
    "ym4d-two-slab-b-astra63/solution.md",
    "ym4d-cube-attack-astra63/solution.md",
    "ym4d-link-cov-astra63/solution.md",
]


def files():
    out = []
    lib = os.path.join(ROOT, "library")
    for n in sorted(os.listdir(lib)):
        if n.endswith(".md") and not n.startswith("._"):
            out.append(os.path.join(lib, n))
    out.append(os.path.join(ROOT, "FINISH.md"))
    for d in sorted(os.listdir(ROOT)):
        p = os.path.join(ROOT, d)
        if d == "committee-Y" or d.startswith("ym4d-plan-"):
            for base, _dirs, names in os.walk(p):
                for n in sorted(names):
                    if n.endswith(".md") and not n.startswith("._"):
                        out.append(os.path.join(base, n))
    out += [os.path.join(ROOT, b) for b in BIG]
    return out


def main():
    args = sys.argv[1:]
    mx, w, skip, phrases = 60, 90, [], []
    while args:
        a = args.pop(0)
        if a == "--max":
            mx = int(args.pop(0))
        elif a == "--w":
            w = int(args.pop(0))
        elif a == "--x":
            skip.append(args.pop(0))
        else:
            phrases.append(a.lower())
    t0, shown, total, nf = time.time(), 0, 0, 0
    for f in files():
        if any(s in f for s in skip):
            continue
        if time.time() - t0 > 100:
            print("STOPPED at time limit in", f)
            break
        try:
            with open(f, encoding="utf-8", errors="replace") as h:
                text = h.read()
        except OSError:
            continue
        nf += 1
        low = text.lower()
        if len(low) != len(text):
            low = text
        if not any(p in low for p in phrases):
            continue
        for i, line in enumerate(text.split("\n"), 1):
            l2 = line.lower()
            for p in phrases:
                k = l2.find(p)
                if k >= 0:
                    total += 1
                    if shown < mx:
                        shown += 1
                        s = line[max(0, k - w): k + len(p) + w].replace("\t", " ")
                        print(f"{os.path.relpath(f, ROOT)}:{i}: ...{s}...")
                    break
    print(f"[{total} hits, {shown} shown, {nf} files, {time.time()-t0:.1f}s]")


main()
