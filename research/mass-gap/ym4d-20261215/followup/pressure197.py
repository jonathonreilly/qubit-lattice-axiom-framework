"""Floating point diagnostics for CP197. Run with python3 -B -W error."""
import math
import numpy as np


def check_determinant(d, h):
    a = 4 * np.sin(np.pi * np.arange(d) / d) ** 2
    b = a[:, None, None] + a[None, :, None] + a[None, None, :]
    direct = 0.
    for t in range(h):
        full = (b + 4 * np.sin(np.pi * t / h) ** 2).ravel()
        direct += np.log(full[int(t == 0):]).sum()
    omega = 2 * np.arcsinh(np.sqrt(b.ravel()[1:]) / 2)
    positive = np.sum(h * omega + 2 * np.log1p(-np.exp(-h * omega)))
    assert abs(direct - positive - 2 * math.log(h)) < 1.e-9
    assert abs(direct - positive) > 1


def scaled_sum(d):
    a = np.sin(np.pi * np.arange(d) / d) ** 2
    b = a[:, None] + a[None, :]
    return math.fsum(float((2 * np.arcsinh(np.sqrt(b + x))).sum()) for x in a)


def truncated_epstein(r):
    a = np.arange(-r, r + 1, dtype=float) ** 2
    b = a[:, None] + a[None, :]
    b[r, r] = np.inf
    h = (1 / b ** 2).sum()
    b[r, r] = 0.
    return h + 2 * math.fsum(float((1 / (b + u**2) ** 2).sum()) for u in range(1, r + 1))


if __name__ == '__main__':
    for sizes in [(5, 11), (8, 8), (6, 25)]:
        check_determinant(*sizes)
    # Shell r has 24r²+2 sites. Tail at radius n is at most 26/n.
    n = 100
    low = truncated_epstein(n) / math.pi**2
    high = low + 26 / (n * math.pi**2)
    # Eliminate the unknown bulk integral by doubling the spatial side.
    # 8 S(d)-S(2d) ~ -(15/2) Z/(π² d) where S(d)=sum omega_d.
    for d in [48, 72]:
        estimate = -(2 * d / 15) * (8 * scaled_sum(d) - scaled_sum(2 * d))
        print(d, estimate, (low, high))
        assert low < estimate < high
        assert not low < -estimate < high
