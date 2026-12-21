"""JP141. Exact finite controls, using only standard-library rational arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def kernel(v, s):
    assert sum(x*x for x in v) == 1
    return [[s*(i == j)+(1-s)*a*b for j, b in enumerate(v)]
            for i, a in enumerate(v)]


def circle(k, divisor=None):
    weights = {(a, b, c): k[a][b]*k[b][c]*k[c][a]
               for a, b, c in product(range(len(k)), repeat=3)}
    z = sum(weights.values()) if divisor is None else divisor
    return {e: t/z for e, t in weights.items()}, z


def marginal(q, j):
    out = {}
    for a, w in q.items():
        out[a[:j]] = out.get(a[:j], F(0))+w
    return out


def log_factor(d, w, a):
    """Accumulate w log(a) in the free vector space on log(primes)."""
    assert a > 0
    for n, z in [(a.numerator, w), (a.denominator, -w)]:
        p = 2
        while p*p <= n:
            while n % p == 0:
                n //= p
                d[p] = d.get(p, F(0))+z
            p += 1
        if n > 1:
            d[n] = d.get(n, F(0))+z


def signed(q, raw, k, rho, v, z, star=False):
    # D(q||raw/U)+J(q)-log U +log F - 3 E KL = 0.
    assert sum(q.values()) == 1
    assert all(q[b, c, a] == x for (a, b, c), x in q.items())
    u = sum(raw.values())
    one, two = marginal(q, 1), marginal(q, 2)
    d = {}
    for a, w in q.items():
        log_factor(d, w, w/(raw[a]/u))
        log_factor(d, -w, w)
    log_factor(d, -1, u)
    for (a,), w in one.items():
        log_factor(d, -3*w, w)
    for (a, b), w in two.items():
        log_factor(d, 3*w, w)
        true = k[a][b]*v[b]/(rho*v[a])
        if star:
            assert w/one[a,] == true
        log_factor(d, -3*w, (w/one[a,])/true)
    log_factor(d, 1, rho**3/z)
    assert all(t == 0 for t in d.values())


v = [F(3, 5), F(4, 5)]
half = kernel(v, F(1, 3))
k = mul(half, half)
p, z = circle(k)
assert z == 1+F(1, 3)**6
star = {(a, b, c): sum(v[w]**2 * (half[w][a]*v[a]/v[w]) *
                       (half[w][b]*v[b]/v[w]) * (half[w][c]*v[c]/v[w])
                       for w in range(2))
        for a, b, c in p}
signed(star, p, k, F(1), v, z, star=True)
signed(p, p, k, F(1), v, z)
assert marginal(star, 2)[0, 1] > 0  # copying one leaf would give zero
assert marginal(star, 2) != marginal(p, 2)
# A nonsymmetric retained matrix with nonconstant Perron vector.
v3 = [F(1), F(2), F(3)]
rho = F(3, 4)
l = [[rho*v3[i]/v3[j]*F((1, 2, 4)[(i-j) % 3], 7)
      for j in range(3)] for i in range(3)]
raw, _ = circle(l, F(2))
u = sum(raw.values())
assert 0 < u < 1
q = {e: w/u for e, w in raw.items()}
assert q[0, 1, 2] != q[0, 2, 1]
signed(q, raw, l, rho, v3, F(2))
assert rho**3/F(2) != rho**3/(F(2)*u)
print("JP141  star extension and signed TC identity exact; shared leaf and lost mass fail")


# Rare diagonal control, v -> e_0, d = 1, z = 1/1250.
# H >= log(1+z)+z/(1+z) log(1/z); log(1250)>5 follows from e<3.
z0 = F(1, 1250)
assert z0 < F(1, 625) < 5*z0/(1+z0) and 3**5 < 1250
# e^x with x=44/7 > 2 pi by the classical Archimedean bound.
x = F(44, 7)
assert sum(x**j/factorial(j) for j in range(21)) + (
    x**21/factorial(21)/(1-x/22)) < 625
# Slow charged modes removed by independent projections on every arc.
g = [[F(1, 8)]*8 for _ in range(8)]
c = [[F(99, 100)*(i == j)+F(1, 800) for j in range(8)] for i in range(8)]
assert mul(g, c) == mul(c, g) == g == mul(g, g)
assert circle(c)[1] == 1+7*F(99, 100)**3 and circle(g)[1] == 1
# A shared sign in a joint tensor square preserves charged squares.
assert sum(F(1, 8)*(1 if i < 4 else -1)**2 for i in range(8)) == 1
assert sum(F(1, 8)*(1 if i < 4 else -1) for i in range(8))**2 == 0
print("JP141  rare, massive, zero-deleted parity, slow charge and shared-sign controls exact")


# Kantorovich inequality including the extremal distribution.
a, b = F(2), F(7)
for j in range(10):
    r = F(j, 9)
    ratio = (r*a*a+(1-r)*b*b)/(r*a+(1-r)*b)**2
    assert ratio <= (a+b)**2/(4*a*b)
    assert (ratio == (a+b)**2/(4*a*b)) == (r == b/(a+b))
# Uniform tangent sphere, E xi^(2j) >= (E xi^2)^j.
for j in range(10):
    assert F(1, 2*j+1) >= F(1, 3)**j
for delta in [F(1, 2), F(1, 5), F(1, 100)]:
    assert 1-F(3, 4)*delta**2 >= (1-F(2, 5)*delta**2)**2
assert F(2, 5)+F(1, 4) <= F(2, 3)
assert 3*6*3*F(2, 3) == 36
assert 9*(3*6+F(6**2, 4)) == 243
# Different per-edge upper bounds and the additive perturbation in the dual.
for r in [F(1, 2), F(1, 7), F(1, 13)]:
    for n in [2, 7, 13]:
        t = r**3/(2*n**3)
        assert (r/n)**3 == 2*t
        for y in [F(0), t, F(1, n**3), F(1)]:
            dev = r*y+t
            assert dev**2/(2*(y+dev/3)) >= 3*r*t/8
        for a, b, c in product([F(1, n), F(1, 2), F(1)], repeat=3):
            assert (a+r/n)*(b+r/n)*(c+r/n) >= a*b*c+2*t
print("JP141  angular comparison, 36/243 constants and histogram perturbation exact")


# Constructive trial. Test the whole overlap argument at equality in the
# permitted initial ratio, with a nonstationary rational initial vector.
def mv(a, x):
    return [sum(b*y for b, y in zip(row, x)) for row in a]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


alt = [v[1], -v[0]]
h = z-1
b0 = [x+y/27 for x, y in zip(v, alt)]
assert dot(v, b0)**2 * z == dot(b0, b0)
b = mv(k, mv(k, mv(k, b0)))
assert dot(b, b) == 1+h**3
hb, kb = mv(half, b), mv(k, b)
bn = dot(hb, hb)
assert bn == dot(kb, b) and bn*(1+h**3) >= dot(b, b)
b1 = mv(k, b0)
assert dot(b1, mv(k, b1))*(1+h**3) < dot(b1, b1)
trial = {(i, j, l): sum(hb[w]**2/bn * half[w][i]*b[i]/hb[w] *
                         half[w][j]*b[j]/hb[w] * half[w][l]*b[l]/hb[w]
                         for w in range(2)) for i, j, l in p}
assert sum(trial.values()) == 1
for (i, j), w in marginal(trial, 2).items():
    assert w == b[i]*k[i][j]*b[j]/bn
    assert marginal(trial, 1)[i,] == b[i]*kb[i]/bn

# The two-orientation interval uses log(1+x) <= x and
# log(1+a)-log(1+b) >= (a-b)/(1+a).
r, target = F(1, 318), F(1, 316)
assert r*r + 6*r**3 + 558*F(1, 10**8) < (target-r)/(1+target)
assert 21*F(1, 625) > target
# Check 1-sqrt(1-t) coefficients by squaring the complementary series.
coeff = [F(1)]
for j in range(1, 21):
    coeff.append(coeff[-1]*F(2*j-3, 2*j))
    assert coeff[-1] < 0
    assert sum(coeff[i]*coeff[j-i] for i in range(j+1)) == -(j == 1)
print("JP141  constructive trial, failed short fold, 1/318 margin and root coin exact")
