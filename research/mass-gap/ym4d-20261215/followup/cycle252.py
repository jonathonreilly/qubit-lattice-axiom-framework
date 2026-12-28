"""Finite controls for CY252. Run with Python 3, standard library only."""
from itertools import product
from math import cos, sin, sqrt, exp, log, comb
from random import Random

rng = Random(252)
one = (1., 0., 0., 0.)


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(x):
    return x[:1] + tuple(-v for v in x[1:])


def dot(x, y):
    return sum(u*v for u, v in zip(x, y))


def dist2(x, y):
    return sum((u-v)**2 for u, v in zip(x, y))


def randq():
    x = [rng.gauss(0., 1.) for _ in range(4)]
    return tuple(v/sqrt(dot(x, x)) for v in x)


def rotate(a, x, b):
    return mul(mul(a, x), inv(b))


bad = False
for _ in range(500):
    x, y, a, b, q = (randq() for __ in range(5))
    old = dot(x, y)
    delta = old - dot(x, rotate(a, y, b))
    comp = old - dot(x, rotate(inv(a), y, inv(b)))
    assert abs(delta+comp) <= 2*(dist2(one, a)+dist2(one, b))+1e-12
    bad |= dist2(mul(q, inv(mul(q, a))), inv(a)) > .1
    lv, lw, zv, zw = (randq() for __ in range(4))
    tree = mul(inv(lv), lw)
    assert dist2(rotate(mul(zv, lv), tree, mul(zw, lw)),
                 mul(zv, inv(zw))) < 1e-25
assert bad  # pointwise inversion does not generally invert relative steps

# Discrete circle analog of the incoming-bond calculation with adjacent pins.
weights = [exp(2*(cos(2*3.141592653589793*i/5)-1)) for i in range(5)]
total = 0.
for a, b, c in product(range(5), repeat=3):
    total += weights[a]*weights[(b-a) % 5]*weights[(c-b) % 5]/125
assert abs(total-(sum(weights)/5)**3) < 1e-12
assert total < sum(weights)/5  # one normalizer for the run would differ

for n in (1, 3, 11, 41):
    err = sum(comb(n, i)*(.25**i)*(.75**(n-i)) for i in range(n//2+1, n+1))
    kl = n*log(4/3)/2
    assert exp(-2*kl)/4 <= err <= (sqrt(3)/2)**n
assert .5**11 < .001 and (.5*1.**11 + .5*0.**11) == .5
for g in (0., .0001, 1.):
    k = 200
    z = exp(-g)
    root = (1+z)/2/(1+z**k)**(1/k)
    assert abs(root-(1+z)/2) <= log(2)/k
assert (1+exp(-1))/2 < .7 < (1+exp(-.0001))/2
print("CY252 paired rotations, tree transport, consecutive integrals and adverse signs passed")
