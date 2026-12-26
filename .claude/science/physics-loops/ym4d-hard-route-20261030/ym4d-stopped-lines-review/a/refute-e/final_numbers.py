import math
from fractions import Fraction as F
from fold import thr,a0,r
C=.72
print('thresholds with 0.72 D^3 e^{-4 a D}: eps=1/100:',thr(4*a0,C,3),' eps=1/1000:',thr(4*a0,C,3,.001),' a0=1.15e-4:',thr(4*1.15e-4,C,3))
for b in (.8245,.824,.82,.8165,.81,.80,.79,.75,.70):
    a1=math.log(r(.8245)/r(b)); D=thr(4*(a0+a1),C,3); f=lambda D:C*D**3*math.exp(-4*(a0+a1)*D)
    print(b,D,'bound at D: %.5f, at D-2: %.5f'%(f(D),f(D-2)))
from blockcmp import read,price
R=read('blocks_6_24.out')[('complementary',0)]
for x in (.05,.1,.2033):
    P,U=price(x,6); print('x',x,'ratio lengths<=6: %.7f'%(sum(a*x**t for t,(a,b) in R.items())/P))
from price import forest
# largest beta with the same witnesses x,c,rho (a0=0)
lo,hi=.8245,.83
for _ in range(40):
    m=(lo+hi)/2
    Y,low,rh,h,ws,wu=forest(F(m).limit_denominator(10**12),F(2033,10000),F(564,100000),F(687,1000))
    if rh<F(2033,10000)*low and F(2,3)*(1+F(m).limit_denominator(10**12)**2/24)<=F(687,1000): lo=m
    else: hi=m
print('largest beta for the same x,c,rho with a0=0: %.6f'%lo)
