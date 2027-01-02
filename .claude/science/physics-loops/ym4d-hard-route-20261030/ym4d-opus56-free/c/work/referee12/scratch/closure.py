# Mechanical closure: derive upper bounds for d_i[a] and o[a], g[a] ONLY from the rules
#  R0: d_i[a]<=eps_p if a_i=p, a_j=p+1 (j!=i);  eps_{p}: 50 eps_p <= q^(2^p)
#  R1 (1.2c): d_i[a+e_i] <= 0.6 d_i[a]^2 if d_i[a]<=1/10
#  R2 (1.3) : d_i[a+e_j] <= 2 d_i[a] + d_j[a+e_i]
#  o rules C.1 (a)-(d), 1.2(b)
# and compare with every claimed bound of C.2,C.3,C.4,C.6(b),(c dyadic).
import sys, math, itertools
INF=float('inf')
def lae(x,y):
    if x==INF or y==INF: return INF
    if x<y: x,y=y,x
    if y==-INF: return x
    return x+math.log1p(math.exp(y-x))
def run(d,P,q,eps_rule):
    L=math.log
    lq=L(q)
    leps=[(2**p)*lq-L(50) for p in range(P+2)]
    if eps_rule=='recursive':   # do not use Theorem 1, only eps(n) itself -> closure must derive the rest
        pass
    rng=range(P+1)
    A=list(itertools.product(rng,repeat=d))
    D=[{a:INF for a in A} for _ in range(d)]
    for i in range(d):
        for p in range(P):
            if eps_rule=='recursive' and p>0: break
            a=[p+1]*d; a[i]=p
            D[i][tuple(a)]=leps[p]
    changed=True; it=0
    l06=L(0.6); l01=L(0.1)+1e-12
    while changed:
        changed=False; it+=1
        for a in A:
            for i in range(d):
                x=D[i][a]
                if x==INF: continue
                if a[i]<P and x<=l01:
                    b=a[:i]+(a[i]+1,)+a[i+1:]
                    y=l06+2*x
                    if y<D[i][b]-1e-13*abs(y): D[i][b]=y; changed=True
                for j in range(d):
                    if j==i or a[j]>=P or a[i]>=P: continue
                    ai=a[:i]+(a[i]+1,)+a[i+1:]
                    z=D[j][ai]
                    if z==INF: continue
                    y=lae(L(2)+x,z)
                    b=a[:j]+(a[j]+1,)+a[j+1:]
                    if y<D[i][b]-1e-13*abs(y): D[i][b]=y; changed=True
    return D,leps,lq,it,A
def g_from_o(lo):   # log g from log o
    o=math.exp(lo) if lo>-700 else 0.0
    if o>=0.5: return INF
    if o<1e-9: return math.log(2)+lo+math.log1p(1e-8)
    return math.log(-math.log1p(-2*o))
def o_from_g(lg):
    g=math.exp(lg) if lg>-700 else 0.0
    if lg==INF: return math.log(0.5)
    if g<1e-9: return lg-math.log(2)
    return math.log(-math.expm1(-g)/2)
def oddpart(D,d,P,A):
    O={a:math.log(0.5) for a in A}
    l01=math.log(0.1)+1e-12
    for a in A:
        for i in (0,1):
            if D[i][a]<=l01: O[a]=min(O[a],math.log(0.54)+D[i][a])
    ch=True; it=0
    while ch:
        ch=False; it+=1
        for a in A:
            x=O[a]
            for i in (0,1):
                if a[i]<P and D[i][a]<INF and D[i][a]<700:
                    b=a[:i]+(a[i]+1,)+a[i+1:]
                    y=2*x+math.exp(D[i][a])
                    if y<O[b]-1e-13*abs(y): O[b]=y; ch=True
            for i in range(2,d):
                if a[i]+1<=P and a[i]>=1:
                    lo=a[:i]+(a[i]-1,)+a[i+1:]
                    if D[i][lo]==INF: continue
                    gg=lae(math.log(3)+g_from_o(x),D[i][lo])
                    b=a[:i]+(a[i]+1,)+a[i+1:]
                    y=o_from_g(gg)
                    if y<O[b]-1e-13*abs(y): O[b]=y; ch=True
    return O
