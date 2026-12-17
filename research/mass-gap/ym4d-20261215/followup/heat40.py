"""HP40. Rational power checks and an exact normalized finite trace identity."""
from fractions import Fraction as F

L, R = F(3, 8), F(11, 16)
assert 4*R == 2+2*L and L-1 > -2*L
worst = F(-2)
for i in range(25):
    for r in range(i,25):
        x, y = F(i,64), F(r,64)
        go_short = y > F(1,4)+x/2
        err = x-3*y if go_short else y-1-x
        if go_short:
            assert y-x >= F(1,16)
        worst=max(worst,err)
        assert err<=-2*L and x-y-1<=-2*L and (x+L)/2-y-1<=-2*L
assert worst == -2*L
print("core worst pair", worst, "unseparated",L-1)

def bounds(r):
    d, t, g, s = F(1,10), F(56,100), F(2,3), F(1,5)
    b = 2*R-2
    tail = max(-d,F(-1,3),t-1,1-2*t)
    third = max((g-2)*r+3*d/2,d-r,b,3*d/2-1,-2*r+2*d)
    der = max(-s/2,r-1,b,3*s/2-1,-2*r+2*s,s-1)
    return tail,third,der,max(b,-r)

for r in (F(5,8),R):
    costs = bounds(r)
    print("far",r, "normalized costs", *(str(v) for v in costs))
    assert max(costs)<=F(-1,10)
    assert max(costs)+r-1<=-L and R-1 > -L
assert max(-L,R-2)<=-L
assert 3*R/2==F(33,32)
# A commuting two-level transfer with eigenvalues 3z^2 and z.
def log_deriv(z,u):
    return (2*u*(3*z*z)**u + u*z**u)/((3*z*z)**u+z**u)
for z in (F(1,2),F(2,3),F(3,2)):
    for u in (2,4,6):
        d = log_deriv(z,u)-2*u
        assert d==-u/(1+(3*z)**u)
        for q in (2,3):
            diff = log_deriv(z,u)-log_deriv(z,u*q)/q
            assert diff==d+u/(1+(3*z)**(u*q))
            assert log_deriv(z,u)-log_deriv(z,u*q)!=diff
print("normalized trace derivative and finite-period subtraction OK")
for n in (8,32,128):
    rate = 1-F(1,n*n)
    j = 16*(n.bit_length()-1)
    def ret(t): return F(1,2)**t+rate**t/n**8
    assert ret(1)/ret(0)<F(3,5)
    assert ret(j+1)/ret(j)>1-F(2,n*n)
    assert 1+rate**j < 2
print("hidden level: heat factor below 2, late ratio above 1-2/L^2")
