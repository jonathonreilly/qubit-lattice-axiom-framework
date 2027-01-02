# GUIDE test of the elementary steps (1)-(3) of Corollary 2T' on a 2-dimensional analogue: Z(a,b) = Tr T_b^a, 2D Ising model on the a x b torus (Z symmetric, T >= 0).
# 2D version: D(n) = 2 p_0 + p_1 = 4 log Z(n,n) - log Z(2n,2n); step 1: g(n;w) <= 3 D(n) for w in {2n,4n}; step 2: g(2n;w) >= D(2n)/8 for one w in {2n,4n}
# (F((m)) <= g(m;m)+g(m;2m), D(m) <= 4F((m))); step 3: n log(l1/l2) <= 3 D(n) + log(8/D(2n)).
from math import log, exp, sinh, cosh, tanh, acosh, pi, cos, log1p, expm1, inf
def lc(x): x=abs(x); return x+log1p(exp(-2*x))
def ls_(x): x=abs(x); return -inf if x==0 else x+log(-expm1(-2*x))
def gam(l,N,K):
    if l==0: return 2*K+log(tanh(K))
    return acosh(cosh(2*K)**2/sinh(2*K)-cos(pi*l/N))
def lz(M,N,K):
    o=[gam(2*r+1,N,K) for r in range(N)]; e=[gam(2*r,N,K) for r in range(N)]
    pre=M*N/2*log(2*sinh(2*K))-log(2)
    t=[sum(lc(M*v/2) for v in o),sum(ls_(M*v/2) for v in o),sum(lc(M*v/2) for v in e)]; s=sum(ls_(M*v/2) for v in e); sg=1 if e[0]>0 else -1
    m=max(t); return pre+m+log(sum(exp(x-m) for x in t)+(sg*exp(s-m) if s>-inf else 0))
def levels(N,K):
    o=sum(gam(2*r+1,N,K) for r in range(N))/2; e=sum(gam(2*r,N,K) for r in range(N))/2   # gam(0) keeps its sign: lowest odd-sector level
    base=N/2*log(2*sinh(2*K)); return base+o, base+e                                       # log l1 , log l2
def gg(t,N,K): return max(lz(t,N,K)-t*levels(N,K)[0],0.0)
ok=True
for K in (0.2,0.35,0.42,0.4406868,0.46):
    print("K",K,"Z(6,10)-Z(10,6) = %.0e"%(lz(6,10,K)-lz(10,6,K)))
    for t,b,h in ((4,8,16),(4,6,10),(6,12,24),(8,9,40)):
        l=(b-t)*gg(t,h,K); r=(h-t)*gg(t,b,K); ok&=l<=r+1e-7; print("   Fact",(t,b,h),"%.5f <= %.5f"%(l,r))
    for n in (4,6,10):
        D=4*lz(n,n,K)-lz(2*n,2*n,K); D2=4*lz(2*n,2*n,K)-lz(4*n,4*n,K)
        g2,w=max((gg(2*n,w,K),w) for w in (2*n,4*n)); a,b=levels(w,K); gap=a-b
        c1=gg(n,w,K)<=3*D+1e-7; c2=g2>=D2/8-1e-7; bound=3*D+log(8/D2) if D2>1e-9 else inf; c3=n*gap<=bound+1e-7
        ok&=c1 and c2 and c3; print("   n %2d D(n) %.4f D(2n) %.4f"%(n,D,D2),"steps",c1,c2,c3," n*gap %.4f <= %.4f"%(n*gap,bound))
print("ALL OK" if ok else "VIOLATION")
