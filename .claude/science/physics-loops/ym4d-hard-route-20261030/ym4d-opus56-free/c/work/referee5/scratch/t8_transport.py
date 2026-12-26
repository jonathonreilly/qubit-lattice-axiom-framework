#!/usr/bin/env python3
"""Test 8 (steps (4),(5),(6) of Prop. B.4 and the identity Z''/Z=-R(h,h)):  s=2 cells (one interior site, S^2 quadrature),
 tori N=(2,2),(4,2); RP2 weight + O(3) part, random spins on Gamma.
 (a) F*(r_k(z))=F(z): (e^{-KF*J}sigma) o r_k = e^{-KFJ}(sigma o r_k), and
     d/dK log[rho(e^{-KF*J}sigma)/rho(sigma)] at K=0  =  - sum_k v(F,J;sigma o r_k) - G,   G=sum_{e in Gamma}(dF*)_e X_e(J)
 (b) (E1): sum_k sum_{e in iota'} (d eta)_e X_e(J3)[sigma o r_k] = X(A) with A on Gamma, |g_e|<=2 max|d eta|
 (c) E[rho(c sigma)/rho(sigma)]=1 for a non-constant, non-commuting c* : Monte Carlo over the ring law (importance: ring law sampled by Metropolis on the full torus)
 (d) for s=3-type cell (2 free sites) : second difference of Z_Q(e^{tfJ3}omega) versus -R(h,h)."""
import math, random, itertools, sys
from t1_lemmaA4 import gauss, J, dot, randunit, derivs
rng=random.Random(4)
c=(0.6,1.1,0.0)     # log w = 0.6 t + 1.1 t^2
F=lambda t: c[0]*t+c[1]*t*t
xs,ws=gauss(12); nodes=[]; wt=[]
for x,w in zip(xs,ws):
    r=math.sqrt(1-x*x)
    for j in range(24):
        p=2*math.pi*(j+0.5)/24; nodes.append((r*math.cos(p),r*math.sin(p),x)); wt.append(w/48)
def rotv(k,a,v):
    # exp(a J_k) v with J_k v=e_k x v
    Jv=J(k,v); JJ=J(k,Jv); return tuple(v[i]+math.sin(a)*Jv[i]+(1-math.cos(a))*JJ[i] for i in range(3))
s=2
Qs=[(a,b) for a in range(3) for b in range(3)]; bQ=[z for z in Qs if z!=(1,1)]
nb=[(0,1),(2,1),(1,0),(1,2)]
bed=[((0,0),(1,0)),((1,0),(2,0)),((0,2),(1,2)),((1,2),(2,2)),((0,0),(0,1)),((0,1),(0,2)),((2,0),(2,1)),((2,1),(2,2))]
def logZQ(om): 
    M=[0.0]*3
    return math.log(sum(w*math.exp(sum(F(dot(n,om[z])) for z in nb)) for n,w in zip(nodes,wt)))
def calZlog(om): return logZQ(om)+0.5*sum(F(dot(om[x],om[y])) for x,y in bed)
def Xe(sx,sy,k): # D L_e(0)[J_k]
    g=dot(sx,sy); return (c[0]+2*c[1]*g)*dot(sx,J(k,sy))
def setup(N0,N1):
    n=(s*N0,s*N1); cells=[(a,b) for a in range(N0) for b in range(N1)]
    r=lambda k,z: tuple(((s*k[m]+z[m]) if k[m]%2==0 else (s*(k[m]+1)-z[m]))%n[m] for m in (0,1))
    G=[(a,b) for a in range(n[0]) for b in range(n[1]) if a%2==0 or b%2==0]
    ged=[]
    for a in range(n[0]):
        for b in range(n[1]):
            if b%2==0: ged.append(((a,b),((a+1)%n[0],b)))
            if a%2==0: ged.append(((a,b),(a,(b+1)%n[1])))
    return n,cells,r,G,ged
for N0,N1 in ((2,2),(4,2)):
    n,cells,r,G,ged=setup(N0,N1)
    for kJ in (1,3):
        sig={x:randunit(rng) for x in G}
        Fz={z:rng.uniform(-1,1) for z in bQ}
        Fs={}; ok=True
        for k in cells:
            for z in bQ:
                x=r(k,z)
                if x in Fs and Fs[x]!=Fz[z]: ok=False
                Fs[x]=Fz[z]
        logrho=lambda sg: sum(calZlog({z:sg[r(k,z)] for z in bQ}) for k in cells)
        h=1e-4
        rot=lambda K:{x:rotv(kJ,-K*Fs[x],sig[x]) for x in G}
        num=(logrho(rot(h))-logrho(rot(-h)))/(2*h)
        vs=[]
        for k in cells:
            om={z:sig[r(k,z)] for z in bQ}
            up={z:rotv(kJ,h*Fz[z],om[z]) for z in bQ}; dn={z:rotv(kJ,-h*Fz[z],om[z]) for z in bQ}
            vs.append((logZQ(up)-logZQ(dn))/(2*h))
        Gt=sum((Fs[y]-Fs[x])*Xe(sig[x],sig[y],kJ) for x,y in ged)
        print("N=(%d,%d) J_%d: F* well defined %s ; d/dK log rho ratio = %.8f ; -sum v - G = %.8f"%(N0,N1,kJ,ok,num,-sum(vs)-Gt))
        # number of cells containing each Gamma edge
    cnt={}
    for k in cells:
        for x,y in bed: 
            e=frozenset((r(k,x),r(k,y),)) ; cnt[(e,x[0]==y[0])]=cnt.get((e,x[0]==y[0]),0)+1
    # (b) E1
    etav={0:0.0,1:0.37,2:1.0}
    side=[((0,0),(0,1)),((0,1),(0,2))]
    lhs=sum((etav[y[1]]-etav[x[1]])*Xe(sig[r(k,x)],sig[r(k,y)],3) for k in cells for x,y in side)
    es={}
    for k in cells:
        for z in bQ: es[r(k,z)]=etav[z[1]]
    rhs=sum(2*(es[y]-es[x])*Xe(sig[x],sig[y],3) for x,y in ged if x[0]==y[0] and x[0]%(2*s)==0)
    print("   (E1) transported by reflections: sum over cells %.10f = X(A) %.10f"%(lhs,rhs))
