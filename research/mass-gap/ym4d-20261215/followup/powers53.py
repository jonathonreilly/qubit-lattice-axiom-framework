"""PS53. Exact bounds for one finite Markov power counterexample."""
from fractions import Fraction as Q
from math import comb, log


def survival(b,d):
    r=Q(d,b)
    ans=Q(0)
    weights=Q(0)
    for c in range(max(0,2*d-b),d+1):
        mass=Q(comb(d,c)*comb(b-d,d-c),comb(b,d))
        w=mass*c/(b*r*r)
        weights+=w
        n,u=b-c,d-c
        mean=Q(2*u*u,n)
        fac=Q(2*u*u*((u-1)**2+u*u),n*(n-1)) if n>=2 else Q(0)
        ans+=w*(c*c+(2*c+1)*mean+fac)/(b*b)
    assert weights==1
    return ans


def arc(b,d,M,p):
    r=Q(d,b)
    tail=sum(comb(b,h)*(M-1)**h*Q(comb(d,h),comb(b,h))**p
             for h in range(2,d+1))
    Z=1+b*(M-1)*r**p+tail
    err=(abs(1-b*r**p)+2*tail)/Z
    return Z,err


b,d,s=4,2,128
r=Q(d,b)
M=s*4**s
a=survival(b,d)
assert a==Q(2,9)
Z,e=arc(b,d,M,2*s)
W,f=arc(b,d,M,2*s-2)
upper=r*r*a+2*e+f+Q(3*b,M)
assert upper < Q(3,50) < Q(1,16) < (Z/W)**2
print("b,d,s,M bits", b,d,s,M.bit_length())
print("limiting 1-D", a)
print("upper for exp(-Delta)*(1-D), exp(-2Delta)",float(upper),float((Z/W)**2))
for b,d in [(8,4),(32,16),(128,64),(128,32),(1024,64),(2048,32)]:
    a=survival(b,d)
    r=Q(d,b)
    target=(r*r*(3-r)/(1+r))**2
    print("b,d, limiting overlap, large-b reference, log ratio",
          b,d,float(a),float(target),log(float(a))/log(float(r*r)))
