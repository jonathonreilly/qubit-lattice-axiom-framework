# Exact rational test of (9),(10),(13),(14),(15),(16),(17),(21),(5) on Gaussian rows with N coordinates.
# Everything is computed from the full covariance of the ring by Schur complements (Fractions).
from fractions import Fraction as Fr
import random, sys
def mm(A,B): 
    Bt=list(zip(*B)); return [[sum(a*b for a,b in zip(r,c) if a and b) for c in Bt] for r in A]
def tr(A): return [list(r) for r in zip(*A)]
def inv(A):
    n=len(A); M=[list(map(Fr,A[i]))+[Fr(int(i==j)) for j in range(n)] for i in range(n)]
    for i in range(n):
        p=next(k for k in range(i,n) if M[k][i]!=0); M[i],M[p]=M[p],M[i]; d=M[i][i]; M[i]=[x/d for x in M[i]]
        for k in range(n):
            if k!=i and M[k][i]!=0:
                q=M[k][i]; M[k]=[x-q*y for x,y in zip(M[k],M[i])]
    return [r[n:] for r in M]
def dot(a,b): return sum((x*y for x,y in zip(a,b)),Fr(0))
def quad(a,M,b): return sum((a[i]*M[i][k]*b[k] for i in range(len(a)) for k in range(len(b)) if a[i] and b[k]),Fr(0))
class Ring:
    def __init__(s,Lam,C,twoL):
        s.N=len(Lam); s.T=twoL; n=s.N*twoL; J=[[Fr(0)]*n for _ in range(n)]
        for k in range(twoL):
            for a in range(s.N):
                for b in range(s.N):
                    J[k*s.N+a][k*s.N+b]+=Lam[a][b]; q=(k+1)%twoL
                    J[k*s.N+a][q*s.N+b]-=C[a][b]; J[q*s.N+b][k*s.N+a]-=C[a][b]
        s.J=J; s.S=inv(J)
    def ix(s,row): row%=s.T; return [row*s.N+a for a in range(s.N)]
    def reg(s,vec,rows):
        """coefficients of E[vec.x | rows] as a full vector"""
        I=[i for r in rows for i in s.ix(r)]; S=s.S; cov=[sum((vec[k]*S[k][i] for k in range(len(vec)) if vec[k]),Fr(0)) for i in I]
        G=inv([[S[i][k] for k in I] for i in I]); co=[dot(cov,[G[a][b] for a in range(len(I))]) for b in range(len(I))]
        out=[Fr(0)]*len(S); 
        for b,i in enumerate(I): out[i]=co[b]
        return out
    def ip(s,a,b): 
        nz=[k for k in range(len(b)) if b[k]]; return sum((a[i]*s.S[i][k]*b[k] for i in range(len(a)) if a[i] for k in nz),Fr(0))
