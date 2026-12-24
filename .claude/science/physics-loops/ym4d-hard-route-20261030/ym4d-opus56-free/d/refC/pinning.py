# Exact (quadrature) test of A.4 (1)-(3) on the triangle x,y,z of O(3) spins:
#  - pinning any set S to e_1 does not lower P(increasing bond event)
#  - association: Cov(1{e open}, 1{f open}) >= 0 and Cov(r_x, 1{e open}) >= 0
#  - P(x<->y) with x,y pinned = 1 - Z(pi)/Z(0), z integrated; Z(pi)/Z(0) computed independently from sinh formulas.
import math, random, itertools
def gl(n):
    x=[];w=[]
    for i in range(n):
        z=math.cos(math.pi*(i+.75)/(n+.5))
        for _ in range(100):
            p0,p1=1.,0.
            for j in range(n): p0,p1=((2*j+1)*z*p0-j*p1)/(j+1),p0
            dp=n*(z*p0-p1)/(z*z-1);dz=p0/dp;z-=dz
            if abs(dz)<1e-15:break
        x.append((z+1)/2);w.append(1/((1-z*z)*dp*dp))
    return x,w
def bes(x,nmax=30):   # I_0..I_nmax by downward recurrence
    if x<1e-14: return [1.0]+[0.0]*nmax
    b=[0.0]*(nmax+30);b[-2]=1e-300
    for k in range(len(b)-2,0,-1): b[k-1]=b[k+1]+2*k/x*b[k]
    s=b[0]+2*sum(b[1:]);f=math.exp(x)/s
    return [v*f for v in b[:nmax+1]]
def Zrot(a,b,c):  # triangle of plane rotators = sum_n I_n(a)I_n(b)I_n(c)
    A,B,C=bes(a),bes(b),bes(c)
    return A[0]*B[0]*C[0]+2*sum(A[n]*B[n]*C[n] for n in range(1,31))
X,W=gl(14)
E=((0,1),(1,2),(0,2))
def clusters(om):
    lab=[0,1,2]
    for o,(a,b) in zip(om,E):
        if o:
            la,lb=lab[a],lab[b];lab=[la if t==lb else t for t in lab]
    return lab
CONF=[(om,clusters(om)) for om in itertools.product((0,1),repeat=3)]
def law(b,S):
    """returns dict of expectations under the law with the sites of S pinned to e_1"""
    free=[i for i in range(3) if i not in S]
    acc={}
    def add(k,v): acc[k]=acc.get(k,0)+v
    for idx in itertools.product(range(len(X)),repeat=len(free)):
        r=[1.0]*3;w=1.0
        for i,k in zip(free,idx): r[i]=X[k];w*=W[k]
        q=[math.sqrt(max(0,1-t*t)) for t in r]
        L=[be*q[a]*q[c] for be,(a,c) in zip(b,E)];K=[be*r[a]*r[c] for be,(a,c) in zip(b,E)]
        zr=Zrot(*L)
        for om,lab in CONF:
            wt=w*zr
            for o,k in zip(om,K): wt*=(math.exp(k)-math.exp(-k)) if o else math.exp(-k)
            pinned=set(lab[i] for i in S);ncl=len(set(lab))
            wt*=2.0**(ncl-len(pinned))*2.0**(-len(free))
            add('Z',wt)
            for e in range(3):
                if om[e]:add(('o',e),wt)
            for e in range(3):
                for f in range(3):
                    if om[e] and om[f]:add(('oo',e,f),wt)
            for (a,c) in E:
                if lab[a]==lab[c]:add(('c',a,c),wt)
            if len(set(lab))==1:add('all',wt)
            for i in range(3):
                add(('r',i),wt*r[i])
                for e in range(3):
                    if om[e]:add(('ro',i,e),wt*r[i])
    Z=acc.pop('Z');return Z,{k:v/Z for k,v in acc.items()}
random.seed(3);viol=0;mincov=9;mindiff=9;maxid=0
for t in range(12):
    s=10**random.uniform(-0.7,0.9);b=[s*random.random() for _ in range(3)]
    Z0,F=law(b,())
    for e in range(3):
        for f in range(3):
            if e!=f: mincov=min(mincov,F.get(('oo',e,f),0)-F[('o',e)]*F[('o',f)])
        for i in range(3): mincov=min(mincov,F[('ro',i,e)]-F[('r',i)]*F[('o',e)])
    for k in range(1,3):
        for S in itertools.combinations(range(3),k):
            Zp,P=law(b,S)
            for key in F:
                if key[0] in ('o','c','oo') or key=='all':
                    mindiff=min(mindiff,P.get(key,0)-F[key])
                    if P.get(key,0)<F[key]-1e-9: viol+=1;print("VIOLATION",b,S,key,P.get(key,0),F[key])
    # crossing identity with x=0 pinned to +-e1, y=1 pinned to e1, z=2 integrated ; bond 01 present
    Zp,P=law(b,(0,1))
    f=lambda v: math.sinh(v)/v if v>1e-9 else 1.0
    ratio=math.exp(-2*b[0])*f(abs(b[1]-b[2]))/f(b[1]+b[2])
    maxid=max(maxid,abs(P[('c',0,1)]-(1-ratio)))
print("violations",viol," smallest covariance tested %.3e"%mincov," smallest P_pinned-P_free %.3e"%mindiff," max |P(cross)-(1-Z(pi)/Z(0))| = %.1e"%maxid)
