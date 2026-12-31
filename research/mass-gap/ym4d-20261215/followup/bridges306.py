"""LB306 finite fiber and adaptive gain checks in a noncommutative toy group."""
from fractions import Fraction as F
from itertools import permutations, product
from collections import defaultdict
G = list(permutations(range(3)))
def mul(a,b):
    return tuple(a[i] for i in b)
def prod(seq):
    u = G[0]
    for x in seq:
        u = mul(u,x)
    return u
def score(x):
    return int(x==G[0])-int(x==G[-1])
eps = F(1,9)
law = {(x,h): (1+x*eps*score(prod(h)))/len(G)**3/2
       for x in (-1,1) for h in product(G,repeat=3)}
assert sum(law.values())==1
for missing in range(3):
    marg = defaultdict(F)
    for (x,h),p in law.items():
        marg[x,h[:missing]+h[missing+1:]] += p
    assert set(marg.values()) == {F(1,2*len(G)**2)}
# Choose the last edge by the first answer. A signed source is inferred
# from a complete triple, with either order of the remaining two.
pairs = defaultdict(F)
final = defaultdict(F)
for (x,h),p in law.items():
    i = 1 if h[0][0] else 2
    pairs[x,h[0],h[i]] += p
    final[(h[0],i,h[i],h[3-i]),x] += p
assert len(set(pairs.values())) == 1
gain = 0
for transcript in {h for h,x in final}:
    a,b = [final[transcript,x] for x in (-1,1)]
    gain += (a-b)**2/(a+b)
assert gain == eps**2/3 < 4*eps**2/(1-eps)
# Knowing a product earlier would break the proper-sublist test.
restricted = defaultdict(F)
for (x,h),p in law.items():
    if mul(h[0],h[1])==G[0]:
        restricted[x,h[2]] += p
assert len(set(restricted.values())) > 1
print("LB306 noncommuting fibers, adaptive last position and extra constraint:", gain)
