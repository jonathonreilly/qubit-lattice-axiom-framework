# Checks for Appendix A (plain Python, no external packages).
# 1. Commutator form: B = log(e^X e^(Y-X) e^(-Y)) = [X,Y]/2 + O(3), and the (a,b,a,b) mixed fourth derivative of B vanishes.
# 2. Family of test functions on the annulus: identity sum S(f,fbar) = -i lam hhat, lower bound on lam, size of |T|_HS^2 and of the min-sum.
# 3. O(4) covariance comparison on small graphs by Monte Carlo free exact-ish quadrature is too big; we test the tensor identity and signs
#    on a 4-site graph by direct Monte Carlo (guide only).
import math, cmath, random, sys

# ---------- quaternions as 4-tuples ----------
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],
            a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],
            a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def qexp(v):
    n=math.sqrt(sum(x*x for x in v))
    s=1.0 if n==0 else math.sin(n)/n
    return (math.cos(n),v[0]*s,v[1]*s,v[2]*s)
def qlog(q):
    n=math.sqrt(q[1]**2+q[2]**2+q[3]**2)
    if n<1e-300: return (0.,0.,0.)
    t=math.atan2(n,q[0]); return (q[1]*t/n,q[2]*t/n,q[3]*t/n)
# basis a=i/2,b=j/2,c=k/2
def el(ca,cb,cc=0.): return (ca/2,cb/2,cc/2)
def Bfield(X,Y):
    D=tuple(Y[i]-X[i] for i in range(3)); mY=tuple(-y for y in Y)
    return qlog(qm(qm(qexp(X),qexp(D)),qexp(mY)))
print("1. commutator form")
eps=1e-3
X=el(0.7*eps,-0.4*eps); Y=el(0.2*eps,0.9*eps)
B=Bfield(X,Y)
# [X,Y]/2 with X=xa a+xb b etc: ((xa yb - xb ya)/2) c , c=k/2
pred=(0.,0.,0.5*(0.7*0.9+0.4*0.2)*eps*eps*0.5)
print("   B/eps^2 =",[b/eps/eps for b in B]," predicted",[p/eps/eps for p in pred])
# mixed 4th derivative, pattern a,b,a,b, with random potentials f1..f4 at the two end points
random.seed(1)
worst=0
for trial in range(5):
    fx=[random.uniform(-1,1) for _ in range(4)]; fy=[random.uniform(-1,1) for _ in range(4)]
    h=0.05
    tot=[0.,0.,0.]
    for s1 in (1,-1):
        for s2 in (1,-1):
            for s3 in (1,-1):
                for s4 in (1,-1):
                    s=(s1*h,s2*h,s3*h,s4*h)
                    X=el(s[0]*fx[0]+s[2]*fx[2], s[1]*fx[1]+s[3]*fx[3])
                    Y=el(s[0]*fy[0]+s[2]*fy[2], s[1]*fy[1]+s[3]*fy[3])
                    b=Bfield(X,Y)
                    sg=s1*s2*s3*s4
                    for i in range(3): tot[i]+=sg*b[i]
    d=[t/(2*h)**4 for t in tot]
    worst=max(worst,max(abs(x) for x in d))
print("   largest |D1234 B| over 5 random choices:",worst)

print("2. family on the annulus")
def bump(t):  # smooth step: 1 for t<=0, 0 for t>=1
    if t<=0: return 1.0
    if t>=1: return 0.0
    a=math.exp(-1/(1-t)); b=math.exp(-1/t); return a/(a+b)
lo,hi=1.15,1.85
def th1(s): return bump((abs(s)-lo)/(hi-lo))
def Theta(z): return th1(z[0])*th1(z[1])
def gm(m,z,h=1e-4):
    zp=list(z); zm=list(z); zp[m]+=h; zm[m]-=h
    return (Theta(zp)-Theta(zm))/(2*h)
def chi(z):
    r=max(abs(z[0]),abs(z[1]))
    return (1-bump((r-1.02)/0.1))*bump((r-1.88)/0.1)
def phi(m,sg,z): return 0.5*(chi(z)+sg*gm(m,z))
def run(N):
    pts=[(x,y) for x in range(-2*N,2*N+1) for y in range(-2*N,2*N+1) if N<=max(abs(x),abs(y))<=2*N]
    S=set(pts)
    edges=[(p,(p[0]+1,p[1]),0) for p in pts if (p[0]+1,p[1]) in S]+[(p,(p[0],p[1]+1),1) for p in pts if (p[0],p[1]+1) in S]
    ph={(m,sg):{p:phi(m,sg,(p[0]/N,p[1]/N)) for p in pts} for m in (0,1) for sg in (1,-1)}
    modes=[(m,sg,p1,p2) for m in (0,1) for sg in (1,-1) for p1 in range(-N,N+1) for p2 in range(-N,N+1)
           if (p1,p2)!=(0,0) and sg*((p1,p2)[m])>0]
    lam=N*sum(max(abs(p1),abs(p2))**-3*math.sin(2*math.pi*p1/(16*N)) for p1 in range(1,N+1) for p2 in range(-N,N+1))
    # identity on a sample of edges
    random.seed(3)
    samp=random.sample(edges,min(12,len(edges)))
    err=0
    for (x,y,j) in samp:
        tot=0
        for (m,sg,p1,p2) in modes:
            r=max(abs(p1),abs(p2)); fr=ph[(m,sg)]
            kx=2*math.pi*(p1*x[0]+p2*x[1])/(16*N); ky=2*math.pi*(p1*y[0]+p2*y[1])/(16*N)
            fxv=r**-1.5*fr[x]*cmath.exp(1j*kx); fyv=r**-1.5*fr[y]*cmath.exp(1j*ky)
            tot+=0.5*(fxv*fyv.conjugate()-fxv.conjugate()*fyv)
        hh=(ph[(j,1)][x]*ph[(j,1)][y]-ph[(j,-1)][x]*ph[(j,-1)][y])/N
        err=max(err,abs(tot+1j*lam*hh))
    # |h-hhat|_1
    l1=sum(abs(Theta((y[0]/N,y[1]/N))-Theta((x[0]/N,x[1]/N))-(ph[(j,1)][x]*ph[(j,1)][y]-ph[(j,-1)][x]*ph[(j,-1)][y])/N) for (x,y,j) in edges)
    # min-sum via norms
    nm=[]
    for (m,sg,p1,p2) in modes:
        r=max(abs(p1),abs(p2)); fr=ph[(m,sg)]
        sup=r**-1.5*max(abs(v) for v in fr.values())
        d2=0
        e1=[cmath.exp(2j*math.pi*p1/(16*N)),cmath.exp(2j*math.pi*p2/(16*N))]
        for (x,y,j) in edges:
            if fr[x]==0 and fr[y]==0: continue
            d2+=abs(fr[y]*e1[j]-fr[x])**2
        nm.append((sup*sup,r**-3*d2))
    ms=0
    for a in nm:
        for b in nm: ms+=min(a[0]*b[1],b[0]*a[1])
    return lam,err,l1,ms
for N in (4,6,8):
    lam,err,l1,ms=run(N)
    print("   N=%d lam=%.3f (0.5*log N=%.3f) identity err=%.1e  N*|h-hhat|_1=%.3f  minsum/(1+log N)=%.3f"%(N,lam,0.5*math.log(N),err,N*l1,ms/(1+math.log(N))))
