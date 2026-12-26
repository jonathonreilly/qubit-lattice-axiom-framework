# Monte Carlo spot check (guide only, floating point, not a proof step) of the exact integrated identities
# behind Theorem 58: (198), the X_c(r) version with (199), and (196).
# Model: path 0-1-2-3-4, K=SU(2), pins at 0 and 4, observed free site 1, unobserved free sites 2,3.
import numpy as np, itertools, sys
mrng = np.random.default_rng(11)   # model: pins, couplings, profiles
N = int(sys.argv[1]) if len(sys.argv)>1 else 400000
bscale = float(sys.argv[2]) if len(sys.argv)>2 else 1.0
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)   # samples
s1 = np.array([[0,1],[1,0]],dtype=complex); s2 = np.array([[0,-1j],[1j,0]]); s3 = np.array([[1,0],[0,-1]],dtype=complex)
ax = {'a':-0.5j*s1,'b':-0.5j*s2,'c':-0.5j*s3}
def haar(n):
    v = rng.normal(size=(n,4)); v /= np.linalg.norm(v,axis=1)[:,None]
    g = np.empty((n,2,2),dtype=complex)
    g[:,0,0]=v[:,0]+1j*v[:,3]; g[:,0,1]=v[:,2]+1j*v[:,1]; g[:,1,0]=-v[:,2]+1j*v[:,1]; g[:,1,1]=v[:,0]-1j*v[:,3]
    return g
dag = lambda g: np.conj(np.swapaxes(g,-1,-2))
_r=rng; rng=mrng; pin0=haar(1); pin4=haar(1); rng=_r
q = [np.broadcast_to(pin0,(N,2,2)), haar(N), haar(N), haar(N), np.broadcast_to(pin4,(N,2,2))]
beta = [bscale*t for t in (0.9,0.8,1.0,0.7)]
M = [mrng.normal(size=(2,2))+1j*mrng.normal(size=(2,2)) for _ in range(4)]
E = range(4)
L = [dag(q[k]) for k in E]            # left factor q_x^{-1}
R = [q[k+1]@M[k] for k in E]          # right factor q_y M_e
RL= [dag(M[k])@dag(q[k+1]) for k in E] # for the holomorphic extension: tr(M^dag q_y^{-1} g^{-1} q_x)
def tr(x): return x[...,0,0]+x[...,1,1]
def vfun(k,g):   # holomorphic extension of beta*Re tr(q_x^{-1} g q_y M); g: (N,2,2) in SL(2,C), ginv supplied
    g_,ginv = g
    return beta[k]*0.5*(tr(L[k]@g_@R[k]) + tr(RL[k]@ginv@q[k]))
I2 = np.eye(2,dtype=complex)
v1 = [vfun(k,(I2,I2)) for k in E]
logw = np.real(sum(v1)); wgt = np.exp(logw-logw.max()); wgt/=wgt.sum()
Ex = lambda f: np.sum(wgt*f)
ess = 1.0/np.sum(wgt**2)
print("N=%d effective sample size %.0f" % (N,ess))
d1 = {p:[beta[k]*np.real(tr(L[k]@ax[p]@R[k])) for k in E] for p in 'abc'}
def dd(k,p,pp):
    return beta[k]*np.real(tr(L[k]@(0.5*(ax[p]@ax[pp]+ax[pp]@ax[p]))@R[k]))
d2 = {(p,pp):[dd(k,p,pp) for k in E] for p in 'abc' for pp in 'abc'}
X = lambda p,h: sum(h[k]*d1[p][k] for k in E)
H2 = lambda u,p,uu,pp: sum(u[k]*uu[k]*d2[(p,pp)][k] for k in E)
# profiles vanishing on O={0,1,4}
nprof=2
f = np.zeros((nprof,5),dtype=complex); f[:,2]=mrng.normal(size=nprof)+1j*mrng.normal(size=nprof); f[:,3]=mrng.normal(size=nprof)+1j*mrng.normal(size=nprof)
u = f[:,1:]-f[:,:-1]
S = lambda F,G: 0.5*(F[:-1]*G[1:]-G[:-1]*F[1:])
Q = sum(S(f[i],np.conj(f[i])) for i in range(nprof)); qf = np.imag(Q); assert np.abs(np.real(Q)).max()<1e-14
YC = sum(X('a',u[i])*X('b',np.conj(u[i])) + H2(u[i],'a',np.conj(u[i]),'b') for i in range(nprof)); Yc = np.imag(YC)
# (198) against tests of the observed spin q_1
for name,Z in [("Re tr(q1 N1)",np.real(tr(q[1]@M[0]))),("(Im tr(q1 N2))^2",np.imag(tr(q[1]@M[2]))**2),("Re tr(q0^-1 q1 M3)^3",np.real(tr(L[0]@q[1]@M[3]))**3)]:
    lhs = Ex(Yc*Z); rhs = Ex(X('c',qf)*Z)
    # crude MC standard error of the difference
    dlt = (Yc-X('c',qf))*Z; se = np.sqrt(np.sum(wgt**2*(dlt-Ex(dlt))**2))
    print("(198) test %-22s  E[Y_c Z]=% .5f  E[X_c(q) Z]=% .5f  diff=% .2e  (se %.1e)" % (name,lhs,rhs,lhs-rhs,se))
