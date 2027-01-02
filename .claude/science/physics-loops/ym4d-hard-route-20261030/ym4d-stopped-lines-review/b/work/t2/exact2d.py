import math
def I(n,x):
    t=(x/2)**n/math.factorial(n); s=t; k=1
    while True:
        t*=(x/2)**2/(k*(k+n)); s+=t; k+=1
        if t<1e-18*s: return s
def r(n,b): return I(n+1,b)/I(1,b)
for P in (2,3):
    for b in (1.0,2.0,4.0,8.0):
        A=P*P
        num=sum((-1)**n*r(n,b)**A for n in range(60)); den=sum(r(n,b)**A for n in range(60))
        ns=sum((-1)**n*(n+1)**2*r(n,b)**A for n in range(60)); ds=sum((n+1)**2*r(n,b)**A for n in range(60))
        print("P=%d beta=%.1f torus logR=%.5f slab logR=%.5f"%(P,b,math.log(num/den),math.log(ns/ds)))
