# Test of Lemma A.4 for general SU(2)-invariant weights (as used in Prop. B.3).
# Graph: two free sites a,b joined by an edge, each joined to 3 pinned sites (domino in Z^2).
# Spin space S = S^2 x {0,1}; w = exp(V_{ii'}(s.s')), V_{ii'} polynomials, V_{01}=V_{10}.
# Exact identity:  R(Q,Qbar) = sum_ij R(S_ij, conj S_ij) - sum_ij D^4W(u_i J1, ubar_i J2, ubar_j J1, u_j J2)
import math, cmath, random, itertools, sys, time
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
mode = sys.argv[2] if len(sys.argv)>2 else 'gen'
NT = int(sys.argv[3]) if len(sys.argv)>3 else 8

def leggauss(n):
    xs=[];ws=[]
    for i in range(1,n+1):
        x=math.cos(math.pi*(i-0.25)/(n+0.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs,ws
xs,ws=leggauss(NT); NP=2*NT
nodes=[]
for x,wg in zip(xs,ws):
    r=math.sqrt(1-x*x)
    for k in range(NP):
        ph=2*math.pi*(k+0.5)/NP
        nodes.append(((r*math.cos(ph),r*math.sin(ph),x),wg/2/NP))
def rnd():
    while True:
        v=[random.gauss(0,1) for _ in range(3)]
        n=math.sqrt(sum(t*t for t in v))
        if n>1e-3: return tuple(t/n for t in v)
# V_{ii'}(c)=sum_n coef[n] c^n ; derivs up to 4
if mode=='heis':
    labs=[0]; prob=[1.0]; Vc={(0,0):[0,1.5]}
elif mode=='rp2':
    labs=[0]; prob=[1.0]; Vc={(0,0):[0,0,1.7]}
else:
    labs=[0,1]; prob=[0.3,0.7]
    Vc={(0,0):[0.2,1.1,0.4],(1,1):[-0.3,-0.8,0.9,0.3],(0,1):[0.1,0.6,-0.7,0.2]}
    Vc[(1,0)]=Vc[(0,1)]
def Vd(l,c):
    co=Vc[l]; out=[]
    cur=list(co)
    for k in range(5):
        out.append(sum(a*c**n for n,a in enumerate(cur)))
        cur=[n*a for n,a in enumerate(cur)][1:] or [0]
    return out
def cross(k,v):
    x,y,z=v
    return ((0,-z,y),(z,0,-x),(-y,x,0))[k]
def dot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
# partitions of a tuple
def parts(s):
    if not s: yield []; return
    f=s[0]
    for r in range(len(s)):
        for c in itertools.combinations(s[1:],r):
            rest=tuple(t for t in s[1:] if t not in c)
            for p in parts(rest): yield [(f,)+c]+p
PARTS={n:list(parts(tuple(range(n)))) for n in range(1,5)}
SUBS=[c for r in range(1,5) for c in itertools.combinations(range(4),r)]
def Dk(sx,lx,sy,ly,g):
    """ returns dict subset-> D^{|S|}L(0)[g_S]  for the list g of generator indices"""
    c=dot(sx,sy); vd=Vd((lx,ly),c)
    cS={}
    for S in SUBS:
        if max(S)>=len(g): continue
        tot=0.0
        for pi in itertools.permutations(S):
            v=sy
            for i in reversed(pi): v=cross(g[i],v)
            tot+=dot(sx,v)
        cS[S]=tot/math.factorial(len(S))
    out={}
    for S in cS:
        t=0.0
        for p in PARTS[len(S)]:
            pr=vd[len(p)]
            for bl in p: pr*=cS[tuple(S[i] for i in bl)]
            t+=pr
        out[S]=t
    return out
# geometry: a=0,b=1 free; edges oriented (x,y)
pins=[(rnd(),random.choice(labs)) for _ in range(6)]
edges=[(0,1)]+[(0,2+i) if i%2 else (2+i,0) for i in range(3)]+[(1,5+i) if i%2 else (5+i,1) for i in range(3)]
nv=8
nf=3
f=[]
for i in range(nf):
    v=[0]*nv
    v[0]=complex(random.gauss(0,1),random.gauss(0,1)); v[1]=complex(random.gauss(0,1),random.gauss(0,1))
    f.append(v)
d=lambda h:[h[y]-h[x] for x,y in edges]
u=[d(h) for h in f]; cj=lambda v:[complex(t).conjugate() for t in v]
Sf=lambda p,q:[0.5*(p[x]*q[y]-q[x]*p[y]) for x,y in edges]
Q=[0]*len(edges)
for i in range(nf):
    s=Sf(f[i],cj(f[i])); Q=[a+b for a,b in zip(Q,s)]
Sij={(i,j):Sf(f[i],f[j]) for i in range(nf) for j in range(nf)}
G4=(0,1,0,1)
dirs={(i,j):(u[i],cj(u[i]),cj(u[j]),u[j]) for i in range(nf) for j in range(nf)}
SPINS=[(s,l,w*prob[l]) for (s,w) in nodes for l in labs]
def spin(v,sa,sb):
    return sa if v==0 else sb if v==1 else pins[v-2]
def siteside(site):
    out=[]
    for (s,l,w) in SPINS:
        en=0.0; loc=[]
        for ie,(x,y) in enumerate(edges):
            if ie==0 or site not in (x,y): continue
            A=(s,l) if x==site else pins[x-2]; B=(s,l) if y==site else pins[y-2]
            en+=Vd((A[1],B[1]),dot(A[0],B[0]))[0]
            loc.append((ie,Dk(A[0],A[1],B[0],B[1],G4),Dk(A[0],A[1],B[0],B[1],(2,2))))
        # contract
        c4={}
        for ij,D in dirs.items():
            c4[ij]={S:sum(dk[S]*math.prod(D[k][ie] for k in S) if False else dk[S]*_p(D,S,ie) for ie,dk,_ in loc) for S in SUBS}
        c2=[(ie,dd[(0,)],dd[(0,1)]) for ie,_,dd in loc]
        out.append((s,l,w*math.exp(en),c4,c2))
    return out
def _p(D,S,ie):
    r=1
    for k in S: r=r*D[k][ie]
    return r
t0=time.time()
A=siteside(0); B=siteside(1)
Z=0.0
tot4={ij:0 for ij in dirs}
pairs2=[('Q',Q,cj(Q))]+[(ij,S,cj(S)) for ij,S in Sij.items()]
tot2={k[0]:0 for k in pairs2}
bmax=0.0
P4=PARTS[4]
absj=0
for (sa,la,wa,c4a,c2a) in A:
    preA={k:(sum(j1*h[ie] for ie,j1,j2 in c2a),sum(j1*hb[ie] for ie,j1,j2 in c2a),sum(j2*h[ie]*hb[ie] for ie,j1,j2 in c2a)) for k,h,hb in pairs2}
    for idx,(sb,lb,wb,c4b,c2b) in enumerate(B):
        en=Vd((la,lb),dot(sa,sb))[0]
        W=wa*wb*math.exp(en); Z+=W
        dk=Dk(sa,la,sb,lb,G4); dd=Dk(sa,la,sb,lb,(2,2))
        for ij,D in dirs.items():
            a4=c4a[ij]; b4=c4b[ij]
            HH={S:a4[S]+b4[S]+dk[S]*_p(D,S,0) for S in SUBS}
            t=0
            for p in P4:
                pr=1
                for bl in p: pr=pr*HH[bl]
                t+=pr
            tot4[ij]+=W*t
        for k,h,hb in pairs2:
            a=preA[k]
            x1=a[0]+sum(j1*h[ie] for ie,j1,j2 in c2b)+dd[(0,)]*h[0]
            x2=a[1]+sum(j1*hb[ie] for ie,j1,j2 in c2b)+dd[(0,)]*hb[0]
            h2=a[2]+sum(j2*h[ie]*hb[ie] for ie,j1,j2 in c2b)+dd[(0,1)]*h[0]*hb[0]
            tot2[k]+=W*(x1*x2+h2)
R={k:-v/Z for k,v in tot2.items()}
D4={k:v/Z for k,v in tot4.items()}
lhs=R['Q']; r1=sum(R[ij] for ij in Sij); r2=sum(D4.values())
print('mode',mode,'nodes',len(SPINS),'time %.1f'%(time.time()-t0))
print('R(Q,Qbar)            =',lhs)
print('sum R(S,Sbar) - sumD4 =',r1-r2)
print('difference           =',abs(lhs-(r1-r2)))
# inequality A.2, with b = sup over all unit directions of |D^k L| (crude upper estimate by sampling)
b=0
for _ in range(4000):
    s1,s2=rnd(),rnd(); l1,l2=random.choice(labs),random.choice(labs)
    c=dot(s1,s2)
    g=[rnd() for _ in range(4)]
    # general directions: expand multilinearly
    vd=Vd((l1,l2),c); cS={}
    def ap(v,g): return (g[1]*v[2]-g[2]*v[1],g[2]*v[0]-g[0]*v[2],g[0]*v[1]-g[1]*v[0])
    for S in SUBS:
        tt=0
        for pi in itertools.permutations(S):
            v=s2
            for i in reversed(pi): v=ap(v,g[i])
            tt+=dot(s1,v)
        cS[S]=tt/math.factorial(len(S))
    for k in range(1,5):
        S=tuple(range(k)); t=0
        for p in PARTS[k]:
            pr=vd[len(p)]
            for bl in p: pr*=cS[bl]
            t+=pr
        b=max(b,abs(t))
T2=sum(abs(sum(u[i][e]*complex(u[i][l]).conjugate() for i in range(nf)))**2 for e in range(len(edges)) for l in range(len(edges)))
sup=lambda h:max(abs(t) for t in h)**2; n2=lambda h:sum(abs(t)**2 for t in h)
mins=sum(min(sup(f[i])*n2(u[j]),sup(f[j])*n2(u[i])) for i in range(nf) for j in range(nf))
print('b(sampled) = %.3f  RHS(A.2) = %.4f  ratio LHS/RHS = %.4f'%(b,(6*b*b+4*b**1.5+b)*T2+b*mins,lhs.real/((6*b*b+4*b**1.5+b)*T2+b*mins)))
