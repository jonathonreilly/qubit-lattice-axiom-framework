"""AX42. Finite sign-law diagnostics only. No Wilson samples."""
from itertools import product
from math import log, prod, sqrt


def signs(n):
    return list(product((-1, 1), repeat=n))


def predict(mass, n):
    # Reconstruct every conditional mean from the full visible law.
    result = []
    for i in range(n):
        numer, denom = {}, {}
        for word, p in mass.items():
            pre = word[:i]
            numer[pre] = numer.get(pre, 0) + word[i] * p
            denom[pre] = denom.get(pre, 0) + p
        result.append(sum(numer[z] ** 2 / denom[z] for z in denom))
    return result


def observations(prior):
    n = len(next(iter(prior)))
    channel = {h: {w: prod((2 + x * y) / 4 for x, y in zip(w, h))
                   for w in signs(n)} for h in prior}
    mass = {w: sum(p * channel[h][w] for h, p in prior.items())
            for w in signs(n)}
    assert abs(sum(mass.values()) - 1) < 1.e-11
    return channel, mass


# A cyclic Ising line, sampled at four positions in its first quarter.
q, b, s, n = .5, 2, 6, 96
count = n // (4 * s)
gaps = [s] * (count - 1) + [n - (count - 1) * s]
law = {h: prod((1 + x * y * q**d) / 2 for x, y, d in
               zip(h, h[1:] + h[:1], gaps)) / (1 + q**n)
       for h in signs(count)}
ch, p = observations(law)
v = predict(p, count)
a = (q**(2*b) + q**(n-2*b)) / (1 + q**n)
assert 4 * max(v) <= a
assert 4 * max(v) > a**4  # overcharging the reflected separation fails
print(f"line 4 max E p^2={4 * max(v):.9f}, reflected pair={a:.9f}")

# One refresh operator, retaining the entire line with probability rho.
rho = .125
info = 0.
for x, px in p.items():
    for y, py in p.items():
        same = sum(prob * ch[h][x] * ch[h][y] for h, prob in law.items())
        joint = rho * same + (1 - rho) * px * py
        info += joint * log(joint / (px * py))
lhs = (1 - sqrt(a))**2  # g is the initial spin, fully in the first band
rhs = 4 / rho * sqrt(2 * info / count)
assert 0 < lhs <= rhs
# Replacing the partner by an independent history would give RHS zero.
assert lhs > 0.
print(f"line I={info:.10g}, projected lhs={lhs:.8f}, rhs={rhs:.8f}")

# Four corners of a rank-one product of fair strings at a common time.
# Direct Walsh expansion predicts only a fourth moment of (1/2)^4.
prior = {}
for u, w, x, y, z in signs(5):
    h = (u*x*z, w*x*z, u*y*z, w*y*z)
    prior[h] = prior.get(h, 0) + 1 / 32
ch, p = observations(prior)
v = predict(p, 4)
assert v[:3] == [0., 0., 0.] and v[3] == 2**-8
cost = sum(ph * prob * log(prob / p[word]) for h, ph in prior.items()
           for word, prob in ch[h].items())
assert .5 * (1 - sum(v)) <= cost <= -sum(x * log(x) for x in prior.values())
print(f"corners pairwise independent, last E p^2={v[3]:.8f}, field I={cost:.8f}")
