"""F3, F4, F5 falsifiers for row 2298 sections 2-5. GUIDE only."""
from fractions import Fraction as Fr
import itertools
import math
import numpy as np

g1 = 11 / (3 * math.pi ** 2)
kappa = 1 / (4 * math.log(2))

# ---------------- F3 ----------------
print("F3 exponents")
V = 7  # symbolic check at several V
for V in [1, 5, 81, 4096]:
    pu = Fr(9 * V - 3, 2)      # untwisted power of beta^-1
    pt = Fr(9 * V, 2)          # twisted
    pu16 = Fr(9 * 16 * V - 3, 2)
    phi = 16 * (-pu) - (-pu16)  # coefficient of log beta in Phi_2
    print(f"  V={V}: twisted-untwisted={pt-pu}, Phi_2 log-beta coefficient={phi} (15*3/2={Fr(45,2)})")
print("  doubling 2*(-9/2 V)-(-9/2*2V) volume cancels:", 2 * Fr(-9, 2) - Fr(-9, 2) * 2)

print("\nF3 size of log(beta) needed so that 2 n^4 log(4n) <= eps*log(beta), n=512*ceil(log(2+beta)^(1/8))")
for eps in [1.0, 0.01]:
    for e in range(10, 40):
        ell = 10.0 ** e
        n = 512 * math.ceil(ell ** 0.125)
        if 2 * n ** 4 * math.log(4 * n) <= eps * ell:
            print(f"  eps={eps}: first power of ten with the inequality: log beta = 1e{e} (n={n})")
            break
print("  t=n/512>=3 needs log(2+beta)^(1/8)>2, i.e. log beta>256")

print(f"\nF3/F4 margin in (14): (g1-kappa)/2 = {(g1-kappa)/2:.6f};  (g1+kappa)/2 = {(g1+kappa)/2:.6f}")
for beta in [1e2, 1e4, 1e6, 1e8]:
    p = math.floor(beta ** (1 / 30)); lq = math.sqrt(beta)  # log q (up to ceil)
    print(f"  beta={beta:.0e}: p={p}, log(q/p)={lq-math.log(max(p,1)):.2f}, margin*(log q/p)={(g1-kappa)/2*(lq-math.log(max(p,1))):.3f},"
          f" p^7 log(2+b)/b^(1/3)={p**7*math.log(2+beta)/beta**(1/3):.3e}")

# ---------------- F4a: noncompact U(1) wall ----------------
def wall_stiffness(s, periodic):
    """min sum F^2 at alpha=1; H/beta equals this minimum (action beta/2 sum F^2)."""
    sites = list(itertools.product(range(s), repeat=3))
    idx = {}
    def var(key):
        if key not in idx:
            idx[key] = len(idx)
        return idx[key]
    def link(x, tau, mu):
        # returns (var index or None, fixed value)
        if mu == 0:
            return var(("t", x, tau)), 0.0
        if tau == 0:
            return None, 0.0
        if tau == s:
            return None, (1.0 / s if mu == 1 else 0.0)
        return var(("s", x, tau, mu)), 0.0
    def shift(x, mu):
        y = list(x); y[mu - 1] += 1
        if y[mu - 1] == s:
            if not periodic:
                return None
            y[mu - 1] = 0
        return tuple(y)
    rows = []
    for x in sites:
        for tau in range(s + 1):
            for mu in range(1, 4):
                # temporal plaquette (mu,0): A_mu(x,tau)+A_0(x+mu,tau)-A_mu(x,tau+1)-A_0(x,tau)
                xm = shift(x, mu)
                if xm is not None and tau < s:
                    rows.append([(link(x, tau, mu), 1), (link(xm, tau, 0), 1), (link(x, tau + 1, mu), -1), (link(x, tau, 0), -1)])
                for nu in range(mu + 1, 4):
                    xn = shift(x, nu)
                    if xm is None or xn is None:
                        continue
                    rows.append([(link(x, tau, mu), 1), (link(xm, tau, nu), 1), (link(xn, tau, mu), -1), (link(x, tau, nu), -1)])
    # build after variables are registered
    nvar = len(idx)
    D = np.zeros((len(rows), nvar)); b = np.zeros(len(rows))
    for r, terms in enumerate(rows):
        for (v, fixed), c in terms:
            if v is None:
                b[r] -= c * fixed
            else:
                D[r, v] += c
    sol, *_ = np.linalg.lstsq(D, b, rcond=None)
    res = D @ sol - b
    return float(res @ res)

print("\nF4a noncompact U(1) wall, H/beta = min sum F^2 at alpha=1")
for s in [2, 3, 4]:
    print(f"  s={s}: periodic {wall_stiffness(s, True):.12f}   open {wall_stiffness(s, False):.3e}")

# ---------------- F4b ----------------
print("\nF4b rooted variance sum * n^3 / (n^3-1) (claim: 1/3)")
for n in range(3, 13):
    k = 2 * np.pi * np.arange(n) / n
    P = np.array(np.meshgrid(k, k, k, indexing="ij"))
    a2 = np.abs(np.exp(1j * P) - 1) ** 2
    den = a2.sum(0); mask = den > 0
    val = (a2[0][mask] / den[mask]).sum() / n ** 3
    print(f"  n={n}: {val / (1 - n ** -3.0):.15f}")

# ---------------- F5: T2 ----------------
print("\nF5-T2 circle: m=4 matched heat-width iteration")
th = np.linspace(-np.pi, np.pi, 16384, endpoint=False)
def c_mix(B, m):
    f = sum(np.exp(-B * (th + 2 * np.pi * v) ** 2 / 2) for v in range(-6, 7))
    lf = m * np.log(f); lf -= lf.max(); g = np.exp(lf)
    return float((g * np.cos(th)).sum() / g.sum())
m = 4
for B0 in [0.3, 1.0, 3.0, 10.0, 30.0]:
    B = B0; seq = [B]; inc = False
    for it in range(12):
        cm = c_mix(B, m)
        Bn = -1 / (2 * math.log(cm ** m))
        inc |= Bn >= B
        B = Bn; seq.append(B)
    print(f"  B0={B0:5.1f}: " + " ".join(f"{x:.4g}" for x in seq[:8]) + f"  ... any increase: {inc}")
for B in [16.0, 64.0, 128.0]:
    cm = c_mix(B, m); print(f"  loss at B={B}: {B - (-1/(2*math.log(cm**m))):.3e}")

# ---------------- F5: T5 ----------------
ns = sorted(set(list(range(512, 6000)) + [int(x) for x in np.logspace(np.log10(6000), 6, 400)]))
ws = [math.exp(-2 * 2 * math.asinh(math.sin(math.pi / n)) * (n // 512)) for n in ns]
print(f"\nF5-T5 photon pair weight over {len(ns)} sides 512..1e6: min {min(ws):.6f} (e^(-4pi/512)={math.exp(-4*math.pi/512):.6f})")

# ---------------- F5: T7 ----------------
print("\nF5-T7 spectator gain, r=1, a=2^-k, gamma=a^5")
for k in [2, 5, 10, 20]:
    a = 2.0 ** -k; gam = a ** 5; Vv = a ** -4
    gain = 16 * math.log1p(math.exp(-gam * Vv)) - math.log1p(math.exp(-16 * gam * Vv))
    n = 1 / a; t = math.floor(n / 512)
    print(f"  k={k:2d}: gain={gain:.9f} (15 log2={15*math.log(2):.9f}); excited level at t=floor(n/512)={t}: {math.exp(-gam*n**3*t):.6f}")
