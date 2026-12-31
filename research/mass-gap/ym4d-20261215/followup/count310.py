"""PC310: exact inequalities and checks with finite rational feature lists."""
from fractions import Fraction as F
from itertools import product
from math import factorial as fac
def test(features, keep):
    # Finite positive crossing, unnormalized throughout.
    ids = range(len(features[0]))
    rr = range(keep)
    pairs = list(product(ids,repeat=2))
    S = {(x,y):sum(a[x]*a[y] for a in features) for x,y in pairs}
    W = {(x,y):sum(a[x]*a[y] for a in features[:keep]) for x,y in pairs}
    l = min(F(W[u],S[u]) for u in pairs)
    assert 0 < l < 1
    L = [{(x,y): F(a[x]*a[y]*S[x,y],W[x,y]) for x,y in pairs}
         for a in features[:keep]]
    assert all(sum(d[u] for d in L)==S[u] for u in pairs)
    for z in L:
        w = sum(z.values())
        m = [sum(z[x,y] for y in ids) for x in ids]
        for x,y in pairs:
            assert l**2*m[x]*m[y] <= w*z[x,y] <= m[x]*m[y]/l**2
    def tr(a,b):  # connector S, one step on each side
        return sum(a[x,y]*S[y,u]*b[u,v]*S[v,x]
                   for x,y,u,v in product(ids,repeat=4))
    def cycle(W):
        A = {(x,y):sum(W[x,u]*S[u,v]*W[v,w]*S[w,y]
                         for u,v,w in product(ids,repeat=3)) for x,y in pairs}
        return sum(A[x,y]*A[y,x] for x,y in pairs)
    K = {(i,j):sum(features[i][x]*S[x,y]*features[j][y]
                      for x,y in pairs) for i,j in product(rr,repeat=2)}
    total = sum(K[i,j]*K[k,j]*K[k,v]*K[i,v] for i,j,k,v in product(rr,repeat=4))
    assert total == cycle(W) and l**4*cycle(S) <= total <= cycle(S)
    assert all(K[i,j]**2 <= tr(L[i],L[j]) <= K[i,j]**2/l**2
               for i,j in product(rr,repeat=2))
    assert sum(tr(a,b) for a in L for b in L) == tr(S,S) > tr(W,W)
    # Missing M leaves a subprobability, even for strictly positive features.
test([[2,3],[4,1],[1,1]],2)
test([[10000,2,1],[1,2000,1],[5,7,3],[0,1,1]],3)
for x in range(6):
    for y in range(6):
        for B in range(8):
            lhs = sum(F((x*y)**i*((5-x)*(5-y))**j,fac(i)*fac(j))
                      for i in range(B+1) for j in range(B+1-i))
            assert lhs == sum(F((x*y+(5-x)*(5-y))**k,fac(k)) for k in range(B+1))
assert 9*(3-1)-24 == -6
print("PC310: factorial, truncation, relative comparison and crossed trace passed")

# Sphere moments in (5), including four nonzero exponents.
from math import prod
def rising(q,n):
    return prod(q+i for i in range(n))
def moment(a):
    return F(prod(rising(F(1,2),v) for v in a),rising(2,sum(a)))
assert moment((1,0,0,0)) == F(1,4)
assert moment((1,1,0,0)) == F(1,24)
for a in product(range(3),repeat=4):
    assert sum(moment(tuple(v+int(j==i) for j,v in enumerate(a))) for i in range(4))==moment(a)
# Shifted kernel and both unary cutoffs on the antipodal rational sphere.
# Use two supported antipodes as a finite control of the entries.
def partial(z,B):
    return sum(F(z**k,fac(k)) for k in range(B+1))
for B in (5,9):
    # beta = 1, no spatial cost, e1 or -e1. Squared shifted lengths 7,3.
    X = ((2,1,1,1),(0,1,1,1))
    dot = lambda x,y: sum(a*b for a,b in zip(x,y))
    a = [partial(6-F(dot(x,x),2),B) for x in X]
    for i,j in product(range(2),repeat=2):
        z = dot(X[i],X[j])
        ans = a[i]*a[j]*partial(z,B)
        terms = sum(prod(F(v**k,fac(k)) for v,k in zip(
            [u*w for u,w in zip(X[i],X[j])], n))
                    for n in product(range(B+1),repeat=4) if sum(n)<=B)
        assert ans == a[i]*a[j]*terms
assert 40-9*2 == 22 and 40-6*2 > 22 and 22-12 == 10
print("PC310: sphere moments and polynomial Gram expansion passed")
