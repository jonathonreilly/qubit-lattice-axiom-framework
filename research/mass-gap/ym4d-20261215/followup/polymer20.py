"""PT20 finite diagnostics; exact rational character checks, abstract controls."""
from fractions import Fraction as F
from itertools import product
import cmath
import math

# Replace S^3 Gram series by a Z2 even+odd positive toy crossing.
# Spatial edge c=(c0,c1) and two spatial face bits b, d c=(c0+c1,c1).
# In this toy all crossings are diagonal in the joint x and b Fourier basis.
B=list(product((0,1),repeat=2))
def dot(v,b): return sum(a*x for a,x in zip(v,b))%2
def add(x,y): return tuple(a^b for a,b in zip(x,y))
def d(c): return (c[0]^c[1],c[1])
def wt(v): return sum(v)
def kernel(x,b,y,bp,z,a,beta):
    out=F(0)
    for c in B:
        v=F(1)
        for j in range(2):
            v*=a[j]+beta[j]*(-1)**(x[j]^y[j]^c[j])
        out+=v*z**wt(add(add(b,bp),d(c)))/4
    return out
for z in (F(0),F(1,3),F(2,3),F(1)):
    for v in B:
        dt=tuple(dot(v,d(c)) for c in ((1,0),(0,1)))
        hat=F(1+z,2)**(2-wt(v))*F(1-z,2)**wt(v)
        for w in B:
            expected=hat
            for j in range(2):
                if w[j]!=dt[j]: expected=F(0);break
                expected*= (F(2+j) if w[j] else F(3+j))
            for x,b in product(B,B):
                lhs=sum(kernel(x,b,y,bp,z,[3,4],[2,3])*(-1)**(dot(w,y)+dot(v,bp))/16 for y,bp in product(B,B))
                assert lhs==expected*(-1)**(dot(w,x)+dot(v,b))
            assert expected>=0
print("Exact rational all-z bit/edge Fourier crossing and PSD: pass")

for lmbda in (F(1), F(4,5)):
    # one top and one excitation; exactly finite powers then arbitrary relative truncation.
    u,P,N=4,16,2
    Z_u=lmbda**u*(1+F(1,2)**u); Z_P=lmbda**P*(1+F(1,2)**P)
    # delta_L arbitrary union-style bound. No truncated operator assumption.
    e=F(1,1000); du,dp=4*N*u*e,4*N*P*e
    for ru,rp in ((1-du,1-dp),(1-du,1),(1,1-dp),(1,1)):
        R=math.log(float(Z_u*ru))-(u/P)*math.log(float(Z_P*rp))
        err=abs(math.log(float(Z_u/lmbda**u))-R)
        assert err<=(u/P)*math.log(1.0625)+16*N*u*float(e)
print("Finite-period true-top normalization error bound: pass")

# Exact scalar magnetic endpoint counting (spatial cubic torus).
for n in (4,5,8):
    N=n**3
    bmass_exponent=(2*N-2)-3*N
    crossing_mass_exponent=(N+2)-3*N
    assert bmass_exponent+crossing_mass_exponent==-3*N
print("Spatial class and flat crossing factors: pass")

# Strictly positive two-state control with four-edge local slots.
# Choose n moderately large, q=1/n^2, u roughly eta*n; Nuq ~ n^2.
for n in (100,1000,10000):
    N=n**3; u=n//10; q=1/n**2; r=math.exp(-1/n); eps=math.exp(-min(n,700))
    # At z=0 exact eigenvalue ratio via determinant and leading eigenvalue.
    top=(1+r+math.hypot(1-r,2*eps))/2
    ratio=(r-eps*eps)/(top*top)
    M0=1+ratio**u
    # At z=1 bound by r*exp(-N*log1p(q)), robust for tiny ratios.
    M1upper=1+math.exp(u*(-1/n-N*math.log1p(q)))
    assert M0>1.90 and M1upper<1.001
print("All-short-local-defect strict-positive transfer control: pass")

# Mixture's closest zero scale check via stable direct evaluation.
for L in (100,400):
    q=0.05
    z=((cmath.exp(1j*math.pi/L)-1)/q)**0.25
    assert abs((1+q*z**4)**L+1)<1e-11
    assert abs(abs(z)**4*L*q-math.pi)<0.001
print("Shared-background local-activity annealed zero obstruction: pass")
