# Referee L: second, independent check of the (E3) routes with 1/18 (all T that are not covered by "3 | T or 4 | T" below 14).
# Interval style: every cap is rounded UP, every inequality of (G2) is tested with outward rounding (decimal, 60 digits).
# The routes are read from refL_e3_routes.out; nothing else is taken from the first program.
import re
from decimal import Decimal as D, getcontext, ROUND_CEILING, ROUND_FLOOR
getcontext().prec=60
E=D(10)**-50
def ln_up(x): return x.ln()+E
def ln_dn(x): return x.ln()-E
def step(a,b,h,y):
    """least X (rounded up to 40 digits) with b ln(1+X) - a ln(1+X^(b/a)) >= h ln(1+y); returns X"""
    rhs=h*ln_up(1+y)
    assert rhs < (b-a)*ln_dn(D(2)), "G2 hypothesis"
    def lhs_dn(X): return b*ln_dn(1+X)-a*ln_up(1+((D(b)/D(a))*X.ln()+E).exp())
    lo,hi=y,D(1)-E
    for _ in range(170):
        m=(lo+hi)/2
        if lhs_dn(m)>=rhs: hi=m
        else: lo=m
    X=hi.quantize(D(10)**-40,rounding=ROUND_CEILING)
    assert lhs_dn(X)>=rhs and X<1
    return X
def check(T,route):
    y=D('0.028588'); assert 2*ln_dn(1+y)-ln_up(1+y*y) >= D(1)/18
    assert route[0]==(T,2*T)
    rate=None
    for k,(a,b) in enumerate(route):
        r=-ln_up(y)/a; rate=r if rate is None else min(rate,r)
        if k+1==len(route): break
        a1,b1=route[k+1]; assert a1>=a and b1>=b and a1<b1
        X=y
        if b1>b:
            for _ in range(3): X=step(a,b,b1,X)
        y=((D(a1)/D(a))*X.ln()+E).exp()
    a,b=route[-1]; X=D('2.1')**3*y; t=D('2.1')*(1-X/2-((D(b)/D(a)-1)*X.ln()+E).exp())
    return y,t,rate
txt=open('work/referee/refL_e3_routes.out').read().split('\n')
for i,l in enumerate(txt):
    m=re.match(r'T=(\d+)',l)
    if m:
        T=int(m.group(1)); route=[tuple(map(int,p)) for p in re.findall(r'\((\d+),(\d+)\)',txt[i+1])]
        y,t,r=check(T,route); print('T=%d: %d pairs, last cap %.4e, tail test %.6f (>2: %s), least rate on the route %.4f/T'%(T,len(route),y,t,t>2,float(r)*T))
