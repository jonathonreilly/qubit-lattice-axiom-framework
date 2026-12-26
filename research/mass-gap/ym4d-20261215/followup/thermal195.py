"""TV195 finite self-tests. Run with python3 -B -W error thermal195.py."""
from fractions import Fraction
from math import exp, log
import numpy as np


def alternating():
    # A noncommuting slab with a genuine remainder. Independent orientation
    # values should not be identified on this torus. Integer arithmetic.
    t = np.array([[4, 1], [1, 3]], dtype=object)
    k = np.array([[3, 4], [1, 2]], dtype=object)
    matpow = np.linalg.matrix_power
    n, w = 19, 2
    z = int(matpow(t, n).trace())
    rows = []
    for h in (k, k.T):
        seq = [Fraction((matpow(h @ h.T, j) @ matpow(t, n - 2*j*w)).trace(), z)
               for j in range(n//(2*w) + 1)]
        one = Fraction((h @ matpow(t, n-w)).trace(), z)
        assert all(b*b <= a*c for a, b, c in zip(seq, seq[1:], seq[2:]))
        assert one**2 <= seq[1] and one**(2*(len(seq)-1)) <= seq[-1]
        rows.append(seq[-1])
    assert rows[0] != rows[1]


def two_dimensional_control():
    # Analogue of (2) with 4 images. Nearest-neighbor Ising, nonzero field,
    # two distinct cell readings, both periods with a remainder.
    def transfer(width):
        s = 1.0 - 2.0*((np.arange(2**width)[:, None] >> np.arange(width)) & 1)
        row = .21*np.sum(s*np.roll(s, -1, axis=1), axis=1) + .04*s.sum(axis=1)
        t = np.exp(.21*s@s.T + .5*(row[:, None] + row[None, :]))
        return t, s

    n, w, b, d = 26, 8, 6, 6
    mp = np.linalg.matrix_power
    T, s = transfer(w)
    R, r = transfer(d)
    Z = mp(T, n).trace()
    Zc = mp(R, b).trace()
    A = log(Zc) - (b*d)/(n*w)*log(Z)
    rho = n/(2*(n//(2*b))*b)*w/((w//d)*d)
    assert 0 < A < .5 and rho > 1

    def marks(arr):
        return 1.4*arr[:, 1] - .9*arr[:, 2], .35*arr[:, 2]*arr[:, 1]

    f, g = marks(s)
    p12 = (mp(T, b//2)*mp(T, n-b//2).T)/Z
    p0 = mp(R, b).diagonal()/Zc
    assert abs(p12.sum()-1) < 1e-12
    lhs = 4*log((p12*np.exp((f[:, None]+g[None, :])/4)).sum())
    rhs = 2*rho*A + sum(log(p0 @ np.exp(v)) for v in marks(r))
    assert lhs < rhs
    mask = s[:, 1] > 0
    p = p12[mask][:, mask].sum()
    qc = p0[r[:, 1] > 0].sum()
    assert qc >= exp(-rho*A)*p**2
    return A, rhs - lhs


def thermal_controls():
    # Test the sign and the endpoint bound for asymmetric slab entries,
    # including an actual negative energy difference.
    H, w, l = 64, 3, 5
    lam = np.array([1., .97, .82])
    M = np.array([[.4, .21, .3], [.15, .5, .2], [.1, .32, .35]])
    wt = M**2 * lam[:, None]**(H-2*w) / (lam**H).sum()
    E = np.log(lam[:, None]/lam[None, :])
    exact = np.sum(wt*np.exp(-l*E))
    clipped = np.sum(wt*np.exp(-l*np.maximum(0, E)))
    endpoint = np.sum(wt*np.exp(-(H-2*w)*E))
    assert 0 < exact-clipped <= endpoint*l/(exp(1)*(H-2*w-l))
    # Pure static, gapped, gapless positive spectra, at two finite waits.
    gapped = lambda t: exp(-t)
    gapless = lambda t: 1/(1+t)**2
    assert gapped(1) > gapped(2) and gapless(1) > gapless(2)
    assert gapless(128) > exp(-.1*128) and gapped(128) < exp(-.1*128)
    # A moving thermal period cannot exclude a level tending to zero.
    slow = [log(1 + exp(-n)) for n in (2, 4, 8, 16)]
    assert slow[0] > slow[-1] and exp(-1/16) > exp(-1/2)
    # A fixed rare label costs the same as an equally likely one after q grows.
    p = 1/2**20
    bound = lambda q: log(p**(16/q) + (1-p)**(16/q))
    assert bound(16) == 0 and log(2)-.0002 < bound(10**6) < log(2)
    assert -p*log(p)-(1-p)*log(1-p) < .0001


def median_contraction():
    # Exact finite enumeration by binomial weights for independent signs.
    # Test the exponential tail and (3) in a regime where the latter improves
    # appreciably on the input variance. Natural logarithms.
    from math import comb
    q, eta = 512, 1/8
    c = (log(2)+eta*log(eta)+(1-eta)*log(1-eta))/16
    pmf = [Fraction(comb(q, k), 2**q) for k in range(q+1)]
    var = sum(v*Fraction(2*k-q, q)**2 for k, v in enumerate(pmf))
    assert var == Fraction(1, q)
    assert sum(pmf[int((1-eta)*q):]) < exp(-c*q)
    assert (1+eta)*var < 1+8*exp(-c*q) < 1+eta
    # A static color violates any analogous strict contraction at zero
    # pressure cost. Its correct limiting pressure cost is log 2.
    assert 1+eta > 1+8*exp(-c*q)


if __name__ == "__main__":
    alternating()
    cost, slack = two_dimensional_control()
    thermal_controls()
    median_contraction()
    print("TV195 finite checks passed")
    print(f"2D pressure cost {cost:.9g}, log inequality slack {slack:.9g}")
