# The brief's number D_tw (three space planes twisted by m, neutral states, side = time) for SU(n) at beta = infinity.
# (1) continuum value 15*S_n(m);  (2) lattice value D_tw(N;infinity) from the exact Gaussian determinants.
import numpy as np, math, itertools
from math import gcd
def colours(n,m):                       # colour momenta s (mod n), s.m = 0 mod n, s != 0
    return [s for s in itertools.product(range(n),repeat=3) if s!=(0,0,0) and (s[0]*m[0]+s[1]*m[1]+s[2]*m[2])%n==0]
def theta(t,a,R=12):                    # sum_k exp(-pi t (k+a)^2)
    k=np.arange(-R,R+1); return np.exp(-math.pi*t*(k+a)**2).sum()
def Svac(n,m,cols):
    # S_vac = -(2 pi) * sum_{s,k} |k+s/n|  (regularised) = (1/pi^2) sum_{v != 0} chi(v)/|v|^4, chi(v)=sum_s e^{2 pi i s.v/n}
    # Ewald: int_0^inf dt t [ sum_v chi(v) e^{-pi t v^2} - chi(0) ] pi^2/Gamma(2) ; split at t=1, Poisson for the small t part.
    x,w=np.polynomial.legendre.leggauss(60)
    def quad(f,a,b): 
        y=0.5*(b-a)*x+0.5*(b+a); return 0.5*(b-a)*sum(wi*f(yi) for wi,yi in zip(w,y))
    nc=len(cols)
    vv=[v for v in itertools.product(range(-4,5),repeat=3)]
    V=np.array(vv); q=(V**2).sum(1); chi=np.zeros(len(V))
    for s in cols: chi+=np.cos(2*math.pi*(V@np.array(s))/n)
    def big(t): return t*((chi*np.exp(-math.pi*t*q)).sum()-chi[q==0].sum())
    def small(t):  # t in (0,1): sum_v chi e^{-pi t v^2} = t^{-3/2} sum_s sum_k e^{-pi (k+s/n)^2/t}
        tot=0.0
        for s in cols: tot+=theta(1/t,s[0]/n)*theta(1/t,s[1]/n)*theta(1/t,s[2]/n)
        return t*(t**-1.5*tot)
    A=quad(big,1,3)+quad(big,3,8); B=quad(small,1e-3,0.1)+quad(small,0.1,0.4)+quad(small,0.4,1)
    return (math.pi**2*(A+B-nc*0.5))/math.pi**2
def basis(n,cols):                      # characters of the group m^perp (order n^2): c -> e^{2 pi i c.s/n}, c in Z_n^3 modulo those trivial on it
    seen={}; 
    for c in itertools.product(range(n),repeat=3):
        key=tuple((c[0]*s[0]+c[1]*s[1]+c[2]*s[2])%n for s in cols)
        seen.setdefault(key,c)
    return list(seen.values())
def Sth(n,cols,chars,cut=3):
    m=np.arange(-cut,cut+1); X,Y,Z=[a.ravel() for a in np.meshgrid(m,m,m,indexing='ij')]
    occ=[np.exp(-2*math.pi*np.sqrt((X+s[0]/n)**2+(Y+s[1]/n)**2+(Z+s[2]/n)**2)) for s in cols]
    L=[]
    for c in chars:
        l=0.0
        for s,x in zip(cols,occ):
            ph=np.exp(2j*math.pi*((c[0]*s[0]+c[1]*s[1]+c[2]*s[2])%n)/n); l+=-2*np.log(1-ph*x).sum()
        L.append(l)
    return math.log(np.mean(np.exp(np.array(L))).real)
def lattice_logZ(n,cols,chars,N):       # log Z_tw(N^4) up to const*N^4
    k=2*math.pi*np.arange(N)/N; X,Y,Z=[a.ravel() for a in np.meshgrid(k,k,k,indexing='ij')]
    kap=[]
    for s in cols:
        w2=4*np.sin((X+2*math.pi*s[0]/(n*N))/2)**2+4*np.sin((Y+2*math.pi*s[1]/(n*N))/2)**2+4*np.sin((Z+2*math.pi*s[2]/(n*N))/2)**2
        kap.append(2*np.arcsinh(np.sqrt(w2)/2))
    vac=-N*sum(a.sum() for a in kap)
    L=[]
    for c in chars:
        l=0.0
        for s,a in zip(cols,kap):
            ph=np.exp(2j*math.pi*((c[0]*s[0]+c[1]*s[1]+c[2]*s[2])%n)/n); l+=-2*np.log(np.abs(1-ph*np.exp(-N*a))).sum()
        L.append(l)
    L=np.array(L); mx=L.max()
    return vac+mx+math.log(np.mean(np.exp(L-mx)))
if __name__=="__main__":
    for n in range(2,9):
        res=[]; done=set()
        for m in itertools.product(range(0,n),repeat=3):
            if gcd(gcd(m[0],m[1]),gcd(m[2],n))!=1: continue
            # classes: permutations, signs, common units
            cl=set()
            for u in range(1,n):
                if gcd(u,n)!=1: continue
                for sg in itertools.product((1,-1),repeat=3):
                    for p in itertools.permutations(range(3)):
                        cl.add(tuple((u*sg[i]*m[p[i]])%n for i in range(3)))
            r=min(cl)
            if r in done: continue
            done.add(r)
            cols=colours(n,m); ch=basis(n,cols); assert len(cols)==n*n-1 and len(ch)==n*n
            v=Svac(n,m,cols); t=Sth(n,cols,ch); res.append((15*(v+t),m,v,t))
        res.sort()
        print("n=%d: lowest 15S over all twists: "%n+"; ".join("m=%s %.2f (vac %.4f th %.4f)"%(str(m),d,v,t) for d,m,v,t in res[:3])+" | (1,1,1): %.3f"%[d for d,m,v,t in res if m==(1,1,1)][0])
    print("lattice D_tw(N;inf), m=(1,1,1):")
    for n,Ns in ((2,(2,3,4,6,8,12)),(3,(2,3,4,6,8,12)),(4,(2,3,4,6,8)),(5,(2,3,4,6,8,10)),(6,(2,3,4,6,8))):
        cols=colours(n,(1,1,1)); ch=basis(n,cols)
        print(" n=%d "%n, [(N,round(16*lattice_logZ(n,cols,ch,N)-lattice_logZ(n,cols,ch,2*N),2)) for N in Ns])
