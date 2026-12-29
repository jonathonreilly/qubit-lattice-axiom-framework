"""MD275. Exact scalar, amplitude and threshold controls. Python 3."""
from fractions import Fraction as F
from math import factorial, log, exp, pi, sqrt


def H(x):
    return 4*x-3*x**2+F(4,3)*x**3-x**4/4


assert H(F(1)) == F(25,12)
for k in range(1, 101):
    x = F(k, 100)
    assert H(x) >= x*H(F(1))
    assert (1-(1-x)**4)/x == sum((1-x)**j for j in range(4))

# Common early-time event. Two independent clocks cannot use this price.
mass = H(F(1, 8))/H(F(1))
assert mass**2 < mass
# Two equiprobable displays. The half-amplitude has entries proportional to
# 1+r*ij with i,j signs, squared Hilbert-Schmidt norm one. A Markov refresh
# with factor l in each coordinate sends ij to l^2 ij.
for r in (F(1, 10), F(2, 3), F(99, 100), F(1)):
    for early in (F(1), F(3, 4)):
        late = F(1, 10)
        z = 1+r*r
        mix = mass*early**2+(1-mass)*late**2
        w = mass*(1+r*r*early**4)/z
        v, div = F(0), 0.
        for sign in (1, -1):
            k = 1+2*r*mix*sign/z
            a2 = mass*(1+r*early**2*sign)**2/z
            assert 0 <= a2 <= k
            v += a2/2
            div += float(k)*log(k)/2
        assert w == v
        assert div >= float(w)*log(z*w) + float(w)*log(w) + float(1-w)*log(1-w)-1e-14
# A different smoothing on the density can lose pointwise domination.
assert (1+F(1))**2/2 > 1

# Local orthogonal labels with features sqrt(beta)*e_i and equal weights.
# At zero tilt with orthonormal Gram vectors alpha=1/k, covariance on
# the zero-sum space is beta/k. The projection removes the constant.
for k in (2, 3, 64, 128):
    beta = k
    alpha = F(1, k)
    covariance = F(beta, k)
    raw = (k-1)*covariance/(1+covariance)
    assert alpha*raw <= 1-alpha
    if k > 32:
        assert raw > -log(alpha)

# (6): e^8>2500, log 2 < 7/10, 1/e<3/8, exp(1/2)<5/3.
def series(x, k):
    return sum(x**n / factorial(n) for n in range(k+1))


assert series(F(8), 16) > 2500
assert series(F(7,10), 4) > 2 and series(F(1), 4) > F(8,3)
assert series(F(1,2), 4) + F(1,2)**5/factorial(5)*F(12,11) < F(5,3)
assert F(5,3)*(F(1,10)+F(7,10)+F(3,8)) < 2
L = F(21, 200)
assert sum(F(-1)**(j+1) * F(1, 9)**j / j for j in range(1, 5)) > L
d = F(1, 2500)
assert (1-d)*L-d-9*d > F(1, 10)
for p, B in ((2, F(10**5, 10**8)), (4, F(10**10, 10**16))):
    assert B*L**(1-p)/(1-F(2)**(1-p)) < F(1, 32)
assert -6*log(1-exp(-pi)) > log(10/9)
print("MD275 common clock, subdensity, covariance and strict margins passed")
