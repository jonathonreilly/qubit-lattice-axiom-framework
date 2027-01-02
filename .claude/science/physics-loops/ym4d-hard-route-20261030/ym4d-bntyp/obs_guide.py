"""GUIDE (no proof weight): grid check of the two-well chain C(beta, b) of Theorem OBS.
Criteria written before the run:
  G1  4 beta^2 E[R_{beta(x+y2)} | y0 = x] stays below 1 for every pin x on the grid (expected near 0.64);
  G2  1 - r_1 is small and decreases with t (expected of order 2 exp(-8t/3): the kink cost of the infinite chain is 2 b^2 r/((1-r)^2 sqrt(D)) = 8t/3;
      a first run printed a wrong prediction, exp(-2t/3), and had two numerical faults: cancellation in the tail integral and division by an underflowed Omega; both corrected, first output kept in obs_guide_run1.out);
  G3  the response R_theta computed from the general 1D formula never exceeds the bound (4.1).
A violation of G3 refutes (4.1); G1 above 1 at large t refutes Theorem OBS (i) at GUIDE level.
The response uses the general one-dimensional formula chi(w) = (1/m(w)) int_w^inf (s - mean) m(s) ds,
R = int chi^2 m, which does not use the mixture algebra of Step 4."""
import numpy as np, sys, math, resource
beta = 1.0
def kink_r(a):
    """kink exponent per unit t of the infinite chain: r/((1-r)^2 sqrt(D)), D = a^2 - 4 beta^2 (beta = 1)."""
    D = math.sqrt(a*a - 4.0); r = 2.0/(a + D)
    return r/((1 - r)**2*D)
def run(t, a=2.5, h=0.02):
    b = math.sqrt(t*beta)
    L = b/(a - 2*beta) + 6.0
    N = int(round(2*L/h)) + 1
    y = np.linspace(-L, L, N); h = y[1] - y[0]
    V = a*y*y/2 - (np.abs(b*y) + np.log1p(np.exp(-2*np.abs(b*y))))
    K = np.exp(-V[:, None]/2 + beta*np.outer(y, y) - V[None, :]/2)*h
    lam, U = np.linalg.eigh(K)
    lam0, lam1 = lam[-1], lam[-2]
    Om = np.abs(U[:, -1])
    with np.errstate(divide='ignore', invalid='ignore'):
        P = np.where(Om[:, None] > 1e-140, K*Om[None, :]/(lam0*Om[:, None]), 0.0)
    P2 = P @ P
    nu = Om**2; nu /= nu.sum()
    # response on the grid of theta = beta (y_i + y_j): index s = i + j
    R = np.empty(2*N - 1)
    thetas = beta*(2*y[0] + h*np.arange(2*N - 1))
    worst_ratio = 0.0
    T = b/math.sqrt(a)
    CT = 4*T*T*(2 + math.pi/4 + math.sqrt(2*math.pi)*T*math.exp(T*T/2))
    # quadrature grid for w, wider than the slice grid
    w = np.linspace(-L - 4, L + 4, 2*N); dw = w[1] - w[0]
    Vw = a*w*w/2 - (np.abs(b*w) + np.log1p(np.exp(-2*np.abs(b*w))))
    for lo in range(0, 2*N - 1, 400):
        th = thetas[lo:lo + 400]
        logm = th[:, None]*w[None, :] - Vw[None, :]
        logm -= logm.max(axis=1, keepdims=True)
        m = np.exp(logm); m /= m.sum(axis=1, keepdims=True)*dw
        mean = (m*w[None, :]).sum(axis=1, keepdims=True)*dw
        integrand = (w[None, :] - mean)*m
        # same-sign partial sums on each side of the mean (no cancellation)
        right = np.cumsum(np.where(integrand > 0, integrand, 0.0)[:, ::-1], axis=1)[:, ::-1]*dw
        left = np.cumsum(np.where(integrand < 0, -integrand, 0.0), axis=1)*dw
        tail = np.where(w[None, :] >= mean, right, left) - np.abs(integrand)*dw/2   # trapezoid end correction
        with np.errstate(divide='ignore', invalid='ignore'):
            chi2m = np.where(m > 1e-250, tail*tail/m, 0.0)
        Rth = chi2m.sum(axis=1)*dw
        R[lo:lo + 400] = Rth
        bound = (1 + CT*np.exp(-2*b*np.abs(th)/a))/a**2
        worst_ratio = max(worst_ratio, float((Rth/bound).max()))
    idx = np.arange(N)[:, None] + np.arange(N)[None, :]
    epsx = 4*beta**2*(P2*R[idx]).sum(axis=1)
    inner = np.abs(y) <= L - 3.0
    eps_sup = float(epsx[inner].max()); x_at = float(y[inner][epsx[inner].argmax()])
    eps_stat = float((nu*epsx).sum())
    Rmax = float(R.max())
    return dict(t=t, N=N, r1=lam1/lam0, gap=1 - lam1/lam0, eps_sup=eps_sup, x_at=x_at, eps_stat=eps_stat,
                R0_a2=Rmax*a*a, eps_supform=4*beta**2*Rmax, G3_worst_ratio=worst_ratio,
                a=a, eps_typ=4*beta**2/a**2,
                pred_gap=2*math.exp(-2*t*kink_r(a)))
if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith('a=')]
    aa = [float(x[2:]) for x in sys.argv[1:] if x.startswith('a=')] or [2.5]
    for t in [float(s) for s in args] or [2.0, 3.0, 5.0, 8.0, 10.0]:
        d = run(t, a=aa[0])
        print("\t".join(f"{k}={v:.6g}" for k, v in d.items()), flush=True)
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 2*2**30, "RSS above 2 GB"
