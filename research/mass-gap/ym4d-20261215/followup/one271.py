"""LP271. Finite kernel comparison and explicit failure without positivity."""
from fractions import Fraction as F
from itertools import product

def gram(v, w):
    return sum(x*y for x,y in zip(v,w))

def form(v, k):
    return sum(x*y*k[i][j] for i,x in enumerate(v) for j,y in enumerate(v))

# Two different latent variables and a nontrivial positive kernel on them.
b = [[1,2],[4,1],[3,7],[6,3]]
h = [[2,1],[1,3]]
B = [[sum(x[i]*y[j]*h[i][j] for i,j in product(range(2),repeat=2))
      for y in b] for x in b]
basis = [[1,1,1,1],[-1,1,-1,1],[1,1,-1,-1],[1,-1,-1,1]]
K = [[sum(w*a[i]*a[j] for w,a in zip([8,2,1,1],basis))/F(12)
      for j in range(4)] for i in range(4)]
assert min(min(row) for row in K)>0
L = [[x*y for x,y in zip(row,brow)] for row,brow in zip(K,B)]
for mu in [F(-1),F(-1,3),F(0),F(3,5),F(1)]:
    f = [x-mu for x in basis[1]]
    m = min(sum(x*x*v[j] for x,v in zip(f,b))/sum(v[j] for v in b) for j in range(2))
    rhs = form([x*x for x in f],B)
    assert rhs >= m*m*sum(map(sum,B)) > 0
    assert form(f,L) >= F(1,12)*rhs
    for v in product(range(-1,2), repeat=4):
        assert form(v,K) >= F(1,12)*gram(v,f)**2
        assert form(v,L) >= F(1,12)*form([x*y for x,y in zip(f,v)],B)
# Pointwise positivity alone does not give the Schur comparison.
bad = [[1,9],[9,1]]
assert form([1,-1],bad)<0
for r,t in product([F(1,10**8), F(2,3), F(1)], [2,8,64]):
    a = r**t
    eps = (1-(1+a*a)/(1+a)**2)/2
    assert eps >= a/(2*(1+a)) >= a/4
print("Kernel and latent comparisons, positivity defect and thermal lower passed")
