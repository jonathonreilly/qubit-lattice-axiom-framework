"""Finite diagnostics for RM130. Python 3, assertions on. No Wilson samples."""
from cmath import sqrt as csqrt
from fractions import Fraction as F
from math import exp, log, sqrt

n = 8
all_states = frozenset(range(n))


def probability(K, x, B):
    return sum((K[x][y] for y in B), F(0))


def prune(kernels, D, h):
    removed = [set() for _ in kernels]
    B = set(D)
    rounds = 0
    while True:
        old = B.copy()
        for x in old:
            for j, K in enumerate(kernels):
                if probability(K, x, old) < h:
                    removed[j].add(x)
                    B.remove(x)
                    break
        if old == B:
            break
        rounds += 1
    worst = F(0)
    for K, E in zip(kernels, removed):
        if E:
            mass = sum(probability(K, x, E) for x in E)
            worst = max(worst, mass / (h * len(E)))
    return B, rounds, worst


def verify(kernels, D, h):
    # Independent finite characterization as the union of *all* viable subsets.
    B, rounds, ratio = prune(kernels, D, h)
    expected = set()
    for mask in range(1 << n):
        T = {x for x in range(n) if mask >> x & 1}
        if T <= D and all(sum(K[x][y] for y in T) >= h
                          for x in T for K in kernels):
            expected.update(T)
    assert expected == B and ratio <= 2
    return B, rounds, ratio


# Lazy walk on an even cycle. It is the Gram matrix of the adjacent-pair average.
walk = [[F(2 if i == j else int((i - j) % n in (1, n - 1)), 4)
         for j in range(n)] for i in range(n)]
D = frozenset(range(1, n - 1))
B, rounds, ratio = verify([walk] * 8, D, F(19, 25))
assert not B and rounds > 1 and ratio > 1  # Dropping the reversal charge fails.
print("cycle", rounds, ratio)

# Reversible positive kernels from a pair average followed by a uniform refresh.
# Each color shuffles a different pair. Deletions can change the failing color.
def average_pair(a, b):
    def entry(i, j):
        s = F(int(j in (a, b)), 2) if i in (a, b) else F(i == j)
        return (7 * s + F(1, n)) / 8
    return [[entry(i, j) for j in range(n)] for i in range(n)]


palette = [average_pair(i % 5, (i + 1) % 5) for i in range(8)]
D = all_states - {0}
h = F(3, 4)
kept, depth, worst = verify(palette, D, h)
assert kept == {5, 6, 7} and depth > 1
assert all(prune([K], D, h)[0] > kept for K in palette)
for j in range(1, 16):
    verify(palette, D, F(j, 16))
print("mixed", sorted(kept), depth, worst)

# Test the square-root barrier with a regularized 3D scalar kernel.
# Its positive real-time spectral density at zero shift is exp(-(E-g)) on E>=g.
count = 0
detected = False
for g in (0, 0.25, 2):
    for t in (2, 8, 32, 128):
        for x in (0, 0.5, 1, 2, t / 2, 2*t, 30*t):
            for y in (0, t/3, 0.95*t, 1.2*t, 5*t, 30*t):
                if x <= 1 and y >= t:
                    continue
                z = complex(x, y)
                q = csqrt((t + 1)**2 + z*z)
                log_abs = -g * (q.real - 1) - log(abs(q))
                Q = csqrt(t*t + z*z)
                assert log_abs + g * Q.real <= g * (1 + sqrt(t)) + 1e-9
                if x > 1:
                    assert log_abs <= -g * (x - 1) + 1e-9
                wrong = csqrt(t*t - z*z)
                detected |= log_abs + g * wrong.real > g * (1 + sqrt(t)) + 1
                count += 1
        assert abs(-log(exp(-g*t)/(1+t))/t - (g+log(1+t)/t)) < 1e-12
assert detected
print("scalar", count, "wrong sign detected")

# The stationary rare bit, the hidden bit and the unrelated-direction failure.
def one_prob(p, r, x, y):
    return r * (x == y) + (1-r) * (p if y else 1-p)


for m in (16, 256, 65536):
    p = F(1, m)
    for rate in (F(1, 2), F(1, 16), F(1, 128)):
        r = 1-rate
        A = one_prob(p, r, 1, 1)
        assert A-r == p*(1-r)
        for h0 in (0, 1):
            marginal = sum(A * one_prob(p, 1-p*p, h0, y) for y in (0, 1))
            assert A == marginal
        survival = min([A]*7 + [one_prob(p, F(0), 1, 1)])
        assert survival == p < A/2
print("rare bit and hidden projection passed")
