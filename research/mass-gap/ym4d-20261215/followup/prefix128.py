"""Checks for PC128. Finite binary table, no field samples."""
from itertools import product
from math import log, sqrt, exp
import numpy as np

v = 15/256
eta = v**1.5/8
assert abs(32*(eta/v)**2/v-.5) < 1e-14
words = list(product((0,1),repeat=2))
w = np.array(words, float)
features = (2*w-1) @ np.array([[1.,-.4],[-.2,.7]]) @ (2*w-1).T
F = np.exp(.0008*features)
F /= F.sum()
D = np.outer(F.sum(1), F.sum(0))
weights = np.zeros_like(F)
for a, x in enumerate(words):
    for b, y in enumerate(words):
        C = np.zeros((2,2))
        for i,j in product(range(2),repeat=2):
            sub = F.copy()
            sub[[u[:j]!=x[:j] for u in words],:] = 0
            sub[:,[u[:i]!=y[:i] for u in words]] = 0
            sub /= sub.sum()
            p = sub.sum(1) @ w[:,j]
            q = sub.sum(0) @ w[:,i]
            C[i,j] = w[:,j] @ sub @ w[:,i]-p*q
            hit = sub[[u[j]==x[j] for u in words],:].sum(0)
            actual = hit @ w[:,i]/hit.sum()
            assert abs(actual-q-C[i,j]*(x[j]-p)/(p*(1-p)))<1e-12
        assert np.linalg.norm(abs(C),2) < eta
        weights[a,b] = (C*C).sum()
for Q in (F,D):
    T = Q*np.exp(-weights)
    price = -log(T.sum())
    T /= T.sum()
    def div(A):
        return (T*np.log(T/A)).sum()
    assert abs(div(Q)+(T*weights).sum()-price)<1e-12
    assert -2*log(np.sqrt(F*D).sum()) <= div(F)+div(D)+1e-13
    assert div(F)+div(D) <= 32*price/v**3
    print("Selection cost",price)
# Explicit reset kernel at p=2, N=16, opposite orders.
n = 4
N = 2**n
r = sqrt(n**(-.25)/(N-1))
kernel = (1-r)*np.ones((N,N))/N + r*np.eye(N)
F = kernel**2/np.sum(kernel**2)
t = 1-(1-r)**2/(1+n**(-.25))
assert np.max(abs(F - ((1-t)/N**2 + t*np.eye(N)/N))) < 1e-14
letters = list(product((0,1),repeat=n))
channel = np.array([[np.prod([15/16 if x==y else 1/16 for x,y in zip(a,b)])
                     for b in letters] for a in letters])
F = channel @ F @ channel.T
for i in range(n):
    for u in letters:
        sub = F.copy()
        sub[[x[:i]!=u[:i] for x in letters],:] = 0
        sub[:,[y[i+1:]!=u[i+1:] for y in letters]] = 0
        sub /= sub.sum()
        b = np.array(letters)[:,i]
        assert abs(b @ sub @ b - .25 - t*(7/8)**2/4) < 1e-13
print("Opposite-order covariance",t*(7/8)**2/4)
