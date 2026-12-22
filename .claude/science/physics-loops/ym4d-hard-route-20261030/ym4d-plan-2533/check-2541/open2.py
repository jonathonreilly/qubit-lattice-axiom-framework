# open2.py -- check 2541. Pole of the open mark O_{ab,cd} with two legs; test of the two-leg lemma and of r_S(4)=0.
import os, sys
from fractions import Fraction as Fr
import ymwick as W
import open1 as O1
from open1 import P1, P2, E1, E2, U, V, Wv, Z, Kk, ZERO, vadd, vneg, NAMES, dotpoly

assert os.nice(0) > 0
general = True
st = {}
inj3 = lambda n: [P1, P2, vneg(vadd(P1, P2))] + [ZERO] * (n - 3)

def ext_only(poly):
    return {k_[2]: v_ for k_, v_ in poly.items()}

# ---------------- tree level: O^(0) with two external legs
acc = {}
O1.process1([O1.EXT(E1), O1.EXT(E2), O1.OP_O(0)], [0, 1], inj3(3), 1, O1.PROJ_O, False, acc, st, one_pi=False)
tree = {}
for (den, nx, dots), cf in acc.items():
    num = {(0, (), ()): Fr(cf)}
    for (a, b) in dots: num = O1.pmul(num, dotpoly(a, b))
    O1.padd(tree, num)
tree = ext_only(tree)

# ---------------- one loop, 1PI
acc = {}
O1.process1([O1.EXT(E1), O1.EXT(E2), O1.OP_O(0), W.V3(), W.V3()], [0, 1], inj3(5), Fr(1, 2), O1.PROJ_O, general, acc, st)
O1.process1([O1.EXT(E1), O1.EXT(E2), O1.OP_O(0), W.V4()], [0, 1], inj3(4), -1, O1.PROJ_O, general, acc, st)
O1.process1([O1.EXT(E1), O1.EXT(E2), O1.OP_O(1), W.V3()], [0, 1], inj3(4), -1, O1.PROJ_O, general, acc, st)
pole = O1.pole_of(acc)
print('stats', st)
for nx in sorted(pole): print('vertex pole X^%d: %d monomials' % (nx, len(pole[nx])))

# ---------------- structures built from linearised curvatures f_i = p_i ^ e_i (same i^2 convention as the tree)
def dp(a, b): return ext_only(dotpoly(a, b))
def mul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k_ = tuple(sorted(k1 + k2)); r[k_] = r.get(k_, 0) + v1 * v2
    return {k_: v_ for k_, v_ in r.items() if v_ != 0}
def add(p, q, s=1):
    r = dict(p)
    for k_, v_ in q.items():
        r[k_] = r.get(k_, 0) + s * v_
        if r[k_] == 0: del r[k_]
    return r
def sc(p, s): return {k_: v_ * s for k_, v_ in p.items()}
def f(i, x, y):
    # x^T f_i y with f_i = p_i e_i^T - e_i p_i^T
    p, e = (P1, E1) if i == 1 else (P2, E2)
    return add(mul(dp(x, p), dp(e, y)), mul(dp(x, e), dp(p, y)), -1)
def ff(i, j, x, y):
    # x_a f_i{a m} f_j{b m} y_b  = sum_m (x f_i)_m (y f_j)_m
    pi, ei = (P1, E1) if i == 1 else (P2, E2)
    pj, ej = (P1, E1) if j == 1 else (P2, E2)
    # (x f_i)_m = (x.p_i) e_i_m - (x.e_i) p_i_m
    r = mul(mul(dp(x, pi), dp(y, pj)), dp(ei, ej))
    r = add(r, mul(mul(dp(x, pi), dp(y, ej)), dp(ei, pj)), -1)
    r = add(r, mul(mul(dp(x, ei), dp(y, pj)), dp(pi, ej)), -1)
    r = add(r, mul(mul(dp(x, ei), dp(y, ej)), dp(pi, pj)))
    return r
def sym(g):       # sum over the exchange of the two legs
    return add(g(1, 2), g(2, 1))
S1 = sym(lambda i, j: mul(f(i, U, V), f(j, Wv, Z)))
S2 = sym(lambda i, j: add(add(add(mul(dp(U, Wv), ff(i, j, V, Z)), mul(dp(V, Wv), ff(i, j, U, Z)), -1),
                               mul(dp(U, Z), ff(i, j, V, Wv)), -1), mul(dp(V, Z), ff(i, j, U, Wv))))
