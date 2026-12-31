"""Exact controls for FB310. Run with python3 band310.py."""
from fractions import Fraction as F
from itertools import product

def mul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def cycle(*args):
    p = args[0]
    for a in args[1:]:
        p = mul(p,a)
    return p[0][0]+p[1][1]

def ratio(a):
    r = F(a[0][0]*a[1][1],a[1][0]*a[0][1])
    return max(r, 1/r)

def check(ls):
    H = [[3,1],[1,2]]
    total = [[sum(a[i][j] for a in ls) for j in range(2)] for i in range(2)]
    d = max(map(ratio, ls))
    c1 = c2 = 0
    strict = False
    for a,b,c,e in product(ls,repeat=4):
        old = cycle(a,H,b,H)*cycle(c,H,e,H)*cycle(a,H,e,H)*cycle(c,H,b,H)
        u = cycle(a,H,b,H,c,H,e,H)
        v = cycle(a,H,e,H,c,H,b,H)
        assert old <= d**4*u*v
        strict |= old > u*v
        c1 += u
        c2 += v
    assert c1 == c2 == cycle(total,H,total,H,total,H,total,H)
    return strict

assert not check([[[2,4],[1,2]], [[1,3],[4,12]]])
assert check([[[12,1],[1,11]], [[2,3],[1,2]]])  # dropping charge fails
q = F(14,64)
assert q == F(7,32)
for b in range(2,16):
    n = b-1
    # Tridiagonal majorant on the row sums of disagreement probabilities
    p = [F(0)]*n
    for _ in range(50):
        p = [int(i==0)+(12*p[i]+(p[i-1] if i else 0)+
                     (p[i+1] if i+1<n else 0))/64 for i in range(n)]
        assert p[-1] <= q**(b-2)/(1-q)
    for M in range(1,12):
        for j in range(22):
            x = F(j,21)
            assert 2*M*x**(2*M)*(1-x**b) <= b*(1-x**(2*M))
# A forgotten sign can give table affinity 1 and purity well below 41/50.
x = F(99,100)
assert (1+x*x)/(1+x)**2 < F(41,50)
assert 2*x**2*(1-x) > 0
print("FB310: exact cyclic switch, influence, late loss and adverse controls passed")
