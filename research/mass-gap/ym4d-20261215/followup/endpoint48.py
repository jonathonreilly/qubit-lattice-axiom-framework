"""EP48 exact finite controls for geometry, shared boundaries and projection."""
from fractions import Fraction as F
from itertools import product
from math import gcd

# After x+y and x+z folds the tangent spatial vectors are
# i*s*(1,-1,0) + k*s*(0,0,1) + r*2W*(1,1,0), with r=-8*(i+k).
P=2**16
W,s,p=16*P,256*P,P//8
L=[(0,-2*s,0),(-s,-s,s),(2*P,0,2*P)]
assert all(c%p==0 for row in L for c in row)
assert gcd(*(row[0] for row in L))==2*P
# Pure z periods in x=0 come from r*2P=s*k and -2*i=k.
# Hence the least pure z period is 4s. Check the seam order.
assert 4*s//(2*P)==512
for a in range(513):
    # Solve (0,0,2Pa)=sum n_i L_i by triangular elimination.
    k=F(a*P,s)
    assert (k.denominator==1 and (k/2).denominator==1)==(a%512==0)
for j in (4,10,64):
    d=j//2
    starts=sorted([c+b for c in (s//4,3*s//4) for b in (-d-P,d)])
    gaps=[b-a-P for a,b in zip(starts,starts[1:]+[starts[0]+s])]
    assert gaps==[j,s//2-j-2*P]*2 and min(gaps)==j
assert P-P//4>=p
print("x projection 2P, seam order 512, spatial and temporal gaps agree")

# K includes one mark using a boundary bit and an interior bit.
I=range(2)
D=((F(3,5),F(2,5)),(F(2,5),F(3,5)))
def h(i,j): return 1+2*i-4*j
def K(i,k): return sum(D[i][j]*h(i,j)*D[j][k] for j in I)
hs=sum(K(i,k)**2 for i,k in product(I,repeat=2))
circle=sum(h(i,j)*h(i,l)*D[i][j]*D[j][k]*D[k][l]*D[l][i]
           for i,j,k,l in product(I,repeat=4))
assert hs==circle
print("boundary-sharing square",hs)

U=range(4)
mu=[F(i+1,10) for i in U]
def weight(indices): 
    from math import prod
    return prod(mu[i] for i in indices)
def b(i,j): return 1+i*(3-j)
def c(i,j): return 1+j*(3-i)
for mask in range(16):
    group=[mask>>i&1 for i in U]
    def f(i,j):
        mass=sum(mu[k] for k in U if group[k]==group[i])
        return int(group[i]==group[j])/mass
    val=sum(weight((i,j,k,l))*b(i,j)*c(k,l)*f(i,k)*f(j,l)
            for i,j,k,l in product(U,repeat=4))
    def norm2(v): return sum(weight((i,j))*v(i,j)**2 for i,j in product(U,repeat=2))
    assert val**2<=norm2(b)*norm2(c)
print("16 nonuniform binary partitions satisfy the tensor contraction")
