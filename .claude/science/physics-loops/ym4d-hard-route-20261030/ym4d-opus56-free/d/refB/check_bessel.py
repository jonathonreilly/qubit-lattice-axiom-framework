# c_l = I_{l+1}(y)/I_1(y), y=1/eps ; independent numerical check of the convolution facts of 4.3
from math import *
def bessel_ratios(y,L):
    # downward recurrence for r_nu = I_{nu+1}/I_nu, nu>=0:  r_{nu-1} = 1/(2nu/y + r_nu)
    N=int(L+50+3*sqrt(y)*4+y*0.5)
    r=0.0; out={}
    for nu in range(N,0,-1):
        r=1.0/(2*nu/y+r)      # now r=I_nu/I_{nu-1}
        out[nu-1]=r
    return out                # out[nu]=I_{nu+1}/I_nu
worst=(9,0,0); viol=0; dec=True; far=(9,0,0)
for k in range(0,400):
    y=1.5*(200/1.5)**(k/399)
    L=int(4*y)+5
    r=bessel_ratios(y,L)
    lc=0.0; prev=0
    for l in range(1,L):
        bound=-asinh((l+0.5)/y)
        if log(r[l])>bound+1e-13: viol+=1
        lc+=log(r[l])
        if lc>prev: dec=False
        prev=lc
        if l+0.5<=y:
            q=-lc*y/(l*(l+2))
            if q<worst[0]: worst=(q,y,l)
        elif y>=5:
            q=-lc/y
            if q<far[0]: far=(q,y,l)
print("Amos upper bound I_{nu+1}/I_nu<=exp(-asinh((nu+1/2)/y)) violated:",viol)
print("min over l+1/2<=y of -log c_l * y/(l(l+2)) =",worst," claimed >=0.4 ; asymptotic value 1-(sqrt2-asinh1)=",1-(sqrt(2)-asinh(1)))
print("analytic route: asinh(1)/2 =",asinh(1)/2)
print("min over l+1/2>y (y>=5) of -log(c_l)/y =",far," claimed >=0.3")
print("c_l decreasing:",dec)
# moments of phi under rho_eps
def mom(eps,p,n=40001):
    # density sin^2(phi) exp((cos phi-1)/eps)
    h=pi/(n-1); a=b=0.0
    for i in range(n):
        ph=i*h; w=(4 if i%2 else 2) if 0<i<n-1 else 1
        d=sin(ph)**2*exp((cos(ph)-1)/eps)*w
        a+=d*ph**p; b+=d
    return a/b
for eps in (0.1,0.03,0.01,0.003,0.001):
    m2=mom(eps,2); m4=mom(eps,4)
    print("eps=%g  E phi^2/(3 eps)=%.5f  E phi^4/(15 eps^2)=%.5f"%(eps,m2/(3*eps),m4/(15*eps*eps)))
# rho_eps(1)=1/w_eps, w_eps = int exp(y(1/2 tr U -1)) = e^{-y} 2 I_1(y)/y ~ sqrt(2/pi) y^{-3/2}
def w_eps(eps,n=40001):
    h=pi/(n-1); a=0.0
    for i in range(n):
        ph=i*h; w=(4 if i%2 else 2) if 0<i<n-1 else 1
        a+=2/pi*sin(ph)**2*exp((cos(ph)-1)/eps)*w
    return a*h/3
for eps in (0.1,0.01,0.001):
    print("eps=%g rho_eps(1)*eps^{3/2}=%.5f"%(eps,eps**1.5/w_eps(eps)))
print("0.72 vs 1/(2 log 2) =",1/(2*log(2)), "; 0.72*0.4/2 =",0.72*0.4/2,">=0.14")
