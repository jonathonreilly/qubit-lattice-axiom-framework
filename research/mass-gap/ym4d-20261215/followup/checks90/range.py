"""Finite controls for IR90 and UG90, no claim of an infinite Gibbs check."""
from fractions import Fraction as Rat
from itertools import combinations, product
from math import comb, exp, fsum, log
import os
import sys

from controls import peak


def reflected():
    # Four retained spins and two iid half rows of three spins.
    # The third and fourth retained spins are held fixed in the ratio.
    signs = (-1, 1)
    half = list(product(signs, repeat=3))
    ends = list(product(signs, repeat=2))

    def score(x, u, a):
        s, t = x
        h, k = u
        b, c, d = a
        return (4+s*b+h*c)*(5+2*c*t+k*d)*(3-b*d)*(4+s*t*h)

    miss = Rat(0)
    agreements = 0
    for u in ends:
        weights = {x: sum(score(x, u, a)*score(x, u, b)
                          for a, b in product(half, repeat=2)) for x in ends}
        for ref in ends:
            w0 = sum(score(ref, u, a) for a in half)
            law = [Rat(score(ref, u, a), w0) for a in half]
            for new in ends:
                ratios = [Rat(score(new, u, a), score(ref, u, a)) for a in half]
                pred = sum(p*z for p, z in zip(law, ratios))
                assert pred**2 == Rat(weights[new], weights[ref])
                agreements += 1
                miss = max(miss, sum(p*z*z for p, z in zip(law, ratios))-pred**2)
    assert miss > Rat(1, 50)
    print("reflected square ratios", agreements, "wrong shared draw", miss)
    peak()


def connected(vertices, edges):
    if not vertices:
        return False
    seen = {vertices[0]}
    while True:
        more = {u for e in edges if seen.intersection(e) for u in e}-seen
        if not more:
            return set(vertices) == seen
        seen.update(more)


def cell():
    # Direct mask enumeration versus independent graph connectivity recursion.
    m, p = 4, Rat(2, 5)
    a = list(range(m))
    pairs = list(combinations(a, 2))
    exact = Rat(0)
    for state in product((0, 1), repeat=m+len(pairs)):
        nodes = [j for j in a if state[j]]
        edges = [e for e, b in zip(pairs, state[m:]) if b and all(j in nodes for j in e)]
        if connected(nodes, edges):
            exact += p**sum(state)*(1-p)**(len(state)-sum(state))
    con = [Rat(0)]
    for n in range(1, m+1):
        con.append(1-sum(comb(n-1, k-1)*con[k]*(1-p)**(k*(n-k)) for k in range(1, n)))
    rec = sum(comb(m, k)*p**k*(1-p)**(m-k)*con[k] for k in range(1, m+1))
    assert exact == rec
    print("cell connected including nonempty test", exact)

    def levels(z):
        return list(z) + [i+j for i, j in combinations(z, 2)]

    good = levels([2*3**j for j in range(18)])
    bad = levels(range(2, 20))
    assert len(set(good)) == len(good) and len(set(bad)) < len(bad)
    print("levels", len(good), "distinct", len(set(good)), "bad progression", len(set(bad)))
    peak()


def contour(p):
    # With n>=mp/2, (1+exp(-p*n/2))^n-1 <= 2m exp(-p*p*m/4).
    # Pay for smaller n by the binomial lower tail and for each of four neighbors.
    m = int(2400/(p*p))+1
    assert log(m)-p*p*m/4 < -1
    eps = exp(-m*p/8) + 2*m*exp(-p*p*m/4) + 4*exp(-m*p*p)
    assert 0 < eps < 1
    # (2*l+3)^2 starting vertices. Ratio of consecutive terms for l>=4.
    a = 8*eps**(1/36)
    ratio = a*(13/11)**2
    bound = eps + 11**2*a**4/(1-ratio)
    assert 0 < ratio < 1 and 0 < bound < 0.25
    check = fsum((2*l+3)**2*a**l for l in range(4, 21))
    assert check <= (1+1e-14)*bound
    print(f"p={p:g} m={m} bad-cell upper {eps:.3e} contour plus bad {bound:.3e}")


if __name__ == "__main__":
    print("Python", sys.version.split()[0], "nice", os.getpriority(os.PRIO_PROCESS, 0))
    reflected()
    cell()
    for prob in (0.5, 0.2, 0.05):
        contour(prob)
    print("finite controls passed")
    print("resident bytes", peak(), file=sys.stderr)
