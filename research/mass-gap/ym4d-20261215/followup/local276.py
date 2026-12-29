"""Exact algebra controls for the update bound. No Wilson simulation."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def endpoint():
    # Gram-Schmidt for monomials, independent of the Rodrigues derivation.
    for n in range(14):
        basis, mass = [], Q(0)
        R = Q(1)
        for k in range(n+1):
            v = [Q(r**k) for r in range(n+1)]
            for u, d in basis:
                c = sum(a*b for a, b in zip(u, v)) / d
                v = [a-c*b for a, b in zip(v, u)]
            den = sum(a*a for a in v)
            basis.append((v, den))
            mass += v[0]**2/den
            R *= Q(n-k, n+k+1)
            assert 1-mass == R
            q = [sum(u[0]*u[r]/d for u, d in basis)/mass for r in range(n+1)]
            assert q[0] == 1
            assert sum(a*a for a in q[1:]) == R/(1-R)
        assert R == 0


def chain():
    # Positive binary nearest-neighbor law, with both colors updated in layers.
    length = 7
    rows = list(product((-1, 1), repeat=length))
    mass = [prod(63 if a == b else 1 for a, b in zip(x, x[1:])) for x in rows]
    w = [Q(v, sum(mass)) for v in mass]

    def dot(f, g):
        return sum(p * a * b for p, a, b in zip(w, f, g))

    def project(f, keys):
        num, den = {}, {}
        for p, a, z in zip(w, f, keys):
            num[z] = num.get(z, 0) + p * a
            den[z] = den.get(z, 0) + p
        return [num[z] / den[z] for z in keys]

    def layer(f, i):
        return project(f, [row[i::2] for row in rows])

    def mean(f, g):
        return [(a + b) / 2 for a, b in zip(f, g)]

    def diff(f, g):
        return [a - b for a, b in zip(f, g)]

    def D(f):
        return mean(layer(f, 0), layer(f, 1))

    def mul_cos(f):
        return [2 * a - b for a, b in zip(D(f), f)]

    f = [Q(x[0]) for x in rows]
    g = [Q(x[-1]) for x in rows]
    c = dot(f, g)
    d = length - 1
    # Conditional expectation of the next sign is 31/32 times its predecessor.
    assert c == Q(31, 32)**d
    h = g
    for _ in range(d):
        h = D(h)
        assert dot(f, h) == c
    assert dot(f, D(h)) != c  # Overstated locality.

    k = d - 1
    cheb = [g, mul_cos(g)]
    for _ in range(2, k + 1):
        nxt = [2 * a - b for a, b in zip(mul_cos(cheb[-1]), cheb[-2])]
        cheb.append(nxt)
    v = [(col[0] * (k + 1) + 2 * sum((k + 1 - j) * col[j]
         for j in range(1, k + 1))) / (k + 1)**2 for col in zip(*cheb)]
    assert dot(f, v) == c and dot(v, v) <= 1
    assert dot(v, diff(v, D(v))) <= Q(1, (k + 1)**2)
    assert dot(f, diff(v, g)) == 0
    assert dot(f, diff(v, cheb[1])) != c  # Perturb q(1).

    def sweep(order):
        h, loss, price = f, 0, 0
        for i in order:
            nxt = layer(h, i)
            e = diff(h, nxt)
            q = diff(v, layer(v, i))
            assert dot(e, v) == dot(e, q)
            loss += dot(e, e)
            price += dot(q, q)
            h = nxt
        assert loss + dot(h, h) == dot(f, f)
        assert price <= Q(len(order), (k + 1)**2)
        assert dot(v, diff(h, f))**2 <= price * loss
        return h

    order = [0, 1] * 4
    h1, h2 = sweep(order), sweep(order[::-1])
    assert h1 != h2
    # Ordered list at a unit-circle interpolation variable.
    a = [f]
    for i in order:
        nxt = [[Q(0)] * len(rows) for _ in range(len(a)+1)]
        for r, fr in enumerate(a):
            pf = layer(fr, i)
            nxt[r] = [x+y for x, y in zip(nxt[r], pf)]
            nxt[r+1] = [x+y for x, y in zip(nxt[r+1], diff(fr, pf))]
        a = nxt
    n = len(order)
    co = [dot(h, g) for h in a]
    assert sum(co) == c and co[0] == dot(h1, g)
    assert sum(dot(h, h) for h in a) == 1
    for j in range(1, k+1):
        assert sum(z*r**j for r, z in enumerate(co)) == 0
    R = prod(Q(n-j, n+j+1) for j in range(k+1))
    assert 0 < (c-co[0])**2 <= R/(1-R)
    kf = mean(h1, h2)
    assert (dot(kf, v) - c)**2 <= Q(len(order), (k + 1)**2) < c*c
    assert dot(kf, kf) > 0

    # Initial fields 3 and 4 match partition cells of 1 and 2 respectively.
    # Integrate first over tapes and conditional draws of fields 3 and 4.
    values = []
    for size in (0, 1, 2, length):
        pk = project(kf, [x[:size] for x in rows])
        score = sum(a*b*(x-y)*(s-t) for a, x, s in zip(w, kf, pk)
                    for b, y, t in zip(w, kf, pk))
        assert score == 2 * dot(pk, pk)
        values.append(score)
    assert values == sorted(values) and values[0] == 0 < values[-1]
    assert values[-1] == 2 * dot(kf, kf) != dot(kf, kf)


def missed_spectrum():
    # A single-field translated sum cancels, the paired signal does not.
    bits = (-1, 1)
    assert all(sum((a, -a)) == 0 for a in bits)
    assert sum((a - b)**2 + (-a + b)**2 for a, b in product(bits, repeat=2)) == 16
    # Tiny overlap, and simple constant with positive ratios increasing to one.
    eps = Q(1, 2**24)

    def ret(t):
        return Q(1, 2)**t + eps**2 * Q(3, 4)**t

    assert ret(1) / ret(0) < Q(51, 100)
    assert ret(121) / ret(120) > Q(74, 100)
    for n in (2, 10, 1000):
        ratios = [Q(i, i + 1) for i in range(1, n + 1)]
        assert max(ratios) < 1 and max(ratios) > 1 - Q(1, n)


if __name__ == "__main__":
    endpoint()
    chain()
    missed_spectrum()
    print("Exact locality, ordered projections, partition coupling and controls passed.")
