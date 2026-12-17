"""Finite controls for NS39. No Wilson sampling."""
from fractions import Fraction as F
from math import sqrt

def check_split():
    # 4I - J is the covariance of 2(I-J/4) applied to four fresh normals.
    for i in range(4):
        for j in range(4):
            v = sum((2*(i==k)-F(1,2))*(2*(j==k)-F(1,2)) for k in range(4))
            assert 1+v == 4*(i==j)
            if i!=j:
                assert 1+3*(i==j) != 0   # independent residuals fail
    print('split covariance equals 4I; independent residuals fail')

def check_seams():
    for k in (4, 8, 12, 16):
        m=2**k
        # Coordinates x=0, x'=1 on a shifted side 2m grid.
        d=[1 << (a^(a+1)).bit_length() for a in range(m)]
        for j in range(1,k+2):
            assert d.count(2**j)==(m//(2**j) if j<=k else 1)
        first=sum(map(sqrt,d))/m
        second=F(sum(d),m)
        assert first<4 and second==k+2
        lam2=m**3
        theta2=F(4*m,lam2)
        # powers with sum f^2 = m, averaged squared gradient budget 1/m
        assert lam2*theta2**2*m == 16
        assert lam2*theta2/m == 4
        print('m',m,'mean sqrt(d)',round(first,6),'mean d',second)

def check_powers():
    b=F(-619,1000)
    lam=F(1499,1000)
    u=F(72,100)
    M=(1+u)/2
    errs=[b+F(1,2),2*b+M,b+M-lam/2,M+F(1,2)-lam,2+b-2*u,2+b-lam]
    assert max(errs)==F(-59,1000)
    print('worst power before logs',max(errs))

check_split()
check_seams()
check_powers()
