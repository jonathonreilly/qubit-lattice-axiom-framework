"""Finite diagnostic for CL24. No proof verification."""
import numpy as np
T=np.array([[.60,.15,.25],[.15,.75,.10],[.25,.10,.65]])
assert np.linalg.eigvalsh(T).min()>0 and np.allclose(T.sum(1),1)
n=3; l=2
pi=np.ones(n)/n
# An asymmetric two-step cylinder mark.
g=np.zeros((n,n,n))
g[0,:,1]=.25; g[1,2,0]=.5; g[2,1,1]=.1
path=T[:,:,None]*T[None,:,:]
H=np.sum(path*g,axis=1)
assert not np.allclose(H,H.T) and np.all(H<=T@T+1e-14)
p=np.linalg.norm(H,2)
for j in [2,8,32]:
    q=np.trace(np.linalg.matrix_power(H@H.T,j))/np.trace(np.linalg.matrix_power(T,2*j*l))
    assert q**(1/(2*j))<=n**(1/(2*j))*p+1e-14
    if j==32: assert np.isclose(q**(1/(2*j)),p,rtol=.02)
for w in [np.array([1.,1.,1.]),np.array([1.,-1.,.3]),np.array([1j,1.,-.4])]:
    f=w/np.sqrt(np.mean(abs(w)**2))
    I=np.sum(pi[:,None,None]*abs(f[:,None,None])**2*path*g)
    e=np.real(np.vdot(f,pi*(f-T@f)))
    b=g.max()
    assert I<=p+np.sqrt(2*l*e*b*I)+1e-14
    assert I<=2*p+2*l*e*b+1e-14
# Uniform rarity and distinct low-vacuum diagonal even at positive compact transfer.
p0=1e-4; lam=1-1e-8; w=np.array([.75,.25])
S=lam*np.eye(2)+(1-lam)*np.tile(w,(2,1))
D=np.array([p0/4,p0])
f=np.array([np.sqrt(w[1]/w[0]),-np.sqrt(w[0]/w[1])])
assert np.isclose(np.dot(w,f),0)
assert np.isclose(np.dot(w,abs(f)**2*D)-np.dot(w,D),3*p0/8)
print("CL24 non-symmetric block singular trace roots, endpoint tilt and coupled rare-state control passed.")
