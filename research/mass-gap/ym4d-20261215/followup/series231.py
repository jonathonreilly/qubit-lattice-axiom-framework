"""RS231 exact positive expansion. Python 3 with the standard library."""
from fractions import Fraction as F
from itertools import product

def add(a,b):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,t):
    return [[x*t for x in r] for r in a]
def mul(a,b):
    return [[sum(x*y for x,y in zip(r,s)) for s in zip(*b)] for r in a]

one = [[F(1), F(0)], [F(0), F(1)]]
eps = F(1,97)
xi = 2*eps/(1+eps)
p = F(1,10**30)
original = residual = one
positive = scale(one, 0)
eigen = F(1)
for n in range(1,11):
    x = 1-F(n,10**12)
    k = [[(1-x)*p+x,(1-x)*(1-p)],[(1-x)*p,(1-x)*(1-p)+x]]
    raw = [[k[i][j]*(1+eps*(-1)**(i+n+j)) for j in range(2)]
           for i in range(2)]
    q = scale(raw,1/(1+eps))
    d = add(k,scale(q,-1))
    assert min(sum(add(k,scale(raw,-1)),[]))<0  # omitted normalization
    positive = add(mul(q,original),mul(d,positive))
    original = mul(k,original)
    residual = mul(d,residual)
    assert add(positive,residual)==original
    for i,j in product(range(2), repeat=2):
        assert 0<=residual[i][j]<=xi**n*original[i][j]
        assert 1-xi**n <= positive[i][j]/sum(positive[i])/original[i][j] <= 1/(1-xi**n)
    eigen *= x
    assert original[0][0]-original[1][0]==eigen
assert eigen>1-F(1,10**9)
print("RS231 positive expansion holds despite nearly persistent measured bit")
