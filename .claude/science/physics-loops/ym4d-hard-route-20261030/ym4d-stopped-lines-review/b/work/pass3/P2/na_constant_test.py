# Sharper constant for Lemma NA: 2 in place of 2d.
#   sum_{j<=k}(1-w_{1,j}) <= 2 sum_{i<=k d}(1-w_{rho,i})
# (i) F(M) = M M^*/|M| (Hilbert-Schmidt norm) on complex h x d matrices is sqrt(2)-Lipschitz:
#     check the largest singular value of its derivative at random and at special points,
#     and the matrix inequality 4 diag(p) - 3 p p^T <= 2 for probability vectors p.
# (ii) repeat the two earlier exact tests with the constant 2 (same sources, constant replaced).
import numpy as np, sys, os
here=os.path.dirname(os.path.abspath(__file__))
rng=np.random.default_rng(1)
def F(M): return M@M.conj().T/np.linalg.norm(M)
def dnorm(M):
    h,d=M.shape; M=M/np.linalg.norm(M); cols=[]
    for i in range(h):
        for j in range(d):
            for c in (1,1j):
                N=np.zeros((h,d),complex); N[i,j]=c
                t=np.real(np.vdot(M,N)); D=N@M.conj().T+M@N.conj().T-t*(M@M.conj().T)
                cols.append(np.concatenate([D.real.ravel(),D.imag.ravel()]))
    return np.linalg.svd(np.array(cols).T,compute_uv=False)[0]
best=0
for h,d in [(1,1),(2,1),(2,2),(4,2),(3,3),(6,3),(9,3)]:
    b=0
    for t in range(300):
        M=rng.normal(size=(h,d))+1j*rng.normal(size=(h,d))
        if t%3==1: M=M*np.exp(rng.normal(size=(h,1))*2)
        if t%3==2:
            u,s,v=np.linalg.svd(M,full_matrices=False); s=rng.dirichlet(np.full(len(s),0.4)); M=(u*np.sqrt(s))@v
        b=max(b,dnorm(M))
    best=max(best,b); print('h',h,'d',d,'largest derivative norm %.6f'%b)
pp=0
for t in range(200000):
    n=rng.integers(2,7); p=rng.dirichlet(np.full(n,rng.choice([0.2,0.5,1,3])))
    if t<20000: pp=max(pp,np.linalg.eigvalsh(4*np.diag(p)-3*np.outer(p,p))[-1])
print('largest eigenvalue of 4 diag(p) - 3 p p^T: %.6f (claim <= 2)'%pp)
print('sup of the derivative norm %.6f, sqrt(2) = %.6f'%(best,2**.5)); sys.stdout.flush()
r=0
for t in range(100000):
    h,d=[(2,1),(2,2),(4,2),(6,3)][t%4]
    A=rng.normal(size=(h,d))+1j*rng.normal(size=(h,d)); B=A*rng.normal()+(rng.normal(size=(h,d))+1j*rng.normal(size=(h,d)))*rng.exponential(1)
    r=max(r,np.linalg.norm(F(A)-F(B))/np.linalg.norm(A-B))
print('largest difference quotient on random pairs %.6f'%r); sys.stdout.flush()
for name in ['na_symmetry_test.py','z2_rest_test.py']:
    src=open(os.path.join(here,name)).read(); assert src.count('rhs=2*d*(')==1
    print('---',name,'with constant 2'); exec(compile(src.replace('rhs=2*d*(','rhs=2*('),name,'exec'),{'__name__':'x'})
