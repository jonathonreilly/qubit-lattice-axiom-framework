# Exact check of the structure of the proof "Large beta_T alone is not the obstacle" in a solvable analogue:
# group Z_2, d=3, directions 0,1,2; planes (0,1): a, (1,2): B arbitrary, (0,2): 0.  Links U_2 form closed chains along direction 1.
# Integrating the links U_0 and U_2 leaves the holonomies P(x0,y2)=+-1 of U_1 along direction 1:
#   Z(n0,n1,n2) = c0(a)^V c0(B)^V  E_P prod (1+ta^n1 P(x0,y2)P(x0+1,y2)) (1+tB^n1 P(x0,y2)P(x0,y2+1)),  c0=cosh, t=tanh  (Haar mean)
# compared with a brute force sum over all links on the smallest boxes, and with  V log c0(B) + n2 log Z_2D  up to 2 n0 n2 e, e=tB^n1.
import itertools
from math import *
def brute(n0,n1,n2,a,B):
    S=[(x,y,z) for x in range(n0) for y in range(n1) for z in range(n2)]; n=(n0,n1,n2)
    idx={}; 
    for s in S:
        for m in range(3): idx[(s,m)]=len(idx)
    def nb(s,m): t=list(s); t[m]=(t[m]+1)%n[m]; return tuple(t)
    P=[]
    for s in S:
        P.append((a,[idx[(s,0)],idx[(nb(s,0),1)],idx[(nb(s,1),0)],idx[(s,1)]])); P.append((B,[idx[(s,1)],idx[(nb(s,1),2)],idx[(nb(s,2),1)],idx[(s,2)]]))
    N=len(idx); tot=0.0
    for c in range(1<<N):
        e=0.0
        for b,l in P:
            q=0
            for k in l: q^=(c>>k)&1
            e+= b if q==0 else -b
        tot+=exp(e)
    return tot/2**N
def Zred(n0,n1,n2,a,B):
    ta,tB=tanh(a)**n1,tanh(B)**n1; tot=0.0; N=n0*n2
    for c in range(1<<N):
        w=1.0
        for x in range(n0):
            for z in range(n2):
                p=(c>>(x*n2+z))&1; q=(c>>(((x+1)%n0)*n2+z))&1; r=(c>>(x*n2+(z+1)%n2))&1
                w*=(1+(ta if p==q else -ta))*(1+(tB if p==r else -tB))
        tot+=w
    return log(tot/2**N)+n0*n1*n2*(log(cosh(a))+log(cosh(B)))
for box in ((1,2,2),(2,2,1),(1,1,3),(2,1,2),(1,3,1)):
    print("brute force against reduced formula",box,"%.1e"%abs(log(brute(*box,0.7,1.3))-Zred(*box,0.7,1.3)))
def Z2D(n0,n1,a): return n0*n1*log(cosh(a))+log(1+tanh(a)**(n0*n1))
bad=0;cnt=0
for a in (0.3,0.6):
    for B in (0.5,1.0,2.0):
        for n0 in (1,2,4):
            for n1 in (4,8,16,32,64,128,256):
                for n2 in (1,2):
                    e=tanh(B)**n1
                    if e<=0.5:
                        cnt+=1; d=abs(Zred(n0,n1,n2,a,B)-n0*n1*n2*log(cosh(B))-n2*Z2D(n0,n1,a)); bad+= d>2*n0*n2*e+1e-9
print("bound 2 n0 n2 e(n1): %d cases, violations %d"%(cnt,bad))
a,B=0.6,2.0
for k in range(0,4):
    n=(1*2**k,16*2**k,1); m=lambda i:tuple(n[j] if j==i else 2*n[j] for j in range(3)); full=tuple(2*x for x in n)
    if full[0]*full[2]<=16:
        print("box",n,"three numbers of the test:",["%.2e"%(2*Zred(*m(i),a,B)-Zred(*full,a,B)) for i in range(3)])
