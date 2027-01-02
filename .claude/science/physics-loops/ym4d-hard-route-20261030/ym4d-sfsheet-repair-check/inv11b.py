# Randomized exact test of the explicit flat inverse (11) on the (6,3,3,3) torus, tree coordinates.
import itertools as it, random
from fractions import Fraction as Fr
from math import factorial
from collections import defaultdict
d=4; P=(6,6,3,3)
sites=list(it.product(*(range(L) for L in P))); sidx={x:i for i,x in enumerate(sites)}; V_f=len(sites)
def sh(x,mu,s=1):
    y=list(x); y[mu]=(y[mu]+s)%P[mu]; return tuple(y)
nb=V_f*d; bid=lambda x,mu: sidx[x]*d+mu
roots=[x for x in sites if all(c%3==0 for c in x)]
res=lambda x: tuple((c+1)%3-1 for c in x)
rootof=lambda x: tuple((x[i]-res(x)[i])%P[i] for i in range(d))
# tree: parent sets the first nonzero offset to zero
tree={}   # child site -> (bond id, orientation): +1 if bond is parent->child
for x in sites:
    r=res(x)
    nz=[i for i in range(d) if r[i]]
    if not nz: continue
    j=nz[0]
    if r[j]>0: p=sh(x,j,-1); tree[x]=(bid(p,j),+1,p)
    else: p=sh(x,j,+1); tree[x]=(bid(x,j),-1,p)
