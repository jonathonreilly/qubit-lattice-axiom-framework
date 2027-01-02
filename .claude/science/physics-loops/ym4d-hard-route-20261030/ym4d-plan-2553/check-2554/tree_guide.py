# GUIDE (floating point, pure Python) for the unchecked argument U1 of check.md.
# One column = reversible walk on a k-regular graph of large girth, jump rate 1 per edge, labels f = independent fair signs.
# In the limit of large girth: two-point function of the mark f(x1_0)-f(x2_0) is K(t) = 2 p_t(o,o) (exponentially small, gap k-2 sqrt(k-1));
# shell prediction from both ends at distance T:  q(T) = 2 E sum_v P(x_0=v | x_-T, x_T)^2.
# Criterion fixed before the run: q(T) sqrt(T) should level off (polynomial decay) while K decays exponentially;
# the written lower bound 8/(9 (k+1)(12 k T+1)) must lie below q(T). Normalisation of the conditional law is tested.
import math, sys
def radial(k,T,N):
    lam=2.0*k; mean=lam*T; M=int(mean+12*math.sqrt(mean)+40)
    v=[0.0]*N; v[0]=1.0; out=[0.0]*N
    for m in range(M+1):
        w=math.exp(-mean+m*math.log(mean)-math.lgamma(m+1))
        if w>0:
            for d in range(N): out[d]+=w*v[d]
        n=[0.0]*N
        for d in range(N):
            x=v[d]
            if x==0.0: continue
            up=k if d==0 else k-1; dn=0 if d==0 else 1
            if d+1<N: n[d+1]+=x*up/lam
            if d: n[d-1]+=x*dn/lam
            n[d]+=x*(1-(up+dn)/lam)
        v=n
    return out
def run(k,T):
    N=int((k-2)*2*T+12*math.sqrt(2*k*T)+30)
    uT=radial(k,T,N); u2=radial(k,2*T,N); L=math.log
    lS=[0.0]+[L(k)+(d-1)*L(k-1) for d in range(1,N)]
    lp=[L(x)-s if x>0 else -1e300 for x,s in zip(uT,lS)]; lp2=[L(x)-s if x>0 else -1e300 for x,s in zip(u2,lS)]
    q=norm=0.0
    for D in range(N):
        if u2[D]<1e-12: continue
        tot=col=0.0
        for h in range(60):
            part=0.0
            for s in range(D+1):
                if s+h>=N or D-s+h>=N: continue
                lw=lp[s+h]+lp[D-s+h]-lp2[D]
                if lw<-600: continue
                if h==0: lm=0.0
                elif D==0: lm=L(k)+(h-1)*L(k-1)
                elif s in (0,D): lm=h*L(k-1)
                else: lm=L(k-2)+(h-1)*L(k-1)
                x=math.exp(lm+lw); part+=x; col+=math.exp(lm+2*lw)
            tot+=part
            if h>2 and part<1e-13: break
        norm+=u2[D]*tot; q+=2*u2[D]*col
    K=2*math.exp(lp2[0]); low=8/(9*(k+1)*(12*k*T+1))
    print(f'k={k} T={T:5.1f} normalisation {norm:.8f}  q(T)={q:.5f}  q*sqrt(T)={q*math.sqrt(T):.4f}  written lower bound {low:.1e}  K(2T)={K:.2e}  exp(-2T gap)={math.exp(-(k-2*math.sqrt(k-1))*2*T):.2e}',flush=True)
    if q<low or abs(norm-1)>1e-6: print('FAIL'); sys.exit(1)
for k,Ts in ((3,(1,2,4,8,16,32)),(6,(0.5,1,2,4,8))):
    for T in Ts: run(k,float(T))
