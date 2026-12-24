# Remark 1 of 2.3: labels (colour, th1, th2, th4) with th1 in pi(2Z+e1), th2 in pi(2Z+e2), th4 in (2pi/c')Z, c'=c (twice) or 2c (once)
# at size n the labels with |th|<=pi n occur; th=+-pi n are the same momentum at n
from math import *
from fractions import Fraction as F
def g(x): return 2*(log1p(x)-log1p(-x))
def omega(k1,k2,k4): return 2*asinh(sqrt(sin(k1/2)**2+sin(k2/2)**2+sin(k4/2)**2))
def labs(e,n):  # odd/even integers j with |j|<=n, j = e mod 2 (th=pi j)
    return [j for j in range(-n,n+1) if (j-e)%2==0]
def labs4(cc,n): # integers j, th4=2 pi j/cc, |th4|<=pi n  <=> |j|<= cc n/2
    m=(cc*n)//2
    return [j for j in range(-m,m+1)]
def terms(c,n,new_only=False,double=True):
    M=c*n; tot=0.0; cnt=0; mx=0
    for (e1,e2) in ((0,1),(1,0),(1,1)):
        for j1 in labs(e1,n):
            for j2 in labs(e2,n):
                for cc,mult in ((c,2),(2*c,1)):
                    for j4 in labs4(cc,n):
                        if new_only:
                            # new at n: some |th|>pi(n-1)
                            isnew = abs(j1)>n-1 or abs(j2)>n-1 or 2*abs(j4)>cc*(n-1)
                            if not isnew: continue
                        w=omega(pi*j1/n,pi*j2/n,2*pi*j4/cc/n)
                        t=mult*g(exp(-M*w))
                        if not double:
                            # boundary labels +-: count half for each boundary component
                            for (a,b) in ((abs(j1),n),(abs(j2),n),(2*abs(j4),cc*n)):
                                if a==b: t/=2
                        tot+=t; cnt+=1; mx=max(mx,t)
    return tot,cnt,mx
for c,nb in ((4,2),(3,3)):
    a=terms(c,nb,False,False); b=terms(c,nb,False,True)
    s=0.0
    print("c",c,"nb",nb,"Phi_G at nb",a[0],"with doubling",b[0])
    for n in range(nb+1,nb+16):
        t=terms(c,n,True,True); s+=t[0]
        if n<nb+6: print("   n'",n,"new labels",t[1],"sum",t[0],"max term",t[2])
    print("   sum of new labels up to",nb+15,":",s," total bound",b[0]+s)
