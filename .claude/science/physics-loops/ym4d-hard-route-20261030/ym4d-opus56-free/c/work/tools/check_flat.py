# Check of steps (2)-(3) in the proof of Proposition B.5 on a toy version:
# coarse torus N0 x N1, angles alpha in Z_q at the vertices, cell functions F_k of the four corner angles,
# invariant under a common shift, twist (th0,th1) in Z_q^2.
# For every set S of cells that does not wind, sum_alpha prod_{k in S}(u_k-m_k) must be the same with and without twist.
import random, itertools, sys
from collections import deque
random.seed(5)
def winds(S,N0,N1):
    S=set(S); seen={}
    for k0 in S:
        if k0 in seen: continue
        seen[k0]=(0,0); dq=deque([(k0[0],k0[1])])   # lifts as integer pairs, first lift = k0
        lift={k0:(k0[0],k0[1])}
        while dq:
            i,j=dq.popleft()
            for di in (-1,0,1):
                for dj in (-1,0,1):
                    if di==0 and dj==0: continue
                    a,b=i+di,j+dj; c=(a%N0,b%N1)
                    if c not in S: continue
                    if c in lift:
                        if lift[c]!=(a,b): return True
                    else:
                        lift[c]=(a,b); seen[c]=1; dq.append((a,b))
    return False
def run(N0,N1,q,nsets):
    V=[(i,j) for i in range(N0) for j in range(N1)]
    idx={v:n for n,v in enumerate(V)}
    # random positive cell functions of the three differences
    F={}
    for k in V:
        F[k]={d:random.random()+0.05 for d in itertools.product(range(q),repeat=3)}
    m={k:min(F[k].values()) for k in V}
    def corner(alpha,X,th):  # alpha-hat at a point of the covering
        i,j=X
        return (alpha[idx[(i%N0,j%N1)]]+(i//N0)*th[0]+(j//N1)*th[1])%q
    def u(alpha,k,th):
        i,j=k
        c=[corner(alpha,X,th) for X in ((i,j),(i+1,j),(i,j+1),(i+1,j+1))]
        return F[k][tuple((x-c[0])%q for x in c[1:])]
    configs=list(itertools.product(range(q),repeat=len(V)))
    ths=[(1%q,0),(0,1%q),(1%q,(q-1)%q)]
    tab0={k:[u(a,k,(0,0))-m[k] for a in configs] for k in V}
    tab={th:{k:[u(a,k,th)-m[k] for a in configs] for k in V} for th in ths}
    allsets=[S for r in range(1,len(V)+1) for S in itertools.combinations(V,r)]
    if len(allsets)>nsets: allsets=random.sample(allsets,nsets)
    worst=0; n_no=n_w=0; differ=0
    for S in allsets:
        w=winds(S,N0,N1)
        p0=[1.0]*len(configs)
        for k in S:
            t=tab0[k]; p0=[x*y for x,y in zip(p0,t)]
        s0=sum(p0)
        for th in ths:
            p=[1.0]*len(configs)
            for k in S:
                t=tab[th][k]; p=[x*y for x,y in zip(p,t)]
            s1=sum(p); d=abs(s1-s0)/s0
            if not w: worst=max(worst,d)
            elif d>1e-9: differ+=1
        if w: n_w+=1
        else: n_no+=1
    print("N=%dx%d q=%d: %d sets without winding, largest relative difference %.2e; %d sets with winding, %d of %d cases differ"%(N0,N1,q,n_no,worst,n_w,differ,3*n_w))
run(2,4,3,255)
run(4,2,2,255)
run(3,3,3,60)   # odd sides are allowed here, reflections play no role in this step
