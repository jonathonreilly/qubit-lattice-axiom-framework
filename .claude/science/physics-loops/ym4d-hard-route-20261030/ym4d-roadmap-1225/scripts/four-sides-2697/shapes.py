# weak-coupling end for boxes with sides (l1,l2,l3; t) x N, SU(n), twist m in the space planes, neutral states: S = t*V(l) + thermal
import math, itertools, numpy as np
from weakend import colours, basis
xg,wg=np.polynomial.legendre.leggauss(50)
def V(n,cols,l):
    # -(vacuum energy) = 2*sum_modes(-|p|/2) reg = (1/pi^2) l1 l2 l3 sum_{v!=0} chi(v)/|(l v)|^4 ; Ewald with split at t0
    vol=l[0]*l[1]*l[2]; t0=1.0/vol**(2/3)
    v=np.array(list(itertools.product(range(-5,6),repeat=3))); q=((v*np.array(l))**2).sum(1).astype(float)
    chi=sum(np.cos(2*math.pi*(v@np.array(s))/n) for s in cols); nz=q>0
    def quad(f,a,b): y=0.5*(b-a)*xg+0.5*(b+a); return 0.5*(b-a)*sum(w*f(z) for w,z in zip(wg,y))
    big=lambda t:t*(chi[nz]*np.exp(-math.pi*t*q[nz])).sum()
    k=np.arange(-9,10)
    def small(t):
        tot=0.0
        for s in cols:
            pr=1.0
            for i in range(3): pr*=np.exp(-math.pi*((k+s[i]/n)/l[i])**2/t).sum()/(l[i]*math.sqrt(t))
            tot+=pr
        return t*tot
    A=quad(big,t0,4*t0)+quad(big,4*t0,16*t0)+quad(big,16*t0,60*t0); B=quad(small,1e-4*t0,.05*t0)+quad(small,.05*t0,.3*t0)+quad(small,.3*t0,t0)
    return vol*(A+B-len(cols)*t0**2/2)       # pi^2/Gamma(2) * 1/pi^2
def th(n,cols,ch,l,t,cut=5):
    r=[np.arange(-min(cut,int(cut*x)),min(cut,int(cut*x))+1) for x in (1,1,1)]
    X,Y,Z=[a.ravel() for a in np.meshgrid(*r,indexing='ij')]; L=[]
    occ=[np.exp(-2*math.pi*t*np.sqrt(((X+s[0]/n)/l[0])**2+((Y+s[1]/n)/l[1])**2+((Z+s[2]/n)/l[2])**2)) for s in cols]
    for c in ch: L.append(sum(-2*np.log(1-np.exp(2j*math.pi*((c[0]*s[0]+c[1]*s[1]+c[2]*s[2])%n)/n)*x).sum() for s,x in zip(cols,occ)).real)
    return math.log(np.mean(np.exp(np.array(L))))
if __name__=="__main__":
    n=2; cols=colours(2,(1,1,1)); ch=basis(2,cols)
    print("SU(2), m=(1,1,1): shape (space;time), S, 15S, threshold 2^k log(7/6)")
    for l,t in (((1,1,1),1),((1,1,1),2),((1,1,2),1),((1,1,2),2),((1,2,2),1),((1,2,2),2),((2,2,2),1)):
        k=[*l,t].count(2); S=t*V(n,cols,l)+th(n,cols,ch,l,t); print(l,t,"S=%.4f 15S=%.2f thr=%.3f"%(S,15*S,2**k*math.log(7/6)))
    # best m by the shortest vector of P_m, box N^3 x 2N
    from math import gcd
    print("SU(n), box N^3 x 2N, best twist among those with the longest shortest vector:")
    for n in range(2,21):
        best=None
        for m in itertools.combinations_with_replacement(range(0,n//2+1),3):
            if gcd(gcd(m[0],m[1]),gcd(m[2],n))!=1: continue
            r=range(-3,4); mv=min(a*a+b*b+c*c for a in r for b in r for c in r if (a,b,c)!=(0,0,0) and (a*m[0]+b*m[1]+c*m[2])%n==0)
            num=sum(1 for a in r for b in r for c in r if (a*a+b*b+c*c)==mv and (a*m[0]+b*m[1]+c*m[2])%n==0)
            key=(-mv,num)
            if best is None or key<best[0]: best=(key,m)
        m=best[1]; cols=colours(n,m); v=V(n,cols,(1,1,1))
        if n<=16:
            ch=basis(n,cols); s1=v+th(n,cols,ch,(1,1,1),1,2); s2=2*v+th(n,cols,ch,(1,1,1),2,2); print(" n=%d m=%s V=%.3f 15S(cube)=%.1f 15S(N^3x2N)=%.2f"%(n,m,v,15*s1,15*s2),flush=True)
        else: print(" n=%d m=%s V=%.3f"%(n,m,v),flush=True)
