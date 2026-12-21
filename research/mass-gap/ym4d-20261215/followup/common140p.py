"""CP140. Direct finite checks for the two possible time axes and two independent fields."""
from fractions import Fraction as F
from itertools import product
from math import factorial

if not __debug__:
    raise RuntimeError("enable assertions")


def expupper(x):
    assert 0<=x<=13
    return (sum(x**i/factorial(i) for i in range(51))
            + x**51/(factorial(51)*(1-x/52)))


def explower(x):
    return sum(x**i/factorial(i) for i in range(15))


err=F(42,10**6)
factor=F(8*12**3-1,14)
tau=1-F(1,400000)
assert 15*(1-tau)/tau < err
assert (expupper(factor*err)-1)**4 < F(1,4**9)
# Using a tolerance that is merely 10 percent larger breaks the last power bound.
assert (explower(factor*err*F(11,10))-1)**4 > F(1,4**9)
# pi < 22/7 and log(1+x) >= x/(1+x).
assert 1/(1+expupper(F(44,7))) > err
assert 1+2+4==7

# Exact small scalar pressure examples saturating spectator growth. Write the
# symmetric pressure records in units n^4 for n=2M at s=M,n,infinity.
# Take p = 8 minus a product, with factors 2,1,0.
def tab(a,b,c):
    return 8-(2-a)*(2-b)*(2-c)
for b,c in product(range(3),repeat=2):
    assert tab(2,b,c)>=tab(1,b,c)>=tab(0,b,c)
    assert 2*(tab(1,b,c)-tab(0,b,c))<=tab(2,b,c)-tab(0,b,c)
assert tab(1,1,1)-tab(0,0,0)==7*(tab(2,1,1)-tab(1,1,1))
assert tab(1,1,1)-tab(0,0,0)>6*(tab(2,1,1)-tab(1,1,1))

# Compute from a raw, positive, symmetric two-letter half-period integral.
def check(height,r,c):
    vec=(1,height)
    mat=[[r*int(i==j)+(1-r)*vec[i]*vec[j]/(1+height**2)
          for j in range(2)] for i in range(2)]
    entries=list(product(range(2),repeat=2))
    rows=[(i,j,mat[i][j]**2) for i,j in entries]
    B=sum(z for _,_,z in rows)
    assert B==1+r*r
    # Separate four-arc trace, without the score.
    A=sum(mat[i][j]*mat[j][k]*mat[k][l]*mat[l][i]
          for i,j,k,l in product(range(2),repeat=4))
    assert A==1+r**4
    # Each orientation is weighted BEFORE normalization. C's endpoint data
    # are irrelevant because the scoring rule uses only the C label.
    allraw=rows+[(None,None,c)]
    ans=0
    fresh=0
    squared=0
    for (i,j,x),(k,l,y) in product(allraw,repeat=2):
        if i is None and k is None:
            z=F(0)
        elif i is None or k is None:
            z=-7*tau
        else:
            left=mat[i][j]*mat[k][l]
            right=mat[i][l]*mat[k][j]
            diag=left/(left+right)
            fresh+=x*y*2*(1-diag)
            squared+=x*y*2*right**2/(left**2+right**2)
            U=2*left*right/(left**2+right**2)
            assert 0<U<=1
            z=15*U-tau
        assert -7*tau<=z<=15-tau
        ans+=x*y*z
    assert squared < fresh == A
    assert ans==15*A-tau*(B*B+14*B*c)
    p=B/(B+c)
    assert ans/(B+c)**2==p*p*(15*A/B**2-tau*(1+14*c/B))
    if ans>=0:
        assert (A/B**2)**15 >= (c/B)**14*tau**15
    return ans, A/B**2

for height in (1,10**14):
    slow,purity=check(height,F(999999,1000000),F(2))
    assert slow<0 and purity<tau
    # Repeated use of the same field has strictly positive mean instead.
    assert 15-tau>0
    assert check(height,F(1,10**5),F(1)+F(1,10**20))[0]>0
    # Replacing C by B can give a wrong decision in a synthetic test with
    # B-only data identical. No realization as a Wilson field is asserted.
    shifted,S=check(height,F(1,10**5),F('1.001'))
    assert S>tau and shifted<0
print('CP140: exact powers, pressure prices, independent draws, orientation weighting and rare-state checks passed')
