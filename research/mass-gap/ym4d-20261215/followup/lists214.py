"""PL214. Exact binary gauge and selected-posterior tests. Python 3."""
from fractions import Fraction as F
from itertools import product
from math import prod, sqrt


def cycle_second(n, c):
    # Joint Haar-list laws on a four-cycle, binary link group. Signed plaquette.
    means = [sum(a) / F(n) for a in product((-1, 1), repeat=n)]
    values = [c * prod(row) for row in product(means, repeat=4)]
    return sum(x*x for x in values) / len(values)


for n in (1, 2, 3, 4):
    c = F(3, 5)
    v = cycle_second(n, c)
    assert v == c*c / n**4
    if n > 1:
        # Using one common slot for the whole path would instead yield c²/n.
        assert v != c*c/n
    print("cycle variance", n, v)

# Two cycles with a common edge. Supports have sizes 4, 4 and 6, since the
# two copies of the shared edge cancel in the product character.
p, q = F(1, 3), F(2, 5)
vals = [F(-1), F(0), F(0), F(1)]
second = F(0)
for a in product(vals, repeat=7):
    u, v = prod(a[1:4]), prod(a[4:])
    second += (p*a[0]*u + q*a[0]*v + p*q*u*v)**2
second /= len(vals)**7
assert second == (p*p+q*q)/16 + p*p*q*q/64
assert second != (1+p*p/16)*(1+q*q/16)-1
print("shared edge variance", second)

# Binary endpoints, one four-cycle interior. The planted conditional
# coefficient depends on both ends, changing both posterior marginals.
for t in (F(0), F(2, 5), F(999999, 1000000)):
    a = (-1, 1)
    K = {(x,y): 1+t*x*y for x in a for y in a}
    d = {(x,y): F(2+x-y+x*y, 32) for x in a for y in a}
    # Two slots per link, only the positive-product displays retained.
    B = [prod(row) for row in product(vals, repeat=4)]
    event = [z for z in B if z > 0]
    theta = F(len(event), len(B))
    eps2 = max(x*x for x in d.values()) / (16*theta)
    u = sqrt(eps2 / (1-4*eps2))
    assert eps2 < F(1,16)
    hs = []
    for z in event:
        J = {(x,y): K[x,y]*(1+d[x,y]*z) for x in a for y in a}
        l = {x: sum(J[x,y] for y in a)/2 for x in a}
        r = {y: sum(J[x,y] for x in a)/2 for y in a}
        mass = sum(l.values())/2
        assert mass >= F(1,2)
        h2 = sum((J[x,y]-l[x]*r[y]/mass)**2/(l[x]*r[y])
                 for x in a for y in a)/4
        hs.append(sqrt(h2))
    # Binary centered operator rank one, so HS equals operator norm.
    assert (1-u)*float(t) <= (1+u)*sqrt(sum(h*h for h in hs)/len(hs))+7*u+2*u*u
    assert float(1-t)+1e-15 >= (1-u-2*u*u)/(1+u)*(1-max(hs))
    print("selection", t, theta, max(hs))

# Distinct small overlaps in products do not excuse missing one soft sign.
for L in (10, 100, 1000):
    from math import exp, log
    massive = exp(-3*log(L))
    soft = exp(-log(L)/L**2)
    assert massive < L**-2 and soft > 0.95
    assert (1+massive)*(1+soft)-1 > 0.95
print("controls passed")
