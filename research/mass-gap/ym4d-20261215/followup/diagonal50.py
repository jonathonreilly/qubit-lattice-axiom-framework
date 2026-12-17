"""JD50. Paired integer levels and independent prescriptions, no field sampling."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import factorial

def profiles(values):
    return tuple(min(abs(x-y) for j, y in enumerate(values) if i != j)
                 for i, x in enumerate(values))

def weight(values):
    den = 1
    for k in profiles(values):
        den *= (1+k)**2
    return F(1, den)

def repeated_cost(v,n):
    base = tuple(range(n))
    vertices = tuple(product(base, repeat=2*v))
    total = F(0)
    for times in product(base, repeat=v):
        t = [i for i in times for _ in range(2)]
        ca, cab = F(0), F(0)
        for x in vertices:
            a = weight([i+j for i,j in zip(t,x)])
            b = weight([i-j for i,j in zip(t,x)])
            ca += a
            cab += a*b
        total += ca*cab
    return total/n**(5*v)

for n in (2,3,5):
    v = 1
    a = F(sum(weight(x)*weight(x) for x in product(range(n),repeat=2)), n*n)
    b = F(sum(weight(x) for x in product(range(n),repeat=2)), n*n)
    assert repeated_cost(v,n) == a*b
    independent = sum(weight((t+x,u+y))*weight((t-x,u-y))*weight((t+z,u+w))
                      for t,u,x,y,z,w in product(range(n), repeat=6))/n**6
    assert independent != a*b
    print("v=1 n, shared time, independent times", n, a*b, independent)
for v,n in ((2,3),(3,2)):
    print("v,n, three-list exact moment", v,n,repeated_cost(v,n))

def matchings(indices):
    if not indices:
        yield ()
        return
    for i in range(1,len(indices)):
        for rest in matchings(indices[1:i]+indices[i+1:]):
            yield ((indices[0],indices[i]),)+rest

for v in range(1,7):
    # A and B have the same matching. Check the full distribution
    # of prescribed time coincidences and ranks of cross-pair constraints.
    pairs = [(i,i+1) for i in range(0,2*v,2)]
    counts = Counter()
    for graph in matchings(list(range(2*v))):
        colors = list(range(v))
        internal = 0
        for a,b in graph:
            i,j = a//2,b//2
            internal += (i==j)
            u,w = colors[i],colors[j]
            colors = [u if t==w else t for t in colors]
        rank = v-len(set(colors))
        assert 2*rank >= v-internal
        counts[internal,rank] += 1
    total = sum(counts.values())
    assert total == factorial(2*v)//(factorial(v)*2**v)
    for b in range(v+1):
        selected = sum(c*factorial(k)//factorial(k-b)
                       for (k,r),c in counts.items() if k>=b)
        p = F(selected*factorial(v-b),total*factorial(v))
        predicted = F(1)
        for j in range(b):
            predicted /= 2*(v-j)-1
        assert p == predicted
    print("v, total, minimum rank with no internal pairs", v,total,
          min((r for k,r in counts if not k),default=None))
