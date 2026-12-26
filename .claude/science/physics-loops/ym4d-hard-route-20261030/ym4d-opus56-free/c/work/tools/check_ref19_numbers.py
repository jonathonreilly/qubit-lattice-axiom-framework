# Checks of the two numbers corrected after referee 19.
# (1) free Maxwell field on a cubic torus of side n: S = Z-1 of the photon gas (2 polarisations), times t = n and t = n/2
# (2) twist free energy of the one-site torus in d = 4, SU(2): F(beta) = log Z - log Z_tw, slope dF/dlog(beta) against 3/2 + 1/log(beta)
import math, random, sys
def photon(tau, cut=14):
    s=0.0; low=0.0
    for a in range(-cut,cut+1):
        for b in range(-cut,cut+1):
            for c in range(-cut,cut+1):
                q=a*a+b*b+c*c
                if q==0: continue
                e=math.exp(-2*math.pi*math.sqrt(q)*tau)
                s-=2*math.log1p(-e)
                if q==1: low+=2*e
    return math.exp(s)-1, low
for tau in (1.0,0.5):
    full,low=photon(tau); print("time/side %.1f: full trace %.5f, lowest level only %.5f"%(tau,full,low))
# (2) thermodynamic integration is noisy; instead sample the mean action in both sectors by Metropolis and use dF/dlog beta = beta(<S>_tw - <S>_0) with sign
def mul(p,q):
    a,b,c,d=p; e,f,g,h=q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def inv(p): return (p[0],-p[1],-p[2],-p[3])
def rnd(eps,rng):
    v=[rng.gauss(0,1) for _ in range(3)]; n=math.sqrt(sum(x*x for x in v)); t=eps*abs(rng.gauss(0,1))
    s=math.sin(t)/n; return (math.cos(t),v[0]*s,v[1]*s,v[2]*s)
def energy(U,tw):
    E=0.0
    for m in range(4):
        for n in range(m+1,4):
            x=mul(mul(U[m],U[n]),mul(inv(U[m]),inv(U[n])))[0]
            if tw and m==0 and n==1: E+=1+x
            else:
                # 1-x computed without cancellation: 1-x = 2|a x b|^2 for the vector parts a,b
                a=U[m][1:]; b=U[n][1:]
                c=(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]); E+=2*(c[0]**2+c[1]**2+c[2]**2)
    return E
def mean(beta,tw,sweeps,rng):
    if tw: U=[(0,1,0,0),(0,0,1,0),(1,0,0,0),(1,0,0,0)]
    else: U=[(1,0,0,0)]*4
    scales=[1.0,beta**-0.25,beta**-0.5,0.3*beta**-0.5]
    E=energy(U,tw); acc=0.0; cnt=0
    for s in range(sweeps):
        for l in range(4):
            for eps in scales:
                V=list(U); g=rnd(eps,rng); V[l]=mul(g,U[l])
                k=math.sqrt(sum(x*x for x in V[l])); V[l]=tuple(x/k for x in V[l])
                F=energy(V,tw)
                if F<=E or rng.random()<math.exp(-beta*(F-E)): U,E=V,F
        if rng.random()<0.3:   # common right motion: exchange of the diagonal scale of all links towards/away from +-1
            pass
        if s>sweeps//10: acc+=E; cnt+=1
    return acc/cnt
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
sw=int(sys.argv[2]) if len(sys.argv)>2 else 60000
for beta in (1e2,1e4):
    a=mean(beta,True,sw,rng); b=mean(beta,False,sw,rng)
    print("beta %.0e: beta<S>_tw %.3f (Gaussian 9/2=4.5), beta<S>_0 %.3f (Gaussian 6/2=3), slope %.3f, formula %.3f, old claim 2"%(beta,beta*a,beta*b,beta*(a-b),1.5+1/math.log(beta)))
