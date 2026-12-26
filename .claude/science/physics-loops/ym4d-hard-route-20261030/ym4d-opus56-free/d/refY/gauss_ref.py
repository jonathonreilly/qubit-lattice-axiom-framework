# referee Y: reference values for mc.c at W=1: phi_1 and ga(R) from covariances g0=G(0), gR=G(R) (3 colours), infinite lattice values of grid.c
import math
exec(open('hermite2.py').read().split("def run(")[0])
def ga(g0,gR):
    rho=gR/g0; s=math.sqrt(1-rho*rho); N=nodes(1/math.sqrt(g0)); F=[min(1.,g0*r*r) for r,_ in N]
    m=sum(w*p(r)*f for (r,w),f in zip(N,F)); tot=0.
    for (r,w),f in zip(N,F):
        mu=rho*r; g=0.
        for (t,v),h in zip(N,F):
            d=t/(mu*s*math.sqrt(2*math.pi))*(math.exp(-(t-mu)**2/(2*s*s))-math.exp(-(t+mu)**2/(2*s*s)))
            g+=v*h*(d-p(t))
        tot+=w*p(r)*f*g
    return m,tot
for R,gR in ((1,.0688747),(2,.0111527),(3,.0022622)):
    print('R=%d phi_1=%.6f ga(R)=%.4e'%((R,)+ga(.5,gR)))
def grid(S,R):
    t=0.
    q=[2*math.pi*i/S for i in range(S)]; l=[4*math.sin(x/2)**2 for x in q]
    for a in range(S):
        for b in range(S):
            for c in range(S):
                for d in range(S):
                    L=l[a]+l[b]+l[c]+l[d]
                    if L>1e-12: t+=(l[a]+l[b])/L*math.cos(R*q[c])
    return t/S**4
for S in (4,6):
    for R in (1,2,3):
        if R<=S//2: print('torus S=%d, trivial holonomy: R=%d G0=%.6f GR=%.6f phi_1=%.6f ga=%.4e'%((S,R,grid(S,0),grid(S,R))+ga(grid(S,0),grid(S,R))))
