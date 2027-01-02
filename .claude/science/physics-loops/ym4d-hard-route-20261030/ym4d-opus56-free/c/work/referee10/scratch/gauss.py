# d=4 massive Gaussian field on tori: Z(n)=Tr T_i^{n_i}, T_i>=0 in all directions, any couplings. d_i(n)=sum_modes log((1+x)/(1-x)), x=exp(-n_i w).
# checks the numbers of Theorem 1 (steps 1-5) and of Lemma C.2 (a),(b) for d=4 with d_2,d_3,d_0,d_1 in long boxes
from math import cos,pi,acosh,exp,log1p,log
import random
random.seed(3)
def d(i,n,K,m2):
    o=[j for j in range(4) if j!=i]; tot=0.
    c=[[2*K[j]*(1-cos(2*pi*a/n[j])) for a in range(n[j])] for j in o]
    for A in c[0]:
        for B in c[1]:
            s=m2+A+B
            for C in c[2]:
                x=exp(-n[i]*acosh(1+(s+C)/(2*K[i])))
                tot+=log1p(x)-log1p(-x)
    return tot
def eps(n,K,m2): return max(d(i,[n[j] if j==i else 2*n[j] for j in range(4)],K,m2) for i in range(4))
for n,rat in [((1,1,1,1),(1,1,1,1)),((1,2,1,1),(1,3,.5,.2)),((2,1,1,2),(4,1,.3,2)),((3,2,1,1),(9,4,1,1)),((4,4,1,1),(16,16,1,1.5))]:
    lo,hi=1e-6,1e6                       # hopping scale s: eps increases with s at fixed m2=1
    for _ in range(80):
        m=(lo*hi)**.5
        if eps(n,[m*r for r in rat],1.)<=.01: lo=m
        else: hi=m
    K=[lo*r for r in rat]; e=eps(n,K,1.); q=50*e
    D=lambda i,ex: d(i,[n[j]*2**ex[j] for j in range(4)],K,1.)
    e2=eps([2*a for a in n],K,1.); w=0; cnt=0
    def c(v,b):
        global w,cnt
        w=max(w,v/b); cnt+=1
        if v>b: print("VIOLATION",v,b)
    c(e2,50*e*e)
    for i in range(4):
        for j in range(4):
            if j==i: continue
            ex=[0 if a==i else (2 if a==j else 1) for a in range(4)]; c(D(i,ex),2.006*e)
            for l in range(4):
                if l in(i,j): continue
                ex2=list(ex); ex2[l]=2; c(D(i,ex2),4.04*e)
        ex=[0 if a==i else 2 for a in range(4)]; c(D(i,ex),8.2*e)
    for a in (1,2):
        for b in (1,2):
            for p in range(0,3):
                et=.081*q**(2**p)
                c(D(2,(a,b,p,p+1)),et); c(D(3,(a,b,p+1,p)),et); c(D(2,(a,b,p,p+2)),2.03*et); c(D(3,(a,b,p+2,p)),2.03*et)
                c(D(2,(a,b,p+1,p+1)),.6*et*et); c(D(3,(a,b,p+1,p+1)),.6*et*et)
    for x in (1,2):
        for p in range(1,5):
            c(D(0,(1,x,p,p)),.025*4**(p-1)*q*q); c(D(1,(x,1,p,p)),.025*4**(p-1)*q*q)
    print("n=",n,"eps=%.5f eps(2n)=%.3g bound %.3g; %d inequalities, largest value/claim %.3f"%(e,e2,50*e*e,cnt,w))
