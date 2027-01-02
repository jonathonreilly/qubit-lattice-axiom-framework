"""Row 2300 GUIDE checks (floating point; never a proof step).

G1: s_q <= w and s_q/w >= 1-p_q on a grid (row 2282 truncation, second calculation).
G1b: Haar moments of the half-trace x = u0: E[x^(2a)] = (2a-1)!!/prod_{s<a}(4+2s).
G2: Weyl sandwich on 2D SU(2) Wilson transfer on a spatial circle of D links.
G3: trace route Phi_q(D) >= (q-1) log(1+theta_{qD}(D)) and the four-shape bounds,
    on a free massive lattice scalar; Phi from determinants, theta from the oscillator spectrum.
"""
import math
import numpy as np
from scipy import special, stats

out = []
def say(s):
    print(s)
    out.append(s)

# ---------------- G1 ----------------
xs = np.linspace(-1.0, 1.0, 2001)
worst_upper = 0.0
worst_lower = 0.0
for beta in [0.5, 1.0, 2.0, 4.0, 8.0]:
    w = np.exp(-beta * (1 - xs))
    for q in range(0, 31):
        j = np.arange(q + 1)
        # s_q(x) = e^{-2beta} sum_j beta^j (1+x)^j / j!
        terms = np.exp(np.outer(np.log(np.maximum(1 + xs, 1e-300)), j) * 1.0
                       + j * math.log(beta) - special.gammaln(j + 1))
        terms[:, 0] = 1.0
        terms[xs <= -1.0, 1:] = 0.0
        s = math.exp(-2 * beta) * terms.sum(axis=1)
        pq = stats.poisson.sf(q, 2 * beta)
        worst_upper = max(worst_upper, float(np.max((s - w) / w)))
        worst_lower = max(worst_lower, float(np.max((1 - pq) - s / w)))
        # independent path: s_q/w = Poisson cdf at mean beta(1+x)
        cdf = stats.poisson.cdf(q, beta * (1 + xs))
        assert np.max(np.abs(cdf - s / w)) < 1e-10
say(f"G1 worst relative excess of s_q over w: {worst_upper:.3e}; worst shortfall below 1-p_q: {worst_lower:.3e}")

# Haar: x = cos(theta), density (2/pi) sin^2(theta) on [0,pi]
th, wt = np.polynomial.legendre.leggauss(400)
th = (th + 1) * math.pi / 2
wt = wt * math.pi / 2 * (2 / math.pi) * np.sin(th) ** 2
worst = 0.0
for a in range(0, 12):
    num = 1.0
    for i in range(1, 2 * a, 2):
        num *= i
    den = 1.0
    for s_ in range(a):
        den *= (4 + 2 * s_)
    exact = num / den
    quad = float(np.sum(wt * np.cos(th) ** (2 * a)))
    worst = max(worst, abs(quad - exact) / exact)
say(f"G1b Haar moment formula, a=0..11, worst relative error {worst:.2e}")

# ---------------- G2 ----------------
def char_coeffs(f, jmax):
    """a_j = int f(U) chi_j(U) dU for class function f(theta)."""
    vals = f(np.cos(th))
    res = []
    for n in range(2 * jmax + 1):  # n = 2j
        chi = np.sin((n + 1) * th) / np.sin(th)
        res.append(float(np.sum(wt * vals * chi)))
    return np.array(res)

