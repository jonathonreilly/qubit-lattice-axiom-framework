"""Finite quadrature controls for ER and NP. No SU(2) limit inference."""
import numpy as np

size = 40
x = (2 * np.pi / size) * np.arange(size)
y = x[:, None]
beta = 1.18
errors = []


def compare(a, b):
    errors.append(float(abs(a - b) / (1 + abs(a) + abs(b))))


def weight(u, v):
    return np.exp(beta * np.cos(u - v) + 0.32 * (np.cos(u) + np.cos(v)))


def score(u, v):
    return -beta * np.sin(u - v) - 0.32 * np.sin(u)


def velocity(u):
    return 1 + 0.4 * np.sin(2 * u)


raw = weight(y, x)
step = raw / np.linalg.eigvalsh(raw)[-1]
powers = [np.eye(size)]
for _ in range(32):
    powers.append(powers[-1] @ step)
tr = [np.trace(k) for k in powers]
ds = score(y, x) * step
half = 0.4 * np.cos(2 * y)


def deriv(t):
    return ds @ powers[t - 1]


def skew(t):
    return velocity(y) * deriv(t) + half * powers[t]


def entropy(p, q):
    return np.sum(p * np.log(p / q))


# Direct joint row sums versus the two insertion traces in NP (3).
wrong = []
for n in (8, 12, 16, 20):
    j = n // 2
    for k in range(1, j // 2 + 1):
        a, b = j - k, j + k
        A, B = powers[a], powers[b]
        pins = A * B / tr[n]
        pa, pb = deriv(a) / A, deriv(b) / B
        mid = powers[j] ** 2 / tr[n]
        pj = deriv(j) / powers[j]
        cross = np.sum(pins * pa * pb)
        compare(cross, np.sum(mid * pj**2))
        variance = np.sum(pins * pa**2) - cross
        three = A[:, :, None] * powers[k][None, :, :] * powers[j][:, None, :] / tr[n]
        compare(variance, np.sum(three * (pa[:, :, None] - pj[:, None, :])**2))
        w = np.sum(pins * (pa - pb)**2)
        assert 0 < w <= variance
        cost = entropy(pins, A**2 / tr[2*a]) + entropy(pins, B**2 / tr[2*b])
        compare(cost, np.log(tr[2*a] * tr[2*b] / tr[n]**2))
        if 2 * k == j:
            # Keep the starting and both remote rows. Integrate the opposite one.
            law = A[:, :, None] * A[:, None, :] * powers[j][None, :, :] / tr[n]
            compare(np.sum(law * (pa[:, :, None] - pa[:, None, :])**2), 2 * variance)
        # Do not use skewness for either pin expectation.
        trace = np.trace(skew(a) @ skew(b)) * (-1 / tr[n])
        assert trace > 0
        for r in sorted({1, k}):
            joint = A[:, :, None] * powers[r][None, :, :] * powers[b-r][:, None, :] / tr[n]
            mark = skew(r) / powers[r]
            first = np.sum(joint * (skew(a)/A)[:, :, None] * mark[None, :, :])
            bridge = (powers[k-r] @ powers[j].T)
            compare(np.sum(joint), 1)
            compare(np.max(abs(bridge - powers[b-r])), 0)
            remote = np.einsum('xz,zu,uv,xv->', A, skew(r), powers[k-r], skew(j)) / tr[n]
            compare(first, -trace)
            compare(remote, trace)
            wrong.append(abs(first - trace))

# Enumerate both observed first steps y and w of the length-three bridges.
a, b = 3, 5
A, B = powers[a], powers[b]
pins = A * B / tr[8]
base = A**2 / tr[6]
ratio = pins / base
s = score(y, x)
t = -beta * np.cos(y - x) - 0.32 * np.cos(y)
target = np.sum(pins * deriv(a) / A * (deriv(a) / A - deriv(b) / B))
tau = target / 4
large = y + 0.03 * s
changed = y + tau * s
jac = 1 + tau * t
assert jac.min() > 0
total = np.zeros(8)
for z in range(size):
    g = step * powers[2][:, z]
    ref = g[:, :, None] * g[:, None, :] / tr[6]
    prob = ref * ratio[:, z, None, None]
    cond = np.log(ratio[:, z, None, None]) - np.log(prob.sum(0) / ref.sum(0))
    # Move the shared starting row with the first score, including on the second arm.
    factor = (weight(changed, x) / raw)[:, :, None]
    factor = factor * weight(changed[:, :, None], x) / raw[:, None, :]
    var = t[:, :, None] + s[:, :, None] * (s[:, :, None] + s[:, None, :])
    shift = np.log(factor * jac[:, :, None])
    large_ratio = (weight(large, x) / raw * (1 + 0.03*t))[:, :, None]
    large_ratio = large_ratio * weight(large[:, :, None], x) / raw[:, None, :]
    total += [prob.sum(), (prob*cond).sum(), (prob*var).sum(),
              (ref*factor*jac[:, :, None]).sum(), (ref*factor).sum(),
              (prob*shift).sum(), (prob*t[:, :, None]).sum(), (prob*np.log(large_ratio)).sum()]
mass, eta, gain, unit, missed, lower, no_action, fixed_step = total
compare(mass, 1)
compare(unit, 1)
compare(gain, target)
print(f"fixed 0.03 dual {fixed_step:.6g}, adaptive step {tau:.6g}")
earlier = entropy(powers[2] * powers[6] / tr[8], powers[2] * powers[4] / tr[6])
last = entropy(pins, base) - earlier
assert fixed_step < 0 < lower <= eta < last < entropy(pins, base)
assert abs(missed-1) > 0.001 and abs(no_action) > 0.01 and min(wrong) > 1e-8
print(f"{len(errors)} identities, max scaled error {max(errors):.4g}")
print(f"gain {gain:.7g}, dual {lower:.7g}, erase {eta:.7g}, last {last:.7g}")
print(f"omitted Jacobian residual {abs(missed-1):.6g}, wrong sign min {min(wrong):.6g}")
assert max(errors) < 5e-13
