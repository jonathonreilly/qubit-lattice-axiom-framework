"""Exact finite controls for LT118. Run with Python 3."""
from fractions import Fraction as F
from itertools import product

# At v=4 the first excitation is 1/2 but the full heat exceeds 2.
roots = [F(1)] + [F(1, 2)] * 25
power = lambda k: sum(x**k for x in roots)
assert roots[1]**4 == F(1, 16) and power(4) > 2
for k in range(2, 18):
    assert power(k)-1 <= roots[1]**(k-2)*power(2)

# 2 by 2 spatial torus and three time layers, positive-direction bonds.
V, v, w = 4, 3, F(1, 16)
rows = list(product((0, 1), repeat=V))
def space(a):
    return sum(a[x] != a[x ^ mask] for x in range(V) for mask in (1, 2))
def time(a, b):
    return sum(x != y for x, y in zip(a, b))
T = {(a,b): F(1,4)**(space(a)+space(b))*w**time(a,b)
     for a,b in product(rows, repeat=2)}
for a in rows:
    assert sum(T[a,b] for b in rows if b != a) <= (1+w)**V-1
trace = sum(T[a,b]*T[b,c]*T[c,a] for a,b,c in product(rows,repeat=3))
N = {}
for layers in product(rows, repeat=v):
    mask = tuple(a[x] != b[x] for a in layers for x in range(V)
                 for b in [tuple(a[z ^ k] for z in range(V)) for k in (1,2)])
    mask += tuple(layers[t][x] != layers[(t+1)%v][x]
                  for t in range(v) for x in range(V))
    N[mask] = N.get(mask, 0) + 1
assert set(N.values()) == {2}
assert trace == 2*sum(w**sum(mask) for mask in N)
assert 2 <= trace <= 2*(1+w)**(3*V*v)
assert sum(w**(time(a,b)+time(b,c)+time(c,a))
           for a,b,c in product(rows, repeat=3)) > trace
print("LT118 first excitation, true heat, Ising masks and spatial halves pass")
