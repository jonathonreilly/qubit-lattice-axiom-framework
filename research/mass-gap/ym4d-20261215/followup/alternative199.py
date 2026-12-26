"""Finite diagnostics for AL199. Standard library, exact arithmetic except logs."""
from fractions import Fraction as R
from itertools import product
from math import atanh, log, prod

H, j, r, n = 8, 4, 2, 3
T = ((R(4, 5), R(1, 5)), (R(1, 3), R(2, 3)))
bits = list(product((-1, 1), repeat=n))
rows = list(product((0, 1), repeat=H))


def circle(x):
    return prod(T[x[k - 1]][x[k]] for k in range(H))


Z = sum(map(circle, rows))
assert Z == 1 + R(7, 15)**H
P = {x: circle(x) / Z for x in rows}


def arm(x, gap=None):
    return x[:r + 1] if gap is None else tuple(
        x[(2*r + gap - k) % H] for k in range(r + 1))


def G(y):
    return (y[0], y[-1]) != (1, 0)


def F(y):
    a, b = 2*y[1]-1, 2*y[2]-1
    return (R(b, 2), a*b, R(b-a, 2))


def mass(m, a):
    return prod((1 + u*v)*R(1, 2) for u, v in zip(m, a))


pa = {y: sum(w for x, w in P.items() if arm(x) == y)
      for y in product((0, 1), repeat=r+1)}
p = sum(w for y, w in pa.items() if G(y))
assert 0 < p < 1


def predictor(x, prefix):
    weights = [(w*mass(F(y), prefix), F(y)[len(prefix)])
               for y, w in pa.items() if y[0] == x and G(y)]
    den = sum(w for w, _ in weights)
    return sum(w*u for w, u in weights) / den if den else R(0)


def second(y, s):
    for i in range(n):
        d = predictor(y[0], s[:i])
        yield (s[i]-d)/(1+abs(d))


def kernel(y):
    return {a: sum(mass(F(y), s)*mass(tuple(second(y, s)), a)
                   for s in bits) for a in bits}


K = {y: kernel(y) for y in pa}
for x in (0, 1):
    probs = [sum(w*K[y][a] for y, w in pa.items() if y[0] == x and G(y))
             for a in bits]
    assert min(probs) == max(probs) > 0
assert all(sum(k.values()) == 1 for k in K.values())
# Substituting a product of field-conditional means loses prefix dependence.
assert any(G(y) and sum(w*a[0]*a[1] for a, w in k.items()) !=
           prod(sum(w*a[i] for a, w in k.items()) for i in (0, 1))
           for y, k in K.items())


def pair(gap, z):
    weights = {}
    for x, w in P.items():
        y, h = arm(x), arm(x, gap)
        if G(y) and G(h):
            weights[y, h] = weights.get((y, h), 0) + w
    total = mean = R(0)
    for (y, h), w in weights.items():
        for a, u in K[y].items():
            for b, v in K[h].items():
                total += w*u*v*prod(1+z*i*k for i, k in zip(a, b))
                mean += w*u*v*sum(i*k for i, k in zip(a, b))/n
    q = sum(weights.values())
    assert p*p <= q <= p
    return total, q, mean/q


far, _, _ = pair(4, R(1, 3))
mid, q, mu = pair(2, R(1, 9))
initial, _, _ = pair(0, R(1, 27))
assert mid**2 <= far*initial and initial <= p*(1+R(1, 27))**n
# Compute the long return a different way via a posterior and all Walsh levels.
walsh = R(0)
for x, y in product((0, 1), repeat=2):
    W = [(arm(u), w) for u, w in P.items() if (u[0], u[j]) == (x, y)]
    h = sum(w for _, w in W)
    f = {a: 2**n*sum(w*K[u][a] for u, w in W if G(u))/h for a in bits}
    coeff = [sum(f[a]*prod(z for z, keep in zip(a, D) if keep)
                 for a in bits)/2**n for D in product((0, 1), repeat=n)]
    noise = sum(c*c*R(1, 3)**k.bit_count() for k, c in enumerate(coeff))
    assert noise**2 <= (sum(f.values())/2**n)**2*sum(v*v for v in f.values())/2**n
    walsh += h*noise
assert walsh == far


def order_two(x, u):
    z = [sum(w for a, w in P.items() if (a[0], a[r], a[j]) == (x, u, y))
         for y in (0, 1)]
    gamma = (R(1, 5), R(4, 5))
    return sum(a*a/g for a, g in zip(z, gamma))/sum(z)**2


eb = max(order_two(y[0], y[-1]) for y in pa if G(y))
assert far**2 <= p*p*eb
rhs = (log(1+1/27)/2-log(1-1/81)/2+(log(1/p)+log(eb)/4)/n)/atanh(1/9)
assert mu <= (log(mid/q)/n-log(1-1/81)/2)/atanh(1/9) <= rhs
# One fair sign reused at the two arms would leave a positive far return
# even when there is no information. Fresh draws give mean product zero.
assert sum(a*b for a, b in product((-1, 1), repeat=2)) == 0
assert sum(a*a for a in (-1, 1)) > 0
# A tiny block can pass the Laplace test and erase the observed return.
rare = R(1, 2**10)
single = R(1, 4)
assert (1-rare)*single > R(1, 5) and rare*(1-rare)*single**2 < R(1, 1000)
assert R(0) < (1-rare)*single   # selected return versus ordinary return
# KL and order two in the random disclosure example, computed from both atoms.
k = 32
m = 2**k
a, c = R(1, k)+R(k-1, k*m), R(k-1, k*m)
assert a+(m-1)*c == 1
assert a*log(a*m)+(m-1)*c*log(c*m) < log(2)
assert m*(a*a+(m-1)*c*c) == 1+R(m-1, k*k) > 2**20
# A single time slab and four reflected images. Dropping the heat charge
# already fails on a marking proportional to the Perron projection.
def mm(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b))
                 for row in a)


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


U = ((R(3, 4), R(1, 4)), (R(1, 4), R(3, 4)))
U7 = U
for _ in range(6):
    U7 = mm(U7, U)
Z8 = tr(mm(U7, U))
Z4 = tr(mm(mm(U, U), mm(U, U)))
for A in [((R(3, 2), R(1, 3)), (R(1, 2), R(1))),
          ((R(1), R(1)), (R(1), R(1)))]:
    AA = mm(A, tuple(zip(*A)))
    long = tr(mm(A, U7))/Z8
    short = tr(mm(AA, AA))/Z4
    assert long**4 <= short*Z4/Z8
# For the second example Z4 > Z8**4.
assert long**4 > short
print("AL199 channel, reflection, Walsh, reference, temporal and adverse controls passed")
