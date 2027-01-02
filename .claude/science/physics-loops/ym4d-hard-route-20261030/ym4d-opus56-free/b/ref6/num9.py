# referee 6: numbers of section 9 (Theorem E), of row 2463 Theorem 36, of the a=3 threshold, of W-constants, of the corollary of Theorem D
from math import log, exp, sqrt, pi
def bis(f,a,b,n=200):
    fa=f(a)
    for _ in range(n):
        m=(a+b)/2
        if (f(m)>0)==(fa>0): a=m
        else: b=m
    return (a+b)/2
# ---- section 9
def h(s,k=1.5): return k*log(1+s)-log(1+s**k)
def sigma(l): return bis(lambda s:h(s)-l,0.0,1.0)
def step(l):
    b=l; bs=[b]
    for k in range(3):
        b=2*b+2*log(1+sigma(b)**1.5); bs.append(b)
    s=sigma(b)
    return bs,1.5*log(1+s**2),2*log(1+s**1.5)
l=1/120
print("h(1)=.5 log2:",h(1.0),0.5*log(2))
for i in range(5):
    bs,l2,l3=step(l)
    print("iter",i,"l_in",l,"b_k",[round(x,6) for x in bs],"ok<.5log2",bs[-1]<.5*log(2),"l(2u)",round(l2,6),"l3(3u)",round(l3,6))
    l=l2
print("s<=1/180:",1.5*log(1+1/180),1/120)
print("68*.0052^2",68*.0052**2)
s=bis(lambda s:2*s-2*s*s-0.01,0,.25); print("s from 2s-2s^2<=1/100:",s,"s^(4/3)",s**(4/3),"1.5log(1+)",1.5*log(1+s**(4/3)))
print("exact s: ",bis(lambda s:2*log(1+s)-log(1+s*s)-.01,0,.5))
print("l3 at s=1/180:",2*log(1+1/180)-log(1+1/180**2))
print("large beta .5 log 8:",.5*log(8))
# ---- Theorem 36
def G(s,r): return log(1/s)*(1-4*s**(r-1)*(1+s)/(1+s**r))-3*(1+s)*log(1+s)/s
def d(s,r): return log(1+s)-log(1+s**r)/r
for r in (2,1.5,5/3,1.4):
    # find the smallest positive root
    s=1e-9
    while G(s,r)>0: s*=1.0005
    s0=bis(lambda x:G(x,r),s/1.001,s)
    print("Thm36 r",r,"s_r",s0,"d_r",d(s0,r),"l=r d_r",r*d(s0,r),"1/",1/(r*d(s0,r)))
