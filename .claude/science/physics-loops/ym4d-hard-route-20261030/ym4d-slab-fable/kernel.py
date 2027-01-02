"""Universal response kernel mu(k) = sin k_s / lambda(k); tails L_n(R) and L_inf(R)."""
import numpy as np, json
from scipy.special import gamma

def m_real(n):
    k = 2 * np.pi * np.fft.fftfreq(n)
    ks, k1, k2 = np.meshgrid(k, k, k, indexing="ij", sparse=True)
    lam = (2 - 2 * np.cos(ks)) + (2 - 2 * np.cos(k1)) + (2 - 2 * np.cos(k2))
    lam[0, 0, 0] = 1.0
    mu = np.sin(ks) / lam
    mu[0, 0, 0] = 0.0
    mx = np.fft.ifftn(mu)          # purely imaginary, odd in x_s
    return -mx.imag                 # = (1/2)[G(x+s) - G(x-s)] up to sign

def shell_sums(a2, n):
    c = np.arange(n); c = np.where(c > n // 2, c - n, c)
    r = np.maximum(np.maximum(np.abs(c)[:, None, None], np.abs(c)[None, :, None]), np.abs(c)[None, None, :])
    return np.bincount(r.ravel(), weights=a2.ravel(), minlength=n // 2 + 1)

def L_n(n):
    """array L_n(R), R = 0..n/2  (cube window)."""
    m = m_real(n)
    cs = shell_sums(m * m, n)
    return 4 * (cs.sum() - np.cumsum(cs))

def centered(a, n, h):
    idx = np.r_[0:h + 1, n - h:n]
    return a[np.ix_(idx, idx, idx)]

if __name__ == "__main__":
    G0 = np.sqrt(6) / (32 * np.pi ** 3) * gamma(1 / 24) * gamma(5 / 24) * gamma(7 / 24) * gamma(11 / 24) / 6
    W1 = 2 * (G0 - 1 / 6)
    print("G_inf(0) = %.12f ; W1(inf) = 2(G0-1/6) = %.12f" % (G0, W1))
    h = 48
    ms = {}
    for n in (64, 128, 256):
        m = m_real(n)
        print("n=%d: W1(n)=4 sum m^2 = %.10f ; m(1,0,0)=%.10f m(4,0,0)=%.10f m(8,3,0)=%.10f m(16,0,0)=%.10f" % (
            n, 4 * (m * m).sum(), m[1, 0, 0], m[4, 0, 0], m[8, 3, 0], m[16, 0, 0]), flush=True)
        ms[n] = centered(m, n, min(h, n // 2 - 1)).copy() if n > 64 else None
        if n == 64: m64 = (m[1, 0, 0], m[4, 0, 0], m[8, 3, 0], m[16, 0, 0])
        if n == 128: m128 = (m[1, 0, 0], m[4, 0, 0], m[8, 3, 0], m[16, 0, 0])
        if n == 256: m256 = (m[1, 0, 0], m[4, 0, 0], m[8, 3, 0], m[16, 0, 0])
        del m
    print("image-correction scaling (m128-m64)/(m256-m128) (expect 8):", [(a - b) / (c - a) for a, b, c in zip(m128, m64, m256)])
    minf = (8 * ms[256] - ms[128]) / 7
    nn = 2 * h + 1
    cs = shell_sums(minf * minf, nn)[:h + 1]
    Linf = W1 - 4 * np.cumsum(cs)
    kap = 0.5 / np.pi ** 2 * 1.7408395027342063
    print("R, L_inf(R), (R+1/2) L_inf(R)   [kappa_sq = %.6f]" % kap)
    for R in (0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48):
        print("  %2d  %.8f  %.6f" % (R, Linf[R], (R + 0.5) * Linf[R]))
    json.dump({"Linf": Linf.tolist(), "W1": W1}, open("Linf.json", "w"))
