"""Finite diagnostics for J31. Run python3 -E jet31.py. No proof verification."""
from cmath import exp
from math import pi, sin, ceil, log, comb
from fractions import Fraction as F
from itertools import product

def phase_filter(N,k):
    """Three points whose convex hull contains zero, then modulation."""
    if k == 0:
        return N, {0:1.}
    h = (N+2*abs(k)-1)//(2*abs(k))
    a = abs(2*pi*k/N)
    if 2*h*abs(k)==N:
        prob = {0:.5,h:.5}
    else:
        x, y = (h-1)*a, h*a
        weights = [sin(y-x),-sin(y),sin(x)]
        prob = {j:v/sum(weights) for j,v in zip((0,h-1,h),weights)}
    return h, {j:v*exp(2j*pi*j*k/N) for j,v in prob.items()}

def convolve(a,b):
    out = {}
    for i,x in a.items():
        for j,y in b.items():
            out[i+j] = out.get(i+j,0.) + x*y
    return out

count=0
for n in [2,3,4,5,7,9,10,16,31,64,127]:
    for k in range(-((n-1)//2), n//2+1):
        H,v = phase_filter(n,k)
        assert max(v)<=H
        assert abs(sum(abs(x) for x in v.values())-1)<1e-12
        assert abs(sum(v.values()) - int(k==0))<1e-12
        nu=convolve(v,v)
        gram=convolve({-j:y.conjugate() for j,y in nu.items()},nu)
        if k:
            assert all(abs(sum((j/(2*H))**a*y for j,y in gram.items()))<1e-10
                       for a in range(4))
        assert abs(sum(x*exp(-2j*pi*j*k/n) for j,x in gram.items())-1)<1e-11
        # Exact positive exponential transfer test on a circle.
        def K(j):
            z=j%n
            return (.76**z+.76**(n-z))/(1+.76**n)
        eig = sum(K(j)*exp(2j*pi*j*k/n) for j in range(n))
        val = sum(sum(K(j+t)*v for t,v in gram.items())*exp(2j*pi*j*k/n)
                  for j in range(n))
        assert abs(eig-val)<1e-9
        count+=1
print("phase, sign and periodic transfer", count, "characters")
for n in [8,17,32]:
    for tau in [1/8,1/32,1/128]:
        u=[2*min(j,n-j)/n for j in range(n)]
        bad=sum(x*y*z<tau for x,y,z in product(u,repeat=3))
        cap=3*n*n+n**3*tau*(1+log(1/tau)+log(1/tau)**2/2)
        assert bad<=cap+1e-8
print("9 grid exceptions checked including exact planes")
# One shared nilpotent deletes the product of corrections.
# Distinct first-order directions keep it and recover the mixed response.
for a,b,c,d in product(range(-2,3), repeat=4):
    assert (a+b)*(c+d)-(a+b)*c-a*(c+d)+a*c==b*d
    assert ((a+b)*(c+d)-(a-b)*(c-d))==2*(a*d+b*c)
print("625 mixed coefficient checks")
for t in [1,2,9,15,512]:
    for m in (1,2,3,11):
        L=1+t//m
        for y in (F(0),F(1,5),F(9,10),F(1)):
            assert sum(y**(j*m) for j in range(L))/L>=y**t
print("80 spectral averaging checks")
# Full-rank positive matrices with identical fixed-placement prices.
# The constant mode survives in A, yet both families have vanishing diagonal.
for s in (8,64,512,4096):
    fast=F(1,s**2)
    slow=F(s-1,s)
    diag=fast+(slow-fast)/s
    off=(slow-fast)/s
    assert 0<diag<=F(2,s)
    assert diag-off==fast and diag+(s-1)*off==slow
    assert 0<fast<slow
    # A = fast I + (slow-fast)11^T/s and B=fast I have the same rank s.
print("4 coherent controls passed")
