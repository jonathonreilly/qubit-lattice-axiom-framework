# Step 3(ii): e^a V chart, action to second order, |da|^2+|D*a|^2=<a,L0 a>, cubic remainder constant, Jacobian at 0 and at small a
import math, random, itertools
random.seed(7)
def mul(a,b): return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def cj(a): return (a[0],-a[1],-a[2],-a[3])
def ex(v):
    t=math.sqrt(v[0]**2+v[1]**2+v[2]**2)
    if t<1e-12: return (1.0,v[0],v[1],v[2])
    s=math.sin(t)/t; return (math.cos(t),s*v[0],s*v[1],s*v[2])
def lg(q):
    r=math.sqrt(q[1]**2+q[2]**2+q[3]**2)
    if r<1e-14: return (0.0,0.0,0.0)
    t=math.atan2(r,q[0])/r; return (t*q[1],t*q[2],t*q[3])
class L:
    def __init__(s,n,M3,M4,h3,h4):
        s.dim=(n,n,M3,M4); s.sites=list(itertools.product(*[range(d) for d in s.dim])); s.ix={x:i for i,x in enumerate(s.sites)}; s.N=len(s.sites)
        hol=((0,1,0,0),(0,0,1,0),(h3,0,0,0),(h4,0,0,0)); s.V={}; s.nb={}
        for i,x in enumerate(s.sites):
            for m in range(4):
                s.V[(m,i)]=hol[m] if x[m]==s.dim[m]-1 else (1,0,0,0)
                y=list(x); y[m]=(y[m]+1)%s.dim[m]; s.nb[(m,i)]=s.ix[tuple(y)]
        s.eta={}
        for i,x in enumerate(s.sites):
            for m in range(4):
                for v in range(m+1,4): s.eta[(i,m,v)]=-1 if (m,v)==(0,1) and x[0]==n-1 and x[1]==n-1 else 1
    def S(s,U):
        t=0.0
        for (i,m,v),e in s.eta.items():
            q=mul(mul(U[(m,i)],U[(v,s.nb[(m,i)])]),mul(cj(U[(m,s.nb[(v,i)])]),cj(U[(v,i)]))); t+=1-e*q[0]
        return t
    def tau(s,m,w):  # w: list of 3-vectors over sites
        r=[]
        for i in range(s.N):
            V=s.V[(m,i)]; u=w[s.nb[(m,i)]]; q=mul(mul(V,(0,)+tuple(u)),cj(V)); r.append(q[1:])
        return r
def norm2(w): return sum(x*x for u in w for x in u)
def sub(a,b): return [tuple(x-y for x,y in zip(u,v)) for u,v in zip(a,b)]
for (n,M3,M4,h3,h4) in ((1,1,1,1,1),(1,2,3,-1,1),(2,1,1,1,-1),(2,2,1,1,1),(2,1,3,-1,-1),(3,1,2,1,1)):
    l=L(n,M3,M4,h3,h4)
    worst=0; idm=0
    for trial in range(30):
        a=[[tuple(random.gauss(0,1) for _ in range(3)) for i in range(l.N)] for m in range(4)]
        na=math.sqrt(sum(norm2(x) for x in a))
        # quadratic forms
        da=0.0
        for m in range(4):
            for v in range(m+1,4):
                f=sub(sub(l.tau(m,a[v]),a[v]),sub(l.tau(v,a[m]),a[m])); da+=norm2(f)
        # D* a: adjoint of (tau_m-1) = tau_m^{-1}-1 ; compute via inner products: D*a(x) = sum_m (tau_m^* a_m - a_m)
        ds=[[0.0]*3 for _ in range(l.N)]
        for m in range(4):
            for i in range(l.N):
                V=l.V[(m,i)]; j=l.nb[(m,i)]; q=mul(mul(cj(V),(0,)+tuple(a[m][i])),V)
                for c in range(3): ds[j][c]+=q[1+c]; ds[i][c]-=a[m][i][c]
        lap=0.0
        for m in range(4):
            for v in range(4): lap+=norm2(sub(l.tau(v,a[m]),a[m]))
        idm=max(idm,abs(da+norm2(ds)-lap)/lap)
        for ep in (0.3,0.1,0.03,0.01):
            sc=ep/na
            U={(m,i):mul(ex(tuple(sc*c for c in a[m][i])),l.V[(m,i)]) for m in range(4) for i in range(l.N)}
            worst=max(worst,abs(l.S(U)-0.5*da*sc*sc)/ep**3)
    print((n,M3,M4),'h',(h3,h4),'S0(V)=%.1e'%l.S(l.V),' max rel error of |da|^2+|D*a|^2=<a,L0a>: %.1e'%idm,'  sup |S0-|da|^2/2|/|a|^3 = %.3f'%worst)
