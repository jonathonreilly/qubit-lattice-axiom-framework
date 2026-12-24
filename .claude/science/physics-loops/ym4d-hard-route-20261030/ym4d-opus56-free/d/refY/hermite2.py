# referee Y: (B.28) again, with one quadrature for the joint and the product law (errors cancel): Cov = sum p(r)[k(r,t)-p(t)] F(r)F(t)
# f has a kink at r0=1/sqrt(sig2): Gauss-Legendre on panels that end at r0.
import math
def gl(n):
    xs=[];ws=[]
    for i in range(n):
        x=math.cos(math.pi*(i+.75)/(n+.5))
        for _ in range(100):
            p0=1.;p1=x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append(x);ws.append(2/((1-x*x)*dp*dp))
    return xs,ws
GX,GW=gl(12)
def nodes(r0,H=11.):
    br=[0.];
    for a,b,m in ((0.,r0,12),(r0,H,40)):
        for i in range(1,m+1): br.append(a+(b-a)*i/m)
    out=[]
    for a,b in zip(br,br[1:]):
        for x,w in zip(GX,GW): out.append((a+(b-a)*(x+1)/2,w*(b-a)/2))
    return out
def p(r): return math.sqrt(2/math.pi)*r*r*math.exp(-r*r/2)
def run(sig2,rhos):
    N=nodes(1/math.sqrt(sig2)); F=[min(1.,sig2*r*r) for r,_ in N]
    m=sum(w*p(r)*f for (r,w),f in zip(N,F)); b=sum(w*p(r)*f*(r*r-3) for (r,w),f in zip(N,F))/math.sqrt(6)
    res=[]
    for rho in rhos:
        s=math.sqrt(1-rho*rho); tot=0.
        for (r,w),f in zip(N,F):
            mu=rho*r; pr=w*p(r)*f; g=0.
            for (t,v),h in zip(N,F):
                d=t/(mu*s*math.sqrt(2*math.pi))*(math.exp(-(t-mu)**2/(2*s*s))-math.exp(-(t+mu)**2/(2*s*s)))
                g+=v*h*(d-p(t))
            tot+=pr*g
        res.append((rho,tot/(rho*rho*b*b)))
    return m,b,res
# NB: h_2-coefficient: the normalized O(3)-invariant second chaos is (r^2-3)/sqrt 6, correlation rho^2
for sig2 in (0.1,0.25,0.5,1.0,2.5):
    m,b,res=run(sig2,(0.1,0.3,0.6))
    print('sig2=%.2f phi_1=%.6f f_2=%.6f '%(sig2,m,b)+' '.join('rho=%.1f: %.6f'%x for x in res))
