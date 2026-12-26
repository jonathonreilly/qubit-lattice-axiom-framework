# Referee L: 4.5 claims 2 log Z(16;32^3) - log Z(32;32^3) <= 1/100 when S(2;3^3) < 0.00813.
import sys
sys.path.insert(0,'work/referee')
src=open('work/referee/refL_routes.py').read().split("txt=open")[0]
exec(src)
pairs=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,12),(10,16),(13,20),(17,25),(21,31),(25,37)]
y=D('0.00813');caps={pairs[0]:y}
for k in range(len(pairs)-1):
    (a,b),(a2,h)=pairs[k],pairs[k+1]
    if h>b:
        for _ in range(3): y=grow(a,b,h,y)
    if a2>a: y=(y.ln()*D(a2)/D(a)).exp()
    caps[(a2,h)]=y
best=None
for (a,b),y0 in caps.items():
    if a<=16 and b<=32:
        y=y0;ok=True
        for _ in range(3):
            y=grow(a,b,32,y) if y is not None else None
        if y is None: continue
        s=(y.ln()*16/a).exp()
        fold=2*(1+s).ln()-(1+s*s).ln()
        print((a,b),'S(16;32^3) <= %.5e'%s,' 2 log(1+S(16)) = %.5f'%(2*(1+s).ln()),' fold bound (S(32)>=0): same; two-level value %.5f'%fold)
# rate e^{-1/6} from (2016)
