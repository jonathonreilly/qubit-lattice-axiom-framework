# 2D Ising, T > Tc, exact Kaufman partition function on n x n tori; known mass gap m a = |2K + log tanh K|.
# Box number 4 log Z(M) - log Z(2M) at fixed m*M for spacings a = M/n.
import math
def lc(x):  # log(2 cosh x)
    x=abs(x); return x+math.log1p(math.exp(-2*x))
def ls(x):  # log(2 sinh |x|)
    x=abs(x); return x+math.log(-math.expm1(-2*x))
def gam(n,K):
    c=math.cosh(2*K)/math.tanh(2*K)
    g=[]
    for l in range(2*n):
        if l==0: g.append(2*K+math.log(math.tanh(K)))
        else: 
            y=c-math.cos(math.pi*l/n); g.append(math.acosh(max(y,1.0)))
    return g
def logZ(n,K):
    g=gam(n,K)
    a=sum(lc(n*g[2*r+1]/2) for r in range(n))
    b=sum(ls(n*g[2*r+1]/2) for r in range(n))
    c=sum(lc(n*g[2*r]/2) for r in range(n))
    d=sum(ls(n*g[2*r]/2) for r in range(n)); sd = 1 if g[0]>0 else -1
    # Z = 1/2 (2 sinh 2K)^(V/2) [ e^a + e^b + e^c + sign(gamma_0) e^d ]
    m=max(a,b,c,d)
    s=math.exp(a-m)+math.exp(b-m)+math.exp(c-m)+sd*math.exp(d-m)
    return 0.5*n*n*math.log(2*math.sinh(2*K))-math.log(2)+m+math.log(s)
def brute(n,K):
    import itertools
    Z=0
    for s in itertools.product((1,-1),repeat=n*n):
        E=0
        for i in range(n):
            for j in range(n):
                E+=s[i*n+j]*(s[((i+1)%n)*n+j]+s[i*n+(j+1)%n])
        Z+=math.exp(K*E)
    return math.log(Z)
for K in (0.2,0.3,0.6): print("check n=3 K",K,logZ(3,K),brute(3,K)," n=4",logZ(4,K), brute(4,K))
def Kof(ma):
    lo,hi=1e-3,0.5*math.log(1+math.sqrt(2))
    for _ in range(200):
        mid=0.5*(lo+hi)
        if -(2*mid+math.log(math.tanh(mid)))>ma: lo=mid
        else: hi=mid
    return 0.5*(lo+hi)
for x in (0.5,2.0,6.0):
    print("m*M=",x); prev=pd=None
    for n in (8,16,32,64,128,256,512):
        K=Kof(x/n); D=4*logZ(n,K)-logZ(2*n,K)
        if prev is None: print(n,"%.10f"%D)
        else:
            df=D-prev; print(n,"%.10f"%D,"diff %.4e"%df,"" if pd is None else "ratio %.4f"%(pd/df)); pd=df
        prev=D
