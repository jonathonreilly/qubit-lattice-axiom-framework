"""Exact algebra diagnostics for period98.md. No Wilson approximation."""
from math import prod
from fractions import Fraction as F
from itertools import product, combinations

S = range(3)
def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def mv(A, x):
    return [dot(r, x) for r in A]

def mm(A, B):
    return [[dot(r, c) for c in zip(*B)] for r in A]

def power(A, j):
    M = [[F(i == k) for k in S] for i in S]
    for _ in range(j):
        M = mm(M, A)
    return M

def tr(A):
    return sum(A[i][i] for i in S)

# Stochastic, with three rational orthogonal eigen-directions.
R = [[F(x, 24) for x in row] for row in ((15, 3, 6), (3, 15, 6), (6, 6, 12))]
modes = [(F(1), (1, 1, 1)), (F(1,2), (1,-1,0)), (F(1,4), (1,1,-2))]
for r, v in modes:
    assert mv(R, v) == [r*x for x in v]
b = (1, 2, 3)
def d(j):
    return dot(b, mv(power(R, j), b))

def wedge(j, f, p=0):
    bf = [x*y for x,y in zip(b,f)]
    return sum((r*s)**j * (r**p*dot(b,u)*dot(bf,v)-s**p*dot(b,v)*dot(bf,u))**2 /
               (dot(u,u)*dot(v,v)) for (r,u),(s,v) in combinations(modes,2))

def corridor(j):
    # Enumerate the interior independently of matrix powers.
    C = [[F(0) for _ in S] for _ in S]
    for path in product(S, repeat=j+1):
        w = F(b[path[0]]*b[path[-1]])
        for x, y in zip(path, path[1:]):
            w *= R[x][y]
        C[path[0]][path[-1]] += w
    assert sum(map(sum,C)) == d(j)
    return [[x/d(j) for x in row] for row in C]

f, g = (1,0,-1), (1,-1,1)
for j in (1, 3, 5):
    C = corridor(j)
    mu = list(map(sum, C))
    for t in (F(1,4), F(1,2)):
        P = [[1+t**4*f[x]*f[y]+t**6*g[x]*g[y] for y in S] for x in S]
        A = mm(C,P)
        z = tr(A)
        U = dot(mu,mv(P,mu))
        q = z-U
        assert q > 0  # copying an open pair for the independent read sets q=0
        assert d(j)**2*q == t**4*wedge(j,f) + t**6*wedge(j,g)
        assert d(j)*q != d(j)**2*q
        for ell in (2, 3, 4):
            zell = tr(power(A,ell))
            assert U**ell <= zell <= z**ell
    K = [[R[x][y]/(b[x]*b[y]) for y in S] for x in S]
    full = tr(mm(C,K))/dot(mu,mv(K,mu))
    heat = tr(power(R,j+1))
    assert full == heat*d(j)/d(2*j+1)
    assert full > heat  # omitting the boundary factor fails
    previous = full
    for p in (1, 2, 5):
        h = [v/b[x] for x,v in enumerate(mv(power(R,p),b))]
        Ch = mv(C,h)
        mean = dot(mu,h)
        alpha = mean**2/dot(h,Ch)
        assert alpha == d(j+p)**2/(d(j)*d(j+2*p)) < 1
        mup = [v/mean for v in Ch]
        for feature in [(1,1,1),f,g]:
            cov = dot(feature,mv(C,feature))-alpha*dot(mup,feature)**2
            assert cov*d(j)*d(j+2*p) == wedge(j,feature,p)
        long_ratio = tr(mm(C,K))/(alpha*dot(mup,mv(K,mup)))
        assert long_ratio == heat*d(j+2*p)/d(2*j+2*p+1)
        assert heat < long_ratio < previous
        assert long_ratio*alpha != long_ratio
        previous = long_ratio
    print("corridor", j, "heat", heat, "connected ratio", full, "padded", previous)

# A signed-eigenvalue crossing still gives its even Schatten moment.
W = [[1,3],[3,1]]
for n in (3,4,6):
    cycle = sum(prod(W[p[i-1]][p[i]] for i in range(n))
                for p in product(range(2),repeat=n))
    assert (cycle == 4**n+2**n) == (n%2 == 0)
print("even crossing identity verified, odd control rejected")
