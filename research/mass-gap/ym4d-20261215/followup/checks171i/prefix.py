"""Compare the MI171i prefix experiment to four-row entropy by enumeration."""
import numpy as np

x = np.arange(5, dtype=float)
raw = np.exp(-0.47*(x[:, None]-x)**2 + 0.23*np.outer(np.sin(x), np.sin(x)))
raw /= np.linalg.eigvalsh(raw)[-1]
K = [np.linalg.matrix_power(raw, t) for t in range(25)]
errors = []
missed = []


def info(joint):
    # End axes are the two arguments. Condition on all interior axes.
    ratio = joint * joint.sum((0, -1), keepdims=True)
    ratio /= joint.sum(0, keepdims=True) * joint.sum(-1, keepdims=True)
    return float(np.sum(joint * np.log(ratio)))


def q(t):
    law = K[1].T[:, :, None] * K[n-t][None, :, :] * K[t-1][:, None, :]
    return info(law / Z)


for j in (5, 7, 10, 12):
    n = 2*j
    Z = np.trace(K[n])
    for k in range(1, j//2+1):
        a = j-k
        # First half marginal, retaining x, z, y. Then append the other tip w.
        pins = K[a][:, :, None] * K[k][None, :, :] * K[j][:, None, :] / Z
        previous = -1.
        for h in range(1, a):
            ordinary = np.einsum('xw,wz,zy,yx->wxyz', K[h], K[a-h], K[k], K[j]) / Z
            cost = info(ordinary)
            assert cost > previous
            previous = cost
            p = K[h][:, None, :] * K[a-h].T[None, :, :] / K[a][:, :, None]
            ref = K[h][:, None, :] * K[j-h].T[None, :, :] / K[j][:, :, None]
            change = pins[..., None] * p[:, :, None, :]
            base = pins[..., None] * ref[:, None, :, :]
            ratio = K[a-h].T[None, :, None, :] * K[j][:, None, :, None]
            ratio = ratio / (K[j-h].T[None, None, :, :] * K[a][:, :, None, None])
            errors.extend([abs(cost-np.sum(change*np.log(ratio))),
                           np.max(abs(ratio*base-change))])
            missed.append(abs(np.sum(change*np.log(K[j][:, None, :, None] /
                                                   K[a][:, :, None, None]))))
            if h == 1:
                errors.append(abs(q(a)-q(j)-cost))
                # At fixed z,y,w and the first step v on the original arm,
                # the reference conditional of x has just two incident weights.
                forward = raw[:, :, None] * K[a-1][None, :, :] / K[a][:, None, :]
                full = base[:, None, :, :, :] * forward[:, :, :, None, None]
                cond = full / full.sum(0)
                local = raw[:, :, None] * raw[:, None, :]
                local /= local.sum(0)
                errors.append(np.max(abs(cond - local[:, :, None, None, :])))
print(f"{len(errors)} comparisons, maximum absolute error {max(errors):.3g}")
print(f"largest change from omitting normalization {max(missed):.4g}")
assert max(errors) < 2e-13 and max(missed) > 1e-3
