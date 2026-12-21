"""YT131. Exact checks outside Wilson theory of the strip and conditional tail issue."""
from fractions import Fraction as Q
from itertools import product
from math import log

def entropy(p):
    return -sum(float(x)*log(float(x)) for x in p if x)

# A reversible positive binary chain has the required reflected strip law.
def step(x,y):
    return Q(3 if x == y else 1,4)
for k in range(1,6):
    rx = Q(1,2)**k
    P = {}
    for word in product(range(2), repeat=k+1):
        z = Q(1,2)
        for a,b in zip(word, word[1:]):
            z *= step(a,b)
        P[word] = z
    for i in range(2):
        for j in range(2):
            reflected = sum(2*x*y for a,x in P.items() for b,y in P.items()
                            if a[0]==b[0] and a[-1]==i and b[-1]==j)
            direct = Q(1,4)*(1+(1 if i==j else -1)*rx*rx)
            assert reflected == direct
    # A spurious enriched seam copying the endpoint produces a different local law.
    assert Q(1,2) > Q(1,4)*(1+rx*rx)
    assert entropy([(1+rx)/2,(1-rx)/2]) > 0

# Trivial unconditioned tail does not suffice for an exchange.
# Relative to iid uniform signs X_i, the "plane" is all adjacent products.
# One arbitrarily remote sign then recovers X_0, whereas the plane alone
# has the global sign ambiguity. Enumerate all strings, no limiting inference.
for k in range(1,10):
    table = {}
    for x in product((-1,1), repeat=k+1):
        plane = tuple(a*b for a,b in zip(x,x[1:]))
        table.setdefault(plane, []).append((x[-1],x[0]))
        y=x[-1]
        for p in plane:
            y *= p
        assert y == x[0]
    assert all(sum(start for end,start in v)==0 and len(v)==2
               for v in table.values())
print('YT131 reflected joins, false endpoint copy and remote sign recovered')
