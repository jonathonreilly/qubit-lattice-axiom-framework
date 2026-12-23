# Arithmetic behind the on-file neutral one-box test (critic141.md sec. 2, critic142.md (1) second bound) and its relation to Proposition 10
import math
for M0,d,D0,C,K,g in ((64,1/50,.022,1.25,3.795,.055),(1024,1/44,.023,1.241,3.767,.012),(64,1/625,.002,1.045,3.14,3.24)):
    c=1+4*D0**(.75-1/M0)/(1-D0/2); k=3*C/(1-D0/2)
    print("M0=%d d=1/%.0f: C needed %.5f <= %.4g %s; K needed %.5f <= %.4g %s; enlarged %.6f < %.6f %s; gamma %.5f >= %.4g %s"%(M0,1/d,c,C,c<=C,k,K,k<=K,
      (1+C/M0)**3*math.log(1+d),math.log(1+D0),(1+C/M0)**3*math.log(1+d)<math.log(1+D0),math.log(1/d)-K*(1+1/M0),g,math.log(1/d)-K*(1+1/M0)>=g))
f=lambda r:7*r/3+12*r*r
def inv(t):
    lo,hi=0,.01
    for _ in range(100):
        m=(lo+hi)/2
        if f(m)<t: lo=m
        else: hi=m
    return lo
print("r allowed at M>=64 (excess 1/50): %.6f = 1/%.1f ; at M>=1024 (excess 1/44): %.6f = 1/%.1f"%(inv(1/50),1/inv(1/50),inv(1/44),1/inv(1/44)))
r=math.exp(1/300)-1; print("Proposition 10: l<=1/300 gives r<=%.6f = 1/%.1f and excess <= %.6f"%(r,1/r,f(r)))
for r in (1e-4,.003,.01): 
    c2=(7/6)*16/((2-8*r)*(1-8*r)**2); print("r=%g: r^2 coefficient of the second bound %.4f <= 12 %s"%(r,c2,c2<=12))
