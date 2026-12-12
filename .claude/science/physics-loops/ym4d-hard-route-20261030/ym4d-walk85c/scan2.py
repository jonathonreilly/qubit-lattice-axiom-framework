"""D-b at the full on-file depths (29,24,24): interval certificate that P(T=1) > cmax on [2040/9889, x_hi],
and the window where P(T=0) < cmax. Exact rationals (Python; not kernel)."""
from fractions import Fraction as F
import math, price_floor as pf
from scan import cmax
den=10**6
def P(x,T):
    r=pf.price(x,F(T)); return None if r is None else r[0]
a=F(2040,9889); grid=[]; worst=None
while True:
    p=P(a,1)
    if p is None: print('2U>=1 at T=1 from x<=',float(a)); break
    k=math.floor(a*den)+1
    if not cmax(F(k,den))<p: print('FAIL',float(a)); break
    step=1<<14
    while step:
        if cmax(F(k+step,den))<p: k+=step
        else: step//=2
    m=p-cmax(a)
    if worst is None or m<worst[0]: worst=(m,a)
    grid.append((a,F(k,den))); a=F(k,den)
print('intervals',len(grid),'min pointwise margin',float(worst[0]),'at',float(worst[1]))
open('grid.txt','w').write('\n'.join(f'{u.numerator}/{u.denominator} {v.numerator}/{v.denominator}' for u,v in grid)+'\n')
# T=0 window on a 1e-5 lattice
win=[k for k in range(20629,21600) if (P(F(k,10**5),0) is not None and P(F(k,10**5),0)<cmax(F(k,10**5)))]
print('T=0 window',win[0],win[-1],'max slack',max((float(cmax(F(k,10**5))-P(F(k,10**5),0)),k) for k in win))
# slope in T at window points
for k in (21030,21050,21100,21200):
    x=F(k,10**5); print(k,'P0 %.6f P1 %.6f cmax %.6f Tmax %.3f'%(float(P(x,0)),float(P(x,1)),float(cmax(x)),float((cmax(x)-P(x,0))/(P(x,1)-P(x,0)))))
