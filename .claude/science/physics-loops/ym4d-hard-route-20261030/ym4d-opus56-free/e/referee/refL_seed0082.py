# Referee L: S(2d;(3d)^3) <= 0.0082 still gives the rate 1/6.  Rules (G1)-(G6) of section 4.4, 50 digits, every cap rounded up by a relative 1e-25.
from decimal import Decimal as D, getcontext
getcontext().prec=50
ln2=D(2).ln()
def f(a,b,x): a=D(a);b=D(b); return b*(1+x).ln()-a*(1+((x.ln()*b/a).exp())).ln()
def grow(a,b,h,y):
    t=D(h)*(1+y).ln(); assert t<(D(b)-D(a))*ln2
    lo=y;hi=D(1)
    for _ in range(170):
        m=(lo+hi)/2
        if f(a,b,m)>=t: hi=m
        else: lo=m
    return hi*(1+D(10)**-25)
P=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,12),(10,16),(13,20),(16,25),(20,30),(24,36),(29,42),(35,50),(41,58),(48,66),(55,75),(63,84),(71,94),(79,103),(87,112),(96,122),(105,132),(114,142),(124,153),(134,164),(144,175),(154,186),(164,196),(174,207),(200,218)]
for seed in ('0.0082',):
    y=D(seed);out=['%.3e'%y]
    for (a,b),(a2,h) in zip(P,P[1:]):
        if h>b:
            for _ in range(3): y=grow(a,b,h,y)
        if a2>a: y=(y.ln()*D(a2)/D(a)).exp()*(1+D(10)**-25)
        out.append('%.3e'%y)
    a,b=P[-1]; X=D('9.261')*y; s=D(b)/D(a)-1; tail=D('2.1')*(1-X/2-(X.ln()*s).exp()); rate=-y.ln()/D(a)-6*D('2.1').ln()/D(a)
    print('seed',seed,'last pair',P[-1],'last cap %.4e'%y,'tail test %.6f (>2)'%tail,'rate %.6f (>= 1/6 = 0.166667: %s)'%(rate,rate>=D(1)/6))
    print(' '.join('(%d,%d) %s'%(p[0],p[1],o) for p,o in zip(P,out)))
