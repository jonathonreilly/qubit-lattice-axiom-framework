# Finite checks for Theorem E.
# (1) graph lemma: G_j = complete multipartite graph with four parts, j of size 2 and 4-j of size 1.
#     Delete a set D of edges; c = number of components left. Claim: c-1 <= |D|/2, equality only for D empty or (j=0, D = all six edges).
#     It is enough to look at partitions of the vertex set: minimal |D| for a partition = number of edges between its classes.
import itertools, random, sys
import numpy as np
def partitions(n):
    def rec(i,blocks):
        if i==n: yield [list(b) for b in blocks]; return
        for b in blocks:
            b.append(i); yield from rec(i+1,blocks); b.pop()
        blocks.append([i]); yield from rec(i+1,blocks); blocks.pop()
    yield from rec(0,[])
for j in range(5):
    part=[]
    for q in range(4): part+= [q]*(2 if q<j else 1)
    n=len(part); E=[(a,b) for a in range(n) for b in range(a+1,n) if part[a]!=part[b]]
    worst=None; eq=[]
    for P in partitions(n):
        c=len(P)
        if c==1: continue
        cl=[0]*n
        for i,b in enumerate(P):
            for x in b: cl[x]=i
        d=sum(1 for a,b in E if cl[a]!=cl[b])
        gap=d/2-(c-1)
        if gap==0: eq.append((c,d))
        worst=gap if worst is None else min(worst,gap)
    print('j',j,'n',n,'edges',len(E),'min of |D|/2-(c-1):',worst,'equality at (c,d):',eq)
# (2) periodised cell patterns: if a pattern c on the 24 faces of a unit 4-cube is not pure, some vertex graph H_v is not pure (random check + all patterns with few faces)
planes=list(itertools.combinations(range(4),2))
faces=[(pl,t) for pl in planes for t in itertools.product((0,1),repeat=2)]
def mixed_density(c):
    k=0
    for v in itertools.product((0,1),repeat=4):
        h=0
        for pl in planes:
            tr=[a for a in range(4) if a not in pl]
            h+= (pl,(v[tr[0]],v[tr[1]])) in c
        k+= h not in (0,6)
    return k
mn=16
for r in (1,2,22,23):
    for comb in itertools.combinations(faces,r): mn=min(mn,mixed_density(set(comb)))
random.seed(1)
for _ in range(20000):
    r=random.randint(1,23); mn=min(mn,mixed_density(set(random.sample(faces,r))))
print('least number of mixed vertex classes (of 16) for an impure pattern:',mn)
# (3) rank test on the twisted torus 2^4 at the global twisted flat field: rank of d restricted to X against (3/2)|X|
L=2
def rank_test(L,mk,trials,rng):
    # ad components: three characters; colour a has phases exp(i pi s_a.x) , s_a in Z_2^4 determined by Omega_mu
    m,k=mk
    import itertools as it
    sig={0:(0,0),1:(1,0),2:(0,1),3:(1,1)}
    # Omega_i = quaternion units with commutators given by m=(1,1,1): i,j,k ; Omega_4 from the list with the wanted k
    om=[(1,0),(0,1),(1,1)]
    comm=lambda a,b:(a[0]*b[1]+a[1]*b[0])%2
    o4=[c for c in it.product((0,1),repeat=2) if all(comm(om[i],c)==k[i] for i in range(3))]
    if not o4: return None
    om=om+[o4[0]]
    sites=list(it.product(range(L),repeat=4)); idx={s:i for i,s in enumerate(sites)}
    P=[(s,a,b) for s in sites for a in range(4) for b in range(a+1,4)]
    mats=[]
    for col in ((1,0),(0,1),(1,1)):
        ph=[(-1)**comm(om[mu],col) for mu in range(4)]
        A=np.zeros((len(P),4*len(sites)))
        for r,(s,a,b) in enumerate(P):
            def add(site,mu,c):
                f=1; t=list(site)
                for q in range(4):
                    if t[q]>=L: t[q]-=L; f*=ph[q]
                A[r,4*idx[tuple(t)]+mu]+=c*f
            sa=list(s); sa[a]+=1; sb=list(s); sb[b]+=1
            add(s,a,1); add(sa,b,1); add(sb,a,-1); add(s,b,-1)
        mats.append(A)
    full=[np.linalg.matrix_rank(A) for A in mats]
    best=1e9
    for _ in range(trials):
        mode=rng.integers(3); n=len(P)
        if mode==0: X=rng.random(n)<rng.random()
        elif mode==1: X=np.ones(n,bool); X[rng.choice(n,rng.integers(1,12),replace=False)]=False
        else:
            l=rng.integers(4*len(sites)); X=np.all(mats[0][:,[l]]==0,axis=1)
            if rng.random()<.5: l=rng.integers(4*len(sites)); X&=np.all(mats[0][:,[l]]==0,axis=1)
        if X.all() or not X.any(): continue
        r=sum(np.linalg.matrix_rank(A[X]) for A in mats)
        best=min(best,r-1.5*X.sum())
    return full,best
rng=np.random.default_rng(3)
print('ranks on 2^4 per colour (3M=48 expected), least value of rank-(3/2)|X|:',rank_test(2,((1,1,1),(0,0,0)),1500,rng))
print('same with k=(1,1,0):',rank_test(2,((1,1,1),(1,1,0)),800,rng))
print('k=(1,0,0) has no flat field:',rank_test(2,((1,1,1),(1,0,0)),10,rng))
import math
for q in (1,2,3,4,10):
    for D in (-12.86,-9.56): print('q',q,'D_inf',D,'sup D_tw >=',round(16*math.log(1+q*math.exp(D/16))-math.log(1+q),2))
