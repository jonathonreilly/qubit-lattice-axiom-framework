"""Finite checks of IQ125 in double precision. No Wilson estimate is inferred."""
from collections import defaultdict
from itertools import product
from math import exp, fsum, log, log1p, prod, sqrt

TOL = 2e-10
rows = list(product(range(2), repeat=3))
p = (.017, .41, .5)
lam = (.81, .997, .93)
pi = {x: prod(q if j else 1-q for j, q in zip(x, p)) for x in rows}


def k(j, x, y, neutral=True):
    # A uniform flip on the last bit is averaged in each gap only.
    return prod(1 + l**j * ((a == b)/(q if b else 1-q)-1)
                for a, b, l, q in zip(x, y, lam[:2 if neutral else 3], p))


def Z(j):
    return prod(1+l**j for l in lam[:2])


def actual(P, alpha, B, g, recover):
    u, v = defaultdict(float), defaultdict(float)
    for (a, b), z in P.items():
        u[a] += z
        v[b] += z
    data = [(log(z/(u[a]*v[b])), z) for (a, b), z in P.items() if z]
    I = fsum(z*x for x, z in data)
    D = log(fsum(z*exp(alpha*x) for x, z in data))/alpha
    assert I <= D+TOL and D <= B+TOL
    if recover:
        # Sweep every threshold, including ties.
        total = 0.
        for x, z in sorted(data):
            total += z
            assert total <= exp((x-g)/2)+TOL
        assert I >= g-TOL


def slab(r, h, t):
    L = 2*(r+h)
    g = log(Z(L))
    delta = (r-t)/(L-r)
    alpha = delta/(1+2*delta)
    B = g+(log(Z(2*t))-g)/delta
    w = {x: k(L, x, x) for x in rows}
    F = {(x, y): k(r, x, y)**(1+delta)/(w[x]*w[y])**(delta/2)
         for x, y in product(rows, repeat=2)}
    norm = fsum(pi[x]*pi[y]*z*z for (x, y), z in F.items())
    assert norm <= Z(2*t)+TOL
    nu = {(x, y): pi[x]*pi[y]*k(h, x, y, False)
          for x, y in product(rows, repeat=2) if h or x == y}
    assert abs(fsum(nu.values())-1) < TOL
    c = fsum(z*sqrt(w[x]*w[y]) for (x, y), z in nu.items())
    assert c <= Z(L)+TOL
    rho = {(x, y): z*sqrt(w[x]*w[y])/c for (x, y), z in nu.items()}
    P, coarse = {}, defaultdict(float)
    witness, contracted, missing_seam = [], [], []
    for a, b in product(nu, repeat=2):
        (x, X), (y, Y) = a, b
        d = nu[a]*nu[b]
        z = d*k(r, x, y)*k(r, X, Y)/Z(L)
        P[a, b] = z
        coarse[x[0], Y[1]] += z
        witness.append(z*(z/(rho[a]*rho[b]))**delta)
        contracted.append(d*F[x, y]*F[X, Y])
        missing_seam.append(d*k(r, x, y, False)*k(r, X, Y)/Z(L))
    z = fsum(contracted)
    assert z <= norm+TOL
    assert abs(fsum(witness)-c**(2*delta)*z/Z(L)**(1+delta)) < TOL
    assert log(fsum(witness))/delta <= B+TOL
    assert abs(fsum(P.values())-1) < TOL
    actual(P, alpha, B, g, True)  # Middle rows recoverable on full slabs.
    actual(coarse, alpha, B, g, False)
    # One missing projection preserves total mass but changes the pair.
    assert abs(fsum(missing_seam)-1) < TOL
    assert fsum(abs(u-v) for u, v in zip(missing_seam, P.values())) > .05
    if h == 0:
        a, b = defaultdict(float), defaultdict(float)
        for (x, y), z in P.items():
            a[x] += z
            b[y] += z
        eps = .63
        chosen = [(x, y) for (x, y), z in P.items()
                  if z >= exp(g)*eps**2*a[x]*b[y]]
        assert fsum(P[x, y] for x, y in chosen) >= 1-eps-TOL
        assert fsum(a[x]*b[y] for x, y in chosen) <= exp(-g)/eps+TOL


def controls():
    # Deleted slow modes break (1). A common external coin breaks (3).
    # Erasing every observation gives constant likelihood one.
    mass = fsum(pi[x]*pi[y]*k(10, x, y)**2/Z(20)
                for x, y in product(rows, repeat=2))
    assert mass > exp(-log(Z(20))/2)+.1
    # Independent base rows have g_j=0. A copied fair label contributes
    # positive log moment above the rank-one bound zero.
    copied = {(i, i): .5 for i in range(2)}
    moment = fsum(z*(z/.25)**.2 for z in copied.values())
    assert abs(log(moment)/.2 - log(2)) < TOL and moment > 1
    for S in (64, 256, 1024):
        tau = 4*log(S)
        assert S**3*log1p(exp(-tau)) <= 1/S+TOL
        assert S*log1p(exp(-tau/S**2)) > .68*S
        q = int(S/(12*tau))
        if q:
            assert tau*2*3.142*sqrt(3)*q/S < 1
    # V = (1-eta)U + eta Q for U a perfect uniform copy on n letters.
    # Q is independent uniform, iota=log eta off-diagonal.
    n, eta = 1024, .04
    off = eta*(1-1/n)
    assert off > sqrt(eta/n)
    assert off <= eta+sqrt(eta/n)


if __name__ == '__main__':
    for args in [(8, 0, 3), (8, 2, 7), (12, 4, 4)]:
        slab(*args)
    controls()
    print('IQ125 moments, two seams, projections, tails and controls passed')
