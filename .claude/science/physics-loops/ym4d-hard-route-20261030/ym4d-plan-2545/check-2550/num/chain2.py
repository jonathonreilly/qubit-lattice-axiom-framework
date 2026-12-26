# G3, continued.
# (a) weight of the harmonic one-forms on the torus (circle links are not simply connected, unlike SU(2)=S^3).
# (b) a genuine cut: m=4, box = layers 1,2 with layer 3 frozen; only scalar operator + box problems are needed for (K9).
# (c) two links per layer with a plaquette-like term cos(t1+t2): V acts as a matrix inside a layer; (K14) by CG.
import numpy as np, sys
sys.path.insert(0,sys.argv[1])
import importlib.util
spec=importlib.util.spec_from_file_location('chainlib',sys.argv[1]+'/chain.py')
src=open(sys.argv[1]+'/chain.py').read().split("allok=True")[0]
ns={}; exec(compile(src,'chainlib','exec'),ns)
ops,oneform,dmat,setup=ns['ops'],ns['oneform'],ns['dmat'],ns['setup']
from scipy.linalg import eigh, solve
print("(a) harmonic one-forms on the circle chain")
for beta,R in ((3.0,np.pi),(8.0,np.pi),(8.0,0.0)):
    m,n=3,31; th,rho,A,Le,H,U=ops(m,n,beta,0.0,R); N=n*n; sq=np.sqrt(rho)
    b=np.zeros(2*N); b[:N]=np.sqrt(beta)*np.cos(th[1])*sq
    W=oneform(Le,H); lam,E=np.linalg.eigh(W)
    null=np.abs(lam)<1e-7; wt=((E[:,null].T@b)**2).sum()
    print("  beta=%.0f R=%.2f: dimension of the null space of W = %d (b_1 of the torus = 2), next eigenvalue %.4g, weight of the source b on it = %.2e, |b|^2 = %.3f"%(beta,R,null.sum(),np.sort(np.abs(lam))[null.sum()],wt,b@b))
print("(b) m=4, r=2")
def cut(beta,R,n=17,r=2):
    m=4; k=3; g=2*np.pi*np.arange(n)/n
    T=np.meshgrid(g,g,g,indexing='ij'); T=[t.ravel() for t in T]; N=n**3
    th=[np.zeros(N)]+T+[np.full(N,R)]
    l=beta*sum(np.cos(th[i+1]-th[i]) for i in range(m)); rho=np.exp(l-l.max()); rho/=rho.sum(); sq=np.sqrt(rho)
    D1=dmat(n); I=np.eye(n); Le=np.zeros((N,N))
    for a in range(k):
        M=np.eye(1)
        for b in range(k): M=np.kron(M,D1 if a==b else I)
        gl=beta*(-np.sin(th[a+1]-th[a])+np.sin(th[a+2]-th[a+1])); M[np.diag_indices(N)]-=0.5*gl
        Le+=(M.T@M)/beta
    F=beta*np.sin(th[1]); F-=rho@F; var=rho@F**2
    lam,E=np.linalg.eigh(Le); a2=(E.T@(F*sq))**2
    er=2-2*np.cos(np.pi/(2*r)); gam=1/r**2; theta=er+gam; Ph=a2[lam>=theta].sum()
    tot=0; sup=np.zeros(2); I2=np.eye(n)
    idx=np.arange(N).reshape(n,n,n)
    for o in range(n):
        ii=idx[:,:,o].ravel(); w=rho[ii]; mu=w.sum(); s2=np.sqrt(w/mu); nb=n*n
        Lz=np.zeros((nb,nb))
        for a in range(2):
            M=np.kron(D1,I2) if a==0 else np.kron(I2,D1)
            gl=beta*(-np.sin(th[a+1][ii]-th[a][ii])+np.sin(th[a+2][ii]-th[a+1][ii])); M=M-0.5*np.diag(gl); Lz+=M.T@M/beta
        c=[np.cos(th[e+1][ii]-th[e][ii]) for e in range(3)]
        Hz=np.zeros((2,2,nb)); Hz[0,0]=c[0]+c[1]; Hz[1,1]=c[1]+c[2]; Hz[0,1]=Hz[1,0]=-c[1]
        Uz=np.array([2-c[0]-c[1],2-c[1]-c[2]])
        Wz=oneform(Lz,Hz)+gam*np.eye(2*nb); bz=np.zeros(2*nb); bz[:nb]=np.sqrt(beta)*np.cos(th[1][ii])*s2
        tot+=mu*(bz@solve(Wz,bz,assume_a='pos'))
        pz=solve(Wz+np.diag(np.maximum(Uz-gam/2,0).ravel()),bz,assume_a='pos').reshape(2,nb)
        good=s2**2>1e-7*(s2**2).max(); sup=np.maximum(sup,(np.abs(pz)/s2*good).max(axis=1)/np.sqrt(beta))
    print("  beta=%.1f R=%.2f: Var/beta=%.3f lam_1=%.4f | theta=%.3f P_high=%.4f <= 2 P_box=%.4f : %s | sup|p_k|/M=%s (Green 2/3, 1/3)"%(beta,R,var/beta,lam[1],theta,Ph,2*tot,Ph<=2*tot,np.round(sup,3)))
