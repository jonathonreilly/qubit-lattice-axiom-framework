# Lemma C.5 (a),(b) for exactly solvable products, in log space (no underflow). Any couplings, any tori (test not required).
import math, random
random.seed(777)
exec(open('product.py').read().split("def eps(th,n)")[0].split("random.seed(12345)")[1])
def lse(v):
    v=[x for x in v if x>-1e299]
    if not v: return -1e300
    m=max(v); return m+math.log(math.fsum(math.exp(x-m) for x in v))
def ll(th,i): return 0.0 if i==0 else (math.log(th.a.r[i-1]) if i-1<len(th.a.r) else -1e300)
wa=(-1e9,None); wb=(-1e9,None); wo=(-1e9,None); na=nb=0; neg=0
for it in range(6000):
    d=random.choice([3,4]); su2=random.random()<0.6
    b=math.exp(random.uniform(math.log(0.02),math.log(60)))
    th=Th(d,b,0,su2); n=len(th.a.r)
    N=tuple(random.randint(1,14) for _ in range(d)); A=N[0]*N[1]; Y=N[2]*(N[3] if d==4 else 1)
    M=math.log(1 if su2 else 2)
    lO=M+lse([A*ll(th,i) for i in range(1,n+1,2)]); lZ=lse([0.0]+[M+A*ll(th,i) for i in range(1,n+1)])
    x=2*math.exp(lO-lZ)        # 1-z^tw/z of one 2d factor
    if x>1e-8: lo=math.log(-math.expm1(Y*math.log1p(-x))/2)
    else: lo=math.log(Y)+lO-lZ
    idx=range(0,n+1) if su2 else range(-n,n+1)
    for R in range(1,N[1]//2+1):
        t=[]
        for i in idx:
            for j in ((i-1,i+1) if su2 else (i+1,)):
                if (0<=j<=n) if su2 else abs(j)<=n: t.append((math.log(0.25) if su2 else 0.0)+N[0]*(N[1]-R)*ll(th,abs(i))+N[0]*R*ll(th,abs(j)))
        lc=lse(t)-lZ; r=lc-(math.log(2 if su2 else 3)+R/N[1]*lo); na+=1   # U(1), z=-1: N=2, prefactor 2 would do, text says 3
        if r>wa[0]: wa=(r,(d,su2,b,N,R))
        for T in range(1,N[0]):
            a=T*R; t=[]
            for i in idx:
                for j in ((i-1,i+1) if su2 else (i+1,)):
                    if (0<=j<=n) if su2 else abs(j)<=n: t.append((math.log(0.5*(j+1)/(i+1)) if su2 else 0.0)+(A-a)*ll(th,abs(i))+a*ll(th,abs(j)))
            lw=lse(t)-lZ; r=lw-(T/N[0]*math.log(8 if su2 else 3)+a/A*lo); nb+=1
            if r>wb[0]: wb=(r,(d,su2,b,N,T,R))
            # intermediate inequality (4 c_R)^{T/n0} resp. (delta^2 c_R)^{T/n0}
            r=lw-(T/N[0])*(lc+(math.log(4) if su2 else 0.0))
            if r>wo[0]: wo=(r,(d,su2,b,N,T,R))
print("C5a cases",na,"worst value/bound",math.exp(wa[0]),wa[1])
print("C5b cases",nb,"worst value/bound",math.exp(wb[0]),wb[1])
print("W<=(delta^2 c_R)^(T/n0): worst",math.exp(wo[0]),wo[1])
