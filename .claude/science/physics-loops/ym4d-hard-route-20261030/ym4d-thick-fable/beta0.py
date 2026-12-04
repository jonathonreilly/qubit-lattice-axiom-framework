# Row 2150. Guide (floats): largest coupling at which "known exact supports + tail from k0" fits (KP-site), R = 1.
# Imports the formulas of budget.py by re-stating them. Run: python3 -I -B beta0.py
from fractions import Fraction as Fr
from math import factorial as f, exp
ROOT={8:32,12:432,14:1680,15:1680,19:7904,20:74080,21:122976,22:73216}
def r1zc(beta):
    b=Fr(beta).limit_denominator(1000); h=b/2
    I=lambda nu: sum(h**(2*m+nu)/(f(m)*f(m+nu)) for m in range(30))
    r=[None]+[float(I(k+1)/I(1)) for k in range(1,7)]
    return r[1],sum((n+1)**2*r[n]**6 for n in range(1,7))
def margin(beta,k0,rate):
    r1,zc=r1zc(beta)
    c={8:32*zc,12:432*4*r1**10,14:1680*zc**2,15:1680*zc**2}
    for k in (19,20,21,22): c[k]=ROOT[k]*zc**3
    best=-1
    for i in range(1,3000):
        a=i*1e-4; q=(rate*r1*exp(a))**2
        if q>=1: break
        m=a-sum(v*exp(k*a) for k,v in c.items())-12*(rate*r1)**(k0-2)*exp(k0*a)/(1-q)
        best=max(best,m)
    return best
for rate,name in ((3.5,"7/2"),(11/3,"11/3")):
    for k0 in (16,20,24,30):
        b=0.60; last=None
        while b<1.001:
            if margin(b,k0,rate)>0: last=b
            b=round(b+0.01,2)
        print("rate %s, exact data below %d sites: fits up to beta = %s"%(name,k0,last))
