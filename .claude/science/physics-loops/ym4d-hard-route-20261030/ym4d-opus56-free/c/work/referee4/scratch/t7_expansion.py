# Test 7: the expansion over S of B.5 on a coarse lattice N0=4, N1=2 with alpha in the cyclic subgroup Z_4 of R/4piZ,
# random positive cell functions u_k(alpha at 4 corners) invariant under a common shift.  Exhaustive.
# checks: (i) terms S that do not connect L_0 and L_j give 0;  (ii) |E O O'| <= P(L_0 ~ L_j)
import itertools, math, random, cmath
random.seed(4)
N0,N1=4,2; q=4
V=[(a,b) for a in range(N0) for b in range(N1)]; iv={v:i for i,v in enumerate(V)}
cells=[(a,b) for a in range(N0) for b in range(N1)]
corn=[[iv[a,b],iv[(a+1)%N0,b],iv[a,(b+1)%N1],iv[(a+1)%N0,(b+1)%N1]] for a,b in cells]
def comp(S):
    p=list(range(len(V)))
    def fd(x):
        while p[x]!=x: x=p[x]
        return x
    for k in S:
        r=[fd(c) for c in corn[k]]
        for t in r[1:]: p[fd(t)]=fd(r[0])
    return [fd(x) for x in range(len(V))]
subsets=[[k for k in range(8) if s>>k&1] for s in range(256)]
comps=[comp(S) for S in subsets]
for trial in range(4):
    amp=[0.1,0.5,1.5,3.0][trial]
    U=[]
    for k in range(8):
        U.append({d:math.exp(amp*random.gauss(0,1)) for d in itertools.product(range(q),repeat=3)})
    M=[min(u.values()) for u in U]
    Z=0.0; term=[[0j]*256 for _ in range(3)]; prob=[0.0]*256; full=[0j]*3
    # O = random functions of the alphas on L_0 with charge 1, O' charge -1 function on L_j plus arbitrary function
    O=[cmath.exp(2j*math.pi*random.random())*random.random() for _ in range(q)]
    Op=[[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(q*q)] for _ in range(3)]
    mx=[max(abs(z) for z in o) for o in Op]
    for al in itertools.product(range(q),repeat=8):
        us=[]
        for k in range(8):
            c=corn[k]; a0=al[c[0]]
            us.append(U[k][(al[c[1]]-a0)%q,(al[c[2]]-a0)%q,(al[c[3]]-a0)%q])
        w=1.0
        for x in us: w*=x
        Z+=w
        o=cmath.exp(2j*math.pi*al[iv[0,0]]/q)*O[(al[iv[0,1]]-al[iv[0,0]])%q]
        # product over S via doubling
        pr=[1.0]
        for k in range(8):
            pr=[x*M[k] for x in pr]+[x*(us[k]-M[k]) for x in pr]
        os=[o*Op[j-1][al[iv[j,0]]*q+al[iv[j,1]]] for j in (1,2,3)]
        for s in range(256):
            p=pr[s]; prob[s]+=p
            for j in range(3): term[j][s]+=p*os[j]
        for j in range(3): full[j]+=w*os[j]
    for j in (1,2,3):
        con=[any(comps[s][iv[0,b]]==comps[s][iv[j,c]] for b in range(N1) for c in range(N1)) for s in range(256)]
        bad=max([abs(term[j-1][s])/Z for s in range(256) if not con[s]])
        P=sum(prob[s] for s in range(256) if con[s])/Z
        lhs=abs(full[j-1])/Z; rhs=P*mx[j-1]*max(abs(z) for z in O)
        print("amp %.1f j=%d  max|unconnected term|=%.1e  |E OO'|=%.4e <= |O||O'| P(conn)=%.4e  %s"%(amp,j,bad,lhs,rhs,lhs<=rhs))
