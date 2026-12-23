# Referee 2: independent certified recomputation of the Theorem E iteration with rational interval arithmetic for log and powers.
# sigma(b) = inverse of h(s)=1.5 log(1+s)-log(1+s^1.5) on [0,1]. All upper bounds rounded outward (mpmath intervals).
from mpmath import iv, mp, mpf
mp.dps=40; iv.dps=40
def h(s): s=iv.mpf(s); return iv.mpf(3)/2*iv.log(1+s)-iv.log(1+s**(iv.mpf(3)/2))
def sigma_up(b):   # rational s with certified h(s)>=b, so sigma(b)<=s
    lo,hi=mpf(0),mpf(1); assert h(hi).a>=b.b if hasattr(b,'b') else True
    for _ in range(110):
        m=(lo+hi)/2
        if h(m).a>=b.b: hi=m
        else: lo=m
    return iv.mpf(hi)
def step(l):
    b=l; bs=[b]
    for _ in range(3):
        s=sigma_up(b); b=2*b+2*iv.log(1+s**(iv.mpf(3)/2)); b=iv.mpf(b.b); bs.append(b)
    s=sigma_up(b); return iv.mpf((iv.mpf(3)/2*iv.log(1+s**2)).b), iv.mpf((2*iv.log(1+s**(iv.mpf(3)/2))).b), bs
for start in (iv.mpf(1)/120,):
    l=iv.mpf(start.b); half=(iv.log(2)/2).a
    for k in range(6):
        ln,l3,bs=step(l); assert all(b.b<half for b in bs)
        print("scale u*%d: l<=%.6f  b_k<=%s (all < (1/2)log2=%.4f)  l_3(%du)<=%.6f  next l<=%.6f"%(2**k,float(l.b),["%.5f"%float(b.b) for b in bs],float(half),3*2**k,float(l3.b),float(ln.b)))
        if l3.b<=mpf(1)/100:
            print("  68*l_3^2 <= %.6f (claimed <.002)"%(68*float(l3.b)**2)); break
        l=ln
# largest starting value for which the iteration contracts (fixed point)
lo,hi=mpf(1)/200,mpf(1)/60
for _ in range(60):
    m=(lo+hi)/2
    try: ok=step(iv.mpf(m))[0].b<m
    except AssertionError: ok=False
    if ok: lo=m
    else: hi=m
print("fixed point of the step: l*=%.6f = 1/%.2f"%(float(lo),1/float(lo)))
# strictness paragraph
import math
f=lambda s:2*math.log1p(s)-math.log1p(s*s)
lo,hi=0,.5
for _ in range(80):
    m=(lo+hi)/2
    if f(m)<.01: lo=m
    else: hi=m
print("2log(1+s)-log(1+s^2)=1/100 at s=%.6f; roots of 2s-2s^2=1/100: %.6f, %.6f"%(hi,(1-math.sqrt(1-.02))/2,(1+math.sqrt(1-.02))/2))
s=.00506; print("s^{4/3}=%.6f, l(2v)<=1.5 log(1+s^{4/3})=%.6f"%(s**(4/3),1.5*math.log1p(s**(4/3))))
print("2log(1+1/180)-log(1+1/180^2)=%.6f ; f is increasing on [0,1]; f(1)=log2=%.4f; for s>1 l_3>=log(1+s)>=log 2"%(f(1/180),math.log(2)))
print("(1/2)log 8=%.4f"%(.5*math.log(8)))
