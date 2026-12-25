# two-vacuum form: e^(-p) = (zB + Y)/(zA + X)^2, 1 <= zB <= zA (states of the confining vacuum), Y = X^2 e^(-5.5327)
# X = z_gamma(A) exp(-8 x^4 Delta/sigma^2), log z_gamma(A) >= (5.5327+32.18/15)/2.  Largest X compatible with a given p -> lower bound on Delta.
import math
P=5.5327; LZ=(P+32.18/15)/2
def Xmax(p):
    best=0
    X=0.0
    # for given X the largest e^-p over zA>=1 (zB=zA) is attained at zA=max(1,X-2Y)
    f=lambda X:(lambda Y:(lambda z:(z+Y)/(z+X)**2)(max(1.0,X-2*Y)))(X*X*math.exp(-P))
    lo,hi=0.0,1e6
    # f decreases in X on the range of interest
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)>=math.exp(-p): lo=mid
        else: hi=mid
    return lo
def bound(p,x): return (LZ-math.log(Xmax(p)))/(8*x**4)
if __name__=='__main__':
    print('log z_gamma(A) >= %.4f'%LZ)
    for name,p,dp,x in (('r=4 x=1.43',1.96,.26,1.43),('r=4 x=1.2',4.33,.28,1.2),('r=4 x=1.6',.97,.24,1.6),('r=4 x=1.8',.41,.21,1.8),('p=1/46 x=2',1/46,0,2.0),('p=.3 x=2',.3,0,2.0)):
        print(name,'p=%.2f(%.2f)'%(p,dp),'Delta/sigma^2 >= %.4f (central) %.4f (p + 2 errors)'%(bound(p,x),bound(p+2*dp,x)))
