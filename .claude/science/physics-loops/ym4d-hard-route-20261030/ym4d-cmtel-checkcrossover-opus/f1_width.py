"""F1: width projection falsifiers for row 2298 section 1. GUIDE only."""
import numpy as np
import mpmath as mp

mp.mp.dps = 40
g1 = 11 / (3 * np.pi ** 2)
kappa = 1 / (4 * np.log(2))

# ---------- F1a: exact Wilson width ----------
def one_minus_c_wilson(y):
    y = mp.mpf(y)
    return float((mp.besseli(1, y) - mp.besseli(2, y)) / mp.besseli(1, y))

def B_from_omc(omc):
    # B = -3/(2 log c), c = 1 - omc
    return -1.5 / float(mp.log1p(-mp.mpf(omc)))

def B_wilson(y):
    y = mp.mpf(y)
    omc = (mp.besseli(1, y) - mp.besseli(2, y)) / mp.besseli(1, y)
    return float(-mp.mpf(3) / 2 / mp.log1p(-omc))

print("F1a  y   y*(B(W_y)-(y-1/2))")
for y in [50, 100, 200, 400, 800, 1600, 3200]:
    print(f"  {y:5d}  {y*(B_wilson(y)-(y-0.5)):.6f}")

# ---------- heat kernel by image sum, powered ----------
GL_X, GL_W = np.polynomial.legendre.leggauss(600)

def logf_heat(theta, B):
    s = np.zeros_like(theta)
    for v in range(-3, 4):
        a = theta + 2 * np.pi * v
        s = s + (a / theta) * np.exp(-B * (a * a - theta * theta) / 2)
    return -B * theta ** 2 / 2 + np.log(theta / np.sin(theta)) + np.log(s)

def omc_powered_heat(B, m):
    """1-c for the normalized m-th power of K_B (Haar radial measure sin^2)."""
    tmax = min(np.pi - 1e-9, 14 / np.sqrt(m * B))
    th = 0.5 * tmax * (GL_X + 1)
    w = 0.5 * tmax * GL_W
    lf = m * logf_heat(th, B)
    lf -= lf.max()
    dens = np.exp(lf) * np.sin(th) ** 2 * w
    return float(np.sum(dens * 2 * np.sin(th / 2) ** 2) / np.sum(dens))

def heat_loss(B, m):
    Bp = B_from_omc(omc_powered_heat(B, m))
    return B - Bp / m

def wilson_loss_at_width(B, m):
    # find y with B(W_y)=B
    y = mp.findroot(lambda yy: B_wilson(yy) - B, B + 0.5)
    return B - B_wilson(m * y) / m

print("\nF1b  m  B   heat: loss, B*(loss-d_m)   wilson: loss, B*(loss+(1-1/m)/2)")
for m in [4, 9, 16]:
    dm = (1 - 1 / m) / 3
    for B in [50, 100, 200, 400, 800]:
        hl = heat_loss(B, m)
        wl = wilson_loss_at_width(B, m)
        print(f"  {m:2d} {B:4d}  {hl:.9f} {B*(hl-dm):+.5f}    {wl:.9f} {B*(wl+(1-1/m)/2):+.5f}")

# ---------- F1c ----------
print(f"\nF1c  g1={g1:.9f} kappa={kappa:.9f}  g1-kappa={g1-kappa:.9f}")
bs = np.concatenate([np.linspace(1.05, 2, 20), np.linspace(2, 50, 49)])
vals = (1 - bs ** -2) / 3 / np.log(bs)
for b, v in zip(bs[::4], vals[::4]):
    print(f"  b={b:7.3f}  d/log b={v:.6f}  {'<g1' if v < g1 else '>=g1'}")
print("  max over b>=2:", vals[bs >= 2].max(), " at b=", bs[bs >= 2][vals[bs >= 2].argmax()])
# crossing point below 2
from scipy.optimize import brentq
bstar = brentq(lambda b: (1 - b ** -2) / 3 / np.log(b) - g1, 1.01, 2.0)
print(f"  d_(b^2)/log b = g1 at b* = {bstar:.6f}; above g1 for 1<b<b*")

# ---------- F1d: iteration ----------
print("\nF1d  L  k  B0  B_k  min_j B_j  min/k   Delta=g1 log L - d")
for L in [2, 3]:
    m = L * L
    dm = (1 - 1 / m) / 3
    Delta = g1 * np.log(L) - dm
    for k in [100, 400, 1000, 2000]:
        beta = g1 * k * np.log(L)
        B = B_wilson(m * beta) / m  # first step from exact Wilson
        Bs = [B_wilson(beta), B]
        for j in range(1, k):
            B = B - heat_loss(B, m)  # worst-case reset: heat kernel
            Bs.append(B)
        print(f"  {L} {k:5d} {Bs[0]:9.3f} {Bs[-1]:8.4f} {min(Bs):8.4f} {min(Bs)/k:.5f}  {Delta:.5f}")
