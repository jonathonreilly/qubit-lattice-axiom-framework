"""CT216. Joint degree, exponential tail and a discrete positive rule."""
from math import ceil, floor, log, e, comb
from fractions import Fraction as F
from itertools import product
for V in (64,125,1000,10**5):
    for beta in (0.01,1.,13.,1500.):
        for a in (1,10,2000):
            N=ceil(4096*(1+beta+a)*V)
            n=N//4+1
            R=36*beta*V
            assert 2*R+n*log(e*R/n)<=-a*V
            assert 4*(n-1)<=N
# The parity rule on 5 bits integrates every monomial through degree 4.
allrows=list(product((-1,1),repeat=5))
rows=[x for x in allrows if sum(t<0 for t in x)%2==0]
def mono(x,mask):
    y=1
    for i,z in enumerate(x):
        if mask & (1<<i):
            y*=z
    return y
def inner(grid,i,j):
    return F(sum(mono(x,i)*mono(x,j) for x in grid),len(grid))
for i in range(32):
    for j in range(32):
        if i.bit_count()<=2 and j.bit_count()<=2:
            assert inner(allrows,i,j)==inner(rows,i,j)
assert inner(rows,3,28)!=inner(allrows,3,28)
assert all(x[1:]+x[:1] in rows for x in rows)
print("CT216 degree, exact inner products, translation and aliasing passed")
