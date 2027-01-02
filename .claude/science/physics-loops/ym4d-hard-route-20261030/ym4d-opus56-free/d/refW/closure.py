# textual import closure of a few modules of the release; read-only on the release
import sys, os, re
root = sys.argv[1]          # .../lean
targets = sys.argv[2].split(',')
starts = sys.argv[3].split(',')
imp = re.compile(r'^\s*(?:public\s+)?import\s+(YM[\w\.]*)')
def path(m): return os.path.join(root, *m.split('.')) + '.lean'
cache = {}
def imports(m):
    if m in cache: return cache[m]
    out = []
    try:
        with open(path(m), encoding='utf-8', errors='replace') as f:
            for line in f:
                g = imp.match(line)
                if g: out.append(g.group(1))
                elif line.startswith(('namespace','theorem','lemma','def ','noncomputable')): break
    except FileNotFoundError:
        pass
    cache[m] = out
    return out
for s in starts:
    seen = {s: None}; stack = [s]
    while stack:
        m = stack.pop()
        for k in imports(m):
            if k not in seen:
                seen[k] = m; stack.append(k)
    print('start', s, 'closure', len(seen))
    for t in targets:
        if t in seen:
            chain = [t]
            while seen[chain[-1]] is not None: chain.append(seen[chain[-1]])
            print('   contains', t, 'via', ' <- '.join(chain[:6]), '...' if len(chain) > 6 else '')
        else:
            print('   does NOT contain', t)
