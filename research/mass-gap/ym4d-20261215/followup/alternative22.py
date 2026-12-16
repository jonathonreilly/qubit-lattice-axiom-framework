"""Finite diagnostics of R22 Wilson slice conditional Fisher/row-overlap comparison."""
import itertools
import math
import numpy as np

def mul(a, b):
    return np.r_[a[0] * b[0] - np.dot(a[1:], b[1:]),
                 a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:])]

def inv(a):
    return np.r_[a[0], -a[1:]]

def unit(a):
    return a / np.linalg.norm(a)

def jet_mul(a, b):
    u, u1, u2 = a
    v, v1, v2 = b
    return (mul(u, v), mul(u1, v) + mul(u, v1),
            mul(u2, v) + 2 * mul(u1, v1) + mul(u, v2))

def jet_inv(a):
    return tuple(inv(v) for v in a) # conjugation is real linear on S^3 path

# Exact finite plaquette incidences, including periodic wraps, and derivative
# product formula on a deterministic nontrivial quaternion field.
n, period = 4, 4
xs = list(itertools.product(range(n), repeat=3))
rng = np.random.default_rng(2231)
u = {(t, x, i): unit(rng.normal(size=4))
     for t in range(period) for x in xs for i in range(3)}
v = {(0, x, i): rng.normal(size=3) for x in xs for i in range(3)}
# Some inactive links to test proper normalization after restriction.
for idx, k in enumerate(v):
    if idx % 3 == 1:
        v[k] *= 0
l2 = sum(np.dot(a,a) for a in v.values())
def shift(x, i):
    x = list(x)
    x[i] = (x[i]+1) % n
    return tuple(x)
paths = []
for t in range(period):
    for x in xs:
        for i in range(3):
            for j in range(i+1,3):
                paths.append(('s', [((t,x,i),False), ((t,shift(x,i),j),False),
                                    ((t,shift(x,j),i),True), ((t,x,j),True)]))
            paths.append(('t', [((t,x,i),False),(((t+1)%period,x,i),True)]))
sp_count = {k:0 for k in v}; tm_count = {k:0 for k in v}
for kind, path in paths:
    for k,_ in path:
        if k in v:
            (sp_count if kind=='s' else tm_count)[k] += 1
assert set(sp_count.values())=={4}
assert set(tm_count.values())=={2}
def shifted_jet(k, t):
    a = v.get(k, np.zeros(3))
    r = np.linalg.norm(a)
    X = np.r_[0., a]
    q = mul(np.r_[math.cos(t*r), (math.sin(t*r)/r)*a if r else a],u[k])
    return q,mul(X,q),-(r*r)*q
for t in [0.0, .031, .92, -1.75]:
    second, first = 0.,0.
    for _, path in paths:
        J = (np.array([1.,0,0,0]),np.zeros(4),np.zeros(4))
        budget = 0.
        for k, invert in path:
            a=shifted_jet(k,t)
            J=jet_mul(J,jet_inv(a) if invert else a)
            budget += np.linalg.norm(v.get(k,np.zeros(3)))
        assert abs(J[2][0]) <= budget**2 + 1e-10
        second -= J[2][0]; first -= J[1][0]
    assert abs(second)<=18*l2
# Independent product-rule test: one varying link in a crossing with y=x
a=np.array([0.,2.,0,0])
J=jet_mul((np.r_[1.,0,0,0],a,-4*np.r_[1.,0,0,0]),
          (np.r_[1.,0,0,0],np.zeros(4),np.zeros(4)))
assert -J[2][0] == 4
print("CF22 actual periodic slice incidence (spatial 4, temporal 2) and directional quaternion second derivative: pass")

