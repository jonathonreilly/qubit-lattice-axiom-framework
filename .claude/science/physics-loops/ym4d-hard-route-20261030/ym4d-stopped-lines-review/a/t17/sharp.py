# Is the power 2 of the double logarithm in curl-floor.md (version 2) the best possible for local stress tensors?
# Test family: free photons with the stress P(-Box) T, P(0) = 1, degree n. Local, conserved, same charges, no gap.
# At one time t (units 2t = 1) take the P that makes the curl reading y'(t) smallest. Moments as in work/attack2/h2/polypair.py:
#   y'(t)^2/y^2 = sum p_i p_j mom(i+j),   y'(s)^2/y^2 = sum p_i p_j mom(i+j) (t/s)^(2(i+j)).
# Then compare y'(t)/y with (1 + log(1 + log K(t)))^(-2), log K(t) = sup_{s<=t} (s/t)^(1/2) log^+ (y'(s)/y).
from decimal import Decimal as D, getcontext
import math,sys
def run(n,prec):
    getcontext().prec=prec
    mom=[D(1)]
    for k in range(2*n):       # mom(k+1)/mom(k) = (11+2k)(10+2k)(k+2)/(11/2+k)
        mom.append(mom[-1]*D(11+2*k)*D(10+2*k)*D(k+2)/(D(11)/D(2)+D(k)))
    A=[[mom[i+j] for j in range(n+1)] for i in range(n+1)]
    b=[D(0)]*(n+1); b[0]=D(1)
    # scale rows and columns for stability
    d=[D(1)/mom[2*i].sqrt() for i in range(n+1)]
    A=[[A[i][j]*d[i]*d[j] for j in range(n+1)] for i in range(n+1)]; b=[b[i]*d[i] for i in range(n+1)]
    for i in range(n+1):
        for r in range(i+1,n+1):
            f=A[r][i]/A[i][i]
            if f:
                Ai=A[i]; Ar=A[r]
                for c in range(i,n+1): Ar[c]-=f*Ai[c]
                b[r]-=f*b[i]
    x=[D(0)]*(n+1)
    for i in range(n,-1,-1):
        x[i]=(b[i]-sum(A[i][c]*x[c] for c in range(i+1,n+1)))/A[i][i]
    x=[x[i]*d[i] for i in range(n+1)]          # x = G^{-1} e_0
    p=[xi/x[0] for xi in x]                      # P(0)=1
    q=1/x[0]                                     # minimum of y'^2/y^2
    # coefficients of |P|^2 in powers
    c=[D(0)]*(2*n+1)
    for i in range(n+1):
        for j in range(n+1): c[i+j]+=p[i]*p[j]
    def y2(ratio):                              # ratio = t/s >= 1
        r2=D(ratio)**2; tot=D(0); pw=D(1)
        for k in range(2*n+1):
            tot+=c[k]*mom[k]*pw; pw*=r2
        return tot
    assert abs(y2(1)/q-1)<D(10)**(-10)
    logK=0.0; ymin=1e9
    for i in range(0,80):
        ratio=2.0**(i/8.0); v=y2(ratio)
        ly=float(v.ln())/2
        logK=max(logK,ratio**-0.5*max(0.0,ly))
        ymin=min(ymin,ly)
    return float(q.sqrt()),logK,ymin
print("   n   y'(t)/y   log K(t)   a=1+log(1+logK)   (y'/y) a^2   (y'/y)^(-1/2)")
for n,prec in ((1,60),(2,60),(4,80),(8,120),(16,200),(32,320),(64,600),(128,1100)):
    q,lk,ym=run(n,prec); a=1+math.log(1+lk)
    print('%4d   %.5f   %8.2f   %8.3f          %.4f       %.4f'%(n,q,lk,a,q*a*a,q**-0.5)); sys.stdout.flush()
