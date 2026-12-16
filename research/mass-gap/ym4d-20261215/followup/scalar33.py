"""SC33 exact finite and scalar control checks. No Wilson verification."""
from fractions import Fraction as F
from math import cos, exp, pi


def kernel():
    for i in range(31):
        r = F(i,31)
        for j in range(1,32):
            c = 1-F(j,16)
            diff = 2/(1-r) - 2*(c-r)/(1-2*r*c+r*r)
            rhs = 2*(1+r)*(1-c)/((1-r)*((1-r)**2+2*r*(1-c)))
            assert diff == rhs and rhs > 0
        for t in range(40):
            assert (1-r)*r**(2*t)*(2*t+1) <= 1
    assert -F(5,4)+4*F(5,24) == -F(5,12)
    assert -F(5,4)+F(5,6) == -F(5,12)
    print("inverse-moment identity, lag estimate, two scale balances")


def aliases():
    # A sublattice constant has multiple components on the full fine grid.
    for b, m in [(3,13), (11,5), (8,7)]:
        n = b*m
        spectrum = [sum(cos(2*pi*k*x/n) for x in range(0,n,b))/m
                    for k in range(n)]
        assert all(abs(v-int(k%m==0)) < 1e-10 for k,v in enumerate(spectrum))
        assert spectrum[0] == 1. and sum(abs(v)>.5 for v in spectrum)==b
    print("unfiltered constant contains the fine zero and aliases")


def alternating():
    for r in (F(1,3), F(3,4), F(99,100)):
        coeffs = {-1:-r/(1-r*r),0:(1+r*r)/(1-r*r),1:-r/(1-r*r)}
        def cross(k):
            return sum(a*r**abs(i-k) for i,a in coeffs.items())
        def ss(k):
            return sum(a*cross(i+k) for i,a in coeffs.items())
        assert all(cross(k)==int(k==0) for k in range(-5,6))
        assert ss(0)-2*ss(1) == (1+r)/(1-r)
        assert all(ss(k)==0 for k in range(2,6))
        for m in [2, 3, 8, 15]:
            z = sum((-1)**(i+j)*ss(i-j) for i in range(m) for j in range(m))/m
            v = sum((-r)**abs(i-j) for i in range(m) for j in range(m))/m
            assert z == ss(0)-2*F(m-1,m)*ss(1)
            assert z*v >= 1
            assert ss(0)-2*ss(1) > ss(0)+2*ss(1)
        assert (r/(1-r*r))*(1-r)==r/(1+r)
    for j in (1, 3, 5, 7):
        y=10**(-j)
        assert y*y/(1-exp(-y)) < 2*y
    print("alternating finite forms and their sharp gapless Gaussian limit")


if __name__ == "__main__":
    kernel()
    aliases()
    alternating()