# X_c(r) version with (199)
for trial in range(2):
    r = mrng.normal(size=4)
    lhs = Ex(Yc*X('c',r))
    corr = sum(qf[k]*r[k]*(d2[('a','a')][k]+d2[('b','b')][k]-d2[('c','c')][k]) for k in E)
    rhs = Ex(X('c',qf)*X('c',r)) + Ex(corr)
    wrong = Ex(X('c',qf)*X('c',r)) - Ex(corr)
    dlt = Yc*X('c',r)-X('c',qf)*X('c',r)-corr; se = np.sqrt(np.sum(wgt**2*(dlt-Ex(dlt))**2))
    print("(199) r#%d  E[Y_c X_c(r)]=% .5f  E[X_c(q)X_c(r)]+E[D_c X_c(r)]=% .5f  diff=% .2e (se %.1e) | with the opposite sign of (199): % .5f" % (trial,lhs,rhs,lhs-rhs,se,wrong))
# (196): sum_ij D^4 W(0)[u_i a, conj u_i b, conj u_j a, u_j b] = -R_c(q,q) + sum_ij R_c(S_ij, conj S_ij)
def expm2(A):  # traceless 2x2 complex, vectorized closed form; returns (exp A, exp -A)
    mu2 = -(A[...,0,0]*A[...,1,1]-A[...,0,1]*A[...,1,0])
    mu = np.sqrt(mu2+0j); ch = np.cosh(mu); 
    with np.errstate(invalid='ignore',divide='ignore'):
        sh = np.where(np.abs(mu)>1e-12, np.sinh(mu)/mu, 1.0)
    return ch[...,None,None]*I2 + sh[...,None,None]*A, ch[...,None,None]*I2 - sh[...,None,None]*A
def Wof(coefs):   # coefs: list of (edge-vector (4,), axis letter); A_e = sum coef_e * axis
    tot = np.zeros(N,dtype=complex)
    for k in E:
        A = sum(cv[k]*ax[p] for cv,p in coefs)
        tot += vfun(k,expm2(np.broadcast_to(A,(N,2,2)) if np.ndim(A)==2 else A)) - v1[k]
    return Ex(np.exp(tot))
def D4(dirs,h):
    tot=0.0
    for sg in itertools.product((1,-1),repeat=4):
        tot += np.prod(sg)*Wof([(sg[m]*h*dirs[m][0],dirs[m][1]) for m in range(4)])
    return tot/(2*h)**4
Rc = lambda hh,kk: -(Ex(H2(hh,'c',kk,'c')) + Ex(X('c',hh)*X('c',kk)))
rhs196 = -Rc(qf,qf) + sum(Rc(S(f[i],f[j]),np.conj(S(f[i],f[j]))) for i in range(nprof) for j in range(nprof))
for h in (0.2,0.1):
    lhs196 = sum(D4([(u[i],'a'),(np.conj(u[i]),'b'),(np.conj(u[j]),'a'),(u[j],'b')],h) for i in range(nprof) for j in range(nprof))
    print("(196) h=%.2f  LHS (finite differences of W)=% .5f%+.5fi   RHS=% .5f%+.5fi" % (h,lhs196.real,lhs196.imag,np.real(rhs196),np.imag(rhs196)))
# pieces of the final step: E X_p(h)^2 = -E H_2(hp,hp) for h=d theta, theta=0 on pins
th = np.zeros(5); th[1:4]=mrng.normal(size=3); hh = th[1:]-th[:-1]
for p in 'abc':
    print("gauge identity axis %s: E X_p(dtheta)^2=% .5f   -E H_2=% .5f" % (p,Ex(X(p,hh)**2),-Ex(H2(hh,p,hh,p))))
