# refJ_C2.py (referee J): the finite-Z form of the contact calculation in a real QFT, free massless conformal scalar.
# Q(w)=1/(x0+w) (one pole of the superposition (2159); d(x)=delta(x-x0)).
# direct :  D(Z) = L_z omega(g) s Q(s/Z) z           (left side of (1892) before the limit)
# formula:  F(Z) = -(1/6) int dx/x d(x) L_z omega(J_0(sqrt(Zx)|y|)) h_g z   ((2168) with W=1, i.e. the step giving -4)
# two-particle amplitude z(x)=2(1/2-x)^2-1/6, s=kappa^2/(x(1-x)), omega(f)=x f((1-x)rho)+(1-x) f(-x rho).
import math
def K0(x):
    if x<=2:
        t=x*x/4; I0=1;term=1
        for k in range(1,25):
            term*=t/(k*k); I0+=term
        s=0;term=1;h=0
        for k in range(1,25):
            term*=t/(k*k); h+=1.0/k; s+=term*h
        return -(math.log(x/2)+0.57721566490153286)*I0+s
    # integral representation int_0^inf exp(-x cosh u) du, trapezoid (double exponential convergence)
    if x>700: return 0.0
    h=0.05; s=0.5*math.exp(-x); u=h
    while True:
        v=math.exp(-x*math.cosh(u)); s+=v; u+=h
        if v<1e-18*s or x*math.cosh(u)>740: break
    return s*h
def J0(x):
    N=int(24+2*abs(x)); return sum(math.cos(x*math.sin(math.pi*(k+.5)/N)) for k in range(N))/N
def g(r):
    if r<=1 or r>=2: return 0.0
    u=r-1; return math.exp(4-1/(u*(1-u)))
def gl(n):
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
X,W=gl(32); rs=[1.5+.5*x for x in X]; rw=[.5*w for w in W]; G=[g(r) for r in rs]
# table of kernel k(s)=int r K0(sqrt s r) g dr on log grid
def ker(s):
    q=math.sqrt(s); return sum(w*r*K0(q*r)*gg for r,w,gg in zip(rs,rw,G))
def h(s): return 6*s*s*ker(s) if s>0 else 0.0
z=lambda x:2*(.5-x)**2-1/6.
tab={}
LS0,LS1,NS=math.log(1e-8),math.log(3000.),3000
arr=[ker(math.exp(LS0+(LS1-LS0)*i/NS)) for i in range(NS+1)]
def hi(s):
    if s<=0: return 0.0
    l=(math.log(s)-LS0)/(LS1-LS0)*NS
    if l<0: l=0
    if l>=NS: return 0.0
    i=int(l); f=l-i; return 6*s*s*(arr[i]*(1-f)+arr[i+1]*f)
def direct(Z,x0,so):
    # x = e^t grid, 2 int dx z^2 (-x0 Z^2 X x) int rho drho J0 K0 g((1-x)rho)
    tot=0;n=600;a=math.log(1e-4/Z);b=math.log(0.5); hh=(b-a)/n
    parts=0
    def f(x):
        X_=x*(1-x); s=0; q=math.sqrt(X_*x0*Z); p=math.sqrt(X_*so)
        for r,w,gg in zip(rs,rw,G):
            rho=r/(1-x)
            if q*rho<60: s+=w/(1-x)*rho*J0(p*rho)*K0(q*rho)*gg
        return 2*z(x)**2*(-x0*Z*Z*X_*x)*s
    for i in range(n+1):
        t=a+i*hh; x=math.exp(t); tot+=(0.5 if i in(0,n) else 1)*f(x)*x*hh
    # region x in (1/2,1): variable 1-x
    for i in range(n+1):
        t=a+i*hh; y=math.exp(t); tot+=(0.5 if i in(0,n) else 1)*f(1-y)*y*hh
    return tot
def formula(Z,x0,so):
    t=math.sqrt(Z*x0); tot=0;n=800;a=math.log(1e-7/Z);b=math.log(0.5);hh=(b-a)/n
    def f(x):
        X_=x*(1-x); ko=math.sqrt(X_*so); d=t*(1-x); M=48; s=0
        for k in range(M):
            ph=math.pi*(k+.5)/M; s+=hi((ko*ko+d*d+2*ko*d*math.cos(ph))/X_)/M
        return 2*z(x)**2*x*s
    for i in range(n+1):
        y=math.exp(a+i*hh); w=(0.5 if i in(0,n) else 1)*y*hh
        tot+=w*(f(1-y)+f(y))
    return -tot/(6*x0)
if __name__=='__main__':
    I=sum((0.5 if i in(0,4000) else 1)*hi(math.exp(-18+26*i/4000))*math.exp(-18+26*i/4000)*26/4000 for i in range(4001))
    print('int h_g ds = %.6f ; 768 int g r^-5 dr = %.6f'%(I,768*sum(w*gg/r**5 for r,w,gg in zip(rs,rw,G))))
    for so in (0.25,1.0,4.0):
        for Z in (1e2,1e3,1e4,1e5):
            D=direct(Z,1.0,so);F=formula(Z,1.0,so)
            print('s_o=%.2f Z=%.0e  direct=% .6e  formula(-1/6)=% .6e  ratio=%.5f   Z*direct=% .5f   leading -1/27 int h=% .5f'%(so,Z,D,F,D/F,Z*D,-I/27),flush=True)