f1f2 = add(sc(mul(dp(P1, P2), dp(E1, E2)), 2), sc(mul(dp(P1, E2), dp(E1, P2)), -2))    # f1_{mn} f2_{mn}
S3 = sc(mul(add(mul(dp(U, Wv), dp(V, Z)), mul(dp(U, Z), dp(V, Wv)), -1), f1f2), 2)
S4 = sym(lambda i, j: add(mul(f(i, U, Wv), f(j, V, Z)), mul(f(i, U, Z), f(j, V, Wv)), -1))

def onshell(p):
    bad = {(1, 1), (2, 2), (1, 3), (2, 4)}        # p1^2, p2^2, p1.e1, p2.e2
    return {k_: v_ for k_, v_ in p.items() if not any(pr in bad for pr in k_)}

# the tree vertex must be (a multiple of) S1
ratio = None
keys = set(tree) | set(S1)
for k_ in keys:
    a_, b_ = tree.get(k_, 0), S1.get(k_, 0)
    if b_ == 0 or (ratio is not None and a_ != ratio * b_): ratio = 'MISMATCH'; break
    if ratio is None: ratio = a_ / b_
print('tree vertex = (%s) * S1' % ratio)

def solve(target, basis):
    """exact least-squares-free solve: find c with sum c_i basis_i = target (Gaussian elimination over Q)."""
    keys = sorted(set().union(*[set(b) for b in basis]) | set(target))
    rows = [[b.get(k_, Fr(0)) for b in basis] + [target.get(k_, Fr(0))] for k_ in keys]
    n = len(basis); piv = []; r0 = 0
    for c in range(n):
        pr = next((r for r in range(r0, len(rows)) if rows[r][c] != 0), None)
        if pr is None: continue
        rows[r0], rows[pr] = rows[pr], rows[r0]
        pv = rows[r0][c]; rows[r0] = [x / pv for x in rows[r0]]
        for r in range(len(rows)):
            if r != r0 and rows[r][c] != 0:
                fct = rows[r][c]; rows[r] = [x - fct * y for x, y in zip(rows[r], rows[r0])]
        piv.append(c); r0 += 1
    consistent = all(row[n] == 0 for row in rows[r0:])
    sol = [Fr(0)] * n
    for i, c in enumerate(piv): sol[c] = rows[i][n]
    return consistent, sol, len(piv)

basis = [onshell(s) for s in (S1, S2, S3, S4)]
print('structures: monomials on shell', [len(b) for b in basis])
res = {}
for nx in sorted(pole):
    full = ext_only_pole = pole[nx]
    tgt = onshell(full)
    okc, sol, rank = solve(tgt, basis)
    # how much of the pole is NOT of curvature form before the on-shell/transversality reduction
    okc_off, sol_off, _ = solve(full, [S1, S2, S3, S4])
    print('X^%d: monomials %d, on shell %d; in span of S1..S4 on shell: %s (rank %d), coefficients c1..c4 = %s ; off shell in span: %s'
          % (nx, len(full), len(tgt), okc, rank, [str(x / ratio) for x in sol], okc_off))
    res[nx] = [x / ratio for x in sol]

print()
print('units a/eps, a = g^2 C_A/(16 pi^2); X = 1 - xi; pole of the 1PI vertex relative to the tree vertex S1')
zleg = {0: Fr(5, 3), 1: Fr(1, 2)}
for name, fn in (('vS(D) = c1 + (D-2) c2 + c4  [traceless delta_bd contraction]', lambda c, D: c[0] + (D - 2) * c[1] + c[3]),
                 ('vP(D) = c1 + 2(D-1) c2 + D(D-1) c3 + c4  [full contraction]', lambda c, D: c[0] + 2 * (D - 1) * c[1] + D * (D - 1) * c[2] + c[3])):
    print(name)
    for nx in sorted(res):
        c = res[nx]
        v4 = fn(c, 4); slope = fn(c, 5) - fn(c, 4)
        print('   X^%d: value at D=4: %s ; slope dv/dD at 4: %s ; plus leg %s -> total at D=4: %s'
              % (nx, v4, slope, zleg.get(nx, 0), v4 + zleg.get(nx, 0)))
