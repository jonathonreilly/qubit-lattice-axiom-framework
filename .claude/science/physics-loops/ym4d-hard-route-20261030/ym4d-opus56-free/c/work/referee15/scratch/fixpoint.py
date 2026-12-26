#!/usr/bin/env python3
"""
Best upper bounds on d_i[a], o[a], g[a] which follow from
   d_i[0 at i; 1 elsewhere] <= q/50     (that is eps(n)<=q/50)
and the inequalities of Lemmas 1.2, 1.3, C.1 of text.md, applied in EVERY possible way (fixpoint iteration).
All numbers in log2, floats; comparison with the claims of C.3 and C.4 with tolerance 1e-9 in log2.
"""
import math, itertools, sys
INF=float('inf')
def lg(x): return math.log2(x)
def ladd(a,b):
    if a<b: a,b=b,a
    if a==INF: return INF
    if b==-INF or a-b>200: return a
    return a+math.log2(1+2.0**(b-a))
L06,L054,L22,L01,L008=map(lg,(0.6,0.54,2.2,0.1,0.08))
def run(d,q,M,verbose=False):
    rng=range(M+1)
    boxes=list(itertools.product(rng,repeat=d))
    D=[dict.fromkeys(boxes,INF) for _ in range(d)]
    o=dict.fromkeys(boxes,INF); g=dict.fromkeys(boxes,INF)
    lq=lg(q)
    for i in range(d):
        D[i][tuple(0 if j==i else 1 for j in range(d))]=lq-lg(50)
    def up(a,i,t=1):
        if a[i]+t>M: return None
        return a[:i]+(a[i]+t,)+a[i+1:]
    ups=[{a:up(a,i) for a in boxes} for i in range(d)]
    sweeps=0; changed=True
    order=sorted(boxes,key=sum)
    while changed:
        changed=False; sweeps+=1
        for a in order:
            for i in range(d):
                di=D[i][a]
                if di==INF: continue
                ai=ups[i][a]
                if di<=L01 and ai:                                  # 1.2(c)
                    v=L06+2*di
                    if v<D[i][ai]-1e-13: D[i][ai]=v; changed=True
                for j in range(d):                                  # 1.3
                    if j==i or not ai: continue
                    dj=D[j][ai]; aj=ups[j][a]
                    if dj==INF or not aj: continue
                    v=ladd(1+di,dj)
                    if v<D[i][aj]-1e-13: D[i][aj]=v; changed=True
        if not changed: break
    s1=sweeps; changed=True
    while changed:
        changed=False; sweeps+=1
        for a in order:
            for i in (0,1):
                di=D[i][a]
                if di<=L01:                                         # C.1(b)+1.2(b)
                    v=L054+di
                    if v<o[a]-1e-13: o[a]=v; changed=True
                ai=ups[i][a]
                if ai and o[a]<INF and di<INF and di<5:             # C.1(c)
                    v=2*o[a]+(2.0**di)*1.4426950408889634
                    if v<o[ai]-1e-13: o[ai]=v; changed=True
            if o[a]<=L008 and L22+o[a]<g[a]-1e-13: g[a]=L22+o[a]; changed=True   # C.1(a)
            if g[a]<o[a]-1e-13: o[a]=g[a]; changed=True
            for i in range(2,d):                                    # C.1(d)
                ai=ups[i][a]
                if not ai: continue
                aii=ups[i][ai]
                if not aii or g[ai]==INF or D[i][a]==INF: continue
                v=ladd(lg(3)+g[ai],D[i][a])
                if v<g[aii]-1e-13: g[aii]=v; changed=True
    # ---------- comparison with the claims ----------
    res={}
    def cmp(tag,val,claim,where):
        r=val-claim
        if tag not in res or r>res[tag][0]: res[tag]=(r,where)
    qp=lambda p: (2.0**p)*lq
    tr=list(range(2,d)); nt=len(tr)
    def bx(sw,k,m,t):
        return ((k,m) if not sw else (m,k))+tuple(t)
    for sw in (False,True):
        A,Bd=(1,0) if sw else (0,1)
        for k in range(1,M+1):
            for m in range(k-1,M):
                for i in [Bd]+tr:
                    a=[m+1]*d; a[A]=k; a[i]=m
                    cmp('C3a m=k-1' if m==k-1 else 'C3a m>=k',D[i][tuple(a)],lg(0.02 if m==k-1 else 0.004)+qp(m),(k,m,i,sw))
            for m in range(k,M+1):
                for p in range(m-1,M):
                    for i in tr:
                        t=[p+1]*nt; t[i-2]=p
                        cmp('C3b p=m-1' if p==m-1 else 'C3b p>=m',D[i][bx(sw,k,m,t)],lg(0.02 if p==m-1 else 0.001)+qp(p),(k,m,p,i,sw))
            for m in range(max(1,k-1),M+1):
                for p in range(m+1,M+1):
                    cmp('C3c m=k-1' if m==k-1 else 'C3c m>=k',D[Bd][bx(sw,k,m,[p]*nt)],lg(0.0041 if m>=k else 0.0201)+2*(p-m-1)+qp(m),(k,m,p,sw))
    beyond={}
    for k in range(1,M+1):
        for m in range(1,M+1):
            for p in range(max(k,m),M+1):
                claim=lg(0.01)+2.0**(k+m-1)*lq
                if p<=k+m+1: cmp('C4',o[(k,m)+(p,)*nt],claim,(k,m,p))
                else:
                    r=o[(k,m)+(p,)*nt]-claim
                    beyond.setdefault(p-(k+m+1),[]).append((r,(k,m,p)))
    return res,beyond,sweeps
if __name__=='__main__':
    ok=True
    for d,M in ((3,9),(4,7)):
        for q in (0.5,0.4,0.25,0.1,1e-2,1e-4,1e-8):
            res,beyond,sw=run(d,q,M)
            print("d=%d q=%g M=%d sweeps=%d"%(d,q,M,sw))
            for t in sorted(res):
                r,w=res[t]
                flag='' if r<=1e-9 else '   <<<<<<<< CLAIM NOT REACHED'
                if flag: ok=False
                print("    %-10s best bound/claim <= 2^%.4f = %.4g at %s%s"%(t,r,2.0**min(r,1000),w,flag))
            s="    beyond the range (p=k+m+1+j): "
            for j in sorted(beyond):
                m=max(beyond[j]); s+=" j=%d: %.3g"%(j,2.0**min(m[0],300))
            print(s)
    print("ALL CLAIMS REACHED:",ok)
