# Check of the new lemma (review.md L63-L67, version of 00:18): constants 24 (P2, section 9.2) and 2/(1-sqrt(d/m)) (own proof).
# 1. sup of ||F'(M)||^2 for F(M)=MM*/|M|  (claimed 2).  2. Lipschitz constant of A -> |A| (claimed sqrt 2).
# 3. reversible chains with S_3 symmetry: lowest invariant level against the levels of the 2-dimensional representation.
import numpy as np, itertools
rng=np.random.default_rng(5)
def F(M): return M@M.T/np.linalg.norm(M)
def absm(A):
    u,s,vt=np.linalg.svd(A,full_matrices=False); return vt.T@np.diag(s)@vt
b1=b2=0
for _ in range(20000):
    d=rng.integers(1,4); h=rng.integers(1,6)
    M=rng.normal(size=(h,d))*10**rng.uniform(-2,1,size=(1,d)); e=1e-6*np.linalg.norm(M)
    N=rng.normal(size=(h,d)); 
    if rng.random()<.5: N=np.outer(rng.normal(size=h),rng.normal(size=d))
    N*=e/np.linalg.norm(N)
    b1=max(b1,np.linalg.norm(F(M+N)-F(M-N))/(2*e))
    b2=max(b2,np.linalg.norm(absm((M+N).T)-absm((M-N).T))/(2*e))
print("largest difference quotients: MM*/|M|",b1," |A|",b2," sqrt2",2**.5)
for d in (1,2,3): print("d",d,"P2 constant",2*d*(d+1),"own constant",2/(1-(d/(d+1))**.5))
# chains on k copies of S_3 (free orbits) and random invariant symmetric rates
S=list(itertools.permutations(range(3))); idx={p:i for i,p in enumerate(S)}
mul=lambda p,q: tuple(p[q[i]] for i in range(3))
worst=0;worst24=0
for t in range(400):
    k=rng.integers(1,6); n=6*k; K=np.zeros((n,n))
    amp=10**rng.uniform(-4,0)
    for a in range(k):
        for b in range(k):
            f=rng.exponential(size=6)**rng.uniform(1,6)*(1 if a==b else amp)
            for i,p in enumerate(S):
                for j,q in enumerate(S):
                    inv=[None]*3
                    for r in range(3): inv[p[r]]=r
                    K[6*a+i,6*b+j]=f[idx[mul(tuple(inv),q)]]      # depends on p^-1 q: invariant under left translations
    K=K+K.T; pi=K.sum(1); T=K/np.sqrt(np.outer(pi,pi)); T=(T@T)     # square makes it positive
    # projector on left-invariant functions: average over the orbit (same block)
    P0=np.kron(np.eye(k),np.ones((6,6))/6)
    chi={}
    # character projector of the 2-dim representation under left action
    P2=np.zeros((n,n))
    for g in S:
        L=np.zeros((6,6))
        for j,q in enumerate(S): L[idx[mul(g,q)],j]=1
        fix=sum(g[i]==i for i in range(3)); c=fix-1
        P2+=2/6*c*np.kron(np.eye(k),L)
    w0=np.sort(np.linalg.eigvalsh(P0@T@P0))[::-1]; w2=np.sort(np.linalg.eigvalsh(P2@T@P2))[::-1]
    w0=np.concatenate([w0[:k],np.zeros(3)])
    e2=1-w2[:2*2*k][::2]; e2=np.concatenate([e2,np.ones(3)])          # one per copy
    lhs=1-w0[1]; D=e2[2]                                               # 3 copies = d+1
    if D>1e-12: worst=max(worst,lhs/D)
print("S_3 chains: largest (lowest invariant level)/(3rd copy of the 2-dim representation) =",worst,"(bounds 12 and",2/(1-(2/3)**.5),")")
