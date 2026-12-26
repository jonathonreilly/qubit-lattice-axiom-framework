# Legendre coefficients of w=exp(beta((1+c)/2)^p) on S^2: all >=0 (W2) for integer p, negative ones for non-integer p
import math
def gauleg(n):
    xs,ws=[],[]
    for i in range(1,n+1):
        x=math.cos(math.pi*(i-.25)/(n+.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-16: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs,ws
# substitution c=2u^2-1 removes the endpoint singularity (1+c)^p=(2u^2)^p
X,W=gauleg(200)
def coef(F,l):
    s=0
    for x,w in zip(X,W):
        u=(x+1)/2; c=2*u*u-1
        p0,p1=1.0,c
        if l==0: P=1.0
        else:
            for k in range(2,l+1): p0,p1=p1,((2*k-1)*c*p1-(k-1)*p0)/k
            P=p1
        s+=w/2*4*u*F(c)*P/2
    return s
for p in (4,5,20,4.5,20.5):
    for beta in (0.5,2.0,8.0):
        cs=[coef(lambda c:math.exp(beta*((1+c)/2)**p),l) for l in range(0,41)]
        neg=[(l,"%.2e"%v) for l,v in enumerate(cs) if v<-1e-14]
        print("p=%-5s beta=%.1f min coefficient %.2e  negative ones: %s"%(p,beta,min(cs),neg[:3]))
