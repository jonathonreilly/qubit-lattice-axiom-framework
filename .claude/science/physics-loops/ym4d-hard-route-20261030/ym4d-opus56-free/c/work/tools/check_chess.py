# Sharper test of the chessboard estimate of Lemma B.2: probabilities of prescribed cell patterns on closed cells, s=2, torus 4x4, Ising spins with a priori weight.
# Also shows that the estimate would be false with translations in place of the reflections r_k.
import math,random
random.seed(3)
s=2;N=2;n=4
sites=[(i,j) for i in range(n) for j in range(n)]; ix={p:k for k,p in enumerate(sites)}
Q=[(i,j) for i in range(s+1) for j in range(s+1)]
cells=[(a,b) for a in range(N) for b in range(N)]
def cm(k,z,refl):
    r=[]
    for mu in (0,1): r.append((s*k[mu]+(z[mu] if (k[mu]%2==0 or not refl) else s-z[mu]))%n)
    return ix[tuple(r)]
edges=[(ix[p],ix[((p[0]+1)%n,p[1])]) for p in sites]+[(ix[p],ix[(p[0],(p[1]+1)%n)]) for p in sites]
for refl in (True,False):
    maps=[[cm(k,z,refl) for z in Q] for k in cells]
    worst=0; viol=0
    for bet,pri in ((0.6,(1.0,0.4)),(-0.8,(1.0,0.9)),(1.2,(1.0,0.2))):
        P=[]; Z=0; allsame={}
        for c in range(2**(n*n)):
            sp=[(c>>i)&1 for i in range(n*n)]
            W=math.exp(bet*sum(1 if sp[a]==sp[b] else -1 for a,b in edges))
            for x in sp: W*=pri[x]
            Z+=W
            code=[sum(sp[m]<<i for i,m in enumerate(mp)) for mp in maps]
            P.append((code,W))
        # functions F_a = indicator of random sets of patterns, containing the pattern of a random configuration
        for rep in range(30):
            sets=[]
            base=P[random.randrange(len(P))][0]
            for a in range(4):
                t=set([base[a]]); 
                for _ in range(random.choice((0,3,40))): t.add(random.randrange(2**9))
                sets.append(t)
            l=0; r=[0]*4
            for code,W in P:
                if all(code[a] in sets[a] for a in range(4)): l+=W
                for a in range(4):
                    if all(code[b] in sets[a] for b in range(4)): r[a]+=W
            rhs=1
            for a in range(4): rhs*=(r[a]/Z)**0.25
            l/=Z
            if l>rhs*(1+1e-9): viol+=1
            if rhs>0: worst=max(worst,l/rhs)
    print("reflections" if refl else "translations (wrong)","violations",viol,"of 90, largest finite ratio %.4f"%worst)
