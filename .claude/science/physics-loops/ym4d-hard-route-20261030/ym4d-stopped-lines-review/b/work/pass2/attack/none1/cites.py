# Print, for a line range of review.md, every citation "`file.md` Lx-y" with the start of the cited lines.
# usage: python3 -I cites.py a b width
import re, sys, os
a, b, w = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
root = os.getcwd()
alias = {'B53': 'record/ym4d-fresh-attack-astra63/build.md', 'T56': 'record/ym4d-method-transfer-astra63/transfer.md', 'T63': 'record/ym4d-method-transfer-1214-astra63/transfer.md'}
cache = {}
def load(name):
    if name in cache: return cache[name]
    for p in (name, 'record/library/' + name, 'record/' + name, 'record/library/prior/' + name):
        q = os.path.join(root, p)
        if os.path.isfile(q):
            cache[name] = open(q, encoding='utf-8', errors='replace').read().split('\n'); return cache[name]
    cache[name] = None; return None
rev = open(os.path.join(root, 'review.md'), encoding='utf-8').read().split('\n')
tok = re.compile(r'`([^`]+\.md)`|\b(B53|T56|T63)\b|\bL(\d+)(?:[–-]L?(\d+))?')
for n in range(a, b + 1):
    s = rev[n-1]; cur = None
    print(f'##### review line {n}: {s[:110]}')
    for m in tok.finditer(s):
        if m.group(1): cur = m.group(1); continue
        if m.group(2): cur = alias[m.group(2)]; continue
        i = int(m.group(3)); j = int(m.group(4) or i)
        if j < i: j = i
        ctx = s[max(0, m.start()-90):m.start()].replace('\n', ' ')
        if cur is None: print(f'  [no file] L{i}-{j} | ...{ctx}'); continue
        t = load(cur)
        if t is None: print(f'  [missing file] {cur} L{i}'); continue
        if i > len(t): print(f'  [LINE OUT OF RANGE] {cur} L{i} (file has {len(t)})'); continue
        body = ' / '.join(x.strip() for x in t[i-1:min(j, i+11)] if x.strip())
        print(f'  {cur} L{i}-{j} | claim: ...{ctx}\n      => {body[:w]}')
