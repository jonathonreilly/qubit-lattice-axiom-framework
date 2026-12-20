"""LM113. Check both radial directions and finite grid balance."""
from fractions import Fraction as Q
from itertools import product

n=72
count=0
for a,b,h in product((Q(1,3),Q(7,8),Q(1)),repeat=3):
    # h is a positive slab weight, m=8, two steps of buffer retraction.
    x=b/a
    d=h*b**2*(a**(n-2-32)*b**32-a**(n-2-64)*b**64)
    assert d==h*a**n*x**2*(x**32-x**64)
    assert (d>0)==(b<a)
    old=h*b**2*a**(n-2)
    new=h*b**2*a**(n-2-16)*(a**8-b**8)**2/4
    assert new==old*(1-x**8)**2/4
    if b<a:
        assert d<=h*a**n*x**34
    count+=1
print('Exact two-delay, buffer and shift weights:',count)
for S,r in product((32,256,2048),(2,4,8,16,32)):
    J=min(S,Q(S**3,(1+r)**2*2**r))
    assert J/S<=1 and J*2**r*(1+r)**2/S**3<=1
    if S==r==32:
        assert J<S
    if S==2048 and r==2:
        assert J==S and Q(S**3,(1+r)**2*2**r)>S
print('Both active terms of the price tested. Discarding the linear cap fails.')
