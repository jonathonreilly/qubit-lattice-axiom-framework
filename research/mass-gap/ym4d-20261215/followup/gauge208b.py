"""Finite diagnostics for AG208b. Python 3 + NumPy. No Gibbs estimates inferred."""
import itertools as it
from fractions import Fraction as Q
import numpy as np

def mul(a, b):
    a0, x, y, z = a
    b0, u, v, w = b
    return np.array([a0*b0-x*u-y*v-z*w, a0*u+b0*x+y*w-z*v,
                     a0*v+b0*y+z*u-x*w, a0*w+b0*z+x*v-y*u])

def inv(a):
    return a * [1, -1, -1, -1]

def unit(a):
    return a / np.linalg.norm(a)

def round_grid(v, d, bits):
    return tuple(x + d*b*((x//d) % 2) for x, b in zip(v, bits))

# Exact survival of a differing coordinate. The squared first moment is
# bounded while the corresponding second moment grows with the number of scales.
for start in range(16):
    law = {(start, start+1): Q(1)}
    for d in (1, 2, 4, 8, 16):
        assert sum(q for (v, w), q in law.items() if v != w) == Q(1, d)
        nxt = {}
        for (v, w), q in law.items():
            for b in (-1, 1):
                p = tuple(round_grid((x,), d, (b,))[0] for x in (v, w))
                nxt[p] = nxt.get(p, 0) + q/2
        law = nxt

rng = np.random.default_rng(208)
one = np.array([1., 0., 0., 0.])
R = 4
vs = list(it.product(range(R+1), repeat=3))
bd = {x for x in vs if 0 in x or R in x}
edges = [(x, tuple(z + int(i == j) for j, z in enumerate(x)))
         for x in vs for i in range(3) if x[i] < R]
gs = {x: unit(rng.normal(size=4)) for x in vs}
flat = {(x, y): mul(gs[x], inv(gs[y])) for x, y in edges}
other = {e: (flat[e] if all(x in bd for x in e)
             else unit(rng.normal(size=4))) for e in edges}
seed = {x: rng.normal(size=4) for x in vs}

def leg(x, y, u):
    a = one
    for i in range(3):
        while x[i] != y[i]:
            z = list(x)
            z[i] += (1 if x[i] < y[i] else -1)
            z = tuple(z)
            a = mul(a, u[x,z] if x < z else inv(u[z,x]))
            x = z
    return a

def gauge(v, u, D, xi):
    m = D.bit_length()-1
    a = np.zeros(4)
    for bits in it.product((-1,1), repeat=3*m):
        p, t = v, one
        for j in range(m):
            z = round_grid(p, 1 << j, bits[3*j:3*j+3])
            t, p = mul(t, leg(p, z, u)), z
        if D == R:
            z = (0,0,0)
            t, p = mul(t, leg(p, z, u)), z
        a += mul(t, xi[p])
    return unit(a)

for D in (2,4):
    for v in sorted(bd)[::3]:
        assert np.allclose(gauge(v, flat, D, seed), gauge(v, other, D, seed))
for x, y in edges[::13]:
    a, b = gauge(x, flat, R, seed), gauge(y, flat, R, seed)
    assert np.linalg.norm(a - mul(flat[x,y], b)) < 1.e-12
    wrong = {v: -z for v, z in seed.items()}
    assert np.linalg.norm(a - mul(flat[x,y], gauge(y, flat, R, wrong))) > 1.99

def action(a, b, l, r):
    return .5*np.linalg.norm(mul(a, r) - mul(l, b))**2

# A common boundary gauge preserves the straight and crossed plaquette costs.
A, B, L, M, Q0, Q1 = [unit(rng.normal(size=4)) for _ in range(6)]
assert abs(action(A, B, L, M)-action(A, mul(mul(inv(Q0), B), Q1),
                                         mul(L, Q0), mul(M, Q1))) < 1.e-12
assert abs(action(A, B, L, M)-action(A, mul(mul(inv(Q0), B), Q1),
                                         mul(L, Q0), M)) > 1.e-5
print("Exact path survival, common wall, flat transport and time gauge passed.")
