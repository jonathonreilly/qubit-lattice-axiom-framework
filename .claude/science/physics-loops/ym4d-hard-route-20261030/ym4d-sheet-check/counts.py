"""Exact side-6 nonbacktracking counts by direct arc iteration (item 2, item 4).

Pair-{0,1} graph on the side-6 torus.  Roots: the 32 selected nodes with base site in
{0,1}^4 (six out-arcs each) and the 32 unselected links with base site in {0,1}^4 (six arcs,
one per incident plaquette, fixed orientation).  Translations by 2Z^4 are colour
preserving, so these cover every root class.

For each root: C_n = sum over its six arcs of (B^n)_{aa}, n = 1..58, and
D_l = sum over its six arcs of sum_f (B^l)_{af}^2 for l = 29 (and l = 12, 28 for reference).
Exact integers by CRT over 24-bit primes (int64 never overflows: entries < 2^24,
five-term sums < 2^27, squared sums over 15552 arcs < 2^62).
"""
import sys, json
import numpy as np
from graph import build

N = 6
G = build(N)
from graph import arcs as mkarcs
A, succ, out = mkarcs(G, 0)
na = len(A)
col, sites, lid = G['col'], G['sites'], G['lid']
print('arcs', na)
pred = [[] for _ in range(na)]
for a, ss in enumerate(succ):
    assert len(ss) == 5
    for b in ss:
        pred[b].append(a)
assert all(len(p) == 5 for p in pred)
pred = np.array(pred, dtype=np.int64)

# roots
base = [z for z in sites if all(c in (0, 1) for c in z)]
sel_roots, uns_roots = [], []
plaq_arcs = {}
for n, (p, pi, t, h) in enumerate(A):
    plaq_arcs.setdefault(p, []).append(n)
for z in base:
    for i in range(4):
        l = lid(z, i)
        if col[l] in (0, 1):
            sel_roots.append((l, out[(0, l)]))
        else:
            # plaquettes containing l: those edges whose plaquette has l as a side
            uns_roots.append((l, None))
# plaquettes containing a given link
from itertools import product
link_plaqs = {}
add = G['add']
pid = 0
for z in sites:
    for i in range(4):
        for k in range(i + 1, 4):
            for s in (lid(z, i), lid(add(z, i), k), lid(add(z, k), i), lid(z, k)):
                link_plaqs.setdefault(s, []).append(pid)
            pid += 1
uns_roots = [(l, [min(plaq_arcs[p]) for p in link_plaqs[l]]) for (l, _) in uns_roots]
assert all(len(a) == 6 for _, a in uns_roots) and all(len(a) == 6 for _, a in sel_roots)
print('roots', len(sel_roots), len(uns_roots))
cols = []
for _, a in sel_roots + uns_roots:
    cols.extend(a)
cols = np.array(cols, dtype=np.int64)
nc = len(cols)

def primes24(k):
    ps = []; n = (1 << 24) - 1
    while len(ps) < k:
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            ps.append(n)
        n -= 2
    return ps
PR = primes24(7)
NMAX = 58
LS = (12, 28, 29)
diag = {p: np.zeros((NMAX + 1, nc), dtype=np.int64) for p in PR}
Dres = {p: {} for p in PR}
for p in PR:
    V = np.zeros((na, nc), dtype=np.int64)
    V[cols, np.arange(nc)] = 1
    for n in range(1, NMAX + 1):
        V = V[pred].sum(axis=1) % p   # V_n[b] = sum_{a in pred(b)} V_{n-1}[a]
        diag[p][n] = V[cols, np.arange(nc)]
        if n in LS:
            Dres[p][n] = ((V * V) % p).sum(axis=0) % p
    print('prime done', p, flush=True)

def crt(res):
    x, M = 0, 1
    for p, r in res:
        r = int(r)
        t = ((r - x) * pow(M, -1, p)) % p
        x += M * t; M *= p
    return x, M

M = 1
for p in PR: M *= p
out_res = {'C': {}, 'D': {}}
for kind, roots, off in (('sel', sel_roots, 0), ('uns', uns_roots, 6 * len(sel_roots))):
    for n in range(2, NMAX + 1, 2):
        vals = set()
        for r in range(len(roots)):
            tot = []
            for p in PR:
                tot.append((p, int(diag[p][n][off + 6 * r: off + 6 * r + 6].sum()) % p))
            x, _ = crt(tot)
            vals.add(x)
        out_res['C'].setdefault(n, {})[kind] = sorted(vals)
    for l in LS:
        vals = set()
        for r in range(len(roots)):
            tot = [(p, int(Dres[p][l][off + 6 * r: off + 6 * r + 6].sum()) % p) for p in PR]
            vals.add(crt(tot)[0])
        out_res['D'].setdefault(l, {})[kind] = sorted(vals)
# per-arc diagonal uniformity
for n in (10, 30, 58):
    vals = set()
    for c in range(nc):
        vals.add(crt([(p, diag[p][n][c]) for p in PR])[0])
    print('distinct per-arc (B^n)_aa at n=%d:' % n, len(vals))
print('CRT modulus bits', M.bit_length(), '; bound 5^58*6 bits', (6 * 5 ** 58).bit_length(), '; 6*25^29 bits', (6 * 25 ** 29).bit_length())
json.dump({k: {str(n): v for n, v in d.items()} for k, d in out_res.items()}, open('counts.json', 'w'), indent=0)
for n in range(2, NMAX + 1, 2):
    print('C_%d' % n, out_res['C'][n])
for l in LS:
    print('D_%d' % l, out_res['D'][l])

# per-arc squared row norms at l = 12, 28, 29 over all 192 arc classes (the selected-root columns
# are one arc per class)
for l in LS:
    vals = set()
    for c in range(6 * len(sel_roots)):
        vals.add(crt([(p, int(Dres[p][l][c]) % p) for p in PR])[0])
    vals = sorted(vals)
    print('per-arc D_%d: %d distinct values, min %d max %d, 6*max = %.7e' % (l, len(vals), vals[0], vals[-1], 6 * vals[-1]))
