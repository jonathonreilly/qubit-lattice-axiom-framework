"""LT48. Exact finite controls, no sampled Wilson input."""
from fractions import Fraction as F
from itertools import product, permutations
from math import prod


def circle(rho, keep, inner=None):
    # Two blocks, with an optional internal mode in block two.
    pi = (rho, 1-rho) if inner is None else (rho, (1-rho)/3, 2*(1-rho)/3)
    idx = range(len(pi))
    def entry(i, l):
        block = (i == 0) == (l == 0)
        b = (F(1) / (rho if i == 0 else 1-rho)) if block else 0
        a = inner or 0
        return 1-keep + keep*((1-a)*b + (a/pi[i] if i == l else 0))
    arcs = {(i, l): entry(i, l) for i, l in product(idx, repeat=2)}
    z = [F(1), keep**2] + ([] if inner is None else [(keep*inner)**2])
    H = sum(z)
    J = {(i, l): pi[i]*pi[l]*v*v/H for (i, l), v in arcs.items()}
    assert sum(J.values()) == 1
    return pi, arcs, J, z


def ratio(rows, arc, perm):
    return prod(arc[x, rows[perm[i]][1]] / arc[x, y] for i, (x, y) in enumerate(rows))


def verify(rho):
    keep, t = 1-F(1, 10**8), F(1, 10)
    pi, arc, J, z = circle(rho, keep, F(3, 4))
    H = sum(z)
    delta = 1-z[1]
    p, c = [sum(x**b for x in z)/H**b for b in (2, 3)]
    assert 2*(H-1)/H**2-2*(p-c) == 2*((H-2)*(H-p*H**2)
                                           + sum(x*(1-x)**2 for x in z))/H**3
    assert H > 2 and p < F(1, 2)
    q = 0
    for b in (2, 3):
        perm = tuple((i+1) % b for i in range(b))
        first = second = bounded = 0
        for rows in product(J, repeat=b):
            prob = prod(J[i] for i in rows)
            w = ratio(rows, arc, perm)
            first += prob*w
            second += prob*w*w
            bounded += prob*(1+w*w)/2*(2*w/(1+w*w))
            if b == 2 and w < t*t:
                q += prob
        assert second == 1 and first == bounded == (p if b == 2 else c)
    for i, j in product(range(len(pi)), repeat=2):
        joint = sum(J[i,y]*J[j,u]*ratio(((i,y),(j,u)), arc, (1,0))
                    for y,u in product(range(len(pi)),repeat=2))
        Kij = sum(arc[i,y]*arc[j,y]*m for y,m in enumerate(pi))
        assert joint == pi[i]*pi[j]*(Kij/H)**2
    # One singleton and one internal block. The leading coefficient is sharp.
    assert abs(q - 2*(H-1)/H**2) < F(1, 10**6)
    assert q > 2*(p-c) > 2/H**2
    assert q >= (2*(1-delta)**2-4*delta/t)/H**2
    for row in J:
        assert ratio((row, row), arc, (1,0)) == 1
    print(f"rho={rho}, H={float(H):.8f}, q={float(q):.8f}, cutoff={float(2*(p-c)):.8f}")


def cycle():
    t, keep = F(1, 100), 1-F(1, 10**6)
    _, arc, J, z = circle(F(1, 2), keep)
    perms = [s for s in permutations(range(4))
             if all((a-b) % 4 != 2 for a, b in enumerate(s))]
    prob = 0
    for rows in product(J, repeat=4):
        if all(ratio(rows, arc, s) <= t**sum(i != j for i,j in enumerate(s)) for s in perms):
            prob += prod(J[i] for i in rows)
    lower = 2*(z[1]/sum(z))**4*(1-16*(1-z[1])/(z[1]**2*t))
    assert prob >= lower > 0
    print(f"C4 all {len(perms)} permutations: probability={float(prob):.8f}, lower={float(lower):.8f}")


if __name__ == "__main__":
    verify(F(1,2))
    verify(F(1,10**9))
    cycle()
