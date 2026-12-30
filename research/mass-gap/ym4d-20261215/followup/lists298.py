"""EL298. Exact finite submeasure, cycle-rank and pool tests."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

# Extraction on a tree with a branch and a two-edge path.
paths = [(0,0,0), (1,0,0), (0,1,0), (1,0,1)]
masses = [F(i,10) for i in (1,2,3,4)]
n = 5
def prob(z):
    return F(prod(comb(n,i) if 0<=i<=n else 0 for i in z), 2**(3*n))
def cells(z):
    a,b,c = z
    return [2*n-a-b, a+n-c, b, c]
raw = {}
success = F(0)
for z in product(range(n+1), repeat=3):
    shifted = [tuple(a+b for a,b in zip(z,u)) for u in paths]
    w = min(map(prob,shifted))
    success += w
    for j,x in enumerate(shifted):
        if not w:
            continue
        raw[x] = raw.get(x,0)+masses[j]*w
        rem = cells(z)
        rem[0] -= 1
        assert min(rem) >= 0
        rem[j] += 1
        assert rem == cells(x)
assert 0 < success < 1 and all(p <= prob(x) for x,p in raw.items())
# Taking the maximum in the overlap would charge positive mass outside support.
assert prob((n+1,0,0)) == 0 < prob((n,0,0))

edges = list(combinations(range(4),2))
def cycle(mask):
    parts = [{i} for i in range(4)]
    for j,(a,b) in enumerate(edges):
        if mask >> j & 1:
            linked = [p for p in parts if a in p or b in p]
            parts = [p for p in parts if p not in linked] + [set.union(*linked)]
    return mask.bit_count()-4+len(parts)
ranks = list(map(cycle,range(64)))
for a,b in product(range(64),repeat=2):
    assert ranks[a]+ranks[b] <= ranks[a|b]+ranks[a&b]
for b,q in product(range(1,21),(F(1,10), F(1,2), F(9,10))):
    alpha = 1/((b+1)*q)
    ps = [comb(b,i)*q**i*(1-q)**(b-i) for i in range(b+1)]
    assert sum(p/(i+1) for i,p in enumerate(ps)) <= alpha
    assert sum(p/(i+1)**2 for i,p in enumerate(ps)) <= 2*alpha**2
print("EL298: tree overlap, cycle dimensions and pool moments OK")
