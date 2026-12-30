"""AF303 exact examples, no Wilson integral or continuum extrapolation."""
from fractions import Fraction as F
from itertools import product

def unequal(t, r):
    a, b = [2*z/(1-z*z) for z in (t, r)]
    u, v = [(1+z*z)/(1-z*z) for z in (t, r)]
    return [a,-a,b,-b], [u,u,v,v], (a*a+b*b)/2

def check_pair(t, r, h, j):
    a, u, x = unequal(t,r)
    b, v, y = unequal(h,j)
    z = [i*m for i in u for m in v]
    n = len(z)
    ij = list(product(range(4), repeat=2))
    k = [[(1+a[i]*a[m])*(1+b[j]*b[l]) for m,l in ij] for i,j in ij]
    assert all(sum(row)==n and min(row)>0 for row in k)
    assert all(k[i][i]==z[i]**2 for i in range(n))
    A = sum(z)/n
    D = max(z[i]*z[j]/k[i][j] for i,j in product(range(n),repeat=2))
    G = sum(e/(1-e) for e in [x,y,x*y])
    S = sum(z1**2 for z1 in z)/n-1
    B = sum(z[i]*z[j]*(z[i]*z[j]/k[i][j]-1)
            for i,j in product(range(n),repeat=2))/(n*A)**2
    sub = sum((z[i]-z[j])**2/k[i][j]
              for i,j in product(range(n),repeat=2))/(2*(n*A)**2)
    assert G <= B-sub < B <= D*S/(1+S) <= D-1
    raw = sum((z[i]*z[j]*(z[i]*z[j]-k[i][j])-(z[i]-z[j])**2/2)
              /(D*k[i][j]-1) for i,j in product(range(n),repeat=2))/(n*A)**2
    assert all(D-1-D*e>0 for e in (x,y,x*y))
    assert sum(e/(D-1-D*e) for e in (x,y,x*y)) <= raw <= 1
    for q in range(2,12):
        assert x**q+y**q+(x*y)**q <= bound(D,q)

def bound(D,q):
    n = int(D//(q-1))
    return max(m*((D-1)/(D+m))**q for m in (max(1,n), n+1))

for k in range(3,9):
    check_pair(F(1,k), F(1,k+1), F(1,k+2), F(1,k+4))

for D,q in product([F(11,10),F(7,3),F(10),F(47,2)],range(2,24)):
    values = []
    for m in range(1,30):
        off = F(1,m+D)
        diag = D*off
        assert diag+m*off == 1
        r = diag-off
        assert m*r/(D-1-D*r)==1
        values.append(m*r**q)
    assert max(values)==bound(D,q)
    assert max(values)>bound(D-F(1,1000),q)
print("AF303 unequal diagonals, projected flows and tilted heat checked on examples")
