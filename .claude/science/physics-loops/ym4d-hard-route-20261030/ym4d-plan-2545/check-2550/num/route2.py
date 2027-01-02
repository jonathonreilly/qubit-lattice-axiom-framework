# G6: second route to the paid band. (1) Gaussian 1+1 slab with frozen correction; (2) coloured links with random plaquette blocks.
import numpy as np, time
rng=np.random.default_rng(66); t0=time.time(); ok=True
# ---------- (1)
N,m,r,beta=72,26,22,50.0; k=m-1; n=N*k; gam=1/r**2
ix=lambda t,x: t*N+(x%N)
K=np.zeros((n,n))
for t in range(k):
    for x in range(N):
        i=ix(t,x); K[i,i]+=4+2/beta
        if t+1<k: j=ix(t+1,x); K[i,j]-=1; K[j,i]-=1
        j=ix(t,x+1); K[i,j]-=1; K[j,i]-=1
d=np.abs(np.arange(N)[:,None]-np.arange(N)[None,:]); d=np.minimum(d,N-d)
x=np.arange(N); vs=[("uniform",np.ones(N)),("wave",np.cos(2*np.pi*x/N)),("random",rng.normal(size=N)),("onelink",(x==N//2)*1.0),("far",(x==0)*1.0)]
def slab(name,Wc,s):
    global ok
    W=K-np.diag(Wc); lam,E=np.linalg.eigh(W); assert lam[0]>0
    th1=4*gam+s; nr=N*r; Wr=W[:nr,:nr]+s*np.eye(nr); Vd=np.where(Wc[:nr]>s/8,Wc[:nr],0.0); w=max(Vd.max(),1e-300)
    G0=np.linalg.inv(Wr)[:N,:N]; D1=np.linalg.inv(Wr+np.diag(Vd))[:,:N]
    eta=np.arccosh(1+s/8)                         # 2(cosh eta-1) = s/4 : two spatial neighbours, coupling one
    g2=np.exp(-2*eta*d); bad=(Vd.reshape(r,N)>0).sum(0); eps=g2@bad
    for vn,v in vs:
        b=np.sqrt(beta)*v; bf=np.zeros(n); bf[:N]=b; a2=(E.T@bf)**2; Ph=(a2/lam)[lam>=th1].sum(); Var=(a2/lam).sum()
        Y=b@G0@b; p=(D1@b).reshape(r,N); lhs=(p**2)@g2; rhs=(b**2)@g2; q=(lhs/rhs[None,:]).max(); up=(b**2*(1+(1+w/s)*w*eps)).sum()
        good=Ph<=2*Y*(1+1e-10) and q<=1+1e-10 and Y<=up*(1+1e-10); ok&=good
        print("  %-8s s=%.4f theta_1=%.4f eta*r=%.2f %-8s Var/M2=%8.2f P_high/M2=%.4f <= 2Y/M2=%8.3f | (b) max ratio %.4f | (c) Y/M2=%.3f <= %.3g : %s"%(name,s,th1,eta*r,vn,Var/(b@b),Ph/(b@b),2*Y/(b@b),q,Y/(b@b),up/(b@b),good))
W=np.zeros(n)
for t in range(5):
    for dx in range(-3,4): W[ix(t,N//2+dx)]=0.2712
for s in (gam,20*gam):
    slab("free",np.zeros(n),s); slab("well",W,s)
# ---------- (2) links (x,mu) on an L1 x L2 torus, 3 colours, layers 1..r
def coloured(L1,L2,r,s,seed):
    global ok
    rg=np.random.default_rng(seed); S=L1*L2; nl=2*S; dim=3*nl
    li=lambda a,b,mu: 2*((a%L1)*L2+(b%L2))+mu
    B=np.zeros((dim,dim)); hb=0
    for a in range(L1):
        for b in range(L2):
            sl=[li(a,b,0),li(a+1,b,1),li(a,b+1,0),li(a,b,1)]; H=np.zeros((12,12)); c=rg.uniform(-1,1)
            for u in range(4):
                H[3*u:3*u+3,3*u:3*u+3]=c*np.eye(3)
                for w in range(u):
                    M=rg.normal(size=(3,3)); M/=np.linalg.norm(M,2); H[3*u:3*u+3,3*w:3*w+3]=M; H[3*w:3*w+3,3*u:3*u+3]=M.T
            e,Z=np.linalg.eigh(H); A=(Z*np.maximum(e,0))@Z.T              # Hessian plus its negative part
            id_=np.concatenate([np.arange(3*q,3*q+3) for q in sl]); B[np.ix_(id_,id_)]+=A
    e0=np.linalg.eigvalsh(B)[0]
    pos=np.array([(a,b) for a in range(L1) for b in range(L2) for mu in (0,1)]); dd=np.abs(pos[:,None,:]-pos[None,:,:]); dd=np.minimum(dd,np.array([L1,L2])-dd).max(-1)
    T=2*np.eye(r)-np.eye(r,k=1)-np.eye(r,k=-1); tl,tv=np.linalg.eigh(T); bl,bv=np.linalg.eigh(B)
    def ratio(eta,trials=40):
        g2=np.exp(-2*eta*dd); best=0
        for j in range(trials):
            b=rg.normal(size=dim) if j%2 else np.repeat((np.arange(nl)==rg.integers(nl))*1.0,3)*rg.normal(size=dim)
            y=bv.T@b; P=np.stack([bv@(sum(tv[kk,i]*tv[0,i]/(tl[i]+bl+s) for i in range(r))*y) for kk in range(r)])
            q2=(P.reshape(r,nl,3)**2).sum(-1)@g2; rh=(b.reshape(nl,3)**2).sum(-1)@g2; best=max(best,(q2/rh[None,:]).max())
        return best
    eta=np.sqrt(s)/15; q=ratio(eta); ok&=q<=1+1e-10; wide=[(e,ratio(e)) for e in (0.5,1.0,2.0,4.0)]
    print("  L=%dx%d r=%d s=%.2f: least eigenvalue of the layer matrix %.1e ; proved eta=%.4f max ratio %.4f : %s ; larger eta: %s"%(L1,L2,r,s,e0,eta,q,q<=1+1e-10,", ".join("%.1f -> %.3g"%z for z in wide)))
for L1,L2,r_,s,seed in ((12,6,6,1.0,1),(16,4,8,0.25,2),(10,10,4,1.0,3)): coloured(L1,L2,r_,s,seed)
print("ALL HOLD:",bool(ok)," time %.0f s"%(time.time()-t0))