say("G2: 2D SU(2) on a spatial circle of D links (exact transfer eigenvalues (a_j/d_j)^D)")
viol = 0
for beta in [1.0, 2.0, 3.0]:
    for q in [2, 4, 8, 16]:
        for D in [4, 16, 64]:
            jmax = 20
            a = char_coeffs(lambda x: np.exp(-beta * (1 - x)), jmax)
            def sq(x, q=q, beta=beta):
                tot = np.zeros_like(x)
                for jj in range(q + 1):
                    tot += beta ** jj * (1 + x) ** jj / math.factorial(jj)
                return math.exp(-2 * beta) * tot
            at = char_coeffs(sq, jmax)
            d = np.arange(1, 2 * jmax + 2)
            lam = (a / d) ** D
            lamt = (np.maximum(at, 0) / d) ** D
            # bessel check of normalization: a_j/(d_j a_0) = I_{2j+1}(beta)/I_1(beta)
            ratio = (a / d) / a[0]
            bess = special.iv(np.arange(1, 2 * jmax + 2), beta) / special.iv(1, beta)
            assert np.max(np.abs(ratio - bess)) < 1e-9, (beta, np.max(np.abs(ratio - bess)))
            pq = stats.poisson.sf(q, 2 * beta)
            eps = 1 - (1 - pq) ** D
            dev = float(np.max(np.abs(lamt - lam)) / lam[0])
            if dev > eps + 1e-12:
                viol += 1
            if beta == 2.0 and D == 16:
                say(f"  beta={beta} q={q} D={D}: max|lam~-lam|/lam0={dev:.3e} <= eps={eps:.3e}; "
                    f"slow count exact={int(np.sum(-D*np.log(lam[1:]/lam[0]) <= 1))} "
                    f"trunc={int(np.sum((lamt[1:] > 0) & (-D*np.log(np.maximum(lamt[1:],1e-300)/lamt[0]) <= 1)))}")
say(f"G2 Weyl-sandwich violations: {viol}; Bessel normalization a_j/(d_j a_0)=I_(2j+1)/I_1 checked")

# ---------------- G3 ----------------
def F_scalar(sides, m):
    """log Z up to a per-site constant: -1/2 sum_p log(m^2 + sum 4 sin^2(p_i/2))."""
    grids = np.meshgrid(*[4 * np.sin(np.pi * np.arange(n) / n) ** 2 for n in sides], indexing="ij")
    lap = sum(grids)
    return -0.5 * float(np.sum(np.log(m * m + lap)))

def log1ptheta(spatial, t, m):
    grids = np.meshgrid(*[4 * np.sin(np.pi * np.arange(n) / n) ** 2 for n in spatial], indexing="ij")
    w2 = m * m + sum(grids)
    E = np.arccosh(1 + w2 / 2)
    return -float(np.sum(np.log1p(-np.exp(-t * E))))

say("G3: free massive lattice scalar, Phi_2(D) vs log(1+theta) on the four shapes at time D")
worst = -1e9
for D in [4, 6, 8, 10]:
    for m in [0.05, 0.2, 0.5, 1.0]:
        Phi2 = 16 * F_scalar([D] * 4, m) - F_scalar([2 * D] * 4, m)
        shapes = [[D, D, D], [2 * D, D, D], [2 * D, 2 * D, D], [2 * D, 2 * D, 2 * D]]
        wts = [8, 4, 2, 1]
        lt = [log1ptheta(s, D, m) for s in shapes]
        for w_, l_ in zip(wts, lt):
            worst = max(worst, w_ * l_ - Phi2)
        # direct telescoped identity check: Phi2 = 8a1+4a2+2a3+a4 >= sum w_j log(1+theta_j)
        if D == 8:
            say(f"  D={D} m={m}: Phi_2={Phi2:.6f}; w_j*log(1+theta_j) = "
                + ", ".join(f"{w_*l_:.6f}" for w_, l_ in zip(wts, lt))
                + f"; sum={sum(w_*l_ for w_, l_ in zip(wts, lt)):.6f}")
say(f"G3 worst value of w_j log(1+theta_j) - Phi_2 (must be <= 0): {worst:.3e}")

# q-fold version on the cube qD at time D, q=2,3,4
worst = -1e9
for D in [3, 4, 5]:
    for q in [2, 3, 4]:
        for m in [0.1, 0.5]:
            Phiq = q ** 4 * F_scalar([D] * 4, m) - F_scalar([q * D] * 4, m)
            l = log1ptheta([q * D] * 3, D, m)
            worst = max(worst, (q - 1) * l - Phiq)
say(f"G3b worst (q-1)log(1+theta_qD(D)) - Phi_q(D) (must be <= 0): {worst:.3e}")

open(__file__.replace("guide.py", "guide.out"), "w").write("\n".join(out) + "\n")
