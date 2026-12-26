#!/usr/bin/env python3
"""Test 6: B.3 (ii)-(iv).  Build the Whitney squares of D=(0,s)^2, the partition of unity theta_q (supp in 9/8 q),
 chi_q (=1 on 9/8 q, supp in 5/4 q), phi_{q,m,+-}, and compute on EVERY edge of E_Q
   k_e = h_e - s^{-1} sum_{q: j_q>=8} [phi+ phi+ - phi- phi-](x,y),
 for f = profiles of B.4 (theta_beta with random beta, f_iota, psi_iota).
 Report: max |k_e| s d_e^2 (d_e>=1), max |k_e| s for small d_e, k_e on edges with an end on dQ,
   s*sum k_e^2, sum |k_e| d_e/(1+log s), sum_q a_q^2(1+log j_q)/log s   (all must stay bounded as s grows)."""
import math, random, sys, time
pi=math.pi
def sm(x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    a=math.exp(-1/x); b=math.exp(-1/(1-x)); return a/(a+b)
def eta(t):
    if t<=0.4: return 0.5*sm((t-0.2)/0.2)
    if t<=0.6: return 0.5
    return 1-0.5*sm(((1-t)-0.2)/0.2)
def psih(t):
    if t<=0.4: return 0.0
    if t<=0.6: return sm((t-0.4)/0.2)
    if t<=0.8: return 1.0
    return 1-sm((t-0.8)/0.1)
def whitney(s):
    out=[]; j=s
    done=set()
    # dyadic squares, maximal with dist(q,dD)>=sqrt2 j ; go down to side 1/8
    def rec(a,b,j):
        dist=min(a,b,s-a-j,s-b-j)
        if dist>=math.sqrt(2)*j: out.append((a,b,j)); return
        if j<=0.125: return
        h=j/2
        for x in (a,a+h):
            for y in (b,b+h): rec(x,y,h)
    rec(0.0,0.0,float(s)); return out
def plate(t,inner,outer):  # smooth 1 for |t|<=inner, 0 for |t|>=outer
    t=abs(t); return 1-sm((t-inner)/(outer-inner))
def lam(j):
    j=int(j); tot=0.0
    for p1 in range(1,j+1):
        for p2 in range(-j,j+1): tot+=max(p1,abs(p2))**-3*math.sin(2*pi*p1/(16*j))
    return j*tot
def run(s,kind,rng):
    sq=whitney(s); used=[q for q in sq if q[2]>=8]
    # spatial hash
    grid={}
    for q in sq:
        a,b,j=q; lo=lambda x: int(math.floor((x-j/16)/8)); hi=lambda x:int(math.floor((x+j+j/16)/8))
        for u in range(lo(a),hi(a)+1):
            for v in range(lo(b),hi(b)+1): grid.setdefault((u,v),[]).append(q)
    bump=lambda q,x,y: plate((x-q[0]-q[2]/2)/q[2],0.5,0.5625)*plate((y-q[1]-q[2]/2)/q[2],0.5,0.5625)
    chi=lambda q,x,y: plate((x-q[0]-q[2]/2)/q[2],0.5625,0.625)*plate((y-q[1]-q[2]/2)/q[2],0.5625,0.625)
    if kind=="theta":
        be={(p,q):rng.uniform(-1,1) for p in (0,1) for q in (0,1)}
        f1=lambda z0,z1: sum(be[(p,q)]*(E[z0] if p else 1-E[z0])*(E[z1] if q else 1-E[z1]) for p in (0,1) for q in (0,1))
    elif kind=="fiota":  # iota = side z1=0, tau=z0
        f1=lambda z0,z1: min(E[z0],1-E[z0])*(1-E[z1])
    else:
        f1=lambda z0,z1: P[z0]*(1-E[z1])
    E=[eta(i/s) for i in range(s+1)]; P=[psih(i/s) for i in range(s+1)]
    dd=1e-5
    dE=[(eta(min(1,i/s+dd))-eta(max(0,i/s-dd)))/(min(1,i/s+dd)-max(0,i/s-dd)) for i in range(s+1)]
    dP=[(psih(min(1,i/s+dd))-psih(max(0,i/s-dd)))/(min(1,i/s+dd)-max(0,i/s-dd)) for i in range(s+1)]
    def grad(z0,z1):
        if kind=="theta":
            g0=(be[(1,0)]-be[(0,0)])*(1-E[z1])+(be[(1,1)]-be[(0,1)])*E[z1]
            g1=(be[(0,1)]-be[(0,0)])*(1-E[z0])+(be[(1,1)]-be[(1,0)])*E[z0]
            return g0*dE[z0],g1*dE[z1]
        if kind=="fiota":
            return (dE[z0] if E[z0]<0.5 else (-dE[z0] if E[z0]>0.5 else 0.0))*(1-E[z1]), -min(E[z0],1-E[z0])*dE[z1]
        return dP[z0]*(1-E[z1]), -P[z0]*dE[z1]
    F=[[f1(a,b) for b in range(s+1)] for a in range(s+1)]
    # per lattice point: dict q -> (chi, theta*g0, theta*g1), only used squares
    val=[[None]*(s+1) for _ in range(s+1)]
    for a in range(1,s):
        for b in range(1,s):
            qs=grid.get((a//8,b//8),())
            tot=0.0; loc=[]
            for q in qs:
                w=bump(q,a,b); tot+=w
                if q[2]>=8:
                    c=chi(q,a,b)
                    loc.append((q,c,w))
            # chi may be non-zero where the bump is zero: need squares whose 5/4 enlargement contains the point
            val[a][b]=(tot,loc)
    # squares by 5/4 enlargement
    grid2={}
    for q in used:
        a,b,j=q
        for u in range(int(math.floor((a-j/8)/8)),int(math.floor((a+j+j/8)/8))+1):
            for v in range(int(math.floor((b-j/8)/8)),int(math.floor((b+j+j/8)/8))+1): grid2.setdefault((u,v),[]).append(q)
    def data(a,b):
        if a in (0,s) or b in (0,s): return {}
        tot=val[a][b][0]; g=grad(a,b); d={}
        for q in grid2.get((a//8,b//8),()):
            c=chi(q,a,b)
            if c: 
                th=bump(q,a,b)/tot; d[q]=(c,th*g[0],th*g[1])
        return d
    D=[[data(a,b) for b in range(s+1)] for a in range(s+1)]
    m1=m2=0.0; s2=0.0; s1=0.0; mb=0.0; ne=0; mxfar=0.0
    prof={}
    for a in range(s+1):
        for b in range(s+1):
            for m,(a2,b2) in ((0,(a+1,b)),(1,(a,b+1))):
                if a2>s or b2>s: continue
                bx=(a in (0,s) or b in (0,s)); by=(a2 in (0,s) or b2 in (0,s))
                if bx and by: continue
                h=F[a2][b2]-F[a][b]; tot=0.0
                dx,dy=D[a][b],D[a2][b2]
                for q in dx:
                    if q in dy:
                        u,v=dx[q],dy[q]; p1,p2=0.5*(u[0]+u[1+m]),0.5*(v[0]+v[1+m]); q1,q2=0.5*(u[0]-u[1+m]),0.5*(v[0]-v[1+m])
                        tot+=p1*p2-q1*q2
                k=h-tot/s; zc=((a+a2)/2,(b+b2)/2); d=min(zc[0],zc[1],s-zc[0],s-zc[1])
                if bx or by: mb=max(mb,abs(k)); continue
                ne+=1; s2+=k*k; s1+=abs(k)*d
                m2=max(m2,abs(k)*s)
                m1=max(m1,abs(k)*s*d*d)
                key=int(math.log2(d)); prof[key]=max(prof.get(key,0),abs(k)*s)
    lams={}
    L=math.log(s); aq=0.0; cnt={}
    for q in used:
        j=q[2]; 
        if j not in lams: lams[j]=lam(j)
        A=L*j/(lams[j]*s); aq+=A*A*(1+math.log(j)); cnt[int(j)]=cnt.get(int(j),0)+1
    return dict(k_boundary=mb,ksup=m2,kd2=m1,s_k2=s*s2,kd=s1/(1+L),aq=aq/L,cnt=cnt,prof=prof)
rng=random.Random(2); t0=time.time()
for kind in ("theta","fiota","psi"):
    for s in (64,128,256,512):
        r=run(s,kind,rng)
        print("%-6s s=%4d  k on edges touching dQ: %.1e | max|k|s=%.3f  max|k|s d^2=%8.1f | s*sum k^2=%.3f  sum|k|d/(1+log s)=%.3f | sum a_q^2(1+log j)/log s=%.3f  squares %s  %.0fs"
              %(kind,s,r['k_boundary'],r['ksup'],r['kd2'],r['s_k2'],r['kd'],r['aq'],r['cnt'],time.time()-t0))
        print("        max |k_e| s in dyadic shells d in [2^i,2^(i+1)):", {k:float("%.2e"%v) for k,v in sorted(r['prof'].items())}); sys.stdout.flush()