def check(d,P,q,rule):
    D,leps,lq,it,A=run(d,P,q,rule)
    L=math.log; bad=0; n=0; worst={}
    def cmpb(name,val,bound,info):
        nonlocal bad,n
        n+=1
        s=val-bound
        if name not in worst or s>worst[name][0]: worst[name]=(s,info)
        if s>1e-9: bad+=1
    Q=lambda p:(2**p)*lq
    # eps(2^p n)
    for p in range(P):
        for i in range(d):
            a=[p+1]*d; a[i]=p
            cmpb('Thm1',D[i][tuple(a)],leps[p],(p,i))
    def box(k,m,ps): return (k,m)+tuple(ps)
    for sw in (0,1):   # directions 0,1 exchanged
        s=lambda a:(a[1],a[0])+a[2:] if sw else a
        idx=lambda i:(1-i if (sw and i<2) else i)
        for k in range(1,P+1):
            for m in range(k-1,P):
                for i in range(1,d):
                    a=[m+1]*d; a[0]=k; a[i]=m
                    cmpb('C3a',D[idx(i)][s(tuple(a))],L(0.02 if m==k-1 else 0.004)+Q(m),(k,m,i))
            for m in range(k,P+1):
                for p in range(m-1,P):
                    if d==4: L2=[(2,(k,m,p,p+1)),(3,(k,m,p+1,p))]
                    else: L2=[(2,(k,m,p))]
                    for i,a in L2: cmpb('C3b',D[i][s(a)],L(0.02 if p==m-1 else 0.001)+Q(p),(k,m,p))
            for m in range(max(1,k-1),P):
                for p in range(m+1,P+1):
                    a=(k,m)+(p,)*(d-2)
                    c=0.0041 if m>=k else 0.0201
                    cmpb('C3c',D[idx(1)][s(a)],L(c)+(p-m-1)*L(4)+Q(m),(k,m,p))
    O=oddpart(D,d,P,A)
    for k in range(1,P):
        for m in range(1,P-k):
            a=(k,m)+(k+m+1,)*(d-2)
            cmpb('C4',O[a],L(0.01)+(2**(k+m-1))*lq,(k,m))
    # C6 (b1),(b2),(b3): sum 4*0.54*d_i(N^-)
    c216=L(2.16)
    def step(a,i):  # doubling direction i of box a -> cost with N^- = a - e_i
        b=a[:i]+(a[i]-1,)+a[i+1:]
        return c216+D[i][b]
    for k in range(1,P):
        a=(k,)*d; tot=-INF
        for i in range(d):
            tot=lae(tot,step(a,i)); a=a[:i]+(a[i]+1,)+a[i+1:]
        cmpb('C6b1',tot,L(0.7)+Q(k-1),(k,))
        for m in range(k,P):
            a=(k,)+(m,)*(d-1); tot=-INF
            for i in range(1,d):
                tot=lae(tot,step(a,i)); a=a[:i]+(a[i]+1,)+a[i+1:]
            cmpb('C6b2',tot,L(0.4)+Q(m-1),(k,m))
            tot=-INF; a=(k,m)+(m,)*(d-2)
            for p in range(m,P):
                for i in range(2,d):
                    tot=lae(tot,step(a,i)); a=a[:i]+(a[i]+1,)+a[i+1:]
                cmpb('C6b3',tot,L(0.3)+Q(m-1),(k,m,p+1))
    # C6 (c) dyadic
    for a in A:
        for i in range(d):
            K=a[i]
            if all(a[j]>=K+1 for j in range(d) if j!=i):
                s_=sum(a[j]-K-1 for j in range(d) if j!=i)
                b=s_*L(2.06)+leps[K]
                if b<=L(0.1): cmpb('C6cdy',D[i][a],b,(i,a))
    print('d=%d P=%d q=%g rule=%s iter=%d checks=%d violations=%d'%(d,P,q,rule,it,n,bad))
    for k_,v in worst.items(): print('   %-6s max(log val - log bound)=%.4f at %s'%(k_,v[0],v[1]))
d=int(sys.argv[1]); P=int(sys.argv[2]); q=float(sys.argv[3]); rule=sys.argv[4]
check(d,P,q,rule)
