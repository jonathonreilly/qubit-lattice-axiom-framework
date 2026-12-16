"""Finite diagnostics, not verification of CP24."""
import numpy as np

# A true Perron-normalized positive matrix on a finite state space.
a=np.array([[6.,1.,2.,1.],[1.,5.,1.,2.],[2.,1.,7.,1.],[1.,2.,1.,4.]])
r,v=np.linalg.eigh(a); r=r[-1]; psi=np.abs(v[:,-1])
R=a/r; pi=psi**2; P=R*psi[None,:]/psi[:,None]
J=pi[:,None]*P
assert np.allclose(J,J.T) and np.allclose(P.sum(1),1)
lam,U=np.linalg.eigh(R)
B=np.diag([1.,0.,1.,0.]); b=np.linalg.norm(B@R@B,2)
for rho in [.2,.4,.8]:
    V=U[:,lam>=rho]; assert np.linalg.norm(V.T@B@V,2)<=b/rho+1e-12
# Symmetric crossing indicator, including indefinite marked matrix.
C=np.array([[0.,1.,0.,1.],[1.,0.,1.,0.],[0.,1.,0.,0.],[1.,0.,0.,0.]])
f=(np.array([1.,2.,-1.,-2.])+1j*np.array([0.,1.,-2.,0.]))
f/=np.sqrt(np.sum(pi*abs(f)**2))
e=np.real(np.vdot(f,pi*(f-P@f)))
lhs=np.sum(J*C*abs(f[:,None])**2)
rhs=np.real(np.vdot(f,pi*((P*C)@f)))+.5*np.sum(J*C*abs(f[:,None]-f[None,:])**2)
assert np.isclose(lhs,rhs)
assert lhs<=np.linalg.norm(R*C,2)+e+1e-12

# Same restricted row comparison.
rng=np.random.default_rng(24)
for k in [1,3,7]:
    beta=9.; b=.2
    x=rng.normal(size=k)*b/4; xp=rng.normal(size=k)*b/4
    y=rng.uniform(-2*b,2*b,size=(100,k))
    x=np.clip(x,-b,b); xp=np.clip(xp,-b,b)
    q=np.exp(-beta*np.sum((y-x)**2,1)/2); qp=np.exp(-beta*np.sum((y-xp)**2,1)/2)
    q/=q.sum(); qp/=qp.sum()
    assert np.max(abs(np.log(q/qp)))<=9*beta*k*b*b+1e-12
# Actual symmetric conditional restricted projection, min-row argument.
G=[[0,1],[3]]; Q=np.zeros_like(P)
for S in G:
    for i in S: Q[i,S]=pi[S]/pi[S].sum()
overlap=min(np.minimum(P[i],P[j]).sum() for S in G for i in S for j in S)
assert np.allclose(Q@Q,Q) and np.allclose(pi[:,None]*Q,(pi[:,None]*Q).T)
bad=pi[2]*abs(f[2])**2
assert np.sum(pi*abs(f-Q@f)**2)<=bad+4*e/overlap+1e-12
# Regulated massless constant spatial mode, independently conditioned sites.
for n in [8,16,32]:
    m=n**-2; N=n**3; k=n
    erasure=k*np.sqrt(m*m*(m*m+4))/(N*(6+m*m))
    assert erasure<n**-4
    assert n*m<.2
print("CP24 finite band, marked row, restricted cap and massless checks passed.")
