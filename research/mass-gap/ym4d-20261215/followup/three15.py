"""Exact budgets for the smooth self-test, no Wilson estimates certified."""
from fractions import Fraction as Q
from math import ceil


def check(e):
    l=Q(6,5)+e
    M,R=l-e/2,1+e/2
    g,t=Q(2,5),Q(4,5)
    d=M-l
    h=-M-g
    assert max(t-M,t+M-2*l,t-4*R-h,-l-R-h,t-l)<=-g
    assert max(M/2-l,M-g-l)<=-g
    assert t-l-R-h>-g  # a point estimate over a plane
    D=Q(1,2)
    assert max(-D,D-l,D-4*R-h,-l-R-h)<=-g
    assert max(-2*R,M-g-2*l,M-3*l,d-g*(1-e)-M)<=h
    assert Q(1,2)+(1-e)/2+e/4+e/4==1
    if not e:
        return
    assert 1+e/4>1
    N,b=ceil(10/e),ceil(2*g/e)
    assert N*d<h and t+N*d<-g
    for a in range(1,b+1):
        for j in range(a+1):
            n=N+b-a
            assert n-2+j<=N+b-(a-j)
            assert 2*(a-j)+n-2+j<2*a+n
            assert j*d-min(g,(a-j)*e/2)<=-min(g,a*e/2)


for e in (Q(0),Q(1,100),Q(1,113)):
    check(e)
print("list recursion, plane charge, interpolation and cubic costs passed")
