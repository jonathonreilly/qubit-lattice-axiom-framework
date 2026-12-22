"""Local duplicate tests by direct summation and Gaussian Schur complements."""
import numpy as np

rng = np.random.default_rng(341)
residuals = []


def compare(a, b):
    residuals.append(float(np.max(np.abs(a-b) / (1 + np.abs(a) + np.abs(b)))))


# Enumerate the start, both outgoing steps and remote row for a two-bit chain.
states = np.array([[-1., -1.], [-1., 1.], [1., -1.], [1., 1.]])
v = np.exp(0.16 * np.prod(states, axis=1))
step = np.exp((states * [0.65, 0.43]) @ states.T) * np.outer(v, v)
step /= np.linalg.eigvalsh(step)[-1]
U = rng.normal(size=step.shape)
mark = (U @ step) / step
adj = (U.T @ U @ step) / step
wrong = (U @ U.T @ step) / step
h = mark[:, :, None] * mark[:, None, :] - adj[:, :, None]
off = mark[:, :, None] * mark[:, None, :] - wrong[:, :, None]
negative = []
for j in range(4, 10):
    for k in range(1, j//2+1):
        a, b = j-k, j+k
        A = np.linalg.matrix_power(step, a)
        B = np.linalg.matrix_power(step, b)
        G = np.linalg.matrix_power(step, j)
        Z = np.sum(G**2)
        g = step[:, :, None] * np.linalg.matrix_power(step, a-1)[None, :, :]
        pair = g[:, :, None, :] * g[:, None, :, :]
        compare(np.sum(pair * h[..., None], axis=0), 0.)
        negative.append(np.max(abs(np.sum(pair * off[..., None], axis=0))))
        prob = pair * (B / A)[:, None, None, :] / Z
        law = A[:, :, None] * np.linalg.matrix_power(step, k)[None, :, :] * G[:, None, :] / Z
        pa = (U @ A) / A
        pj = (U @ G) / G
        compare(np.sum(prob * h[..., None]), np.sum(law * (pa[:, :, None]-pj[:, None, :])**2))
        # A single-link conditional with the other bit and the two adjacent steps.
        ref = pair.sum(-1).reshape(2, 2, 4, 4)
        P = prob.sum(-1).reshape(ref.shape)
        q = ref / ref.sum(0)
        short = np.sum(P * np.log((P / P.sum(0)) / q))
        full = prob.reshape(2, 2, 4, 4, 4)
        both = np.sum(full * np.log((full / full.sum(0)) / q[..., None]))
        assert 0 < short < both
print(f"wrong adjoint smallest residual {min(negative):.3g}")
assert min(negative) > 1e-3


def cyclic(n, w):
    shift = np.roll(np.eye(n), 1, axis=1)
    return 2*np.cosh(w)*np.eye(n) - shift - shift.T


# Change only the two-pin marginal of the ordinary precision, using the
# Schur complement of a different cycle. No hyperbolic interpolation here.
cases = 0
wrong_time = []
for j, k in [(5, 1), (8, 4), (11, 3), (14, 1)]:
    a, b = j-k, j+k
    for w in (0.05, 0.19, 0.41):
        pins = np.ix_([0, a], [0, a])
        prec = cyclic(2*a, w)
        base = np.linalg.inv(prec)
        true = np.linalg.inv(cyclic(2*j, w))
        tilt = prec.copy()
        tilt[pins] += np.linalg.inv(true[pins]) - np.linalg.inv(base[pins])
        cov = np.linalg.inv(tilt)
        compare(cov[pins], true[pins])
        force = (prec - tilt)[0]
        f = force @ cov
        t = np.minimum(np.arange(2*a), 2*a-np.arange(2*a))
        expected = -np.sinh(t*w)*np.sinh(k*w)/(np.sinh(a*w)*np.sinh(j*w))
        compare(f, expected)
        wrong_time.append(np.max(abs(f - np.roll(expected, 1))))
        square = 2*np.sinh(w)/np.tanh(j*w)*np.sinh(k*w)**2/(np.sinh(a*w)*np.sinh(b*w))
        compare(force @ f, square)
        for R in (1, 2, a):
            for mask in (t <= R, (t <= R) | (a-t <= R)):
                idx = np.flatnonzero(mask)
                sub = np.ix_(idx, idx)
                nprec = np.linalg.inv(cov[sub])
                bprec = np.linalg.inv(base[sub])
                projected = f[idx] @ nprec @ f[idx]
                local = (bprec - nprec)[0]
                compare(projected, local @ cov[sub] @ local)
                ratio = bprec[0, 0] / nprec[0, 0]
                diff = nprec[0, 1:] / nprec[0, 0] - bprec[0, 1:] / bprec[0, 0]
                change = diff @ cov[sub][1:, 1:] @ diff
                compare(projected, bprec[0, 0]*((ratio-1)**2/ratio + bprec[0, 0]*change))
                energy = f[idx] @ bprec @ f[idx]
                assert 0.5*projected - 1e-12 <= energy <= 1.5*projected + 1e-12
                cases += 1
print(f"{cases} restrictions, smallest time slip {min(wrong_time):.3g}")
print(f"{len(residuals)} identities, maximum scaled error {max(residuals):.3g}")
assert min(wrong_time) > 1e-5 and max(residuals) < 1e-11
