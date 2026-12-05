# GUIDE (float) for the crude open-walk criterion. Not a proof step.
from math import exp, log
from scipy.special import iv
Cbar=[4,168,1428,61201,1340000,30000000,690000000,15800000000,365000000000,8400000000000]
D12=219315546593750
B=[24,4,360,5114,110000]; D=6585990
rho=25/36; alpha=1-3*(1-rho)/625
def prices(x):
    w=25*x*x; T=(1+w+w*w)/(1-alpha*w**3)
    S=2*sum(Cbar[i-2]*x**(2*i) for i in range(2,12))+2*D12*x**24*T
    Z=2*sum(B[i-3]*x**(2*i) for i in range(3,8))+2*D*x**16*T
    H=4*x**4+712*x**8+24481*x**10+447000*x**12+4*804974*x**14+4*D*x**16*T
    U=S-48*x**6
    P=Z+U*H/(1-2*U)
    return S,Z,H,U,P
def r(b): return iv(2,b)/iv(1,b)
for beta in [0.5,0.55,0.6,0.65,0.68,0.7,0.72]:
    rr=r(beta)
    # self-consistent: c'=P0 (rate), xc = r*exp(2(c'+P0)) ; iterate
    P0=0.003
    for it in range(200):
        xc=rr*exp(2*(P0+P0))
        S,Z,H,U,P=prices(xc)
        P0=P
    Pi=(2*S-Z)/(1-(2*S-Z))
    q=xc*exp(2*Pi)
    print(beta, 'r',round(rr,5),'xc',round(xc,5),'S',round(S,5),'P',round(P,6),'Pi',round(Pi,5),'5q',round(5*q,4))
