"""Exact finite checks for PF106. No measured or fitted inputs. Python 3."""
from fractions import Fraction as F
from itertools import product
from math import prod, comb


def mul(a, b):
    r, i, j, k = a
    s, x, y, z = b
    return (r*s-i*x-j*y-k*z, i*s+r*x+j*z-k*y,
            j*s+r*y+k*x-i*z, k*s+r*z+i*y-j*x)


def inv(a):
    r, i, j, k = a
    return r, -i, -j, -k


def adjoint():
    # Simultaneously test the linear and adjoint Laplacians at rational points.
    qs = [tuple(F(int(i == j)) for j in range(4)) for i in range(4)]
    axes = qs[1:]
    qs += [tuple(F(x, 2) for x in a) for a in
           [(1, 1, 1, 1), (-1, 1, -1, 1), (1, -1, -1, -1)]]
    for a, b, r in product(qs, repeat=3):
        def val(z):
            return mul(mul(a, z), mul(b, inv(z)))[0]
        # Along z(s)=r exp(s axis), val is quadratic in cos s and sin s.
        second = sum(2*(val(mul(r, e))-val(r)) for e in axes)
        assert second == -8*(val(r)-a[0]*b[0])
        assert abs(second) <= 8
    for d in range(2, 101):
        weights = [d-1-2*j for j in range(d)]
        assert 3*sum(x*x for x in weights) == d*(d*d-1)
        assert (d*d-1)**2 == max(weights)**2*(d+1)**2
    print("Adjoint Laplacian:", len(qs)**3, "triples. Casimir dimensions 2..100.")


def comparison():
    # A history-dependent binary channel. The next sign bias depends on the last.
    p = F(1, 97)
    eps = [F(1, i) for i in range(3, 10)]
    ys = list(product((-1, 1), repeat=len(eps)))
    law = {}
    for x in (-1, 1):
        law[x] = {y: prod((1 + x*b*s*last)/2 for b, s, last in
                          zip(eps, y, (1,)+y[:-1])) for y in ys}
        assert sum(law[x].values()) == 1
        # Reverse chi square plus one, computed from the actual table.
        harm = sum(1/v for v in law[x].values())/len(ys)**2
        assert harm == prod(1/(1-b*b) for b in eps)
    marg = {y: p*law[1][y]+(1-p)*law[-1][y] for y in ys}
    explained = sum(v*(p*law[1][y]/v-p)**2 for y, v in marg.items())
    ratio = explained/(p*(1-p))
    assert 0 < ratio < 1-1/harm < sum(b*b for b in eps)
    print("History-dependent reverse comparison:", len(ys), "outputs, rare mass", p)
    # Independent binary replicas with fair source. Compute from binomial counts.
    for m in (1, 4, 32, 80):
        b = F(1, 8)
        q = (1+b)/2
        pm = [comb(m, j)*q**j*(1-q)**(m-j) for j in range(m+1)]
        cross = sum(v*(2*j-m) for j, v in enumerate(pm))
        var = sum(v*(2*j-m)**2 for j, v in enumerate(pm))
        assert cross**2/var == m*b*b/(1+(m-1)*b*b)
        assert cross**2/var <= 1-(1-b*b)**m
    # Both single outputs are fair given x, the shared second copy recovers x.
    assert all(y*(x*y) == x for x, y in product((-1, 1), repeat=2))
    print("Paid independent repetitions: 1, 4, 32, 80. Shared-rotation adverse passed.")


def star():
    # Exact finite center-subgroup comparison, not a Haar quadrature.
    # Wall transports +1. Six directions (+1,-1,+2,-2,+3,-3) out of center.
    faces = [(i, j) for i in range(6) for j in range(i) if i//2 != j//2]
    assert len(faces) == 12
    states = [(1,)+u for u in product((-1, 1), repeat=5)]
    spatial = {u: sum(1-u[i]*u[j] for i, j in faces) for u in states}
    for u, v in product(states, repeat=2):
        assert sum((a-b)**2 for a, b in zip(u, v)) <= 40*(spatial[u]+spatial[v])
    # exp(-beta)=1/8. The toy uses the same comparison exponent as (8).
    weight = lambda a: F(1, 8**a)
    c0 = 81
    d0 = sum(weight(c0*spatial[u]) for u in states)/len(states)
    laws, wrong = [], []
    for target in [(1,)*6, (1, 1, 1, -1, 1, 1)]:
        def action(u, g):
            return spatial[u]+2*sum(1-g*x*y for x, y in zip(u, target))
        q = {u: sum(weight(action(u, g)) for g in (-1, 1))/2 for u in states}
        h = sum(weight(c0*(spatial[u]+action(u, g)))
                for u in states for g in (-1, 1))/(2*len(states))
        e = {u: h*weight(c0*spatial[u])/(2*d0) for u in states}
        assert sum(e.values())/len(states) == h/2
        assert all(0 < e[u] <= q[u]/2 for u in states)
        posterior = {u: e[u]/q[u] for u in states}
        mass = sum(q[u]*posterior[u] for u in states)
        laws.append([q[u]*posterior[u]/mass for u in states])
        # Incorrectly constant flag probability would leave the starting law.
        wrong.append([q[u]/sum(q.values()) for u in states])
    assert laws[0] == laws[1] and wrong[0] != wrong[1]
    assert 10**6 > 12*(62*48+4)
    print("Star split:", len(states)**2, "orbit pairs, 2 exteriors. Constant flag adverse passed.")


if __name__ == "__main__":
    adjoint()
    comparison()
    star()
