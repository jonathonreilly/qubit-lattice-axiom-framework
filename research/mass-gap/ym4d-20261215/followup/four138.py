"""G4. Rational Bernstein and moment checks, no Wilson data."""
from fractions import Fraction as Q
from math import comb
from itertools import product


def certificate():
    # P=700 (3F(u)-3dK(y)(1-u^2)+(3/4)K(y)y^2-d^2 K(y)^2/28)
    # in y,t, where u=y+(1-y)t.
    coefficients = {}
    def add(c, yp, up):
        for j in range(up+1):
            for i in range(j+1):
                key = (yp+up-j+i, j)
                coefficients[key] = coefficients.get(key, 0)+c*comb(up,j)*comb(j,i)*(-1)**i
    d = Q(9,5)
    add(2100,0,0)
    add(-8*2100,0,7)
    add(7*2100,0,8)
    for k,c in ((5,8),(6,-7)):
        add(-2100*d*c,k,0)
        add(2100*d*c,k,2)
        add(525*c,k+2,0)
        for j,b in ((5,8),(6,-7)):
            add(-25*d*d*c*b,k+j,0)
    assert max(i for i,j in coefficients)==12 and max(j for i,j in coefficients)==8
    def check(y,t):
        u = y+(1-y)*t
        K = y**5*(8-7*y)
        val = sum(c*y**i*t**j for (i,j),c in coefficients.items())
        assert val==700*(3*(1-8*u**7+7*u**8)-3*d*K*(1-u**2)+Q(3,4)*K*y**2-d*d*K**2/28)
    for i,j in product(range(13),range(9)):
        check(Q(i,12),Q(j,8))
    # Bernstein coefficients on [0,1]^2.
    def bern(i,j):
        return sum(c*Q(comb(i,a),comb(12,a))*Q(comb(j,b),comb(8,b))
                   for (a,b),c in coefficients.items() if a<=i and b<=j)
    B = [[bern(i,j) for j in range(9)] for i in range(13)]
    # Exact de Casteljau subdivision at the midpoint in each variable.
    def half(row):
        first, last = [],[]
        while row:
            first.append(row[0])
            last.append(row[-1])
            row = [(a+b)/2 for a,b in zip(row,row[1:])]
        return first,last[::-1]
    def split_t(A):
        return list(zip(*(half(row) for row in A)))
    def transpose(A):
        return list(zip(*A))
    def split_y(A):
        return [transpose(H) for H in split_t(transpose(A))]
    patches=[split_y(B)[1]]
    for _ in range(2):
        patches=[C for A in patches for H in split_y(A) for C in split_t(H)]
    assert len(patches)==16
    value=min(min(map(min,A)) for A in patches)
    print("degree-(12,8) minimum after subdivision", value)
    assert value>0
    # Perturb the claimed slack. The argument fails for 1/10 at y=u=7/8.
    y=Q(7,8)
    K=y**5*(8-7*y)
    assert 3*(1-8*y**7+7*y**8)-3*d*K*(1-y**2)+Q(7,10)*K*y**2-d*d*K**2/28<0
    assert d*d*(Q(3,8)+Q(1,28))*Q(9,16)<Q(3,4)
    assert sum((i+1)*Q(3,5)**i for i in range(7))>=2*(1+Q(3,5))**2
    assert 1-8*Q(3,5)**7+7*Q(3,5)**8 > d*Q(9,64)
    # Ratio at q=1. The lower slope estimate uses this coefficient.
    assert sum(range(1,8))==7*4


def growth():
    h,s=Q(1,10**7),Q(1,3150)
    assert h<s*s and s<Q(18,1000)**2
    assert Q(5,4)**7 > 4*(1+h)
    assert 2*Q(1,4)+5*h<1
    assert Q(20,21)**5*(8-7*Q(20,21))<2
    assert 28*Q(5,4)*(1+h)+18*Q(20,21)<1200*Q(1,21)
    assert Q(22,7)*1200 < (62-5*s)**2
    assert 62*s < Q(1,50)
    assert Q(1200,7)*h < Q(1,200)**2
    assert (1+Q(1,200))*(1+h)<Q(101,100)
    # At both first times a common absorption constant with the larger 30/7.
    assert 8**2*Q(1,50)**3<Q(23,1000)**2
    assert Q(23,1000)*Q(11,10)*Q(30,7)<Q(11,100)
    assert Q(23,1000)*11*25<7
    assert 28*Q(101,100)+7*h < Q(89,100)*33
    assert 33<Q(5,2)**2*7
    assert 1/(1-Q(5,2)*s) < Q(1001,1000)
    assert 4*(s**3+5)<21 and 42*Q(1001,1000)*s<Q(1,50)
    # At 5x/2 and at the chart of the extrapolation grid.
    assert (1+h*h)/(1-Q(25,8)*h) < 1+Q(16,5)*h
    assert 4*(Q(16,5)+5)<33
    assert 66*Q(1001,1000)<70
    assert 8**2*70**7*h**2 < Q(23,10)**2
    assert 28*(1+Q(16,5)*h)+Q(23,10)<31
    assert (1+h)/(1-Q(5,4)*Q(18,1000)*h)<1+Q(103,100)*h
    assert Q(5,4)+Q(2,256)<Q(4,3)
    assert 1/(1-Q(33,8)*Q(5,2)*s)<Q(101,100)
    assert Q(162,10)*Q(103,100)<17
    b=Q(1,4**8)
    assert b**2<h and (1+b)/(1-Q(1,4)*Q(21,16)*Q(5,2)*b*b)<1+Q(101,100)*b


if __name__=="__main__":
    certificate()
    growth()
    print("G4 tail polynomial, adverse slack and time/grid constants passed")
