"""LT275. Exact inequalities and pinned periodic Gaussian examples, Python 3."""
from fractions import Fraction as F
from math import exp, log, pi, sqrt, cosh, asinh, sin


L = F(21,200)
gap = F(19,20)-(1-L/2+L*L/8)
assert gap>0 and gap*gap/4>F(1,10**7)
assert F(96,10**9)<F(1,10**7)
# L^(-1/3) < 3 and 2^(-1/3)<4/5, so B/M=10^-3 suffices.
assert 27*L > 1 and F(4,5)**3 > F(1,2)
assert F(3,1000)/(1-F(4,5)) < F(1,32)
assert 10**18*F(1,10**12)**2==F(1,10**6)
assert 10**9*F(1,10**12)==F(1,1000)

# Six independent mode pairs. Use the looser moment margins at both scales.
for scale, e, u in [(10**8,F(2,1000),F(4,100)),(10**12,F(1,1000),F(1,100))]:
    assert 12**2*F(2,scale)<e*e
    assert 144**2*3*F(2,scale)<u*u
    # Divide numerator and denominator by r^2. The worst bound occurs at r=3/8.
    r = F(3,8)
    assert (6-e/r)**2 > F(4,20)*((12+u)/r**2+42)

# Solve the cyclic covariance column by exact tridiagonal recurrence over rationals.
# Take q=e^-omega. Averaging two consecutive field sites and adding unit
# noise gives the crossing covariance. Omitting that independent noise must fail.
for j in (8,16,32):
    for q in (F(3,4),F(9,10),F(127,128)):
        c=[(q**a+q**(j-a))/((1/q-q)*(1-q**j)) for a in range(j)]
        for a in range(j):
            assert (q+1/q)*c[a]-c[(a+1)%j]-c[a-1] == int(a==0)
        v=1+2*(c[0]+c[1])
        r=2*(c[j//2]+c[j//2-1])/v
        assert v == (1+q)/(1-q)*(1+q**j)/(1-q**j)
        assert r == 2*q**(j//2)/(1+q**j)
        assert (v-1)*r!=2*(c[j//2]+c[j//2-1])

for m in (1024,4096):
    M=3*m
    mu=1/(m*log(m))
    omega=2*asinh(sqrt(mu**2+4*sin(pi/(2*M))**2)/2)
    r=1/cosh(M*omega/2)
    assert r>3/8
    assert (1-r*r)**1.5/(1-r*r/4)**3 < .95
# Rare diagonal family, exact log size supplied analytically for N=2^j.
for gamma in (1/3,2/3):
    for j in (10**6,10**12):
        ell = j*log(2)
        eps=(2*ell)**(-gamma)/2
        assert ell-log(eps)<2*ell and eps*ell>1
        assert (1-eps)**1.5>.95
print("LT275 price, six modes, cyclic inverse, crossing noise and rare controls passed")
