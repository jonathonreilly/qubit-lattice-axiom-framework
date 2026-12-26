# d=3, Z2, beta_01=0: Z(n0,n1,n2) = (norm) * 2d Ising with high-T variables h_i=t_{i2}^{n2} on the n0 x n1 torus (Polyakov loops). Kaufman's formula. exact deconfinement at sinh2K0 sinh2K1=1
import math,random
def lZ(n0,n1,h0,h1): # log of 2^-V sum_P prod (1+h0 PP')(1+h1 PP')
    K0,K1=math.atanh(h0),math.atanh(h1); N,M=n1,n0 # transfer along n0 (M steps), row length n1
    # row coupling K1 (inside row), K0 between rows
    Ks=math.atanh(math.exp(-2*K0))
    def gam(q):
        c=math.cosh(2*Ks)*math.cosh(2*K1)-math.cos(math.pi*q/N)*math.sinh(2*Ks)*math.sinh(2*K1); return math.acosh(max(1,c))
    g=[gam(q) for q in range(2*N)]; g[0]=2*(Ks-K1)
    A=B=C=D=0.0; sD=1
    A=sum(math.log(2*math.cosh(M*g[2*r+1]/2)) for r in range(N)); B=sum(math.log(2*abs(math.sinh(M*g[2*r+1]/2))) for r in range(N))
    C=sum(math.log(2*math.cosh(M*g[2*r]/2)) for r in range(N)); sh=[math.sinh(M*g[2*r]/2) for r in range(N)]
    zero=any(abs(s)<1e-300 for s in sh); D=0 if zero else sum(math.log(2*abs(s)) for s in sh); sD=0 if zero else (-1 if g[0]<0 else 1)
    mx=max(A,B,C,D); s=math.exp(A-mx)+math.exp(B-mx)+math.exp(C-mx)-sD*math.exp(D-mx)   # sign: disordered (Ks>K1) subtract
    V=n0*n1; lz=0.5*V*math.log(2*math.sinh(2*K0))+mx+math.log(s/2)
    return lz-V*math.log(2)-V*math.log(math.cosh(K0))-V*math.log(math.cosh(K1))
def brute(n0,n1,h0,h1):
    s=0
    for c in range(1<<(n0*n1)):
        P=lambda x,y:1-2*((c>>((x%n0)+n0*(y%n1)))&1)
        p=1.0
        for x in range(n0):
            for y in range(n1): p*=(1+h0*P(x,y)*P(x+1,y))*(1+h1*P(x,y)*P(x,y+1))
        s+=p
    return math.log(s/2**(n0*n1))
print("Kaufman vs brute:",max(abs(lZ(a,b,h0,h1)-brute(a,b,h0,h1)) for (a,b) in ((2,2),(3,2),(4,3),(3,4)) for h0,h1 in ((.3,.2),(.6,.5),(.1,.7),(.414,.5))))
def eps(n,t0,t1):
    n0,n1,n2=n; L=lZ(2*n0,2*n1,t0**(2*n2),t1**(2*n2))
    return max(2*lZ(n0,2*n1,t0**(2*n2),t1**(2*n2))-L,2*lZ(2*n0,n1,t0**(2*n2),t1**(2*n2))-L,2*lZ(2*n0,2*n1,t0**n2,t1**n2)-L)
random.seed(3); mn=(9,);cnt=0;w=0;npass=0
for tr in range(6000):
    n=(random.randint(1,8),random.randint(1,8),random.choice([1,1,2,3,5,8,20])); 
    t0=math.exp(-10**random.uniform(-4,1.0)/n[2]); t1=math.exp(-10**random.uniform(-4,1.0)/n[2])
    if min(t0**(2*n[2]),t1**(2*n[2]))<1e-12 or max(t0,t1)**(n[2])>0.9999: continue
    e=eps(n,t0,t1); h0,h1=t0**(2*n[2]),t1**(2*n[2]); K0,K1=math.atanh(h0),math.atanh(h1)
    dec=math.sinh(2*K0)*math.sinh(2*K1)>=1; cnt+=1
    if dec and e<mn[0]: mn=(e,n,t0,t1)
    if 0<e<=0.01:
        npass+=1; assert not dec
        L=2*n[2]; q=math.log(1/(50*e))
        m0=-math.log(math.tanh(K0))-2*K1; m1=-math.log(math.tanh(K1))-2*K0 # exact inverse correlation length along axis 0,1
        w=max(w,q*L/(2*n[2]*n[0])/m0,q*L/(2*n[2]*n[1])/m1)
print("samples",cnt,"passed",npass,"| min eps where the temperature 1/(2 n2) is deconfined:",mn,"| max (sigma L)/(exact mass) = %.4f"%w)
