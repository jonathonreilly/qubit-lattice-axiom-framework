"""Exact finite controls for OL97c. No Wilson integration or gap assumption."""
from fractions import Fraction as F
from itertools import product

# m=3, normalized sine values on five half steps are
# sqrt(3)/6, 1/2, sqrt(3)/3, 1/2, sqrt(3)/6.
u = [F(1,6), F(1,2), F(1,3), F(1,2), F(1,6)]
def corr(j):
    # Odd displacements return the coefficient of sqrt(3).
    return sum(u[i]*u[i+j]*(3 if j%2 == i%2 == 0 else 1)
               for i in range(len(u)-j))
assert corr(0)==1
cp, ca = corr(2), 3*corr(1)**2
assert (cp,ca)==(F(7,12), F(3,4))
assert cp**2 < F(1,2)   # path of three sites, squared maximal cosine
print("m=3 straight and corner overlaps", cp, ca)

# Derive the exceptional pair directly from the cyclic tent.
P=24
def tent(t): return min(t%P, (-t)%P)
for t,d in product(range(P),[1,2]):
    actual=abs(tent(t)-tent(t+d))
    assert actual==(0 if d==2 and (t+1)%(P//2)==0 else d)

def mul(p,q):
    a,b,c,d=p
    e,f,g,h=q
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
x=(0,1,0,0)
p=(F(3,5),F(4,5),0,0)
q=(F(5,13),0,F(12,13),0)
# -Re(exp(tX) p q exp(-sX)). Each pure second derivative equals
# Re(pq), and the mixed derivative has the opposite sign.
pure=mul(p,q)[0]
mixed=mul(mul(x,p),mul(q,x))[0]
assert mixed == -pure != 0
dirs=[(i,s) for i in range(4) for s in [-1,1]]
cc=F(5,4)  # cosh(h/2)
pair=[(i,j) for i in range(8) for j in range(i)
      if dirs[i][0]!=dirs[j][0]]
tr=sum(2*(pure+mixed*(cc if dirs[i][0]==0 or dirs[j][0]==0 else 1)/ca)
       for i,j in pair)/8
assert len(pair)==24 and tr==-3*pure*((1+cc)/ca-2)
print("vertex Wilson Hessian quotient at equal face trace", tr)

# Two-site Dirichlet window. The test deliberately detects a slow
# oscillator that the matrix without the overlap division misses.
def cosh_from_r(r): return (r+1/r)/2
def lower(r,h_r,c):
    diag=2*cosh_from_r(r)
    off=-cosh_from_r(h_r)/c
    return diag+off
target=F(1,2)
fast,slow=F(1,3),F(99,100)
assert lower(fast,target,F(1,2))>0
assert lower(target,target,F(1,2))==0
assert lower(slow,target,F(1,2))<0<lower(slow,target,1)
assert fast+F(1,10**10)*slow<target and slow>target
print("corrected two-site Gaussian minima", *(lower(r,target,F(1,2))
       for r in (fast,target,slow)))
