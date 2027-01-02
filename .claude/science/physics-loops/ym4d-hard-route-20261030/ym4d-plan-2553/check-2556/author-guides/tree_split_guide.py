# GUIDE (Monte Carlo + exact inner sums) for U1: which of (A),(B) fails in the large-girth law? k=3, labels averaged out.
# h = shell prediction f_j (the sweep is omitted). For a time window D of length n around one end of the support,
#   V_D(h) = (1/2) E || w_{a b} - w_{a' b} ||^2,  a,a' independent given the window's two outside neighbours.
# W(n) = (2/n) * integral of V over the position of the window (levels below the support length 2T only).
# Fixed before the run: if W(l(n))/W(n) stays bounded below for all levels and T while W(leaf)/W(top) -> 0 as T grows,
# then every split keeps a margin (1-r >= v_{s+1}/v_s) and (8) forces the SUM to grow: (A) is the one that fails.
import math, random, sys, bisect
random.seed(612); K=3; L=math.log
def radial(t,N):
    lam=2.0*K; mean=lam*t; M=int(mean+10*math.sqrt(mean)+30); v=[0.0]*N; v[0]=1.0; out=[0.0]*N
    for m in range(M+1):
        w=math.exp(-mean+m*L(mean)-math.lgamma(m+1))
        if w>1e-300:
            for d in range(N): out[d]+=w*v[d]
        n=[0.0]*N
        for d in range(N):
            x=v[d]
            if x:
                up=K if d==0 else K-1; dn=1 if d else 0
                if d+1<N: n[d+1]+=x*up/lam
                if d: n[d-1]+=x/lam
                n[d]+=x*(1-(up+dn)/lam)
        v=n
    return [L(x)-(0.0 if d==0 else L(K)+(d-1)*L(K-1)) if x>0 else -1e9 for d,x in enumerate(out)]
def walk(x,t):
    x=list(x); s=0.0
    while True:
        s+=random.expovariate(K)
        if s>t: return x
        c=random.randrange(K)
        if x and x[-1]==c: x.pop()
        else: x.append(c)
def cp(x,y):
    i=0
    for a,b in zip(x,y):
        if a!=b: break
        i+=1
    return i
def dist(x,y): i=cp(x,y); return len(x)+len(y)-2*i
def bridge(u,lb,la):              # point at 'time beta from root, alpha from u' given root and u
    D=len(u); items=[]; tot=0.0
    for s in range(D+1):
        for h in range(0,14):
            used=(1 if s>0 else 0)+(1 if s<D else 0)
            mult=1.0 if h==0 else (K-used)*(K-1)**(h-1)
            if mult<=0: continue
            tot+=mult*math.exp(lb[s+h]+la[D-s+h]-base(lb,la,D)); items.append((tot,s,h))
    r=random.random()*tot; i=bisect.bisect_left(items,(r,-1,-1)); _,s,h=items[min(i,len(items)-1)]
    x=list(u[:s])
    ban={x[-1]} if x else set()
    if s<D: ban.add(u[s])
    for _ in range(h):
        c=random.choice([c for c in range(K) if c not in ban]); x.append(c); ban={c}
    return x
def base(lb,la,D): return max(lb[s]+la[D-s] for s in range(D+1))
def inner(A,B,C,pT,p2):           # sum_v w_{ab} w_{a'b}; arms from the centre: a:A, a':B, b:C
    arms=(A,B,C); nz=sum(1 for x in arms if x); den=p2[A+C]+p2[B+C]; tot=0.0
    def add(da,dap,db,used):
        nonlocal tot
        for h in range(0,12):
            m=1.0 if h==0 else (K-used)*(K-1)**(h-1)
            if m<=0: break
            e=pT[da+h]+pT[dap+h]+2*pT[db+h]-den
            if e<-60 and h>2: break
            tot+=m*math.exp(e)
    add(A,B,C,nz)
    for i in range(1,A+1): add(A-i,B+i,C+i,2 if i<A else 1)
    for i in range(1,B+1): add(A+i,B-i,C+i,2 if i<B else 1)
    for i in range(1,C+1): add(A+i,B+i,C-i,2 if i<C else 1)
    return tot
def lcell(n): return (n+1)//2+math.isqrt(n-1)+1
def run(T,cell,ns,npos,nsamp):
    N=int(2*T+12*math.sqrt(6*T)+60); pT=radial(T,N); p2=radial(2*T,N)
    H=0.0
    for _ in range(400):
        x=walk([],2*T); d=len(x); H+=inner(0,0,d,pT,p2)/400
    lv=[]; n=int(2*T/cell*0.8)
    while n>64: lv.append(n); n=lcell(n)
    lv.append(n); W=[]
    for n in lv:
        t=n*cell; acc=0.0
        for i in range(npos):
            al=t*(i+0.5)/npos; be=t-al; la=radial(al,N); lb=radial(be,N); s=0.0
            for _ in range(nsamp):
                a=walk([],be); u=walk(a,al); b=walk([],2*T-be); a2=bridge(u,lb,la)
                dab,dcb,dac=dist(a,b),dist(a2,b),dist(a,a2)
                A=(dab+dac-dcb)//2; B=dac-A; C=dab-A
                s+=inner(0,0,dab,pT,p2)+inner(0,0,dcb,pT,p2)-2*inner(A,B,C,pT,p2)
            acc+=s/nsamp/2
        W.append(2*acc/npos)
    marg=[W[i+1]*lcell(lv[i])/(W[i]*lv[i]) for i in range(len(W)-1)]
    geo=sum(L(2*lcell(x)/x) for x in lv[:-1]); low=(L(W[0]/W[-1])-geo)/2
    print(f'T={T} cell={cell}: H={H:.4f} lengths {lv}\n   W/H = {[round(x/H,4) for x in W]}\n   v(s+1)/v(s) at the time splits = {[round(x,3) for x in marg]}   lower bound (8) gives for sum -log(1-r): {low:.3f}',flush=True)
for T in (8,16,32): run(float(T),0.05,None,4,150)
