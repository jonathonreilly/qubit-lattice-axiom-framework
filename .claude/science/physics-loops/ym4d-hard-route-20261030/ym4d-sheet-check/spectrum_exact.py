"""Exact Bloch fibres of the union graph on side 6 (item 1).

For each character k in {0..5}^4 / (3,3,3,3) of even-site translations, form the 8x8
fibre matrix over Z[zeta], zeta=exp(i pi/3), from my own graph; get the integer
characteristic polynomial from exact traces (Newton), and count roots exactly with
sympy (Sturm).  Reports: number of eigenvalues with |lambda|>11/2 in characters that are
nontrivial on some 2e_j; the trivial-sector eigenvalue list; multiplicity of v=36.
"""
import itertools
from fractions import Fraction
import sympy as sp
from graph import build, adjacency_lists

N = 6
G = build(N)
lid, add, sites = G['lid'], G['add'], G['sites']
uadj = adjacency_lists(G, None)

def node_desc(l):
    s, i = divmod(l, 4)
    z = sites[s]
    if sum(z) % 2 == 0:
        return (z, i, 0)
    return (add(z, i), i, 1)

O = (0, 0, 0, 0)
basis = []
for i in range(4):
    basis.append(lid(O, i))                 # ray +
    basis.append(lid(add(O, i, -1), i))     # ray -
bidx = {}
for n, l in enumerate(basis):
    E, i, s = node_desc(l); assert E == O
    bidx[(i, s)] = n

# neighbour data: for basis b, list of (b', E')
nbdata = []
for l in basis:
    row = []
    for (w, p) in uadj[l]:
        E, i, s = node_desc(w)
        row.append((bidx[(i, s)], E))
    assert len(row) == 6
    nbdata.append(row)

# Z[zeta] arithmetic: (a,b) = a + b zeta, zeta^2 = zeta - 1
def zmul(x, y):
    a, b = x; c, d = y
    # (a+b z)(c+d z) = ac + (ad+bc) z + bd z^2 = (ac - bd) + (ad+bc+bd) z
    return (a*c - b*d, a*d + b*c + b*d)
ZP = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]  # zeta^m, m=0..5

def fibre(k):
    M = [[(0, 0)] * 8 for _ in range(8)]
    for b in range(8):
        for (b2, E) in nbdata[b]:
            m = sum(k[j] * E[j] for j in range(4)) % 6
            a0, a1 = M[b][b2]; c0, c1 = ZP[m]
            M[b][b2] = (a0 + c0, a1 + c1)
    return M

def matmul(A, B):
    n = len(A)
    C = [[(0, 0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s0 = s1 = 0
            for l in range(n):
                p = zmul(A[i][l], B[l][j]); s0 += p[0]; s1 += p[1]
            C[i][j] = (s0, s1)
    return C

def charpoly(M):
    n = 8
    P = M; tr = []
    for kk in range(1, n + 1):
        t = (sum(P[i][i][0] for i in range(n)), sum(P[i][i][1] for i in range(n)))
        assert t[1] == 0, 'nonreal trace'
        tr.append(t[0])
        if kk < n: P = matmul(P, M)
    # Newton: e_k = (1/k) sum_{i=1}^k (-1)^{i-1} e_{k-i} p_i
    e = [Fraction(1)]
    for kk in range(1, n + 1):
        s = sum((-1) ** (i - 1) * e[kk - i] * tr[i - 1] for i in range(1, kk + 1))
        e.append(s / kk)
    coeffs = [(-1) ** kk * e[kk] for kk in range(n + 1)]  # lambda^8 - e1 lambda^7 + ...
    assert all(c.denominator == 1 for c in coeffs)
    return [int(c) for c in coeffs], tr

lam = sp.symbols('lam')
reps = {}
for k in itertools.product(range(6), repeat=4):
    key = min(k, tuple((x + 3) % 6 for x in k))
    reps.setdefault(key, key)
chars = sorted(reps)
print('characters', len(chars))
bad = 0; n36 = 0; triv_eigs = []; maxnontriv = 0
hfrac = sp.Rational(11, 2)
cache = {}
for k in chars:
    M = fibre(k)
    # hermitian check: M[b][b2] = conj(M[b2][b]); conj(a+b z) = a + b conj(z) = a + b(1 - z) = (a+b) - b z
    for i in range(8):
        for j in range(8):
            a, b = M[j][i]
            assert M[i][j] == (a + b, -b), 'not hermitian'
    co, tr = charpoly(M)
    key = tuple(co)
    if key not in cache:
        P = sp.Poly(co, lam)
        above = P.count_roots(hfrac, None) - (1 if P.eval(hfrac) == 0 else 0)
        below = P.count_roots(None, -hfrac) - (1 if P.eval(-hfrac) == 0 else 0)
        m6 = sp.roots(P, filter=None).get(6, 0) + sp.roots(P).get(-6, 0)
        cache[key] = (above, below, P, m6)
    above, below, P, m6 = cache[key]
    nontriv = any(x not in (0, 3) for x in k)
    if nontriv and (above + below) > 0:
        bad += 1
        print('nontrivial character with |lambda|>11/2:', k, co)
    if not nontriv:
        triv_eigs.append((k, co, sp.factor(sp.Poly(co, lam).as_expr())))
    n36 += m6
print('nontrivial characters violating |lambda|<=11/2:', bad)
print('number of eigenvalues +-6 over all characters:', n36, 'of', 8 * len(chars), '=> mass', Fraction(n36, 8 * len(chars)))
print('trivial-sector fibres (k_j in {0,3}); numerical eigenvalues, diagnostic:')
for k, co, r in triv_eigs:
    print(' ', k, co, r)
# exact: in trivial sector, every eigenvalue other than +-6 has |lambda| <= 2(1+sqrt2)? check count of roots in (2+2sqrt2, 6) exactly
s2 = 2 + 2 * sp.sqrt(2)
viol = 0
for k, co, r in triv_eigs:
    P = sp.Poly(co, lam)
    # roots strictly between 2(1+sqrt2) and 6 or between -6 and -2(1+sqrt2), counted with sympy on algebraic bounds
    q = sp.Poly(co, lam)
    rr = [x for x in sp.real_roots(q)]
    for x in rr:
        if abs(x) != 6 and sp.simplify(abs(x) - s2) > 0:
            viol += 1
print('trivial-sector nonextreme eigenvalues above 2(1+sqrt2):', viol)
# diagnostic: max |lambda| over nontrivial characters (floating)
mx = 0
for k in chars:
    if any(x not in (0, 3) for x in k):
        pass
import numpy as np
allv = []
for key, (a, b, P, m6) in cache.items():
    for r in np.roots([float(c) for c in key]):
        allv.append(abs(r.real))
print('diagnostic: sorted distinct |lambda| near top:', sorted(set(round(v, 6) for v in allv))[-5:])
