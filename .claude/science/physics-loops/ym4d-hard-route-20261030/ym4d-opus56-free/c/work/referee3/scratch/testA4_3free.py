# Independent check of Step 1 of Lemma A.4 with 3 mutually adjacent free vertices; D^4 W from exp(H) in the nilpotent algebra
import sys,random,os,math,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nil import *
from testA4 import gl,sphere,runit
random.seed(23)
def run(beta,nz,nphi,twist):
    # pins: 3,4 at s*, 5,6 at e^{twist J3} s*
    sst=(1.0,0.0,0.0); stw=(math.cos(twist),math.sin(twist),0.0)
    pin={3:sst,4:sst,5:stw,6:stw}
    edges=[(0,1),(1,2),(0,2),(3,0),(4,1),(2,5),(6,1)]
    b=[beta*random.uniform(0.4,1) for _ in edges]; E=len(edges)
    nf=2
    fam=[[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(3)]+[0j]*4 for _ in range(nf)]
    cj=lambda a:[complex(z).conjugate() for z in a]
    d=lambda f:[f[y]-f[x] for (x,y) in edges]
    S=lambda f,g:[0.5*(f[x]*g[y]-g[x]*f[y]) for (x,y) in edges]
    pts=sphere(nz,nphi); P=[p for p,_ in pts]; w=[q for _,q in pts]; n=len(pts)
    # list of 4-direction jobs: (dirs list of (edgevector,axis))
    jobs=[]
    for i in range(nf):
        for j in range(nf):
            jobs.append(("D4",i,j,[(d(fam[i]),1),(cj(d(fam[i])),2),(cj(d(fam[j])),1),(d(fam[j]),2)]))
    Q=[0j]*E
    for f in fam: Q=[a+c for a,c in zip(Q,S(f,cj(f)))]
    rj=[("R",-1,-1,[(Q,3),(cj(Q),3)])]
    for i in range(nf):
        for j in range(nf):
            s=S(fam[i],fam[j]); rj.append(("R",i,j,[(s,3),(cj(s),3)]))
    alljobs=jobs+rj
    # nil matrices e^{A_e}-1
    tabs=[]
    for (kind,i,j,dirs) in alljobs:
        per=[]
        for e,(x,y) in enumerate(edges):
            A=mzero()
            for a,(v,k) in enumerate(dirs): A=madd(A,lift(eps(a,v[e]),J[k]))
            M=mexp(A); M=madd(M,mscal(-1,mid()))
            sub=[m for m in range(1,16) if kind=="D4" or m<4]
            def vec(sx,sy):
                return [sum(b[e]*sx[p]*sy[q]*M[p][q][m] for p in range(3) for q in range(3)) for m in sub]
            if x<3 and y<3: per.append(("ff",x,y,[[vec(P[a],P[c]) for c in range(n)] for a in range(n)]))
            elif x<3: per.append(("f",x,None,[vec(P[a],pin[y]) for a in range(n)]))
            else: per.append(("f",y,None,[vec(pin[x],P[a]) for a in range(n)]))
        tabs.append(per)
    # merge single-site tables
    def dot(a,c): return a[0]*c[0]+a[1]*c[1]+a[2]*c[2]
    one=[[1.0]*n for _ in range(3)]
    for e,(x,y) in enumerate(edges):
        if x<3 and y<3: continue
        v,pp=(x,pin[y]) if x<3 else (y,pin[x])
        for a in range(n): one[v][a]*=math.exp(b[e]*dot(P[a],pp))
    two={}
    for e,(x,y) in enumerate(edges):
        if x<3 and y<3: two[(x,y)]=[[math.exp(b[e]*dot(P[a],P[c])) for c in range(n)] for a in range(n)]
    single=[]
    for per in tabs:
        L=len(per[0][3][0][0])
        sg=[[[0j]*L for _ in range(n)] for _ in range(3)]
        for (t,x,_,tb) in per:
            if t=="f":
                for a in range(n): sg[x][a]=[p+q for p,q in zip(sg[x][a],tb[a])]
        ff={ (x,y):tb for (t,x,y,tb) in per if t=="ff"}
        single.append((sg,ff))
    acc=[0j]*len(alljobs); Z=0.0
    for a in range(n):
        for c in range(n):
            w2=w[a]*w[c]*one[0][a]*one[1][c]*two[(0,1)][a][c]
            pre=[[p+q+r for p,q,r in zip(sg[0][a],sg[1][c],ff[(0,1)][a][c])] for sg,ff in single]
            for g in range(n):
                W=w2*w[g]*one[2][g]*two[(1,2)][c][g]*two[(0,2)][a][g]
                Z+=W
                for q,(sg,ff) in enumerate(single):
                    h=[p1+p2+p3+p4 for p1,p2,p3,p4 in zip(pre[q],sg[2][g],ff[(1,2)][c][g],ff[(0,2)][a][g])]
                    if len(h)==3: acc[q]+=W*(h[2]+h[0]*h[1])
                    else:
                        # subset index m-1 ; bits 1,2,4,8
                        h1,h2,h12,h3,h13,h23,h123,h4,h14,h24,h124,h34,h134,h234,h1234=h
                        acc[q]+=W*(h1*h2*h3*h4+h12*h3*h4+h13*h2*h4+h14*h2*h3+h23*h1*h4+h24*h1*h3+h34*h1*h2+h12*h34+h13*h24+h14*h23+h123*h4+h124*h3+h134*h2+h234*h1+h1234)
    acc=[z/Z for z in acc]
    D4=sum(acc[:len(jobs)]); RQ=-acc[len(jobs)]; RS=-sum(acc[len(jobs)+1:])
    print("beta=%.2f twist=%.2f nodes=%d : R(Q,Qbar)=%.8f%+.0ei  sumR(S,Sbar)-sumD4W=%.8f%+.0ei   sumD4W=%.6f"%(beta,twist,n,RQ.real,RQ.imag,(RS-D4).real,(RS-D4).imag,D4.real))
t=time.time()
run(0.8,5,9,1.0); print("time %.0f"%(time.time()-t))
run(0.8,6,11,1.0); print("time %.0f"%(time.time()-t))
run(1.5,7,13,2.5); print("time %.0f"%(time.time()-t))
