"""Exact Q8 second-moment design for CT260. No uniform Wilson claim."""
from itertools import product
from fractions import Fraction as F

def mul(q,r):
    a,b,c,d=q
    x,y,z,w=r
    return (a*x-b*y-c*z-d*w, a*y+b*x+c*w-d*z,
            a*z-b*w+c*x+d*y, a*w+b*z-c*y+d*x)

def inv(q):
    return (q[0],-q[1],-q[2],-q[3])

def dot(q,r):
    return sum(a*b for a,b in zip(q,r))

Q8 = [tuple(s*int(i==j) for j in range(4)) for s in (-1,1) for i in range(4)]
def orbit(L,X):
    return [(mul(mul(g,L),inv(h)), mul(mul(g,X),inv(h)))
            for g,h in product(Q8,repeat=2)]

# All base vectors scaled by two. The group is exact for these moments.
X = (2,0,0,0)
A,B,C = (1,1,1,1), (2,0,0,0), (-1,1,-1,1)
orbits = [orbit(t,X) for t in (A,B,C)]
totals = [0]*4
for (h,j),(k,l),(u,v) in product(*orbits):
    U = dot(h,l)+dot(k,v)+dot(u,j)
    totals[0] += 1
    totals[1] += U
    totals[2] += U*U
    totals[3] += U**3
mom = [F(x,totals[0]*4**n) for n,x in enumerate(totals)]
assert mom[1]==0 and mom[2]==F(3,4)
cprod = F(dot(A,X)*dot(B,X)*dot(C,X),4**3)
assert mom[3]/6==cprod/16 and mom[3]!=0
# Replacing all three rotations by one leaves constant wrong traces.
assert len({dot(h,j) for h,j in orbits[0]})==1
D=44
z=F(1,2**60)
assert 2*z*2**(D+1)/(1-D**2*2*z*2**(D+1)) <= F(1,2)
assert D**2*2*z*2**(D+1)<1
print("One-edge raw moments",mom,"and connected expansion controls passed")
