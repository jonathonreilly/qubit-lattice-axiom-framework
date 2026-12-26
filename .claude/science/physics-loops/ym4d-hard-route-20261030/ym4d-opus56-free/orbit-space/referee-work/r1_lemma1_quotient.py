# Referee check 1.  Lemma 1 against a DIRECT computation of the Bakry-Emery Ricci tensor on an explicit quotient.
# C = SU(2)^2 (one site, two links), gauge group = Ad.  B has global coordinates y=(a,b,c)=(1/2 trU,1/2 trV,1/2 trUV).
# cometric  G^{ij}=<grad y_i,grad y_j>, image of Haar = const * da db dc (verified: d_i G^{ij} = Laplacian of y_j).
# Direct side:  Ric(g_B)+Hess_B phi,  exp(-phi) dvol_B = Omega^2 da db dc.
# Lemma side:   1/2|x|^2 + 2|P_H M_x N^-1/2|^2 + |P_V M_x N^-1/2|^2 - 2 Hess log Omega(x,x) on the horizontal lift x.
import math, random
random.seed(11)
def cr(a,b): return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def qm(p,q):
    c=cr(p[1:],q[1:]); return [p[0]*q[0]-p[1]*q[1]-p[2]*q[2]-p[3]*q[3]]+[p[0]*q[1+i]+q[0]*p[1+i]+c[i] for i in range(3)]
def qi(q): return [q[0],-q[1],-q[2],-q[3]]
def rotm(q):  # matrix of Ad(q)
    cols=[]
    for a in range(3):
        e=[0,0,0]; e[a]=1; cols.append(qm(qm(q,[0]+e),qi(q))[1:])
    return [[cols[j][i] for j in range(3)] for i in range(3)]
def ex(v):
    n=math.sqrt(sum(t*t for t in v))
    if n<1e-14: return [1.0]+[t/2 for t in v]
    s=math.sin(n/2)/n; return [math.cos(n/2)]+[s*t for t in v]
