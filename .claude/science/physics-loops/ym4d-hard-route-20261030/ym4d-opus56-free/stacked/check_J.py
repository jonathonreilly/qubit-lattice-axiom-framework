# Checks for Theorem J (iv) and for the remark on simple loops. Exact numbers for the matrix M of (6.30);
# group integrals by plain Monte Carlo over Haar measure (GUIDE).
import numpy as np, itertools
from fractions import Fraction as F
S=9
sites=list(itertools.product(range(S),repeat=3))
faces=[(x,i,j) for x in sites for i,j in ((0,1),(0,2),(1,2))]; idx={f:k for k,f in enumerate(faces)}
def sh(x,i): y=list(x); y[i]=(y[i]+1)%S; return tuple(y)
def edges(f): x,i,j=f; return [(x,i),(x,j),(sh(x,i),j),(sh(x,j),i)]
star={}
for f in faces:
    for e in edges(f): star.setdefault(e,[]).append(idx[f])
star={e:np.array(v) for e,v in star.items()}
E=np.array([[star[e] for e in edges(f)] for f in faces])          # faces x 4 edges x 4 faces
def M(v):                                                       # v[:,0]: coefficient of -a, v[:,1]: of b
    s=v[E].sum(axis=(1,2)); out=np.empty_like(v)
    out[:,0]=(5*s[:,0]+2*s[:,1])/4+v[:,0]/8; out[:,1]=(2*s[:,0]+s[:,1])/4
    return out
o=(0,0,0); wB=np.zeros((len(faces),2)); wE=np.zeros((len(faces),2))
for p in ((0,1),(0,2),(1,2)): wB[idx[(o,)+p],0]=.5
for i in range(3):
    for k in star[(o,i)]: wE[k]+=(.5,.25)
C=[F(3,2),F(291,16),F(32871,128),F(4175787,1024),F(573654603,8192)]
v=wE.copy()
for t in range(5): print('t',t,'(w_B,M^t w_E) =',(wB*v).sum(),'  C_t =',float(C[t])); v=M(v)
v=np.random.rand(len(faces),2)
for _ in range(400): v=M(v); l=np.linalg.norm(v); v/=l
print('largest eigenvalue of M',l,' formula',np.linalg.eigvalsh(np.array([[20.125,8],[8,4]]))[1],' min component',v.min(),' spread',np.ptp(v[:,0]))
rng=np.random.default_rng(1); n=4_000_000
def q(n): z=rng.standard_normal((n,4)); return z/np.linalg.norm(z,axis=1,keepdims=True)
def mul(a,b):
    a0,a1,a2,a3=a.T; b0,b1,b2,b3=b.T
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],1)
inv=lambda a:a*np.array([1,-1,-1,-1.])
def est(f): 
    r=[f() for _ in range(5)]; return np.mean(r),np.std(r)/5**.5
def chairs(): x,y,z=q(n//5),q(n//5),q(n//5); return np.mean(mul(x,y)[:,0]*mul(y,z)[:,0]*mul(z,x)[:,0])
def octoct(): P,Q,a,b=[q(n//5) for _ in range(4)]; return np.mean(P[:,0]*Q[:,0]*mul(P,mul(b,a))[:,0]*mul(Q,inv(mul(a,b)))[:,0])
def hexoct(): e,f,d=[q(n//5) for _ in range(3)]; return np.mean(e[:,0]*f[:,0]*d[:,0]*mul(mul(e,inv(d)),f)[:,0])
def triple(): x,y=q(n//5),q(n//5); return np.mean(x[:,0]*(4*x[:,0]**3-3*x[:,0])*2*y[:,0]*y[:,0])
print('three chairs at a corner',est(chairs),' exact',-1/32)
print('octagon-octagon',est(octoct),' exact',1/64); print('hexagon-octagon',est(hexoct),' exact',1/64)
print('loop P^3 Q^(+-1) with c_P c_Q',est(triple),' exact',-1/8)
