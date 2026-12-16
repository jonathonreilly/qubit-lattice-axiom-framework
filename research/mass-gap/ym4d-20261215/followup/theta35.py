"""Finite tests for TP35. The finite product models are not Wilson samples."""
import itertools
import math
import numpy as np

def alphabet(n):
    return np.array(list(itertools.product((-1., 1.), repeat=n)))

def subsets(m):
    return [frozenset(i for i in range(m) if j & (1 << i)) for j in range(1 << m)]

def partition(w, s):
    z = w[:, sorted(s)]
    a = (z[:, None] == z[None, :]).all(axis=2).astype(float)
    return a / a.sum(axis=1, keepdims=True)

x = alphabet(3)
N = len(x)
w = np.stack((x[:,0], x[:,0]*x[:,1], x[:,0]*x[:,2], x[:,1]*x[:,2]), axis=1)
rho, u, b = np.array([.94, .53, .35]), 2, .18
t = np.prod((1 + rho*x[:,None]*x[None,:])/2, axis=2)
# Couple two degree-one harmonics so that the projected residual is nonzero.
t += .008*(np.outer(x[:,0],x[:,1])+np.outer(x[:,1],x[:,0]))/N
assert t.min() > 0 and np.allclose(t.sum(axis=1),1) and np.linalg.eigvalsh(t).min()>0
t_u = np.linalg.matrix_power(t, u)
h = np.log(np.trace(t_u @ t_u))
ev, eig = np.linalg.eigh(t)
vl = eig[:, ev >= np.exp(-b)]
P = vl @ vl.T
sets = subsets(w.shape[1])
Q = {a:partition(w, a) for a in sets}
info = {}
for a, q in Q.items():
    post = q @ t_u
    info[a] = np.sum(post * np.log(N*post))/N
price = .06
s = max(sets, key=lambda a:info[a]-price*len(a))
assert s == {0} and price*len(s) <= h and max(info.values()) <= h
test = alphabet(N).T
largest = 0
for a in sets:
    addition = info[a|s] - info[s]
    assert addition <= price*len(a-s)+1e-12
    z = (Q[a|s]-Q[s]) @ test
    assert np.max(np.mean((t_u @ z)**2, axis=0)) <= 2*addition+1e-12
    low = np.max(np.mean((P @ z)**2, axis=0))
    assert low <= 2*np.exp(2*u*b)*price*len(a-s)+1e-12
    largest = max(largest,low)
assert largest > 1e-5
# Deleting the predictor gives an incorrect single-cell bound on the selected sign.
assert np.mean((P@w[:,0])**2) > 2*np.exp(2*u*b)*price

# Randomize conditionally centered marks. Compare the full channel with equal
# marks using a single shared uniform variable, which need not be orthogonal.
d = np.stack([(np.eye(N)-Q[frozenset(range(i))])@w[:, i]/2 for i in range(4)], axis=1)
signs = alphabet(4)
channels = np.prod((1+d[:,None]*signs[None,:])/2, axis=2)
walsh = np.stack([np.prod(signs[:,sorted(a)],axis=1) for a in sets], axis=1)
assert np.allclose(walsh.T @ np.diag(channels.mean(axis=0)) @ walsh, np.eye(len(sets)))
products = np.stack([np.prod(d[:,sorted(a)],axis=1) for a in sets], axis=1)
assert np.allclose(channels @ walsh, products)
assert np.linalg.norm(t_u @ products, 'fro')**2/N <= np.exp(h) + 1e-12
assert abs(np.mean(1-np.abs(d[:,0]-d[:,1]))) > .1

# Factor obstruction on a 3^3 box. Check all pair moments and reconstruct an
# entire realization from the three axes.
n = 3
z = alphabet(3*n)
f = z[:,:n,None,None]*z[:,None,n:2*n,None]*z[:,None,None,2*n:]
flat = f.reshape(len(z), -1)
assert np.allclose(flat.T @ flat/len(z), np.eye(n**3))
assert np.array_equal(f, f[:,:,[0],:1]*f[:,0:1,:,:1]*f[:,0:1,0:1,:])
d2 = np.array([1., -2., 1.])/4
g = np.einsum('sijk,i,j,k->s', f, d2, d2, d2)
assert math.isclose(np.mean(g*g), (6/16)**3)
print('selected', sorted(s), 'log heat', round(h,6), 'max low residual squared', round(largest,6))
print('Walsh and shared-randomness controls passed, factor variance', np.mean(g*g))
