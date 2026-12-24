# saturation of ||T_g||^2 restricted to modes |p|<=P, for large N (group (1,+))
import math,cmath,time
from testT_prof import prof,dprof,step
A1,B1=1.3,1.7
def g(z1,z2): return dprof(z1,A1,B1)*prof(z2,A1,B1)
def chi(z1,z2): return prof(z1,B1,1.99)*prof(z2,B1,1.99)*(1-prof(z1,1.01,A1)*prof(z2,1.01,A1))
def phi(z1,z2): return 0.5*(chi(z1,z2)+g(z1,z2))
P=16
for N in (16,32,64,128):
    t=time.time()
    ax=[k/N for k in range(-2*N,2*N+1)]
    ph=[[phi(a,b) for b in ax] for a in ax]; n=4*N+1
    M=16*N; EX=[cmath.exp(2j*math.pi*k/M) for k in range(M)]
    rng=range(-2*P,2*P+1)
    def ft(f):   # f(i,j) -> F[q1][q2]
        half=[]
        for i in range(n):
            row=[(j-2*N,f(i,j)) for j in range(n)]; row=[(b,v) for b,v in row if v!=0.0]
            half.append([sum(v*EX[(q*b)%M] for b,v in row) for q in rng] if row else None)
        out=[]
        for q1 in rng:
            acc=[0j]*len(rng)
            for i in range(n):
                if half[i] is None: continue
                e=EX[(q1*(i-2*N))%M]; acc=[z+e*w for z,w in zip(acc,half[i])]
            out.append(acc)
        return out
    inD=lambda i,j: N<=max(abs(i-2*N),abs(j-2*N))<=2*N
    FT={}
    for d in (1,2):
        def yy(i,j): return (i+1,j) if d==1 else (i,j+1)
        def ok(i,j):
            a,b=yy(i,j); return a<n and b<n and inD(i,j) and inD(a,b)
        FT[d]=[ft(lambda i,j:(ph[yy(i,j)[0]][yy(i,j)[1]]**2 if ok(i,j) else 0.0)),
               ft(lambda i,j:(ph[i][j]**2 if ok(i,j) else 0.0)),
               ft(lambda i,j:(ph[yy(i,j)[0]][yy(i,j)[1]]*ph[i][j] if ok(i,j) else 0.0))]
    ps=[(a,b) for a in range(1,P+1) for b in range(-P,P+1)]
    s={4:0.0,8:0.0,16:0.0}
    for p in ps:
        rp=max(p[0],abs(p[1])); ap=rp**-1.5; e1=EX[p[0]%M];e2=EX[p[1]%M]
        for q in ps:
            rq=max(q[0],abs(q[1])); aq=rq**-1.5
            d1=p[0]-q[0]+2*P; d2=p[1]-q[1]+2*P
            f1=EX[(-q[0])%M];f2=EX[(-q[1])%M]
            F=FT[1];G2=FT[2]
            v=F[0][d1][d2]*e1*f1+F[1][d1][d2]-F[2][d1][d2]*(e1+f1)+G2[0][d1][d2]*e2*f2+G2[1][d1][d2]-G2[2][d1][d2]*(e2+f2)
            v2=(v.real**2+v.imag**2)*(ap*aq)**2
            for c in s:
                if rp<=c and rq<=c: s[c]+=v2
    print("N=%d  sum over modes |p|,|q|<=4,8,16 of |<u_p,u_q>|^2 : %.0f %.0f %.0f  (%.0fs)"%(N,s[4],s[8],s[16],time.time()-t))
