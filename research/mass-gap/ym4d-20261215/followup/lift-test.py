"""Finite controls for (L1)–(L4). Only NumPy is required."""
from math import sqrt
import numpy as np


def check(T, m=2):
    T = np.asarray(T, float)
    assert np.allclose(T, T.T) and np.min(T) >= 0
    assert np.linalg.eigvalsh(T)[0] > -1e-11
    K = np.linalg.matrix_power(T / np.linalg.eigvalsh(T)[-1], m)
    K /= np.linalg.norm(K)
    joint = K**2
    mu = joint.sum(axis=1)
    assert mu.min() > 0
    U = K / np.sqrt(mu[:, None])
    C = U @ U.T
    r = U @ np.sqrt(mu)
    a = mu @ r
    B = 1 / a**2
    V = mu @ ((r-a)**2)
    L = np.sum(joint * np.sum((U[:, None, :] - U[None, :, :])**2, axis=2))

    K2 = K @ K
    K3 = K2 @ K
    K4 = K2 @ K2
    H = 1 / np.trace(K4)
    c = np.trace(K3)
    D = H**2 * np.linalg.norm(K2-c*K)**2
    d = D/H
    assert abs(d - (1-H*c*c)) < 2e-12
    eps = 2e-11
    assert sqrt(D)/H <= sqrt(L) + sqrt(V) + eps
    assert 1/sqrt(H) >= a - sqrt(L) - eps
    assert L <= 4*sqrt(D) + eps and V <= 2*sqrt(D)/H + eps
    assert B <= H/(1-d) + eps
    if L <= a*a/4:
        assert H <= 4*B + eps and D <= 32*B*B*(L+V) + eps
    for A in (0.01, 0.5, 1., 3.):
        if L+V <= (2*B)**(-3*A-5):
            assert D <= (2*H)**(-A) + eps
        if D <= (2*H)**(-4*A-8):
            assert L+V <= (2*B)**(-A) + eps

    # g, h use densities with respect to mu. C already equals g.
    h = U / np.sqrt(mu)[None, :]
    g = C
    assert np.allclose(g, (h*mu)@h)
    cx = ((g*h)*mu).sum(axis=1)
    bx = (g*g) @ mu
    assert np.allclose(mu*cx, np.diag(K3)) and np.allclose(mu*bx, np.diag(K4))
    row_error = ((g-cx[:,None]*h)**2) @ mu
    trial = ((g-r[:,None]*h)**2) @ mu
    cost = (joint * (2-2*C)).sum(axis=1) / mu
    assert np.all(row_error <= trial + eps) and np.all(trial <= cost + eps)
    assert abs(mu @ (row_error+(cx-c)**2) - D/H**2) < eps
    Delta = np.sum((np.sqrt(H*np.diag(K4))-np.sqrt(mu))**2)
    assert Delta <= 2*d + eps and sqrt(d) <= sqrt(Delta)+sqrt(2*H*L)+eps
    return L, V, D, Delta


L,V,D,_ = check(np.diag([2.,1.]))
assert L == 0 and V > .01 and D > .01
L,V,D,Delta = check([[2.,1.],[1.,2.]])
assert L > .01 and V < 1e-25 and Delta < 1e-25 and D > .001
print("Single-term obstructions passed.")

rng = np.random.default_rng(136)
count = 0
for n in (2, 3, 6, 11):
    for m in (2, 3, 6):
        for strength in (1e-7, .01, .3, 1., 7.):
            for _ in range(4):
                M = rng.uniform(.05, 1., size=(n,n))
                check(np.eye(n) + strength*(M@M.T), m)
                count += 1
print(f"(L1)–(L4) passed on {count} positive kernels.")

for m in (2, 3, 6):
    for t in (1e-3, 1e-5, 1e-7):
        W = np.array([[1.,0.],[0.,1.],[1/sqrt(2)]*2])
        W *= np.sqrt([(1-t)/2, (1-t)/2, t])[:,None]
        for perturb in (0., t**3):
            L,V,D,_ = check(W@W.T+perturb, m)
            ratios = (L/(4*(1-1/sqrt(2))*t),
                      V/((1-1/sqrt(2))**2*t), D/(2*m*m*t*t))
            assert all(abs(x-1) <= 100*t for x in ratios)
    print(f"m={m}, ratios to predicted leading terms of L, V, D:",
          *(f"{x:.6f}" for x in ratios))
print("The finite controls do not test matched Wilson scaling.")

# Exact polynomial certificates and cyclic spatial translations for (L5).
from fractions import Fraction as F
assert F(15,8)*F(4,5)**2 - F(7,10) == F(1,2)
assert F(27,2)*F(7,20)*2 == F(189,20)
crossed = 0
for n in (11, 32, 81):
    eye = np.eye(n)
    shift = np.roll(eye,1,axis=1)
    step = (2*eye+shift+shift.T)/4
    T = .91*step+.09*np.ones((n,n))/n
    for m in (2, 8, 32):
        K = np.linalg.matrix_power(T,m)
        joint = K**2 / np.sum(K**2)
        mu = joint.sum(axis=1)
        rows = np.sqrt(joint/mu[:,None])
        dist2 = np.sum((rows[:,None]-rows[None,:])**2,axis=2)
        eps = ((joint/mu[:,None])*dist2).sum(axis=1)
        L = mu@eps
        assert np.all((dist2/4)*(1-dist2/2)**2 <= eps[:,None]+1e-12)
        assert np.all(dist2/2 <= 13.5*(eps[:,None]+.35*dist2[0,1])+1e-12)
        B = K@K
        phi = np.array([np.trace(np.roll(B,j,axis=1))/np.trace(B)
                        for j in range(n)])
        assert np.allclose(1-phi,dist2[0]/2)
        assert max(1-phi) <= 13.5*L + (189/20)*(1-phi[1])+1e-12
        crossed += int(dist2[0,1]<2/3<np.max(dist2[0]))
assert crossed>0
print("Spatial translation and crossing bounds passed on nine cyclic models.")
