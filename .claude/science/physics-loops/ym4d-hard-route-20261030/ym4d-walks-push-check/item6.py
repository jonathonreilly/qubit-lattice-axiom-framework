# Consumer sizes at a = 3/400, b = 1/1000 (exact certificates; floats only as a search guide).
from fractions import Fraction as Q
import math

a, b, q = Q(3, 400), Q(1, 1000), 256


def exp_neg_upper(y, J=800):  # e^{-y} <= 1 / sum_{j<=J} y^j/j!
    s = Q(0)
    t = Q(1)
    for j in range(J + 1):
        s += t
        t = t * y / (j + 1)
    return 1 / s


# Cubic hypothesis (CubicSeed.lean L154): need 16 q^4 n^4 a e^{-bn} <= (q-1)/81, n even.
f = lambda n: 16 * q**4 * n**4 * float(a) * math.exp(-n / 1000) - (q - 1) / 81
n = 4000
while f(n) > 0:
    n += 2
print("cubic: float guide smallest even n:", n)
for nn in (n, n + 2, 63866, 70000):
    val = 16 * q**4 * Q(nn)**4 * a * exp_neg_upper(Q(nn) * b)
    print(" n =", nn, "certified bound <= (q-1)/81:", val <= Q(q - 1, 81))
# monotone decrease of n^4 e^{-n/1000} for n >= 4000 (derivative sign 4/n - 1/1000 < 0)
print(" n^4 e^{-bn} decreasing for n > 4000: True by 4/n < 1/1000")

# Theorem S seed (2117 route): 128 h^4 a e^{-4bh} <= 1/10084, using e^{-72} <= 2^{-72} at h = 18000.
h = 18000
print("Theorem S h=18000: 128 h^4 a 2^-72 < 1/10084:", 128 * Q(h)**4 * a * Q(1, 2**72) < Q(1, 10084))
g = lambda h: 128 * h**4 * float(a) * math.exp(-4 * h / 1000) - 1 / 10084
hh = 2000
while g(hh) > 0:
    hh += 1
print("Theorem S: float guide smallest h:", hh, " certified:",
      128 * Q(hh)**4 * a * exp_neg_upper(4 * Q(hh) * b) < Q(1, 10084))
