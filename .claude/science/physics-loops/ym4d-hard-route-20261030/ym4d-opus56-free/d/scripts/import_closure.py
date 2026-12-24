# usage: python3 -I import_closure.py <lean root> <module> [targets...]
# prints size of the transitive import closure and, for each target module, a shortest import path
import sys, os, re, collections
root, start = sys.argv[1], sys.argv[2]
targets = sys.argv[3:]
def path(m): return os.path.join(root, *m.split('.')) + '.lean'
cache = {}
def imports(m):
    if m in cache: return cache[m]
    out = []
    p = path(m)
    if os.path.exists(p):
        with open(p, encoding='utf-8', errors='replace') as f:
            for line in f:
                mm = re.match(r'\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w.«»\-]+)', line)
                if mm:
                    n = mm.group(1).replace('«','').replace('»','')
                    if n.startswith('YM'): out.append(n)
    cache[m] = out
    return out
prev = {start: None}
q = collections.deque([start])
while q:
    m = q.popleft()
    for n in imports(m):
        if n not in prev:
            prev[n] = m; q.append(n)
print('closure size', len(prev))
for t in targets:
    if t in prev:
        chain = []; x = t
        while x is not None: chain.append(x); x = prev[x]
        print('IN  ', t); print('     ' + ' <- '.join(chain))
    else: print('OUT ', t)
if '--list' in targets:
    pass
with open('/dev/null','w') as f: pass
