# Guide for (F): random co-closed one-cochains on the cube {0..R}^4, extended by zero.
# Compare error with uncentred weight (base value) and centred weights phi_i=M_i phi, phi_ij=M_iM_j phi.
import numpy as np, os, sys, time
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
rng=np.random.default_rng(2586)
def bump(t):   # smooth, positive inside (1/4,3/4)
    s=(t-0.5)/0.25
    out=np.zeros_like(s); m=np.abs(s)<1; out[m]=np.exp(1-1/(1-s[m]**2)); return out
def run(R,trials=3,smooth=0):
    n=R+1
    x=np.arange(n)/R
    phi1=bump(x)
    phi=phi1[:,None,None,None]*phi1[None,:,None,None]*phi1[None,None,:,None]*phi1[None,None,None,:]
    pad=np.zeros([n+2]*4); pad[1:-1,1:-1,1:-1,1:-1]=phi
    def sh(a,m): return np.roll(a,-1,axis=m)       # forward shift tau_m
    res=[]
    for tr in range(trials):
        # random face field C on faces inside cube, B=d^*C : co-closed on the whole lattice
        B=[np.zeros([n+2]*4) for _ in range(4)]
        for a in range(4):
            for b in range(a+1,4):
                C=np.zeros([n+2]*4)
                sl=[slice(1,-1)]*4; sl[a]=slice(1,-2); sl[b]=slice(1,-2)
                C[tuple(sl)]=rng.standard_normal(C[tuple(sl)].shape)
                if smooth:
                    # low-frequency field: a few random plane waves
                    grid=np.meshgrid(*[np.arange(n+2)]*4,indexing='ij')
                    W=np.zeros([n+2]*4)
                    for _ in range(4):
                        k=rng.integers(-2,3,size=4)*np.pi/R; ph=rng.uniform(0,2*np.pi)
                        W+=np.cos(sum(k[i]*grid[i] for i in range(4))+ph)*rng.standard_normal()
                    M=np.zeros([n+2]*4); M[tuple(sl)]=1; C=W*M
                # (dA)_ab(z)=A_b(z+a)-A_b(z)-A_a(z+b)+A_a(z); transpose:
                B[b]+=np.roll(C,1,axis=a)-C
                B[a]+=-np.roll(C,1,axis=b)+C
        # co-closed check
        div=sum(np.roll(B[i],1,axis=i)-B[i] for i in range(4)); 
        nb=sum((b**2).sum() for b in B)
        def pair(weight_e,weight_f):
            s=0;loc=0;d2=0
            for a in range(4):
                for b in range(a+1,4):
                    dB=sh(B[b],a)-B[b]-sh(B[a],b)+B[a]
                    pB_a=weight_e(a)*B[a]; pB_b=weight_e(b)*B[b]
                    dp=sh(pB_b,a)-pB_b-sh(pB_a,b)+pB_a
                    s+=(dB*dp).sum(); loc+=(weight_f(a,b)*dB**2).sum()
                    core=dB[1:-1,1:-1,1:-1,1:-1]; d2+=(core**2).sum()
            return s,loc,d2
        s0,l0,d2=pair(lambda a:pad,lambda a,b:pad)
        Mi=lambda a,f: 0.5*(f+sh(f,a))
        s1,l1,_=pair(lambda a:Mi(a,pad),lambda a,b:Mi(a,Mi(b,pad)))
        res.append((np.abs(div).max(),abs(s0-l0),abs(s1-l1),nb,d2))
    r=np.array(res)
    return r
for smooth in (0,1):
    print("field:", "white noise" if not smooth else "low modes")
    for R in (8,12,16,24,32):
        t=time.time()
        r=run(R,3,smooth)
        dv=r[:,0].max(); e0=r[:,1]; e1=r[:,2]; nb=r[:,3]; d2=r[:,4]
        print(f"R={R:3d} max|div|={dv:.1e}  uncentred err/|B|^2*R^2={np.round(e0/nb*R*R,3)}  err/(|dB|^2/R)={np.round(e0/(d2/R),4)}  centred err*R^2/|B|^2={np.round(e1/nb*R*R,3)}  [{time.time()-t:.1f}s]",flush=True)
