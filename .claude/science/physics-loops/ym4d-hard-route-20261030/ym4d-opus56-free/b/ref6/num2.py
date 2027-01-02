# referee 6: thresholds of Theorem N and of its version for a finite central subgroup of order a
from math import log, exp
def bis(f,a,b,n=200):
    fa=f(a)
    for _ in range(n):
        m=(a+b)/2
        if (f(m)>0)==(fa>0): a=m
        else: b=m
    return (a+b)/2
def scheme(a, zmax=None):
    # one axis: E1=1+d, E2<=1+a^2 d^2 if a^2 d<=1, z>=2log(1+d)-log(1+a^2 d^2), a_i(D_i x)<=2 log E2<=2a^2 d^2
    best=0
    for k in range(1,4000):
        zm=k*1e-5
        d0=exp(zm)-1
        if a*a*d0>1: break
        # solve the inequality for d (sharp use): largest d in [0,d0] with 2log(1+d)-log(1+a^2d^2)<=zm
        f=lambda d:2*log(1+d)-log(1+a*a*d*d)-zm
        # f increases near 0; take first root
        dd=0; step=d0/2000
        while dd<d0 and f(dd)<0: dd+=step
        d=min(dd,d0)
        c=2*a*a/((2-(1+a*a)*d)**2) if 2-(1+a*a)*d>0 else 1e9
        # threshold s for this zm
        def ok(s):
            r=[1,((1+c*s)**2-1)/(2*c*s),((1+c*s)**4-1)/(4*c*s),((1+c*s)**8-1)/(8*c*s)]
            if ((1+c*s)**8-1)/c>zm: return False
            return c*(8+16*r[1]**2+32*r[2]**2+64*r[3]**2)*s<1
        lo,hi=1e-9,1
        for _ in range(80):
            m=(lo+hi)/2
            if ok(m): lo=m
            else: hi=m
        best=max(best,lo)
    return best
for a in (1,2,3,4,5):
    s=scheme(a); print("a",a,"contracts from",s,"= 1/",1/s)
# the numbers of 2.6/2.7
print("e^(1/36)-1",exp(1/36)-1,"z/(2-5d)",(1/36)/(2-5*0.02817),"8/1.9252^2",8/1.9252**2)
c=2.16; s=1/300; cs=c*s
print("cs",cs,[((1+cs)**(2**k)-1)/c for k in range(4)],1/36)
r=[((1+.0072)**(2**k)-1)/(2**k*.0072) for k in range(4)]
print("r_k",r,"sum",8+16*r[1]**2+32*r[2]**2+64*r[3]**2,"x2.16",2.16*(8+16*r[1]**2+32*r[2]**2+64*r[3]**2))
