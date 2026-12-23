"""Finite author checks of TE, CH and FL. No Wilson-limit assertion."""
from itertools import product
from math import exp, log
import numpy as np
from numpy.linalg import matrix_power as power
from scipy.integrate import quad


def check_ends():
    spins = np.array(list(product([-1, 1], repeat=3)))
    k = np.exp(0.41 * (spins @ spins.T))
    d = np.exp(0.23 * spins[:, 0] * spins[:, 1] - 0.31 * spins[:, 0] * spins[:, 2])
    proj = (np.eye(8) + np.eye(8)[::-1]) / 2
    transfer = proj @ (d[:, None] * k * d)
    transfer /= np.linalg.eigvalsh(transfer)[-1]
    vals, rot = np.linalg.eigh(transfer)
    assert sum(abs(vals) < 1e-12) == 4
    s = spins[::2, :2]
    conv = np.exp(0.41 * (s @ s.T))
    raw = np.array([[1, 2, -3, 0], [0, 4, 1, 0], [3, 1, 1, 1], [2, 0, 0, -1.]])
    a = (raw + raw[::-1, ::-1]) / 2
    u = np.kron(a @ conv, np.eye(2)) * d / d[:, None]
    w = np.kron(conv @ a, np.eye(2)) * d[:, None] / d
    v = w - u
    assert np.max(abs(u - u.T)) > 1
    assert np.max(abs(transfer @ u - w @ transfer)) < 1e-13
    vv = (rot.T @ v @ rot) ** 2
    for left, right in [(3, 4), (4, 6), (3, 9)]:
        n = left + right
        z = np.trace(power(transfer, n))
        ka, kb = (power(transfer, i) for i in (left, right))
        exact = np.trace((kb @ u @ ka - ka @ u @ kb) @ v.T) / z
        spectral = sum(vals**t @ vv @ vals**(n-t) for t in range(left, right)) / z
        assert exact > 1e-5 and abs(exact - spectral) < 2e-12
        pins = ka * kb / z
        total = 0.
        for i, base, other, sign in [(left, ka, kb, 1), (right, kb, ka, -1)]:
            # Enumerate first/last interior spins on BOTH arms. No transfer
            # eigenvectors enter this calculation or its conditional average.
            g = np.array([np.outer(transfer[:, p], transfer[q])
                          for p, q in product(range(8), repeat=2)])
            mg = u @ g @ v.T - u.T @ g @ v
            g, mg = g.reshape(64, -1), mg.reshape(64, -1)
            weights = power(transfer, i - 2).ravel()
            assert np.max(abs(weights @ g - base.ravel())) < 1e-14
            worst = 0.
            for h, j in product(range(2), repeat=2):
                cols = np.arange(64).reshape(8, 8)[h::2, j::2].ravel()
                mat = mg[:, cols] @ g[:, cols].T
                norm = g[:, cols] @ g[:, cols].T
                assert np.max(abs((mat + mat.T) / norm)) < 1e-11
                worst = max(worst, np.max(abs(mat / norm)))
            assert worst > 1e-2
            def duplicate(x, y):
                return ((x * weights[:, None])[:, None, :]
                        * (y * weights[:, None])[None, :, :])
            change = (other / base).ravel() / z
            mean = np.sum((duplicate(mg, g) + duplicate(g, mg)) * change) / 2
            assert abs(mean - sign * exact) < 1e-12
            ref = duplicate(g, g)
            tilt = ref * change
            ref /= np.sum(ref)
            kl = np.sum(tilt * np.log(tilt / ref))
            assert abs(kl - np.sum(pins * np.log(pins / (base**2 / np.sum(base**2))))) < 1e-13
            # Erase the first spin only on the starting row.
            t0, p0 = (x.reshape(64, 64, 2, 32).sum(axis=2) for x in (tilt, ref))
            eta = kl - np.sum(t0 * np.log(t0 / p0))
            assert 0 < eta <= kl
            total += kl
            print('periods', left, right, 'arm', i, 'mean', mean,
                  'unpaired residual', worst, 'conditional divergence', eta)
        assert abs(total - log(np.sum(ka**2)*np.sum(kb**2)/z**2)) < 2e-13
    # Substituting W for V on an unrestricted matrix unit breaks the sign.
    t = np.diag([1., .4])
    unit = np.array([[0., 0.], [1., 0.]])
    wrong = np.trace((power(t, 5) @ unit @ power(t, 3)
                      - power(t, 3) @ unit @ power(t, 5)) @ (.4 * unit.T))
    assert wrong < 0
    print('wrong final mark', wrong)


def check_heat():
    # Direct radial quadrature for reflected exponential tilts on S^3.
    ratios = []
    for k in (.3, 2., 11., 71.):
        def integral(f):
            return quad(lambda t: np.sin(t)**2 * exp(-k*(1+np.cos(t))) * f(np.cos(t)),
                        0, np.pi, epsabs=1e-13, epsrel=1e-12)[0]
        ratios.append(integral(lambda x: -2*k*x) / integral(lambda x: k*k*(1-x*x)))
    assert max(abs(x-2/3) for x in ratios) < 5e-13
    print('antipodal ratios', ratios)
    # Heterogeneous binary replacement noise, correlated first law. The
    # survival probabilities bound each output divergence by convexity.
    ref = np.array([[.1, .9], [.65, .35], [.23, .77]])
    probs = np.einsum('i,j,k->ijk', *ref)
    inp = np.arange(1., 9.).reshape(2, 2, 2)
    inp[0, 0, 0] = 19.
    inp /= inp.sum()
    def kl(p, q):
        return np.sum(p * np.log(p / q))
    prev = 0.
    kept = 0.
    out = inp
    for i, keep in enumerate([.1, 1., .4]):
        axes = tuple(range(i+1, 3))
        part = kl(inp.sum(axis=axes), probs.sum(axis=axes))
        kept += keep * (part - prev)
        prev = part
        out = keep * out + (1-keep) * out.sum(axis=i, keepdims=True) * ref[i].reshape(
            tuple(2 if j == i else 1 for j in range(3)))
    assert 0 < kl(out, probs) < kept < prev
    print('output, chain upper, clean', kl(out, probs), kept, prev)


def check_drop():
    # Log heat of four independent two-level factors.
    def a(n):
        return np.log1p(np.exp(-n*np.array([.014, .061, .13, .34]))).sum()
    def h(n):
        return 2*a(n)-a(2*n)
    residual = []
    for n in range(4, 128, 2):
        def cur(i):
            return a(i-2) - 2*a(i) + a(i+2)
        rhs = 2*sum(cur(i) for i in range(n+2, 2*n+1, 2)) + cur(2*n+2)
        residual.append(abs(h(n) - h(n+2) - rhs))
        assert rhs > 0
    assert max(residual) < 1e-13
    for length in [2, 16, 34, 128]:
        summed = sum(log(h(i)/h(i+length)) for i in range(64, 128, 2))
        assert 0 < summed <= length/2 * log(h(64)/h(128+length))
    print('signed increment residual', max(residual))


if __name__ == '__main__':
    check_ends()
    check_heat()
    check_drop()
