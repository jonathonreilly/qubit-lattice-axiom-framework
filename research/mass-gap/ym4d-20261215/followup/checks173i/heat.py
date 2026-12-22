"""SU(2) class-function test of the two losses and thermal differences."""

import itertools

import numpy as np

# Under Haar, c is the fundamental character. Sample by Gauss-Chebyshev
# quadrature with the second-kind weights. The transfer kernel is 1+a*c*c'.
ANGLES = np.pi * np.arange(1, 15) / 15
C = 2 * np.cos(ANGLES)
W = (2 / 15) * np.sin(ANGLES) ** 2
WEIGHT = np.einsum("i,j,k,l->ijkl", W, W, W, W)


def integral(density):
    return np.sum(WEIGHT * density)


def divergence(density, reference):
    return integral(density * np.log(density / reference))


def channels(a, t):
    # Heat on 1, c and c^2-1 has eigenvalues 1, exp(-3t) and exp(-8t).
    basis = np.array([np.ones_like(C), C, C**2 - 1])
    damp = np.array([1, np.exp(-3 * t), np.exp(-8 * t)])
    transition = ((basis.T * damp) @ basis) * W[None, :]

    def smooth(values, axes):
        for axis in axes:
            values = np.moveaxis(np.tensordot(transition, values, axes=([1], [axis])),
                                 0, axis)
        assert np.min(values) > 0
        return values

    x, y, z, w = np.ix_(C, C, C, C)
    short = (1 + a * x * y) * (1 + a * z * w)
    crossed = (1 + a * w * x) * (1 + a * y * z)
    p = short**2 / (1 + a**2)**2
    u = short * crossed / (1 + a**4)
    d = 2 * np.log1p(a**2) - np.log1p(a**4)
    errors = [abs(d - divergence(u, p))]
    loss = []
    for axes in ([0], [0, 2], [0, 1, 2, 3]):
        ut = smooth(u, axes)
        pt = smooth(p, axes)
        loss.append(d - divergence(ut, pt))
        if len(axes) == 2:
            g = np.sqrt(pt * np.swapaxes(pt, 1, 3))
            affinity = integral(g)
            fr = d + np.log(affinity)
            errors.append(abs(fr - loss[1] - divergence(ut, g / affinity)))
        errors.extend([abs(integral(pt) - 1), abs(integral(ut) - 1)])
    assert 0 < loss[0] <= loss[1] <= loss[2] <= d + 1e-13
    assert fr >= loss[1] - 1e-13
    return errors, loss[0]


def thermal(a, n):
    # Multiplication by f on the four lowest characters is sufficient on
    # the two nonzero eigenvectors. Keep the zero eigenvalues at lag zero.
    f = C / 4 + C**2 / 8
    chars = np.array([np.sin(i * ANGLES) / np.sin(ANGLES) for i in range(1, 5)])
    matrix = (chars * (W * f)) @ chars.T
    eigen = [1, a, 0, 0]
    pairs = W[:, None] * W[None, :]
    cc = np.outer(C, C)
    increments = (f[:, None] - f[None, :])**2 / 2
    errors, wrong = [], []
    for l in range(1, n):
        measure = pairs * (1 + a**l * cc) * (1 + a**(n-l) * cc)
        raw = np.sum(measure * increments)
        result = 0
        forward = 0
        for i, j in itertools.combinations(range(4), 2):
            if eigen[i] > eigen[j]:
                r = eigen[j] / eigen[i]
                term = eigen[i]**n * matrix[i, j]**2 * (1 - r**l)
                result += term * (1 - r**(n-l))
                forward += term
        errors.append(abs(raw - result))
        wrong.append(abs(raw - forward))
    return errors, max(wrong)


def main():
    errors, reverse, lower = [], [], []
    for a in (0.06, 0.12, 0.21):
        for t in (0.0001, 0.02, 0.3, 2):
            report, one = channels(a, t)
            errors.extend(report)
            lower.append(one)
        for n in (4, 8, 18):
            report, difference = thermal(a, n)
            errors.extend(report)
            reverse.append(difference)
    print("comparisons", len(errors), "max_absolute_error", max(errors))
    print("least_single_heat_loss", min(lower))
    print("min_peak_error_without_reverse", min(reverse))
    assert max(errors) < 1e-11
    assert min(reverse) > 1e-4


if __name__ == "__main__":
    main()
