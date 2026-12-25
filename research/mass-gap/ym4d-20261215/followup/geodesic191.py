"""Finite diagnostics for GD191. Python 3 and NumPy. No continuum test."""
import itertools
import numpy as np

def mul(a, b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:], b[1:])]

def inv(a):
    return a*np.array([1., -1., -1., -1.])

def expq(v):
    r = np.linalg.norm(v)
    return np.r_[np.cos(r), np.sinc(r/np.pi)*v]

def skew(v):
    x, y, z = v
    return np.array([[0., -z, y], [z, 0., -x], [-y, x, 0.]])

def adj(v):
    return np.stack([mul(mul(v, e), inv(v))[1:] for e in np.eye(4)[1:]], axis=1)

def dexp(v):
    h = 2*skew(v)
    t = 2*np.linalg.norm(v)
    return (np.eye(3) + (1-np.cos(t))/t**2*h
            + (t-np.sin(t))/t**3*(h@h))

def diag2(a, b):
    z = np.zeros((3, 3))
    return np.block([[a, z], [z, b]])

rng = np.random.default_rng(31265)
x = rng.normal(size=(2, 4))
x /= np.linalg.norm(x, axis=1)[:, None]

def field(x):
    return np.array([.6*x[1, 1:]+.4*x[0, 1:], .8*x[0, 1:]-.2*x[1, 1:]])

def step(x, q):
    return np.array([mul(a, expq(t*v)) for a, t, v in zip(x, q, field(x))])

def disp(x, i, h):
    d = np.eye(6)[i].reshape(2, 3)
    return np.array([mul(a, expq(h*b)) for a, b in zip(x, d)])

h = 1e-6
dw = np.stack([((field(disp(x,i,h))-field(disp(x,i,-h)))/(2*h)).ravel()
               for i in range(6)], axis=1)
logs = []
for sign in (-1, 1):
    q = sign*np.array([.08,-.11])
    y = step(x,q)
    jac = np.empty((6,6))
    for i in range(6):
        dif = (step(disp(x,i,h),q)-step(disp(x,i,-h),q))/(2*h)
        jac[:,i] = np.concatenate([mul(inv(a),v)[1:] for a,v in zip(y,dif)])
    v = q[:,None]*field(x)
    rot = diag2(*(adj(expq(-t)) for t in v))
    d = diag2(*(a*dexp(t) for a,t in zip(q,v)))
    assert np.max(np.abs(jac-rot@(np.eye(6)+d@dw))) < 1e-8
    assert np.linalg.norm(jac-rot) > 0.05  # omitting the derivative fails
    logs.append(np.linalg.slogdet(jac)[1])
assert abs(sum(logs)) < 5*np.sum(q*q)
# A cyclic finite averaging operator, with centers that can coalesce.
states = list(itertools.product(range(13), repeat=2))
index = {s: i for i,s in enumerate(states)}
P = np.zeros((len(states),len(states)))
for i,(a,b) in enumerate(states):
    center = (a+int(np.sign(6-b)), b+int(np.sign(6-a)))
    for u,v in itertools.product(range(-1,2),repeat=2):
        P[i,index[((center[0]+u)%13,(center[1]+v)%13)]] += 1/9
assert np.allclose(P.sum(axis=1),1.)
assert 1 < P.sum(axis=0).max() <= (5/3)**2+1e-12
assert 1.00001 < np.linalg.norm(P,2) <= 5/3+1e-12
# Both orientations of a temporal link in the lower bound.
A, g = x
B = expq(np.array([.45, -.2, .7]))
w = np.array([.8,0.,-.6])
for orient in (-1,1):
    def factor(v):
        return v if orient == 1 else inv(v)
    def current(t):
        shifted = factor(mul(mul(mul(inv(A),expq(t*w)), A),factor(g)))
        return mul(np.r_[0.,w],mul(mul(A,factor(shifted)),B))[0]
    assert abs((current(h)-current(-h))/(2*h) + mul(mul(A,factor(g)),B)[0]) < 1e-8
print("GD191 cyclic Jacobian, averaging cost and temporal derivative ok")
