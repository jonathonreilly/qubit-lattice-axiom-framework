"""Finite controls for escape10, outside Wilson theory."""
from fractions import Fraction as F
from itertools import product
from math import log, exp

def cycle(t, b):
    co = [F(0)]*(t+1)
    for x in product([0,1], repeat=t):
        d = sum(x[j] != x[j-1] for j in range(t))
        co[sum(x)] += b**d
    return co

def log_series(co):
    t=len(co)-1
    out=[F(0)]
    assert co[0] == 1
    for k in range(1,t+1):
        out.append(co[k]-sum(j*out[j]*co[k-j] for j in range(1,k))/F(k))
    return [z/t for z in out]

for b in (F(0),F(1,3),F(9,10),F(1)):
    c=log_series(cycle(8,b))
    e=log_series(cycle(10,b))
    assert c[:4]==e[:4]
    assert all(abs(z)*k<=1 for k,z in enumerate(c))
    if b==0:
        assert c[8]!=e[8]
print("Root-bound coefficients and cancellation on short cycles passed")

# Exact decorated transfer trace on cycles via direct enumeration.
for q in (F(1),F(2,3),F(1,10)):
    b=q**16
    z=1/(1+q)
    for t in (3,4,5,6):
        w=sum(p*z**j for j,p in enumerate(cycle(t,b)))
        raw=F(0)
        for x in product([0,1,2],repeat=t):
            d=sum((x[j]==2)!=(x[j-1]==2) for j in range(t))
            raw+=q**x.count(1)*b**d
        assert raw == (1+q)**t*w
        assert 1+z**t<=w<=1+z**t+2*((1+b)**t-1)
print("Decoration normalization and disagreement bounds passed")

for n in (100,1000,10000):
    u=n//10
    h=log(4)/(u*n**3)
    # exp(h)-1 without numerical cancellation
    from math import expm1
    beta=-16*log(expm1(h))
    assert beta>12*log(n)
    assert abs(exp(-h*u*n**3)-.25)<1e-14
    for L in (n*n,n**5):
        v=L**4
        error=(log(2)/v+4*exp(-beta))/h+n**4*(log(2)/(4*v)+exp(1-beta))
        assert 0<error<10*(n/L)**4+100*n**4*exp(-beta)
print("Finite volume error checks at the asymptotic tuning passed")
