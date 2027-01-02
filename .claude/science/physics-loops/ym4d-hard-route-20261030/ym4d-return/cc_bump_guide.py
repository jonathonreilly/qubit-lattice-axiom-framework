#!/usr/bin/env python3
"""Guide check for Theorem CC and Theorem BUMP of library/gap-return-fable.md (row 1962).

NOT a proof step. Floats only. The proofs in the note are by hand.

What it does. It builds the bump field of section 5 on a periodic lattice (lazily),
applies a pseudo-random gauge transformation (so the links are not abelian in
appearance), applies the cell-averaged polar block of row 1859 (comb paths that move
first in direction 0, then 1, 2, 3) k times, and compares the plaquettes of the k-th
block field with the hand formula q = 1 - cos(L^(2k) f) inside the box, and q = 0 in
the other planes.

Run: python3 -I cc_bump_guide.py
Pass criterion (written before the first run): every listed difference is below 1e-9.
"""
import math
import random
from functools import lru_cache
from itertools import product


def qmul(a, b):
    return (a[0]*b[0] - a[1]*b[1] - a[2]*b[2] - a[3]*b[3],
            a[0]*b[1] + a[1]*b[0] + a[2]*b[3] - a[3]*b[2],
            a[0]*b[2] - a[1]*b[3] + a[2]*b[0] + a[3]*b[1],
            a[0]*b[3] + a[1]*b[2] - a[2]*b[1] + a[3]*b[0])


def qinv(a):
    return (a[0], -a[1], -a[2], -a[3])


ONE = (1.0, 0.0, 0.0, 0.0)


def run(L, k, f, seed):
    l = L**k
    lam = 4*l
    N = (4*l, 16*l, 8*l, 4*l)          # periods of the fine torus (directions 0..3)

    def clip(x1):
        x1 %= N[1]
        h = N[1]//2
        if x1 <= h:
            return min(x1, lam)
        return lam - min(x1 - h, lam)

    def a2(x):
        return f*clip(x[1]) if (x[2] % N[2]) < lam else 0.0

    @lru_cache(maxsize=None)
    def gauge(x):
        r = random.Random(hash((seed,) + x))
        v = [r.gauss(0, 1) for _ in range(4)]
        n = math.sqrt(sum(c*c for c in v))
        return tuple(c/n for c in v)

    def wrap(x, level):
        return tuple(x[i] % (N[i]//(L**level)) for i in range(4))

    @lru_cache(maxsize=None)
    def link(level, x, mu):
        x = wrap(x, level)
        if level == 0:
            a = a2(x) if mu == 2 else 0.0
            u = (math.cos(a), math.sin(a), 0.0, 0.0)
            xe = list(x); xe[mu] += 1
            return qmul(qmul(gauge(x), u), qinv(gauge(wrap(tuple(xe), 0))))
        y = tuple(L*c for c in x)
        acc = [0.0, 0.0, 0.0, 0.0]
        for t in product(range(L), repeat=4):
            h = ONE
            pos = list(y)
            for d in range(4):                      # comb path Gamma(y, y+t)
                for _ in range(t[d]):
                    h = qmul(h, link(level-1, tuple(pos), d)); pos[d] += 1
            for _ in range(L):                      # straight path of L links
                h = qmul(h, link(level-1, tuple(pos), mu)); pos[mu] += 1
            back = ONE                              # Gamma(y + L e_mu, y + L e_mu + t)
            pos2 = list(y); pos2[mu] += L
            for d in range(4):
                for _ in range(t[d]):
                    back = qmul(back, link(level-1, tuple(pos2), d)); pos2[d] += 1
            h = qmul(h, qinv(back))
            for i in range(4):
                acc[i] += h[i]
        r = math.sqrt(sum(c*c for c in acc))
        return tuple(c/r for c in acc)

    def plaq_q(level, x, mu, nu):
        xm = list(x); xm[mu] += 1
        xn = list(x); xn[nu] += 1
        p = qmul(qmul(link(level, x, mu), link(level, tuple(xm), nu)),
                 qmul(qinv(link(level, tuple(xn), mu)), qinv(link(level, x, nu))))
        return 1.0 - p[0]

    worst_in = 0.0
    worst_other = 0.0
    target = 1.0 - math.cos(l*l*f)
    for z1 in range(3):
        for z2 in range(3):
            Y = (1, z1, z2, 2)
            worst_in = max(worst_in, abs(plaq_q(k, Y, 1, 2) - target))
            for (mu, nu) in ((0, 1), (0, 2), (0, 3), (1, 3), (2, 3)):
                worst_other = max(worst_other, abs(plaq_q(k, Y, mu, nu)))
    return target, worst_in, worst_other


def main():
    ok = True
    for (L, k, f) in ((2, 1, 0.05), (2, 2, 0.03), (3, 1, 0.02), (2, 1, 0.7)):
        target, w_in, w_other = run(L, k, f, 1962)
        good = w_in < 1e-9 and w_other < 1e-9
        ok = ok and good
        print("L=%d k=%d f=%g: hand value 1-cos(L^(2k) f) = %.12f, largest difference "
              "inside the box %.2e, largest q in the other planes %.2e: %s"
              % (L, k, f, target, w_in, w_other, "ok" if good else "FAIL"))
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
