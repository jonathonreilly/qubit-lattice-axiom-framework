"""Small proof diagnostics for AT251, no gauge simulation."""
from itertools import combinations, product
from math import exp, pi, sqrt
from cmath import exp as cexp
from fractions import Fraction as F

def diagonal():
    s = 8
    def key(i, j):
        return ((i+j) % (2*s), (i-j) % (2*s))
    points = [(i,j) for i in range(2*s) for j in range(s)]
    assert len(set(key(*x) for x in points)) == 2*s*s
    bad = 0
    for r in range(2*s):
        def flip(i, j):
            return j+r, i-r
        for i,j in points:
            d = (i-j) % (2*s)
            if (d-r) % s == 0:
                assert key(*flip(i,j)) == key(i,j)
                assert key(*flip(i+1,j)) == key(i,j+1)
                assert key(*flip(i+1,j+1)) == key(i+1,j+1)
            if (d-r) % s == s//2:
                bad += tuple(q%s for q in flip(i,j)) != (i%s,j%s)
            # An ai face on d has interval d, an aj face on d has interval d-1.
            for a in (0,1):
                n = (d-a) % (2*s)
                e = (-1)**(n+a)
                assert e == (-1)**d
                assert e == F((-1)**d-(-1)**(d+1),2)
                assert (key(*flip(i,j))[1]-(1-a))%(2*s) == (2*r-1-n)%(2*s)
            assert -(-1)**d != (-1)**d   # wrong sign on second base
    assert bad > 0
    print('Two diagonal planes fixed, ordinary torus moves', bad, 'tested points')

def cycle():
    for s in range(1,6):
        for sig in product((-1,1),repeat=2*s):
            v = sig
            for r in range(1,s):
                v = tuple(v[i] if (r-i-1)%(2*s)<s else -v[(2*r-1-i)%(2*s)]
                          for i in range(2*s))
                assert v[:r+1] == tuple(sig[0]*(-1)**i for i in range(r+1))
            v = v[:s]+tuple(-x for x in reversed(v[:s]))
            assert all(v[i] == sig[0]*(-1)**i for i in range(2*s))
    # An exact Gram-product example for the two reflected doubles.
    def mm(a,b):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    def trace(v):
        a = [[1,0],[0,1]]
        for x in v:
            a = mm(a,[[1,2],[3,5]] if x>0 else [[1,3],[2,5]])
        return a[0][0]+a[1][1]
    for v in product((-1,1),repeat=8):
        left,right = v[:4], v[4:]
        double = lambda x: x+tuple(-p for p in reversed(x))
        assert trace(v)**2 <= trace(double(left))*trace(double(right))
        assert trace(v) <= trace((1,-1)*4)
    assert trace((1,)*8) < trace((1,-1)*4)
    print('All sign words through length 10, exact cycle products through 8')

def repair():
    axes = range(4)
    ori = list(combinations(axes,2))
    def prod(xs):
        ans = 1
        for x in xs:
            ans *= x
        return ans
    a = dict(zip(ori,[2,-3,1,-4,-2,6]))
    assert sum(a.values()) == 0
    discrepancy = 0
    for q in product((0,pi,0.81),repeat=4):
        z = [cexp(1j*x) for x in q]
        m = [(1+x)/2 for x in z]
        M = {A:prod(m[j] for j in axes if j not in A) for A in ori}
        w = {A:M[A]*a[A] for A in ori}
        u = {A:M[A].conjugate()*w[A] for A in ori}
        discrepancy = max(discrepancy,abs(sum(u.values())))
        R = [0j]*4
        for A in ori:
            p = 1
            for B in ori:
                if A == B:
                    continue
                for j in axes:
                    if j not in B:
                        R[j] += u[A]*p*(1-z[j].conjugate())/4
                        p *= abs(m[j])**2
        rem = {A:[0j]*4 for A in ori}
        for j in axes:
            A = next(B for B in ori if j not in B)
            u[A] -= (1-z[j])*R[j]
            rem[A][j] += M[A]*R[j]
        assert abs(sum(u.values())) < 1e-11
        for A in ori:
            p = 1
            for j in axes:
                if j not in A:
                    rem[A][j] += w[A]*p*(1-z[j].conjugate())/4
                    p *= abs(m[j])**2
                else:
                    assert rem[A][j] == 0
            assert abs(M[A]*u[A]+sum((1-z[j])*rem[A][j] for j in axes)-w[A]) < 1e-11
    assert discrepancy > 1
    print('81 multiplier tests, including zeros and uncorrected failure')

def rare():
    # Retained rare binary event has tiny first norm and unit second norm.
    p = F(1,10000)
    v2 = ((1-p)/p, p/(1-p))
    assert p*v2[0]+(1-p)*v2[1] == 1
    assert 2*sqrt(p*(1-p)) < .021 and p*v2[0] > .999
    # Squared tilt violates (4) on this event, despite bounded W=indicator.
    assert p*v2[0] > 1000*p
    # One fresh unit plus a tiny hidden sign, and controls on sign energies.
    for m in (8,64,512):
        for r in (0,1,1/m):
            a = exp(-r/m)
            assert abs(a**m-exp(-r)) < 1e-12
            assert 0 < a**m/(m*m+1) <= 1/(m*m+1)
    print('Rare-event obstruction, invisible sign and tiny nonzero overlap')

if __name__ == '__main__':
    diagonal()
    cycle()
    repair()
    rare()