for beta in (1.0,2.5):
    for R in (0.0,2.8,np.pi): cut(beta,R)
print("(c) two links per layer, plaquette-like coupling, m=3, box = both layers")
def two(beta,R,ph,v,n=15,r=2):
    gam=1/r**2; g=2*np.pi*np.arange(n)/n
    t=np.meshgrid(g,g,g,g,indexing='ij')       # order: layer1 link1, layer1 link2, layer2 link1, layer2 link2
    x=np.array([0.0,ph]); L=[[None,None],[t[0],t[1]],[t[2],t[3]],[R[0]+0*t[0],R[1]+0*t[0]]]; L[0]=[x[0]+0*t[0],x[1]+0*t[0]]
    l=0
    for e in range(3):
        for i in range(2): l=l+np.cos(L[e+1][i]-L[e][i])
    for k in (1,2): l=l+np.cos(L[k][0]+L[k][1])
    l=beta*l; rho=np.exp(l-l.max()); rho/=rho.sum(); sq=np.sqrt(rho); D1=dmat(n)
    gl=[]
    for k in (1,2):
        for i in range(2): gl.append(beta*(-np.sin(L[k][i]-L[k-1][i])+np.sin(L[k+1][i]-L[k][i])-np.sin(L[k][0]+L[k][1])))
    def dd(f,a): return np.moveaxis(np.tensordot(D1,f,axes=(1,a)),0,a)
    def Le(f):
        s=0
        for a in range(4):
            q=dd(f,a)-0.5*gl[a]*f; s=s+(-dd(q,a)-0.5*gl[a]*q)
        return s/beta
    C=[[np.cos(L[e+1][i]-L[e][i]) for i in range(2)] for e in range(3)]; P=[None,np.cos(L[1][0]+L[1][1]),np.cos(L[2][0]+L[2][1])]
    # V=(U-gam/2)_+ per layer, U = diag(temporal deficits) + neg part of plaquette Hessian = (-P)_+ [[1,1],[1,1]]
    V=[]
    for k in (1,2):
        a=[2-C[k-1][i]-C[k][i] for i in range(2)]; w=np.maximum(-P[k],0)
        A11,A22,A12=a[0]+w-gam/2,a[1]+w-gam/2,w; tr=(A11+A22)/2; df=(A11-A22)/2; rt=np.sqrt(df**2+A12**2)+1e-300
        e1,e2=tr+rt,tr-rt; p1,p2=np.maximum(e1,0),np.maximum(e2,0); s=(p1+p2)/2; dl=(p1-p2)/2
        V.append((s+dl*df/rt,s-dl*df/rt,dl*A12/rt))
    def app(p,withV=True):
        o=[]
        for k in (1,2):
            for i in range(2):
                f=p[2*(k-1)+i]; z=Le(f)+(C[k-1][i]+C[k][i]+gam)*f+P[k]*(p[2*(k-1)]+p[2*(k-1)+1])
                other=p[2*(2-k)+i]; z=z-C[1][i]*other
                if withV:
                    v11,v22,v12=V[k-1]; z=z+(v11 if i==0 else v22)*f+v12*p[2*(k-1)+1-i]
                o.append(z)
        return np.array(o)
    b=np.zeros((4,)+t[0].shape)
    for i in range(2): b[i]=np.sqrt(beta)*v[i]*np.cos(L[1][i]-x[i])*sq
    def cg(A,b,tol=1e-10,it=6000):
        y=np.zeros_like(b); r_=b-A(y); p=r_.copy(); rs=(r_*r_).sum(); r0=rs
        for j in range(it):
            q=A(p); al=rs/(p*q).sum(); y+=al*p; r_-=al*q; rn=(r_*r_).sum()
            if rn<tol**2*r0: break
            p=r_+rn/rs*p; rs=rn
        return y,j
    M=np.sqrt(beta)*np.linalg.norm(v)
    p,j=cg(lambda z:app(z),b); good=rho>1e-6*rho.max()
    amp=[np.sqrt((p[2*k]**2+p[2*k+1]**2))/sq for k in (0,1)]; sup=[(a*good).max()/M for a in amp]
    y,j2=cg(lambda z:app(z,False),b); Y=(b*y).sum()
    F=beta*sum(v[i]*np.sin(L[1][i]-x[i]) for i in range(2)); F=F-(rho*F).sum(); var=(rho*F**2).sum()
    print("  beta=%.1f R=%s x2=%.2f v=%s: sup|p_k|/M=%s (<=1; Green 2/3,1/3)  <b,p>/M^2=%.4f (<=1)  Y_z=%.4f <= Var=%.4f : %s   [CG %d,%d]"%(beta,np.round(R,2),ph,v,np.round(sup,3),(b*p).sum()/M**2,Y,var,Y<=var,j,j2))
two(1.5,(0.0,0.0),0.0,(1.0,1.0)); two(1.5,(np.pi,0.0),0.0,(1.0,-1.0)); two(1.5,(np.pi,np.pi),np.pi,(1.0,1.0)); two(2.5,(2.8,-1.0),2.5,(1.0,0.3))
