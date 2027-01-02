# Guide only. Gaussian two-replica scalar on a D^4 torus, physical side 4, mass m (physical units).
# Difference field phi^- sees the seam as hopping (1-2s) on the cut bond; phi^+ cancels in every mixed difference.
# Per transverse mode: Q = (2+mu^2) I - hopping; logZ = -1/2 logdet. Mode sum over n in Z_D^3, grouped by symmetry.
import sys, math, itertools, collections
import numpy as np
def ld(D, mu2, s, t):
    h = D//2
    Q = np.zeros((D,D)); np.fill_diagonal(Q, 2+mu2)
    for u in range(D):
        c = 1.0
        if u == 0: c = 1-2*s
        if u == h: c = 1-2*t
        v = (u+1) % D
        Q[u,v] -= c; Q[v,u] -= c
    sign, val = np.linalg.slogdet(Q)
    assert sign > 0
    return val
def mixed(D, mu2, a0,a1,b0,b1):
    return -0.5*(ld(D,mu2,a1,b1)-ld(D,mu2,a1,b0)-ld(D,mu2,a0,b1)+ld(D,mu2,a0,b0))
def run(D, m):
    a = 4.0/D
    cnt = collections.Counter()
    for n in itertools.product(range(D), repeat=3):
        key = tuple(sorted(min(x, D-x) for x in n)); cnt[key] += 1
    W=Qv=C0=0.0
    for key, mult in cnt.items():
        mu2 = (m*a)**2 + sum(4*math.sin(math.pi*x/D)**2 for x in key)
        W += mult*mixed(D,mu2,0,1,0,1)
        Qv += mult*2*mixed(D,mu2,0,0.125,0,0.125)
        e=1e-4
        C0 += mult*mixed(D,mu2,0,2*e,0,2*e)/(4*e*e)
    return W, Qv, C0/32
print("D m  whole  Q  Q/whole  Cov00*|Q|")
for m in [1.0, 2.0, 4.0]:
    for D in [8,16,24,32]:
        W,Qv,c = run(D,m)
        print(D, m, "%.4e"%W, "%.4e"%Qv, round(Qv/W,4), "%.3e"%c, flush=True)
