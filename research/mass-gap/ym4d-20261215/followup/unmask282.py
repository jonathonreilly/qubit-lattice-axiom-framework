"""UR282. Exact small-law tests. Python 3.12, standard library."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

def dot(x,y):
    return (x & y).bit_count() % 2

# Two groups with disjoint output bits. Last chord is unrestricted.
t = F(1, 5)
edges = [1, 2, 4, 8, 16]
def b(z):
    return 4*z.bit_count()
mean = F(0)
for a,c,r in product(range(2),range(2),range(4)):
    cols = (a, 2*c, r)
    mean += sum(t**b(z) for z in range(1,4)
                if (cols[0]*(z&1) ^ cols[1]*((z>>1)&1))==0)
assert mean/16 == (1+t**4/2)**2 - 1

# Four-cycle, two active bits per row, one local parity condition.
rows = list(product(range(2), repeat=2))
paths = list(product(rows, repeat=4))
def raw(x):
    return F(prod((3+int(x[i][j]==x[(i+1)%4][j])+x[i][j])
                  for i in range(4) for j in range(2)))
def norm(a):
    z = sum(a.values())
    return {x:v/z for x,v in a.items() if v}
ordinary = norm({x:raw(x) for x in paths})
def mask(x,color):
    return all(x[i][0] ^ x[i][1] == i%2 for i in range(color,4,2))
def exterior(x,color):
    return x[1-color::2]
def impose(law,color,reverse=False,thin=True):
    table = defaultdict(dict)
    for x in ordinary:
        table[exterior(x,color)][x]=raw(x)
    ans = defaultdict(F)
    for x,w in law.items():
        pred = norm(table[exterior(x,color)])
        filt = {y:v for y,v in pred.items() if mask(y,color)}
        p = sum(filt.values())
        out = pred if reverse else norm(filt)
        # Constants independent of path cancel at final normalization.
        for y,v in out.items():
            ans[y]+=w*v*((1/p if reverse else p) if thin else 1)
    return norm(ans)
even = impose(ordinary,0)
both = impose(even,1)
assert both == norm({x:w for x,w in ordinary.items()
                     if mask(x,0) and mask(x,1)})
assert impose(both,1,True) == even
assert impose(even,0,True) == ordinary
assert impose(even,0,True,False) != ordinary

# Finite choice of a representative per base label. Verify the scalar in (2)
# and the difference between a selected and a masked return.
Q,D = 4,2
chosen = [1,5]  # two base labels with four lifts apiece
masked = [1,2,5,6]
def K(i,j):
    return F(2+(i==j)+(i*j)%3,10)
def powertrace(S,scale):
    return sum(prod(scale*K(x[i],x[(i+1)%4]) for i in range(4))
               for x in product(S,repeat=4))
assert powertrace(chosen,F(D,8)) == powertrace(chosen,F(D,Q)*F(1,2))
assert powertrace(chosen,F(D,8)) < powertrace(masked,F(D,8))

# Dynamic programming for an active group of length four.
cols = [1, 2, 3, 3]
ps = [F(1,3),F(1,7),F(3,5),F(7,8)]
dp = [1,0,0,0]
for v,p in zip(cols,ps):
    dp = [(1-p)*dp[i]+p*dp[i^v] for i in range(4)]
brute = [F(0)]*4
for z in product(range(2),repeat=4):
    syn = 0
    for v,s in zip(cols,z):
        syn ^= v*s
    brute[syn] += prod(p if s else 1-p for p,s in zip(ps,z))
assert dp == brute and sum(dp)==1
print("UR282 passed. Kernel cost, exact two-color conversion, wrong thinning, lifts and tables.")
