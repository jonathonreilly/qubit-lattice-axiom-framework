# Guide-only numerical checks for row 2234 (not proof steps).
import numpy as np
from scipy.special import roots_legendre, jv, iv
rng = np.random.default_rng(2234)
s1=np.array([[0,1],[1,0]],complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.array([[1,0],[0,-1]],complex)
sig=[s1,s2,s3]
def rand_su2():
    q=rng.normal(size=4); q/=np.linalg.norm(q)
    return np.array([[q[0]+1j*q[3], q[2]+1j*q[1]],[-q[2]+1j*q[1], q[0]-1j*q[3]]])
p=lambda M: np.real(np.trace(M))/2
inv=lambda M: M.conj().T
# 1. Fierz and SU(2) trace identity
err=0
for i in range(2):
 for j in range(2):
  for k in range(2):
   for l in range(2):
    lhs=sum(sg[i,j]*sg[k,l] for sg in sig); rhs=2*(i==l)*(j==k)-(i==j)*(k==l)
    err=max(err,abs(lhs-rhs))
M,Mp=rand_su2(),rand_su2()
print("fierz err",err," trace-identity err",abs(np.trace(M)*np.trace(Mp)-np.trace(M@Mp)-np.trace(M@inv(Mp))))
# Haar quadrature on SU(2)=S^3: U=cos a + i sin a (n.sigma), density (2/pi) sin^2 a da dOmega/(4pi)
na,nt,nf=48,32,64
xa,wa=roots_legendre(na); a=(xa+1)*np.pi/2; wa=wa*np.pi/2*(2/np.pi)*np.sin(a)**2
xt,wt=roots_legendre(nt); ct=xt; wt=wt/2
f=np.arange(nf)*2*np.pi/nf; wf=np.full(nf,1.0/nf)
A,CT,F=np.meshgrid(a,ct,f,indexing='ij'); W=(wa[:,None,None]*wt[None,:,None]*wf[None,None,:]).ravel()
st=np.sqrt(1-CT**2); n=np.stack([st*np.cos(F),st*np.sin(F),CT],-1).reshape(-1,3); A=A.ravel()
U=np.cos(A)[:,None,None]*np.eye(2)+1j*np.sin(A)[:,None,None]*np.einsum('ka,aij->kij',n,np.array(sig))
print("haar normalisation",W.sum(), " <p>_Haar", (W*np.real(np.trace(U,axis1=1,axis2=2))/2).sum())
def ptr(X): return np.real(np.trace(X,axis1=-2,axis2=-1))/2
for trial in range(3):
    nfc=6; s=[0.7,1.3,0.4,2.0,1.1,0.9]; V=[rand_su2() for _ in range(nfc)]; Arest=rand_su2(); B=rand_su2()
    S=sum(sf*ptr(U@Vf) for sf,Vf in zip(s,V)); w=W*np.exp(S); w/=w.sum()
    E=lambda X:(w*X).sum()
    pC=ptr(U@Arest)
    lhs=3*E(pC); rhs=sum(sf*(p(Arest@inv(Vf))-E(pC*ptr(U@Vf))) for sf,Vf in zip(s,V))
    # double passage, same direction: C=U A U B
    pC2=ptr(U@Arest@U@B)
    lhs2=2*E(pC2)+p(Arest@inv(B))
    rhs2=0.25*sum(sf*( E(ptr(Arest@U@B@inv(Vf))) + E(ptr(B@U@Arest@inv(Vf))) - 2*E(pC2*ptr(U@Vf)) ) for sf,Vf in zip(s,V))
    # opposite directions: C=U A U^-1 B ; Laplacian check  sum_a L_a L_a p(C) = -2p(C)+2p(A)p(B)
    print(f"SD single: {lhs:.10f} {rhs:.10f} | double same-dir: {lhs2:.10f} {rhs2:.10f}")
# Laplacian identities by finite differences
def lap(fun,U0,h=1e-4):
    tot=0
    for sg in sig:
        X=1j*sg/2
        Ep=np.cos(h/2)*np.eye(2)+np.sin(h/2)*2*X; Em=inv(Ep)
        tot+=(fun(Ep@U0)+fun(Em@U0)-2*fun(U0))/h**2
    return tot
U0,Aa,Bb=rand_su2(),rand_su2(),rand_su2()
print("Lap single", lap(lambda X:p(X@Aa),U0), -0.75*p(U0@Aa))
print("Lap same-dir", lap(lambda X:p(X@Aa@X@Bb),U0), -2*p(U0@Aa@U0@Bb)-p(Aa@inv(Bb)))
print("Lap opp-dir", lap(lambda X:p(X@Aa@inv(X)@Bb),U0), -2*p(U0@Aa@inv(U0)@Bb)+2*p(Aa)*p(Bb))
# 2. one-cut contraction factor 2^-6 by Monte Carlo over four Haar gauge rotations
def rand_su2_batch(m):
    q=rng.normal(size=(m,4)); q/=np.linalg.norm(q,axis=1,keepdims=True)
    return np.stack([np.stack([q[:,0]+1j*q[:,3], q[:,2]+1j*q[:,1]],-1),np.stack([-q[:,2]+1j*q[:,1], q[:,0]-1j*q[:,3]],-1)],-2)
def small(eps):
    q=np.r_[1,eps*rng.normal(size=3)]; q/=np.linalg.norm(q)
    return np.array([[q[0]+1j*q[3], q[2]+1j*q[1]],[-q[2]+1j*q[1], q[0]-1j*q[3]]])
Us=[small(0.3) for _ in range(4)]; Ts=[small(0.3) for _ in range(4)]
tot=0; tot2=0; m=1_000_000; reps=8
for r in range(reps):
    g=[rand_su2_batch(m) for _ in range(4)]
    prod=np.ones(m)
    for i in range(4):
        X=g[i]@Us[i]@inv(g[(i+1)%4]).conj().transpose(0,2,1).conj().transpose(0,2,1) if False else g[i]@Us[i]@np.conj(np.transpose(g[(i+1)%4],(0,2,1)))@inv(Ts[i])
        prod*=ptr(X)
    tot+=prod.mean(); tot2+=(prod**2).mean()
mean=tot/reps; sd=np.sqrt((tot2/reps-mean**2)/(m*reps))
pred=2**-6*p(Us[0]@Us[1]@Us[2]@Us[3])*p(Ts[0]@Ts[1]@Ts[2]@Ts[3])
print(f"contraction MC {mean:.6f} +- {sd:.6f}  predicted 2^-6 p(U)p(T) = {pred:.6f}")
# 3. Bessel toy: first zero of J_1, Taylor radius of I_2(z)/I_1(z)
from scipy.optimize import brentq
j11=brentq(lambda y: jv(1,y),3,4); print("j_{1,1}",j11, "J1(3),J1(4)",jv(1,3),jv(1,4), "J0(j11)",jv(0,j11))
# Taylor coefficients of I2/I1 via series division
from math import factorial
K=80
c1=np.array([0.0]*(K+2)); c2=np.array([0.0]*(K+2))
for k in range(0,K):
    if 2*k+1<=K+1: c1[2*k+1]=0.5**(2*k+1)/(factorial(k)*factorial(k+1))
    if 2*k+2<=K+1: c2[2*k+2]=0.5**(2*k+2)/(factorial(k)*factorial(k+2))
# I2/I1 = z * (c2/z^2)/(c1/z) series in z
a1=c1[1::2][:K//2]; a2=c2[2::2][:K//2]   # I1 = z*sum a1_k z^{2k}, I2 = z^2 sum a2_k z^{2k}
r=np.zeros(K//2)
for k in range(K//2):
    r[k]=(a2[k]-sum(r[j]*a1[k-j] for j in range(k)))/a1[0]
rat=[abs(r[k-1]/r[k])**0.5 for k in range(20,K//2) if r[k]!=0]
print("radius estimate of I2/I1 Taylor series:", rat[-3:])
