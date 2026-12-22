# G4: (K7)-(K9), (K11), (K13) with the source's own constants, as matrix algebra.
# Gaussian exterior in 1+1 dimensions (N columns, layers 1..m-1, both ends Dirichlet), stiffness = lattice Laplacian + 2/beta
# minus a frozen nonnegative correction Wc (plays the role of U).  theta = 449/r^2, gamma = 1/r^2, r >= 22 so theta < 1.
import numpy as np, time
rng=np.random.default_rng(2550)
N,m,r,beta=72,26,22,50.0; k=m-1; n=N*k; gam=1/r**2; th=449*gam
def ix(t,x): return t*N+(x%N)
K=np.zeros((n,n))
for t in range(k):
    for x in range(N):
        i=ix(t,x); K[i,i]+=2+2+2/beta
        if t+1<k: j=ix(t+1,x); K[i,j]-=1; K[j,i]-=1
        j=ix(t,x+1); K[i,j]-=1; K[j,i]-=1
d=np.abs(np.arange(N)[:,None]-np.arange(N)[None,:]); d=np.minimum(d,N-d)
phi=np.maximum(1-d/r,0); tau=phi/np.sqrt((phi**2).sum(1))[:,None]        # tau[z,x]
def run(name,Wc,vs):
    W=K-np.diag(Wc); lam,E=np.linalg.eigh(W)
    H=np.diag(1/np.sqrt(np.linalg.eigvalsh(K)))  # only to assert positivity
    assert lam[0]>0
    # generalised problem U z = q (W+U) z, W+U=K ; use Cholesky of K
    C=np.linalg.cholesky(K); Ci=np.linalg.inv(C); q,Z=np.linalg.eigh(Ci@np.diag(Wc)@Ci.T)
    boxes=[]
    for z in range(N):
        xs=np.where(tau[z]>0)[0]; idx=(np.arange(r)[:,None]*N+xs[None,:]).ravel()
        A=W[np.ix_(idx,idx)]+gam*np.eye(len(idx)); boxes.append((xs,np.linalg.inv(A)[:len(xs),:len(xs)],Wc[idx].max()))
    for vn,v in vs:
        b=np.zeros(n); b[:N]=np.sqrt(beta)*v; M2=beta*(v@v)
        a2=(E.T@b)**2; P=(a2/lam).sum(); Ph=(a2/lam)[lam>=th].sum(); Pl=P-Ph
        c2=(Z.T@(Ci@b))**2; mass=c2.sum()
        Yz=np.array([ (v[xs]*tau[z,xs])@G@(v[xs]*tau[z,xs])*beta for z,(xs,G,_) in enumerate(boxes)]); mz=np.array([beta*((v[xs]*tau[z,xs])**2).sum() for z,(xs,_,_) in enumerate(boxes)])
        dirty=np.array([w>0 for _,_,w in boxes]); rat=Yz/np.maximum(mz,1e-300)
        k11=0
        for ep in (1e-3,1e-2,0.1,0.5,1.0):
            R=(c2/(1-q))[1-q<ep].sum(); k11=max(k11,np.sqrt(Pl)/(np.sqrt(R)+np.sqrt(beta*th/(2*ep)*P)))
        print("  %-9s %-8s lam_0=%.2e q_max=%.5f Var/M^2=%8.3f mass/M^2=%.3f | P_high/M^2=%.4f <= 2 P_box/M^2=%.4f %s | clean box max Y/M^2=%.3f dirty=%8.3f | (K11) ratio %.3f"%(name,vn,lam[0],q.max(),P/M2,mass/M2,Ph/M2,2*Yz.sum()/M2,Ph<=2*Yz.sum(),rat[~dirty].max() if (~dirty).any() else float('nan'),rat[dirty].max() if dirty.any() else float('nan'),k11))
x=np.arange(N); vs=[("uniform",np.ones(N)),("wave",np.cos(2*np.pi*x/N)),("random",rng.normal(size=N)),("onelink",(x==N//2)*1.0),("bump",np.exp(-((x-N/2)/4.0)**2))]
t0=time.time(); run("free",np.zeros(n),vs)
W=np.zeros(n)                       # a compact well next to layer 1, tuned to be almost critical
for t in range(0,5):
    for dx in range(-3,4): W[ix(t,N//2+dx)]=1.0
def lam0(s): return np.linalg.eigvalsh(K-np.diag(s*W))[0]
lo,hi=0.0,4.0
for _ in range(14):
    mid=(lo+hi)/2
    if lam0(mid)>0: lo=mid
    else: hi=mid
run("well",lo*W,vs); W2=np.zeros(n); W2[rng.choice(n,size=60,replace=False)]=0.8; s=1.0
while np.linalg.eigvalsh(K-np.diag(s*W2))[0]<=0: s*=0.9
run("scatter",s*W2,vs); print("  well strength %.4f, r^2=%d, 33 r^2=%d, time %.0f s"%(lo,r*r,33*r*r,time.time()-t0))
