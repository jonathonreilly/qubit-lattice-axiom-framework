# Referee L: independent recomputation of the routes of Proposition G (section 4.4).
# Decimal arithmetic, 50 digits, every cap rounded up by a relative 1e-25.
from decimal import Decimal as D, getcontext, ROUND_CEILING
import re,sys
getcontext().prec=50
ln2=D(2).ln()
def f(a,b,x):              # b log(1+x) - a log(1+x^{b/a})
    a=D(a);b=D(b)
    return b*(1+x).ln()-a*(1+((x.ln()*b/a).exp())).ln()
def grow(a,b,h,y):         # one side from b to h at time a
    t=D(h)*(1+y).ln()
    if t>=(D(b)-D(a))*ln2: return None
    lo=y; hi=D(1)
    for _ in range(170):
        m=(lo+hi)/2
        if f(a,b,m)>=t: hi=m
        else: lo=m
    return hi*(1+D(10)**-25)
def up3(x):               # round up to 3 significant digits
    return D(x).quantize(D(1).scaleb(x.adjusted()-2),rounding=ROUND_CEILING)
def route(y0,pairs,verbose=True):
    y=D(y0);caps=[y]
    for k in range(len(pairs)-1):
        (a,b),(a2,h)=pairs[k],pairs[k+1]
        assert a<b and a2>=a and h>=b, (a,b,a2,h)
        if h>b:
            for _ in range(3):
                y=grow(a,b,h,y)
                if y is None: return None
        if a2>a: y=(y.ln()*D(a2)/D(a)).exp()*(1+D(10)**-25)
        caps.append(y)
    a,b=pairs[-1]
    X=D('9.261')*y
    s=D(b)/D(a)-1
    tail=D('2.1')*(1-X/2-(X.ln()*s).exp())
    rate=min(-caps[k].ln()/D(pairs[k][0]) for k in range(len(pairs)))
    ratetail=-y.ln()/D(a)-6*D('2.1').ln()/D(a)
    return caps,tail,min(rate,ratetail),rate,ratetail
txt=open('work/referee/attack-as-refereed-L.md').read().split('\n')
rows={}
for i,l in enumerate(txt,1):
    m=re.match(r'\| (\d?d), (\d?d): ([0-9.]+) \| (.*) \|$',l)
    if m: rows[(m.group(1),m.group(2),m.group(3))]=(i,m.group(4))
last=None
for key,(i,s) in rows.items():
    if 'the same pairs' in s:
        pairs=last
        printed=None
    else:
        it=re.findall(r'\((\d+),(\d+)\) ([0-9.e-]+)',s)
        pairs=[(int(a),int(b)) for a,b,c in it]
        printed=[D(c) for a,b,c in it]
        last=pairs
    r=route(key[2],pairs)
    if r is None: print(i,key,'ROUTE BREAKS'); continue
    caps,tail,rate,r1,r2=r
    ok=None
    if printed: ok=all(c<=p for c,p in zip(caps,printed)); 
    print('line',i,key,'caps<=printed:',ok,' last cap %.4e'%caps[-1],' tail test (>2): %.6f'%tail,' rate %.5f (stages %.5f, doublings %.5f)'%(rate,r1,r2))
    if printed and not ok:
        for (a,b),c,p in zip(pairs,caps,printed): print('    ',a,b,'%.6e'%c,p,c<=p)
    if printed:
        big=[(ab,'%.4e'%c,str(p)) for ab,c,p in zip(pairs,caps,printed) if up3(c)!=p.normalize() and abs(up3(c)-p)>D('1e-30')]
        print('     entries where printed != my value rounded up:',big)
