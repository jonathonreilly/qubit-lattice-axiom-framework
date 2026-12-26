"""Two first exits on a cubic torus. NumPy only. No asymptotic inference."""
from itertools import product
import numpy as np

s, R = 8, 2
X = np.array(list(product(range(s), repeat=3)))
steps = np.vstack((np.eye(3, dtype=int), -np.eye(3, dtype=int)))
def index(z):
    return np.ravel_multi_index((z % s).T, (s,)*3)
nbr = np.array([index(X + e) for e in steps]).T
def lap(f):
    return 6*f - f[nbr].sum(1)
def box(x):
    return np.where(np.max(np.abs((X-X[x]+s//2) % s-s//2), axis=1) < R)[0]
x = 0
y = int(index(np.array([4,4,4])))
n = len(X)
dx = np.eye(n)[:, x]
inside = box(x)
Ld = lap(np.eye(n)[:, inside])[inside]
v = np.zeros(n)
v[inside] = np.linalg.solve(Ld, dx[inside])
# First-exit distribution by propagating the surviving mass.
walk = dx.copy()
pi = np.zeros(n)
for _ in range(160):
    walk = walk[nbr].mean(1)
    stay = walk[inside].copy()
    walk[inside] = 0
    pi += walk
    walk.fill(0)
    walk[inside] = stay
assert abs(pi.sum()-1) < 1e-13
assert np.max(abs(pi - (dx-lap(v)))) < 1e-13
k = (np.arange(R) + .5)*np.pi/R
mid = np.array(list(product(k, repeat=3)))
assert abs(v[x] - np.mean(1/(2*(1-np.cos(mid)).sum(1)))) < 1e-13
freq = X*(2*np.pi/s)
lambdas = (2*(1-np.cos(freq))).sum(1)
inv = np.zeros(n)
inv[1:] = 1/lambdas[1:]
def transform(a):
    return np.fft.fftn(a.reshape((s,)*3)).ravel()
energy = (inv * abs(transform(pi))**2).sum()/n
assert abs(energy - (inv.mean()-v[x]+2*v.sum()/n)) < 1e-13
# Dropping the correction from the scalar zero mode must fail.
assert abs(energy - (inv.mean()-v[x])) > 1e-5

# A twisted diagonal SU(2) connection conjugated by a different
# noncommuting vertex gauge at each site. Its inverse is known by Fourier.
rng = np.random.default_rng(193)
q = rng.normal(size=(n,4))
q /= np.linalg.norm(q, axis=1)[:,None]
a, b = q[:,0] + 1j*q[:,1], q[:,2] + 1j*q[:,3]
Q = np.array([[a,b],[-b.conj(),a.conj()]]).transpose(2,0,1)
def star(A):
    return A.conj().swapaxes(-1,-2)
phi = np.array([.19, -.22, .31])
T = np.array([np.diag(np.exp(1j * np.array([z,-z]))) for z in steps@phi])
U = Q[:,None] @ T[None] @ star(Q[nbr])
greens = []
for h in (phi,-phi):
    eig = (2*(1-np.cos(freq+h))).sum(1)
    greens.append(np.fft.ifftn((1/eig).reshape((s,)*3)).ravel())
def block(i,j):
    diff = index((X[i]-X[j]).reshape((-1,3))).reshape(np.shape(i))
    return Q[i] @ (np.eye(2) * np.stack([g[diff] for g in greens],axis=-1)[...,None,:]) @ star(Q[j])
col = block(np.arange(n), y)
assert np.max(abs(6*col-(U @ col[nbr]).sum(1) - (np.arange(n)==y)[:,None,None]*np.eye(2))) < 1e-12

def exit_blocks(c):
    V = box(c)
    W = np.setdiff1d(nbr[V].ravel(), V)
    D = np.zeros((len(V),len(V),2,2), complex)
    A = np.zeros((len(V),len(W),2,2), complex)
    for i,z in enumerate(V):
        D[i,i] = 6*np.eye(2)
        for u,w in zip(U[z],nbr[z]):
            if w in V:
                D[i,V==w] = -u
            else:
                A[i,W==w] = u
    def flat(M):
        return M.transpose(0,2,1,3).reshape(2*M.shape[0],2*M.shape[1])
    h = np.linalg.solve(flat(D),flat(A)).reshape(len(V),2,len(W),2)
    h = h[V==c][0].transpose(1,0,2)
    assert np.all(np.linalg.norm(h,ord=2,axis=(1,2)) <= pi[index(X[W]-X[c])] + 1e-13)
    return W,h

Z, Hx = exit_blocks(x)
W, Hy = exit_blocks(y)
assert not np.intersect1d(Z,W).size
i,j = np.meshgrid(Z,W,indexing='ij')
middle = block(i,j)
true = col[x]
recovered = (Hx[:,None] @ middle @ star(Hy)[None]).sum((0,1))
bad = (Hx[:,None] @ middle @ Hy[None]).sum((0,1))
assert np.max(abs(recovered-true)) < 1e-12
assert np.max(abs(bad-true)) > 1e-6
print("EX193 exit law, scalar energy and covariant two-exit checks passed")
