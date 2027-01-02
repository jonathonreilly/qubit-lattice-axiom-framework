# saturation of ||T_group||^2/(1+log N) and ||U||_op for one group (m,s)=(1,+), smoother profile
import math,cmath,time,random
def bump(s): return math.exp(-1.0/s) if s>0 else 0.0
def step(s):
    a=bump(s);b=bump(1-s); return a/(a+b)
def dstep(s,h=1e-6): return (step(s+h)-step(s-h))/(2*h)
def prof(s,a,b): return 1-step((abs(s)-a)/(b-a))
def dprof(s,a,b): return -(1 if s>0 else -1)*dstep((abs(s)-a)/(b-a))/(b-a)
A1,B1=1.3,1.7
def g(z1,z2): return dprof(z1,A1,B1)*prof(z2,A1,B1)
def chi(z1,z2): return prof(z1,B1,1.99)*prof(z2,B1,1.99)*(1-prof(z1,1.01,A1)*prof(z2,1.01,A1))
def phi(z1,z2): return 0.5*(chi(z1,z2)+g(z1,z2))
prev=None
for N in (4,8,16,32):
    t=time.time()
    D=[(a,b) for a in range(-2*N,2*N+1) for b in range(-2*N,2*N+1) if N<=max(abs(a),abs(b))<=2*N]
    Ds=set(D); ph={x:phi(x[0]/N,x[1]/N) for x in D}
    K=2*math.pi/(16*N); M=16*N
    EX=[cmath.exp(2j*math.pi*k/M) for k in range(M)]
    rng=range(-2*N,2*N+1)
    def ft(tab):
        rows={}
        for (a,b),v in tab.items():
            if v!=0: rows.setdefault(a,[]).append((b,v))
        half={a:[sum(v*EX[(q*b)%M] for b,v in l) for q in rng] for a,l in rows.items()}
        out=[]
        for q1 in rng:
            ex=[(half[a],EX[(q1*a)%M]) for a in half]
            acc=[0j]*(4*N+1)
            for row,e in ex:
                acc=[z+e*w for z,w in zip(acc,row)]
            out.append(acc)
        return out
    FT={}
    for j in (1,2):
        t1={};t2={};t3={};t4={}
        for x in D:
            y=(x[0]+(j==1),x[1]+(j==2))
            if y not in Ds: continue
            t1[x]=ph[y]*ph[y];t2[x]=ph[x]*ph[x];t3[x]=ph[y]*ph[x]
        FT[j]=[ft(tt) for tt in (t1,t2,t3)]
    ps=[(a,b) for a in range(1,N+1) for b in range(-N,N+1)]
    # Gram matrix <u_p,u_q>; u_p(x,x+e_j)=a_p e^{ikx}(phi(y)e^{ik_j}-phi(x))
    G=[];s=0.0
    keep=(N<=8)
    for p in ps:
        ap=max(p[0],abs(p[1]))**-1.5; e1=EX[p[0]%M];e2=EX[p[1]%M]
        row=[]
        for q in ps:
            aq=max(q[0],abs(q[1]))**-1.5
            d1=p[0]-q[0]+2*N; d2=p[1]-q[1]+2*N
            f1=EX[(-q[0])%M];f2=EX[(-q[1])%M]
            F=FT[1];G2=FT[2]
            v=F[0][d1][d2]*e1*f1+F[1][d1][d2]-F[2][d1][d2]*(e1+f1)+G2[0][d1][d2]*e2*f2+G2[1][d1][d2]-G2[2][d1][d2]*(e2+f2)
            v*=ap*aq; s+=v.real**2+v.imag**2
            if keep: row.append(v*math.sqrt(max(p[0],abs(p[1]))*max(q[0],abs(q[1]))))
        if keep: G.append(row)
    msg=""
    if keep:   # ||U||^2 = largest eigenvalue of U*U (power iteration)
        v=[random.random()+0j for _ in ps]
        for _ in range(60):
            w=[sum(z.conjugate()*x for z,x in zip(r,v)) for r in G]
            nn=math.sqrt(sum(abs(z)**2 for z in w)); v=[z/nn for z in w]
        msg=" ||U||^2=%.2f"%nn
    print("N=%d |T_g|^2=%.1f ratio to 1+logN: %.1f increment per log2: %s%s  (%.0fs)"%(N,s,s/(1+math.log(N)),"-" if prev is None else "%.1f"%((s-prev)/math.log(2)),msg,time.time()-t))
    prev=s
