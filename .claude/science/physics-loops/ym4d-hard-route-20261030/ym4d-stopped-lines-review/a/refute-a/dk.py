# signed determinants: direct construction of the signed nonbacktracking matrix traces via power sums from brute force matrices (integers)
from fractions import Fraction as F
from itertools import product
V=[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]
idx={v:i for i,v in enumerate(V)}
def closed(sig,n):
    # trace N_sigma^j for j<=n, by iterating over start arcs using translation symmetry: start arcs at origin only (27 translations), 6 arcs
    arcs=[]
    aid={}
    for v in V:
        for d in range(3):
            for s in (1,2):
                w=list(v); w[d]=(w[d]+s)%3; w=tuple(w); aid[(v,w)]=len(arcs); arcs.append((idx[v],idx[w],d))
    nxt=[]
    for (a,b,d) in arcs:
        l=[]
        for (vb,w),i in aid.items():
            if idx[vb]==b and idx[w]!=a: l.append(i)
        nxt.append(l)
    tr=[0]*(n+1)
    starts=[i for i,(a,b,d) in enumerate(arcs) if a==0]
    for st in starts:
        vec=[0]*len(arcs); vec[st]=1
        for j in range(1,n+1):
            new=[0]*len(arcs)
            for i,x in enumerate(vec):
                if x:
                    for k in nxt[i]: new[k]+=x*sig[arcs[k][2]]
            vec=new
            tr[j]+=vec[st]*27
    return tr
n=12
def coeffs(tr):
    c=[1]
    for k in range(1,n+1):
        s=sum(2*tr[i]*c[k-i] for i in range(1,k+1)); assert s%k==0; c.append(s//k)
    return c
tot=[0]*(n+1)
for sig in product((1,-1),repeat=3):
    c=coeffs(closed(sig,n)); tot=[a+b for a,b in zip(tot,c)]
print("d_k:",[F(t,8) for t in tot])
