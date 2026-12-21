"""BR128. Exact middle-shell conditioning on a finite Markov control."""
from itertools import product
from fractions import Fraction as F
from math import exp


def check(retention, p):
    prob = [1-p, p]
    def step(x, y):
        return retention*(x==y)+(1-retention)*prob[y]

    # Inner, middle, outer and distant frozen pin
    law = {(i,j,k,l):prob[i]*step(i,j)*step(j,k)*step(k,l)
           for i,j,k,l in product((0,1), repeat=4)}
    def mean(a):
        return sum(law[t]*a[t] for t in law)

    def sq(a):
        return mean({t:v*v for t,v in a.items()})

    def cond(a, keys):
        def group(t):
            return tuple(t[i] for i in keys)
        return {t:sum(law[u]*a[u] for u in law if group(u)==group(t)) /
                sum(law[u] for u in law if group(u)==group(t)) for t in law}

    def pi(a):
        return cond(a,[1,3])

    def bridge(a):
        return cond(a,[0,2,3])

    h0 = {t:t[0]-p for t in law}
    h1 = cond(h0,[1,2,3])
    h2 = cond(h0,[2,3])
    mid = {t:h1[t]-(h0[t]+h2[t])/2 for t in law}
    assert 4*sq(mid) == sq(h0)-sq(h2)
    assert pi(h1)==h1 and bridge(bridge(h1))==bridge(h1)
    first = pi(bridge(h1))
    second = pi(bridge(first))
    inner = lambda a:mean({t:a[t]*h1[t] for t in law})
    assert 0 < sq(h1)-inner(first) <= sq(mid)
    assert inner(first)>inner(second)>=inner(first)**2/sq(h1)
    print("Retention",float(retention),"ratios",float(inner(first)/sq(h1)),
          float(inner(second)/sq(h1)))


for r in (F(2,3),F(99,100)):
    for p in (F(1,2),F(1,10000)):
        check(r,p)
for g in (.001,1.,5.):
    m = 100000
    r = exp(-g/m)
    loss = (1-r*r)/(1+r*r)
    assert abs((1-loss)**m - exp(-g)) < 1e-5
