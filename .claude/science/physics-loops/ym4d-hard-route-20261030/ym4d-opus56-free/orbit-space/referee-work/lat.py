# small lattice toolkit (own implementation, plain Python). Links carry SU(2) as unit quaternions; exp(theta T_a) = cos(theta/2)+...
import math, random, itertools
def cr(a,b): return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def qm(p,q):
    c=cr(p[1:],q[1:]); return [p[0]*q[0]-p[1]*q[1]-p[2]*q[2]-p[3]*q[3]]+[p[0]*q[1+i]+q[0]*p[1+i]+c[i] for i in range(3)]
def qi(q): return [q[0],-q[1],-q[2],-q[3]]
def ex(v):
    n=math.sqrt(sum(t*t for t in v))
    if n<1e-14: return [1.0]+[t/2 for t in v]
    s=math.sin(n/2)/n; return [math.cos(n/2)]+[s*t for t in v]
def nrm(q): n=math.sqrt(sum(t*t for t in q)); return [t/n for t in q]
def rnd(): return nrm([random.gauss(0,1) for _ in range(4)])
def rotm(q):
    cols=[]
    for a in range(3):
        e=[0,0,0]; e[a]=1; cols.append(qm(qm(q,[0]+e),qi(q))[1:])
    return [[cols[j][i] for j in range(3)] for i in range(3)]
def torus(L,D):
    S=list(itertools.product(range(L),repeat=D)); ix={s:i for i,s in enumerate(S)}
    sh=lambda s,i: tuple((s[j]+(j==i))%L for j in range(D))
    links=[(ix[s],ix[sh(s,i)],i) for s in S for i in range(D)]
    lid={(ix[s],i):D*ix[s]+i for s in S for i in range(D)}
    pl=[(lid[(ix[s],i)],lid[(ix[sh(s,i)],j)],lid[(ix[sh(s,j)],i)],lid[(ix[s],j)]) for s in S for i in range(D) for j in range(i+1,D)]
    return S,links,pl
def box(n,D):   # interior sites 1..n in each direction, boundary = 0 and n+1 (gauge transformations = 1 there); only links touching the interior
    S=list(itertools.product(range(1,n+1),repeat=D)); ix={s:i for i,s in enumerate(S)}; links=[]
    for s in itertools.product(range(0,n+2),repeat=D):
        for i in range(D):
            t=tuple(s[j]+(j==i) for j in range(D))
            if max(t)>n+1: continue
            v,w=ix.get(s,-1),ix.get(t,-1)
            if v>=0 or w>=0: links.append((v,w,i))
    return S,links
def inv(A):
    n=len(A); M=[r[:]+[1.0 if i==j else 0.0 for j in range(n)] for i,r in enumerate(A)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]; d=M[c][c]; M[c]=[t/d for t in M[c]]; Mc=M[c]
        for r in range(n):
            f=M[r][c]
            if r!=c and f!=0.0: M[r]=[a-f*b for a,b in zip(M[r],Mc)]
    return [r[n:] for r in M]
def chol(A):
    n=len(A); C=[[0.0]*n for _ in range(n)]
    for i in range(n):
        Ci=C[i]
        for j in range(i+1):
            Cj=C[j]; s=A[i][j]-sum(a*b for a,b in zip(Ci[:j],Cj[:j])); Ci[j]=math.sqrt(s) if i==j else s/Cj[j]
    return C
class Geo:
    def __init__(g,U,links,nV):
        g.U,g.links,g.nV=U,links,nV; g.R=[rotm(qi(u)) for u in U]   # Ad(U^-1)
        n=3*nV; N=[[0.0]*n for _ in range(n)]
        for l,(v,w,i) in enumerate(links):
            R=g.R[l]
            if v>=0:
                for a in range(3): N[3*v+a][3*v+a]+=1
            if w>=0:
                for a in range(3): N[3*w+a][3*w+a]+=1
            if v>=0 and w>=0:
                for a in range(3):
                    for b in range(3): N[3*w+a][3*v+b]-=R[a][b]; N[3*v+b][3*w+a]-=R[a][b]
        g.N=N
    def finish(g): g.Ni=inv(g.N); g.C=chol(g.Ni); g.eta=[[g.C[i][j] for i in range(3*g.nV)] for j in range(3*g.nV)]; g.r=[g.S(e) for e in g.eta]; return g
    def D(g,xi,sg=-1):
        o=[]
        for l,(v,w,i) in enumerate(g.links):
            R=g.R[l]; a=[0.0]*3
            if v>=0: p=xi[3*v:3*v+3]; a=[R[k][0]*p[0]+R[k][1]*p[1]+R[k][2]*p[2] for k in range(3)]
            if w>=0: a=[a[k]+sg*xi[3*w+k] for k in range(3)]
            o+=a
        return o
    def S(g,xi): return g.D(xi,+1)
    def DT(g,y):
        o=[0.0]*(3*g.nV)
        for l,(v,w,i) in enumerate(g.links):
            R=g.R[l]; p=y[3*l:3*l+3]
            if v>=0:
                for k in range(3): o[3*v+k]+=R[0][k]*p[0]+R[1][k]*p[1]+R[2][k]*p[2]
            if w>=0:
                for k in range(3): o[3*w+k]-=p[k]
        return o
    def PV(g,y): z=g.DT(y); return g.D([sum(a*b for a,b in zip(r,z)) for r in g.Ni])
    def PH(g,y): v=g.PV(y); return [a-b for a,b in zip(y,v)]
    def M(g,x,s):  # s = R xi ; returns -1/2 [x,s]
        o=[]
        for l in range(len(g.links)): o+=[-.5*t for t in cr(x[3*l:3*l+3],s[3*l:3*l+3])]
        return o
    def MT(g,y,s): # adjoint in x of x-> -1/2 x cross s :  <-1/2 x X s , y> = <x , -1/2 s X y>
        o=[]
        for l in range(len(g.links)): o+=[-.5*t for t in cr(s[3*l:3*l+3],y[3*l:3*l+3])]
        return o
    def Qparts(g,x):
        h=v=0.0
        for s in g.r:
            m=g.M(x,s); p=g.PV(m); a=sum(t*t for t in p); v+=a; h+=sum(t*t for t in m)-a
        return h,v
    def Q(g,x): h,v=g.Qparts(x); return 2*h+v
    def Qop(g,x): # gradient operator: x -> Q x (symmetric matrix action)
        o=[0.0]*len(x)
        for s in g.r:
            m=g.M(x,s); p=g.PV(m); z=g.MT([2*a-b for a,b in zip(m,p)],s); o=[a+b for a,b in zip(o,z)]
        return o
def dot(a,b): return sum(p*q for p,q in zip(a,b))
def power(op,proj,n,it=60,shift=0.0,seed=1):
    rr=random.Random(seed); x=proj([rr.gauss(0,1) for _ in range(n)]); lam=0
    for _ in range(it):
        q=math.sqrt(dot(x,x)); x=[t/q for t in x]; y=op(x); y=[a+shift*b for a,b in zip(y,x)]; y=proj(y); lam=dot(x,y)-shift; x=y
    return lam
