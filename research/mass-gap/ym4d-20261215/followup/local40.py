"""Finite tests of LC40. NumPy, no Wilson samples."""
import numpy as np
from itertools import product

# Scalar Dirichlet energy with a central observed block. Continuation of a
# unit direction into a distant block is harmonic off the observed block.
n = 28
T = 2*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1)
D = np.kron(T,np.eye(n))+np.kron(np.eye(n),T)
S = np.array([i*n+j for i,j in product(range(5,13),range(10,18))])
J = np.array([i*n+j for i,j in product(range(19,24),range(10,18))])
K = np.setdiff1d(np.arange(n*n),S)
L = np.eye(n*n)[:,S]
L[K,:] = -np.linalg.solve(D[np.ix_(K,K)],D[np.ix_(K,S)])
assert np.max(abs((D@L)[K])) < 1e-12
H = L.T@D@L
B = np.linalg.inv(np.linalg.cholesky(H).T)
assert np.max(abs(B.T@H@B-np.eye(len(S)))) < 1e-12
# Restrict to lifts annihilating smooth low-frequency samples on S.
x,y = np.meshgrid((np.arange(8)+1)*np.pi/9,(np.arange(8)+1)*np.pi/9)
rows = [np.ravel(np.sin(a*x)*np.sin(b*y)) for a,b in
        sorted(product(range(1,9),repeat=2),key=lambda t: t[0]**2+t[1]**2)]
costs = []
for k in (0,1,4,16,36,64):
    Q = np.linalg.qr((np.array(rows)[:k]@B).T,mode="complete")[0]
    w = L[J,:]@B@Q[:,k:]
    costs.append(np.linalg.norm(w,ord=2) if w.size else 0.)
assert np.all(np.diff(costs)<=1.e-10) and costs[-1] == 0 and 0 < costs[-2] < costs[0]
print("exterior response after 0,1,4,16,36,64 samples",
      " ".join("%.6f"%c for c in costs))
# Independence from each of two signs does not imply joint independence.
s = np.array(list(product((-1,1),repeat=2)))
a,b = s.T
assert (a*b).mean() == ((a*b)*a).mean() == ((a*b)*b).mean() == 0
assert ((a*b)*a*b).mean() == 1
print("pairwise-only independence rejected; shared hidden sign covariance", (a*a).mean())
# Average over orientation-preserving signed permutations in R^3.
rot = []
for p in __import__('itertools').permutations(range(3)):
    for d in product((-1,1),repeat=3):
        R = np.eye(3)[list(p)]@np.diag(d)
        if np.linalg.det(R)>0: rot.append(R)
v = np.array([1,2,-3])
a = np.array([r@v for r in rot])
assert not np.any(a.sum(axis=0))
assert np.mean((a*a).sum(axis=1))==14
assert (a@a.T).mean()==0
print("same orientation contraction 14, independent orientations 0")
# Time sign removes the longitudinal spatial part of a conserved current.
omega = np.array([0.,0.,1.])
j = np.array([1j,2,3j])
jt = -1j*omega@j
assert abs(np.vdot(j,j)-abs(jt)**2 - 5) < 1e-12
assert np.vdot(j,j)+abs(jt)**2 == 23
print("transverse 5, wrong reflection 23")
