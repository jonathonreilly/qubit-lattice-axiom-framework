"""GUIDE only. (11) on the 2D Ising torus (symmetric, positive transfer), and the domination used in (17)
on small random reflection-positive kernels. Criterion fixed in advance: any relative violation above 1e-9."""
import numpy as np, itertools
def ising_logW(i,j,K):
    # transfer over i steps on a ring of j spins, symmetric splitting, normalised with positive weights
    s=np.array(list(itertools.product([1,-1],repeat=j)))
    ring=(s*np.roll(s,-1,axis=1)).sum(1)
    V=np.exp(K*ring/2); T=np.exp(K*(s@s.T))*V[:,None]*V[None,:]
    w=np.linalg.eigvalsh(T); w=np.clip(w,0,None)
    m=w.max(); return i*np.log(m)+np.log(((w/m)**i).sum()), np.log(m), w/m
viol=0; n=0; worst=0
for K in [0.05,0.1,0.2,0.3,0.4,0.44,0.5,0.7,1.0]:
    g={}
    for j in range(3,10):
        for i in range(3,10):
            L,e,w=ising_logW(i,j,K); g[(i,j)]=L-i*e
    # symmetry W(i,j)=W(j,i) check
    for i in range(3,10):
        for j in range(i+1,10):
            for H in range(j,10):
                lhs=g[(i,H)]; rhs=H/(j-i)*g[(i,j)]; n+=1; worst=max(worst,lhs/rhs)
                if lhs>rhs*(1+1e-9): viol+=1; print("viol",K,i,j,H,lhs,rhs)
print("(11) Ising tests",n,"violations",viol,"largest lhs/rhs",round(worst,4))
rng=np.random.default_rng(7); v=0; w2=0; cnt=0
for t in range(300):
    n=int(rng.integers(3,7)); A=rng.uniform(0.1,1,size=(n,n)); K=A@A.T; K/=np.linalg.eigvalsh(K).max()
    P=lambda k: np.linalg.matrix_power(K,k)
    v1,v2,g1,g2=[int(x) for x in rng.integers(1,4,size=4)]; F=min(g1,g2)
    tot=v1+v2+g1+g2; M=lambda k: np.trace(P(k))
    # joint density of the two slab-end pairs, times slab masses
    Q=np.einsum('ab,bc,cd,da->abcd',P(v1),P(g1),P(v2),P(g2))/M(tot)
    d1=np.sqrt(np.diag(P(g1))); d2=np.sqrt(np.diag(P(g2)))
    R1=d2[:,None]*P(v1)*d1[None,:]; R2=d1[:,None]*P(v2)*d2[None,:]
    R1/=R1.sum(); R2/=R2.sum()
    rat=(Q/np.einsum('ab,cd->abcd',R1,R2)).max()/M(F)**2; cnt+=1; w2=max(w2,rat)
    if rat>1+1e-9: v+=1
print("(17) domination tests",cnt,"violations",v,"largest ratio to M(F)^2",round(w2,4))
