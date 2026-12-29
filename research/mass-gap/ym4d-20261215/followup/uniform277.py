"""Rational checks for UC277. Not Wilson data."""
from fractions import Fraction as F

cost = 1 + F(895,55) + 2*(1+F(4,3))
assert cost < 22 and cost/768 < F(1,32)
assert F(1,9)-F(1,2*9**2)+F(1,3*9**3)-F(1,4*9**4)>F(105,1000)
assert F(3,8)*(1-F(16,768)) > F(1,3)
assert 21*F(1,9)**2 > F(1,20)

def test(j,t,R):
    # Use three signs, one common clock. t is the half-step ratio.
    Z = (1+t**(2*j))**3
    c = 2*t**j/(1+t**(2*j))
    def value(r):
        m = (t**(2*r+1)+t**(2*j-2*r-1))/(1+t**(2*j))
        return c*m**4
    nu = [value(r) for r in range(R)]
    # Ordered independent samples of the common clock for the two
    # kernel factors in the square, not one clock per sign.
    second = sum((1+x*y)**3 for x in nu for y in nu)/R**2
    assert second == 1+sum(k*(sum(x**i for x in nu)/R)**2
                           for i,k in enumerate((3,3,1),1))
    assert second < sum((1+x*x)**3 for x in nu)/R
    assert second > (1+(sum(nu)/R)**2)**3
    for n in range(1,R+1):
        b = 2*n-1
        assert 4*b < 8*n
        early = (1+t**(2*(j-4*b)))**3
        partial = sum((1+x*y)**3 for x in nu[:n] for y in nu[:n])/n**2
        assert second-1 >= F(n,R)**2*(partial-1)
        assert partial*early >= Z**2
    # Independently resetting both outputs destroys the lower
    # whenever the unprojected estimate has a positive right side.
    return (1+t**(2*(j-4)))**3 < Z**2

assert [test(64,t,5) for t in [F(99,100),F(19,20),F(9,10)]] == [True,True,False]
print("UC277 exact clock, return, tensor, reset, bin and scalar margins passed")
