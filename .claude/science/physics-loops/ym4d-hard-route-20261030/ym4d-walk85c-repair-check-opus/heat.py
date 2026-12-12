"""Own five-image return tables (own geometry from the colour formula; no lane code).
Types: selected links (v mod 2, axis); cells: floor(v/2). Outputs heat_tables.json."""
import itertools, json, sys
import numpy as np
sys.path.insert(0, '.')
from geom import selected, arcs

def fdiv(v): return tuple(c // 2 for c in v)
def fmod(v): return tuple(c % 2 for c in v)

types = [(v, i) for v in itertools.product((0, 1), repeat=4) for i in range(4) if selected((v, i))]
assert len(types) == 32
tid = {t: n for n, t in enumerate(types)}
A = []  # A[t] = list of (target type, displacement)
for (v, i) in types:
    out = []
    for p, (w, k) in arcs((v, i)):
        out.append((tid[(fmod(w), k)], fdiv(w)))
    A.append(out)

FORM = (1, 17, 149, 751)
def images(d):
    return [d[0] % 127, d[1] % 127, d[2] % 127, d[3] % 127, sum(a*b for a, b in zip(FORM, d)) % 2048]

def run(start, axis, steps=120):
    cells = 2048 if axis == 4 else 127
    jumps = [[(u, images(d)[axis]) for u, d in A[t]] for t in range(32)]
    old = None
    now = np.zeros((32, cells), dtype=object); now[:] = 0
    now[start, 0] = 1
    roots = []
    for n in range(steps + 1):
        if n % 2 == 0:
            roots.append(list(now[start]))
        if n == steps: break
        new = np.zeros((32, cells), dtype=object); new[:] = 0
        for t in range(32):
            for u, s in jumps[t]:
                new[u] += np.roll(now[t], s)
        if n >= 1:
            new -= (6 if n == 1 else 5)*old
        old, now = now, new
    return roots

if __name__ == '__main__':
    start = 0
    out = {'type0': str(types[start])}
    per_axis = [run(start, a) for a in range(4)]
    five = run(start, 4)
    O = [int(r[0]) for r in five]
    W = []
    for j in range(60):
        tot = 0
        for a in range(4):
            row = per_axis[a][j]
            best = 0
            for p in range(13, j + 1):
                s = sum(int(row[(k*p) % 127]) + int(row[(-k*p) % 127]) for k in range(1, j//p + 1))
                best = max(best, s)
            tot += best
        W.append(tot if 2*j >= 26 else 0)
    out['O'] = O; out['W'] = W
    json.dump(out, open('heat_tables.json', 'w'))
    print('O[:12]', O[:12]); print('W[13:20]', W[13:20]); print('O[59]', O[59], 'W[59]', W[59])
