# Checks for Section 5 (Theorem 7), level zero, one complex colour with a flat phase per direction.
# (1) det H = s^4 det(Q0|ker R)/det(D0* D0)^2   (tree gauge against Landau gauge)
# (2) principal minor of Lap^2 = v tau0^2, tau0 = det'Lap / v   (zero phase)
# (3) sum_q log(Lap(q)+rho) over shifted grids: spread in the phase is O(log s)
import cmath, math, itertools, random, sys
def logdet(M):
    n=len(M); A=[r[:] for r in M]; ld=0.0
    for i in range(n):
        p=max(range(i,n),key=lambda k:abs(A[k][i]))
        if p!=i: A[i],A[p]=A[p],A[i]
        ld+=math.log(abs(A[i][i])); inv=1/A[i][i]; Ai=A[i]
        for k in range(i+1,n):
            f=A[k][i]*inv
            if f!=0:
                Ak=A[k]
                for j in range(i+1,n): Ak[j]-=f*Ai[j]
    return ld
def matmul_dag(A,B):  # A^* B for lists of sparse columns (dict row->val)
    return [[sum(v.conjugate()*b.get(r,0) for r,v in a.items()) for b in B] for a in A]
def run(s,th,alpha):
    S=list(itertools.product(range(s),repeat=4)); ix={x:i for i,x in enumerate(S)}; v=len(S)
    def sh(x,m):
        y=list(x); y[m]=(y[m]+1)%s
        return tuple(y),(cmath.exp(1j*th[m]) if x[m]==s-1 else 1.0)
    link=lambda x,m:4*ix[x]+m
    planes=[(m,n) for m in range(4) for n in range(m+1,4)]
    plq=lambda x,p:6*ix[x]+p
    # D columns by site; C columns by link
    D=[dict() for _ in S]; Ccol=[dict() for _ in range(4*v)]
    def add(d,k,val): d[k]=d.get(k,0)+val
    for x in S:
        for m in range(4):
            y,ph=sh(x,m); add(D[ix[y]],link(x,m),ph); add(D[ix[x]],link(x,m),-1)
        for p,(m,n) in enumerate(planes):
            y,ph=sh(x,m); add(Ccol[link(y,n)],plq(x,p),ph); add(Ccol[link(x,n)],plq(x,p),-1)
            y,ph=sh(x,n); add(Ccol[link(y,m)],plq(x,p),-ph); add(Ccol[link(x,m)],plq(x,p),1)
    # W = 1 + alpha*Lap on 2-forms
    def W(col):
        out={}
        for k,val in col.items():
            i,p=divmod(k,6); x=S[i]
            add(out,k,val*(1+8*alpha))
            for m in range(4):
                # (tau f)(x)=ph f(x+m); tau* f (y)=conj(ph) f(y-m)
                y,ph=sh(x,m); add(out,6*ix[y]+p,-alpha*val*ph.conjugate() if isinstance(ph,complex) else -alpha*val*ph)
                z=list(x); z[m]=(z[m]-1)%s; z=tuple(z); _,ph2=sh(z,m); add(out,6*ix[z]+p,-alpha*val*ph2)
        return out
    WC=[W(c) for c in Ccol]
    def qform(cols):  # columns = 1-forms as dict link->val ; returns matrix of <CX,WCY>+<D0*X,D0*Y>, and without second term
        CX=[];WX=[];DX=[]
        for X in cols:
            a={};b={}
            for l,val in X.items():
                for k,c in Ccol[l].items(): add(a,k,val*c)
                for k,c in WC[l].items(): add(b,k,val*c)
            CX.append(a);WX.append(b)
            d={}
            for i in range(1,v):  # root = site 0
                t=sum(c.conjugate()*X.get(l,0) if isinstance(c,complex) else c*X.get(l,0) for l,c in D[i].items())
                if t!=0: d[i]=t
            DX.append(d)
        n=len(cols)
        H=matmul_dag(CX,WX); G=matmul_dag(DX,DX)
        return H,[[H[i][j]+G[i][j] for j in range(n)] for i in range(n)]
    tree=set()
    for x in S:
        if x[3]<s-1: tree.add(link(x,3))
        if x[2]<s-1 and x[3]==0: tree.add(link(x,2))
        if x[1]<s-1 and x[2]==x[3]==0: tree.add(link(x,1))
        if x[0]<s-1 and x[1]==x[2]==x[3]==0: tree.add(link(x,0))
    assert len(tree)==v-1
    axis=[[link(tuple(j if k==m else 0 for k in range(4)),m) for j in range(s)] for m in range(4)]
    res={a[s-1] for a in axis}
    N=[{l:1.0} for l in range(4*v) if l not in tree and l not in res]
    H,_=qform(N); ldH=logdet(H)
    inax={l for a in axis for l in a}
    ker=[{l:1.0} for l in range(4*v) if l not in inax]
    for a in axis:
        for j in range(1,s): ker.append({a[j]:1.0,a[0]:-1.0})
    _,Q0=qform(ker); gram=matmul_dag(ker,ker)
    ldQ=logdet(Q0)-logdet(gram)
    ldD=logdet(matmul_dag(D[1:],D[1:]))
    return ldH, 4*math.log(s)+ldQ-2*ldD
random.seed(1)
for s,al in ((2,0.0),(2,0.07)):
    th=[random.uniform(-3,3) for _ in range(4)]
    a,b=run(s,th,al); print("identity (1) s=%d alpha=%.2f: %.10f %.10f"%(s,al,a,b))
a,b=run(2,[0,0,0,0],0.05); print("identity (1) s=2 phase 0: %.10f %.10f"%(a,b))
if len(sys.argv)>1:
    th=[0.3,-1.1,2.0,0.7]; a,b=run(3,th,0.04); print("identity (1) s=3: %.9f %.9f"%(a,b))
# (2)
s=2; S=list(itertools.product(range(s),repeat=4)); v=len(S)
L=[[0.0]*v for _ in S]
for i,x in enumerate(S):
    for m in range(4):
        for e in (1,-1):
            y=list(x); y[m]=(y[m]+e)%s; L[i][S.index(tuple(y))]-=1; L[i][i]+=1
L2=[[sum(L[i][k]*L[k][j] for k in range(v)) for j in range(v)] for i in range(v)]
mi=lambda M:[r[1:] for r in M[1:]]
print("identity (2): %.10f %.10f"%(logdet(mi(L2)), math.log(v)+2*logdet(mi(L))))
# (3)
def ls(s,th,rho):
    t=0.0
    q=[[4*math.sin((2*math.pi*k+th[m])/(2*s))**2 for k in range(s)] for m in range(4)]
    for a in q[0]:
        for b in q[1]:
            for c in q[2]:
                for d in q[3]: t+=math.log(a+b+c+d+rho)
    return t
for s in (4,8,12,16):
    rho=s**-20.0
    vals=[ls(s,t,rho) for t in ([0]*4,[1e-9]*4,[math.pi]*4,[math.pi,0,0,0],[1,2,3,0.5])]
    base=vals[2]
    print("sums (3) s=%d: differences from phase pi: "%s, ["%.3f"%(x-base) for x in vals], " log s=%.3f"%math.log(s))
