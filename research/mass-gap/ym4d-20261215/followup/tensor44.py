"""Exact finite controls for TR44. No sampled Wilson field."""
from fractions import Fraction as F
from itertools import product


def advance(row, kernel):
    return [sum(x * a for x, a in zip(row, col)) for col in zip(*kernel)]


def law(kernels, record):
    row = [F(1, 2)] * 2
    for bit in record:
        row = advance(row, kernels[bit])
    return sum(row)


def variation(kernels, p, n):
    observed = [law(kernels, word) for word in product((0, 1), repeat=n)]
    assert sum(observed) == 1
    independent = [p ** i.bit_count() * (1 - p) ** (n - i.bit_count())
                   for i in range(1 << n)]
    return sum(abs(a - b) for a, b in zip(observed, independent)) / 2


# The letter-one kernel changes a fair sign only on a self-loop at
# environmental state 1. Both Fourier blocks are positive definite.
for r in (F(1, 16), F(1, 64), F(1, 256)):
    neutral = [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]]
    jump = [[0, 0], [0, r]]
    stay = [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4) - r]]
    kernels = stay, jump
    for factor in (0, 2):
        assert F(3, 4) * (F(3, 4) - factor * r) > F(1, 16)
    p = law(kernels, (1,))
    assert p == r / 2
    assert law(kernels, (1, 1)) == r * r / 2 != p * p
    for k in range(1, 8):
        row = advance([F(1, 2), F(1, 2)], jump)
        for _ in range(k - 1):
            row = advance(row, neutral)
        covariance = sum(advance(row, jump)) - p * p
        assert covariance == p * p / 2 ** (k - 1)
    assert variation(kernels, p, 2) == r * r / 2
    tv = variation(kernels, p, 8)
    assert 0 < tv <= 8 * 2 * r * r
    print("r", r, "TV2/r^2", variation(kernels, p, 2) / r**2,
          "TV8/r^2", tv / r**2)

# A hidden factor, invariant under the sign flip, can be added with
# any relaxation rate. Every sign record is unchanged.
for rate in (F(1, 4), F(1, 2**18)):
    hidden = [[1 - rate, rate], [rate, 1 - rate]]
    augmented = [[[k[i // 2][j // 2] * hidden[i % 2][j % 2]
                   for j in range(4)] for i in range(4)] for k in kernels]
    for word in product((0, 1), repeat=5):
        row = [F(1, 4)] * 4
        for bit in word:
            row = advance(row, augmented[bit])
        assert sum(row) == law(kernels, word)
    print("hidden loss", 2 * rate, "all 32 record probabilities unchanged")