# (c) E[rho(c^{-1} sigma)/rho(sigma)] = 1 , N=(2,2), non-commuting rotation field
n,cells,r,G,ged=setup(2,2)
C1={z:rng.uniform(-.5,.5) for z in bQ}; C2={z:rng.uniform(-.5,.5) for z in bQ}
cs={}
for k in cells:
    for z in bQ: cs[r(k,z)]=(C1[z],C2[z])
logrho=lambda sg: sum(calZlog({z:sg[r(k,z)] for z in bQ}) for k in cells)
sg={x:randunit(rng) for x in G}; full={(a,b):randunit(rng) for a in range(4) for b in range(4)}
acc=[];m=0
def sweep(cf):
    for x in cf:
        for _ in range(3):
            v=randunit(rng) if rng.random()<0.5 else None
            if v is None:
                w=[cf[x][i]+0.6*rng.gauss(0,1) for i in range(3)]; q=math.sqrt(sum(t*t for t in w)); v=tuple(t/q for t in w)
                # symmetric proposal on the sphere (isotropic gaussian + projection)
            d=0.0
            for y in (((x[0]+1)%4,x[1]),((x[0]-1)%4,x[1]),(x[0],(x[1]+1)%4),(x[0],(x[1]-1)%4)): d+=F(dot(v,cf[y]))-F(dot(cf[x],cf[y]))
            if d>=0 or rng.random()<math.exp(d): cf[x]=v
for i in range(200): sweep(full)
vals=[]
for i in range(1500):
    sweep(full); sweep(full)
    sg={x:full[x] for x in G}
    rt={x:rotv(1,cs[x][0],rotv(3,cs[x][1],sg[x])) for x in G}
    vals.append(math.exp(logrho(rt)-logrho(sg)))
mean=sum(vals)/len(vals); sd=math.sqrt(sum((v-mean)**2 for v in vals)/len(vals)/len(vals))
print("(c) E[rho(c sigma)/rho(sigma)] = %.3f +- %.3f (exact value 1)"%(mean,sd))
# (d)
from t1_lemmaA4 import EDG
pin={v:randunit(rng) for v in range(2,8)}
f={v:rng.uniform(-1,1) for v in range(8)}
def ZQ(t):
    p={v:rotv(3,t*f[v],pin[v]) for v in pin}
    A=[math.exp(sum(F(dot(nn,p[v])) for v in (2,3,4))) for nn in nodes]; B=[math.exp(sum(F(dot(nn,p[v])) for v in (5,6,7))) for nn in nodes]
    # NB rotated data: free spins integrated
    tot=0.0
    for i,nn in enumerate(nodes):
        q=0.0
        for j,mm in enumerate(nodes): q+=wt[j]*B[j]*math.exp(F(dot(nn,mm)))
        tot+=wt[i]*A[i]*q
    return tot
h_=0.02
z0=ZQ(0);z1=ZQ(h_);z2=ZQ(-h_); z3=ZQ(2*h_); z4=ZQ(-2*h_)
d2=(-z3+16*z1-30*z0+16*z2-z4)/(12*h_*h_)/z0; d1=(-z3+8*z1-8*z2+z4)/(12*h_)/z0
# R(h,h)
Z=0;H2=0;X2=0;X1=0
hh=[f[b]-f[a] for a,b in EDG]
D0=[[derivs(c,(pin[a] if a>1 else nn),(pin[b] if b>1 else nn)) for (a,b) in EDG[1:4]] for nn in nodes]
D1=[[derivs(c,(pin[a] if a>1 else nn),(pin[b] if b>1 else nn)) for (a,b) in EDG[4:7]] for nn in nodes]
for i,nn in enumerate(nodes):
    e0=wt[i]*math.exp(sum(d[10] for d in D0[i])); x0=sum(h*d[2] for h,d in zip(hh[1:4],D0[i])); y0=sum(h*h*d[6] for h,d in zip(hh[1:4],D0[i]))
    for j,mm in enumerate(nodes):
        d=derivs(c,nn,mm); p=e0*wt[j]*math.exp(d[10]+sum(q[10] for q in D1[j]))
        X=x0+hh[0]*d[2]+sum(h*q[2] for h,q in zip(hh[4:],D1[j])); Y=y0+hh[0]**2*d[6]+sum(h*h*q[6] for h,q in zip(hh[4:],D1[j]))
        Z+=p; H2+=p*Y; X2+=p*X*X; X1+=p*X
print("(d) Z''/Z by finite differences %.7f ; -R(h,h) = <H2>+<X^2> = %.7f ; Z'/Z %.7f vs <X> %.7f"%(d2,(H2+X2)/Z,d1,X1/Z))
