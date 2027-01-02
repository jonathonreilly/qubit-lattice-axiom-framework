# Test of Lemma A.3, A.4 on a small pinned graph with 2 free vertices (0,1) and pinned ones.
import sys,random,os,math,cmath,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nil import J
random.seed(11)
def gl(n):
    xs=[];ws=[]
    for i in range(n):
        x=math.cos(math.pi*(i+0.75)/(n+0.5))
        for _ in range(100):
            p0=1.0;p1=x
            for k in range(2,n+1):
                p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1)
            dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append(x);ws.append(1.0/((1-x*x)*dp*dp))   # normalized to sum 1 (weights/2)
    return xs,ws
def sphere(nz,nphi,off=0.1):
    zs,ws=gl(nz); pts=[]
    for z,w in zip(zs,ws):
        r=math.sqrt(1-z*z)
        for k in range(nphi):
            a=2*math.pi*(k+off)/nphi
            pts.append(((z,r*math.cos(a),r*math.sin(a)),w/nphi))
    return pts
def runit():
    while True:
        v=[random.gauss(0,1) for _ in range(3)]
        n=math.sqrt(sum(t*t for t in v))
        if n>1e-3: return tuple(t/n for t in v)
def mv(M,v): return tuple(sum(M[i][k]*v[k] for k in range(3)) for i in range(3))
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def dot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
from itertools import permutations
def symm(gs):
    R=[[0.0]*3 for _ in range(3)]
    k=len(gs)
    for p in permutations(range(k)):
        P=[[1.0 if i==j else 0.0 for j in range(3)] for i in range(3)]
        for a in p: P=mm(P,J[gs[a]])
        for i in range(3):
            for j in range(3): R[i][j]+=P[i][j]/math.factorial(k)
    return R