def sub(a,b): return [x-y for x,y in zip(a,b)]
def run(Lam,C,twoL,n,marks,c,rng,verbose=True,extra=None):
    R=Ring(Lam,C,twoL); N=R.N; L=twoL//2; bad=[]; tot={'r':Fr(0),'W':Fr(0),'k':Fr(0),'circ':Fr(0),'r1':Fr(0),'vDv':Fr(0),'h':Fr(0)}; dim=N*twoL
    f=[[R.reg(q,[-j,L]) for j in range(n+1)] for q in marks]; S=[sum(R.ip(f[a][j],f[a][j]) for a in range(len(marks))) for j in range(n+1)]
    PR=sum(R.ip(R.reg(q,[L]),R.reg(q,[L])) for q in marks); Y=[sum(R.ip(g,g) for g in (R.reg(q,[-j,L-j]) for q in marks)) for j in range(n+1)]
    if not all(PR<=S[j]<=Y[j] for j in range(n+1)): bad.append('(6)')
    minoff=None
    for j in range(n):
        X=R.ix(-j); 
        # conditional covariance of x given R
        res=[]; 
        for a in X:
            e=[Fr(0)]*dim; e[a]=Fr(1); res.append(sub(e,R.reg(e,[L])))
        Sig=[[R.ip(res[a],res[b]) for b in range(N)] for a in range(N)]; Si=inv(Sig)
        # force s from the two neighbours, centred on (X_j,R)
        s=[]; b=[]; 
        for a in range(N):
            F=[Fr(0)]*dim
            for q in range(N): F[R.ix(-j-1)[q]]+=C[q][a]; F[R.ix(-j+1)[q]]+=C[a][q]
            for q in range(N): F[X[q]]-=Lam[a][q]          # full d log q / dx_a
            m=R.reg(F,[-j,L]); g=[-sum(Si[a][q]*res[q][i] for q in range(N)) for i in range(dim)]
            if m!=g: bad.append('mean of force is d log p, j=%d'%j)
            s.append(sub(F,m)); b.append(R.reg(s[-1],[-j+1,-j,L]))
        M=[[R.ip(s[a],s[q]) for q in range(N)] for a in range(N)]; Mo=[[R.ip(b[a],b[q]) for q in range(N)] for a in range(N)]
        for a in range(N):
            for q in range(N):
                if M[a][q]!=Lam[a][q]-Si[a][q]: bad.append('(10)/(12) j=%d'%j)
        D=[1+Lam[a][a]-Si[a][a] for a in range(N)]
        if any(D[a]<1+M[a][a] for a in range(N)): bad.append('(11)')
        loss=Fr(0); rj=Fr(0); W2=Fr(0); hh=Fr(0); vDv=Fr(0); k=Fr(0); circ=Fr(0); lossin=Fr(0); pr17=Fr(0)
        for q_,q in enumerate(marks):
            fj=f[q_][j]; d=sub(fj,f[q_][j+1]); loss+=R.ip(d,d); fx=[fj[i] for i in X]
            # (Si D^-1 + c) mu = fx
            mu=[row[0] for row in mm(inv([[Si[a][b_]/D[b_]+(c if a==b_ else 0) for b_ in range(N)] for a in range(N)]),[[t] for t in fx])]
            v=[mu[a]/D[a] for a in range(N)]; hc=[dot(Si[a],v) for a in range(N)]; h=[sum(hc[a]*res[a][i] for a in range(N)) for i in range(dim)]
            r=R.ip(fj,h); rj+=r; hh+=R.ip(h,h); vDv+=sum(v[a]*v[a]*D[a] for a in range(N)); k+=sum(v[a]*M[a][b_]*v[b_] for a in range(N) for b_ in range(N) if a!=b_)
            Wv=[h[i]-sum(v[a]*s[a][i] for a in range(N)) for i in range(dim)]; W2+=R.ip(Wv,Wv)
            if R.ip(d,Wv)!=r: bad.append('(13) pairing j=%d'%j)
            if R.reg(Wv,[t for t in range(twoL) if (t+j)%twoL!=0]) != [Fr(0)]*dim: bad.append('(13) mean given exterior j=%d'%j)
            if R.ip(Wv,Wv)!=R.ip(h,h)+quad(v,M,v): bad.append('(13) norm j=%d'%j)
            if j>=1:
                e=sub(f[q_][j-1],fj); lossin+=R.ip(e,e); circ+=quad(v,Mo,v)
                for a in range(N):
                    if R.ip(e,b[a])!=fx[a]: bad.append('(17) identity j=%d'%j)
                w=[Fr(rng.randint(-5,5)) for _ in range(N)]
                if dot(fx,w)**2>R.ip(e,e)*quad(w,Mo,w): bad.append('(17) random direction')
        if loss!=S[j]-S[j+1]: bad.append('(9) j=%d'%j)
        if rj!=hh+c*vDv: bad.append('(14) j=%d'%j)
        if not 0<=rj<=S[j]: bad.append('(14) range')
        if W2>(1+1/c)*rj+k: bad.append('(15) j=%d'%j)
        if rj*rj>loss*W2: bad.append('one row')
        if j>=1 and rj*rj>lossin*circ: bad.append('(17) at v')
        for key,val in (('r',rj),('W',W2),('k',k),('vDv',vDv),('h',hh)): tot[key]+=val
        if j>=1: tot['circ']+=circ; tot['r1']+=rj
    S0=S[0]; B=tot['r']/(n*S0); K=c*max(tot['k'],Fr(0))/(n*S0)   # units rho=1, a=c
    lhs=n*c*B*B; rhs=(1-S[n]/S0)*((c+1)*B+K); diagonly=(1-S[n]/S0)*((c+1)*B)
    if tot['r']**2>(S0-S[n])*((1+1/c)*tot['r']+tot['k']): bad.append('(16)')
    if lhs>rhs: bad.append('(5)')
    if tot['r1']**2>(S0-S[n-1])*tot['circ']: bad.append('(17) summed')
    if c*tot['circ']/(n*S0)>B+K: bad.append('(21) without 1/n')
    if verbose: print('N=%d ring=%d n=%d c=%s | S0=%.4f Sn/S0=%.4f B=%.4f K=%.4f | (5): %.5f <= %.5f ; diagonal terms only: %.5f %s | violations: %s'%(N,twoL,n,c,S0,S[n]/S0,B,K,lhs,rhs,diagonly,'(would FAIL)' if lhs>diagonly else '(would pass)',bad or 'none'))
    return bad
if __name__=='__main__':
    rng=random.Random(2546); allbad=[]
    print('--- general non-symmetric rational couplings, two-component marks ---')
    for t in range(12):
        N=rng.choice([1,2,2,3]); twoL=rng.choice([8,10]); 
        C=[[Fr(rng.randint(-3,3),4) for _ in range(N)] for _ in range(N)]
        # precision of the row: diagonally dominant so that the ring is positive
        Lam=[[Fr(0)]*N for _ in range(N)]
        for a in range(N):
            for b in range(a): Lam[a][b]=Lam[b][a]=Fr(rng.randint(-2,2),4)
        for a in range(N): Lam[a][a]=sum(abs(Lam[a][b]) for b in range(N) if b!=a)+sum(abs(C[a][b])+abs(C[b][a]) for b in range(N))+Fr(1,rng.choice([5,20,60]))
        L=twoL//2; n=2 if twoL==8 else 3; marks=[]
        for _ in range(2):
            q=[Fr(0)]*(N*twoL)
            for a in range(N): q[1*N+a]=Fr(rng.randint(-3,3)); 
            if L-n>2: 
                for a in range(N): q[((L-n-1))*N+a]+=Fr(rng.randint(-2,2))
            marks.append(q)
        if all(not any(q) for q in marks): continue
        allbad+=run(Lam,C,twoL,n,marks,Fr(1,rng.choice([2,5,20])),rng)
    print('total violations in the general family:',len(allbad))
