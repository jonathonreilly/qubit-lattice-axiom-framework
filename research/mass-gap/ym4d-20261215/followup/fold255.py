"""Finite diagnostics for the three-period argument. No Wilson heat is inferred."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd, log, exp, sqrt, pi


def lattice():
    # Use integer bases. A period can be lost during the next fold.
    s = 64
    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))
    def norm(j):
        return tuple(int(k == 0 or k == j) for k in range(4))
    def diff(v, w, d):
        return tuple(a-d*b for a, b in zip(v, w))
    def determinant(A):
        return sum((-1)**sum(p[k] > p[l] for k in range(4)
                             for l in range(k+1, 4)) *
                   A[0][p[0]]*A[1][p[1]]*A[2][p[2]]*A[3][p[3]]
                   for p in permutations(range(4)))
    for order in permutations((1, 2, 3)):
        basis = [tuple(s*int(k == i) for k in range(4)) for i in range(4)]
        steps = []
        for idx, j in enumerate(order, 1):
            n = norm(j)
            p = gcd(*(dot(n, b) for b in basis))
            pivot = next(v for v in basis if dot(v, n) == p)
            fixed = [diff(v, pivot, dot(v,n)//p) for v in basis if v != pivot]
            assert all(dot(n,v)==0 for v in fixed)
            straight = tuple(p*t//2 for t in n)
            assert dot(n, diff(pivot, straight, 1)) == 0
            if idx == 1:
                assert any(k % s for k in straight)  # wrong old period
            basis = [straight] + fixed
            assert abs(determinant(basis)) == s**4
            t = gcd(*(v[0] for v in basis))
            assert t == s//(2**idx) == p//2
            transverse = [diff(v,straight,v[0]//t) for v in fixed]
            assert all(v[0]==0 and all(x%s == 0 for x in v)
                       for v in transverse)
            assert abs(determinant([(1,0,0,0)] + transverse)) == s**3*2**idx
            steps.append(t)
    print("All six axial orders. Time periods", steps)


def seam():
    # A signed half on a twist. The untwisted square is required.
    perms = tuple(permutations(range(3)))
    bad = False
    for u in perms:
        for a in product((-1,0,1),repeat=3):
            for b in product((-1,0,1),repeat=3):
                left = sum(a[i]*b[u[i]] for i in range(3))**2
                right = sum(x*x for x in a)*sum(x*x for x in b)
                assert left <= right
                if left > sum(x*x for x in a)*sum(b[i]*b[u[i]] for i in range(3)):
                    bad = True
    assert bad
    print("Twisted Cauchy. Keeping twist in square fails")


def info():
    # Symmetric positive stochastic three-state transfer, two slab widths.
    states = range(3)
    T = [[Q(x,10) for x in r] for r in ((7,2,1),(2,6,2),(1,2,7))]
    A = [[[Q(i==j) for j in states] for i in states]]
    for _ in range(24):
        A.append([[sum(A[-1][i][k]*T[k][j] for k in states)
                   for j in states] for i in states])
    Z = [sum(B[i][i] for i in states) for B in A]
    bad = False
    for q,l,w,d in ((1,1,0,0),(1,4,1,3),(2,7,0,3),(3,6,2,0),(3,5,2,1)):
        s = q+l+w+d
        paths = dict()
        for a,x,y,b in product(states,repeat=4):
            paths[a,x,y,b] = A[w][a][x]*A[q][x][y]*A[d][y][b]*A[l][b][a]/Z[s]
        assert sum(paths.values()) == 1
        f = [sqrt(float(A[l][i][i])) for i in states]
        def ref(t):
            h = [sum(float(A[t][i][j])*f[j] for j in states) for i in states]
            b = sum(v*v for v in h)
            return {(i,j):float(A[t][i][j])*f[i]*h[j]/b for i,j in product(states,repeat=2)}
        P,R = ref(w),ref(d)
        chi = sum(float(z)**2/(P[a,x]*R[b,y]) for (a,x,y,b),z in paths.items() if z)
        right = float(Z[2*q]*Z[l]**2/Z[s]**2)
        assert 1-1e-12 <= chi <= right+1e-12
        # A denominator erroneously used twice more can fall below one.
        bad |= float(Z[2*q]*Z[l]**2/Z[s]**4) < chi-1e-12
    # At least one actual slab must detect the extra divisor.
    assert bad
    print("Slab second moments. Wrong extra divisor rejected", bad)


def ratios():
    # Direct two-index traces for the second difference, both orders.
    eig = (Q(1),Q(11,12),Q(2,3))
    K = [[Q(v,16) for v in row] for row in ((1,2,5),(7,3,4),(5,0,1))]
    s,w,m = 31,3,2
    Z = sum(z**s for z in eig)
    def weight(L,d,t):
        return sum(L[i][j]**2 * a**(s-2*d-t) * b**t
                   for i,a in enumerate(eig) for j,b in enumerate(eig))/Z
    D = [[K[i][j]*(b**m-a**m) for j,b in enumerate(eig)] for i,a in enumerate(eig)]
    assert any(a < b for a in eig for b in eig)
    for h in range(0,s-2*w-2*m+1):
        v = weight(D,w+m,h)
        assert v == weight(K,w,h)-2*weight(K,w,h+m)+weight(K,w,h+2*m)
    assert weight(D,w+m,2) != weight(D,w,2)
    print("All finite-ratio second differences. Missing pad rejected")


def controls():
    for L in (1024, 4096, 16384):
        # Independent sign grid. Two opposed cubical bounds suffice.
        c = 4
        fresh = (2*L+1)**3-1
        k = max(1, int(L/(20*(c+1)*log(L))))
        massless = ((2*k+1)**3-1)*log(1+exp(-2*pi*sqrt(3)*k*c*log(L)/L))
        massive = fresh*exp(-2*c*log(L))
        print("Side and inner massless lower, massive upper", L, massless, massive)
        assert log(1+exp(-c*log(L)/L**2)) >= log(2)-c*log(L)/L**2
        assert log(1+exp(-c*log(L)/L**2)) <= log(2)
    assert exp(-1/64**2) > 0.999 and exp(-2) < 0.14


if __name__ == "__main__":
    lattice()
    seam()
    info()
    ratios()
    controls()
