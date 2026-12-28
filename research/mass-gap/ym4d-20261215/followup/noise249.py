"""SN249 exact finite algebraic diagnostics. No numerical deconvolution."""
from fractions import Fraction as F
from itertools import product
from math import prod


def sphere(z):
    # S^3 Haar moments yield M(z)=sum (z^2/4)^j / (j!(j+1)!).
    # Bound the positive remainder of M and M' separately.
    t = F(1)
    m, d = t, F(0)
    for j in range(1, 91):
        t *= F(z*z, 4*j*(j+1))
        m += t
        d += t*F(2*j, z)
    rho = F(z*z, 4*91*92)
    assert 2*rho < F(1, 2)
    m1, d1 = m+t*rho/(1-rho), d+t*F(180, z)*2*rho/(1-2*rho)
    return m, m1, d/m1, d1/m


def boundary():
    for R in [24, 48]:
        m, _, amin, amax = sphere(R)
        assert 2 < R*(1-amax**2) < R*(1-amin**2) < 4
        for h in [1, R//4, R//2]:
            mh, mh1, _, hmax = sphere(h)
            # Omission of M(R)/M(h) would even lose the constant.
            assert mh1/m < F(1, 100) and hmax < amin
            a = F(h, R)
            for c in [F(i, 8) for i in range(-8, 9)]:
                r2 = h*h+R*R-2*h*R*c
                image = F(R*R, h)
                assert a*a*(image**2+R*R-2*image*R*c) == r2
                lo = R-h*c-a*a*(R-image*c)
                hi = 2*(R-h*c)
                assert lo == F(R*R-h*h, R) and 0 < lo < hi
                assert lo**2 >= F(1, 4)*r2 and hi**2 <= 4*r2
        # Mixture sign, six colors. Integer-time rate comparison.
        for n in [8, 16, 32]:
            ma = sphere(R//2)[0]
            err = 2/ma**n
            assert 24*err/(1-err) < F(1, n*n)
            for j in [1, n]:
                r = F(n*j, 1+n*j)
                assert 1-F(1,j)-n*err <= (r*(1-err))**n <= F(j,1+j)


def copies():
    # Independent binary noise diagonalizes on products of signs.
    for n in [2, 3, 4]:
        words = list(product((-1,1), repeat=n))
        r = [F(i+1,i+2) for i in range(n)]
        for w in words:
            support = [i for i in range(n) if w[i] == 1]
            f = lambda x: prod(x[i] for i in support)
            def predicted(y):
                return sum(f(x)*prod((1+r[i]*x[i]*y[i])/2 for i in range(n))
                           for x in words)
            square = sum(predicted(y)**2 for y in words)/len(words)
            assert 1-square == 1-prod(r[i]**2 for i in support)
        # Reusing one fair noise sign preserves both-sign parity exactly.
        assert sum(F(z*z,2) for z in (-1,1)) == 1
        assert sum(F(x*y,4) for x,y in product((-1,1),repeat=2)) == 0


boundary()
copies()
print("SN249 boundary, normalization, moments, independent subsets and hidden signs passed")


def spectral():
    # Independent two-state latent channel with retention d, transfer r.
    for i in range(1, 100):
        r = F(i, 100)
        bound = 2*r*r/(1+r*r)
        for d in (r, (1+r)/2, F(1)):
            q = r*d*d
            if d*d >= bound:
                assert r**3 <= r*bound <= q <= r
                assert 1+r**18 <= 1+q**6 <= 1+r**6
            else:
                # Excessive smoothing violates the claimed lower.
                assert q < r*bound


spectral()
print("SN249 record spectrum and excessive smoothing control passed")
