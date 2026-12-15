"""Finite controls for the Wilson response argument, with assertions enabled."""
from fractions import Fraction as Q
from itertools import product
from math import exp, expm1, sqrt
import numpy as np

# A rational certificate for the lower branch in the scalar comparison.
assert Q(9)-Q(17**2,33)==Q(8,33)>0
assert Q(3,8)<Q(9,16)
def data(T,m):
    assert np.all(T>=0) and np.allclose(T,T.T)
    T=T/np.linalg.eigvalsh(T)[-1]
    assert np.linalg.eigvalsh(T).min()>-1e-12
    p=[np.linalg.matrix_power(T,i) for i in range(4*m+1)]
    Z=[np.trace(M) for M in p]
    q=np.diag(p[2*m])
    U=p[m]/np.sqrt(q[:,None])
    dist2=((U[:,None,:]-U[None,:,:])**2).sum(axis=2)
    G=np.log(Z[m]/Z[2*m])
    for j in range(1,2*m):
        joint=p[j]*p[2*m-j]/Z[2*m]
        assert np.allclose(joint.sum(axis=1),q/Z[2*m])
        L=np.sum(joint*dist2)
        zm,zp=Z[2*m-j]/Z[2*m],Z[2*m+j]/Z[2*m]
        assert L/2 <= min(1-zp**2,1-zp+9/16*(zm-2+zp),zm-1)+1e-11
        if j<=m:
            assert L/2<=min(-expm1(-2*j*G/m),expm1(j*G/m))+1e-11
        if j==1:
            L1=L
    # Conditional on both time neighbors a,b, the middle law
    # is proportional to T[a,x] T[x,b].
    conditional=0.
    for a,b in product(range(len(T)),repeat=2):
        v=T[a,:]*T[:,b]
        if v.sum()==0: continue
        prior=p[2*m-2][a,b]*v.sum()/Z[2*m]
        v=v/v.sum()
        conditional+=prior*np.sum(v[:,None]*(U-v@U)**2)
    assert conditional<=L1+1e-11
    J=(q/Z[2*m])@dist2@(q/Z[2*m])
    return L1,J,conditional,U

rng=np.random.default_rng(20261215)
tested=0
for n in (2,3,6,12):
    for m in (2,3,6,10):
        for b in (.001,.2,5):
            A=rng.random((n,n))
            T=np.eye(n)+b*(A@A.T)
            data(T,m)
            tested+=2*m-1
print('Verified',tested,'separations and 48 whole-slice conditional variances.')

# Complete conditional basis on one three-link color. The three chains
# are independent and all nonempty character products are used.
def chain(rho):
    return np.array([[1+rho,1-rho],[1-rho,1+rho]])/2
def tensor(arrays):
    v=np.array([1.])
    for a in arrays: v=np.kron(v,a)
    return v
mat=[chain(x) for x in (.7,.83,.92)]
T=tensor(mat)
m=3
L1,J,cond,U=data(T,m)
Z=np.trace(np.linalg.matrix_power(T,2*m))
total=0
single=0
for a,b in product(range(8),repeat=2):
    v=T[a,:]*T[:,b]
    prior=np.linalg.matrix_power(T,2*m-2)[a,b]*v.sum()/Z
    v=v/v.sum()
    factors=[]
    for c,A in enumerate(mat):
        r=A[(a>>(2-c))&1]*A[(b>>(2-c))&1]
        g=np.array([sqrt(r[1]/r[0]),-sqrt(r[0]/r[1])])
        factors.append([np.ones(2),g])
    for bits in product((0,1),repeat=3):
        if not sum(bits): continue
        g=tensor([f[i] for f,i in zip(factors,bits)])
        t=prior*np.linalg.norm((v*g)@U)**2
        total+=t
        single+=sum(bits)*t
assert abs(total-cond)<1e-11 and total<=L1+1e-11 and single>total
print('All seven conditional tensor components sum to the color variance.')

# Scalar IBP control on a circle. W=-k cos(t), W''=k cos(t), Ric=0.
t=2*np.pi*np.arange(1024)/1024
for k in (.1,2.,10.):
    law=np.exp(k*np.cos(t)); law/=law.sum()
    f=np.cos(3*t); df=-3*np.sin(3*t)
    v=0.3+np.sin(t)+np.sin(3*t); dv=np.cos(t)+3*np.cos(3*t)
    div=dv-v*k*np.sin(t)
    assert abs(law@(df*v+f*div))<1e-11
    assert abs(law@(div**2-dv**2-k*np.cos(t)*v**2))<1e-11
    assert (law@(df*v))**2 <= law@((f-law@f)**2)*(law@(dv**2+k*v**2))+1e-10
print('Periodic weighted divergence and weak-gradient sign checks passed.')

for m in (4,20,128):
    rho=exp(-1/m)
    L,J,cond,_=data(chain(rho),m)
    r=rho**(2*m)
    assert abs(L-2*r*(1-rho)*(1-r/rho)/(1+r)**2)<1e-11
    assert abs(J-2*r/(1+r))<1e-11 and J>.23
    print(f'm={m:3d}, m times neighboring loss={m*L:.6f}, independent loss={J:.6f}')
m=10**8
rho=exp(-1/sqrt(m))
assert rho*(1-rho**(2*m-1))/(1+rho**(2*m))>.9998
print('Sharp leading factor and nonvanishing independent loss controls passed.')
