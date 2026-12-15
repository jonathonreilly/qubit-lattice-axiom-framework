"""Deterministic Gaussian controls for gaussian8.md. No Wilson limit."""
from math import pi
import numpy as np

def modes(n, m):
    ax = np.fft.fftfreq(n)
    f = np.stack(np.meshgrid(ax, ax, ax, indexing='ij'), axis=-1)
    e = 2*np.arcsinh(np.linalg.norm(np.sin(np.pi*f), axis=-1))
    e[0, 0, 0] = 1.
    v = 1/(2*np.sinh(e)*np.tanh(m*e))
    r = 1/np.cosh(m*e)
    v[0, 0, 0] = r[0, 0, 0] = 0.
    return f, e, v, r

def logdet(x):
    sign, logd = np.linalg.slogdet(x)
    assert sign == 1
    return logd

n, m = 8, 4
g = np.array([4, 2, 1])
f, e, v, r = modes(n, m)
theta = 2*pi*(f@g)
cost = .5*np.log1p(np.sin(theta/2)**2/np.sinh(m*e)**2).sum()
# Project off the spatial constant at both times explicitly.
forward = np.roll(np.eye(n), 1, axis=1)
lap = 2*np.eye(n)-forward-forward.T
N = n**3
spatial = sum(np.kron(np.eye(n**i), np.kron(lap, np.eye(n**(2-i)))) for i in range(3))
vals, basis = np.linalg.eigh(spatial)
basis = basis[:, 1:]
tshift = np.roll(np.eye(2*m), 1, axis=1)
inv = np.linalg.inv((vals[1:, None, None]+2)*np.eye(2*m)-tshift-tshift.T)
local, cross = inv[:, 0, 0], inv[:, 0, m]
C = (basis*local)@basis.T
D = (basis*cross)@basis.T
assert np.allclose(np.fft.ifftn(v).real.ravel(), C[0])
assert np.allclose(np.fft.ifftn(v*r).real.ravel(), D[0])
indices = np.roll(np.arange(N).reshape((n,)*3), g, axis=(0, 1, 2)).ravel()
Z = (basis.T@D[:, indices]@basis)/np.sqrt(np.outer(local, local))
R = np.diag(cross/local)
mid = (R+Z)/2
direct = .5*(logdet(np.eye(N-1)-mid.T@mid)-logdet(np.eye(N-1)-R.T@R))
assert abs(direct-cost) < 1.e-10
print("shifted Gaussian negative log affinity %.8f" % cost)
for s in [1, 4, 16, 64, 128]:
    pts = indices[:s]
    A = C[np.ix_(pts, pts)]
    B = basis.T@D[:, pts]/np.sqrt(local[:, None])
    K = B@np.linalg.inv(np.linalg.cholesky(A).T)
    bound = s*np.sum(v*r*r)/(np.min(local)*(1-s/N)*N)
    assert np.sum(K*K) <= bound + 1.e-10
print("five compressed cross-norm bounds passed")
for n in (8, 16, 32, 64):
    f, e, v, r = modes(n, n//2)
    rho = np.fft.ifftn(v).real/v.mean()
    noise = 2/pi*(np.arcsin(np.clip(rho,-1.,1.))-rho)
    var = np.fft.fftn(noise).real
    assert np.min(var) > -1.e-10
    assert np.max(var) <= np.sum(rho**2)+1.e-12
    assert np.allclose(np.sum(rho**2), (v*v).mean()/v.mean()**2)
    ratio = pi/2*v.mean()*var[1,0,0]/v[1,0,0]
    print("n=%d relative variance of sign residual %.6f" % (n, ratio))
