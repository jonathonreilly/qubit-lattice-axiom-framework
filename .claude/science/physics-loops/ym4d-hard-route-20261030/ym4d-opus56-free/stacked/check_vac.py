# GUIDE: test of the slow/fast formula for the on-axis covariance at temperature zero on a solvable truncated model:
# two scalar fields A_1, A_2 on a circle (modes 1, sqrt2 cos), L = (1/2g^2) avg[ A'^2 + (dA)^2 + (A_1 A_2)^2 ],
# E = (1/2) sum (dA_i/dt)^2, B = (1/2)(A_1 A_2)^2 at the point y=0, t apart.
# Prediction g->0, t fixed:  Cov/g^(16/3) -> Var W + (1/8)<r^2>((1+2e^{-t})^2-1),  W = x^2y^2/2, ground state of p^2/2+W.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
def osc(n,w):
    a=sp.diags(np.sqrt(np.arange(1,n)),1); q=(a+a.T)/np.sqrt(2*w); d=np.sqrt(w/2)*(a-a.T)   # d = d/dq, p=-i d
    return q.tocsr(),d.tocsr()
def pw(M,k,n):
    R=sp.identity(M.shape[0],format='csr')
    for _ in range(k): R=R@M
    return R[:n,:n].tocsr()
def run(g,nx=26,nz=6,wx=1.7):
    lam=g**(2/3); s2=np.sqrt(2)
    qx,dx=osc(nx+4,wx); qz,dz=osc(nz+4,1.0)
    X=[pw(qx,k,nx) for k in range(5)]; Z=[pw(qz,k,nz) for k in range(5)]
    Dx,D2x=pw(dx,1,nx),pw(dx,2,nx); Dz,D2z=pw(dz,1,nz),pw(dz,2,nz)
    one=lambda A,B: sp.kron(A,B,format='csr')            # one species: x (slow) times z (fast)
    par=np.add.outer(np.arange(nx),np.arange(nz)).ravel()%2==0
    P=lambda M: M[par][:,par]                              # even under A_i -> -A_i
    I=P(one(X[0],Z[0]))
    h=P(-.5*lam*one(D2x,Z[0]) - .5*one(X[0],D2z) + .5*one(X[0],Z[2]))   # g^2 p_c^2/2 = g^{2/3} p_x^2/2
    c,z=lam,s2*g
    x2=P(one(X[2],Z[0]))*c**2; z2=P(one(X[0],Z[2]))*z**2; xz=P(one(X[1],Z[1]))*c*z
    k2=lambda A,B: sp.kron(A,B,format='csr')
    Q=k2(x2,x2)+.5*(k2(x2,z2)+k2(z2,x2)+4*k2(xz,xz))+.375*k2(z2,z2)
    H=k2(h,I)+k2(I,h)+Q/(2*g*g)
    loc=x2+2*xz+z2; B=.5*k2(loc,loc)
    # (g^2 p_x/lam + sqrt2 g p_z)^2 = -(..)
    pi2=-( (g*g/lam)**2*P(one(D2x,Z[0])) + 2*(g*g/lam)*s2*g*P(one(Dx,Dz)) + 2*g*g*P(one(X[0],D2z)) )
    E=-.5*(k2(pi2,I)+k2(I,pi2))
    e,v=sla.eigsh(H,k=1,sigma=0.0 if g<.02 else .3); O=v[:,0]; e0=e[0]
    f=E@O; f-=O*(O@f); b=B@O; b-=O*(O@b)
    L=H-e0*sp.identity(H.shape[0]); out=[]
    ts=[.1,.3,.6,1.,2.]; prev=0.; w=b
    for t in ts:
        w=sla.expm_multiply(-(t-prev)*L,w); prev=t; out.append(f@w/g**(16/3))
    return ts,out
def slow(n=60,w=1.7):
    q,d=osc(n+4,w); q2=pw(q,2,n); k=-.5*pw(d,2,n); I=sp.identity(n)
    ev=np.arange(0,n,2); q2=q2[ev][:,ev]; k=k[ev][:,ev]; I=sp.identity(len(ev))
    W=.5*sp.kron(q2,q2,format='csr'); H=sp.kron(k,I)+sp.kron(I,k)+W
    e,v=sla.eigsh(H.tocsc(),k=1,sigma=.3); O=v[:,0]; WO=W@O; r2=O@((sp.kron(q2,I)+sp.kron(I,q2))@O)
    return e[0],WO@WO-(O@WO)**2,r2
e0,vW,r2=slow(); print("slow model: E0=%.5f VarW=%.5f <r2>=%.5f"%(e0,vW,r2))
ts=[.1,.3,.6,1.,2.]
pred=[vW+r2/8*((1+2*np.exp(-t))**2-1) for t in ts]
print("prediction  t=",ts," : ",["%.4f"%p for p in pred])
for g in (.1,.03,.01,.003,.001):
    t,o=run(g); print("g=%.3f  g^(2/3)=%.4f  "%(g,g**(2/3)),["%.4f"%y for y in o],flush=True)
