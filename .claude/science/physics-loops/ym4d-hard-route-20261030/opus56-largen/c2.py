from fractions import Fraction as Q
from math import factorial,log
def parts(n,mx,rows):
    if n==0: yield ();return
    if rows==0: return
    for k in range(min(n,mx),0,-1):
        for p in parts(n-k,k,rows-1): yield (k,)+p
def f(l):
    n=sum(l);c=[sum(1 for x in l if x>j) for j in range(l[0])] if l else []
    h=1
    for i,x in enumerate(l):
        for j in range(x): h*=x-j+c[j]-i-1
    return factorial(n)//h
K=26
for N in (2,4,8,12):
    u=[sum(f(p)**2 for p in parts(k,k,N)) for k in range(K+1)]
    assert all(u[k]==factorial(k) for k in range(min(N,K)+1))
    print("N=%d"%N," ".join("a=%s: %.5f (limit %.5f)"%(a,float(sum(a**k*Q(u[k],factorial(k)) for k in range(K+1))),1/(1-float(a))) for a in (Q(1,100),Q(1,2),Q(3,4))))
print("a at which -log(1-a) = 1/100: %.6f"%(1-2.718281828459045**-.01))
import math
r=math.exp(.01/8)-1;print("4D: Phi2<=1/100 forces r<=%.7f, gap*D>=%.4f"%(r,-math.log(r)))
