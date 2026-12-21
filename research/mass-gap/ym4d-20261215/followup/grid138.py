"""G6 rational certificates for the tail absorption and geometric induction."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def exp_bounds(x):
    assert 0 <= x <= 5
    x = F(x)
    t = sum(x**i/factorial(i) for i in range(25))
    return t, t+x**25/factorial(25)/(1-x/26)


def tails():
    # Derive F=(x-1)^2 P from the tangent remainder.
    p = list(range(1,6))
    coeff = [0]*7
    for j,y in enumerate(p):
        for i,v in enumerate((1,-2,1)):
            coeff[i+j] += y*v
    assert coeff == [1,0,0,0,0,-6,5]
    # 50 P * [.98 - t^3(6-5t)(9/P(1)+3/P(t))] on [0,1].
    q = [49*y for y in p]+[0]*4
    for j,y in enumerate(p):
        v = 50*(F(9,sum(p))*y+3*(j == 0))
        q[j+3] -= 6*v
        q[j+4] += 5*v
    assert q == [49,98,147,-884,785,-240,-270,-300,750]
    def bern(a,b):
        c = [sum(q[i]*comb(i,j)*a**(i-j)*(b-a)**j for i in range(j,9))
             for j in range(9)]
        return [sum(c[i]*F(comb(j,i),comb(8,i)) for i in range(j+1)) for j in range(9)]
    for a,b,claimed in ((F(0),F(4,5),F(12189,3125)), (F(4,5),F(1),F(26577,12500))):
        B = bern(a,b)
        assert min(B) == claimed > 0
        # Invert the coefficient transform after mapping back to the interval.
        for k in range(9):
            t = F(k,8)
            v = a+(b-a)*t
            assert sum(B[i]*comb(8,i)*t**i*(1-t)**(8-i) for i in range(9)) == sum(
                q[i]*v**i for i in range(9))
    # At t=1 shortening 6 to 5 makes the very same absorption coefficient exceed 1.
    assert F(12, sum(range(1,5))) > 1 > F(12, sum(p))
    # Lowering the bound from .98 to .97 fails inside the interval.
    t = F(41,50)
    ratio = t**3*(6-5*t)*(F(3,5)+3/sum(z*t**j for j,z in enumerate(p)))
    assert F(97,100) < ratio < F(98,100)
    # Test (4)'s exact identity on an ordered list with a nonzero tail.
    X = [F(31,30),F(1),F(29,30),F(9,10),F(1,10),F(1,16)]
    H = sum((v-1)**2*sum(z*v**j for j,z in enumerate(p)) for v in X[:4])
    u5,u6 = (sum(v**k for v in X)/4 for k in (5,6))
    assert H == 4+20*u6-24*u5+sum(v**5*(6-5*v) for v in X[4:])
    assert H != 4+20*u6-24*u5


def small():
    h = F(1,10**7)
    s = F(1,3100)  # rational upper bound on sqrt(h)
    assert h < s*s
    q = F(4,3)
    assert q**5 > 4*(1+h)
    tau = F(49,50)
    assert tau*101*(4*q)**2/F(3,5) < 4800
    assert 20*q*(1+h)+4800*h < 2700*(1-tau*F(101,100))
    assert 2700 < 15*14**2
    assert (1+14*s)*(1+h) < F(1005,1000)
    assert F(18,5)*2700 < (100-4*q*s)**2
    assert 6*100**5*h*s < 2
    assert 20*F(1005,1000)+2 < 23 < 15*F(5,4)**2
    # At time 3x, use e^y <= 1/(1-y) for 0 <= y < 1.
    assert (1+h**3)/(1-F(15,8)*h) < 1+2*h
    assert 4*(2+F(5,2)) == 18
    assert (5-4*(1+2*h))/2 > 18*h
    assert 36/(1-F(5,4)*h) < 40
    assert 20*(1+2*h)+6*40**5*h**2 < 21 < 15*F(5,4)**2


def growth():
    h,s = F(1,10**7),F(1,3100)
    b = F(1,4**8)
    assert b**3 < h
    endpoints = {tuple(sorted(k)) for k in product((1,6), repeat=3)}
    needed = set()
    for corner in product((1,6), repeat=3):
        current = list(corner)
        for i,z in enumerate(corner):
            if z == 1:
                for length in (1,6):
                    current[i] = length
                    needed.add(tuple(sorted(current)))
    assert needed == endpoints and len(needed) == 4
    top_price = F(1,4)*(1+F(1,6)+F(1,36))*F(5,4)*b*F(1,256)
    assert (1+b)/(1-top_price) < 1+F(101,100)*b
    assert 17**3*F(101,100)*b*exp_bounds(F(5,2))[1] < 1
    assert 1 < 17**4*h*exp_bounds(5)[0]
    assert (1+h)/(1-F(5,8)*h*s) < 1+F(101,100)*h
    assert exp_bounds(F(15,2)*s)[1] < F(101,100)
    def upper(a,b,c):
        # Enlarge on 2,4,6,...,12 by the initial second difference.
        bound = (a-2*b+c)*F(101,100)
        rows = [a,b,c]
        while len(rows) < 6:
            rows.append(2*rows[-1]-rows[-2]+bound)
        return rows[-1]
    assert (2+2*5) == 12
    amax = max(upper(*triple) for triple in product((0,1),repeat=3))
    assert amax < F(162,10)
    assert F(162,10)*F(101,100) < 17
    # At attempted factor 16, even the relaxed recurrence loses its slack.
    assert amax > 16
    # Neutral norm, pressure exponent, and the factor for the next step.
    assert F(5,2)/8 == F(5,16) > F(1,4)
    assert F(5,2)/16 == F(5,32) > F(1,8)
    for j in range(10):
        assert 2*F(5,2)*2**j == F(5,2)*2**(j+1)
    assert 17**3*F(1,17**3)**2 == F(1,17**3)


if __name__ == "__main__":
    tails()
    small()
    growth()
    print("G6 exact tail polynomial, adverse controls and four-box constants passed")