treeb={v[0] for v in tree.values()}
nontree=[e for e in range(nb) if e not in treeb]; ntidx={e:i for i,e in enumerate(nontree)}; nt=len(nontree)
order=sorted(tree,key=lambda x: sum(1 for c in res(x) if c))
def J(h):
    psi=defaultdict(Fr)
    for x in order:
        e,o,p=tree[x]; psi[x]=psi[p]+o*h[e]
    out=[Fr(0)]*nt
    for e in nontree:
        x=sites[e//d]; mu=e%d
        out[ntidx[e]]=h[e]-(psi[sh(x,mu)]-psi[x])
    return out
# J as sparse columns for J^T
Jcols=[]
for e in range(nb):
    h=[Fr(0)]*nb; h[e]=Fr(1)
    Jcols.append({i:v for i,v in enumerate(J(h)) if v})
def JT(y):
    return [sum(v*y[i] for i,v in Jcols[e].items()) for e in range(nb)]
# plaquettes and H_t
plaq=[]
for x in sites:
    for mu,nu in it.combinations(range(d),2):
        plaq.append(((bid(x,mu),1),(bid(sh(x,mu),nu),1),(bid(sh(x,nu),mu),-1),(bid(x,nu),-1)))
def Hfull(h):
    out=[Fr(0)]*nb
    for p in plaq:
        f=sum(s*h[e] for e,s in p)
        if f:
            for e,s in p: out[e]+=s*f
    return out
# coarse rows
crow=[(y,mu) for y in roots for mu in range(d)]; nr=len(crow)
Qrows=[]
Srows=[]
for (y,mu) in crow:
    q=defaultdict(Fr); s=defaultdict(Fr)
    for t in it.product((-1,0,1),repeat=d):
        steps=[(k,sg) for k,sg in enumerate(t) if sg]
        x0=y
        for k,sg in steps: x0=sh(x0,k,sg)
        for kk in range(3): s[bid(sh(x0,mu,kk),mu)]+=Fr(1,81)
        for out in it.permutations(steps):
            wt=Fr(1,81*factorial(len(steps)))
            word=list(out)+[(mu,1)]*3+[(k,-sg) for k,sg in reversed(out)]
            x=y
            for k,sg in word:
                if sg>0: q[bid(x,k)]+=wt; x=sh(x,k)
                else: x=sh(x,k,-1); q[bid(x,k)]-=wt
    Qrows.append({e:v for e,v in q.items() if v}); Srows.append(dict(s))
Q=lambda h: [sum(v*h[e] for e,v in r.items()) for r in Qrows]
def QT(l):
    out=[Fr(0)]*nb
    for c,r in enumerate(Qrows):
        for e,v in r.items(): out[e]+=v*l[c]
    return out
S0s=lambda h: [sum(v*h[e] for e,v in r.items()) for r in Srows]
def S0sT(l):
    out=[Fr(0)]*nb
    for c,r in enumerate(Srows):
        for e,v in r.items(): out[e]+=v*l[c]
    return out
ci={c:i for i,c in enumerate(crow)}
ridx={y:i for i,y in enumerate(roots)}
Lc=tuple(p//3 for p in P)
def cshift(y,mu): 
    z=list(y); z[mu]=(z[mu]+3)%P[mu]; return tuple(z)
dccols=[]
for y in roots:
    col=[Fr(0)]*nr
    for mu in range(d):
        col[ci[(y,mu)]]-=1; col[ci[(cshift(y,mu),mu)]]+=1   # (d_c psi)(y,mu)=psi(y+3e)-psi(y)
    dccols.append(col)
def rangebasis(cols):
    basis=[]
    for c in cols:
        v=c[:]
        for b,piv in basis:
            if v[piv]: f=v[piv]/b[piv]; v=[a-f*x for a,x in zip(v,b)]
        nzp=next((i for i,a in enumerate(v) if a),None)
        if nzp is not None: basis.append((v,nzp))
    return [b for b,_ in basis]
def solve(A,b):
    n=len(A); M=[row[:]+[bb] for row,bb in zip(A,b)]
    for k in range(n):
        p=next(r for r in range(k,n) if M[r][k]); M[k],M[p]=M[p],M[k]
        for r in range(n):
            if r!=k and M[r][k]:
                f=M[r][k]/M[k][k]; M[r]=[a-f*c for a,c in zip(M[r],M[k])]
    return [M[i][n]/M[i][i] for i in range(n)]
def projector(Bs):
    G_=[[sum(a*b for a,b in zip(u,v)) for v in Bs] for u in Bs]
    def Pj(b):
        if not Bs: return [Fr(0)]*len(b)
        z=solve(G_,[sum(a*x for a,x in zip(u,b)) for u in Bs])
        return [sum(Bs[a][i]*z[a] for a in range(len(Bs))) for i in range(len(b))]
    return Pj
Pg=projector(rangebasis(dccols))
Pt=lambda b: [bi-pi for bi,pi in zip(b,Pg(b))]
K=lambda h: Pt(S0s(h)); KT=lambda b: S0sT(Pt(b))
# V: coarse value on the n crossing links of each face
def Vop(b):
    out=[Fr(0)]*nt
    for c,(y,mu) in enumerate(crow):
        for tp in it.product((-1,0,1),repeat=d-1):
            t=list(tp); t.insert(mu,1); x=y
            for k in range(d): x=sh(x,k,t[k])
            out[ntidx[bid(x,mu)]]+=b[c]
    return out
Vcols=[Vop([Fr(int(i==c)) for i in range(nr)]) for c in range(nr)]
VT=lambda y: [sum(Vcols[c][i]*y[i] for i in range(nt) if Vcols[c][i]) for c in range(nr)]
# kernels G1,G2: (1/V) sum_{q!=0} cos(q.x)/a(q)^j, exact cos table
cos6=[Fr(1),Fr(1,2),Fr(-1,2),Fr(-1),Fr(-1,2),Fr(1,2)]
qs=list(it.product(range(6),range(6),range(3),range(3)))
def aq(q): return (2-2*cos6[q[0]])+(2-2*cos6[q[1]])+sum(2-2*cos6[(2*q[i])%6] for i in (2,3))
G=[[Fr(0)]*V_f for _ in range(3)]
for x in sites:
    i=sidx[x]
    for q in qs:
        a=aq(q)
        if a==0: continue
        ph=(q[0]*x[0]+q[1]*x[1]+2*(q[2]*x[2]+q[3]*x[3]))%6
        G[1][i]+=cos6[ph]/a; G[2][i]+=cos6[ph]/(a*a)
    G[1][i]/=V_f; G[2][i]/=V_f
diff=lambda x,y: tuple((x[k]-y[k])%P[k] for k in range(d))
conv=lambda Gk,f: [sum(Gk[sidx[diff(x,y)]]*f[sidx[y]] for y in sites if f[sidx[y]]) for x in sites]
def F(h):
    out=[Fr(0)]*nb
    for mu in range(d):
        comp=[h[bid(x,mu)] for x in sites]; c1=conv(G[1],comp)
        for x in sites: out[bid(x,mu)]+=c1[sidx[x]]
    div=[Fr(0)]*V_f   # d0^T h
    for x in sites:
        for mu in range(d):
            e=bid(x,mu); div[sidx[sh(x,mu)]]+=h[e]; div[sidx[x]]-=h[e]
    c2=conv(G[2],div)
    for x in sites:
        for mu in range(d): out[bid(x,mu)]-=c2[sidx[sh(x,mu)]]-c2[sidx[x]]
    return out
# M = K F K^T (8x8), W = pinv on range
def solve(A,b):
    n=len(A); M=[row[:]+[bb] for row,bb in zip(A,b)]
    for k in range(n):
        p=next(r for r in range(k,n) if M[r][k]); M[k],M[p]=M[p],M[k]
        for r in range(n):
            if r!=k and M[r][k]:
                f=M[r][k]/M[k][k]; M[r]=[a-f*c for a,c in zip(M[r],M[k])]
    return [M[i][n]/M[i][i] for i in range(n)]
E=[[Fr(int(i==j)) for j in range(nr)] for i in range(nr)]
Mcols=[K(F(KT(E[c]))) for c in range(nr)]
Mmat=[[Mcols[j][i] for j in range(nr)] for i in range(nr)]

Bv=rangebasis([[Mmat[i][j] for i in range(nr)] for j in range(nr)])
print("rank of K F K^T:",len(Bv))
BMB=[[sum(Bv[a][i]*Mmat[i][j]*Bv[b][j] for i in range(nr) for j in range(nr)) for b in range(len(Bv))] for a in range(len(Bv))]
def Wop(b):
    rhs=[sum(Bv[a][i]*b[i] for i in range(nr)) for a in range(len(Bv))]
    z=solve(BMB,rhs)
    return [sum(Bv[a][i]*z[a] for a in range(len(Bv))) for i in range(nr)]
# D_mu Fourier: 11/108 at k=pi for mu=2
L0=lambda b: [ (sum(b[ci[(y,e%d)]] for y in roots)/len(roots))/3 for e in range(nb)]
def L0T(h):
    out=[Fr(0)]*nr
    for e in range(nb):
        mu=e%d
        for y in roots: out[ci[(y,mu)]]+=h[e]/(3*len(roots))
    return out
def J0(h):
    a=J(h); b=Vop(Pg(Q(h))); return [x-y for x,y in zip(a,b)]
def J0T(y):
    a=JT(y); b=QT(Pg(VT(y))); return [x-z for x,z in zip(a,b)]
def Xapply(f,gc):
    u=J0T(f); Fu=F(u)
    x11=J0([a-b for a,b in zip(Fu,F(KT(Wop(K(Fu)))))])
    x12=[a+b+c for a,b,c in zip(J0(F(KT(Wop(gc)))),Vop(Pg(gc)),J(L0(gc)))]
    x21=[a+b+c for a,b,c in zip(Wop(K(Fu)),Pg(VT(f)),L0T(JT(f)))]
    x22=[-v for v in Wop(gc)]
    return [a+b for a,b in zip(x11,x12)],[a+b for a,b in zip(x21,x22)]
def Sr(x,l):
    xf=[Fr(0)]*nb
    for e,i in ntidx.items(): xf[e]=x[i]
    Hx=Hfull(xf); QTl=QT(l)
    top=[Hx[e]+QTl[e] for e in nontree]
    return top,Q(xf)
random.seed(7)
allok=True
for trial in range(2):
    f=[Fr(random.randint(-2**30,2**30)) for _ in range(nt)]; gc=[Fr(random.randint(-2**30,2**30)) for _ in range(nr)]
    x,l=Xapply(f,gc); a,b=Sr(x,l)
    good=(a==f and b==gc); allok&=good
    print("trial",trial,"S_r X (f,g) == (f,g):",good, " max top err", max(abs(p-q) for p,q in zip(a,f)), " row err", max(abs(p-q) for p,q in zip(b,gc)),flush=True)
print("ALL",allok)
