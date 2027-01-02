# G1: link moments. Pure Python, float only.
import math, random
def bessel_i(n, x):                      # I_n(x) e^{-x} by the integral (1/pi) int_0^pi e^{x(cos t -1)} cos(nt) dt, trapezoid (exponentially accurate)
    N = max(400, int(40*math.sqrt(x+1)))
    s = 0.5*(1.0 + math.exp(-2*x)*math.cos(n*math.pi))
    for k in range(1, N):
        t = math.pi*k/N
        s += math.exp(x*(math.cos(t)-1))*math.cos(n*t)
    return s/N
def closed(lam):
    R = bessel_i(2,lam)/bessel_i(1,lam)          # E x
    perp = R/lam                                 # E(1-x^2)/3
    return R, 1-3*perp-R*R, perp
def quad(lam, N=200000):                         # density e^{lam x} sqrt(1-x^2), x = cos t: e^{lam(cos t-1)} sin^2 t dt
    z=m1=m2=0.0
    for k in range(1,N):
        t=math.pi*k/N; c=math.cos(t); w=math.exp(lam*(c-1))*math.sin(t)**2
        z+=w; m1+=w*c; m2+=w*c*c
    m1/=z; m2/=z
    return m1, m2-m1*m1, (1-m2)/3
worst=0
for lam in (0.5,2.0,10.0,60.0):
    a,b=closed(lam),quad(lam)
    e=max(abs(x-y)/abs(y) for x,y in zip(a,b)); worst=max(worst,e)
    print("lam %6.1f  Ex %.10f  b_par %.10e  b_perp %.10e  rel diff %.1e"%(lam,a[0],a[1],a[2],e))
print("closed form vs quadrature worst", "%.1e"%worst, "PASS" if worst<1e-8 else "MISS")
for lam in (1e2,1e3):
    m1,bp,bt=quad(lam,2000000)
    print("lam %g  lam^2 b_par %.6f (3/2)   lam b_perp %.6f (1)"%(lam,lam*lam*bp,lam*bt))
# (25) by a direct integral over S^3 for random staples, product quadrature in hyperspherical coordinates
random.seed(5)
def unit():
    v=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(x*x for x in v)); return [x/n for x in v]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def gauss_legendre(n):
    xs=[];ws=[]
    for i in range(n):
        x=math.cos(math.pi*(i+0.75)/(n+0.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs,ws
worst=0
for trial in range(4):
    beta=[1.0,2.5,4.0,6.0][trial]
    st=[unit() for _ in range(6)]
    he=[sum(s[i] for s in st) for i in range(4)]; H=math.sqrt(dot(he,he)); n=[x/H for x in he]; lam=beta*H
    _,bp,bt=quad(lam)
    ha,hb=st[0],st[3]
    na,nb=dot(n,ha),dot(n,hb)
    K=bp*na*nb+bt*(dot(ha,hb)-na*nb)
    # direct: u=(cos A, sin A cos B, sin A sin B cos C, sin A sin B sin C), measure sin^2 A sin B
    NA,NC=160,48; gx,gw=gauss_legendre(40)
    Z=Ma=Mb=Mab=0.0
    for i in range(1,NA):
        A=math.pi*i/NA; sA=math.sin(A); cA=math.cos(A); wA=sA*sA
        for cB,wB in zip(gx,gw):
            sB=math.sqrt(1-cB*cB)
            for k in range(NC):
                C=2*math.pi*k/NC
                u=(cA,sA*cB,sA*sB*math.cos(C),sA*sB*math.sin(C))
                w=wA*wB*math.exp(beta*(u[0]*he[0]+u[1]*he[1]+u[2]*he[2]+u[3]*he[3])-lam)
                pa=u[0]*ha[0]+u[1]*ha[1]+u[2]*ha[2]+u[3]*ha[3]; pb=u[0]*hb[0]+u[1]*hb[1]+u[2]*hb[2]+u[3]*hb[3]
                Z+=w; Ma+=w*pa; Mb+=w*pb; Mab+=w*pa*pb
    Kd=Mab/Z-Ma*Mb/Z/Z; e=abs(K-Kd)/abs(Kd); worst=max(worst,e)
    print("beta %.1f H %.4f  K by (25) %.9e  direct %.9e  rel %.1e"%(beta,H,K,Kd,e))
print("(25) worst", "%.1e"%worst, "PASS" if worst<1e-6 else "MISS")
