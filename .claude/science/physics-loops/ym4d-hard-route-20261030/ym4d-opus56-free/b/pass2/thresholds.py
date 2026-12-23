# GUIDE computation: entrance thresholds for time ratio k (=L/t) and transverse step c (=L'/L)
# Known: loss  d(t->L; y) = k*log(1+s(t;y)) - log(1+s(L;y)),  s(L)<=s(t)^k.
# Recursion: b0=l ; b_{j+1} = c*b_j + c*log(1+sig(b_j)^k) ; then s(t;L'^3)<=sig(b3), s(ct;L'^3)<=sig(b3)^c,
# new loss l' <= k*log(1+sig(b3)^c).
from math import log,exp,sqrt,pi
from fractions import Fraction as Fr
def h(k,s): return k*log(1+s)-log(1+s**k)
def sig(k,z):
    if z>=(k-1)*log(2): return None
    lo,hi=0.0,1.0
    for _ in range(200):
        m=(lo+hi)/2
        if h(k,m)<z: lo=m
        else: hi=m
    return hi
def step(k,c,l):
    b=l
    for _ in range(3):
        s=sig(k,b)
        if s is None: return None
        b=c*b+c*log(1+s**k)
    s=sig(k,b)
    if s is None: return None
    return k*log(1+s**c), b, s
def lstar(k,c):
    lo,hi=0.0,0.3
    for _ in range(80):
        m=(lo+hi)/2
        r=step(k,c,m)
        if r is not None and r[0]<m: lo=m
        else: hi=m
    return lo
# dilute gas guide for the full excited sum s(t;L^3), units sqrt(sigma)=1
masses=[(3.78,1),(5.45,5),(6.0,1)]
def S(t,L):
    p=2*pi/L; tot=0
    R=range(-8,9)
    for m,g in masses:
        for a in R:
            for b in R:
                for c in R:
                    tot+=g*exp(-t*sqrt(m*m+p*p*(a*a+b*b+c*c)))
    E2=(L)**2-2*pi/3
    if E2<=0: return 9e9
    for a in R:
        for b in R:
            tot+=3*exp(-t*sqrt(E2+p*p*(a*a+b*b)))
    return tot
def loss(t,k,L): return k*log(1+S(t,L))-log(1+S(L,L))
def guideL(k,l):
    lo,hi=1.6,8.0
    for _ in range(40):
        m=(lo+hi)/2
        if loss(m/k,k,m)>l: lo=m
        else: hi=m
    return hi
if __name__=="__main__":
    print("on file:  one-fold, l<=1/100 at aspect 1/2: L=2D = %.3f"%guideL(2,0.01))
    for k in (Fr(2),Fr(5,3),Fr(3,2),Fr(7,5),Fr(4,3),Fr(5,4)):
        for c in (Fr(2),Fr(3,2),Fr(4,3),Fr(5,4),Fr(6,5)):
            l=lstar(float(k),float(c)); s=sig(float(k),l)
            print("k=%-4s c=%-4s  l*=%.5f (1/%.1f)  s*=%.5f   guide L=%.3f"%(k,c,l,1/l,s,guideL(float(k),l)))
