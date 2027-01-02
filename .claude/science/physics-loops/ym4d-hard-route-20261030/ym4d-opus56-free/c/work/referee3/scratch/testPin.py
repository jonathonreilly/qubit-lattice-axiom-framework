# (A.4): P(A)<=P_B(A) on a triangle+pendant graph; and failure of log-supermodularity of the JOINT density of (m,eta)
import math,itertools
from testFK import gl,I0,comps
xs,ws=gl(12)
E3=[(0,1),(1,2),(0,2)]
def Zang(L,n=20):
    s=0.0
    for i in range(n):
        for j in range(n):
            a=2*math.pi*i/n; c=2*math.pi*j/n
            s+=math.exp(L[0]*math.cos(a)+L[1]*math.cos(a-c)+L[2]*math.cos(c))
    return s/n/n
def etaweights(mm,b):
    K=[be*mm[x]*mm[y] for (x,y),be in zip(E3,b)]
    out=[]
    for eta in itertools.product((0,1),repeat=3):
        c=comps(3,E3,eta); k=len(set(c)); q=1.0
        for o,kk in zip(eta,K): q*=math.exp(kk)*((1-math.exp(-2*kk)) if o else math.exp(-2*kk))
        out.append((eta,c,k,q))
    return out
def main():
    for beta in (0.8,2.5,6.0):
        b=[beta,0.5*beta,0.8*beta]
        events={"0<->1":lambda c,eta:c[0]==c[1],"1<->2":lambda c,eta:c[1]==c[2],"edge01 open":lambda c,eta:eta[0]==1,"all connected":lambda c,eta:len(set(c))==1}
        free={k:0.0 for k in events}; Zf=0.0
        pin={k:0.0 for k in events}; Zp=0.0
        for i0,i1,i2 in itertools.product(range(12),repeat=3):
            mm=[xs[i0],xs[i1],xs[i2]]; w=ws[i0]*ws[i1]*ws[i2]
            L=[be*math.sqrt((1-mm[x]**2)*(1-mm[y]**2)) for (x,y),be in zip(E3,b)]
            a=Zang(L,16)
            for eta,c,k,q in etaweights(mm,b):
                W=w*a*q*2**k; Zf+=W
                for n,f in events.items():
                    if f(c,eta): free[n]+=W
        # B={2} pinned at s*: m_2=1, tau_2=+1, no angular coupling to 2; clusters containing 2 have fixed sign -> 2^{k-1}
        for i0,i1 in itertools.product(range(12),repeat=2):
            mm=[xs[i0],xs[i1],1.0]; w=ws[i0]*ws[i1]*I0(b[0]*math.sqrt((1-mm[0]**2)*(1-mm[1]**2)))
            for eta,c,k,q in etaweights(mm,b):
                W=w*q*2**(k-1); Zp+=W
                for n,f in events.items():
                    if f(c,eta): pin[n]+=W
        print("beta",beta,{n:(round(free[n]/Zf,5),round(pin[n]/Zp,5)) for n in events},"free<=pinned:",all(free[n]/Zf<=pin[n]/Zp+1e-12 for n in events))
    # joint density: edge (x,y), eta=0 : weight e^{-b mx my} * (rotator part)
    b=1.0
    def J(mx,my): return math.exp(-b*mx*my)*2**2*I0(b*math.sqrt((1-mx*mx)*(1-my*my)))
    lo,hi=0.05,0.4
    print("joint density at eta=0: w(u v u')w(u ^ u') / (w(u)w(u')) = %.6f  (<1 : NOT log-supermodular, so the one-stage argument would fail)"%(J(hi,hi)*J(lo,lo)/(J(hi,lo)*J(lo,hi))))
    def Mz(mx,my):
        K=b*mx*my; return math.cosh(K)*I0(b*math.sqrt((1-mx*mx)*(1-my*my)))
    print("marginal density of m:                                       = %.6f  (>=1)"%(Mz(hi,hi)*Mz(lo,lo)/(Mz(hi,lo)*Mz(lo,hi))))
    
if __name__=='__main__': main()
