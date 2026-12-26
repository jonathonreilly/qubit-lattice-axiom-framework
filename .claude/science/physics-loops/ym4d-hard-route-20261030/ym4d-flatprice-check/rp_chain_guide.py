"""Row 2132 check, reading C of (EE-a) (GUIDE for scope only; exact LP vertices).
Degree-one RP minorant constant kappa2(a) of 1[x>=-a]1[y>=-a] on [-1,1]^2 by
g = k + A(x+y) + C x y with A, C >= 0 (each term has nonnegative h-weighted mean
under one reflection that splits both cycles). Bilinear g: corner constraints suffice.
Chain for the five cycles meeting a site: a/(1+a) * kappa2(a)^2.
Run: python3 -I rp_chain_guide.py"""
from fractions import Fraction as F
from itertools import combinations


def kappa2(a):
    outs = [(-1, -1), (-1, 1), (-a, 1), (-a, -1), (1, -1), (1, -a)]
    ins = [(1, 1), (-a, -a), (-a, 1), (1, -a)]
    rows = [((1, x + y, x * y), 0) for x, y in outs if x < -a or y < -a or (x, y) in [(-1, -1), (-1, 1), (1, -1)]]
    # boundary corners x = -a belong to J (closed); use x = -a as a limit point of the outside
    rows = [((1, x + y, x * y), 0) for x, y in [(-1, -1), (-1, 1), (-a, 1), (-a, -1)]]
    rows += [((1, x + y, x * y), 1) for x, y in ins]
    rows += [((0, -1, 0), 0), ((0, 0, -1), 0)]
    best = None
    for tri in combinations(rows, 3):
        M = [list(r[0]) + [r[1]] for r in tri]
        # solve 3x3 by Cramer
        def det(m):
            return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
                    + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
        A3 = [[F(v) for v in r[:3]] for r in M]
        d = det(A3)
        if d == 0:
            continue
        sol = []
        for c in range(3):
            Mc = [row[:] for row in A3]
            for i in range(3):
                Mc[i][c] = F(M[i][3])
            sol.append(det(Mc) / d)
        if all(sum(F(r[0][i]) * sol[i] for i in range(3)) <= r[1] for r in rows):
            if best is None or sol[0] > best[0]:
                best = sol
    return best


for a in (F(1, 2), F(655, 1000), F(3, 4), F(9, 10)):
    k, A, C = kappa2(a)
    chain = a / (1 + a) * k * k
    print(f'a={float(a):.3f}: kappa2={float(k):.5f} (A={float(A):.4f}, C={float(C):.4f}); five-cycle chain {float(chain):.5f} vs 1/50')
