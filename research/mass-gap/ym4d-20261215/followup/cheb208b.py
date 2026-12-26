"""Finite rational checks for CH208b. Run with Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def circle():
    size = 8
    omega = list(product((-1, 1), repeat=size))

    # Positive tilted binary nearest-neighbor weights on the actual cycle.
    def weight(x):
        left = 7 + 2*x[0] - x[1] + 2*x[0]*x[1]
        right = 9 + x[4] + 2*x[5] - x[4]*x[5]
        return left*right*prod(3 + x[t-1]*x[t] for t in range(size))

    w = [weight(x) for x in omega]
    total = sum(w)
    groups = []
    for a in (0, 1):
        fibers = {}
        for i, x in enumerate(omega):
            fibers.setdefault(x[a::2], []).append(i)
        groups.append(list(fibers.values()))

    def pair(f, h):
        return sum(Q(p)*u*v for p, u, v in zip(w, f, h))/total

    def center(f):
        m = pair(f, [1]*len(w))
        return [t-m for t in f]

    def K(f):
        out = [Q(0)]*len(w)
        for partition in groups:
            for block in partition:
                val = sum(w[i]*f[i] for i in block)/(2*sum(w[i] for i in block))
                for i in block:
                    out[i] += val
        return out

    f = center([2*x[0]+x[1]+x[0]*x[1] for x in omega])
    h = center([x[4]+2*x[5]-x[4]*x[5] for x in omega])
    assert pair(f, h) != 0
    assert pair(f, K(h)) == pair(K(f), h)
    assert pair(f, K(f)) < pair(f, f)  # A diagonal does not propagate.
    # The closest support points are three layers apart.
    n = 12
    d = 2
    powers = [h]
    for _ in range(n):
        powers.append(K(powers[-1]))
    assert all(pair(f, g) == pair(f, h) for g in powers[:d+1])
    assert any(pair(f, g) != pair(f, h) for g in powers[d+1:])

    # Polynomial reconstruction by a separate three-term recurrence.
    polys = [h, [2*u-v for u, v in zip(K(h), h)]]
    for _ in range(2, n+1):
        polys.append([4*u-2*v-z for u, v, z
                      in zip(K(polys[-1]), polys[-1], polys[-2])])
    prob = [Q(comb(2*n, n+k)*(1 if k == 0 else 2), 4**n)
            for k in range(n+1)]
    assert sum(prob) == 1
    assert all(sum(p*v[i] for p, v in zip(prob, polys)) == u
               for i, u in enumerate(powers[-1]))
    error = pair(f, h) - pair(f, powers[-1])
    assert error**2 <= 4*pair(f, f)*pair(h, h)*sum(prob[d+1:])**2

    # With a second independent identical cycle, the cross pairing of f
    # in copy one and f in copy two is exactly zero by conditional centering.
    # The positive diagonal return on either cycle cannot stand in for it.
    g = f
    for _ in range(n):
        g = K(g)
    assert pair(f, g) > 0
    assert pair(f, [1]*len(w))*pair(g, [1]*len(w)) == 0


if __name__ == "__main__":
    circle()
    print("CH208b rational binary-circle checks passed.")
