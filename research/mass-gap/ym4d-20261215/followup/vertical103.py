"""Finite geometry, charge and fundamental-index checks for VT103. Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

def step(v, axis, sign, n):
    return tuple((x+sign*(i==axis)) % n for i,x in enumerate(v))

def sections(n):
    root = (0,)*3
    paths = Counter()
    for w in product(range(6), repeat=4):
        v = root
        seen = {v}
        for k,j in enumerate(w):
            v = step(v,j//2,(-1)**(j%2),n)
            if k < 3 and v in seen:
                break
            seen.add(v)
        else:
            if v == root:
                paths[len(set(j//2 for j in w))] += 1
    return paths

assert sections(6) == sections(8) == {2:24}
assert sections(4) == {1:6,2:24}  # also axial winding
assert 1-2*F(2,5) == F(1,5)
assert F(1,5)-F(2,5)/4 == F(1,10)
assert F(2,5)-2*F(1,8) > F(1,8)
assert 32*F(1,100) < F(1,2)
print("rooted oriented sections at 6, 4", sections(6), sections(4))

# Q8, encoded as signed 1,2,3,4. Its two-dimensional representation
# gives the same second-moment contraction as SU(2).
def mul(a,b):
    s = (1 if a*b > 0 else -1)
    a,b = abs(a),abs(b)
    if a == 1 or b == 1: return s*a*b
    if a == b: return -s
    return (s if (a,b) in ((2,3),(3,4),(4,2)) else -s)*(9-a-b)

def inv(a): return a if abs(a)==1 else -a
def trace(seq):
    t = 1
    for a in seq: t=mul(t,a)
    return 2*t if abs(t)==1 else 0

q = (1,-1,2,-2,3,-3,4,-4)
assert sum(trace([a])**2 for a in q)==len(q)
x=(2,3,4,1)
values = []
for end in (1,-1,3):
    y=(3,4,2,end)
    z=0
    for g in product(q,repeat=4):
        v=1
        for i in range(4):
            v *= 2*trace([g[i], y[i], inv(g[(i+1)%4]), inv(x[i])])
        z+=v
    assert z == len(q)**4 * trace(x)*trace(y)
    values.append(z//len(q)**4)
assert values == [4,-4,0]
print("tube endpoints",values)
