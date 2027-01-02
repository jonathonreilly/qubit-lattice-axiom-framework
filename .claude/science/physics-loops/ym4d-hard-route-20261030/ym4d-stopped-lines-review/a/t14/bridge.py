# T14, bridge: D = 35..57 from the values S(m;(2m)^3), m = 17..28, of dp14 (or h1's program), with rule (X) and rule (T) only.
# For D = 2m or 2m+1: time m, box (2m)^3 -> each side to D or 2D by (X) with a=m, b=2m; then time m -> D by (T).
import math,re,sys
S={}
for l in open(sys.argv[1]):
    r=re.match(r'D=(\d+)\s+Phi<=(\S+)\s+\((\S+) (\S+) (\S+) (\S+)\)',l)
    if r: S[int(r.group(1))]=float(r.group(6).rstrip(')'))
def X(a,b,h,y):
    # smallest upper bound x: b log(1+x) - a log(1+x^(b/a)) <= h log(1+y), largest x on the first branch
    if h==b: return y
    R=h*math.log1p(y); f=lambda x:b*math.log1p(x)-a*math.log1p(x**(b/a))
    lo,hi=0.0,0.5
    assert f(hi)>R
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)>R: hi=mid
        else: lo=mid
    return hi*(1+1e-9)
ok=True
for D in range(35,58):
    m=D//2
    if m not in S: print('no value for m =',m); ok=False; continue
    s=S[m]*(1+5e-3)      # the log prints three digits; add half a percent
    e=[]
    for k in range(4):
        y=s
        for j in range(3): y=X(m,2*m,2*D if j<k else D,y)
        e.append(y**(D/m))
    phi=sum(w*math.log1p(t) for w,t in zip((16,8,4,2),e))
    print('D=%d m=%d S(m;(2m)^3)<=%.3g  Phi<=%.4g %s'%(D,m,s,phi,'ok' if phi<=0.01 else 'NOT ENOUGH')); ok&=phi<=0.01
print('all ok:',ok)
