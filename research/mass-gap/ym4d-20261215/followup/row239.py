"""VC239b. Rational checks of the Gaussian and weak-field calculations."""
from fractions import Fraction as F
for r in [F(1,7), F(2,3), F(63,64), F(1023,1024)]:
    lam = r + 1/r - 2
    chi = (1+r)/(1-r)
    for a in [F(1,4), F(1,2), F(1), F(5)]:
        D = a*(1/r-r)/(1+a*(r+1/r))
        factor = (1+2*a)**2/a
        assert factor >= 8
        assert D <= 1-r*r
        for k in (F(1,4), F(3), F(96)):
            V = (1/r-r)/(k+r+1/r)
            assert D <= max(1, a*k)*V
        for l in range(1, 22):
            chi_l = 1 + sum(2*(l-j)*r**j for j in range(1,l))/l
            assert lam*(chi_l-D)**2 <= factor*chi_l*D*(1-D)
        assert lam*(chi-D)**2 <= factor*chi*D*(1-D)
for beta in (4, 100, 10000):
    assert F(3, beta+3) < F(3, beta)
    assert F(6, beta+6) < 2*F(3, beta+3)
print("VC239b: conditional resolvent, 336 finite lag and 16 infinite lag checks OK")
