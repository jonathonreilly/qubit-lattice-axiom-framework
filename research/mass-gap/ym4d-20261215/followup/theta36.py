"""Finite checks for TH36. No physical Wilson samples. Python 3 + NumPy."""
import math
from itertools import product
import numpy as np
from numpy.polynomial.hermite import hermgauss

# The Gaussian integral underlying (1), on genuinely noncollinear S^3 inputs.
beta = 1.3
lam = math.sqrt(beta)
nodes, weights = hermgauss(40)
nodes *= math.sqrt(2)
weights /= math.sqrt(math.pi)
q = np.array([1., 2., 3., 4.]) / math.sqrt(30)
p = np.array([2., -1., -3., 2.]) / math.sqrt(18)
omega = np.array([.6, -.3, .1, .8])
def integral(shift):
    value = 1.+0j
    for qi, pi, oi in zip(q, p, omega):
        tilted = np.exp(lam*nodes*(qi+pi) - beta*(qi**2+pi**2)/2)
        value *= np.dot(weights, tilted*np.exp(1j*oi*(nodes/lam-shift*pi)))
    return value
target = np.exp(beta*(q@p)+1j*(q@omega)-omega@omega/(2*beta))
assert abs(integral(1)-target) < 1.e-12
assert abs(integral(0)-target) > .05
print(f"S3 tilted Gaussian real={integral(1).real:.8f} omitted shift rejected")

# Independent verification of (2) on a sign cube. Evaluate the Gaussian
# variance by a full tensor quadrature; compare with the derivative sum.
def cube(n):
    return np.array(list(product([-1.,1.], repeat=n)))
D = 4
X = cube(D)
S = X.copy()
beta = .81
lam = math.sqrt(beta)
theta = .72
scale = math.sin(theta)*math.exp(-theta**2/(2*beta))
var = (1-math.cos(2*theta)*math.exp(-2*theta**2/beta))/2-scale**2
eps = .59
def signlaw(z, signs):
    return np.prod((1+np.asarray(z)[...,None,:]*signs)/2, axis=-1)
h = .6*np.prod(S[:,:3],axis=1)+.4*S[:,3]
z = eps*scale*X[2]
mean = signlaw(z,S)@h
parts = np.zeros(D)
svar = 0.
for idx in product([0,1], repeat=D):
    if not any(idx):
        continue
    deriv = h @ np.prod(np.where(np.array(idx),S,1+S*z)/2,axis=1)
    parts[sum(idx)-1] += deriv**2*(eps**2*var)**sum(idx)
    svar += deriv**2*np.prod(1-z[np.array(idx,dtype=bool)]**2)
nodes, weights = hermgauss(17)
values = np.sin(theta*(X[2,:,None]+math.sqrt(2)*nodes/lam))
w = weights/math.sqrt(math.pi)
# Successive integrations at each node, retaining all four variables.
u = .6*eps**3*np.einsum("i,j,k->ijk",*values[:3])
integrand = (u[:,:,:,None]+.4*eps*values[3]-mean)**2
actual = np.einsum("i,j,k,l,ijkl", w,w,w,w,integrand)
assert abs(parts.sum()-actual)<1.e-12 and abs(actual-parts[0]) > 1.e-4
assert abs(svar-(signlaw(z,S)@(h*h)-mean**2)) < 1.e-12
assert actual <= eps**2*var/(1-eps**2)
print(f"four signs variance={actual:.8f} degree-three={parts[2]:.8f}")

