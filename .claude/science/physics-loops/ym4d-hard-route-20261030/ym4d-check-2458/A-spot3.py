# Deterministic quadrature check (guide only, floating point) of identity (196) and of the gauge identity,
# on the chain 0-1-2-3 with K=SU(2), pins at 0 and 3, free sites 1,2.
import numpy as np, itertools, sys, time
mrng = np.random.default_rng(5)
bscale = float(sys.argv[1]) if len(sys.argv)>1 else 0.5
nxi = int(sys.argv[2]) if len(sys.argv)>2 else 24
nt  = int(sys.argv[3]) if len(sys.argv)>3 else 12
hs  = float(sys.argv[4]) if len(sys.argv)>4 else 1.0   # scale of the finite-difference steps
s1 = np.array([[0,1],[1,0]],dtype=complex); s2 = np.array([[0,-1j],[1j,0]]); s3 = np.array([[1,0],[0,-1]],dtype=complex)
ax = {'a':-0.5j*s1,'b':-0.5j*s2,'c':-0.5j*s3}
I2 = np.eye(2,dtype=complex)
def su2_from_quat(v):
    g = np.empty(v.shape[:-1]+(2,2),dtype=complex)
    g[...,0,0]=v[...,0]+1j*v[...,3]; g[...,0,1]=v[...,2]+1j*v[...,1]; g[...,1,0]=-v[...,2]+1j*v[...,1]; g[...,1,1]=v[...,0]-1j*v[...,3]
    return g
# product rule on S^3 in Hopf coordinates: x0+i x3 = sqrt(1-t) e^{i xi1}, x2+i x1 = sqrt(t) e^{i xi2}; Haar = dt dxi1 dxi2/(4 pi^2)
tn, tw = np.polynomial.legendre.leggauss(nt); tn = 0.5*(tn+1); tw = 0.5*tw
xi = 2*np.pi*np.arange(nxi)/nxi
T,X1,X2 = np.meshgrid(tn,xi,xi,indexing='ij'); Wt = np.broadcast_to(tw[:,None,None],T.shape)/nxi**2
quat = np.stack([np.sqrt(1-T)*np.cos(X1), np.sqrt(T)*np.sin(X2), np.sqrt(T)*np.cos(X2), np.sqrt(1-T)*np.sin(X1)],axis=-1).reshape(-1,4)
G = su2_from_quat(quat); wq = Wt.reshape(-1); n = len(wq)
print("nodes per SU(2):",n," weight sum:",wq.sum())
dag = lambda g: np.conj(np.swapaxes(g,-1,-2))
v = mrng.normal(size=(2,4)); v/=np.linalg.norm(v,axis=1)[:,None]; pin0,pin3 = su2_from_quat(v)
beta = [bscale*t for t in (0.9,0.8,1.0)]
M = [mrng.normal(size=(2,2))+1j*mrng.normal(size=(2,2)) for _ in range(3)]
def expm2(A):
    mu = np.sqrt(-(A[0,0]*A[1,1]-A[0,1]*A[1,0])+0j)
    sh = np.sinh(mu)/mu if abs(mu)>1e-14 else 1.0
    return np.cosh(mu)*I2+sh*A, np.cosh(mu)*I2-sh*A
def Zof(A):   # A: list of three traceless complex 2x2 matrices (edge twists); holomorphic extension of beta Re tr
    g0,g0i = expm2(A[0]); g1,g1i = expm2(A[1]); g2,g2i = expm2(A[2])
    tr = lambda x: x[...,0,0]+x[...,1,1]
    a = np.exp(beta[0]*0.5*(tr(dag(pin0)@g0@G@M[0]) + tr(dag(M[0])@dag(G)@g0i@pin0)))        # function of q1
    b = np.exp(beta[2]*0.5*(tr(dag(G)@g2@pin3@M[2]) + tr(dag(M[2])@dag(pin3)@g2i@G)))        # function of q2
    # K(q1,q2) = exp( beta1/2 [ tr(q1^dag g1 q2 M1) + tr(M1^dag q2^dag g1^-1 q1) ] )
    A1 = (dag(G)@g1).reshape(n,4)                      # [q1^dag g1]_{alpha gamma}
    B1 = np.swapaxes(G@M[1],-1,-2).reshape(n,4)        # [q2 M1]_{gamma alpha} stored as (alpha,gamma)
    A2 = np.swapaxes(g1i@G,-1,-2).reshape(n,4)         # [g1^-1 q1]_{gamma alpha} stored as (alpha,gamma)
    B2 = (dag(M[1])@dag(G)).reshape(n,4)               # [M1^dag q2^dag]_{alpha gamma}
    wb = wq*b; tot = 0j
    for s in range(0,n,768):
        K = np.exp(beta[1]*0.5*(A1[s:s+768]@B1.T + A2[s:s+768]@B2.T))
        tot += np.sum((wq[s:s+768]*a[s:s+768])*(K@wb))
    return tot
t0=time.time(); Z0 = Zof([0*I2]*3); print("Z(0)=",Z0," (%.1fs per evaluation)"%(time.time()-t0))
Wof = lambda coefs: Zof([sum(cv[k]*ax[p] for cv,p in coefs) for k in range(3)])/Z0
# sanity: W((h'+d f) p) = W(h' p) for real f vanishing on pins (exact gauge identity)
fr = np.array([0,0.7,-0.4,0]); hprime = np.array([0.3,-0.2,0.5])
print("gauge invariance check W((h'+df)c) - W(h'c):", Wof([(hprime+fr[1:]-fr[:-1],'c')])-Wof([(hprime,'c')]))
nprof = 2
f = np.zeros((nprof,4),dtype=complex); f[:,1]=mrng.normal(size=nprof)+1j*mrng.normal(size=nprof); f[:,2]=mrng.normal(size=nprof)+1j*mrng.normal(size=nprof)
u = f[:,1:]-f[:,:-1]
S = lambda F,Gg: 0.5*(F[:-1]*Gg[1:]-Gg[:-1]*F[1:])
Q = sum(S(f[i],np.conj(f[i])) for i in range(nprof)); qf = np.imag(Q)
def Dk(dirs,h):
    k=len(dirs); tot=0j
    for sg in itertools.product((1,-1),repeat=k):
        tot += np.prod(sg)*Wof([(sg[m]*h*np.asarray(dirs[m][0]),dirs[m][1]) for m in range(k)])
    return tot/(2*h)**k
def rich(fun,h):   # Richardson for central differences
    return (4*fun(h)-fun(2*h))/3
t0=time.time()
lhs = sum(rich(lambda h: Dk([(u[i],'a'),(np.conj(u[i]),'b'),(np.conj(u[j]),'a'),(u[j],'b')],h),0.06*hs) for i in range(nprof) for j in range(nprof))
D2 = lambda hh,kk: rich(lambda h: Dk([(hh,'c'),(kk,'c')],h),0.03*hs)
Rc = lambda hh,kk: -D2(hh,kk)
t1 = -Rc(qf,qf); t2 = sum(Rc(S(f[i],f[j]),np.conj(S(f[i],f[j]))) for i in range(nprof) for j in range(nprof))
print("(196)  LHS sum_ij D^4W[u_i a, conj u_i b, conj u_j a, u_j b] = % .8f %+.2ei" % (lhs.real,lhs.imag))
print("(196)  RHS -R_c(q,q) + sum_ij R_c(S_ij, conj S_ij)           = % .8f %+.2ei   (terms % .8f, % .8f)" % ((t1+t2).real,(t1+t2).imag,t1.real,t2.real))
print("time %.0fs"%(time.time()-t0))
