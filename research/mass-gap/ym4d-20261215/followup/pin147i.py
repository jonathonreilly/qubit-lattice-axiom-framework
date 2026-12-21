"""Finite tests for PI147i. No Wilson simulation or continuum input."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isclose, log, prod

SPIN = range(2)
SIGNS = list(product((-1, 1), repeat=3))
S = 12


def close(x, y):
    assert isclose(x, y, rel_tol=1e-9, abs_tol=2e-13), (x, y)


def mul(x, y):
    return [[sum(x[i][k]*y[k][j] for k in SPIN) for j in SPIN] for i in SPIN]


def trace(x):
    return x[0][0]+x[1][1]


def sign_law(x):
    means = ((-3, 5, -6), (6, -3, 2))[x]
    return {z: prod(F(8+t*v, 16) for t, v in zip(z, means)) for z in SIGNS}


def check(T):
    P = [[[1, 0], [0, 1]]]
    for _ in range(S):
        P.append(mul(P[-1], T))
    Z = trace(P[S])
    pin, double, plus, joint = (Counter() for _ in range(4))
    triples = {t: Counter() for t in range(2, S//2+1)}
    paths = []
    for x in product(SPIN, repeat=S):
        w = prod(T[x[i-1]][x[i]] for i in range(S))
        paths.append((x, w))
        pin[x[0]] += w
        double[x[0], x[S//2]] += w
        plus[x[0], x[S//2], x[1]] += w
        joint[x[1], x[-1]] += w
        for t, table in triples.items():
            table[x[0], x[1], x[t]] += w
    assert sum(pin.values()) == Z
    laws = [sign_law(x) for x in SPIN]
    cond = {(x, y, z): sum(plus[x, y, j]*laws[j][z] for j in SPIN)/double[x, y]
            for x, y in product(SPIN, repeat=2) for z in SIGNS}
    one = {(x, z): sum(cond[x, y, z]*double[x, y] for y in SPIN)/pin[x]
           for x in SPIN for z in SIGNS}
    actual = sum(double[x, y]*8*p*p for (x, y, _), p in cond.items())
    reflected = sum(joint[i, j]*8*laws[i][z]*laws[j][z]
                    for i, j in joint for z in SIGNS)
    assert actual == reflected
    assert actual > sum(pin[x]*8*p*p for (x, _), p in one.items())
    prem = {}
    V = F(0)
    for x in SPIN:
        for i in range(3):
            for u in product((-1, 1), repeat=i):
                mass = sum(one[x, z] for z in SIGNS if z[:i] == u)
                mu = sum(one[x, z]*z[i] for z in SIGNS if z[:i] == u)/mass
                prem[x, u] = mu
                V += pin[x]*mass*mu**2/Z
    assert V/2 <= log(actual/Z)
    resid = {(x, y): tuple(sum(laws[y][z]*(z[i]-prem[x, z[:i]]) for z in SIGNS)
                           for i in range(3)) for x in SPIN for y in SPIN}
    odd = {(l, x, r): tuple(a-b for a, b in zip(resid[x, r], resid[x, l]))
           for l, x, r in product(SPIN, repeat=3)}
    mats = [[[sum(T[l][x]*T[x][r]*odd[l, x, r][i] for x in SPIN)
              for r in SPIN] for l in SPIN] for i in range(3)]
    assert all(M[0][1] == -M[1][0] != 0 and M[0][0] == M[1][1] == 0 for M in mats)
    corr = {}
    for t in range(3, S//2+1):
        total = Counter()
        for x, w in paths:
            total[(x[-1], x[0], x[1]), x[t-1:t+2]] += w
        val = -sum(w*sum(a*b for a, b in zip(odd[i], odd[j]))
                   for (i, j), w in total.items())/(3*Z)
        via_matrix = -sum(trace(mul(mul(M, P[t-2]), mul(M, P[S-t-2])))
                          for M in mats)/(3*Z)
        assert val == via_matrix > 0
        corr[t] = val
        j = t-1
        H = triples[j]
        Q = 0.
        for (x, y, z), w in H.items():
            xy = sum(H[x, y, u] for u in SPIN)
            xz = sum(H[x, u, z] for u in SPIN)
            Q += w/Z*log(w*pin[x]/(xy*xz))
        l = j-1
        defect = 0.
        for y, z in product(SPIN, repeat=2):
            p = P[l][y][z]*P[S-l][y][z]/Z
            q = P[l][y][z]**2/trace(P[2*l])
            defect += p*log(p/q)
        assert defect >= -1e-12
        assert 3*val**2/128 <= Q
        assert Q <= log(trace(P[2*l])*sum(T[0])**(S-2*l)/Z)-defect+1e-12
        assert Q > log(trace(P[2*l])/Z)  # Fails without Perron normalization.
    for t in (4, 5):
        assert corr[t]**2 <= corr[t-1]*corr[t+1]
    assert corr[6] >= corr[4]*(corr[4]/corr[3])**2
    ratio = trace(P[2])*sum(T[0])**(S-2)/Z
    assert ratio > 1
    close(log(7*trace(P[2])*sum(T[0])**(S-2)/(7*Z)), log(ratio))
    print("paths", len(paths), "collision", round(actual/Z, 7),
          "odd at 3", round(float(corr[3]), 7))


if __name__ == "__main__":
    for k in (2, 5, 17):
        check([[k, 1], [1, k]])
    print("PI147i finite identities and omitted-pin control passed")
