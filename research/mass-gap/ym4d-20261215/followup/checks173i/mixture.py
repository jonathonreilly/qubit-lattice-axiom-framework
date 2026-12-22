"""Finite angular transfer control for PE and DM. No Wilson gap inference."""

import numpy as np

SIZE = 128
X = 2 * np.pi * np.arange(SIZE) / SIZE


def features(x, order=0):
    # Scalar weight 1+0.1 sin(x) times (1, sqrt(0.94) cos, sqrt(0.94) sin).
    # Use trigonometric expansion to compute the exact row derivatives.
    phase = order * np.pi / 2
    one = float(order == 0)
    s = np.sin(x + phase)
    c = np.cos(x + phase)
    s2 = (2**order) * np.sin(2 * x + phase)
    c2 = (2**order) * np.cos(2 * x + phase)
    return np.column_stack([one + 0.1 * s, np.sqrt(0.94) * (c + 0.05 * s2),
                            np.sqrt(0.94) * (s + 0.05 * (one - c2))])


GRAM = features(X).T @ features(X) / SIZE


def kernel(n, dx=0, dz=0, shift=0):
    mid = np.linalg.matrix_power(GRAM, n - 1)
    return features(X + shift, dx) @ mid @ features(X, dz).T


def main():
    errors, losses, wrong = [], [], []
    for j in (4, 6, 8):
        for k in range(1, j // 2 + 1):
            a, b = j - k, j + k
            short, long = kernel(a), kernel(b)
            start = kernel(a, dx=1)
            za, zn = np.mean(short**2), np.mean(short * long)
            ref = short**2 / za
            tilted = short * long / zn

            def mean(f):
                return np.mean(tilted * f)

            p, q = start / short, kernel(b, dx=1) / long
            variance = mean(p * (p - q))
            pj = kernel(j, dx=1) / kernel(j)
            triple = ((short @ kernel(k)) / SIZE) * kernel(j) / zn
            errors.append(abs(variance - (mean(p**2) - np.mean(triple * pj**2))))
            signal = np.mean(long * kernel(a, dx=1, dz=1)) / zn
            for r in range(1, k + 1):
                marked = kernel(r, dx=1)
                # The return arc starts at z, whereas the first starts at x.
                first = np.mean(start * (marked @ kernel(b - r)).T) / (SIZE * zn)
                forward = short @ marked / SIZE
                if k > r:
                    forward = forward @ kernel(k - r) / SIZE
                second = np.mean(forward * kernel(j, dx=1)) / zn
                errors.extend([abs(first + signal), abs(second - signal)])
                wrong.append(abs(first - signal))

            curvature = kernel(a, dx=2) / short - p**2
            errors.append(abs(mean(4 * p**2 + 2 * curvature) - 2 * variance))
            entropy = mean(np.log(tilted / ref))
            t = np.sqrt(variance) / 3
            mix = (kernel(a, shift=t)**2 + kernel(a, shift=-t)**2) / (2 * short**2)
            errors.append(abs(np.mean(ref * mix) - 1))
            gain = mean(np.log(mix))
            assert 0 < gain <= entropy
            losses.append(gain / (t**2 * variance))
    print("comparisons", len(errors), "max_absolute_error", max(errors))
    print("positive_gains", len(losses), "minimum_fraction", min(losses))
    print("minimum_wrong_sign_error", min(wrong))
    assert max(errors) < 1e-12
    assert min(wrong) > 1e-5


if __name__ == "__main__":
    main()
