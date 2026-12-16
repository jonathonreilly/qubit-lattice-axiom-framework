"""Finite diagnostics for TP24; not proof verification."""
import math
import numpy as np


def lift(z, k):
    return abs(z) * np.exp(1j * k * np.angle(z))


# Lipschitz estimate including one or two exact zero arguments, and its
# local sharpness at fixed radius. Allow both signs of k.
z = np.array([r*np.exp(1j*theta) for r in [0., .1, 1., 7.]
              for theta in np.linspace(-math.pi, math.pi, 31)])
d = abs(z[:, None] - z[None, :])**2
for k in list(range(1, 11)) + list(range(-10, 0)):
    lz = lift(z, k)
    assert np.max(abs(lz[:, None]-lz[None, :])**2-k*k*d) < 1e-8
    assert np.max(abs(lz)-abs(z)) < 1e-12
    angle = 1e-5
    assert abs(abs(lift(1., k)-lift(np.exp(1j*angle), k)) /
               abs(1-np.exp(1j*angle)) / abs(k) - 1) < 1e-7
print("phase lifts: norm, zeros, integer-sign Lipschitz and local sharpness pass")

# A radial variable with nonuniform law and a cyclic angular variable.
q = 37
p_rad = np.array([.05, .35, .6])
rad = np.array([0., .3, 1.8])
pi = np.repeat(p_rad/q, q)
ang = np.exp(2j*math.pi*np.arange(q)/q)
f = (rad[:, None]*ang[None, :]).reshape(-1)
f /= np.sqrt(pi @ abs(f)**2)
P_rad = .99*np.eye(3) + .01*np.tile(p_rad, (3,1))
S = np.roll(np.eye(q), 1, axis=0)
P_ang = .989*np.eye(q) + .005*(S+S.T) + .001*np.ones((q,q))/q
P = np.kron(P_rad, P_ang)
assert np.all(P > 0)
assert np.allclose(pi @ P, pi)
D = np.sqrt(pi)
assert np.min(np.linalg.eigvalsh(D[:,None]*P/D[None,:])) > -1e-12
u = 5
R = np.linalg.matrix_power(P, u)
J = pi[:,None]*R


def inner(x, y):
    return np.vdot(x, pi*y)


d_u = 1-inner(f, R@f).real
assert abs(d_u-.5*np.sum(J*abs(f[:,None]-f[None,:])**2)) < 1e-12
ks = [1, 2, 3, 4, 5, -1, -2, -3]
F = np.stack([lift(f,k) for k in ks], axis=1)
assert np.allclose(F.conj().T @ (pi[:,None]*F), np.eye(len(ks)), atol=1e-12)
assert np.max(abs(pi @ F)) < 1e-12
G = F.conj().T @ (pi[:,None]*(R@F))
assert np.max(abs(G-np.diag(np.diag(G)))) < 1e-12
assert np.all(1-G.diagonal().real <= np.array(ks)**2*d_u+1e-12)
assert np.trace(R)-1 >= np.maximum(1-np.array(ks)**2*d_u,0).sum()-1e-10
print("true-normalizer reversible test: lag Dirichlet, character Gram and heat bound pass")

# Use exact phase bins with a common fixed origin away from boundaries
# (arg convention is arbitrary; rotation by a qth root cycles bins).
bins = np.tile(np.arange(q), 3)
M = 2.
activation = .4
h = np.minimum(1., abs(f)/M)
r = activation*h
C = (1-r[:,None])*np.ones((len(pi), q))/q
C[np.arange(len(pi)), bins] += r
assert np.allclose(pi@C, np.ones(q)/q)
B = C.T@J@C
U = np.ones((q,q))/q**2
w = r@J@r
L = np.zeros((q,q))
for x in range(len(pi)):
    for y in range(len(pi)):
        L[bins[x],bins[y]] += J[x,y]*r[x]*r[y]/w
