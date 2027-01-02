#!/usr/bin/env python3
# independent brute-force Z, Z^tw for Z2 (d=3,4), compared with z2chain.c (mode "9")
import itertools, math, subprocess, sys, random
def brute(n,b):
    d=len(n); sites=list(itertools.product(*[range(x) for x in n]))
    def st(x,m): y=list(x); y[m]=(y[m]+1)%n[m]; return tuple(y)
    links=[(m,x) for m in range(d) for x in sites]
    # spanning tree gauge
    seen={sites[0]}; fixed=set(); q=[sites[0]]
    while q:
        x=q.pop()
        for m in range(d):
            y=st(x,m)
            if y not in seen: seen.add(y); fixed.add((m,x)); q.append(y)
        for z in sites:
            for m in range(d):
                if st(z,m)==x and z not in seen: seen.add(z); fixed.add((m,z)); q.append(z)
    free=[l for l in links if l not in fixed]; idx={l:i for i,l in enumerate(free)}
    pl=[]
    for m in range(d):
        for v in range(m+1,d):
            for x in sites:
                mask=0
                for l in ((m,x),(v,st(x,m)),(m,st(x,v)),(v,x)):
                    if l in idx: mask^=1<<idx[l]
                tw=(m==0 and v==1 and x[0]==0 and x[1]==0)
                pl.append((mask,b[m][v],tw))
    Z=[];Zt=[]
    for c in range(1<<len(free)):
        e=0.0;et=0.0
        for mask,bb,tw in pl:
            odd=bin(c&mask).count('1')&1
            e-=2*bb*odd; et-=2*bb*((odd^1) if tw else odd)
        Z.append(math.exp(e));Zt.append(math.exp(et))
    N=float(1<<len(free)); return math.fsum(Z)/N, math.fsum(Zt)/N
random.seed(3)
for n in ((1,1,1),(2,1,1),(1,2,3),(2,2,1),(2,1,2),(2,2,2),(1,4,1),(1,1,1,1),(2,1,1,1),(1,2,1,1),(2,2,1,1),(1,2,2,1),(1,1,2,2),(2,1,1,2)):
    d=len(n); b=[[0]*4 for _ in range(4)]
    for m in range(d):
        for v in range(m+1,d): b[m][v]=b[v][m]=round(random.uniform(0.02,1.2),3)
    z,zt=brute(n,b)
    args=['./z2chain','1','1','9',str(d)]+[str(x) for x in (list(n)+[1])[:4]]+[str(b[m][v]) for m in range(4) for v in range(m+1,4)]
    out=subprocess.run(args,capture_output=True,text=True).stdout.strip().splitlines()
    print(n,'brute Z=%.12g O=%.12g'%(z,(z-zt)/2)); 
    for l in out:
        mu,Z,Zt,O=l.split(); print('    mu=%s  rel.err Z %.1e  O %.1e  Ztw %.1e'%(mu,abs(float(Z)-z)/z,abs(float(O)-(z-zt)/2)/((z-zt)/2),abs(float(Zt)-zt)/zt))