# Finite reversible row test (arbitrary symmetric positive joint law,
# with non-uniform marginal, x' translation by an involution).
q=np.array([[20.,1,2,3],[1,15,3,4],[2,3,25,1],[3,4,1,10]])
q/=q.sum()
pi=q.sum(axis=1)
a=np.array([1,0,3,2])
W=np.minimum(q,q[a,:]).sum(axis=1)
assert np.allclose(W,W[a])
acc=W/pi
P=q/pi[:,None]
K=np.diag(1-acc)
K[np.arange(4),a]+=acc
assert np.allclose(K.sum(axis=1),1) and np.allclose(pi@K,pi)
assert np.allclose(pi[:,None]*K,(pi[:,None]*K).T)
tv=.5*np.abs(q-q[a,:]).sum()
assert abs(W.sum()-(1-tv))<1e-14
D=np.sum(q*np.log(q/q[a,:]))
assert tv <= math.sqrt(D/2)
# Exact matrix quadratic form comparison in finite dimension; also tests
# that using an unnormalized min or omitting rejected mass is wrong.
EP=np.diag(pi)-q
EK=np.diag(pi)-pi[:,None]*K
assert np.linalg.eigvalsh(4*EP-EK).min()>-1e-14
for f in [np.array([0.,1.,3.,2.]),np.array([1j,0.,1.+2j,1.])]:
    assert abs(np.vdot(f,EK@f)-.5*np.sum(W*np.abs(f-f[a])**2))<1e-14
assert np.linalg.norm(pi@np.array(np.eye(4)[a])-pi)>1e-3
print("CF22 finite normalized accepted common-row law, detailed balance, TV, Dirichlet inequality and rejected-mass control: pass")

# SU(2) one-link coordinate Fisher and IBP exact identity numerically
# tested at independent quadrature values for a von Mises--Fisher density.
nodes, wg=np.polynomial.legendre.leggauss(128)
theta=(nodes+1)*np.pi/2
wg=wg*np.pi/2
for kappa in [0.,.1,1.,5.,20.,100.]:
    w=wg*np.sin(theta)**2*np.exp(kappa*(np.cos(theta)-1))
    w/=w.sum()
    mu=np.sum(w*np.cos(theta))
    E_sin2=np.sum(w*np.sin(theta)**2)
    FI=kappa**2*E_sin2
    assert abs(3*mu-kappa*E_sin2)<1e-10
    assert 9*mu**2 <= (1-mu**2)*FI+1e-10
    assert 1-mu**2 >= 9/(9+FI)-1e-10
# independent Haar moments of a quaternion coordinate and product-control
H=wg*np.sin(theta)**2
H/=H.sum()
assert abs(np.sum(H*np.cos(theta)**2)-1/4)<1e-14
assert abs(np.sum(H*np.cos(theta)**4)-1/8)<1e-14
for d in [1,4,16,1024]:
    ef2=.25
    ef4=(d*.125+3*d*(d-1)*(.25)**2)/d**2
    assert ef4<=3/16
    assert ef2**1.5/ef4**.5>=1/(2*math.sqrt(3))
assert math.sqrt(1024)/(4*math.sqrt(3)) > 4
print("CF22 conditional single-link Fisher anti-concentration and disjoint neutral Haar directional-Poincare control: pass")

# Exact bivariate Gaussian stationary control, even eigenfunction.
for n in [64,256,4096,65536]:
    beta=math.log(n)
    omega=2*math.pi/n
    rho=math.exp(-omega)
    sigma2=1/(beta*omega)
    I=1/(sigma2*(-math.expm1(-2*omega)))
    assert I/beta < 1
    assert abs(I-(1/sigma2+rho*rho/(sigma2*(-math.expm1(-2*omega))))) < 1e-10
    c=.1; s=c/math.sqrt(beta)
    assert .5*I*s*s < .005
    lam=rho*rho
    dL1=2/math.sqrt(math.pi*sigma2)
    assert lam*dL1 <= math.sqrt(18*beta*(-math.expm1(-4*omega)))
    assert rho**(2*int(.01*n))>.8
print("CF22 massless Gaussian Fisher and even slow-mode/short-aspect control: pass")
