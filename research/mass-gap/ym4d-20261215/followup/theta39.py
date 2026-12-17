"""Finite algebra checks of TH39. A small reversible chain, no Wilson data."""
from itertools import product
from math import exp, log, sqrt
import numpy as np

mx = np.linalg.matrix_power
tensor = np.kron
R = np.array([[.78, .22], [.22, .78]])
B, t, u, k = 3, 2, 4, 2
sites = [np.array([[.96, -.1], [.3, -.1]]),
         np.array([[.8, .5], [-.5, -.7]])]
g = np.array([1., -.2])
g /= np.linalg.norm(g)
x = np.linalg.solve(mx(R, B-1), g)
h = abs(x) / np.linalg.norm(x)
f = mx(R, B-1) @ h
assert (f >= abs(g) / np.linalg.norm(x) - 1e-14).all()
# The uniform two-point law is represented in the Euclidean orthonormal basis.
lists = list(product(range(2), repeat=k))
K = [R * np.prod([sites[i] for i in l], axis=0) for l in lists]
A = sum(np.outer(J @ f, J @ f) for J in K) / len(K)
joint = 0.
for p in product(range(2), repeat=t+3):
    prob = f[p[0]] * f[p[-1]] * np.prod([R[i,j] for i,j in zip(p, p[1:])])
    score = sum(V[p[1],p[0]] * V[p[-2],p[-1]] for V in sites) / 2
    joint += prob * score**k
assert abs(joint - np.trace(A @ mx(R, t))) < 1e-14
lhs = joint**(2*u/t)
rhs = np.trace(mx(R,2*u)) * np.trace(A @ A)
assert 0 < lhs <= rhs and np.trace(A) <= 1
U = [J @ mx(R, B-1) for J in K]
pair = sum(tensor(V,V) for V in U) / len(U)
hs = np.linalg.norm(pair)**2
assert abs(np.linalg.norm(pair @ tensor(h,h))**2 - np.trace(A @ A)) < 1e-14
assert np.trace(A @ A) <= hs
fresh = sum(np.trace(X.T @ Y)**2 for X,Y in product(U, repeat=2)) / len(U)**2
tied = sum(np.trace(X.T @ X)**2 for X in U) / len(U)
assert abs(fresh - hs) < 1e-14 and tied > fresh + 1e-5
print(f"weighted path {joint:.8f}, Jensen {lhs:.8f} <= {rhs:.8f}")
print(f"fresh-list pair {fresh:.8f}, incorrectly tied {tied:.8f}")
# Nondivisible spatial side. The unmarked comparison must include the remainder.
n = 11
q, r = divmod(n, B)
short = np.trace(mx(R,2*B))
assert np.trace(mx(R,n))**2 <= short**(n/B)
a = np.trace(mx(pair,q) @ tensor(mx(R,r),mx(R,r)))
b = short**(n/B) * (fresh/short**2)**(q/2)
assert abs(a) <= b
assert abs(2*(n/(2*B))**3 * (2*B)**4 - 4*B*n**3) < 1e-9
assert 16*k//2 * 3 // 8 == 3*k
print(f"paired spatial trace {a:.8f} <= {b:.8f}, remainder {r}")
# A common lag for a tiny eigenweight. A finite earlier ratio can hide a late return.
L = 2**20
slow = exp(-1/L)
def ratio(j):
    v = L**-8 * slow**j
    return (2.**(-j-1) + v*slow)/(2.**(-j)+v)
assert ratio(0) < .51 < .99 < ratio(240)
print(f"early {ratio(0):.8f}, late {ratio(240):.8f}")
# Heat upper and lower controls given in SI38, at period 10 log L.
tau = 10 * log(L)
pi = np.pi
J = int(L / (2*pi*sqrt(3)*tau))
massless = J**3 * (-log(1-exp(-1)))
massive = exp(-tau/2)*(1 + 2/np.expm1(pi*tau/L))**3 / (1-exp(-tau))
assert massive < 1e-6 and massless > L
print(f"log heat controls, massless >= {massless:.5g}, massive <= {massive:.5g}")
# Binning must handle rare large readings and tiny spatial fractions together.
from math import ceil, log2
for amp in [.97, .13, .0002]:
    for take in [1, 3, 64]:
        for mass in [.00071, .81]:
            arr = np.zeros((3,64))
            arr[0,:take] = amp
            arr[1,:] = amp/100
            weights = np.array([mass,(1-mass)/100,0.])
            z = weights @ np.mean(arr,axis=1)
            nb = ceil(log2(2/z))
            witnessed = False
            for j in range(nb):
                s = 2.**(-j)
                y = z/(4*nb*s)
                frac = np.mean((arr > s/2) & (arr <= s),axis=1)
                if weights @ frac >= 2*y:
                    assert weights @ (frac >= y) >= y
                    witnessed = True
            assert witnessed
print("dyadic occupancy, 18 rare and dense controls")
