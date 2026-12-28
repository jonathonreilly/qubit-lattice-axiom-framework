"""AR250. Finite algebra and adverse controls only. Run with Python 3."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, log1p, pi


def multiply(a, b):
    w, x, y, z = a
    p, q, r, s = b
    return (w*p-x*q-y*r-z*s, w*q+x*p+y*s-z*r,
            w*r-x*s+y*p+z*q, w*s+x*r-y*q+z*p)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def conjugate(a):
    return (a[0], -a[1], -a[2], -a[3])


def power(a, n):
    r = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        r = [[dot(x, y) for y in zip(*a)] for x in r]
    return r


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


v = [(F(3, 5), F(4, 5), 0, 0), (0, 0, F(-4, 5), F(3, 5)),
     (F(1, 2), F(-1, 2), F(1, 2), F(1, 2)), (0, -1, 0, 0)]
for a, b, c, d, q in product(v, repeat=5):
    ab, cd = multiply(a, b), multiply(c, d)
    assert dot(add(ab, cd), add(ab, cd)) == 2 + 2*dot(ab, cd)
    o = multiply(q, conjugate(b))
    assert dot(add(a, o), add(a, o)) == 2 + 2*dot(q, ab)

# A common binary record with some discarded records, uniform row law.
# Transition eigenvalue r, posterior noise eigenvalue a, B has eigenvalue a^2.
for r in [F(3, 4), F(19, 20), F(9999, 10000)]:
    a = (3+r)/4
    assert a*a >= 2*r*r/(1+r*r)
    b = [[(1+(-1)**(i+j)*a*a)/2 for j in range(2)] for i in range(2)]
    delta = F(1, 73)
    k = [(1+a)/2, (1-a)/2]
    bg = [[b[i][j]-delta*k[i]*k[j] for j in range(2)] for i in range(2)]
    assert all((1-delta)*b[i][j] <= bg[i][j] <= b[i][j]
               for i in range(2) for j in range(2))
    p = [[(1+(-1)**(i+j)*r)/2 for j in range(2)] for i in range(2)]
    pbg = [[dot(x, y) for y in zip(*bg)] for x in p]
    for n in (2, 3, 7, 19):
        z = trace(power(pbg, n))
        assert (1-delta)**n * (1+r**(3*n)) <= z <= 1+r**n
    # Redrawing the record independently destroys the nonconstant level.
    assert 1 < 1+r**6

# Tail-balancing inequalities at deterministic witness values.
for j in range(9, 38):
    b = 2**(3*j)
    t2 = 2 + 0.01*b**(2/3)
    assert 2*t2 + 0.01*b**(2/3)*t2**0.5 < b

# The positive cube lower and massive upper for truncated product controls.
for e in (12, 16, 20):
    L = 2**e
    tau = 4*log(L)
    j = int(L/(12*tau))
    massless = j**3 * log1p(exp(-2*pi*3**0.5*j*tau/L))
    massive = (2*L+1)**3*exp(-tau)
    assert massless > 0.3*j**3 and massive < 10/L
print("AR250 finite identities, cyclic bounds and adverse controls passed")
