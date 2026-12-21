"""UP121 finite diagnostics. Rational circle laws, binary64 log comparisons."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log, prod


def project(p, left, right):
    q = defaultdict(F)
    for (y, x), w in p.items():
        q[left(y), right(x)] += w
    return dict(q)


def info(p):
    a, b = defaultdict(F), defaultdict(F)
    for (y, x), w in p.items():
        a[y] += w
        b[x] += w
    return sum(float(w)*log(w/(a[y]*b[x])) for (y, x), w in p.items())


def circle(r, pi):
    # P = r Id + (1-r)pi has eigenvalues 1,r in units d.
    path, odd, even = {}, defaultdict(F), defaultdict(F)
    for z in product(range(2), repeat=8):
        w = prod(r*(a == b) + (1-r)*pi[b] for a, b in zip(z, z[1:]+z[:1]))
        o, e = z[1::2], z[::2]
        path[o, e] = w/(1+r**8)
        odd[o] += path[o, e]
        even[e] += path[o, e]
    assert sum(path.values()) == 1 and odd == even
    p = project(path, lambda o: o, lambda e: e[0])
    p = {(y, o): w for (o, y), w in p.items()}
    target = project(path, lambda o: 0, lambda e: (e[0], e[2]))
    ds = [info(p)]
    for i in range(1, 6):
        q = defaultdict(F)
        for (o, e), w in path.items():
            a, b = (o, e) if i % 2 else (e, o)
            for y in range(2):
                q[y, b] += p[y, a]*w/odd[a]
        assert sum(q.values()) == 1
        if i % 2:
            joint = defaultdict(F)
            for (y, e), w in q.items():
                joint[0, (y, e[2])] += w
            assert (joint == target) == (i <= 3)
        if i == 1:
            loc = project(q, lambda y: y, lambda e: (e[3], e[0], e[1]))
            assert abs(info(loc)-info(q)) < 1e-12
        p = q
        ds.append(info(q))
    g = lambda t: log(1+r**t)
    assert ds[3] >= g(8)-1e-12
    assert ds[0] <= 2*g(2)+2*g(7)-3*g(8)+1e-12
    factor = float((2*r/(1+r*r))**2) if pi[0] == pi[1] else 1
    assert all(v <= factor*u+1e-12 for u,v in zip(ds,ds[1:]))


for r in (F(1, 4), F(1, 2), F(9, 10)):
    for p in (F(1, 2), F(1, 101)):
        circle(r, (1-p, p))
    c = (r+r**7)/(1+r**8)
    a = (1+c)/2
    b = 257
    err = sum(comb(b,j)*a**j*(1-a)**(b-j) for j in range((b+1)//2))
    assert err <= exp(-b*float(r)**2/2)
    assert 8*err < F(1, 100)
print("UP121: 6 circles, 3 majority tails. Antipodes agree at 1,3 and differ at 5.")
