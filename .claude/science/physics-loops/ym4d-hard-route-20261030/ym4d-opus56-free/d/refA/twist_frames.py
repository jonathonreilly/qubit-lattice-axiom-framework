# (1) pointwise: action written as slice potentials + temporal couplings of T_3 (and T_4), with C inserted once, equals S_k(U).
# (2) finite groups Q_8, 2T (24 elements): number of twisted flat orbits; exact Z^0,Z^1 at n=1, M4=1, M3=1,2,3 from the
#     512 x 512 (Q_8) transfer matrix; check Z_->=0, Z_-/Z_+ <= tanh(beta n^2)^{M3 M4}, Phi-type quantities at large beta.
import math, random, itertools, sys
sys.path.insert(0, '(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/refA')
from hessian import Lat, qm, qc
rnd = random.Random(3)
def rq():
    v=[rnd.gauss(0,1) for _ in range(4)]; r=math.sqrt(sum(x*x for x in v)); return tuple(x/r for x in v)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def S_from_frame(L,U,tdir,insert):
    # transfer direction tdir in {2,3}; other base direction o. Builds sum_slices [V(slice) + sum_l (1-<U_l, (g.U')_l>)],
    # where U' = next slice, multiplied by C (links U_o at x_o = M_o-1) at the step from the last slice to slice 0 if insert.
    o = 5-tdir; n=L.dim[0]; tot=0.0
    for x in L.sites:
        # slice plaquettes
        for (m,v) in ((0,1),(0,o),(1,o)):
            a,b,c,d = U[L.l(x,m)],U[L.l(L.sh(x,m),v)],U[L.l(L.sh(x,v),m)],U[L.l(x,v)]
            s = -1 if (m,v)==(0,1) and x[0]==n-1 and x[1]==n-1 else 1
            tot += 1 - s*dot(qm(a,b),qm(d,c))
        # temporal couplings: links in directions 0,1,o at x coupled to the links one step later
        for v in (0,1,o):
            y = L.sh(x,tdir); Up = U[L.l(y,v)]
            if insert and x[tdir]==L.dim[tdir]-1 and v==o and x[o]==L.dim[o]-1: Up = tuple(-t for t in Up)
            gUp = qm(qm(U[L.l(x,tdir)],Up),qc(U[L.l(L.sh(x,v),tdir)]))
            tot += 1 - dot(U[L.l(x,v)],gUp)
    return tot
mx=0
for (n,M3,M4) in ((1,1,1),(1,1,2),(1,2,1),(2,1,1),(2,2,3),(2,3,1),(1,3,2),(3,2,2)):
    for k in (0,1):
        L=Lat(n,M3,M4,k)
        for _ in range(5):
            U=[rq() for _ in range(4*L.N)]
            s=L.S(U)
            mx=max(mx,abs(s-S_from_frame(L,U,2,k)),abs(s-S_from_frame(L,U,3,k)))
print("(1) max |S_k - frame form| over frames 3 and 4:",mx)
# base Z_2 gauging: average over eps on base links -> cosh/sinh identity, checked by brute force for a small base
L=Lat(1,2,1,0); U=[rq() for _ in range(4*L.N)]; beta=0.7
def base_part(L,U,k):  # product over base plaquettes of exp(beta eta X_p)
    t=0
    for x in L.sites:
        a,b,c,d=U[L.l(x,2)],U[L.l(L.sh(x,2),3)],U[L.l(L.sh(x,3),2)],U[L.l(x,3)]
        s=-1 if k and x[2]==L.dim[2]-1 and x[3]==L.dim[3]-1 else 1
        t+=s*dot(qm(a,b),qm(d,c))
    return t
def avg(L,U,k):
    links=[(b3,b4,al) for b3 in range(L.dim[2]) for b4 in range(L.dim[3]) for al in (2,3)]
    r=0
    for e in itertools.product((1,-1),repeat=len(links)):
        V=U[:]
        for (b3,b4,al),s in zip(links,e):
            if s<0:
                for x in L.sites:
                    if x[2]==b3 and x[3]==b4: V[L.l(x,al)]=tuple(-t for t in V[L.l(x,al)])
        r+=math.exp(beta*base_part(L,V,k))
    return r/2**len(links)
X=[]
for x in L.sites:
    a,b,c,d=U[L.l(x,2)],U[L.l(L.sh(x,2),3)],U[L.l(L.sh(x,3),2)],U[L.l(x,3)]
    X.append(dot(qm(a,b),qm(d,c)))
