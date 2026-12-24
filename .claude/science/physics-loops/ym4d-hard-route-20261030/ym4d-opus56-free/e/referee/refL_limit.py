# fixed point of z = 3 r G_r(-z/r): limit b->infinity of step (iii); and the best r
from math import log,exp,log1p
def G(r,u):
    x=exp(u);q=exp(r*u)
    return (log1p(x)-u*q/(1+q))/(x/(1+x)-q/(1+q))
def fix(r):
    lo,hi=4.0,30.0            # F(z)=3rG(-z/r)-z decreasing
    for _ in range(200):
        m=(lo+hi)/2
        if 3*r*G(r,-m/r)>m: lo=m
        else: hi=m
    return lo
for r in (1.6,1.7,1.74,1.75,1.76,1.8,1.9,2.0): print('r=%.3f fixed point z=%.6f ; fold at aspect 2 with this z: 2*f_2(e^{-z/2})=%.6f'%(r,fix(r),2*(log1p(exp(-fix(r)/2))-log1p(exp(-fix(r)))/2)))
best=min((fix(1.5+i*0.0005),1.5+i*0.0005) for i in range(1000)); print('best constant aspect r=%.4f z=%.6f'%(best[1],best[0]))
print('3rG at z=6.815,r=1.75: %.6f'%(3*1.75*G(1.75,-6.815/1.75)))
