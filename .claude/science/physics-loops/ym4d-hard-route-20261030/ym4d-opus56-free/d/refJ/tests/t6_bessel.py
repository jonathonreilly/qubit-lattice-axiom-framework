# (4.4): c_j = I_{j+1}(y)/I_1(y), y=1/eps ; bound exp(-.4 eps j(j+2)) for j+1/2<=y, exp(-.3/eps) beyond; also Amos bound; also E phi^2/eps, E phi^4/eps^2
from math import *
def ratios(y,J):
    # downward recurrence for R_nu=I_{nu+1}/I_nu
    N=J+int(6*sqrt(40*(y+1)))+60
    R=0.0; out={}
    for nu in range(N,-1,-1):
        R=1.0/(2*(nu+1)/y+R)
        out[nu]=R
    return out
for eps in (0.5,0.3,0.2,0.1,0.05,0.02,0.01,0.003):
    y=1/eps; J=int(4*y)+5; R=ratios(y,J)
    bad=0; l=0.0; worst=9
    for nu in range(0,J):
        if R[nu]>exp(-asinh((nu+.5)/y))*(1+1e-13): bad+=1
    wl=-9
    for j in range(1,J):
        l+=log(R[j])
        if j+.5<=y: m=l+0.4*eps*j*(j+2)
        else: m=l+0.3/eps
        if m>wl: wl=m; wj=j
    # moments
    n=20000; s0=s2=s4=0.0
    for i in range(1,n):
        p=pi*i/n; w=sin(p)**2*exp((cos(p)-1)/eps); s0+=w;s2+=w*p*p;s4+=w*p**4
    print("eps",eps,"Amos violations",bad,"max(log c_j - bound)=%.4g at j=%d"%(wl,wj)," E phi^2/(3eps)=%.4f E phi^4/eps^2=%.3f"%(s2/s0/3/eps,s4/s0/eps**2))
