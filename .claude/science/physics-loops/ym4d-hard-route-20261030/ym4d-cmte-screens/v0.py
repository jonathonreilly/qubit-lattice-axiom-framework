# 2060 eq (3)/(5) bulk part: (1/2)(1/n^3) sum_{k!=0} cos^2(k_s/2) P_ss/lambda * (1+e^-g)/(4 sinh g), 2cosh g=2+lambda
# claim: slope in log n -> 1/(12 pi^2) (c_H=1)
import numpy as np
def V(n):
    k=2*np.pi*np.arange(n)/n; kh2=4*np.sin(k/2)**2
    A,B,C=np.meshgrid(kh2,kh2,kh2,indexing='ij'); lam=A+B+C; lam[0,0,0]=1
    cs=np.cos(k/2)**2; CS=cs[:,None,None]*np.ones_like(lam)
    Pss=1-A/lam; g=np.arccosh(1+lam/2)
    f=CS*Pss/lam*(1+np.exp(-g))/(4*np.sinh(g)); f[0,0,0]=0
    return 0.5*f.sum()/n**3
ns=[16,32,64,128]; v=[V(n) for n in ns]
for a,b,n in zip(v,v[1:],ns): print(n,"->",2*n," slope",(b-a)/np.log(2)," target 1/(12pi^2)=",1/(12*np.pi**2))