def nrm(q): n=math.sqrt(sum(t*t for t in q)); return [t/n for t in q]
def inv(A):
    n=len(A); M=[r[:]+[1.0 if i==j else 0.0 for j in range(n)] for i,r in enumerate(A)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]; d=M[c][c]; M[c]=[t/d for t in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0.0:
                f=M[r][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return [r[n:] for r in M]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def chol(A):
    n=len(A); C=[[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            s=A[i][j]-sum(C[i][k]*C[j][k] for k in range(j)); C[i][j]=math.sqrt(s) if i==j else s/C[j][j]
    return C
# ---- test weight log Omega(a,b,c) with exact derivatives
al=[0.7,-0.4,1.1,0.9,-0.6,0.8]
def lo(y): a,b,c=y; return al[0]*a+al[1]*b*b+al[2]*c+al[3]*a*b*c+al[4]*c*c+al[5]*a*a*b
def dlo(y):
    a,b,c=y; return [al[0]+al[3]*b*c+2*al[5]*a*b, 2*al[1]*b+al[3]*a*c+al[5]*a*a, al[2]+al[3]*a*b+2*al[4]*c]
def ddlo(y):
    a,b,c=y
    return [[2*al[5]*b, al[3]*c+2*al[5]*a, al[3]*b],[al[3]*c+2*al[5]*a,2*al[1],al[3]*a],[al[3]*b,al[3]*a,2*al[4]]]
def Gm(y):
    a,b,c=y; return [[(1-a*a)/4,0,(b-a*c)/4],[0,(1-b*b)/4,(a-b*c)/4],[(b-a*c)/4,(a-b*c)/4,(1-c*c)/2]]
def dGm(y):
    a,b,c=y
    da=[[-a/2,0,-c/4],[0,0,1/4],[-c/4,1/4,0]]; db=[[0,0,1/4],[0,-b/2,-c/4],[1/4,-c/4,0]]; dc=[[0,0,-a/4],[0,0,-b/4],[-a/4,-b/4,-c]]
    return [da,db,dc]
def ddGm():
    Z=lambda:[[0.0]*3 for _ in range(3)]; D=[[Z() for _ in range(3)] for _ in range(3)]
    D[0][0][0][0]=-.5; D[1][1][1][1]=-.5; D[2][2][2][2]=-1.0
    for (i,j,p,q) in ((0,2,0,2),(1,2,1,2)):
        for (u,v) in ((i,j),(j,i)):
            D[u][v][p][q]=-.25; D[u][v][q][p]=-.25
    return D
R=range(3)
def ricB(y):  # Bakry-Emery Ricci tensor on B, lower indices, computed only from (G, density)
    G=Gm(y); dG=dGm(y); ddG=ddGm(); g=inv(G)
    gd=[mm(mm(g,dG[k]),g) for k in R]; dg=[[[-gd[k][i][j] for j in R] for i in R] for k in R]
    ddg=[[None]*3 for _ in R]
    for k in R:
        for l in R:
            A=mm(mm(mm(mm(g,dG[k]),g),dG[l]),g); B=mm(mm(mm(mm(g,dG[l]),g),dG[k]),g); C=mm(mm(g,ddG[k][l]),g)
            ddg[k][l]=[[A[i][j]+B[i][j]-C[i][j] for j in R] for i in R]
    low=lambda l,j,k: 0.5*(dg[j][l][k]+dg[k][l][j]-dg[l][j][k])
    dlow=lambda m,l,j,k: 0.5*(ddg[m][j][l][k]+ddg[m][k][l][j]-ddg[m][l][j][k])
    Ga=[[[sum(G[i][l]*low(l,j,k) for l in R) for k in R] for j in R] for i in R]
    dGa=[[[[sum(dG[m][i][l]*low(l,j,k)+G[i][l]*dlow(m,l,j,k) for l in R) for k in R] for j in R] for i in R] for m in R]
    Ric=[[sum(dGa[i][i][j][k]-dGa[k][i][j][i]+sum(Ga[i][i][l]*Ga[l][j][k]-Ga[i][k][l]*Ga[l][j][i] for l in R) for i in R) for k in R] for j in R]
    # phi = -2 log Omega - 1/2 log det G
    dl=dlo(y); ddl=ddlo(y)
    dphi=[-2*dl[k]-0.5*tr(mm(g,dG[k])) for k in R]
    ddphi=[[-2*ddl[k][l]-0.5*(tr(mm(g,ddG[k][l]))-tr(mm(mm(g,dG[k]),mm(g,dG[l])))) for l in R] for k in R]
    H=[[ddphi[j][k]-sum(Ga[i][j][k]*dphi[i] for i in R) for k in R] for j in R]
    return [[Ric[j][k]+H[j][k] for k in R] for j in R],G,g
def yof(U,V): return [U[0],V[0],qm(U,V)[0]]
worst=0
for trial in range(6):
    U=nrm([random.gauss(0,1) for _ in R]+[random.gauss(0,1)]); V=nrm([random.gauss(0,1) for _ in range(4)])
    y=yof(U,V); T,G,g=ricB(y)
    # gradients upstairs, left trivialisation: d/ds 1/2 tr(U e^{s T_a}) = Re(U * (0,e_a/2)) = -U_a/2
    UV=qm(U,V); VU=qm(V,U)
    grads=[[-t/2 for t in U[1:]]+[0,0,0],[0,0,0]+[-t/2 for t in V[1:]],[-t/2 for t in VU[1:]]+[-t/2 for t in UV[1:]]]
    # Re(U e_a/2 V)=Re(V U e_a/2) = -(VU)_a/2 ; Re(U V e_a/2) = -(UV)_a/2
    chk=max(abs(sum(p*q for p,q in zip(grads[i],grads[j]))-G[i][j]) for i in R for j in R)
    RU=rotm(qi(U)); RV=rotm(qi(V)); I=[[1.0*(i==j) for j in R] for i in R]
    D=[[RU[i][j]-I[i][j] for j in R] for i in R]+[[RV[i][j]-I[i][j] for j in R] for i in R]       # 6x3
    S=[[RU[i][j]+I[i][j] for j in R] for i in R]+[[RV[i][j]+I[i][j] for j in R] for i in R]
    N=[[sum(D[k][i]*D[k][j] for k in range(6)) for j in R] for i in R]; Ni=inv(N); C=chol(Ni)
    p=[random.gauss(0,1) for _ in R]; x=[sum(p[i]*grads[i][k] for i in R) for k in range(6)]     # horizontal lift of G p
    n2=sum(t*t for t in x); QH=QV=0
    for j in R:
        xi=[C[i][j] for i in R]; s=[sum(S[k][i]*xi[i] for i in R) for k in range(6)]
        m=[-.5*t for t in cr(x[:3],s[:3])]+[-.5*t for t in cr(x[3:],s[3:])]
        dt=[sum(D[k][i]*m[k] for k in range(6)) for i in R]; z=[sum(Ni[i][k]*dt[k] for k in R) for i in R]
        v=[sum(D[k][i]*z[i] for i in R) for k in range(6)]
        vv=sum(t*t for t in v); mmm=sum(t*t for t in m); QH+=mmm-vv; QV+=vv
    F=lambda s: lo(yof(qm(U,ex([s*t for t in x[:3]])),qm(V,ex([s*t for t in x[3:]]))))
    h=2e-3; hess=(-F(2*h)+16*F(h)-30*F(0)+16*F(-h)-F(-2*h))/(12*h*h)
    lemma=.5*n2+2*QH+QV-2*hess
    v=[sum(G[i][j]*p[j] for j in R) for i in R]; direct=sum(T[i][j]*v[i]*v[j] for i in R for j in R)
    alt1=.5*n2+QH+QV-2*hess
    print("direct on B %.9f   Lemma 1 %.9f   diff %.1e | with factor 1 on mixed part: %.6f | QH %.4f QV %.4f | grad check %.0e"%(direct,lemma,direct-lemma,alt1,QH,QV,chk))
    worst=max(worst,abs(direct-lemma)/abs(direct))
print("largest relative deviation",worst)
