# two directions only (d=3 at positive temperature, spatial loops): closure of the rules, claim o[k,m] <= .01 q^(2^(k+m-1)), m=k included
import math
INF=float('inf')
def run(q,P=9):
    lq=math.log(q); D={}
    for a in range(P+1):
        for b in range(P+1): D[0,a,b]=D[1,a,b]=INF
    for p in range(P):
        D[0,p,p+1]=D[1,p+1,p]=lq*2**p-math.log(50)
    lae=lambda x,y: (max(x,y)+math.log1p(math.exp(min(x,y)-max(x,y)))) if x<INF and y<INF else INF
    ch=True
    while ch:
        ch=False
        for a in range(P+1):
            for b in range(P+1):
                for i in (0,1):
                    best=D[i,a,b]; A=[a,b]
                    if A[i]>=1:
                        B=A[:]; B[i]-=1; x=D[i,B[0],B[1]]
                        if x<=math.log(.1): best=min(best,math.log(.6)+2*x)
                    j=1-i
                    if A[j]>=1 and A[i]+1<=P:
                        B=A[:]; B[j]-=1; x=D[i,B[0],B[1]]; B[i]+=1; y=D[j,B[0],B[1]]
                        best=min(best,lae(math.log(2)+x,y))
                    if best<D[i,a,b]-1e-13*abs(best): D[i,a,b]=best; ch=True
    O={(a,b):math.log(.5) for a in range(P+1) for b in range(P+1)}; ch=True
    while ch:
        ch=False
        for (a,b),o in list(O.items()):
            n=o
            for i in (0,1):
                if D[i,a,b]<=math.log(.1): n=min(n,math.log(.54)+D[i,a,b])
            if a>=1 and D[0,a-1,b]<INF: n=min(n,2*O[a-1,b]+math.exp(D[0,a-1,b]))
            if b>=1 and D[1,a,b-1]<INF: n=min(n,2*O[a,b-1]+math.exp(D[1,a,b-1]))
            if n<o-1e-13*abs(o): O[a,b]=n; ch=True
    w=max((O[k,m]-math.log(.01)-lq*2**(k+m-1),k,m) for k in range(1,P) for m in range(1,P) if k+m<=9 and abs(k-m)<=3)
    # what the text's step (i) needs: d_1[k,m'] <= .1 for m'>=max(1,k-1)
    dmax=max(math.exp(D[1,k,m]) for k in range(1,P) for m in range(max(1,k-1),P))
    return math.exp(w[0]),w[1:],dmax
for q in (.5,.3,.1,1e-3): print("q=%g worst o/claim=%.4g at (k,m)=%s ; max d_1[k,m'] over m'>=max(1,k-1): %.4g"%((q,)+run(q)))
