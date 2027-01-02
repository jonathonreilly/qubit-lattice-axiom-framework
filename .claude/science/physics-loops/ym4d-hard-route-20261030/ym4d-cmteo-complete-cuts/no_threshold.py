"""GUIDE only (row 2328): Nielsen-Olesen threshold for a Cartan pin in SU(2).
Continuum, box side r = 2*pi (so the lowest momentum is 1), background A_x(y) = (B0) sin(y) sigma3/2-type,
B_z(y) = B0 cos(y).  Charged spin-aligned fluctuation operator (Feynman gauge, S_z = s conserved):
   H_s = -d_y^2 + (n - A(y))^2 + nz^2 - 2 s B(y),  n, nz integers (periodic x, z).
In a pinned slab of time length t = r/2 = pi the lowest Dirichlet time mode adds (pi/t)^2 = 1.
Unstable if min spec H_s < -1.  Report threshold B0* and the pin size c = B0 * r^2 (B ~ c / r^2).
Also the abelian mode size in variance-one units, x^2 = c^2/(4 pi g^2) per the note, at g^2 = 1.
"""
import numpy as np, math
N = 400
y = np.linspace(0, 2*math.pi, N, endpoint=False); h = y[1]-y[0]
lap = (np.diag(-2*np.ones(N)) + np.diag(np.ones(N-1),1) + np.diag(np.ones(N-1),-1))
lap[0,-1] = lap[-1,0] = 1; lap /= h*h
def minspec(B0):
    A = B0*np.sin(y); B = B0*np.cos(y)
    best = 1e9
    for n in range(-int(B0)-3, int(B0)+4):
        for s in (1,):
            H = -lap + np.diag((n - A)**2 - 2*s*B)
            best = min(best, np.linalg.eigvalsh(H)[0])
    return best
lo, hi = 0.0, 20.0
for _ in range(40):
    mid = (lo+hi)/2
    if minspec(mid) < -1: hi = mid
    else: lo = mid
B0s = (lo+hi)/2
c = B0s*(2*math.pi)**2
print(f"threshold B0* = {B0s:.4f} (units 1/r^2 with r=2pi), i.e. B ~ c/r^2 with c = {c:.1f}")
for B0 in (0.5, 1.0, 2.0, 5.0, 20.0):
    print(f"  B0={B0}: min spec H_+ = {minspec(B0):.3f}  (unstable if < -1)")
