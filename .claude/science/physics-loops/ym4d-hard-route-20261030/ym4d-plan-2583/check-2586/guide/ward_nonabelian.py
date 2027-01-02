# Guide for (I),(II): full nonabelian test on one cube, SU(2) links U=exp(delta * gaussian), averaged frames G_v,
# V_e = conj(G_v) (phi B1)_e G_v, B1 = L F.  Finite differences for the divergence, frames differentiated too.
# Prints the two residuals against powers of delta.
import numpy as np, os, itertools, time
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
rng=np.random.default_rng(5)
R=4; n=R+1
def qm(a,b):
    a0,a1,a2,a3=a[...,0],a[...,1],a[...,2],a[...,3]; b0,b1,b2,b3=b[...,0],b[...,1],b[...,2],b[...,3]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
C=np.array([1,-1,-1,-1.])
def qe(v):  # exp of imaginary
    t=np.linalg.norm(v,axis=-1,keepdims=True); return np.concatenate([np.cos(t),np.sinc(t/np.pi)*v],-1)
E=[(m,x) for m in range(4) for x in itertools.product(range(n),repeat=4) if x[m]<R]; ei={e:i for i,e in enumerate(E)}
F=[(a,b,x) for a in range(4) for b in range(a+1,4) for x in itertools.product(range(n),repeat=4) if x[a]<R and x[b]<R]
def sh(x,m): y=list(x); y[m]+=1; return tuple(y)
d=np.zeros((len(F),len(E)))
for i,(a,b,x) in enumerate(F):
    d[i,ei[(a,x)]]+=1; d[i,ei[(b,sh(x,a))]]+=1; d[i,ei[(a,sh(x,b))]]-=1; d[i,ei[(b,x)]]-=1
