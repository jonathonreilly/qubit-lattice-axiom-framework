# own integer check of the criterion MT (2036)/(2044): h_n = 2 log Z(n;(2n)^3) - log Z(2n;(2n)^3) <= eps => gap
# rules (re-derived): D_b(a;B) = F(a;B) - (a/b) F(b;B) <= f_{b/a}(x), f_r(x) = log(1+x) - log(1+x^r)/r
#  (i) a<=t<=b<=h : D_h(t;B) <= f_{h/t}(x^(t/a));  (ii) one side b->h : D_b(a;H) <= (h/b) D_h(a;B)
import sys
from math import log1p,log
def f(r,x): return log1p(x)-log1p(x**r)/r
def inv(r,v):
    if v>=f(r,1.0): return None
    lo,hi=0.0,1.0
    for _ in range(45):
        m=(lo+hi)/2
        if f(r,m)<v: lo=m
        else: hi=m
    return hi
def grow(a,b,h,x):            # three sides b->h at time a, dummy period b
    r=b/a;q=h/b
    for _ in range(3):
        x=inv(r,q*f(q*r,x))
        if x is None: return None
    return x
def flow(n,eps,ratio,verbose=False,bmax=20000):
    x=inv(2.0,eps/2)
    if x is None: return None
    a,b=n,2*n; t=max(a,min(b-1,int(b/ratio))); x=x**(t/a); a=t; mx=x
    while b<bmax:
        h=b+1; y=grow(a,b,h,x)
        if y is None: return None
        t=max(a,min(b,int(h/ratio))); x=y**(t/a); a,b=t,h; mx=max(mx,x)
        if x<1e-4: return b,a,mx
        if x>0.2: return None
    return None
for n in (12,16,24,64,256):
    best=None
    for eps in [0.0001*k for k in range(560,720,5)]:
        ok=[ratio for ratio in (1.6,1.65,1.7,1.75,1.8,1.85) if flow(n,eps,ratio)]
        if ok: best=(eps,ok)
        else: break
    print("n=%d: closes up to eps = %.4f (ratios %s)"%(n,best[0] if best else 0,best[1] if best else None)); sys.stdout.flush()
print("n=12, eps=0.064, ratio 1.75: (b,a,max x) =",flow(12,0.064,1.75))
