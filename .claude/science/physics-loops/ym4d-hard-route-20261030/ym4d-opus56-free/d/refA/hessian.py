# Independent check of Step 2 of Section 2.2: finite-difference Hessian of the true twisted Wilson action S_0
# at the twisted vacuum, rank, gauge directions (finite difference of the true orbit map), determinants.
import math, itertools, sys
sys.path.insert(0, '(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/refA')
from phiG import logdetL0
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],
            a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],
            a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def qc(a): return (a[0],-a[1],-a[2],-a[3])
def qexp(v):
    r = math.sqrt(v[0]**2+v[1]**2+v[2]**2)
    if r < 1e-300: return (1.0,0.0,0.0,0.0)
    s = math.sin(r)/r
    return (math.cos(r), s*v[0], s*v[1], s*v[2])
class Lat:
    def __init__(L, n, M3, M4, k=0):
        L.dim = (n,n,M3,M4); L.k = k
        L.sites = list(itertools.product(*[range(d) for d in L.dim]))
        L.idx = {x:i for i,x in enumerate(L.sites)}
        L.N = len(L.sites)
        L.pl = []
        for x in L.sites:
            for m in range(4):
                for v in range(m+1,4):
                    s = 1
                    if (m,v)==(0,1) and x[0]==n-1 and x[1]==n-1: s = -s
                    if k and (m,v)==(2,3) and x[2]==M3-1 and x[3]==M4-1: s = -s
                    L.pl.append((L.l(x,m), L.l(L.sh(x,m),v), L.l(L.sh(x,v),m), L.l(x,v), s))
    def sh(L,x,m):
        y = list(x); y[m] = (y[m]+1)%L.dim[m]; return tuple(y)
    def l(L,x,m): return 4*L.idx[x]+m
    def S(L,U):
        t = 0.0
        for a,b,c,d,s in L.pl:
            A = qm(U[a],U[b]); B = qm(U[d],U[c])   # U_a U_b (U_d U_c)^*
            t += 1.0 - s*(A[0]*B[0]+A[1]*B[1]+A[2]*B[2]+A[3]*B[3])
        return t
    def vacuum(L, h3=1, h4=1):
        n,_,M3,M4 = L.dim
        U = [None]*(4*L.N)
        for x in L.sites:
            U[L.l(x,0)] = (0.,1.,0.,0.) if x[0]==n-1 else (1.,0.,0.,0.)
            U[L.l(x,1)] = (0.,0.,1.,0.) if x[1]==n-1 else (1.,0.,0.,0.)
            U[L.l(x,2)] = (float(h3),0.,0.,0.) if x[2]==M3-1 else (1.,0.,0.,0.)
            U[L.l(x,3)] = (float(h4),0.,0.,0.) if x[3]==M4-1 else (1.,0.,0.,0.)
        return U
    def gauge(L,U,g):
        V = [None]*(4*L.N)
        for x in L.sites:
            i = L.idx[x]
            for m in range(4):
                j = L.idx[L.sh(x,m)]
                V[4*i+m] = qm(qm(g[i],U[4*i+m]),qc(g[j]))
        return V
def logdet_sym(A):
    # LU with partial pivoting; returns log|det|, sign, and smallest pivot
    n = len(A); A = [r[:] for r in A]; ld = 0.0; sg = 1; mp = 1e300
    for c in range(n):
        p = max(range(c,n), key=lambda r: abs(A[r][c]))
        if p != c: A[c],A[p] = A[p],A[c]; sg = -sg
        d = A[c][c]
        if d == 0: return -1e300, 0, 0
        ld += math.log(abs(d)); sg = sg if d>0 else -sg; mp = min(mp,abs(d))
        for r in range(c+1,n):
            f = A[r][c]/d
            if f:
                Ar=A[r]; Ac=A[c]
                for k in range(c,n): Ar[k] -= f*Ac[k]
    return ld, sg, mp
if __name__ == "__main__":
    for (n,M3,M4) in ((1,1,1),(1,2,1),(1,1,2),(1,2,2),(1,3,1),(2,1,1)):
        L = Lat(n,M3,M4,0); N = L.N; dim = 12*N
        for (h3,h4) in ((1,1),(-1,1)) if N<=2 else ((1,-1),):
            V = L.vacuum(h3,h4)
            assert abs(L.S(V))<1e-12
            h = 1e-3
            def Sat(d):
                U = V[:]
                for l,v in d.items(): U[l] = qm(qexp(v),V[l])
                return L.S(U)
            # Hessian by 4-point central differences (the action has size O(h^2), error O(h^2))
            H = [[0.0]*dim for _ in range(dim)]
            def pert(i,si,j,sj):
                d = {}
                for (a,s) in ((i,si),(j,sj)):
                    l,c = divmod(a,3); v = list(d.get(l,(0.,0.,0.))); v[c]+=s*h; d[l]=tuple(v)
                return Sat(d)
            for i in range(dim):
                for j in range(i,dim):
                    val = (pert(i,1,j,1)-pert(i,1,j,-1)-pert(i,-1,j,1)+pert(i,-1,j,-1))/(4*h*h)
                    H[i][j]=H[j][i]=val
            # gauge directions: log of (g.V)_l V_l^{-1}
            G = [[0.0]*(3*N) for _ in range(dim)]
            for s in range(N):
                for c in range(3):
                    gp=[(1.,0.,0.,0.)]*N; gm=gp[:]
                    v=[0.,0.,0.]; v[c]=h; gp[s]=qexp(v); v[c]=-h; gm[s]=qexp(v)
                    Up=L.gauge(V,gp); Um=L.gauge(V,gm)
                    for l in range(4*N):
                        a=qm(Up[l],qc(V[l])); b=qm(Um[l],qc(V[l]))
                        for k in range(3): G[3*l+k][3*s+c]=(a[1+k]-b[1+k])/(2*h)
            # H G = 0 ?
            res = max(abs(sum(H[i][k]*G[k][j] for k in range(dim))) for i in range(dim) for j in range(3*N))
            gram=[[sum(G[k][i]*G[k][j] for k in range(dim)) for j in range(3*N)] for i in range(3*N)]
            ldg,_,_=logdet_sym(gram)
            HG=[[H[i][j]+sum(G[i][k]*G[j][k] for k in range(3*N)) for j in range(dim)] for i in range(dim)]
            ld4,sg,mp=logdet_sym(HG)
            L0=logdetL0(n,M3,M4)
            print("(n,M3,M4)=%s h=%s N=%d  |H G|=%.1e  logdet Gram %.6f vs logdet L0 %.6f ;  logdet(H+GG^T) %.6f vs 4 logdet L0 %.6f  -> det H_perp = L0^3: %.6f vs %.6f" %
                  ((n,M3,M4),(h3,h4),N,res,ldg,L0,ld4,4*L0,ld4-ldg,3*L0))
