# Exact check (Q_8, n=1, M4=1, M3=2..5) of <O>_+ = (Z^0<O>_0+Z^1<O>_1)/(Z^0+Z^1) for O=(1/2)tr U_34 at an ordinary base
# plaquette and at the exceptional one (M3-1, M4-1) of S_1.  Bound proved in the report: |<O_p0>_+| <= tanh(beta n^2)^(|B|-1).
import itertools, math
G=[]
for i in range(4):
    for s in (1.,-1.):
        v=[0.]*4; v[i]=s; G.append(tuple(v))
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3]+0.0,a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2]+0.0,
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1]+0.0,a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]+0.0)
ix={g:i for i,g in enumerate(G)}
mul=[[ix[qm(a,b)] for b in G] for a in G]; e=ix[(1.,0.,0.,0.)]
inv=[next(j for j in range(8) if mul[i][j]==e) for i in range(8)]; neg=[ix[tuple(-x+0.0 for x in g)] for g in G]
re=[g[0] for g in G]
st=list(itertools.product(range(8),repeat=3)); n=len(st); C=[ix3 for ix3 in (st.index((a,b,neg[c])) for a,b,c in st)]
def comm(a,b): return re[mul[mul[a][b]][inv[mul[b][a]]]]
con=[[mul[mul[g][a]][inv[g]] for a in range(8)] for g in range(8)]
def mats(beta):
    V=[(1+comm(a,b))+(1-comm(a,c))+(1-comm(b,c)) for a,b,c in st]; ex=[math.exp(-beta*v/2) for v in V]
    kk=[[math.exp(-beta*(1-re[mul[a][inv[b]]])) for b in range(8)] for a in range(8)]
    ip=[[re[mul[a][inv[b]]] for b in range(8)] for a in range(8)]
    T=[[0.0]*n for _ in range(n)]; A=[[0.0]*n for _ in range(n)]
    for i,(a,b,c) in enumerate(st):
        for j,(a2,b2,c2) in enumerate(st):
            s=t=0.0
            for g in range(8):
                cg=con[g]; w=kk[a][cg[a2]]*kk[b][cg[b2]]*kk[c][cg[c2]]; s+=w; t+=w*ip[c][cg[c2]]
            T[i][j]=ex[i]*ex[j]*s; A[i][j]=ex[i]*ex[j]*t
    m=max(map(max,T)); return [[x/m for x in r] for r in T],[[x/m for x in r] for r in A]
def mm(X,Y):
    Yt=list(zip(*Y)); return [[sum(map(lambda p,q:p*q,r,c)) for c in Yt] for r in X]
def tr2(X,Y,perm=None):
    # Tr(X Y) or, with perm, sum_{i,j} X[i][j] Y[j][perm(i)] (C inserted between last layer and slice 0)
    if perm is None: return sum(sum(X[i][j]*Y[j][i] for j in range(n)) for i in range(n))
    return sum(sum(X[i][j]*Y[j][perm[i]] for j in range(n)) for i in range(n))
for beta in (0.8,1.2):
    T,A=mats(beta); T2=mm(T,T); T4=mm(T2,T2)
    for M3,rest in ((3,T2),(5,T4)):
        Z0=tr2(T,rest); Z1=tr2(T,rest,C)
        # O in layer 0 (between slices 0 and 1): ordinary plaquette p=(0,0).  Order of layers: 0,1,...,M3-1, C at the end.
        N0=tr2(A,rest); N1=tr2(A,rest,C)
        # O in the last layer (exceptional p0): k=0 same as N0 by translation; k=1: the integrand has T(U,CU') but O evaluated at U' (no C)
        # A has kernel O*T ; O(U,U')T(U,CU') = -O(U,CU')T(U,CU')
        E0=N0; E1=-tr2(rest,A,C)
        print("Q_8 n=1 M4=1 M3=%d beta=%.1f  Z1/Z0=%.4f   <O>_+ ordinary=%.5f  exceptional=%.5f   tanh(beta)^(|B|-1)=%.5f   plain k=0: %.5f"%(
            M3,beta,Z1/Z0,(N0+N1)/(Z0+Z1),(E0+E1)/(Z0+Z1),math.tanh(beta)**(M3-1),N0/Z0))
