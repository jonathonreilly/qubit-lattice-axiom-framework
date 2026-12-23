import numpy as np
from math import *
# Theorem 36, eq (307)
def lhs(r,s): return log(1/s)*(1-4*s**(r-1)*(1+s)/(1+s**r))
def rhs(s): return 3*(1+s)*log(1+s)/s
def root(r):
    lo,hi=1e-9,0.2
    for _ in range(200):
        m=(lo+hi)/2
        if lhs(r,m)-rhs(m)>0: lo=m
        else: hi=m
    return lo
def d(r,s): return log(1+s)-log(1+s**r)/r
for r in (2,1.5,5/3,1.4):
    s=root(r); print("Thm36 r=%.4f s_r=%.6f=1/%.2f  r*d_r=%.6f=1/%.2f   S-threshold exp(d_r)-1=1/%.2f"%(r,s,1/s,r*d(r,s),1/(r*d(r,s)),1/(exp(d(r,s))-1)))
print("s0=1/34: d_2=%.6f, 1/36=%.6f, 2*d_2=%.6f, 1/18=%.6f"%(d(2,1/34),1/36,2*d(2,1/34),1/18))
# W1/W2 constants
s=1/40
print("W1:",((1+s)**4*exp(2*s*s)-1)/s,"squared",(((1+s)**4*exp(2*s*s)-1)/s)**2,"W2:",((1+s)**4-1)/s, "4.2/18=",4.2/18, "1.2 vs",1+4.2*s)
print("log(40/18)=",log(40/18))
# critic142: r with 7/3 r+12 r^2=1/50 and 1/44
for x in (1/50,1/44):
    r=(-7/3+sqrt(49/9+48*x))/24; print("critic142 second bound <= %.5f: r <= 1/%.2f"%(x,1/r))
print("Prop10: exp(1/300)-1 = 1/%.2f"%(1/(exp(1/300)-1)))
print("orientation141: 7r/(1-8r)=1/50 -> r=1/%.2f ; 1/44 -> 1/%.2f"%(1/((1/50)/(7+8/50)),1/((1/44)/(7+8/44))))
# Gaussian s_oo(x;y) on the twisted fibre n x n
def soo(n,x,y):
    g=0
    for (a1,a2) in ((0,1),(1,0),(1,1)):
        k=np.arange(n); p1=pi*(2*k+a1)/n; p2=pi*(2*k+a2)/n; p4=2*pi*np.arange(y)/y
        K=(4*np.sin(p1/2)**2)[:,None,None]+(4*np.sin(p2/2)**2)[None,:,None]+(4*np.sin(p4/2)**2)[None,None,:]
        w=2*np.arcsinh(np.sqrt(K)/2); g+=-2*np.sum(np.log1p(-np.exp(-x*w)))
    return exp(g)-1
for n in (2,3,4,8,16,32,48): print("s_oo(3n;6n) n=%d: %.6f   ratio (1/40)/s: %.2f"%(n,soo(n,3*n,6*n),1/40/soo(n,3*n,6*n)))
# dilute gas guide, own version: masses in units sqrt(sigma): 0++ 3.78 (1), 2++ 5.45 (5); torelon E^2=L^2-2pi/3
def S(t,L,R=8):
    q=np.arange(-R,R+1); p=2*pi/L
    P2=p*p*(q[:,None,None]**2+q[None,:,None]**2+q[None,None,:]**2); Q2=p*p*(q[:,None]**2+q[None,:]**2)
    tot=sum(g*np.exp(-t*np.sqrt(m*m+P2)).sum() for m,g in ((3.78,1),(5.45,5),(6.0,1)))
    E2=L*L-2*pi/3
    if E2<=0: return 1e9
    return tot+3*np.exp(-t*np.sqrt(E2+Q2)).sum()
def solve(f,thr,lo=1.7,hi=12):
    for _ in range(50):
        m=(lo+hi)/2
        if f(m)>thr: lo=m
        else: hi=m
    return hi
def F(k,L): return k*log(1+S(L/k,L))-log(1+S(L,L))     # k F(L/k,L^3)-F(L^4), top box side L
def Phi(L):  # 16F(D^4)-F((2D)^4), D=L/2: telescoped folds need rectangular boxes; use exact dilute-gas exponentiation
    D=L/2
    # vacuum energy finite-size: use crossing symmetric dilute gas: log Z = volume term + sum over wrapped objects; approximate by leading one-body terms
    return None
print("largest side: E1 %.2f  E2 %.2f  E3 %.2f  E4(1/120) %.2f  E4(1/85) %.2f"%(solve(lambda L:F(2,L),.01),solve(lambda L:S(L/2,L),1/50),solve(lambda L:F(2,L),1/18),solve(lambda L:F(1.5,L),1/120),solve(lambda L:F(1.5,L),1/85)))
# E0: symmetric dilute gas on D^4: log Z(D^4)-f D^4 = 6 w(D)+ g(D): glueball winding 4*(...)...
from scipy.special import k1
def logZ_sym(D):
    # free massive particle winding around the 4-torus: sum over n!=0 of m^2/(4 pi^2 |n D|^2)... = V * (m^2/(2 pi^2 r^2)) K_2(m r) /1
    from scipy.special import kn
    tot=0
    q=np.arange(-3,4)
    for m,g in ((3.78,1),(5.45,5),(6.0,1)):
        for a in q:
            for b in q:
                for c in q:
                    for e in q:
                        r=D*sqrt(a*a+b*b+c*c+e*e)
                        if r>0: tot+=g*D**4*m*m/(4*pi**2*r*r)*kn(2,m*r)
    E2=D*D-2*pi/3
    tot+=6*D*D*sum((sqrt(E2)/(2*pi*0+1))*0 for _ in range(1)) # placeholder, tubes added below
    # tube world sheets wrapping a plane: per plane, transverse position over D^2: exp(-D sqrt(E2)) summed over transverse momenta
    if E2<=0: return 1e9
    Q2=(2*pi/D)**2*(q[:,None]**2+q[None,:]**2)
    tot+=6*np.exp(-D*np.sqrt(E2+Q2)).sum()
    return tot
print("E0 largest side 2D: %.2f"%(2*solve(lambda D:16*logZ_sym(D)-logZ_sym(2*D),.01,1.7,8)))
