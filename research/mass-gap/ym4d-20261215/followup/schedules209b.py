"""Exact finite identities. No Wilson asymptotic claim is certified."""
from fractions import Fraction as F
from math import comb

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def sub(x,y):
    return [a-b for a,b in zip(x,y)]

def project(x,n):
    return sub(x,[v*dot(x,n)/dot(n,n) for v in n])

vectors = [[F(a) for a in n] for n in [(1,2,3), (2,1,-2), (0,1,1), (2,1,2)]]
for n in vectors:
    for order in (vectors,vectors[::-1],vectors*4):
        y=n
        price=F(0)
        loss=F(0)
        oldstep=F(0)
        for a in order:
            v=sub(n,project(n,a))
            w=sub(y,project(y,a))
            price+=dot(v,v)
            loss+=dot(v,w)
            oldstep+=dot(w,w)
            y=project(y,a)
        assert dot(n,sub(n,y))==loss
        assert oldstep==dot(n,n)-dot(y,y)
        assert loss**2<=price*oldstep and loss<=2*price

C=[F(x) for x in (54,32,-11,26,10,5,1,3)]+[F(0)]*30
for ell in (1,2,3,6):
    for j in range(10):
        assert C[j]==sum((k+1)*(C[j+k*ell]-2*C[j+(k+1)*ell]+C[j+(k+2)*ell])
                         for k in range(1+(len(C)-1-j)//ell-2))

def ret(x,n):
    a=2*x/(1+x*x)
    return (a/2)**n*sum(comb(n,k)*x**abs(n-2*k) for k in range(n+1))
for x in [F(0),F(1,4),F(2,3),F(9,10),F(1)]:
    # Markov bridge probabilities for the even-site update.
    for l in (-1,1):
        for r in (-1,1):
            plus=(1+x*l)*(1+x*r)
            minus=(1-x*l)*(1-x*r)
            if plus+minus:
                assert (plus-minus)/(plus+minus)==x*(l+r)/(1+x*x)
    for b in range(1,13):
        assert b*(1-x)*x**(2*b)<=1-x**b
        assert 1-ret(x,b*b)<=24*(1-x**b)
# Raw first-order loss times the number of sweeps can be large while
# the true deficit tends to zero. Use exact upper and lower bounds.
for j in (50,100,1000):
    m=j*j
    x=1-F(1,j**3)
    q=2*x/(1+x*x)
    assert m*m*(1-q*x)/2>j/3
    assert m*m*(1-q)+m*(1-x)<F(2,j)
print('projection loss, second differences and binary sweep checks passed')