pc=math.prod(math.cosh(beta*t) for t in X); ps=math.prod(math.sinh(beta*t) for t in X)
print("(1b) Z_2 average: k=0 %.12f = cosh+sinh %.12f ; k=1 %.12f = cosh-sinh %.12f"%(avg(L,U,0),pc+ps,avg(L,U,1),pc-ps))
# (2) finite groups
def Q8():
    G=[]
    for i in range(4):
        for s in (1.,-1.):
            v=[0.]*4; v[i]=s; G.append(tuple(v))
    return G
def T24(): return Q8()+[tuple(0.5*s for s in e) for e in itertools.product((1.,-1.),repeat=4)]
def I120():
    # binary icosahedral: even permutations of (0,1,phi^-1,phi)/2 with signs, plus 2T
    ph=(1+5**.5)/2; base=(ph/2,0.5,1/(2*ph),0.0); G=list(T24())
    perms=[p for p in itertools.permutations(range(4)) if sum(1 for i in range(4) for j in range(i) if p[j]>p[i])%2==0]
    for p in perms:
        for s in itertools.product((1,-1),repeat=3):
            v=[0.]*4; w=[base[0]*s[0],base[1]*s[1],base[2]*s[2],0.0]
            for i in range(4): v[p[i]]=w[i]
            G.append(tuple(v))
    return G
def near(a,b): return all(abs(x-y)<1e-9 for x,y in zip(a,b))
for name,G in (("Q_8",Q8()),("2T",T24()),("2I",I120())):
    pairs=[(a,b) for a in G for b in G if near(qm(a,b),tuple(-t for t in qm(b,a)))]
    # orbits under conjugation (free action of G/{1,-1})
    key=lambda p: tuple(round(t,6)+0.0 for q in p for t in q)
    left=set(key(p) for p in pairs); d={key(p):p for p in pairs}; orb=0
    while left:
        p=d[next(iter(left))]; orb+=1
        for g in G: left.discard(key((qm(qm(g,p[0]),qc(g)),qm(qm(g,p[1]),qc(g)))))
    print("(2) %-4s |G|=%d anticommuting pairs %d, conjugacy orbits %d  -> beta=infinity: Phi_+ -> 3 log(%d) = %.4f"%(name,len(G),len(pairs),orb,orb,3*math.log(orb)))
G=Q8(); idx={g:i for i,g in enumerate(G)}
mul=[[idx[qm(a,b)] for b in G] for a in G]; inv=[idx[tuple(x+0.0 for x in qc(a))] if tuple(x+0.0 for x in qc(a)) in idx else None for a in G]
inv=[next(j for j in range(8) if mul[i][j]==idx[(1.,0.,0.,0.)]) for i in range(8)]
neg=[idx[tuple(-x+0.0 for x in g)] for g in G]
re=[g[0] for g in G]
def comm(a,b): return re[mul[mul[a][b]][inv[mul[b][a]]]]
def Zs(beta,Mmax):
    st=list(itertools.product(range(8),repeat=3))  # U1,U2,U4 at n=1, M4=1
    V=[ (1+comm(a,b))+(1-comm(a,c))+(1-comm(b,c)) for a,b,c in st]
    e=[math.exp(-beta*v/2) for v in V]
    con=[[mul[mul[g][a]][inv[g]] for a in range(8)] for g in range(8)]
    ip=[[re[mul[a][inv[b]]] for b in range(8)] for a in range(8)]
    kk=[[math.exp(-beta*(1-ip[a][b])) for b in range(8)] for a in range(8)]
    n=len(st); T=[[0.0]*n for _ in range(n)]
    for i,(a,b,c) in enumerate(st):
        for j,(a2,b2,c2) in enumerate(st):
            s=0.0
            for g in range(8): cg=con[g]; s+=kk[a][cg[a2]]*kk[b][cg[b2]]*kk[c][cg[c2]]
            T[i][j]=e[i]*e[j]*s/8/n
    Cj=[st.index((a,b,neg[c])) for a,b,c in st]
    res={1:(sum(T[i][i] for i in range(n)),sum(T[i][Cj[i]] for i in range(n)))}
    if Mmax>=2:
        res[2]=(sum(T[i][j]*T[j][i] for i in range(n) for j in range(n)),sum(T[i][j]*T[j][Cj[i]] for i in range(n) for j in range(n)))
    return res
for beta in (0.5,1.5,4.0):
    R=Zs(beta,2)
    for M3,(z0,z1) in R.items():
        zp=(z0+z1)/2; zm=(z0-z1)/2
        print("(2) Q_8 n=1 M4=1 M3=%d beta=%.1f  Z0=%.6e Z1=%.6e  Z-/Z+=%.6f <= tanh(beta)^(M3)=%.6f %s   Z+*8^(3N)=%.4f (6 at beta=inf)"%(M3,beta,z0,z1,zm/zp,math.tanh(beta)**M3,zm/zp<=math.tanh(beta)**M3,zp*8**(3*M3)))
