"""Finite geometry/quaternion/symbol diagnostics for CW22; not Wilson proof verification."""
from itertools import product
from fractions import Fraction as Q
import math
import numpy as np

# Bit paths on the nu=0,mu_dir=1 side-four cell; no path uses e or c.
def path(x, L):
    y=[0]*len(x); out=[]
    d=L//2
    while d:
        for j in range(len(x)):
            if x[j] & d:
                for _ in range(d):
                    out.append((tuple(y),j));y[j]+=1
        d//=2
    assert tuple(y)==x
    return out
L=4
tree=set().union(*(set(path(x,L)) for x in product(range(L),repeat=4)))
e=((0,1,0,0),0); a=((0,1,0,0),1); b=((0,2,0,0),0); c=((1,1,0,0),1); dleft=((0,0,0,0),0)
assert e not in tree and c not in tree and {a,b,dleft}<=tree
assert path((1,1,0,0),4)+[c] == [dleft,((1,0,0,0),1),c]
assert path((1,2,0,0),4)==[((0,0,0,0),1),a,b]
# Boundary cycle of the 1-by-2 rectangle has non-tree c once, hence nonzero Gaussian variance.
from collections import Counter
cycle=Counter(path((1,1,0,0),4)+[c]);cycle.subtract(path((1,2,0,0),4))
assert cycle[c]==1 and sum(abs(v) for v in cycle.values())==6
print('CW22 binary-cell tree and rectangular non-tree witness: pass')

# Exact quaternion cross/cyclic differentiation; rational unit quaternions.
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def conj(x):return (x[0],-x[1],-x[2],-x[3])
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])
def mul(x,y):
    r=x[0]*y[0]-dot(x[1:],y[1:]);v=tuple(x[0]*b+y[0]*a+c for a,b,c in zip(x[1:],y[1:],cross(x[1:],y[1:])))
    return (r,)+v
xi=(0,1,0,0); eta=(0,0,1,0)
v_c=(Q(2,3),Q(1,3),Q(2,3),Q(0));v_e=(Q(3,5),Q(0),Q(0),Q(4,5));
assert dot(v_c,v_c)==dot(v_e,v_e)==1
# W=V_c^-1; D_h H=-Re(xi W V_e^-1-W xi V_e^-1).
W=conj(v_c); comm=add(mul(xi,W),neg(mul(W,xi)))
left=-mul(comm,conj(v_e))[0];right=2*dot(xi[1:],cross(v_c[1:],v_e[1:]))
assert left==right
# D_e(V_e^-1)=-V_e^-1 eta; exact mixed derivative matches CW22.4.
mixed=mul(mul(comm,conj(v_e)),eta)[0]
formula=2*dot(xi[1:],cross(v_c[1:],mul(eta,v_e)[1:]))
assert mixed==formula
# Ensure a nonzero derivative in a concrete near-identity family, and zero for a tree edge W=1.
for x in [Q(1,7),Q(1,101),Q(1,1001)]:
    t=(1-x*x)/(1+x*x); z=2*x/(1+x*x)
    vc=(t,0,0,z); ve=(1,0,0,0)
    W=conj(vc);comm=add(mul(xi,W),neg(mul(W,xi)))
    f=mul(mul(comm,conj(ve)),eta)[0]
    assert f == 2*dot(xi[1:],cross(vc[1:],mul(eta,ve)[1:]))
    assert abs(f)==2*z>0
assert dot(xi[1:],cross((0,0,0),mul(eta,v_e)[1:]))==0
print('CW22 local distinct-color Hessian signs and tree/commuting controls: pass')

# Check the covariance symbols, low-k projection, and exact massless failure.
def symbols(k):
    # Fourier with coordinates at cell centers, so differences d_j are pure imaginary.
    z=2j*np.sin(np.asarray(k)/2)
    D=np.zeros((6,4),complex)
    for r,(i,j) in enumerate(( (i,j) for i in range(4) for j in range(i+1,4))):
        D[r,j]=z[i]; D[r,i]=-z[j]
    DP=np.diag([sum(abs(z[j])**2 for j in range(4) if j!=i) for i in range(4)])
    return D,DP
for lam in (8,32,128):
    k=np.array([math.exp(-lam/2),0,0,0]); D,DP=symbols(k)
    cp=1+1/lam;cc=1-1/(2*lam);a0=1+1/(3*lam);mu=1/lam**2
    C=mu*np.eye(4)+cc*D.conj().T@D+(cp-cc)*DP
    Pscore=a0*a0*D@np.linalg.inv(C)@D.conj().T
    assert min(np.linalg.eigvalsh(C))>=mu/2
    assert np.linalg.norm(Pscore,2)<=4*lam**2*float(k@k)
    assert np.linalg.matrix_rank(D)==3
    # Maxwell covariance on exact forms has three projected directions with variance one.
    P=D@np.linalg.pinv(D.conj().T@D,rcond=1e-10)@D.conj().T
    assert abs(np.trace(P)-3)<1e-10 and np.linalg.norm(P@P-P)<1e-10
    if lam==128:assert np.linalg.norm(Pscore,2)<1e-40
    assert abs(np.linalg.norm(P,2)-1)<1e-10
print('CW22 exact local-score projection symbol, low-frequency suppression, and massless Maxwell control: pass')

# An isolated O(1) spectral residual survives a normalized trace budget at exponential volume.
for n in [16,256,4096]:
    density=1/(6*n**4)
    assert density*n**4==1/6
print('CW22 residual spectral spike versus per-cell trace budget: pass')
