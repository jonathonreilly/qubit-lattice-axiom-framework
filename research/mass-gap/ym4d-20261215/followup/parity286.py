"""PV286 finite controls. Rational identities and deterministic quadrature."""
from fractions import Fraction as F
from math import factorial
from mpmath import mp

mp.dps = 45

# Exact comparisons of the decimal threshold via the atanh expansion.
def log_interval(r):
    a = (r - 1) / (r + 1)
    lower = sum(2 * a ** (2 * j + 1) / (2 * j + 1) for j in range(14))
    return lower, lower + 2 * a**29 / (29 * (1 - a * a))


l2, u2 = log_interval(F(2))
l9, u9 = log_interval(F(10, 9))
lo = 2 - u2 + (1 - u2) / 9 - 10 * u9
hi = 2 - l2 + (1 - l2) / 9 - 10 * l9
assert 3 - 4 * l2 < F("0.2873424") < lo <= hi < F("0.2873425") < F(".288")
assert F(".3") < 1 - u2
for i in range(10):
    for j in range(10):
        a, b = F(i, 10), F(j, 10)
        u, v = a + b, a * b
        B = 1 + u + v
        k = u * u - 2 * v - 2 * v * v
        assert k / B == (1 - a) * (1 - b) * sum(x*x / (1 - x*x) for x in (a, b))
        assert (-2 - 4*v) * B - k == -B*B - (1 + 2*v + 2*u*v + v*v)
        assert a*a / (1 - a*a) <= a / (2 * (1 - a))

# Smith multiplicity of the cyclic factor.
for winding in range(1, 1025):
    for j in range(1, 9):
        assert ((2**winding - 1) % (3**j) == 0) == (winding % (2 * 3**(j-1)) == 0)


def intensity(z, rates, d):
    D = mp.fprod(1 - z*r for r in rates)
    H = mp.fsum((z*r)**d / (1 - (z*r)**d) for r in rates)
    return D, H


def probability(rates, d=2):
    return mp.quad(lambda z: mp.fprod(intensity(z, rates, d)) / z, [0, 1])


p = probability([1, mp.mpf(1)/9])
assert mp.mpf("0.2873424") < p < mp.mpf("0.2873425")
assert abs(p - (2-mp.log(2)+(1-mp.log(2))/9-10*mp.log(mp.mpf(10)/9))) < mp.mpf("1e-36")
spread = probability([1, mp.mpf(".3"), mp.mpf(".3")])
tight = probability([1, mp.mpf(".6")])
dust = mp.quad(lambda z: z * mp.exp(-mp.mpf(".6") * z) / (1+z), [0, 1])
assert dust < spread < tight

# Normalized version of (5) using two distinct groups with multiplicity.
def grouped(groups, d):
    Z = sum(n*x for n, x in groups)
    weights = [(n, x/Z) for n, x in groups]
    def f(y):
        D = mp.fprod((1-y*x)**n for n, x in weights)
        return y**(d-1) * D * sum(n*x**d / (1-(y*x)**d) for n, x in weights)
    return mp.quad(f, [0, 1, 8, 50, 200, Z])


N = 10000
for groups, sign in [([(N, mp.mpf(1))], -1),
                     ([(1, mp.mpf(1)), (N**3, mp.mpf(N)**-2)], 1)]:
    Z = sum(n*x for n, x in groups)
    def power(d):
        return sum(n*(x/Z)**d for n, x in groups)
    P = power(2)
    q = P / (1+P)
    even = grouped(groups, 2)
    assert sign * (even - q) > 0
    assert abs((even-q) / (q*q) - (6*power(4)/(P*P)-2-8*power(3)/P)) < 100*P
    for d in [2, 6]:
        ratio = grouped(groups, d) / (factorial(d-1)*power(d))
        assert 1 - P*d*(d+1) - 2*d/Z <= ratio <= (1-1/Z)**(-d)
        assert abs(ratio-1) < mp.mpf(".01")

# Finite minor for matching heat powers 1,2 and divisibility by 2,6.
rates = [mp.mpf(x) for x in ("1", "1", ".4", ".3", ".2", ".1")]
def gradient(d, x):
    def f(z):
        D, H = intensity(z, rates, d)
        return D * (d*(z*x)**(d-1)/(1-(z*x)**d)**2 - H/(1-z*x))
    return mp.quad(f, [0, 1])


minor = mp.matrix([[1, 2*x, gradient(2, x), gradient(6, x)] for x in rates[2:]])
assert abs(mp.det(minor)) > mp.mpf("1e-14")
for d in [2, 6]:
    step = mp.mpf("1e-12")
    def perturbed(h):
        return probability(rates[:-1] + [rates[-1]+h], d)
    diff = (perturbed(step)-perturbed(-step))/(2*step)
    assert abs(diff - gradient(d, rates[-1])) < mp.mpf("1e-20")
print("PV286 threshold in (0.2873424, 0.2873425), pair and Smith identities verified")
print("PV286 both signs, grouped moment bounds and finite derivative minor verified")
