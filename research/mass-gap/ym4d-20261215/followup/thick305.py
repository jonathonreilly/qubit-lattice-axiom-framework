"""TR305. Block, heat and renewal diagnostics, not a continuum calculation."""
from fractions import Fraction as Q
from math import sqrt


def check(r):
    m = 1 << (2*r)
    epsilon = Q(1,r**6)
    pi0 = 1-epsilon
    assert sqrt(epsilon/pi0) < 1
    assert sqrt(Q(1,r**8)/pi0) < 1/r**2
    assert m**2*(2/m)**m < 1.e-4
    assert (1-1/m)**m*(1+r*r) > 2
    assert (1-(epsilon/pi0)/(m-1)) > 0


def renewal(L,q):
    a, b = 0., 1.
    for _ in range(80):
        z = (a+b)/2
        defect = 1-z-(q/(1-q))**2*z**(2*L)*sum(z**j for j in range(1,L+1))
        if defect > 0:
            a = z
        else:
            b = z
    rho = (1-q)/z
    assert 1-q < rho < 1
    return (rho-(1-q))/(L*q*q)


if __name__ == "__main__":
    for r in (4,8,12):
        check(r)
    for L in (1,10,50):
        z = renewal(L,1.e-5)
        assert abs(z-1)<.001
        print(L, round(z,6))
