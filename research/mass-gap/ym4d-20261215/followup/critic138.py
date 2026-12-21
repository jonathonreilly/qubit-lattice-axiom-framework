"""Exact finite diagnostics for CN138. No Wilson trajectory or sampled data."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial


def curvature():
    # An antipodal stencil tests the derivatives at U=e0, along e1.
    # It is not asserted to be a fine covering of the sphere.
    nodes = [(s, 0, 0, 0) for s in (-1, 1)]
    for k, s in product(range(1, 4), (-1, 1)):
        n = [0]*4
        n[k] = s
        nodes.append(tuple(n))
        n[k] = F(4*s, 5)
        for a in (-1, 1):
            n[0] = F(3*a, 5)
            nodes.append(tuple(n))
    assert all(sum(x*x for x in n) == 1 for n in nodes)
    assert all(tuple(-x for x in n) in nodes for n in nodes)
    # At gamma=5, shifted weights are q^k, q=exp(-1), k integer.
    k = [int(5*(1-n[0])) for n in nodes]
    assert all(e == 5*(1-n[0]) for e, n in zip(k, nodes))
    # Differentiate log sum exp(5(n-e0).U) at U=(sqrt(1-x^2),x,0,0).
    # The first derivative vanishes by reflection. Cross-check coefficients.
    den = [0]*11
    direct = [F() for _ in den]
    for n, e in zip(nodes, k):
        den[e] += 1
        direct[e] += 25*n[1]**2 + e
    assert all(sum(n[1] for n, j in zip(nodes, k) if j == e) == 0 for e in range(11))
    # Covariance numerator written via two independent draws, plus chart term.
    cross = [F() for _ in range(21)]
    diag = [F() for _ in range(21)]
    for (n, i), (m, j) in product(zip(nodes, k), repeat=2):
        cross[i+j] += F(25, 2)*(n[1]-m[1])**2 + 5*(1-n[0])
    for i, j in product(range(11), repeat=2):
        diag[i+j] += den[i]*direct[j]
    assert diag == cross
    lo = sum(F((-1)**i, factorial(i)) for i in range(16))
    hi = lo + F(1, factorial(16))
    def ev(coeff, q):
        return sum(c*q**i for i, c in enumerate(coeff))
    lower = ev(direct, lo)/ev(den, hi)
    upper = ev(direct, hi)/ev(den, lo)
    assert F(7, 2) < lower <= upper < F(18, 5)
    assert upper < 5  # omitting the varying log normalizer gives 5
    # The wrong emitted label -e0 at U=e0 lies outside the stated chart.
    assert upper - 10 < 0
    # Two polar nodes alone have zero tangent variance and tiny curvature.
    assert 10*hi**10 < F(1, 1000)
    assert min(sum((a-b)**2 for a,b in zip(n,m)) for n,m in combinations(nodes, 2)) > F(1, 500)
    code = {n: tuple(round(125*x) for x in n) for n in nodes}
    assert len(set(code.values())) == len(nodes)
    # A common binary marginal on two labels. Collapsing both raises affinity.
    joint = {(a,b): F(1,2) if a == b else F() for a,b in product(nodes[:2], repeat=2)}
    def collapse(mapping):
        law = {}
        for (a,b), p in joint.items():
            pair = mapping[a], mapping[b]
            law[pair] = law.get(pair, F()) + p
        return law
    assert sorted(collapse(code).values()) == sorted(joint.values())
    assert collapse({n: 0 for n in nodes}) == {(0,0): F(1)}


def seam():
    # One whole box at potential 1 in an open 3-by-3-by-3-by-3 block array.
    # Every nonzero crossing is on one of the eight incident seams.
    for h in (2, 3, 4):
        L = 3*h
        def potential(x):
            return int(all(h <= i < 2*h for i in x))
        def shift(x,d):
            return x[:d]+(x[d]+1,)+x[d+1:]
        v = {}
        corners = norm = 0
        for x in product(range(L), repeat=4):
            for d in range(4):
                if x[d]+1 == L:
                    continue
                value = potential(shift(x,d))-potential(x)
                v[x,d] = value
                norm += value*value
                if (x[d]+1)%h == 0 and all(x[j]%h == 0 for j in range(4) if j != d):
                    corners += value*value
        for (x,d), value in v.items():
            for j in range(d):
                if x[j]+1 == L:
                    continue
                assert value+v[shift(x,d),j]-v[x,j]-v[shift(x,j),d] == 0
        assert corners == 8 and norm == h**3*corners
        # A display at beta/h realizes beta/h^4 on this mode, beta/h^2 loses a factor h.
        assert F(corners,h) == F(norm,h**4) > F(corners,h*h)


if __name__ == "__main__":
    curvature()
    seam()
    print("CN138 rational derivative, missing normalization, coding and seam controls passed")
