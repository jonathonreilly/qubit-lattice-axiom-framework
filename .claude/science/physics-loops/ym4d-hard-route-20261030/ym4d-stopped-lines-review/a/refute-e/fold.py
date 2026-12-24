"""Threshold for |Phi(D)|<=1/100 from (1416): |Phi| <= 128 P D^3 [e^{-a0} r(beta)/r(beta0)]^{4D}, D even >=26, P<0.00562."""
import math
def I(n,x,K=60): return sum((x/2)**(2*k+n)/(math.factorial(k)*math.factorial(k+n)) for k in range(K))
r=lambda b:I(2,b)/I(1,b)
b0=.8245;P=.00562;a0=1/20000
def thr(rate,C,pw,eps=.01):
    f=lambda D:math.log(C/eps)+pw*math.log(D)-rate*D
    D=26
    lo=max(26,int(pw/rate)+1)   # beyond the maximum of D^pw e^{-rate D}
    if f(26)<=0 and f(lo)<=0: return 26
    hi=lo
    while f(hi)>0: hi*=2
    a,b=lo,hi
    while b-a>1:
        m=(a+b)//2
        if f(m)<=0: b=m
        else: a=m
    return b+(b%2)
print('128P =',128*P)
print('beta0=.8245, a0=1/20000: 4 faces per slab, D^3 prefactor: D>=',thr(4*a0,128*P,3))
print('   same with the crude prefactor 128 P D^4: D>=',thr(4*a0,128*P,4))
print('   one face per slab and 128 P D^4: D>=',thr(a0,128*P,4))
amax=1.1599e-4
print('   with a0=1.15e-4 (still satisfies (1415)): D>=',thr(4*1.15e-4,128*P,3))
for b in (.8245,.8244,.824,.823,.822,.82,.8165,.816,.81,.8,.79,.78,.75,.7,.6,.5,.4,.3,.2,.1):
    a1=math.log(r(b0)/r(b)); print('  beta=%.4f  r=%.6f  a0+a1=%.6f  D>=%d'%(b,r(b),a0+a1,thr(4*(a0+a1),128*P,3)))
# other results of the record, same argument
x=.20065024; b85=x**14
print('85c at .81600949: only the margin b=x^14=%.3e per retained link'%b85)
