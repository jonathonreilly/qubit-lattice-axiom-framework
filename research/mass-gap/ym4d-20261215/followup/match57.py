"""MA57. Finite, deterministic diagnostics. Run with Python 3, no packages."""
from fractions import Fraction as Q
from math import exp, log, fsum, sqrt

A, q = 128, Q(1, 64)
B, eta = 2 + Q(4, A), (1 + q) / 2
alpha = -4 * log(eta) / log(B)
assert B**3 * eta**4 < 1 < B**4 * eta**4
for m in (1, 7, 89, 113):
    r = A * (m + 1)
    original = r
    shifts = 0
    for i in range(24):
        gap = (3 * r + A - 1) // A
        side = 2 * r + gap
        assert m < gap and side <= A * gap and side <= B * r
        shifts += r + gap
        assert shifts == side - original
        r = side
print(f"alpha {alpha:.8f}   spatial shell factor {float(B**3 * eta**4):.8f}")

# Enumerate every neighbor through a shared plaquette, including adjacent
# pairs. Each residual parallel middle edge must admit a private pin.
for period in (5, 6, 9):
    def step(x, i, d=1):
        return tuple((a + d * (k == i)) % period for k, a in enumerate(x))

    def face(x, i, j):
        return frozenset(((x, i), (x, j), (step(x, i), j), (step(x, j), i)))

    def incident(edge):
        x, i = edge
        return {face(y, i, j) for j in range(4) if i != j
                for y in (x, step(x, j, -1))}

    base = ((0, 0, 0, 0), 0)
    others = set().union(*incident(base)) - {base}
    assert len(others) == 18
    for other in others:
        [common] = incident(base) & incident(other)
        for first, second in ((base, other), (other, base)):
            for square in incident(first) - {common}:
                [private] = [z for z in square if z[1] == first[1] and z != first]
                assert all(private not in other_face for other_face in incident(second))
# Zero sum of (1,0), (a,±sqrt(1-a²)), (b,±sqrt(1-b²)),
# a,b=(-1±sqrt(5))/4. The exact scalar sum is 1 + 2*(-1/2).
assert 1 + 2 * Q(-1, 2) == 0
# Haar moments on S^3 give E exp(beta*z) = sum beta^(2k)/(4^k k! (k+1)!).
beta = Q(1, 4)
term, den, num = Q(1), Q(1), Q(0)
for k in range(1, 14):
    term *= beta**2 / (4 * k * (k + 1))
    den += term
    num += 2 * k * term / beta
assert 18 * num > den + term  # omitted denominator tail < final term
print(f"beta 1/4   18-neighbor lower {float(18 * num / (den + term)):.8f}")

# A strong level with a summably tiny gapless tail. These atomic rates
# test late attenuation only, not the Gaussian field integrals.
def ratio(t, hidden):
    w = [-float(t)]
    if hidden:
        w += [-(j - 1) * log(2) - log(1024) - t / j for j in range(2, 1025)]
    pivot = max(w)
    weights = [exp(x - pivot) for x in w]
    return fsum(x * exp(-1 / j) for j, x in enumerate(weights, 1)) / fsum(weights)

times = [0, 20, 100, 1000, 10000, 100000]
late = [ratio(t, True) for t in times]
assert all(a < b for a, b in zip(late, late[1:]))
assert late[0] < 0.37 and late[-1] > 0.997
assert all(abs(ratio(t, False) - exp(-1)) < 1e-14 for t in times)
print("late ratios", " ".join(f"{z:.7f}" for z in late))

for l in (10, 100, 1000, 10000):
    p = Q(1, l * l)
    mu = (1 - p, p)
    normalized = [-float(p), float(1 - p)]
    normalized = [v / sqrt(p * (1 - p)) for v in normalized]
    r = exp(-1 / (l * l))
    pair = sum(mu[i] * (r**l * (i == j) + (1 - r**l) * mu[j])
               * normalized[i] * normalized[j] for i in (0, 1) for j in (0, 1))
    assert abs(pair - exp(-1 / l)) < 1e-10
    assert p + l * (1 - r) * p < 2 * p
print(f"rare bit l={l}   normalized {pair:.7f}   bounded variance ≤ {float(4*p):.2e}")

# Bounded Shannon cost alone cannot pay the 3/2 power. Events have
# Q-probability exp(-N), P-probability 1/N and variance of order 1/N.
N = 256
p = 1 / N
cost = p * (log(p) + N) + (1 - p) * log((1 - p) / (1 - exp(-N)))
assert 0 < cost < 1 and p > 10 * N**(-1.5) and p * (1 - p) > N**(-2)
print(f"without concentration   Shannon {cost:.7f}   mean / null scale {p*N**1.5:.0f}")
