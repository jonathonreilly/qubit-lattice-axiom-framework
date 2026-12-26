"""Independent evaluation of the price system of MT (1392)-(1403), (1386)-(1387)."""
from fractions import Fraction as Fr
import json,os,math
here=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(os.path.join(here,'mytables.json')))
O,W,M,Rz=T['O'],T['W'],T['M'],T['R']
c0=[0,1,28,257,5120,92685,1767805,35201850,721861696,15212738023,327974395105]   # square arc, j=1..11
c1=[0,0,28,200,4480,83012,1593464,31985894,658297320,13901250155,300111149039]   # parallel arc
z0=[0,0,4,1,75,841,12217,223656,4745642,108336355]; p0=[0,1,4,12,79,908,12719,226231,4745642,108373598]
z1=[0,0,4,0,74,756,11251,213827,4606021,106486854]; p1=[0,0,4,7,74,756,11251,213827,4606021,106486854]
ordin=lambda j:4*c0[j-1]+2*c1[j-1]
zero=lambda j:4*z0[j-1]+2*z1[j-1]
peak=lambda j:4*p0[j-1]+2*p1[j-1]
def l(k,i):   # discardable cores
    e=(2,4,2)[k]
    a=4 if i%e==0 else 0
    if i%3==0: a+=168 if (k==0 or i%6==0) else 24
    return a
def d(k,j): return 4*sum(5**(j-i-1)*l(k,i) for i in range(2,j))
v={}
for j in range(2,60):
    x=O[j]-d(0,j)
    if j<=11: x=min(x,ordin(j))
    v[0,j]=x
for j in range(2,24):
    x=min(v[0,j],M[j]-d(1,j))
    if j<=10: x=min(x,zero(j))
    v[1,j]=x
    v[2,j]=min(v[0,j],Rz[j]-d(2,j))
def D(k,r):
    n=r-1
    return 6*5**r+16*sum((r-j)*5**(r-j-1)*v[k,j] for j in range(2,r))+30*(W[n]+4*sum(5**(i-1)*W[n-i] for i in range(1,n)))
dpi=lambda j: D(2,j) if j<=24 else D(2,24)*25**(j-24)
Op=lambda j:min(v[0,j]+6*W[j],D(0,j))
Jp=lambda j:min(Op(j),dpi(j))
Cp=lambda j:min(Jp(j),v[2,j]+6*W[j]) if j<24 else Jp(j)
Zp=lambda j:min(Cp(j),D(1,j),v[1,j]+6*W[j])
Fp=lambda j:min(dpi(j),peak(j) if j<=10 else D(1,j))
def TA(A,B,w):
    P,a,b,c,e,I=w
    return [P+4*a, B*2*(P+a)+b, A*2*(P+a)+c, B*2*(P+a)+e, 2*P+3*a, 2*(P+a)+I]
def middle(t,x,rho,g=12/13):
    """optimal middle bound max(w_P,w_I): float; returns (W, delta, A, B)"""
    H=t**g; delta=max(math.sqrt(H),rho); H=delta**2
    A=max(H,math.sqrt(H*rho),rho**1.5)
    q=(x**2+x**4)/((1+x**2)*(1+x**4)); B=min(1,1-q*(1+delta-2*H))
    w=[0.0]*6
    for _ in range(200000):
        u=TA(A,B,TA(A,B,w)); nw=[1+x*x*c for c in u]
        if max(nw)>1e7: return float('inf'),delta,A,B
        if max(abs(a-b) for a,b in zip(nw,w))<1e-13*max(nw): w=nw;break
        w=nw
    return max(w[0],w[5]),delta,A,B
