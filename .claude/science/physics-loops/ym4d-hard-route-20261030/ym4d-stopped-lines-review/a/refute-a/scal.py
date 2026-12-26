# independent evaluation of Bessel data with exact rationals / high precision decimals
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec=50
def I(nu,x,N=60):
    # modified Bessel I_nu(x), integer nu, decimal
    x=D(x); s=D(0); t=(x/2)**nu
    f=D(1)
    for i in range(1,nu+1): f*=i
    t=t/f
    k=0
    while k<N:
        s+=t; k+=1
        t=t*(x/2)**2/(D(k)*D(k+nu))
    return s
def r(n,x): return I(n+1,x)/I(1,x)
def Phi(x): return 2*I(1,x)/D(x)
b=D('0.85')
if __name__=="__main__":
    print("Phi(b)",Phi(b)," Phi(2b)",Phi(2*b)," Phi(4b)",Phi(4*b))
    for x in (b,2*b,4*b):
        print("coupling",x,[str(r(n,x))[:12] for n in range(0,7)])
    # single link p(I,J) of (1979), at s=.85
    rr=[r(n,b) for n in range(0,14)]
    def p(I_,J_):
        best=(0,None)
        for k in range(0,14):
            s=D(0)
            for i in I_:
                for j in J_:
                    if abs(i-j)<=k<=i+j and (i+j-k)%2==0: s+=D((i+1)*(j+1))/D(k+1)*rr[i]*rr[j]
            if s>best[0]: best=(s,k)
        return best
    odd=[1,3,5,7,9,11]; ev=[2,4,6,8,10,12]
    u=D('0.2064')
    print("p_oo/u^2",p(odd,odd)[0]/u**2,p(odd,odd)[1]," claim<=4.01")
    print("p_oe/u",p(odd,ev)[0]/u,p(odd,ev)[1]," claim<=0.09")
    print("p_ee",p(ev,ev)," claim<=0.0076")
    # C(x)^6 moment, sinh^2 moment, sup
    # cosh^6 = (cosh6+6cosh4+15cosh2+10)/32
    print("Y=",(Phi(6*b)+6*Phi(4*b)+15*Phi(2*b)+10)/(32*Phi(b)**6),"<=1.13")
    print("S=",(Phi(2*b)-1)/(2*Phi(b)**2),"<=0.171")
    ch=(b.exp()+(-b).exp())/2
    print("sup cosh/Phi",ch/Phi(b),"<=1.27")
