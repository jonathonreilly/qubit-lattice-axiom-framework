# Cheap test of candidate 21 (Lemma NA): for a positive self-adjoint Markov operator P on a
# finite probability space with a finite, possibly non-abelian, group G of measure-preserving
# symmetries commuting with P, and an irreducible representation rho of dimension d:
#     sum_{j<=k} (1 - w_{1,j})  <=  2 d sum_{i<=k d} (1 - w_{rho,i})
# w_{1,j}: eigenvalues on invariant functions; w_{rho,i}: eigenvalues on the rho part, one per copy.
import itertools, math, sys
import numpy as np
rng = np.random.default_rng(20261223)

def perms(n): return [tuple(p) for p in itertools.permutations(range(n))]
def mul(p,q): return tuple(p[i] for i in q)
def inv(p):
    r=[0]*len(p)
    for i,x in enumerate(p): r[x]=i
    return tuple(r)

def characters(n):
    # character of the standard representation of S_n (dimension n-1), sign, and for S_4 the 2-dim one
    G=perms(n)
    def fix(p): return sum(1 for i,x in enumerate(p) if i==x)
    def sgn(p):
        s=1; seen=set()
        for i in range(n):
            if i in seen: continue
            l=0; j=i
            while j not in seen: seen.add(j); j=p[j]; l+=1
            if l%2==0: s=-s
        return s
    def cyc(p):
        seen=set(); c=[]
        for i in range(n):
            if i in seen: continue
            l=0;j=i
            while j not in seen: seen.add(j); j=p[j]; l+=1
            c.append(l)
        return tuple(sorted(c,reverse=True))
    ch={'triv':(1,{p:1.0 for p in G}),'sign':(1,{p:float(sgn(p)) for p in G}),
        'std':(n-1,{p:float(fix(p)-1) for p in G})}
    if n==4:
        tab={(1,1,1,1):2,(2,1,1):0,(2,2):2,(3,1):-1,(4,):0}
        ch['two']=(2,{p:float(tab[cyc(p)]) for p in G})
        ch['std*sign']=(3,{p:float((fix(p)-1)*sgn(p)) for p in G})
    return G,ch

def run(n,orbits,trials,mode):
    G,ch=characters(n); N=len(G); idx={g:i for i,g in enumerate(G)}
    M=N*orbits
    # state = (g, o); G acts by left multiplication on g
    act=np.zeros((N,M),dtype=int)
    for a,h in enumerate(G):
        for i,g in enumerate(G):
            for o in range(orbits): act[a,i*orbits+o]=idx[mul(h,g)]*orbits+o
    worst={}
    for t in range(trials):
        # random symmetric nonnegative kernel, averaged over G, then reversible Markov, then squared (positive)
        W=rng.random((M,M))
        if mode=='sparse': W=W*(rng.random((M,M))<3.0/M)*rng.exponential(1,(M,M))**4
        if mode=='wells':
            f=rng.normal(size=(M,2)); D=((f[:,None,:]-f[None,:,:])**2).sum(-1); W=np.exp(-rng.uniform(1,30)*D)*rng.random((M,M))
        W=W+W.T
        S=sum(W[np.ix_(act[a],act[a])] for a in range(N))/N
        S=S+np.eye(M)*rng.exponential(1.0)*S.sum(1).max()*rng.random()
        pi=S.sum(1); 
        if (pi<=0).any(): continue
        A=S/np.sqrt(np.outer(pi,pi)); P=A@A          # symmetric form of P = (reversible chain)^2 >= 0
        # list on invariants
        lists={}
        for name,(d,c) in ch.items():
            Pr=np.zeros((M,M))
            for a,h in enumerate(G):
                Pr[act[a],np.arange(M)]+=c[h]*d/N
            Pr=(Pr+Pr.T)/2
            ev,U=np.linalg.eigh(Pr); B=U[:,ev>0.5]
            w=np.sort(np.linalg.eigvalsh(B.T@P@B))[::-1]
            lists[name]=(d,w[::d])                    # one entry per copy of rho
        w1=lists['triv'][1]
        for name,(d,w) in lists.items():
            if name=='triv': continue
            for k in range(1,len(w1)+1):
                h=k*d
                wi=w[:h]; missing=h-len(wi)
                rhs=2*d*(np.sum(1-wi)+missing); lhs=np.sum(1-w1[:k])
                key=(name,d); r=lhs/max(rhs,1e-300)
                if rhs>1e-12: worst[key]=max(worst.get(key,0),r)
    return worst
for n,orb,tr in [(3,3,400),(3,6,200),(4,2,60)]:
    for mode in ['dense','sparse','wells']:
        print('S_%d'%n,'orbits',orb,mode,{k:round(v,4) for k,v in run(n,orb,tr,mode).items()}); sys.stdout.flush()
