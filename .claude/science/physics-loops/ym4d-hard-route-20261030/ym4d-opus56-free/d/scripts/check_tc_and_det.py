# Plain-Python checks (no numpy): doubling constants; Hessian at the SU(2) twist eater; determinant identity.
import itertools, math
def K(D,x):
    Q=x; tot=0
    for k in range(1,D+1):
        tot+=2**(D-k+1)*(math.exp(Q)-1)**2
        Q=2*Q+2*(math.exp(Q)-1)**2
    return tot/x**2
for D,x in [(2,1/50),(2,1/100),(3,1/200),(3,1/1000),(4,1/1000),(4,1/500)]:
    print('doubling D=%d x=%.4f K=%.4f K*x=%.4f'%(D,x,K(D,x),K(D,x)*x))
def qm(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0)
def Ad(q):
    qc=(q[0],-q[1],-q[2],-q[3]); R=[[0]*3 for _ in range(3)]
    for c in range(3):
        e=[0,0,0,0]; e[c+1]=1
        v=qm(qm(q,e),qc)
        for r in range(3): R[r][c]=v[r+1]
    return R
def logdet(A):
    n=len(A); A=[row[:] for row in A]; s=0.0
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(A[r][i]))
        if abs(A[p][i])<1e-11: return None
        A[i],A[p]=A[p],A[i]; piv=A[i][i]; s+=math.log(abs(piv))
        Ai=A[i]
        for r in range(i+1,n):
            f=A[r][i]/piv
            if f!=0.0:
                Ar=A[r]
                for c in range(i,n): Ar[c]-=f*Ai[c]
    return s
def matT(A): return [list(r) for r in zip(*A)]
def mul(A,B):
    Bt=matT(B); 
    Bs=[[(j,x) for j,x in enumerate(col) if x!=0] for col in Bt]
    return [[sum(row[j]*x for j,x in col) for col in Bs] for row in A]
def build(n,M3,M4,h3,h4):
    L=(n,n,M3,M4); S=list(itertools.product(*[range(l) for l in L])); ix={s:i for i,s in enumerate(S)}
    N=len(S); one=(1,0,0,0); qi=(0,1,0,0); qj=(0,0,1,0)
    hol=[qi,qj,(h3,0,0,0),(h4,0,0,0)]
    d=[]
    for mu in range(4):
        T=[[0.0]*(3*N) for _ in range(3*N)]
        for s in S:
            t=list(s); t[mu]=(t[mu]+1)%L[mu]; t=tuple(t)
            R=Ad(hol[mu] if s[mu]==L[mu]-1 else one)
            for a in range(3):
                for b in range(3): T[3*ix[s]+a][3*ix[t]+b]+=R[a][b]
        for i in range(3*N): T[i][i]-=1.0
        d.append(T)
    return N,d
def formula(n,M3,M4):
    tot=0
    for (e1,e2) in [(0,1),(1,0),(1,1)]:
        for a in range(n):
            for b in range(n):
                k1=(2*math.pi*a+math.pi*e1)/n; k2=(2*math.pi*b+math.pi*e2)/n
                for c in range(M4):
                    m=4*math.sin(k1/2)**2+4*math.sin(k2/2)**2+4*math.sin(math.pi*c/M4)**2
                    w=math.acosh(1+m/2); tot+=M3*w+2*math.log(1-math.exp(-M3*w))
    return tot
for (n,M3,M4) in [(1,1,1),(1,2,3),(2,1,1),(2,2,1)]:
    for h3,h4 in [(1,1),(-1,1)]:
        N,d=build(n,M3,M4,h3,h4); m=3*N
        # curl d1 on 1-forms as rows for each plane, gauge-fixing row d0^T
        rows=[]
        for mu in range(4):
            for nu in range(mu+1,4):
                for i in range(m):
                    r=[0.0]*(4*m)
                    for j in range(m):
                        r[nu*m+j]+=d[mu][i][j]; r[mu*m+j]-=d[nu][i][j]
                    rows.append(r)
        d1t=matT(rows); H=mul(d1t,rows)
        d0=[row for mu in range(4) for row in d[mu]]
        D0=mul(matT(d0),d0); G=mul(d0,matT(d0))
        # exactness d1 d0 = 0
        ex=max(abs(x) for row in mul(rows,d0) for x in row)
        full=[[H[i][j]+G[i][j] for j in range(4*m)] for i in range(4*m)]
        lf=logdet(full); l0=logdet(D0)
        print((n,M3,M4),'h=',(h3,h4),'|d1 d0|=%.1e'%ex,'logdet(H+dd*)-4 logdet D0 = %.2e'%(lf-4*l0),'logdet D0-formula = %.2e'%(l0-formula(n,M3,M4)))
