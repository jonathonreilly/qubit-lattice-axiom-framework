# Equal-sided tori [k,k;k,k] (d=4) from the STATED bounds only:
#  start  C.4 : o[k0,k0;2k0+1,2k0+1] <= 0.01 q^(2^(2k0-1)),  g<=2.2 o  (C.1a)
#  transverse doublings p=2k0+1..k-1 (C.1d, C.2, C.3b): g -> 9 g + 5.006*0.001*q^(2^(p-1)) , then o<=g/2 (proof of C.1a)
#  plane doublings j=k0..k-1 at fixed transverse exponent k (C.1c, C.3c): log o -> 4 log o + (2*0.0041+0.0201)*4^(k-j-1) q^(2^j)
import math
def lae(x,y):
    if x<y:x,y=y,x
    return x+math.log1p(math.exp(y-x)) if y-x>-700 else x
def ratio(k,q):
    lq=math.log(q); best=None
    for k0 in range(1,(k-1)//2+1):
        lo=math.log(0.01)+2.0**(2*k0-1)*lq
        lg=math.log(2.2)+lo
        for p in range(2*k0+1,k): lg=lae(math.log(9)+lg, math.log(0.005006)+2.0**(p-1)*lq)
        lo=lg-math.log(2)
        if lg>math.log(0.17): continue
        for j in range(k0,k):
            e=(2*0.0041+0.0201)*math.exp((k-j-1)*math.log(4)+2.0**j*lq)
            lo=4*lo+e
            if lo>0: break
        if lo<0:
            r=-lo/(2.0**(2*k-1)*-lq)
            if best is None or r>best[0]: best=(r,k0)
    return best
for q in (0.5,0.1,0.001):
    print('q=%g: k: (sigma_equal/sigma_01, k0)  '%q,'  '.join('%d:%.3f(%d)'%((k,)+ratio(k,q)) for k in (3,4,5,6,8,11,16,25,40,80,160,400)))
