"""IP191 finite diagnostics. Python 3 + NumPy. No lattice-limit assertion."""
from itertools import product
from math import log, cosh, sinh, sqrt
import numpy as np

# Nonconstant Perron function. Exact finite sums, floating evaluation.
T = np.array([[.8,.17,.13],[.17,.69,.23],[.13,.23,.92]])
eig, vec = np.linalg.eigh(T)
assert eig[0] > 0
T /= eig[-1]
j = 17
g, r = j//2, j//4
K = [np.linalg.matrix_power(T,i) for i in range(2*j+1)]
Z = np.trace(K[-1])
states = range(3)
def b(t):
    return np.sum(K[t]*K[2*j-t]*np.log(K[t]))/Z
assert all(b(t) >= b(t+1)-1e-12 for t in range(1,2*j))
H = np.diag(K[-1]) @ np.log(np.diag(K[2*r]))/Z-b(j)
Q = b(g)-b(r+g)+b(2*j)-b(2*j-r)
assert 0 < Q < H < log(np.trace(K[2*r])/Z)
# Complete joint law in cyclic order Z', X0, Xr, Z.
joint = np.einsum('ux,xy,yz,zu->uxyz',K[j-g-r],K[r],K[g],K[j])/Z
def conditional_information(p):  # X, Y, Z given X
    return (p*np.log(p*p.sum((1,2),keepdims=True)/
                     (p.sum(2,keepdims=True)*p.sum(1,keepdims=True)))).sum()
assert abs(conditional_information(joint.sum(0))-Q)<1e-13
F = np.array([[.83,-.76,.16],[.1,-.65,.8],[-.38,.24,.65]])
n = len(F)
# Signals on Xr, not presumed independent in the unconditioned law.
signs = np.array(list(product((-1,1),repeat=n)))
channel = np.prod((1+F.T[:,None,:]*signs[None,:,:])/2,axis=-1)
J = np.einsum('uxyz,ys->uxsz',joint,channel)
XS = J.sum((0,3))
pred = np.empty((3,len(signs),n))
for x,h,i in product(states,range(len(signs)),range(n)):
    mask = (signs[:,:i] == signs[h,:i]).all(axis=1)
    pred[x,h,i] = XS[x,mask] @ signs[mask,i]/XS[x,mask].sum()
U = signs[None,:,:]-pred
D = np.einsum('ys,xsi->ixy',channel,U)
M = K[r][None,:,:]*D
def ret(t):
    return np.einsum('ixy,yz,ivz,vx->i',M,K[t],M,K[2*j-2*r-t])/Z
cond = np.einsum('uxsz,xsi->uzi',J,U)
R = np.sum(cond**2/J.sum((1,2))[:,:,None],axis=(0,1))
assert np.allclose(ret(2*g),R,atol=1e-14,rtol=1e-11)
info = conditional_information(J.sum(0))
assert R.sum() <= 2*info <= 2*Q+1e-13
assert (XS[:,:,None]*U**2).sum()/n > ret(0).mean()+.01
for t in range(1,2*g+1):
    assert ret(t).mean() <= (2*Q/n)**(t/(2*g))+1e-13
# Oscillator check on both parities of half-period.
for Jhalf in (16,17,256,1024):
    w = 1.3/Jhalf
    a, b0 = Jhalf//4, Jhalf//2
    rho = lambda t: cosh((Jhalf-t)*w)/cosh(Jhalf*w)
    num = rho(b0)-rho(a)*rho(a+b0)
    assert abs(num-sinh(a*w)*sinh((2*Jhalf-a-b0)*w)/cosh(Jhalf*w)**2)<1e-13
    u = num/sqrt((1-rho(a)**2)*(1-rho(a+b0)**2))
    assert .1 < u < 1
print("signal sum, twice sign information, twice row information, twice pin cost",
      R.sum(),2*info,2*Q,2*H)
