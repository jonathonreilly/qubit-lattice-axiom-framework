"""LF43 finite checks. Python stdlib, no Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from math import ceil, cos, exp, gcd, log, log1p, pi, sqrt


def geometry():
    # Time step b factored out. Eliminate successive coordinate indices.
    count = 0
    for k in (2, 3, 4, 6):
        n, s = k**4, k**3
        ranges = [[j for j in range(k**i) if gcd(j,k)==1] for i in (1,2,3)]
        for js in product(*ranges):
            h = [s*j//k**i for i,j in enumerate(js)]
            for i,x in enumerate(h):
                assert gcd(n,x*k**i)==s
                assert (x*k**(i+1))%n==0
            assert s**4==n**3 and n//gcd(n,*h)==k**3
            count += 1
        if k in (2,4):
            for units in ranges:
                m=2*len(units)
                for p in range(m):
                    val=sum(cos(2*pi*j*p/m) for j in units)/len(units)
                    assert abs(val-(int(p==0)-int(p==m//2))) < 1e-12
    print("triangular shift triples",count,"dyadic phase averages OK")


def read():
    # Symmetric positive definite circulant half-kernel with a non-involutive shift.
    for d in range(3,10):
        a=[F(1,2**min(i,d-i)) for i in range(d)]
        a[0]=F(3)
        z=d*sum(x*x for x in a)
        for h in range(d):
            total=F()
            for x,y in product(range(d),repeat=2):
                v=a[(x-y)%d]
                w=a[(x-y-h)%d]
                total+=v*v*(2*v*w)/(v*v+w*w)
            assert total/z==d*sum(a[i]*a[(i+h)%d] for i in range(d))/z
        # The two-circle read is averaged in the original (unswapped) law.
        total=trace=F()
        for x,y,z0,w in product(range(d),repeat=4):
            v=a[(x-y)%d]*a[(z0-w)%d]
            u=a[(x-w)%d]*a[(z0-y)%d]
            total+=v*v*(2*v*u)/(v*v+u*u)
            trace+=u*v
        assert total/z**2==trace/z**2
    print("one-circle shift and two-circle collision, exact sizes 3..9")


def pressure():
    # Four independent line systems, eigenvalues 1,r at each axis.
    # Full rectangular partition product gives p(l) = sum_i log(1+r^l_i)/l_i.
    count=0
    for r in (0.2,0.55,0.8,0.95,0.999):
        A=lambda t: log1p(r**t)
        for s in (8,16,32):
            d=s**3*(2*A(s//2)-A(s))
            for n in (s,s+2,2*s,3*s,11*s):
                delta=4*A(s)/s-3*A(n)/n
                assert s**4*delta <= (2*(2-s/n)**3-1)*d*(1+1e-12)
                assert n**3*A(s//2) <= (2*n/s-1)**3*d*(1+1e-12)
                if d<=1/4096:
                    assert n**3*A(n//2) <= log1p(2**(-n/s))
                count+=1
    assert F(27)/(1-F(27,4096))<28 and 2*28**2 < 2048
    print("line system pressure comparisons",count,"dyadic constants OK")


def tests():
    # a = 1/k, b/k ~ 10 log L, L = n/k. Use log asymptotics for tiny costs.
    def log_d(s,rate):
        t=rate*s/2
        if t>40:
            # log(1+z)=z+O(z^2), relative error below 3 exp(-t)
            return 3*log(s)+log(2)-t
        return 3*log(s)+log(2*log1p(exp(-t))-log1p(exp(-2*t)))
    for k in (4,8,16,32):
        b=4*ceil(10*k*log(k))
        n=k**4*b
        s=k**3*b
        for tag,rate in (("massive",1/k),("vanishing",1/(k*sqrt(n/k)))):
            A=lambda t: log1p(exp(-rate*t))
            cost=n**3*A(b)-s**3*A(s)
            collision=n**3*(2*A(b)-A(2*b))
            ld=log_d(s,rate)
            assert collision<=2*(cost+15*exp(ld))*(1+1e-14)
            print(k,tag,"log d, shift cost, collision cost",*(f"{x:.5g}" for x in (ld,cost,collision)))
    print("static bit shift cost 0, aspect cost log(2)")
    print("one massless oscillator aspect cost",f"{log((1+exp(-pi))/(1-exp(-pi))):.6f}")


if __name__=="__main__":
    geometry()
    read()
    pressure()
    tests()
