"""Second search: every .md and .txt file under record/ that srch.py does not read (reading aid for batch R15).
usage: python3 -I srch_all.py [--max N] [--w W] [--count] PHRASE [PHRASE ...]     plain substrings, case-insensitive
"""
import os, sys, time, io
ROOT = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record"
a = sys.argv[1:]; mx = 60; w = 130; count = False; ph = []
i = 0
while i < len(a):
    if a[i] == "--max": mx = int(a[i+1]); i += 2
    elif a[i] == "--w": w = int(a[i+1]); i += 2
    elif a[i] == "--count": count = True; i += 1
    else: ph.append(a[i].lower()); i += 1
t0 = time.time(); n = 0; size = 0; hits = 0; shown = 0
for d, sub, fs in os.walk(ROOT):
    rel = os.path.relpath(d, ROOT)
    top = rel.split(os.sep)[0]
    if top.startswith("library") and rel == "library": continue
    if top.startswith("committee-Y") or top.startswith("ym4d-plan-"): continue
    for f in sorted(fs):
        if f.startswith("._") or not f.endswith((".md", ".txt")): continue
        p = os.path.join(d, f)
        r = os.path.relpath(p, ROOT)
        if r == "FINISH.md": continue
        try: s = os.path.getsize(p)
        except OSError: continue
        if s > 12_000_000: continue
        if r in ("ym4d-fresh-attack-astra63/build.md","ym4d-method-transfer-astra63/transfer.md","ym4d-method-transfer-1214-astra63/transfer.md","ym4d-fresh-attack-b-astra63/build.md","ym4d-two-slab-astra63/solution.md","ym4d-two-slab-b-astra63/solution.md","ym4d-cube-attack-astra63/solution.md","ym4d-link-cov-astra63/solution.md"): continue
        n += 1; size += s
        if count: continue
        txt = io.open(p, encoding="utf-8", errors="replace").read()
        low = txt.lower()
        if not any(q in low for q in ph): continue
        for k, line in enumerate(txt.split("\n"), 1):
            l = line.lower()
            for q in ph:
                j = l.find(q)
                if j >= 0:
                    hits += 1
                    if shown < mx:
                        print("%s:%d: ...%s..." % (r, k, line[max(0, j-w):j+len(q)+w])); shown += 1
                    break
print("[%d hits, %d shown, %d files, %.1f MB, %.1fs]" % (hits, shown, n, size/1e6, time.time()-t0))
