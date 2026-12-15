"""Finite diagnostics for plateau9. No continuum Wilson input."""
from fractions import Fraction as F
from math import exp, log

eps = F(1,2**2400)
assert 130*(1001+10**6*exp(25)) < 2**70
assert log(5/4)+12*.011 < log(3/2)
b=F(1,2**4096)
for _ in range(3):
    b=2**70*(b+F(1,2**2988))
assert b < eps
assert F(4,3) > (F(26,25)*(1+F(1,4096)))**6
assert 2**70*(eps/2**96+F(1,2**2987)) < eps
print("seed extension, power margin and induction constants passed")
for n in range(1000,10000):
    for y,d,h in [(n,n//200,4*n),((n+1)//2,n//10,n)]:
        J=(h-y+d-1)//d
        assert 2<=J<=1000 and h<=y+J*d<=6*y
        assert 2*d+y <= (101*n//100 if y==n else 3*n//4)
print("grid endpoints incl. rounding passed")
# A sum with both increasing and decreasing exponentials.
for w in range(1,50):
    vals = [sum(F(1,4)*r**(10+j) for r in
                [F(100+w,100),F(1),F(2,3),F(1,2)]) for j in range(36)]
    diff = [z-2*y+x for x,y,z in zip(vals,vals[1:],vals[2:])]
    assert all(0<=a<=diff[0]*F(100+w,100)**j for j,a in enumerate(diff))
# If the maximal slope restriction is deleted an arbitrarily small
# positive coefficient can hide a fast mode on the initial grid.
r=10**8
vals=[1+F(r**j,r**5) for j in range(10)]
assert vals[2]-1 < F(1,2**70) and vals[9]-1>1
print("crossed second differences and fast-mode failure passed")
assert sum(sum((-1)**((b&e).bit_count()) for b in range(8))//8
           for e in range(8))==1
print("regular representation neutral rank passed")
for j in range(1,8):
    for n in (1000,1001,12345):
        m=4**j*n
        y,d=3*m//4,m//8
        J=(4*m-y+d-1)//d
        assert y+2*d<=m and J<=1000 and 4*m<=y+J*d<=6*y
print("iterated extension grids passed")