# Interacting finite point-set restriction of the same kernel, not Wilson.
# The ring has no independent sites; use the true Perron vector.
M = np.exp(.14*np.sum(X*np.roll(X,1,axis=1),axis=1)+.025*X.sum(axis=1))
T = M[:,None]*np.exp(beta*X@X.T)*M[None,:]
lamR, U = np.linalg.eigh(T)
R = T/lamR[-1]
r = lamR/lamR[-1]
assert r[0] > 0
psi = U[:,-1]*np.sign(U[0,-1])
assert np.all(psi>0)
pi = psi**2
assert abs(pi@(X[:,0]*X[:,1])) > .05
A = X*scale
wband = np.linalg.norm(U[:,:-1].T@(psi*A[:,0]))**2
signal = (1-r[-2])*wband
eps = math.sqrt(signal/(4*var+2*signal))
cost = eps**2*var/(1-eps**2)
maxenergy = 0.
residual = []
for i in range(D):
    law = signlaw(eps*A[:,:i], cube(i))
    pred = ((pi*A[:,i])@law)/(pi@law)
    P = law@pred
    invenergy = ((U.T@(psi*P))**2)@(1/r-1)
    maxenergy = max(invenergy,maxenergy)
    assert -1.e-13 <= invenergy <= cost
    residual.append(psi*(A[:,i]-P))
    assert np.linalg.norm(U[:,:-1].T@residual[-1])**2 >= wband/4-1.e-13
u = 2
Ru = np.linalg.matrix_power(R,u)
pair = psi[:,None]*Ru*psi[None,:]
Z = np.trace(Ru@Ru)
assert abs((pair**2/np.outer(pi,pi)).sum()-Z)<1.e-12
def mutual(joint):
    return (joint*np.log(joint/np.outer(joint.sum(1),joint.sum(0)))).sum()
sprob = signlaw(eps*A,S)
I = mutual(sprob.T@pair)
loss = eps**2/2*sum(np.linalg.norm(Ru@v)**2 for v in residual)
lb = D*eps**2*wband*r[0]**(2*u)/8
assert 0 < lb <= loss <= I+1.e-12 and I<=math.log(Z)
assert abs(mutual(sprob.T@np.outer(pi,pi))) < 1.e-12
print(f"predictor max inverse cost={maxenergy:.6e} bound={cost:.8f}")
print(f"ring lower={lb:.4e} residual={loss:.8f} information={I:.8f} logZ={math.log(Z):.8f}")

# Repeated sites share one latent signal. Sum exact conditional binomial masses.
eps = .1
n = 501
p = (1+eps)/2
majority = 2*sum(math.comb(n,k)*p**k*(1-p)**(n-k) for k in range(n//2+1,n+1))-1
bad = (1-.76)*majority**2
assert bad>eps**2/(1-eps**2)
print(f"repeated-site forward cost={bad:.8f} defeats disjoint-site bound")

# Gapless positive measure E^4 exp(-E) dE, evaluated by independent quadrature.
t, d = 100., 1.
z, v = np.polynomial.legendre.leggauss(120)
E = (z+1)/2
def moment(t):
    return v @ (E**4*np.exp(-(1+t)*E))/2
ratio = moment(t+d)/moment(t)
assert abs(ratio-((t+1)/(t+d+1))**5)<1.e-10 and ratio>math.exp(-.1*d)
assert moment(2*t)/moment(t)<.04
print(f"gapless wait ratio={ratio:.8f} doubling={moment(2*t)/moment(t):.8f}")

# The optional variant: synthesize j independent noisy views from one
# shared Gaussian by adding a degenerate, negatively correlated array.
j = 5
proj = np.eye(j)-np.ones((j,j))/j
lift = np.column_stack([np.ones(j),math.sqrt(j)*proj])
cov = lift@lift.T
assert np.allclose(cov,j*np.eye(j),atol=1.e-13)
# A repeated pair has an extra common covariance if the added noises are iid.
iid = np.column_stack([np.ones(j),math.sqrt(j-1)*np.eye(j)])
bad_cov = iid@iid.T
assert np.allclose(np.diag(bad_cov),np.diag(cov))
assert abs(bad_cov[0,1]-cov[0,1]-1)<1.e-13
print(f"overlap correction j={j} iid extra covariance={bad_cov[0,1]:.1f}")
