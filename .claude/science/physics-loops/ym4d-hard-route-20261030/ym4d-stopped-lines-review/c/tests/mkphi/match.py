# plaquette-character comparison of the image action with Wilson, and flow matching as in row 2532
import numpy as np
from math import log,exp
def ratios(x,n=60):
    N=n+60+int(2*x); v=[0.0]*(N+2); v[N]=1e-300
    for k in range(N,0,-1):
        v[k-1]=v[k+1]+2*k/x*v[k]
        if v[k-1]>1e250: v=[a*1e-250 for a in v]
    return np.array([v[k]/v[1] for k in range(n+1)])
def image_ratios(beta,b): return ratios(b*b*beta)**(b*b)
def rc(r,ph): # exp f normalized
    n=np.arange(1,len(r)); return (n*r[1:]*np.sin(np.outer(ph,n))).sum(1)/np.sin(ph)
def step(r,b,M=4000):
    # r: normalized character coefficients r_n = c_n/c_1 (per dimension) of exp f ; returns those of the b^2-fold conv of exp(b^2 f)
    ph=(np.arange(M)+0.5)*np.pi/M; w=rc(r,ph); w=np.maximum(w,1e-300); l=np.log(w); l-=l.max(); e=np.exp(b*b*l)
    n=np.arange(1,len(r)); # coefficient c_n/n = (1/n) int e chi_n dHaar, Haar = (2/pi) sin^2 dphi
    c=np.array([ (e*np.sin(k*ph)*np.sin(ph)).sum()/k for k in n]); c/=c[0]
    out=np.zeros(len(r)); out[1:]=np.maximum(c,0)**(b*b); return out
def flow_u(r,b,k):
    for _ in range(k): r=step(r,b)
    return r[2]
def match(r_img,b,k):
    # Wilson coupling with the same u_{1/2} after k further steps
    t=flow_u(r_img,b,k); lo,hi=0.5,6.0
    for _ in range(50):
        m=(lo+hi)/2
        if flow_u(ratios(m),b,k)<t: lo=m
        else: hi=m
    return (lo+hi)/2
for b in (2,3):
    for beta in (2.38,2.44,2.50,2.58,2.6355):
        r=image_ratios(beta,b); print("b",b,"beta",beta,"u_1/2 image %.4f Wilson-same-u: "%r[2], end="")
        lo,hi=0.1,10
        for _ in range(60):
            m=(lo+hi)/2
            if ratios(m)[2]<r[2]: lo=m
            else: hi=m
        print("%.4f"%lo, " flow matched (1,2,3 steps):", " ".join("%.4f"%match(r,b,k) for k in (1,2,3)))
