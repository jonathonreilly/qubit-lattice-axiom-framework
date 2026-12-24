# recursion of C.3 run with equality everywhere (logs), text's constants kept unrounded; claim G_j <= (1/4)(65Q)^{4^{j-1}}, o<=(1/8)(...)
from math import log,exp
def la(*x):
    m=max(x); return m+log(sum(exp(y-m) for y in x))
bad=0;cnt=0;worst=-1e9
for i in range(1,2001):
    q=.5*i/2000; lq=log(q)
    for kap in range(1,7):
        lQ=2**kap*lq
        if log(65)+lQ>=0: continue
        G=log(2.8*.54*.025*4)+lQ                       # start
        for j in range(0,7):
            k=kap+j;p=kap+1+2*j
            d=.025*4**(p-k)*exp(2**k*lq); lo=4*(G-log(2))+3*d   # o after both longitudinal doublings
            assert lo<=log(.25)
            g=log(2.8)+lo
            for pp in (p,p+1):
                e=log(.081)+2**(pp-1)*lq
                g=la(log(4)+g,log(2)+e); g=la(log(4)+g,log(2*2.03)+e)
            G=g; claim=-log(4)+4**j*(log(65)+lQ); cnt+=1; worst=max(worst,G-claim)
            if G>claim: bad+=1
print("C.3 recursion: %d steps, %d failures, worst log(G/claim) %.4f"%(cnt,bad,worst))
def variant(q,kap,c,J=9):      # boxes (k,k;2k+c,2k+c), only Lemma C.2 as stated
    lq=log(q); d0=.025*4**(kap+c)*exp(2**kap*lq)
    if d0>.1: return None
    G=log(2.8*.54*d0)
    for j in range(J):
        k=kap+j;p=2*k+c; d=.025*4**(p-k)*exp(2**k*lq); lo=4*(G-log(2))+3*d
        if lo>log(.25) or p-1<k: return None
        g=log(2.8)+lo
        for pp in (p,p+1):
            e=log(.081)+2**(pp-1)*lq; g=la(log(4)+g,log(2)+e); g=la(log(4)+g,log(2*2.03)+e)
        G=g
    return -(G-log(2))/4**(kap+J)
for q in (.5,.3,.1,.01,1e-4):
    t=max((2**k*log(1/q)-4.2)/4**(k+1) for k in range(1,9))
    v=max((variant(q,k,c) or -1,k,c) for k in range(1,7) for c in range(0,5))
    print("q=%g: text %.4f ; boxes (k,k;2k+c,2k+c): %.4f (kappa=%d,c=%d) ; c=0: %.4f"%(q,t,v[0],v[1],v[2],max(variant(q,k,0) or -1 for k in range(1,7))))
