"""Finite algebra checks for CI198, using a nonuniform reversible binary chain."""
from fractions import Fraction as Fr
from itertools import product
from math import fsum, isclose, log


def near(x, y):
    assert isclose(float(x), float(y), rel_tol=1e-10, abs_tol=2e-14), (x, y)


pi = (Fr(2, 5), Fr(3, 5))
rho = Fr(2, 3)
states = range(2)


def k(l, x, y):
    return 1 + rho ** l * (int(x == y) / pi[y] - 1)


def heat(l):
    return log(1 + rho ** l)


def joint(H, r, t):
    law = {(x, u, y): pi[x] * pi[u] * pi[y] * k(r, x, u)
           * k(t, u, y) * k(H-r-t, y, x) / (1 + rho ** H)
           for x, u, y in product(states, repeat=3)}
    assert sum(law.values()) == 1
    return law


def information(H, r, t):
    p = joint(H, r, t)
    def marginal(x, u=None, y=None):
        return sum(w for (a, b, c), w in p.items()
                   if a == x and u in (None, b) and y in (None, c))
    return fsum(float(w) * log(w * marginal(x) /
                               (marginal(x, u) * marginal(x, y=y)))
                for (x, u, y), w in p.items() if w)


def check_rows():
    for H in (8, 11, 16):
        c = {l: fsum(float(pi[x] * pi[y] * k(l, x, y) * k(H-l, y, x)
                          / (1 + rho ** H)) * log(k(l, x, y))
                     for x, y in product(states, repeat=2))
             for l in range(1, H+1)}
        assert all(c[l] > c[l+1] for l in range(1, H))
        assert all(c[l] + c[l+2] > 2*c[l+1] for l in range(1, H-1))
        for t in range(2, H//2+1):
            R = t//2
            for r in range(1, H-t):
                B = H-r-t
                a = min(r, B)
                q = information(H, r, t)
                near(q, c[t] - c[t+r] + c[H] - c[H-r])
                assert q + 1e-13 >= min(1, a/R) * information(H, R, t)
                assert q <= (a / (t-R)) * (heat(2*R) - heat(H)) + 1e-13
                if a >= t:
                    assert q <= heat(2*t) - heat(H) + 1e-13
                if r+t == H//2 and r <= t:
                    assert heat(2*t) - heat(H) <= (2*r/t)*(heat(2*R)-heat(H))
                # Compare the unsplit integral to the exact triple law.
                norm = fsum(float(pi[x]) * float(k(H, x, x) * k(2*B, x, x))**(1/3)
                            * fsum(float(pi[u] * k(r, x, u))
                                   * float(k(2*t, u, u))**0.5
                                   for u in states)**(2/3) for x in states)
                ws = 3 * (log(norm) - heat(H))
                assert q <= ws + 1e-13 <= heat(2*t) + heat(2*B) - 2*heat(H) + 2e-13


def check_reflection():
    # The two arcs have a common endpoint at 2R+t=H.
    H, R, t = 8, 2, 4
    trans = [[(1-rho)*pi[j] + rho*int(i == j) for j in states] for i in states]
    def weight(path):
        z = Fr(1)
        for i in range(H):
            z *= trans[path[i-1]][path[i]]
        return z
    paths = [(x, weight(x)) for x in product(states, repeat=H)]
    z = sum(w for x, w in paths)
    paths = [(x, w/z) for x, w in paths]
    def cond(path_fn, key):
        num, den = {}, {}
        for x, w in paths:
            y = key(x)
            num[y] = num.get(y, 0) + w * path_fn(x)
            den[y] = den.get(y, 0) + w
        return {u: num[u]/den[u] for u in num}

    # Repeated perfect signs share the same field, with degenerate private coins.
    # The full prefix predicts every later sign exactly.
    def sign(x):
        return 2*x[R]-1
    p = cond(sign, lambda x: x[0])
    qp = cond(sign, lambda x: (x[0], x[R+t]))
    assert p[1] != sum(k(R, 1, u)*pi[u]*(2*u-1) for u in states)
    loss = sum(w*(qp[x[0], x[R+t]]-p[x[0]])**2 for x, w in paths)
    def residual(x):
        return sign(x)-p[x[0]]
    ret = []
    for l in range(H-2*R+1):
        ret.append(sum(w * residual(x) * residual(
            tuple(x[(2*R+l-i) % H] for i in range(R+1))) for x, w in paths))
    assert ret[0] <= 1 and all(v > 0 for v in ret)
    assert all(b*b <= a*c for a, b, c in zip(ret, ret[1:], ret[2:]))
    q = information(H, R, t)
    assert ret[t]**2 <= loss <= 2*q
    # Erasing all earlier signs would charge the same residual repeatedly.
    assert 256 * ret[t]**2 > 2*q


if __name__ == "__main__":
    check_rows()
    check_reflection()
    print("CI198 finite rows, reflection and prefix controls passed")
