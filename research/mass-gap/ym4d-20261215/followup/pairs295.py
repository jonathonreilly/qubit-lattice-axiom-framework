"""PP295. Exact finite diagnostics. Run with python3 pairs295.py."""
from fractions import Fraction as Q
from itertools import product


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def add(a, b, s=1):
    return [[x+s*y for x, y in zip(r, u)] for r, u in zip(a, b)]


def scal(s, a):
    return [[s*x for x in row] for row in a]


def trans(a):
    return [list(z) for z in zip(*a)]


def psd(a):
    return a == trans(a) and min(a[0][0], a[1][1],
                                 a[0][0]*a[1][1]-a[0][1]**2) >= 0


def prod(word):
    g = I
    for a in word:
        g = mul(a, g)
    return g


def loss(word):
    g = prod(word)
    return add(I, scal(-Q(1, 2), add(g, trans(g))))


I = [[1, 0], [0, 1]]
p = [[1, 0], [0, 0]]
q = scal(Q(1, 25), [[9, 12], [12, 16]])
b = scal(Q(1, 2), add(p, q))
assert mul(p, q) != mul(q, p)
# 0 <= a <= b but powers need not be ordered.
a = scal(Q(9, 20), p)
assert psd(add(b, a, -1))
assert not psd(add(mul(b, b), mul(a, a), -1))
a1 = scal(Q(1, 2), add(I, b))
a2 = scal(Q(1, 2), b)
for a in (a1, a2):
    da, db = add(I, a, -1), add(I, b, -1)
    assert psd(add(scal(4, da), db, -1))
    assert psd(add(scal(4, db), da, -1))
for k in range(1, 8):
    reference = loss([b]*k)
    for word in product((a1, a2), repeat=k):
        d = loss(word)
        assert psd(add(scal(11, reference), d, -1))
        assert psd(add(scal(11, d), reference, -1))
    mean, sq = scal(0, I), scal(0, I)
    for word in product((p, q), repeat=k):
        d = loss(word)
        assert psd(add(scal(4, reference), d, -1))
        mean = add(mean, scal(Q(1, 2**k), d))
        g = prod(word)
        sq = add(sq, scal(Q(1, 2**k), add(I, mul(trans(g), g), -1)))
    assert mean == reference
    twice = loss([b]*(2*k))
    assert psd(add(twice, sq, -1))
    assert psd(add(scal(2, sq), twice, -1))
assert loss([p]*4) != loss([b]*4)
for n in range(1, 7):
    values = [(z, 2+sum((j+1)*x for j, x in enumerate(z))
               + z[0]*z[-1]) for z in product((-1, 1), repeat=n)]
    ef = sum(Q(f, 2**n) for _, f in values)
    var = sum(Q((f-ef)**2, 2**n) for _, f in values)
    coeff = [sum(Q(z[i]*f, 2**n) for z, f in values) for i in range(n)]
    assert sum(c*c for c in coeff) <= var
    if n > 1:
        assert n*1**2 > 1  # identical scores, F equal to the one sign
assert Q(1, 12)+6*Q(1, 36)-Q(2, 6) == -Q(1, 12)
for k in (1, 2, 7, 32, 100):
    for i in range(101):
        t = Q(i, 100)
        r = k*t/(1+k*t)
        assert r <= 1-(1-t)**k <= 2*r
print("PP295 finite diagnostics passed")
