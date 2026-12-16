"""Finite diagnostics of transverse bit Fourier positivity and own-top comparison."""
from itertools import product
import numpy as np
from math import exp
X=list(product((0,1),repeat=4)) # signs u,v; two tangential bits
size=len(X)
def K(eta,t=0.7,s=0.4):
    # d'a=(a,a), one old-time crossing link and one spatial crossing link.
    out=np.zeros((size,size))
    for i,(u,v,b1,b2) in enumerate(X):
        for j,(U,V,B1,B2) in enumerate(X):
            for a in (0,1):
                out[i,j]+=eta[0]**(b1^B1^a)*eta[1]**(b2^B2^a)*exp(-t*(1-(-1)**(u^U^a))-s*(1-(-1)**(v^V)))/(2*size)
    return out
U=np.zeros((size,size))
for i,(u,v,b1,b2) in enumerate(X): U[i,X.index((u,v^1,b1,b2))]=1.
for eta in ((0.,0.),(0.,.6),(.3,.8),(1.,.2),(1.,1.)):
    C=K(eta)
    assert np.min(np.linalg.eigvalsh(C))>=-1e-12
    assert np.linalg.norm(C@U-U@C)<1e-12
    for q1,q2 in product((0,1),repeat=2):
        brute=sum(eta[0]**b1*eta[1]**b2*(-1)**(q1*b1+q2*b2) for b1,b2 in product((0,1),repeat=2))/4
        fact=(1+(-1)**q1*eta[0])*(1+(-1)**q2*eta[1])/4
        assert abs(brute-fact)<1e-12 and fact>=-1e-12
print("MS21.2 transverse partial-bit crossing PSD, anisotropic Fourier factors and commuting spatial sign flip: pass")

# Signed fold retaining the same cube fugacity and bit Hilbert space.
P=4
rng=np.random.default_rng(100)
M=[np.diag(.2+.8*rng.random(size)) for _ in range(P)]
A=[np.sqrt(m) for m in M]
C=[K((.4,.7),.4+.1*j,.8-.1*j) for j in range(P)]
UU=[U,np.eye(size),U,U]
Z=np.eye(size)
for j in range(P): 
    Z=Z@A[j]@C[j]@UU[j]@A[(j+1)%P]
num=np.trace(Z)
rhs=1.
for j in range(P):
    for k in (j,(j+1)%P):
        term=np.trace(np.linalg.matrix_power(A[k]@C[j]@A[k],P))
        rhs*=term**(1/(2*P))
assert num>0 and num<=rhs+1e-12
print("MS21.2 signed spatial-axis Schatten fold retains the coupled bit variables: pass")

# Schematic actual compact positive transfer with true and decoded labels.
T=np.diag([1.,.01,.86,.005])+1e-4*np.ones((4,4))
T/=np.linalg.eigvalsh(T)[-1]
mu=np.array([0,0,1,1])
g=np.array([0,1,1,0])
Q0=np.diag((mu==0).astype(float)); Q1=np.eye(4)-Q0; G=np.diag((g==0).astype(float))
S=Q0@T@Q0; B=G@T@G; D=S+Q1@T@Q1
r0=np.linalg.eigvalsh(S)[-1]; rb=np.linalg.eigvalsh(B)[-1]
assert r0>=np.linalg.eigvalsh(Q1@T@Q1)[-1]
def tracepower(A,u):return np.trace(np.linalg.matrix_power(A,u))
for u in (4,8,16):
    assert tracepower(S,u)>=tracepower(Q1@T@Q1,u)
    eps=.002; delta=.001
    F=np.linalg.matrix_power(T,u-1)
    pair=(T*F.T)/tracepower(T,u)
    assert pair[mu[:,None]!=mu].sum()<=eps
    obs=np.diag(np.linalg.matrix_power(T,u))/tracepower(T,u)
    assert obs[mu!=g].sum()<=delta
    assert tracepower(D,u)/tracepower(T,u)>=1-u*eps
    ratio=tracepower(B/rb,u)/tracepower(S/r0,u)
    err=8*u*delta/(1-u*eps)
    assert (1-err)*(1-eps)**u <= ratio <= (1+err)*(1-2*delta)**(-u)
print("MS21.5 exact finite true-sector dominance example, mismatch and actual-top normalized trace arithmetic: pass")
