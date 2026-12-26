# Guide on the actual SU(2) Wilson law, weight exp(-beta(1-Re U_p)), side L=8 torus, eight-colour heat bath.
# beta*P -> 9/2 (Y2), beta^2 Var(A)/V -> 9/2 (leading term removed in (U)), averaged frames of (C) with R=4.
import numpy as np, os, sys, time, itertools
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
beta=float(sys.argv[1]); nm=int(sys.argv[2]); L=8; V=L**4
rng=np.random.default_rng(int(beta*10)+1)
def qm(a,b):
    a0,a1,a2,a3=a[...,0],a[...,1],a[...,2],a[...,3]; b0,b1,b2,b3=b[...,0],b[...,1],b[...,2],b[...,3]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
C=np.array([1,-1,-1,-1.])
sh=lambda a,m,s=1: np.roll(a,-s,axis=m)
U=np.zeros((4,L,L,L,L,4)); U[...,0]=1
par=(np.indices((L,)*4).sum(0)%2).astype(bool)
def staple(m):      # sum of the six unit staples, cost at link = 6 - U.S
    S=np.zeros((L,)*4+(4,))
    for n in range(4):
        if n==m: continue
        S+=qm(qm(U[n],sh(U[m],n)),sh(U[n],m)*C)
        a=sh(U[n],n,-1); S+=qm(qm(a*C,sh(U[m],n,-1)),sh(a,m))
    return S
def heat(S):        # Kennedy-Pendleton for density sqrt(1-t^2) exp(a t), a=beta|S|
    s=np.linalg.norm(S,axis=-1); a=beta*s; n=len(a); t=np.empty(n); todo=np.arange(n)
    while len(todo):
        r=1-rng.random((4,len(todo))); x=-(np.log(r[0])+np.cos(2*np.pi*r[1])**2*np.log(r[2]))/a[todo]
        ok=(r[3]**2<=1-x/2)&(x<=2); t[todo[ok]]=1-x[ok]; todo=todo[~ok]
    g=rng.standard_normal((n,3)); g*=(np.sqrt(np.clip(1-t*t,0,None))/np.linalg.norm(g,axis=1))[:,None]
    return qm(np.concatenate([t[:,None],g],1),S/s[:,None])
def sweep():
    for m in range(4):
        for p in (par,~par):
            S=staple(m)[p]; U[m][p]=heat(S)
def cost():
    A=0
    for a in range(4):
        for b in range(a+1,4):
            A+=(1-qm(qm(U[a],sh(U[b],a)),qm(sh(U[a],b)*C,U[b]*C))[...,0]).sum()
    return A
def frames(B,R):    # B[m] (batch,R+1,..,4) ; same recursion as RETURN section 3
    n=R+1; bt=B[0].shape[0]; G=np.zeros((bt,)+(n,)*4+(4,)); X=(slice(None),)
    def step(P,x,m,s):
        x=list(x)
        for _ in range(abs(s)):
            if s>0: P=qm(P,B[m][X+tuple(x)]); x[m]+=1
            else: x[m]-=1; P=qm(P,B[m][X+tuple(x)]*C)
        return P,tuple(x)
    for c in itertools.product((0,R),repeat=4):
        P=np.tile(np.array([1.,0,0,0]),(bt,1)); x=(0,0,0,0)
        for m in range(4): P,x=step(P,x,m,c[m])
        G[X+c]=P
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
                P=G[X+tuple(a)]; x=tuple(a)
                for m,s in zip(mids,sg): P,x=step(P,x,m,-s*h)
                acc=acc+P
            G[X+v]=acc/2**len(mids)
        r=h
    return G
t0=time.time()
for _ in range(60): sweep()
As=[]; fr=[]; dg=[]
for k in range(nm):
    sweep(); As.append(cost())
    if k%max(1,nm//4)==0:
        o=[(i,j,0,l) for i in (0,4) for j in (0,4) for l in (0,4)]
        B=[np.stack([U[m][np.ix_(*[(np.arange(5)+q)%L for q in x])] for x in o]) for m in range(4)]
        G=frames(B,4); dg.append((1-(G**2).sum(-1)).max()); 
        for m in range(4):
            a=[slice(None)]*5; b=[slice(None)]*5; a[m+1]=slice(1,None); b[m+1]=slice(0,-1)
            W=qm(qm(G[tuple(b)],B[m][tuple(b)]),G[tuple(a)]*C); fr.append((W[...,1:]**2).sum(-1).mean())
As=np.array(As); bl=len(As)//10; mb=As[:10*bl].reshape(10,-1); e=mb.mean(1).std(ddof=1)/np.sqrt(10)
vb=np.array([np.delete(mb,i,0).ravel().var() for i in range(10)]); ve=np.sqrt(9*((vb-vb.mean())**2).mean())
P=As.mean()/V
print(f"beta {beta:6.1f}: beta*P = {beta*P:.4f} +- {beta*e/V:.4f}  (beta*P-9/2)*beta = {(beta*P-4.5)*beta:.3f}   beta^2 Var(A)/V = {beta**2*As.var()/V:.3f} +- {beta**2*ve/V:.3f}   frames R=4: beta*E|Im|^2/3 = {beta*np.mean(fr)/3:.4f}, max(1-|G|^2)*beta = {beta*max(dg):.3f}   [{nm} sweeps, {time.time()-t0:.0f}s]",flush=True)