assert np.allclose(B, (1-w)*U+w*L)
assert np.allclose(L.sum(axis=0), np.ones(q)/q)
assert np.allclose(L.sum(axis=1), np.ones(q)/q)
# Same f, bins, activation and M on a different normalized radial law.
pr2 = np.array([.74,.25,.01])
pi2 = np.repeat(pr2/q,q)
P2 = .87*np.eye(len(pi)) + .13*np.tile(pi2,(len(pi),1))
B2 = C.T@(pi2[:,None]*np.linalg.matrix_power(P2,u))@C
assert np.allclose(pi2@C, np.ones(q)/q)
for A,Bb in [(B,B2),(B2,B)]:
    chi = np.sum((A-Bb)**2/Bb)
    assert chi <= 4*activation**4*(q-1)/(1-activation**2)+1e-12
# Compare the true reflected Gram with the exact readout clipping formula.
B4 = np.sqrt(pi@abs(f)**4)
for k in ks:
    e = ang**k
    c = C@e
    err = B4/M + 2*math.pi*abs(k)/q
    assert np.linalg.norm(np.sqrt(pi)*(M*c/activation-lift(f,k))) <= err+1e-12
    lower = (activation/M)**2 * max(0.,math.sqrt(max(0.,1-k*k*d_u))-err)**2
    assert inner(c,R@c).real >= lower-1e-12
# Positive control of signal bound using much larger q only algebraically:
# in the stated regime sqrt(3/4)-1/4>1/2.
assert math.sqrt(.75)-.25 > .5
print("common-label projection: uniform marginals, pair mixture, two normalized costs and reflected readout bound pass")

# A two-state arbitrarily slow zero-momentum factor coupled to a full
# Z_q refresh. Strictly positive PSD and trace bound hold at all q.
for a in [.1,.01,.001]:
    lam = math.exp(-a*a)
    Q = lam*np.eye(2)+(1-lam)*np.ones((2,2))/2
    R0 = np.kron(Q,np.ones((19,19))/19)
    eig = np.linalg.eigvalsh(R0)
    assert np.all(R0>0) and eig[0]>=-1e-10
    assert np.allclose(eig[-2:],[lam,1])
    assert np.trace(np.linalg.matrix_power(R0,math.ceil(1/a)))-1 <= 1+1e-10
    assert abs(-math.log(eig[-2])/a-a)<1e-10
print("zero-momentum slow-factor control: edge tends to zero at bounded heat")

# Rare amplitude control, exact positive finite Markov experiment.
q = 9
rho = 1e-6
pi = np.r_[np.full(q,(1-rho)/q),np.full(q,rho/q)]
Q = np.zeros((2*q,2*q))
Q[:q,:q] = 1/q
Q[q:,q:] = np.eye(q)
lam = .99
P = lam*Q+(1-lam)*np.tile(pi,(2*q,1))
R = np.linalg.matrix_power(P, 7)
f = np.r_[np.zeros(q),np.exp(2j*math.pi*np.arange(q)/q)/math.sqrt(rho)]
for k in range(1,q):
    l = lift(f,k)
    e = np.r_[np.zeros(q),.5*np.exp(2j*math.pi*k*np.arange(q)/q)]
    assert abs(np.vdot(l,pi*(R@l))-lam**7)<1e-12
    assert abs(np.vdot(e,pi*(R@e))-.25*rho*lam**7)<1e-14
assert .25*rho*lam**7 < 1e-6
print("rare-amplitude control: full phase lift survives, bounded projected signal vanishes")

# Exact free-field dispersion with regulated mass and fixed / expanding
# physical boxes. Contrast against a failed claim at fixed physical box.
for n in [32,64,128,256]:
    a = 1./n
    m = a*a
    w = 2*math.asinh(math.hypot(m, 2*math.sin(math.pi/n))/2)
    assert 6 < w/a < 6.6
    a = 1/math.sqrt(n)
    m = a*a
    w2 = 2*math.asinh(math.hypot(m, 2*math.sin(math.pi/n))/2)
    assert w2/a < 1.2
    u = math.ceil(1/a)
    assert 1/(1-math.exp(-u*w2)) > 1.2
assert (2*math.asinh(math.hypot(1/1024,2*math.sin(math.pi/1024))/2)
        *math.sqrt(1024)) < .21
print("massless dispersion: fixed-box obstruction absent, expanding-box low mode survives at growing heat")
