"""Finite checks for CC249a. Standard library only."""
from fractions import Fraction as Q
from itertools import product

def check():
    for n in (1,2,3,4):
        box=set(product(range(n),repeat=4))
        count=0
        for p in product(range(-1,n+1),repeat=4):
            for i in range(4):
                y=tuple(v+int(j==i) for j,v in enumerate(p))
                count+=int((p in box)!=(y in box))
        assert Q(count,n**4)==Q(8,n)
    d=Q(1,10)
    gamma=Q(1,25)
    assert 4*Q(2,5)+gamma<2*Q(21,20)-Q(2,5)
    assert gamma<3*d/7
    a,b,eps=Q(14,1000),Q(29,1000),Q(1,100)
    assert gamma-(3-eps)*a<0 and gamma+(1+eps)*a-2*b<0
    assert gamma-(1-eps)*a-b<0 and gamma+2*b<d
    assert Q(3,70)+2*(2*Q(3,70)/3)==d
    for m in (4,16,64):
        r=Q(m,m+1)
        for t in (1,m):
            assert 1-r**t<=Q(t,m+1)
        assert r**m<=Q(1,2)  # a macroscopic time shift need not vanish
    for j in (2,100,10**5):
        p=Q(1,j*j+1)
        f=(Q(j),-Q(1,j))
        assert p*f[0]+(1-p)*f[1]==0
        assert p*f[0]**2+(1-p)*f[1]**2==1
        for x in f:
            # Here the label is directly visible, so v=x and h=x^2.
            h,v=x*x,x
            assert ((1+x)**2-(1-x)**2)/2==2*v
            assert v*v<=(2*abs(v) if h<=4 else 2*abs(h-1))
    print("gradient, exponents, time shift, rare tilt passed")
if __name__=="__main__":
    check()
