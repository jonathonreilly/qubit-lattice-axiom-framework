"""Finite controls for bin7.md. Python standard library."""
from itertools import product
from math import cos, exp, log, pi, sin, sqrt
from random import Random

rng = Random(701)
beta = 2400
delta = 1/(200*sqrt(beta))


def unit(v):
    s = sqrt(sum(x*x for x in v))
    return tuple(x/s for x in v)


def pair():
    a, b = (unit([rng.gauss(0, 1) for _ in range(4)]) for _ in range(2))
    c = sum(x*y for x, y in zip(a, b))
    b = unit([y-c*x for x, y in zip(a, b)])
    t = rng.random()*delta
    return a, tuple(cos(t)*x+sin(t)*y for x, y in zip(a, b))


def mul(q, r):
    a, b, c, d = q
    w, x, y, z = r
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)


def inv(q):
    a, b, c, d = q
    return a, -b, -c, -d


def trace(a, b, c, d):
    return mul(mul(a, b), mul(inv(c), inv(d)))[0]


def values(face, mask):
    return [trace(*(x[((mask >> i) & 1) ^ j] for i, x in enumerate(face)))
            for j in (0, 1)]


def split_checks():
    for _ in range(256):
        # Two faces sharing link zero with reversed orientation.
        f = [pair() for _ in range(4)]
        g = [pair(), pair(), f[0], pair()]
        for s in (-1, 1):
            for face in (f, g):
                w = [beta*s*sum(values(face, k)) for k in range(16)]
                assert max(w)-min(w) <= 4*beta*delta**2 + 1e-10
                for k in range(16):
                    assert min(w[k ^ h] for h in range(16)) == min(w)
                    assert w[k] == w[k ^ 15]
                    assert 1-exp(min(w)-w[k]) <= 4*beta*delta**2 + 1e-10
                    x, y = values(face, k)
                    a, b = values(face, k ^ 15)
                    assert s*(x-y) == -s*(a-b)
                    assert min(s*x, -s*y) <= 2*delta
            def inactive(k):
                return min(beta*s*sum(values(g, k ^ h)) for h in range(16))
            # Compare with full exchange of f on an odd face.
            x, y = values(f, 0)
            a, b = values(f, 15)
            assert beta*s*(x-y)+inactive(0) == -beta*s*(a-b)+inactive(4)
    print("256 pairs of adjacent faces, both signs and all local exchanges passed")


def coding(n, j):
    # Greedy closure from the stated axial tree, temporal edges and 3 seeds.
    known, faces = set(), []
    for v in product(range(n), range(n), range(n), range(2*j+1)):
        def step(i):
            w = list(v)
            w[i] = w[i]+1 if i == 3 else (w[i]+1) % n
            return tuple(w)
        if v[3] < 2*j:
            known.add((v, 3))
        for i in range(3):
            if v[3] == 0 and not any(v[:i]) and (v[i] < n-1 or not any(v[i+1:])):
                known.add((v, i))
            for k in range(i+1, 4):
                if k < 3 or v[3] < 2*j:
                    faces.append({(v, i), (v, k), (step(i), k), (step(k), i)})
    assert len(known) == n**3*(2*j+1)+2
    while True:
        old = len(known)
        for f in faces:
            if len(f-known) == 1:
                known.update(f)
        if len(known) == old:
            break
    assert len(known) == n**3*(3*(2*j+1)+2*j)
    print("axial recovery", n, j, len(known), "edges")


if __name__ == "__main__":
    assert 48+4*log(3*pi**3/8)+6*log(beta) < beta/16 and 6/beta < 1/16
    r = 24**2*(16/200**2+(2*exp(-beta/32))**(1/6)+4*(2**-90)**(1/6))
    assert r < 1/3 and 6*log(3) > 3
    print("branching upper bound %.8f" % r)
    split_checks()
    for size in [(4, 1), (6, 3), (8, 4)]:
        coding(*size)