def prices(x,s,rho,R=39,T1=None,T2=None,T3=None,verbose=False,r=24,noshortsave=False):
    x=Fr(x);s=Fr(s)
    fx=float(x);fs=float(s)
    t1=middle(fs,fx,float(rho)); t2=middle(.5,fx,float(rho)); t3=middle(1/(2*fs),fx,float(rho))
    T1=Fr(T1) if T1 else Fr(t1[0]).limit_denominator(10**9); T2=Fr(T2) if T2 else Fr(t2[0]).limit_denominator(10**9); T3=Fr(T3) if T3 else Fr(t3[0]).limit_denominator(10**9)
    Us=2*sum(Op(j)*x**(2*j) for j in range(2,R))-48*x**6
    Cs=2*sum(Cp(j)*x**(2*j) for j in range(2,R))-48*x**6
    Js=2*sum(Jp(j)*x**(2*j) for j in range(2,R) if j!=3)
    Ul=2*D(0,R)*x**(2*R)*T1; Cl=2*dpi(R)*x**(2*R)*T1
    Q=2*D(2,24)*x**48
    Z=2*sum(Zp(j)*x**(2*j) for j in range(2,24))+Q*T2
    def V(i,dd):
        P=32*min(2**dd,2)*x**6 if i==0 else 4*min(dd+1,4)*x**4
        return (P+4*sum(min(2**dd*Fp(j),Jp(j))*x**(2*j) for j in range(4,24)))/(2*s)**dd
    Dq=V(0,0)+2*Q*T2; Mq=max(V(1,0)+2*Q*T2,Dq)
    worse=(16*x**4+4*sum(Jp(j)*x**(2*j) for j in range(4,24)))/(2*s)**10
    Dd=max([V(0,k) for k in range(10)]+[worse])+2*Q*T3
    Md=max([V(1,k) for k in range(10)]+[worse,Dd-2*Q*T3])+2*Q*T3
    lam=2*s-1
    G=(Md-Dd)/lam; Gp=Mq-Dq
    Jl=Cl
    den=lam-2*(Us+Ul)
    if den<=0: return None
    B=(Dd+2*(Js+Jl)*G)/den
    Bp=(Dq+2*Js*Gp+2*Ul*B+2*Jl*G)/(1-2*Us)
    P=Z+Us*Bp+Cs*Gp+Ul*B+Cl*G
    if verbose:
        print('middles T1,T2,T3 = %.4f %.4f %.4f  (delta,A,B)='%(float(T1),float(T2),float(T3)),[tuple(round(c,8) for c in t[1:]) for t in(t1,t2,t3)])
        for n,val in(('Us',Us),('Cs',Cs),('Js',Js),('Ul',Ul),('Cl',Cl),('Z',Z),("D'",Dq),("M'",Mq),('D',Dd),('M',Md),('B',B),("B'",Bp),('P',P)): print('  %-3s %.9f'%(n,float(val)))
    return P
def bessel_hi(b,n=4):
    b=Fr(b); v=b/(2*(n+2))
    for j in range(n,0,-1): v=b/(2*(j+1)+b*v)
    return v
def forest(beta,x,c,rho):
    beta,x,c,rho=map(Fr,(beta,x,c,rho))
    t0=1+beta**2/24; h=4*((beta/4)/t0)**6; f=4*x**6; ws=h+rho*f; wu=h+f
    Y=(2+Fr(7,10)*(1+rho))*c-Fr(49,10)*ws-Fr(77,20)*wu
    low=1-Y+Y**2/2-Y**3/6
    return Y,low,bessel_hi(beta),h,ws,wu
if __name__=='__main__':
    beta,x,s,rho,c=Fr(8245,10000),Fr(2033,10000),Fr(74,100),Fr(687,1000),Fr(564,100000)
    P=prices(x,s,rho,verbose=True)
    P2=prices(x,s,rho,T1=Fr(45064,1000),T2=Fr(17256,1000),T3=Fr(28405,1000))
    print('P with the three stated middles: %.9f ; c=%.6f ; c-P=%.3e'%(float(P2),float(c),float(c-P2)))
    Y,low,rh,h,ws,wu=forest(beta,x,c,rho)
    print('Y=%.7f low=%.9f x*low=%.9f r_hi=%.9f slack=%.3e  12h+b=%.6f'%(float(Y),float(low),float(x*low),float(rh),float(x*low-rh),float(12*h+x**14)))
    print('2 t0/3 = %.7f <= rho=%.3f'%(float(2*(1+beta**2/24)/3),float(rho)))
    print('max a0 with r_hi < x(low-a0): %.4e'%float(low-rh/x))
