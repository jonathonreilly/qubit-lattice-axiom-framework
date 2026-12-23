"""Check TR by summing temporal orientations explicitly in a finite model."""

from itertools import product
import numpy as np


def marginal(prob, indices):
    return prob.sum(axis=tuple(i for i in range(prob.ndim) if i not in indices))


def entropy(prob, indices):
    p = marginal(prob, indices)
    return -(p * np.log(p)).sum()


def information(prob, a, b, given=()):
    return (entropy(prob, (*given, a)) + entropy(prob, (*given, b))
            - entropy(prob, (*given, a, b)) - entropy(prob, given))


def check():
    # Two size-two orbits and one fixed point. The projection is nontrivial.
    d = 4
    flip = np.array([1, 0, 3, 2, 4])
    f = np.array([[1., .3], [-1., .3], [.8, -1.], [-.8, -1.], [0., 1.2]])
    step = np.exp(1.27 * (f @ f.T))
    raw = .5 * (step + step[:, flip])
    power = np.linalg.matrix_power
    assert np.max(abs(raw - raw.T)) < 1e-14
    # Index the consecutive raw spatial rows through d and the raw opposite row.
    idx = np.indices((5,) * (d+2))
    rest = power(raw, d)[idx[d], idx[-1]] * power(raw, 2*d)[idx[-1], idx[0]]
    rawlaw, carried = np.zeros_like(rest), np.zeros_like(rest)
    for times in product((0, 1), repeat=d):
        terms = rest.copy()
        parity = 0
        transformed = [idx[0]]
        for i, bit in enumerate(times):
            terms *= step[idx[i], flip[idx[i+1]] if bit else idx[i+1]]
            parity ^= bit
            transformed.append(flip[idx[i+1]] if parity else idx[i+1])
        rawlaw += terms
        carried[(*transformed, idx[-1])] += terms
    assert abs(rawlaw.sum()/carried.sum() - 1) < 1e-14
    rawlaw /= rawlaw.sum()
    carried /= carried.sum()
    paired = information(carried, 1, d, (0, d+1))
    reverse_error = abs(information(carried, 1, d+1, (0,))
                        - information(rawlaw, 1, d+1, (0,)))
    total = 0.
    for j in range(2, d+1):
        rev = information(rawlaw, 0, j, (1,))
        reverse_error = max(reverse_error, abs(information(carried, 0, j, (1,)) - rev))
        drop = information(carried, 0, j-1) - information(carried, 0, j)
        assert abs(drop - information(carried, 1, j, (0,)) + rev) < 2e-13
        assert drop >= paired - 2e-13
        total += drop
    # Two adverse changes. Discard orientation early, or omit the closing projection.
    lost = paired - information(rawlaw, 1, d, (0, d+1))
    i, j, k = np.indices((5, 5, 5))
    bad = step[i, j] * power(step, d-1)[j, k] * power(step, 3*d)[k, i]
    bad /= bad.sum()
    wrong = abs(information(bad, 0, 2, (1,)) - information(rawlaw, 0, d, (1,)))
    print("reverse error, terminal, telescope per step", reverse_error, paired, total/(d-1))
    print("lost forward information, reverse change without projection", lost, wrong)
    assert reverse_error < 2e-13 and lost > 1e-4 and wrong > 1e-9


if __name__ == "__main__":
    assert __debug__
    check()
