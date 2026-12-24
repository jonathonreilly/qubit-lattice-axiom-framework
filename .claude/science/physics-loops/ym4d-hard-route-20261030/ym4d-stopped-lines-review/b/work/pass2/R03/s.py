import re, sys, os
# usage: python3 -I s.py REGEX [maxlines] [halfwidth] [perfile] [exclude-regex]
root = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record"
rx = re.compile(sys.argv[1])
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 60
hw = int(sys.argv[3]) if len(sys.argv) > 3 else 140
pf = int(sys.argv[4]) if len(sys.argv) > 4 else 6
ex = re.compile(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] else None
out = 0; nfiles = 0
for dp, dn, fn in os.walk(root):
    dn[:] = sorted(d for d in dn if d not in ("data", "sa-index", ".git"))
    for f in sorted(fn):
        if not f.endswith((".md", ".txt")): continue
        p = os.path.join(dp, f); rel = os.path.relpath(p, root)
        if ex and ex.search(rel): continue
        try: t = open(p, encoding="utf-8", errors="replace").read()
        except OSError: continue
        if not rx.search(t): continue
        nfiles += 1; k = 0
        for i, line in enumerate(t.split("\n"), 1):
            m = rx.search(line)
            if not m: continue
            k += 1
            if k > pf: break
            a = max(0, m.start() - hw); b = min(len(line), m.end() + hw)
            print(f"{rel}:{i}: {line[a:b]}")
            out += 1
            if out >= mx: print("... cut"); sys.exit()
print("files:", nfiles)
