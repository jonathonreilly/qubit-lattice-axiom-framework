"""Referee K: small checks for Section 4.4 (text after the proof) and 4.5."""
import math, importlib.util, os
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("refK_growth_exact",os.path.join(here,"refK_growth_exact.py"))
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
from fractions import Fraction as F
# 1. version without the top eigenvalue: (3/2)log(1+s)-log(1+s^{3/2}) at s=0.0086 against 1/84
s=0.0086; v=1.5*math.log1p(s)-math.log1p(s**1.5)
print("h(0.0086) = %.8f, 1/84 = %.8f, 1/v = %.4f"%(v,1/84,1/v))
# exact: need (1+s)^3 > e^{2/84} (1+V)^2 with V>=s^{3/2}
S=F(86,10000); V=F(m.power_up(int(S*m.D),3,2),m.D); E=m.exp_upper(F(1,42))
print("exact: (1+s)^3 > E(1/42)(1+V)^2 :",(1+S)**3>E*(1+V)**2)
# 2. F(D^4) from Phi(D)<=1/100 and Phi(2x)<=70 Phi(x)^2
p=0.01;t=0
for k in range(12):
    t+=p/16**(k+1); p=70*p*p
print("F(D^4) <= %.7f ; times 32/3 = %.6f ; e^x-1 = %.6f"%(t,t*32/3,math.expm1(t*32/3)))
# 3. own re-derivation of the constant 70 in the doubling step: worst ratio of my bound for Phi(2D) to Phi(D)^2
def solve(g,rhs):
    lo,hi=0.0,1.0
    for _ in range(200):
        c=(lo+hi)/2
        if g(c)<rhs: lo=c
        else: hi=c
    return hi
g=lambda x:2*math.log1p(x)-math.log1p(x*x)
w=0
for i in range(1,101):
    e=i*1e-4
    x=solve(g,e); tot=0
    for k,c in enumerate((8,4,2,1)):
        q=x*x      # excited sum at the doubled time
        tot+=c*2*math.log1p(q)
        x=solve(g,4*math.log1p(x))
    w=max(w,tot/e/e)
print("doubling step: my bound gives Phi(2D) <= %.2f Phi(D)^2 for Phi(D)<=0.01"%w)
# 4. route of run 2456 to (16,32) from 0.00813
r=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,13),(10,16),(13,20),(16,25),(16,32)]
Y=int(F('0.00813')*m.D)+1
a,b=r[0]
for (t2,h) in r[1:]:
    X=Y
    if h>b:
        for i in range(3): X=m.side(X,a,b,h)
    Y=m.power_up(X,t2,a) if t2>a else X
    a,b=t2,h
print("run 2456: S(16;32^3) <= %.10f (record: 0.0048862906), <=1/200: %s ; 2 log(1.005) = %.6f"%(Y/m.D,Y*200<=m.D,2*math.log(1.005)))
# 5. free photons: S(2d;(3d)^3), two polarisations, k != 0 only
def photon(T,L,cut=60):
    s=0;N=int(cut*L/(2*math.pi*T))+2
    for i in range(-N,N+1):
        for j in range(-N,N+1):
            for k in range(-N,N+1):
                if i==j==k==0: continue
                e=2*math.pi*math.sqrt(i*i+j*j+k*k)*T/L
                if e<cut: s-=2*math.log1p(-math.exp(-e))
    return math.expm1(s)
print("free photons without zero modes: S(2d;(3d)^3) = %.4f, S(d;(2d)^3) = %.4f"%(photon(2,3),photon(1,2)))
# 6. gap rates implied by the two ways of reading the route: min over stages against limit
