# GUIDE for mechanism (P): log-concavity of the Haar density of x = Re tr U / N. Floating point guide only.
import numpy as np, sys
rng = np.random.default_rng(20261206)

def hist_su(N, nsamp, bins):
    # Weyl integration by importance sampling: angles uniform on the torus T^{N-1}, weight = |Vandermonde|^2
    edges = np.linspace(-1, 1, bins + 1)
    h = np.zeros(bins); h2 = np.zeros(bins)
    chunk = 2_000_000
    done = 0
    while done < nsamp:
        m = min(chunk, nsamp - done)
        th = rng.uniform(-np.pi, np.pi, size=(m, N - 1))
        th = np.concatenate([th, -th.sum(axis=1, keepdims=True)], axis=1)
        z = np.exp(1j * th)
        w = np.ones(m)
        for i in range(N):
            for j in range(i + 1, N):
                w *= np.abs(z[:, i] - z[:, j]) ** 2
        x = z.real.sum(axis=1) / N
        idx = np.clip(np.digitize(x, edges) - 1, 0, bins - 1)
        h += np.bincount(idx, weights=w, minlength=bins)
        h2 += np.bincount(idx, weights=w * w, minlength=bins)
        done += m
    err = np.sqrt(np.maximum(h2 - h * h / nsamp, 0))  # std of the sum
    return edges, h, err

def test(name, centers, h, err, nsig=4.0):
    # second difference of log h; violation of concavity if d2 > nsig * sigma on bins with good statistics
    good = h > 0
    lo = np.where(good)[0].min(); hi = np.where(good)[0].max()
    L = np.log(h[lo:hi + 1]); rel = err[lo:hi + 1] / h[lo:hi + 1]
    d2 = L[2:] - 2 * L[1:-1] + L[:-2]
    s = np.sqrt(rel[2:] ** 2 + 4 * rel[1:-1] ** 2 + rel[:-2] ** 2)
    c = centers[lo:hi + 1][1:-1]
    ok = rel[1:-1] < 0.05
    viol = (d2 > nsig * s) & ok & (d2 > 1e-9)
    print(f"{name}: support bins {lo}..{hi}, tested {ok.sum()}, violations {viol.sum()}",
          ("at x=" + ",".join(f"{v:.3f}" for v in c[viol][:12])) if viol.any() else "",
          f"max d2/sigma={np.max((d2/np.maximum(s,1e-300))[ok]):.2f}, max d2={np.max(d2[ok]):.2e}")
    return viol.sum()

for bins in (40, 80):
    edges = np.linspace(-1, 1, bins + 1); c = 0.5 * (edges[1:] + edges[:-1])
    # analytic controls, integrated exactly over bins
    F2 = lambda x: (x * np.sqrt(1 - x * x) + np.arcsin(x)) / np.pi      # SU(2) cdf (up to const)
    F1 = lambda x: np.arcsin(x) / np.pi                                   # U(1) cdf
    test(f"U(1) analytic bins={bins}", c, np.diff(F1(edges)), 1e-12 * np.ones(bins))
    test(f"SU(2) analytic bins={bins}", c, np.diff(F2(edges)), 1e-12 * np.ones(bins))
    # SO(3): y = (4x^2-1)/3 in [-1/3, 1]; x = sqrt((3y+1))/2, cdf of |x|
    ey = np.linspace(-1/3, 1, bins + 1); cy = 0.5 * (ey[1:] + ey[:-1])
    G = lambda y: 2 * F2(np.sqrt(np.clip(3 * y + 1, 0, 4)) / 2)
    test(f"SO(3) adjoint analytic bins={bins}", cy, np.diff(G(ey)), 1e-12 * np.ones(bins))
    for N, ns in ((2, 4_000_000), (3, 40_000_000), (4, 40_000_000), (5, 60_000_000), (6, 60_000_000)):
        e, h, err = hist_su(N, ns, bins)
        test(f"SU({N}) Weyl-MC n={ns} bins={bins}", c, h, err)
    sys.stdout.flush()
