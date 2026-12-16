"""Finite diagnostics for VT23, not analytic or independent proof verification."""
from fractions import Fraction as F
import numpy as np

# Actual rational adjacent-cube cost interval bounds.
assert F(4)*F(8,5)/(F(4)+F(8,5)) == F(8,7)
assert 1+F(8,45) > F(8,7)
assert F(3,2)>F(8,7)

# Distinct V, D, J from a noncommuting positive transfer and multiplication.
A=np.array([[.84,.12,.04],[.12,.58,.07],[.04,.07,.34]])
w,U=np.linalg.eigh(A)
assert np.min(w)>0
As=(U*np.sqrt(w))@U.T
R=np.diag([.11,.5,.29]); D=R@A@R; V=R@A; J=As@R@R@As
assert np.max(np.abs(np.linalg.eigvalsh(J)-np.linalg.eigvalsh(D)))<1e-13
mp=np.linalg.matrix_power; tr=np.trace
for u in (6,13):
    for ell in range(1,u):
        x=tr(V.T@mp(D,ell-1)@V@mp(A,u-ell-1))
        y=tr(mp(J,ell)@mp(A,u-ell))
        z=tr(R@R@mp(A@R@R,ell-1)@mp(A,u-ell+1))
        assert np.isclose(x,y,rtol=1e-12,atol=1e-16)
        assert np.isclose(x,z,rtol=1e-12,atol=1e-16)
        assert y <= tr(mp(D,u))**(ell/u)*tr(mp(A,u))**(1-ell/u)+1e-15
print("adjacent cost and noncommuting tube/common-period Holder: pass")

# Exact Fourier covariance on the actual massive (m=1/n²) scalar torus.
def covariances(n,u,ell,curl=False):
    q=4*np.sin(np.pi*np.fft.fftfreq(n))**2
    qx=q[:,None,None]; qy=q[None,:,None]; qz=q[None,None,:]
    energy=2*np.arcsinh(np.sqrt(n**-4+qx+qy+qz)/2)
    weight=(qx+qy if curl else qx)/(2*np.sinh(energy))
    den=-np.expm1(-u*energy)
    c=np.array([np.mean(weight*np.exp(-j*energy)) for j in range(ell)])
    dif=np.array([np.mean(weight*(np.exp(-(u-j)*energy)+np.exp(-(u+j)*energy))/den) for j in range(ell)])
    idx=np.abs(np.arange(ell)[:,None]-np.arange(ell)[None,:])
    return c[idx],(c+dif)[idx]

vals=[]; ell=3
for n in (8,16,32,64):
    C,P=covariances(n,2*n,ell)
    assert np.linalg.eigvalsh(C)[-1] <= 1/3+1e-12
    assert np.linalg.eigvalsh(P)[-1] <= 1/3+1e-12
    dd=np.max(np.abs(P-C))
    vals.append(n**4*dd)
    gc=np.linalg.det(np.eye(ell)-2*C)**(-.5)
    gp=np.linalg.det(np.eye(ell)-2*P)**(-.5)
    assert abs(gc-gp)<=3**(ell/2)*3*ell**2*dd*(1+1e-10)
# Fixed-aspect finite diagnostic only; proof in text establishes n^(-4).
assert max(vals)<1
print("scalar determinant finite-size n^-4 diagnostic: pass")

# Untamed sign flip fails for the Maxwell curl, even on a short tube
# at finite large n. For t=1, covariance eigenvalue above 1/2 means divergence.
n=32; u=2*n; ell=24
C,P=covariances(n,u,ell,curl=True)
for X in (C,P):
    eigmax=np.linalg.eigvalsh(X)[-1]
    assert .5<eigmax<=2/3+1e-12, eigmax
    assert np.linalg.eigvalsh(np.eye(ell)-2*X)[0]<0
    assert np.linalg.eigvalsh(np.eye(ell)-1.4*X)[0]>0
E0=2*np.arcsinh(1/(2*n*n))
assert n*E0<.04 and 1/(1-np.exp(-u*E0))>8
print("untamed curl divergence, tamed curl and massless zero-mode heat: pass")
