# Decimation comparison (row 2532, statement (2)):  Phi2[f](bD) <= Phi2[R_b f](D).
# Leading strong-coupling finite-size term for side N >= 5: Phi2(N) = 192 N^3 u^(4N)  (row 2538 check),
# u = I_2/I_1 at coupling beta; the image has u' = u(b^2 beta)^(b^2).
# As D -> infinity the statement needs  u(beta)^(4b) <= u'^4 , i.e. u(beta) <= u(b^2 beta)^b.
import numpy as np
from math import log
def I(n,x):
    s=0.0; t=1.0
    # series for small x, ratio by downward recurrence otherwise
    N=60+int(2*x)
    r=0.0
    vals=[0.0]*(N+2); vals[N]=1e-300; 
    for k in range(N,0,-1):
        vals[k-1]=vals[k+1]+2*k/x*vals[k]
        if vals[k-1]>1e250:
            vals=[v*1e-250 for v in vals]
    return vals[n]/vals[0]   # I_n/I_0
def u(x): return I(2,x)/I(1,x)
for b in (2,3,4):
    f=lambda x: u(x)-u(b*b*x)**b
    lo,hi=1e-3,3.0
    # f>0 at small x (violation), f<0 later
    xs=np.linspace(0.01,4,2000); s=[f(x) for x in xs]
    cr=[xs[i] for i in range(len(xs)-1) if s[i]>0>=s[i+1] or s[i]<0<=s[i+1]]
    print("b",b,"violated for beta below", [round(c,3) for c in cr], " leading estimate", round((4/(b**2)**1)*( (4/(b*b))**0 )*0+ (4**(b-1)/(b*b)**b)**(1/(b-1)),4))
for b,D in ((2,8),(3,5),(3,8)):
    for beta in (0.05,0.1,0.15,0.2,0.3,0.5):
        L=log(192*(b*D)**3)+4*b*D*log(u(beta)); R=log(192*D**3)+4*D*b*b*log(u(b*b*beta))
        print(b,D,beta,"log Phi2[f](bD)=%.1f  log Phi2[Rf](D)=%.1f"%(L,R),"OK" if L<=R else "VIOLATED")
