#!/usr/bin/env python3
# usage: s.py [-i] [-n MAXPERFILE] [-w WIDTH] [-x EXCLUDE] [-o ONLYPATHSUBSTR] term [term...]   (terms are OR'ed; "a&&b" = both on the same line)
import sys, os, re, time
root = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record"
args = sys.argv[1:]
ci = False; mx = 3; w = 160; exc = []; only = []
terms = []
i = 0
while i < len(args):
    a = args[i]
    if a == '-i': ci = True
    elif a == '-n': i += 1; mx = int(args[i])
    elif a == '-w': i += 1; w = int(args[i])
    elif a == '-x': i += 1; exc.append(args[i])
    elif a == '-o': i += 1; only.append(args[i])
    else: terms.append(a)
    i += 1
T = [t.lower() if ci else t for t in terms]
t0 = time.time()
nf = 0
tot = 0
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d not in ('.git', 'node_modules', '.lake', 'build')]
    for f in sorted(fn):
        if not (f.endswith('.md') or f.endswith('.txt') or f.endswith('.tex')): continue
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, root)
        if any(e in rel for e in exc): continue
        if only and not any(o in rel for o in only): continue
        try:
            s = open(p, encoding='utf-8', errors='replace').read()
        except Exception as e:
            continue
        nf += 1
        S = s.lower() if ci else s
        if not any(all(x in S for x in t.split('&&')) for t in T): continue
        cnt = 0
        lines = s.split('\n')
        L = S.split('\n')
        for k, l in enumerate(L):
            for t in T:
                parts = t.split('&&')
                if all(x in l for x in parts):
                    j = l.find(parts[0])
                    a = max(0, j - w); b = min(len(l), j + len(parts[0]) + w)
                    cnt += 1
                    if cnt <= mx:
                        print(f"{rel}:{k+1}: ...{lines[k][a:b]}...")
                    break
        tot += cnt
        if cnt > mx: print(f"   ({rel}: {cnt} hits in all)")
print(f"[{nf} files, {tot} hits, {time.time()-t0:.1f}s]")
