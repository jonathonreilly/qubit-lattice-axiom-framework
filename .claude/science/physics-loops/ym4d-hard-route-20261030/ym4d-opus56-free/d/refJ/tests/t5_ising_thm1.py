# Theorem 1 (D=2) on the exactly solvable 2D Ising torus (row transfer matrix positive): check (b),(c), Lemma 1.3
from math import *
def F(n,m,K):  # Kaufman; n = circumference, m = length
    # Z = (2 sinh 2K)^{nm/2}/2 * sum of four products
    c=cosh(2*K)/tanh(2*K) if K>0 else None
    def g(l):
        if l==0: return 2*K+log(tanh(K))
        x=c-cos(pi*l/n); return acosh(max(1.0,x))
    def prod(ls,kind):
        s=0.0; sign=1
        for l in ls:
            y=m*g(l)/2
            if kind=='c': s+=abs(y)+log1p(exp(-2*abs(y)))
            else:
                if y<0: sign=-sign
                if y==0: return (-inf,1)
                s+=abs(y)+log1p(-exp(-2*abs(y)))
        return (s,sign)
    odd=[2*r+1 for r in range(n)]; ev=[2*r for r in range(n)]
    parts=[prod(odd,'c'),prod(odd,'s'),prod(ev,'c'),prod(ev,'s')]
    M=max(p[0] for p in parts)
    tot=sum(p[1]*exp(p[0]-M) for p in parts)
    return n*m/2*log(2*sinh(2*K))-log(2)+M+log(tot)
# brute check
def brute(n,m,K):
    import itertools
    Z=0
    for s in itertools.product((1,-1),repeat=n*m):
        e=0
        for i in range(n):
            for j in range(m):
                e+=s[i+n*j]*(s[(i+1)%n+n*j]+s[i+n*((j+1)%m)])
        Z+=exp(K*e)
    return log(Z)
for (n,m) in ((2,2),(3,2),(3,3),(4,3)): print(n,m,F(n,m,.3),brute(n,m,.3))
K2=13.0
for K in (0.2,0.3,0.35):
    # free energy per site
    f=F(256,256,K)/256**2
    for a in ((4,4),(6,6),(8,8),(12,12),(6,12),(16,16),(24,24)):
        Phi=4*F(a[0],a[1],K)-F(2*a[0],2*a[1],K)
        if Phi<=1/50:
            th=K2*Phi
            worst=0; neg=0
            for b1 in range(a[0],2*a[0]+1):
                for b2 in range(a[1],2*a[1]+1):
                    E=F(b1,b2,K)-f*b1*b2
                    neg=min(neg,E); worst=max(worst,E/((4/3)/K2*th))
            # c: s_i
            P=4*F(2*a[0],2*a[1],K)-F(4*a[0],4*a[1],K)
            print("K",K,"a",a,"Phi",Phi,"theta",th,"min E",neg,"max E/bound",worst,"Phi(2a)/Phi^2",P/Phi**2)
            break