L=np.linalg.pinv(d,rcond=1e-9); print("pinv check |dLd-d| =",abs(d@L@d-d).max()," rank",int(round(np.trace(L@d)))," expected edges-(vertices-1) =",len(E)-(n**4-1))
def bumpf(t): return np.sin(np.pi*np.clip(t,0,1))**2
phi=lambda x: np.prod([bumpf(c/R) for c in x])
pe=np.array([0.5*(phi(x)+phi(sh(x,m))) if 0<x[m]<R-0 and min(x)>0 else 0. for (m,x) in E])
# keep weight zero on edges touching the boundary
pe=np.array([w if all(0<c<R for c in x) and sh(x,m)[m]<R else 0. for w,(m,x) in zip(pe,E)])
pf=np.array([0.25*sum(phi(tuple(c+(q==a)*s+(q==b)*t for q,c in enumerate(x))) for s in (0,1) for t in (0,1)) for (a,b,x) in F])
def frames(U):   # U[m] array (n,n,n,n,4), entries beyond range unused
    Bt=U[0].shape[0]; G=np.zeros((Bt,)+(n,)*4+(4,))
    def step(P,x,m,s):   # multiply on the right by the straight path from x in direction m by s steps
        x=list(x)
        for _ in range(abs(s)):
            if s>0: P=qm(P,U[m][(slice(None),)+tuple(x)]); x[m]+=1
            else: x[m]-=1; P=qm(P,U[m][(slice(None),)+tuple(x)]*C)
        return P,tuple(x)
    for c in itertools.product((0,R),repeat=4):
        P=np.tile(np.array([1.,0,0,0]),(Bt,1)); x=(0,0,0,0)
        for m in range(4): P,x=step(P,x,m,c[m])
        G[(slice(None),)+c]=P
    r=R
    while r>1:
        h=r//2
        for v in itertools.product(range(0,n,h),repeat=4):
            mids=[m for m in range(4) if (v[m]//h)%2]
            if not mids: continue
            acc=0
            for sg in itertools.product((-1,1),repeat=len(mids)):
                a=list(v)
                for m,s in zip(mids,sg): a[m]+=s*h
                P=G[(slice(None),)+tuple(a)]; x=tuple(a)
                for m,s in zip(mids,sg): P,x=step(P,x,m,-s*h)
                acc=acc+P
            G[(slice(None),)+v]=acc/2**len(mids)
        r=h
    return G
fa=np.array([f[0] for f in F]); fb=np.array([f[1] for f in F]); fx=np.array([f[2] for f in F])
def build(U,G):
    Us=np.stack(U,1)    # (B,4,n,n,n,n,4)
    def g(m,x): return Us[(slice(None),m)+tuple(x.T)]
    I=np.eye(4,dtype=int)
    Up=qm(qm(g(fa,fx),g(fb,fx+I[fa])),qm(g(fa,fx+I[fb])*C,g(fb,fx)*C))
    Gz=G[(slice(None),)+tuple(fx.T)]
    return Up,qm(qm(Gz,Up),Gz*C)[...,1:]
em=np.array([e[0] for e in E]); ex=np.array([e[1] for e in E])
def Vfield(U,rows=None):
    G=frames(U); Up,Fr=build(U,G)
    sel=np.arange(len(E)) if rows is None else rows
    B=np.einsum('ep,bpc->bec',L[sel],Fr)*pe[sel][None,:,None]; Gv=G[(slice(None),)+tuple(ex[sel].T)]
    V=qm(qm(Gv*C,np.concatenate([np.zeros(B.shape[:2]+(1,)),B],-1)),Gv)[...,1:]
    return V,Up,Fr
act=np.nonzero(pe)[0]
const=3*(pe*np.einsum('ep,pe->e',L,d)).sum()
base=[rng.standard_normal((n,)*4+(3,)) for _ in range(4)]
print("cube R=4, edges",len(E),"faces",len(F),"active edges",len(act),"constant 3 sum phi (Ld)_ee =",round(const,4),flush=True)
def run(delta,h=1e-4):
    U=[qe(delta*b)[None] for b in base]
    V,Up,Fr=Vfield(U); V=V[0]
    one=np.broadcast_to(np.array([1.,0,0,0]),(1,)+(n,)*4+(4,))
    def act_cost(sgn,eps=1e-4):
        W=[u.copy() for u in U]
        for k in act:
            m,x=E[k]; W[m][(0,)+x]=qm(qe(sgn*eps*V[k]),W[m][(0,)+x])
        return (1-build(W,one)[0][...,0]).sum()
    dV=(act_cost(1)-act_cost(-1))/2e-4
    B1=L@Fr[0]; lin=(Fr[0]*(d@(pe[:,None]*B1))).sum()
    div=0
    for ch in np.array_split(act,4):                 # batches of about 54 edges x 3 colours x 2 signs
        jobs=[(k,a,sg) for k in ch for a in range(3) for sg in (1,-1)]
        W=[np.repeat(u,len(jobs),axis=0) for u in U]
        for b,(k,a,sg) in enumerate(jobs):
            xi=np.zeros(3); xi[a]=sg*h; m,x=E[k]; W[m][(b,)+x]=qm(qe(xi),W[m][(b,)+x])
        VV=Vfield(W,np.array(ch))[0]; pos={k:q for q,k in enumerate(ch)}
        for b,(k,a,sg) in enumerate(jobs): div+=sg*VV[b,pos[k],a]/(2*h)
    return dV,lin,div,(2*pf*(1-Up[0][...,0])).sum()
for delta in (0.2,0.1,0.05,0.025):
    t=time.time(); dV,lin,div,loc=run(delta)
    print(f"delta={delta:6.3f}  |dVH-<F,d(phi B1)>|/delta^3={abs(dV-lin)/delta**3:10.4f}   |div V-const|/delta={abs(div-const)/delta:9.4f}  /delta^2={abs(div-const)/delta**2:9.4f}   (div {div:.4f}, <F,d phi B>/delta^2 {lin/delta**2:.3f}, 2 sum phi H/delta^2 {loc/delta**2:.3f}) [{time.time()-t:.0f}s]",flush=True)
