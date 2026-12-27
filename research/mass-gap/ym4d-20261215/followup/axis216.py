#!/usr/bin/env python3
"""AX216. Finite identities and controls, no Wilson bound inferred."""
from cmath import exp as cexp
from fractions import Fraction as F
from itertools import product
from math import exp, pi, prod, sqrt


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def power(a, n):
    out = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        out = mul(out, a)
    return out


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def torus():
    # d=2. Read three interior positions in each 4-step slab.
    p = [[F(5, 7), F(2, 7)], [F(2, 7), F(5, 7)]]
    mark = lambda a, b, c: 3*b - 2*(a+c) + a*c
    def weight(word):
        return prod(p[a][b] for a, b in zip(word, word[1:]))
    b = [[sum(weight((i,)+w+(j,))*mark(*w)
              for w in product(range(2), repeat=3)) for j in range(2)] for i in range(2)]
    assert b[0][1] == b[1][0]
    # Compute the uncut periodic ratio by direct path enumeration.
    num = den = F(0)
    for path in product(range(2), repeat=8):
        w = weight(path + (path[0],))
        den += w
        num += w*mark(*path[1:4])*mark(*path[5:8])
    assert 0 < num and den > 1
    assert num/den == trace(power(b, 2))/trace(power(p, 8))
    assert num/den != trace(power(b, 2))  # Missing heat normalization.
    # A finite-p normalized root can undershoot the norm.
    s = F(9, 10)
    empty = [[1, 0], [0, s]]
    ins = [[1, 0], [0, 0]]
    assert trace(power(ins, 4)) < trace(power(empty, 16))
    mid = float(trace(b))/2
    rad = sqrt(float((b[0][0]-b[1][1])**2/4+b[0][1]**2))
    op = abs(mid)+rad
    for count in (2, 4, 32):
        raw = float(trace(power(b, count)))**(1/count)
        assert op-1e-13 <= raw <= 2**(1/count)*op+1e-13


def fields():
    # Noncommuting blocks. A cyclic smear shifts energy by E_left-E_right.
    e = (0., .7, 1.1, 2.4)
    q = [[0, 1, -1, 2], [1, -1, 2, .5], [-1, 2, 1, 1], [2, .5, 1, 0]]
    d = range(len(e))
    def evolve(u):
        return [[cexp(-u*e[a])*(a == b) for b in d] for a in d]
    def field(t):
        return mul(mul(evolve(-1j*t), q), evolve(1j*t))
    def diff(a, b):
        return max(abs(x-y) for u, v in zip(a, b) for x, y in zip(u, v))
    b, c = .13, .26
    qb = mul(mul(evolve(b), q), evolve(b))
    qc = mul(mul(evolve(c), q), evolve(c))
    assert diff(qc, mul(mul(evolve(c-b), qb), evolve(c-b))) < 1e-13
    times = (.2, .51, .69)
    pad = evolve(0)
    smear = evolve(0)
    wrong = evolve(0)
    for u, v in zip(times, (0.,)+times):
        pad = mul(pad, mul(evolve(u-v), q))
        # Finite model, choose M above every energy difference so chi=1.
        for mat, sign in ((smear, -1), (wrong, 1)):
            block = [[q[a][k]*exp(sign*u*(e[a]-e[k])) for k in d] for a in d]
            mat[:] = mul(mat, block)
    vac = [[int(j == 0)] for j in d]
    assert diff(mul(pad, vac), mul(smear, vac)) < 1e-12
    assert diff(mul(pad, vac), mul(wrong, vac)) > .1
    eps, t, u = .04, .3, -.6
    z, w = -eps-1j*t, eps-1j*u
    continued = mul(mul(mul(mul(evolve(z), q), evolve(w-z)), q), evolve(-w))
    middle = mul(mul(field(t), evolve(2*eps)), field(u))
    assert diff(continued, mul(mul(evolve(-eps), middle), evolve(-eps))) < 1e-12
    assert diff(continued, mul(mul(evolve(eps), middle), evolve(eps))) > .01


def controls():
    # An invisible tensor, including a tiny overlap, and a repeated common row.
    for m in (8, 32, 128):
        tiny = F(1, 10**100)
        mu = (1-tiny, tiny)
        for step in (1-F(1,m*m), 1-F(1,m), F(1)):
            p = [[step*(a == b)+(1-step)*mu[b] for b in range(2)] for a in range(2)]
            lag = power(p, m)
            hit = [sum(lag[a][b] for b in range(2) if a == b == 1) for a in range(2)]
            mass = sum(r*u for r, u in zip(mu, hit))
            escape = sum(r*u*(1-u) for r, u in zip(mu, hit))/mass
            assert escape == (1-tiny)*(1-step**m)
            if step == 1-F(1,m):
                assert escape > F(1,2)
            elif step == 1:
                assert escape == 0
            else:
                assert 0 < escape < F(1,m)
            assert trace(power(p, 4)) > 1
    # Distinct continuations of the massless kernel agree outside the cube.
    x, t = 2., .5
    delta = .00001
    value = 1/(x*x+(delta-1j*t)**2)
    assert abs(value-value.conjugate()) < 2e-6
    # Schrödinger evolution has the one-time cone but fails coordinate swap.
    eucl = lambda u, r: exp(-u-r*r/(4*u)) / (4*pi*u)**1.5
    assert abs(eucl(t, x)-eucl(x, t)) > 1e-4
    schr = cexp(-1j*t+1j*x*x/(4*t))/(4j*pi*t)**1.5
    assert abs(schr.imag) > 1e-4


if __name__ == "__main__":
    torus()
    fields()
    controls()
    print("AX216 finite trace, energy shifts, exterior pads and controls passed")
