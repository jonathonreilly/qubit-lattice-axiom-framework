"""Small geometric and probability checks for TW66. No trajectory sampling."""
import math
import random
import numpy as np

rng = random.Random(7066)


def point():
    x = np.array([rng.gauss(0, 1) for _ in range(4)])
    return x / np.linalg.norm(x)


def right_i(x):
    a, b, c, d = x
    return np.array([-b, a, d, -c])


def path_test():
    failures = 0
    for k in (2, 3, 13, 32):
        for delta in (0, 0.41, math.pi / 2, 2.6, math.pi):
            angles = np.arange(k + 1) * (delta / k)
            m = np.column_stack((np.cos(angles), np.sin(angles),
                                 np.zeros((k + 1, 2))))
            a = np.array([m[0], *(point() for _ in range(k - 1)), m[-1]])
            excess = (1 - np.sum(a[:-1] * a[1:], axis=1)).sum()
            excess -= k * (1 - math.cos(delta / k))
            r = a - m
            kinetic = 0.5 * (np.diff(r, axis=0) ** 2).sum()
            correction = (1 - math.cos(delta / k)) * (r * r).sum()
            assert abs(kinetic - correction - excess) < 1e-12
            assert excess >= -1e-12
            if delta <= math.pi / 2:
                assert excess >= np.dot(r[1], r[1]) / 4 - 1e-12
            failures += abs(kinetic + correction - excess) > 1e-5
    assert failures >= 12
    print("20 paths including antipodes, reversed curvature sign rejected")


def twist_test():
    for s in (8, 16, 64):
        for theta in (0.25, 1.5 * math.pi):
            for winding in (False, True):
                if winding:
                    t = 2 * math.pi * np.arange(s) / s
                    h = np.column_stack((np.cos(t), np.sin(t), np.zeros((s, 2))))
                else:
                    h = np.array([point() for _ in range(s)])
                dh = np.roll(h, -1, axis=0) - h
                hi = np.array([right_i(x) for x in h])
                c, d = math.cos(theta / s), math.sin(theta / s)
                chord = ((c * h + d * hi - np.roll(h, -1, axis=0)) ** 2).sum()
                excess = chord - 2 * s * (1 - c)
                rhs = c * (dh * dh).sum() - 2 * d * (dh * hi).sum()
                assert abs(excess - rhs) < 1e-11
                if theta < 1:
                    assert excess >= 0.5 * (dh * dh).sum()
                elif winding:
                    assert excess < 0
    print("12 line identities, a winding beats the long-angle continuation")


def moment_test():
    # Distinct incoming and outgoing draws on a one-angle thermal pin.
    t = 2 * np.pi * np.arange(2048) / 2048
    for beta in (0.5, 2, 11):
        a = np.array([0.2, 1.3, 3.4])
        weight = np.exp(beta * np.cos(t[:, None] - a)) * [0.4, 0.5, 0.1]
        f = beta * np.sin(a - t[:, None])
        p = weight[:, :, None] * weight[:, None, :]
        p /= p.sum()
        diff = f[:, :, None] - f[:, None, :]
        for shift in (-0.55, 0.02, 0.4):
            mgf = (p * np.exp(shift * diff)).sum()
            assert mgf <= math.exp(beta * shift ** 2) + 1e-12
    print("9 opposite-step moment comparisons on the circle model")


if __name__ == "__main__":
    path_test()
    twist_test()
    moment_test()
