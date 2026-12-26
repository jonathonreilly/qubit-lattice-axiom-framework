import sys, math, random, io, contextlib
W='~/ym4d-runs/field-2652/referee-work'; sys.path.insert(0,W)
from lat import *
random.seed(4)
# (1) L=1 counterexample to |Hess f|^2 >= |grad f|^2/(4D): f = 1/2 tr U_1 + 1/2 tr U_2 (gauge invariant for L=1) at (q1,q2), D=2
q=[ex([math.pi*(i==j) for j in range(3)]) for i in range(3)]
def f(z): return qm(q[0],ex(z[:3]))[0]+qm(q[1],ex(z[3:]))[0]
h=1e-3; n=6; E=lambda *p: [sum(s for i,s in p if i==k) for k in range(n)]
gr=[(f(E((i,h)))-f(E((i,-h))))/(2*h) for i in range(n)]
H=[[(f(E((i,h),(j,h)))+f(E((i,-h),(j,-h)))-f(E((i,h),(j,-h)))-f(E((i,-h),(j,h))))/(4*h*h) for j in range(n)] for i in range(n)]
g=Geo([q[0],q[1]],torus(1,2)[1],1).finish()
print("(1) L=1,D=2, f=(tr U1+tr U2)/2 at (q1,q2): |grad f|^2=%.4f |Hess f|^2=%.1e ; N eigenvalues>0 (regular): diag N ="%(dot(gr,gr),sum(x*x for r in H for x in r)),[round(g.N[i][i],3) for i in range(3)])
# (2) gap of the covariant Laplacian of the constant field U_i=exp(theta T_i), D=2, on all of Z^2 (hence on every box with frozen boundary)
def low3(A,B): # smallest eigenvalue of Hermitian A+iB (3x3) via 6x6 real symmetric, shifted power iteration
    M=[A[i]+[-B[i][j] for j in range(3)] for i in range(3)]+[B[i]+A[i] for i in range(3)]; s=9.0; x=[random.gauss(0,1) for _ in range(6)]
    for _ in range(300): y=[s*x[i]-dot(M[i],x) for i in range(6)]; r=math.sqrt(dot(y,y)); x=[t/r for t in y]
    return s-r
def gap(th,K=24):
    R=[rotm(ex([th*(k==i) for k in range(3)])) for i in range(2)]; m=9
    for a in range(K):
        for b in range(K):
            k=(2*math.pi*a/K,2*math.pi*b/K); A=[[4.0*(i==j) for j in range(3)] for i in range(3)]; B=[[0.0]*3 for _ in range(3)]
            for d in range(2):
                for i in range(3):
                    for j in range(3): A[i][j]-=math.cos(k[d])*(R[d][i][j]+R[d][j][i]); B[i][j]-=math.sin(k[d])*(R[d][i][j]-R[d][j][i])
            m=min(m,low3(A,B))
    return m
print("(2) D=2, U_i=exp(2 T_i): inf spec N on Z^2 ~ %.4f > 0 (grid in k), so Q_U <= 4/gap |x|^2 for every box"%gap(2.0))
# (3) Riemannian Ricci of B versus the weighted 'curvature term' 1/2+Q on SU(2)^2/Ad : formula Ric_B(x,x)=1/2|x|^2 - sum_v K(x,v) + 3|P_H M_x N^-1/2|^2
with contextlib.redirect_stdout(io.StringIO()):
    import r1_lemma1_quotient as r1
def ric_riem(y):
    keep=(r1.dlo,r1.ddlo); G=r1.Gm(y); gl=r1.inv(G)
    # remove weight: choose log Omega = -1/4 log det G  => phi = 0 ; easiest: recompute with phi=0 by subtracting Hess phi for Omega=1
    r1.dlo=lambda y:[0,0,0]; r1.ddlo=lambda y:[[0]*3 for _ in range(3)]; T,_,_=r1.ricB(y); r1.dlo,r1.ddlo=keep
    # Hess_B(-1/2 log det G)
    dG=r1.dGm(y); ddG=r1.ddGm(); tr=r1.tr; mm=r1.mm; R=range(3)
    gd=[mm(mm(gl,dG[k]),gl) for k in R]; dg=[[[-gd[k][i][j] for j in R] for i in R] for k in R]
    Ga=[[[sum(G[i][l]*0.5*(dg[j][l][k]+dg[k][l][j]-dg[l][j][k]) for l in R) for k in R] for j in R] for i in R]
    d1=[-0.5*tr(mm(gl,dG[k])) for k in R]; d2=[[-0.5*(tr(mm(gl,ddG[k][l]))-tr(mm(mm(gl,dG[k]),mm(gl,dG[l])))) for l in R] for k in R]
    Hs=[[d2[j][k]-sum(Ga[i][j][k]*d1[i] for i in R) for k in R] for j in R]
    return [[T[j][k]-Hs[j][k] for k in R] for j in R],T,G
print("(3) SU(2)^2/Ad: Riemannian Ric_B, its O'Neill formula, and the weighted term 1/2+Q (all per |x|^2)")
mn=9
for t in range(400):
    U,V=rnd(),rnd(); y=[U[0],V[0],qm(U,V)[0]]; Rr,Tw,G=ric_riem(y); p=[random.gauss(0,1) for _ in range(3)]; v=[dot(G[i],p) for i in range(3)]; n2=dot(p,v)
    a=sum(Rr[i][j]*v[i]*v[j] for i in range(3) for j in range(3))/n2; b=sum(Tw[i][j]*v[i]*v[j] for i in range(3) for j in range(3))/n2; mn=min(mn,a)
    if t<4:
        UV=qm(U,V); VU=qm(V,U); gd=[[-s/2 for s in U[1:]]+[0,0,0],[0,0,0]+[-s/2 for s in V[1:]],[-s/2 for s in VU[1:]]+[-s/2 for s in UV[1:]]]
        x=[sum(p[i]*gd[i][k] for i in range(3)) for k in range(6)]; ge=Geo([U,V],torus(1,2)[1],1).finish(); hq,vq=ge.Qparts(x)
        sec=0
        for e in ge.eta:                      # orthonormal vertical vectors D N^-1/2 e_j ; K(x,v)=1/4 |[x,v]|^2 linkwise
            w=ge.D(e); sec+=sum(.25*s*s for l in range(2) for s in cr(x[3*l:3*l+3],w[3*l:3*l+3]))
        print("   Ric_B direct %.6f  formula %.6f | weighted 1/2+Q %.6f"%(a,(.5*n2-sec+3*hq)/n2,b))
print("   minimum of Riemannian Ric_B/|x|^2 over 400 random (point,direction): %.4f  (below 1/2, so the bound 1/2 is for the weighted tensor only)"%mn)
