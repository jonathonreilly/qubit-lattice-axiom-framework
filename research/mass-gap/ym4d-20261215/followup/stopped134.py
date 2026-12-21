"""Exact finite laws for ST134. Run python3 -B -W error stopped134.py."""
from fractions import Fraction as R
from itertools import product
from math import cosh, log, sqrt


def divergence(f, h):
    return sum((f[i] - h[i])**2 / (2 * (f[i] + h[i])) for i in f)


def examine(f, h):
    assert set(f) == set(h) and min(*f.values(), *h.values()) > 0
    assert sum(f.values()) == sum(h.values()) == 1
    n = len(next(iter(f)))
    def totals(p, w):
        return sum(val for x, val in p.items() if x[:len(w)] == w)
    total = clipped = raw = R(0)
    for x, prob in f.items():
        cost = R(0)
        for i in range(n):
            w = x[:i]
            fp, hp = totals(f, w), totals(h, w)
            z = hp / fp
            F = {y: totals(f, w + (y,)) / fp for y in range(2)}
            H = {y: totals(h, w + (y,)) / hp for y in range(2)}
            d = divergence(F, H)
            b = lambda v: 2 * v / (1 + v)
            drift = b(z) - sum(F[y] * b(z*H[y]/F[y]) for y in F)
            assert drift == 2*z*z/(1+z)**2 * sum((F[y]-H[y])**2/(F[y]+z*H[y]) for y in F)
            assert 0 <= drift <= 4*d
            if R(1,2) <= z <= 2:
                assert drift >= R(4,9)*d
            # Two fresh posterior signs. One reused sign always gives one.
            pair = sum((F[y]+H[y])/2 * sum(a*c*(F[y] if a==1 else H[y]) *
                       (F[y] if c==1 else H[y])/(F[y]+H[y])**2
                       for a,c in product((-1,1),repeat=2)) for y in F)
            assert pair == d < 1
            cost += d
            total += prob * drift
        clipped += prob * min(cost,1)
        raw += prob * cost
    assert total == divergence(f,h)
    assert total <= 6*clipped and clipped <= R(57,4)*total
    return clipped,raw


# Full thermal law of a two-state transfer with eigenvalues 1 and r.
for r in (R(0),R(1,101),R(1,2),R(999,1000)):
    g = 1+r*r
    f = {(i,j): (1+(-1)**(i+j)*r)**2/(4*g) for i,j in product(range(2),repeat=2)}
    v,_ = examine(f,{x:R(1,4) for x in f})
    assert (1-1/sqrt(float(g)))/6 <= float(v)+1e-15
    if r:
        assert sum((1+(-1)**(i+j)*r)**2/4 for i,j in f) != 1
# Suppress a rare bad history only after pricing its probability.
f, h = {}, {}
for x in product(range(2),repeat=7):
    rare = x[0] == 1
    for prob, law in ((R(99,100), f), (R(1,100), h)):
        val = R(1,1000) if rare else R(999,1000)
        for a in x[1:]:
            val *= (prob if a else 1-prob) if rare else R(1,2)
        law[x] = val
clipped, raw = examine(f,h)
assert clipped == R(1,1000) and raw > 5*clipped
assert (1-R(6,550))**2 > R(44,45)
for B,L in product((1,2,5,100,10**6),(2,13,105,1000)):
    v = sqrt(L/B) if L<=B else log(2+L/B)
    k = 8*(sqrt(B*L)+L/log(2+L/B))
    assert k*v-B*(cosh(v)-1) > 2*L
# Direct enumeration of distinct posterior products in (5).
for k in range(2,8):
    for d in (R(0), R(-1,2), R(6,7), R(1)):
        mean = second = R(0)
        for signs in product((-1,1),repeat=k):
            mass = R(1)
            for val in signs:
                mass *= (1+d*val)/2
            price = (1-R(sum(signs),k)**2)/(1-R(1,k))
            mean += mass*price
            second += mass*price**2
        assert mean == 1-d*d
        assert second == (1+R(2,k*(k-1)))*(1-d*d)**2+R(4,k)*d*d*(1-d*d)
        assert second <= 1+R(2,k*(k-1))
        if d == 0:
            assert second > 1 and mean*(1-R(1,k)) != 1
print("ST134: likelihood drift, clipping, signs, normalization and tail controls passed")
