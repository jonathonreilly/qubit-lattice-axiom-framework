# Version 8 of Proposition C.4:  o[k,m;p,p] <= 0.01 q^(2^(k+m-1))  for all k,m>=1, max(k,m)<=p<=k+m+1.
# (A) replay of the written proof: path of Step 2, conditions of C.3 (c) at every step, size of delta_j, induction.
# (B) independent: best bounds derivable from the RULES only (1.2, 1.3, C.1), all in logs, compared with the claim.
# usage: python3 -I check_area_v4.py [control]
import sys
from math import log,exp,floor,ceil
from functools import lru_cache
control=len(sys.argv)>1
L100=log(100.0); bad=0; cnt=0
def lq(q,p): return (2.0**p)*log(q)          # log q_p
def start(k,m,p):                             # m>=k
    if p>=3: return (k,p-1-k) if p>=2*k else ((p-1)//2,-(-(p-1)//2))
    return (1,1)
print("(A) replay of the written proof")
Q=(0.5,0.45,0.3,0.1,0.02,1e-3); worst=-1e9
for q in Q:
    for k in range(1,41):
        for m in range(k,41):
            for p in range(max(k,m),k+m+1):
                if p==1:
                    cnt+=1
                    if not 0.54*0.6/2500<=0.01: bad+=1
                    continue
                a,b=start(k,m,p)
                if p>=3:
                    if not (a>=1 and b>=1 and a+b+1==p and a<=k and b<=m): bad+=1; print("start",k,m,p,a,b)
                else:
                    if not 0.54*0.004<=0.01: bad+=1
                steps=0
                while (a,b)!=(k,m):
                    # rule: smaller exponent first (direction 1 if equal) until direction 0 has exponent k, then direction 1
                    if a<k and a<b: d=0
                    else: d=1
                    j=(a,b)[d]; other=(a,b)[1-d]
                    ok=(j>=max(1,other-1)) and (p>=j+1) and (p-j-1<=j+1)
                    ldelta=log(0.0201)+(p-j-1)*log(4)+lq(q,j)
                    worst=max(worst,ldelta)
                    ok=ok and ldelta<=log(0.1)
                    # claim is preserved: 0.1 + 2*(-L100) <= -L100
                    ok=ok and (0.1-2*L100<=-L100)
                    cnt+=1; steps+=1
                    if not ok: bad+=1; print("step fails",q,(k,m,p),(a,b),d)
                    if d==0: a+=1
                    else: b+=1
                    if a>k or b>m: bad+=1; print("overshoot",k,m,p); break
                if steps!=k+m-(p-1 if p>=3 else 2): bad+=1; print("steps",k,m,p,steps)
print("   checks",cnt,"violations",bad,"largest delta_j = %.4f"%exp(worst))
# (B) rules only
print("(B) closure of the rules")
def closure(q,d,P):
    eps=q/50; le=log(eps)
    if control: le=log(1.6*eps)      # control: weaker input than claimed
    NEG=-1e300
    from itertools import product
    # ld[i][a] = best upper bound for log d_i[a] ; boxes a in {0..P}^d
    import array
    dims=d; S=P+1
    idx=lambda a: sum(a[i]*S**i for i in range(dims))
    N=S**dims
    boxes=sorted(product(range(S),repeat=dims),key=sum)
    ld=[array.array('d',[1e9])*N for _ in range(dims)]
    def ladd(x,y):
        if x<y: x,y=y,x
        return x if y-x<-50 else x+log(1+exp(y-x))
    for a in boxes:
        A=idx(a)
        for i in range(dims):
            best=1e9
            if a[i]==0 and all(a[j]==1 for j in range(dims) if j!=i): best=min(best,le)
            if a[i]>=1:
                b=ld[i][A-S**i]
                if b<=log(0.1): best=min(best,log(0.6)+2*b)
                best=min(best,b)                       # (Cb) for the untwisted trace
            # 1.3: d_i(E_j n) <= 2 d_i(n)+d_j(E_i n), a=E_j n : n=a-e_j ; E_i n = a-e_j+e_i  (needs a[i]<P)
            for j in range(dims):
                if j!=i and a[j]>=1 and a[i]<P:
                    n=A-S**j; e=n+S**i
                    x=ld[i][n]; y=ld[j][e]
                    if x<1e8 and y<1e8: best=min(best,ladd(log(2)+x,y))
            ld[i][A]=min(ld[i][A],best)
    # a second and third sweep, because 1.3 uses boxes of the same total size
    for _ in range(3):
        for a in boxes:
            A=idx(a)
            for i in range(dims):
                best=ld[i][A]
                if a[i]>=1:
                    b=ld[i][A-S**i]
                    if b<=log(0.1): best=min(best,log(0.6)+2*b)
                    best=min(best,b)
                for j in range(dims):
                    if j!=i and a[j]>=1 and a[i]<P:
                        n=A-S**j; e=n+S**i; x=ld[i][n]; y=ld[j][e]
                        if x<1e8 and y<1e8: best=min(best,ladd(log(2)+x,y))
                ld[i][A]=best
    # odd part: lo = log o, lg = log g
    lo=array.array('d',[1e9])*N; lg=array.array('d',[1e9])*N
    for _ in range(3):
        for a in boxes:
            A=idx(a); o=lo[A]; g=lg[A]
            for i in (0,1):
                x=ld[i][A]
                if x<=log(0.1): o=min(o,log(0.54)+x)
                if a[i]>=1:
                    B=A-S**i
                    if lo[B]<1e8 and ld[i][B]<=log(0.1): o=min(o,2*lo[B]+exp(ld[i][B]))
            for i in range(2,dims):
                if a[i]>=2:
                    x=lg[A-S**i]; y=ld[i][A-2*S**i]
                    if x<1e8 and y<1e8: g=min(g,ladd(log(3)+x,y))
            o=min(o,g)
            if o<=log(0.08): g=min(g,log(2.2)+o)
            lo[A]=o; lg[A]=g
    c=v=0; w=-1e9
    for k in range(1,P+1):
        for m in range(1,P+1):
            for p in range(max(k,m),min(P,k+m+1)+1):
                a=(k,m)+(p,)*(dims-2); A=idx(a)
                claim=-L100+(2.0**(k+m-1))*log(q)
                c+=1
                if lo[A]>claim+1e-9*abs(claim):
                    v+=1
                w=max(w,(lo[A]-claim)/2.0**(k+m-1))
    return c,v,w
tc=tv=0
for d,P in ((3,14),(4,8)):
    for q in (0.5,0.4,0.1,0.01):
        c,v,w=closure(q,d,P); tc+=c; tv+=v
        print("   d",d,"q",q,"claims",c,"not derived",v,"max of (log o - claim)/2^(k+m-1): %.3f"%w)
print("total claims",tc,"not derived",tv)
