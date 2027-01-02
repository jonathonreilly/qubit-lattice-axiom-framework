# Guide for (C)/(Y4): averaged-path frame of the return, in the free (abelian, Gaussian) lattice field.
# beta*Var of the framed link potential, against the ordinary axial tree.  Only gauge-invariant loops enter.
import numpy as np, os, itertools, time
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
rng=np.random.default_rng(99)
N=64
def sample():
    k=2*np.pi*np.fft.fftfreq(N); kr=2*np.pi*np.arange(N//2+1)/N
    s=4*np.sin(k/2)**2; sr=4*np.sin(kr/2)**2
    lam=s[:,None,None,None]+s[None,:,None,None]+s[None,None,:,None]+sr[None,None,None,:]
    lam[0,0,0,0]=np.inf
    out=[]
    for m in range(4):
        w=rng.standard_normal((N,)*4).astype(np.float32)
        f=np.fft.rfftn(w); f/=np.sqrt(lam); out.append(np.fft.irfftn(f,s=(N,)*4,axes=(0,1,2,3)).astype(np.float32))
        del w,f
    return out
def cube(A,o,R):
    # A_m on edges with base in {0..R}^4 (edge exists if x_m<R)
    ix=[(np.arange(R+1)+o[m])%N for m in range(4)]
    return [A[m][np.ix_(*ix)].astype(np.float64) for m in range(4)]
def axial(B,R):
    # coordinate ordered path from origin: first axis 0, then 1,2,3
    lam=np.zeros((R+1,)*4)
    for m in range(4):
        # segment along m with coordinates of axes >m equal 0
        sl=[slice(None)]*4
        for q in range(m+1,4): sl[q]=slice(0,1)
        seg=B[m][tuple(sl)]; c=np.zeros_like(seg)
        a=[slice(None)]*4; b=[slice(None)]*4; a[m]=slice(1,None); b[m]=slice(0,-1)
        c[tuple(a)]=np.cumsum(seg,axis=m)[tuple(b)]
        lam=lam+c
    return lam
def straight(cums,m,x,d):
    # integral of A_m from x along m by signed length d ; cums[m][...,i]=sum_{j<i}
    y=list(x); y[m]=x[m]+d
    return cums[m][tuple(y)]-cums[m][tuple(x)]
def averaged(B,R):
    cums=[]
    for m in range(4):
        c=np.zeros((R+1,)*4); a=[slice(None)]*4; b=[slice(None)]*4; a[m]=slice(1,None); b[m]=slice(0,-1)
        c[tuple(a)]=np.cumsum(B[m],axis=m)[tuple(b)]; cums.append(c)
    ax=axial(B,R); lam=np.full((R+1,)*4,np.nan)
    for x in itertools.product((0,R),repeat=4): lam[x]=ax[x]
    r=R
    while r>1:
        h=r//2
        for t in itertools.product((0,1),repeat=4):      # which coordinates are midpoints
            if not any(t): continue
            axes=[np.arange(h,R,r) if t[m] else np.arange(0,R+1,r) for m in range(4)]
            G=np.meshgrid(*axes,indexing='ij'); acc=0; mids=[m for m in range(4) if t[m]]
            for sg in itertools.product((-1,1),repeat=len(mids)):
                a=[g.copy() for g in G]
                for m,sgn in zip(mids,sg): a[m]=a[m]+sgn*h
                val=lam[tuple(a)]; pos=[g.copy() for g in a]
                for m,sgn in zip(mids,sg):               # coordinate-ordered path from parent a to v
                    q=[p.copy() for p in pos]; q[m]=q[m]-sgn*h
                    val=val+cums[m][tuple(q)]-cums[m][tuple(pos)]; pos=q
                acc=acc+val
            lam[tuple(G)]=acc/2**len(mids)
        r=h
    return lam
def edges(B,lam,R):
    out=[]
    for m in range(4):
        a=[slice(None)]*4; b=[slice(None)]*4; a[m]=slice(1,None); b[m]=slice(0,-1)
        out.append(B[m][tuple(b)]+lam[tuple(b)]-lam[tuple(a)])
    return out
acc={}
t=time.time()
for smp in range(3):
    A=sample()
    for R,nc in ((2,400),(4,200),(8,60),(16,16),(32,4)):
        for _ in range(nc):
            B=cube(A,rng.integers(0,N,4),R)
            for name,f in (("averaged",averaged),("axial",axial)):
                E=edges(B,f(B,R),R); 
                S=acc.setdefault((name,R),[[np.zeros_like(e) for e in E],0]); S[1]+=1
                for m in range(4): S[0][m]+=E[m]**2
    print("sample",smp,"done",round(time.time()-t,1),"s",flush=True)
    del A
print("beta*Var per colour of the framed link; mean over edges, and maximum over edges of the estimate")
for name in ("averaged","axial"):
    for R in (2,4,8,16,32):
        S,n=acc[(name,R)]; v=np.concatenate([(s/n).ravel() for s in S]); J=1+np.log(R)
        print(f"{name:9s} R={R:3d} configurations {n:4d} mean {v.mean():.4f}  mean/J {v.mean()/J:.4f} mean/J^2 {v.mean()/J**2:.4f} mean/R {v.mean()/R:.4f}")