keys=[(1,),(2,),(3,),(1,1),(1,2),(2,2),(3,3),(1,1,2),(1,2,2),(1,1,2,2)]
SY={k:symm(k) for k in keys}
def key(*g): return tuple(sorted(g))
def test(beta,nf,nz=10,nphi=20):
    # vertices 0,1 free, 2..6 pinned with random spins
    pin={v:runit() for v in range(2,7)}
    edges=[(0,1),(0,2),(3,0),(1,4),(5,1),(1,6)]
    b=[beta*random.random() for _ in edges]; b[0]=beta
    E=len(edges)
    fam=[]
    for _ in range(nf):
        f=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(2)]+[0j]*5
        fam.append(f)
    u=[[f[y]-f[x] for (x,y) in edges] for f in fam]
    S=lambda f,g:[0.5*(f[x]*g[y]-g[x]*f[y]) for (x,y) in edges]
    cj=lambda a:[z.conjugate() for z in a]
    pts=sphere(nz,nphi)
    Zsum=0.0
    n=nf
    # accumulators
    acc_XX=[[[0.0]*E for _ in range(E)] for k in range(4)]   # <j_e(J_k) j_l(J_k)>
    acc_H2=[[0.0]*E for k in range(4)]                        # <j_e(J_k,J_k)>
    names=['refine12_34','13','14','23','24','13_24','14_23','123_4','124_3','134_2','234_1','1234']
    acc={k:0j for k in names}
    acc_t={k:0j for k in names}
    ubar=[cj(x) for x in u]
    T=[[sum(u[i][e]*u[i][l].conjugate() for i in range(n)) for l in range(E)] for e in range(E)]
    for (s0,w0) in pts:
        for (s1,w1) in pts:
            sp=[s0,s1]+[pin[v] for v in range(2,7)]
            ex=0.0
            for (x,y),be in zip(edges,b): ex+=be*dot(sp[x],sp[y])
            W=w0*w1*math.exp(ex)
            Zsum+=W
            j={}
            for k in keys:
                M=SY[k]
                j[k]=[be*dot(sp[x],mv(M,sp[y])) for (x,y),be in zip(edges,b)]
            for k in (1,2,3):
                jk=j[(k,)]; jkk=j[(1,1)] if k==1 else (j[(2,2)] if k==2 else j[(3,3)])
                for e in range(E):
                    acc_H2[k][e]+=W*jkk[e]
                    for l in range(E): acc_XX[k][e][l]+=W*jk[e]*jk[l]
            X=lambda v,k: sum(v[e]*j[(k,)][e] for e in range(E))
            X1u=[X(u[i],1) for i in range(n)]; X2u=[X(u[i],2) for i in range(n)]
            X1b=[z.conjugate() for z in X1u]; X2b=[z.conjugate() for z in X2u]
            j12=j[(1,2)]; j11=j[(1,1)]; j22=j[(2,2)]; j112=j[(1,1,2)]; j122=j[(1,2,2)]; j1122=j[(1,1,2,2)]
            Y=sum(X1u[i]*X2b[i]+sum(j12[e]*u[i][e]*ubar[i][e] for e in range(E)) for i in range(n))
            # direct sums over i,j: A1=u_i J1, A2=ubar_i J2, A3=ubar_j J1, A4=u_j J2
            for i in range(n):
                for k in range(n):
                    A1=u[i];A2=ubar[i];A3=ubar[k];A4=u[k]
                    x1=X1u[i];x2=X2b[i];x3=X1b[k];x4=X2u[k]
                    H12=sum(j12[e]*A1[e]*A2[e] for e in range(E))
                    H34=sum(j12[e]*A3[e]*A4[e] for e in range(E))
                    H13=sum(j11[e]*A1[e]*A3[e] for e in range(E))
                    H14=sum(j12[e]*A1[e]*A4[e] for e in range(E))
                    H23=sum(j12[e]*A2[e]*A3[e] for e in range(E))
                    H24=sum(j22[e]*A2[e]*A4[e] for e in range(E))
                    H123=sum(j112[e]*A1[e]*A2[e]*A3[e] for e in range(E))
                    H124=sum(j122[e]*A1[e]*A2[e]*A4[e] for e in range(E))
                    H134=sum(j112[e]*A1[e]*A3[e]*A4[e] for e in range(E))
                    H234=sum(j122[e]*A2[e]*A3[e]*A4[e] for e in range(E))
                    H1234=sum(j1122[e]*A1[e]*A2[e]*A3[e]*A4[e] for e in range(E))
                    acc['refine12_34']+=W*(x1*x2+H12)*(x3*x4+H34)
                    acc['13']+=W*H13*x2*x4; acc['14']+=W*H14*x2*x3
                    acc['23']+=W*H23*x1*x4; acc['24']+=W*H24*x1*x3
                    acc['13_24']+=W*H13*H24; acc['14_23']+=W*H14*H23
                    acc['123_4']+=W*H123*x4; acc['124_3']+=W*H124*x3
                    acc['134_2']+=W*H134*x2; acc['234_1']+=W*H234*x1
                    acc['1234']+=W*H1234
            # the closed forms of the manuscript
            acc_t['refine12_34']+=W*abs(Y)**2
            for e in range(E):
                te=T[e]; tb=[z.conjugate() for z in te]
                acc_t['13']+=W*j11[e]*X(te,2)*X(tb,2)
                acc_t['14']+=W*j12[e]*X(te,2)*X(te,1)
                acc_t['23']+=W*j12[e]*X(tb,1)*X(tb,2)
                acc_t['24']+=W*j22[e]*X(tb,1)*X(te,1)
                acc_t['123_4']+=W*j112[e]*T[e][e]*X(tb,2)
                acc_t['124_3']+=W*j122[e]*T[e][e]*X(te,1)
                acc_t['134_2']+=W*j112[e]*T[e][e]*X(te,2)
                acc_t['234_1']+=W*j122[e]*T[e][e]*X(tb,1)
                acc_t['1234']+=W*j1122[e]*T[e][e]**2
                for l in range(E):
                    acc_t['13_24']+=W*j11[e]*j22[l]*abs(T[e][l])**2
                    acc_t['14_23']+=W*j12[e]*j12[l]*T[e][l]**2
    for k in names: acc[k]/=Zsum; acc_t[k]/=Zsum
    for k in (1,2,3):
        for e in range(E):
            acc_H2[k][e]/=Zsum
            for l in range(E): acc_XX[k][e][l]/=Zsum
    def R(h,g): return -(sum(h[e]*g[l]*acc_XX[3][e][l] for e in range(E) for l in range(E))+sum(h[e]*g[e]*acc_H2[3][e] for e in range(E)))
    # Lemma A.3 (a): X(df J_k)^2 = -H2
    worstA3=0
    for f in fam+[ [1.0,0]+[0]*5, [0,1.0]+[0]*5 ]:
        rf=[complex(z).real for z in f]
        d=[rf[y]-rf[x] for (x,y) in edges]
        for k in (1,2,3):
            lhs=sum(d[e]*d[l]*acc_XX[k][e][l] for e in range(E) for l in range(E))
            rhs=-sum(d[e]**2*acc_H2[k][e] for e in range(E))
            worstA3=max(worstA3,abs(lhs-rhs)/(1e-30+sum(t*t for t in d)))
            assert lhs<=beta*sum(t*t for t in d)+1e-9
    Q=[0j]*E
    for f in fam:
        s=S(f,cj(f)); Q=[a+c for a,c in zip(Q,s)]
    LHS=R(Q,cj(Q))
    sumRS=0j; mins=0.0
    nrm=lambda v: sum(abs(z)**2 for z in v)
    sup=lambda f:max(abs(z) for z in f)
    okS=True
    for i in range(n):
        for k in range(n):
            s=S(fam[i],fam[k]); r=R(s,cj(s)); sumRS+=r
            m=min(sup(fam[i])**2*nrm(u[k]),sup(fam[k])**2*nrm(u[i])); mins+=m
            if r.real>beta*m+1e-9: okS=False
    D4=sum(acc.values())
    T2=sum(abs(T[e][l])**2 for e in range(E) for l in range(E))
    bd={'13':beta**2,'14':beta**2,'23':beta**2,'24':beta**2,'13_24':beta**2,'14_23':beta**2,'123_4':beta**1.5,'124_3':beta**1.5,'134_2':beta**1.5,'234_1':beta**1.5,'1234':beta}
    print("beta=%.2f family size %d"%(beta,nf))
    print("  Lemma A.3a max |<X^2>+<H2>|/|df|^2 = %.2e"%worstA3)
    print("  R(Q,Qbar)=%.10f%+.1ei   sum R(S,Sbar)-sum D4W=%.10f%+.1ei"%(LHS.real,LHS.imag,(sumRS-D4).real,(sumRS-D4).imag))
    print("  closed forms agree (max diff): %.2e"%max(abs(acc[k]-acc_t[k]) for k in names))
    print("  each partition term / its bound:",{k:round(abs(acc[k])/(bd[k]*T2),4) for k in bd})
    print("  refine term (>=0): %.6f ; each R(S,Sbar)<=beta*min: %s"%(acc['refine12_34'].real,okS))
    rhs=(6*beta**2+4*beta**1.5+beta)*T2+beta*mins
    print("  (A.2): LHS %.6f <= RHS %.6f : %s"%(LHS.real,rhs,LHS.real<=rhs))
if __name__=='__main__':
  t=time.time()
  test(1.0,2,8,14); print("time",time.time()-t)
  test(0.3,2,8,14); test(2.5,3,10,20); print("time",time.time()-t)
