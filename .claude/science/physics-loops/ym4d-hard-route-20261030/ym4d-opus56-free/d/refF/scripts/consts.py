from math import *
def Psi(D,x):
    Q=[x]
    for m in range(1,D): Q.append(2*Q[-1]+2*(expm1(Q[-1]))**2)
    return sum(2**(D-k+1)*expm1(Q[k-1])**2 for k in range(1,D+1))
for D,e,K in ((2,1/50,13),(3,1/1000,57),(4,1/1000,244)):
    # monotone check of Psi/x^2 on grid
    prev=0;mono=True
    for i in range(1,2001):
        x=e*i/2000; r=Psi(D,x)/x**2
        if r<prev-1e-9: mono=False
        prev=r
    print("D",D,"Psi/x^2 at eps:",Psi(D,e)/e**2,"limit",2**D*(2**D-1),"K",K,"ok",Psi(D,e)/e**2<=K,"mono",mono,"K*eps",K*e)
# (c),(d)
print("(8/3)/13",8/3/13,"e^.205-1<=1?",expm1(8/3/13), "0.21 case", expm1(0.21))
print("(16/3)/244",16/3/244,"*13",13*16/3/244)
# D-specific first factor 2^D/(2^D-1)
print([2**D/(2**D-1) for D in (2,3,4)])
# section 3
print("32/64000",32/64000,"128/506^2",128/506**2,"sum",32/64000+128/506**2)
print("log(1/.244)",log(1/.244),"2/that",2/log(1/.244))
print("13*2^-20",13*2**-20,"1/64000",1/64000)
print("log(50/13)",log(50/13))
# section 4
print("asinh(1)",asinh(1),"(1-1/2)/log2",0.5/log(2),"A>=",2*2/log(1/.26))
print("0.42*2.9",0.42*2.9)
# Amos and c_j: ratios by downward recurrence (Miller)
def ratios(y,nu_max):
    # r_nu = I_{nu+1}/I_nu ; r_{nu-1} = 1/(2nu/y + r_nu)
    N=int(nu_max+60+3*y)
    r=0.0; R={}
    for nu in range(N,0,-1):
        r=1.0/(2*nu/y+r)   # r_{nu-1}
        if nu-1<=nu_max: R[nu-1]=r
    return R
worst=1e9; worst2=1e9; am=1e9
for eps in (0.2,0.1,0.05,0.02,0.01,0.004,0.002):
    y=1/eps; J=int(4/eps)
    R=ratios(y,J+2)
    lc=0.0
    for j in range(1,J):
        nu=j
        bound=exp(-asinh((nu+.5)/y))
        am=min(am,bound-R[nu])
        lc+=log(R[nu])
        if j+.5<=1/eps: worst=min(worst,-lc/(eps*j*(j+2)))
        else: worst2=min(worst2,-lc*eps)
    print("eps",eps,"min -log c_j/(eps j(j+2)) for j+1/2<=1/eps:",worst,"  min -eps log c_j beyond:",worst2,"  min(Amos-ratio)",am)
# also nu=0 for Amos
# law of phi
def mom(eps,p):
    n=20000; a=0;b=0
    top=min(pi,20*sqrt(eps))
    h=top/n
    for i in range(n):
        f=(i+.5)*h
        w=exp((cos(f)-1)/eps)*sin(f)**2
        a+=w*f**p; b+=w
    return a/b
for eps in (0.1,0.03,0.01,0.003): print("eps",eps,"E phi^2/(3eps)",mom(eps,2)/(3*eps),"E phi^4/(15 eps^2)",mom(eps,4)/(15*eps**2))
