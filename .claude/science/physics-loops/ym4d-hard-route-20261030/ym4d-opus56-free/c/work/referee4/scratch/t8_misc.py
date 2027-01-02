import random, math, itertools
from collections import deque
random.seed(9)
# (i) chessboard for N0=4,6, N1=2, s=2, spin values {0,1,2}? use 2 values, columns of 4 sites -> 16 states
s=2;N1=2;n1=4;q=2
cols=list(itertools.product(range(q),repeat=n1))
def fold1(l,z): return (s*l+z if l%2==0 else s*(l+1)-z)%n1
def strip(W,F):  # F[l][code of 3x3] ; returns B(w,w')
    n=len(cols); B=[[0.0]*n for _ in range(n)]
    vert=[math.prod(W[c[i]][c[(i+1)%n1]] for i in range(n1)) for c in cols]
    for i,a in enumerate(cols):
        for m,b in enumerate(cols):
            h1=math.prod(W[a[t]][b[t]] for t in range(n1))*vert[m]*math.sqrt(vert[i])
            for j,c in enumerate(cols):
                v=h1*math.prod(W[b[t]][c[t]] for t in range(n1))*math.sqrt(vert[j])
                for l in range(N1):
                    code=0
                    for col in (a,b,c):
                        for z in range(3): code=q*code+col[fold1(l,z)]
                    v*=F[l][code]
                B[i][j]+=v
    return B
def mul(A,B): 
    Bt=list(zip(*B)); return [[sum(x*y for x,y in zip(r,c)) for c in Bt] for r in A]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def T(A): return [list(r) for r in zip(*A)]
def prod_trace(Bs):
    M=None
    for j,B in enumerate(Bs):
        X=B if j%2==0 else T(B)
        M=X if M is None else mul(M,X)
    return tr(M)
one=[[1.0]*512]*N1
for N0 in (4,6):
    for trial in range(3):
        W=[[math.exp(random.uniform(-1,1)) for _ in range(q)] for _ in range(q)]; W[1][0]=W[0][1]
        eps=[0.05,0.6,3.0][trial]
        Fs=[[[math.exp(eps*random.gauss(0,1)) for _ in range(512)] for l in range(N1)] for j in range(N0)]
        Z=prod_trace([strip(W,one)]*N0)
        lhs=prod_trace([strip(W,Fs[j]) for j in range(N0)])/Z
        logr=0
        for j in range(N0):
            for l in range(N1):
                B=strip(W,[Fs[j][l]]*N1); logr+=math.log(prod_trace([B]*N0)/Z)/(N0*N1)
        print("chessboard N0=%d N1=2 eps=%.2f: log lhs %.6f <= log rhs %.6f %s"%(N0,eps,math.log(lhs),logr,math.log(lhs)<=logr+1e-12))
# (ii) minimal chains of cells (common corner) joining L_0 to L_j ; and X_0 to X_j or X_{j+1}
def minchain(N0,N1,A,B):  # A,B sets of coarse vertices ; cells k has corners k, k+e0,k+e1,k+e0+e1
    corn=lambda k:{(k[0]%N0,k[1]%N1),((k[0]+1)%N0,k[1]%N1),(k[0]%N0,(k[1]+1)%N1),((k[0]+1)%N0,(k[1]+1)%N1)}
    cells=[(a,b) for a in range(N0) for b in range(N1)]; C={k:corn(k) for k in cells}
    d={k:1 for k in cells if C[k]&A}; dq=deque(d)
    while dq:
        k=dq.popleft()
        if C[k]&B: return d[k]
        for m in cells:
            if m not in d and C[m]&C[k]: d[m]=d[k]+1; dq.append(m)
ok=True; ok2=True
for N0 in (2,4,6,8,10):
    for N1 in (2,4,6):
        for j in range(1,N0):
            m=minchain(N0,N1,{(0,b) for b in range(N1)},{(j,b) for b in range(N1)})
            ok&= m>=min(j,N0-j)
        for j in range(0,N0//2+1):   # T<=n0/2, j=floor(T/s)
            if j==0: continue
            m=minchain(N0,N1,{(0,0)},{(j,0),((j+1)%N0,0)})
            Tmax=min(j+1,N0/2) # T/s < j+1 and <= N0/2
            ok2&= m>=Tmax-2
print("chain length >= min(j,N0-j):",ok,"  Theorem 4(b): length >= T/s-2:",ok2)
# (iii) step (4): sum over cells of the one-side sums equals X(A) with a field A on Gamma ; sign under reflection
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def J3(v): return (-v[1],v[0],0.0)
def rs():
    v=[random.gauss(0,1) for _ in range(3)]; n=math.sqrt(dot(v,v)); return tuple(x/n for x in v)
s=6;N0,N1=4,2;n0,n1=s*N0,s*N1
sig={(a,b):rs() for a in range(n0) for b in range(n1)}
eta=lambda t:0 if t<=.2 else (1 if t>=.8 else 3*((t-.2)/.6)**2-2*((t-.2)/.6)**3)
fold=lambda k,z:tuple(((s*k[m]+z[m]) if k[m]%2==0 else (s*(k[m]+1)-z[m]))%n for m,n in ((0,n0),(1,n1)))
g=lambda c:c+0.7*c*c; dg=lambda c:1+1.4*c
def Xe(p,r): return dg(dot(p,r))*dot(p,J3(r))      # derivative of g(p.e^{tJ3} r) at 0
tot=0
for k in itertools.product(range(N0),range(N1)):
    for t in range(s):                             # side iota': z_0=0, direction 1
        z,z2=(0,t),(0,t+1); tot+=(eta((t+1)/s)-eta(t/s))*Xe(sig[fold(k,z)],sig[fold(k,z2)])
field={}
for k in itertools.product(range(N0),range(N1)):
    for t in range(s):
        a,b=fold(k,(0,t)),fold(k,(0,t+1)); d=eta((t+1)/s)-eta(t/s)
        if b==(a[0],(a[1]+1)%n1): field[a]=field.get(a,0)+d
        else: assert a==(b[0],(b[1]+1)%n1); field[b]=field.get(b,0)-d
XA=sum(v*Xe(sig[x],sig[x[0],(x[1]+1)%n1]) for x,v in field.items())
print("step (4): sum over cells %.12f = X(A) %.12f ; max|g_e| = %.3f, 2 max d eta = %.3f ; lines used:"%(tot,XA,max(abs(v) for v in field.values()),2*max(eta((t+1)/s)-eta(t/s) for t in range(s))),sorted({x[0] for x in field}))
