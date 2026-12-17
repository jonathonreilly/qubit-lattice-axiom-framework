"""Finite checks for DR49. Python 3 standard library only."""
from fractions import Fraction as F
from math import erf, exp, isclose, log, sqrt

# q_t has two values per slice and symmetric weights h_i h_j exp(u x_i x_j+w(x_i+x_j)).
# Take exp(2u)=3 and exp(2w)=2.  h need not be symmetric under flipping both signs.
states = [(x, y) for x in (-1, 1) for y in (-1, 1)]


def check_posterior(weight, values):
    def e(fn):
        return sum(weight[x, y] * fn(x, y) for x, y in states) / sum(weight.values())

    def a(x):
        return values[x]

    m = e(lambda x, y: a(x) * a(y))
    x0 = e(lambda x, y: x)
    full = e(lambda x, y: (x + y) * (a(x) * a(y) - m)) / m
    anti = e(lambda x, y: min(a(x), a(y)) * (a(x) - a(y)) * (x - y)) / m
    opp = e(lambda x, y: (x - x0) * (a(y)**2 - max(a(y) - a(x), 0)**2)) * 2 / m
    assert full == opp + anti
    # In the square-root comparison the irrational coefficients cancel separately.
    raw = e(lambda x, y: (a(x) - a(y)) * (x - y))
    const = e(lambda x, y: x * (a(y) * a(x) - m)) * 2 / m
    lin = e(lambda x, y: x * (a(y) - a(x))) * 2
    assert const == full and lin == -raw
    # Hidden vector, uncentered and unnormalized here.
    grad = e(lambda x, y: (a(x) + a(y)) * (x + y - 2*x0)) / 2
    cross = e(lambda x, y: (x - x0) * a(y)) * 2
    assert grad == cross + raw / 2
    return full, anti, opp


wts = {(x, y): F(3 if x == y else 1) * F(2)**((x+y)//2)
       * (x+3)*(y+3) for x, y in states}
print("posterior d, bounded part, residual", *check_posterior(wts, {-1: F(2), 1: F(5)}))
# At zero residual coupling the pure cross is zero. Omitting the correction fails.
iid = {(x, y): F((x+3)*(y+3)) for x, y in states}
d, anti, residual = check_posterior(iid, {-1: F(1), 1: F(17)})
assert residual and d == residual + anti
print("iid corrected residual", residual)

# Gaussian two-increment calculation, second drift depends on a threshold of O_tau.
# Condition on the signs, then integrate the two possible noise events exactly
# up to math.erf and floating-point operations. Unequal endpoint weights are allowed.
beta, tau, cut = 1.4, 0.4, 0.3
wts = {(x, y): (x+3)*(y+3)*exp(beta*x*y) for x, y in states}
mass = energy = second = 0.
for (x, y), val in wts.items():
    low = (1+erf((cut-tau*(x+y))/sqrt(2*tau)))/2
    for prob, b2 in [(low, -0.6), (1-low, 0.9)]:
        p = val*prob/sum(wts.values())
        shift = 0.7*tau + b2*(beta-tau)
        price = 0.7**2*tau + b2*b2*(beta-tau)
        mass += p * exp(shift*(x-y) - price/2)
        energy += p*price
        second += p*((x-y)*shift)**2
assert 0 < mass < 1 and 0 < second < energy
print("adapted exponential, second/price %.8f %.8f" % (mass, second/energy))

# For a normal pair A(t)=A0/(1+4*A0*t).  Integrate in log(1+4*A0*t)
# by composite Simpson and compare with the closed formula for the cross cost.
for m, E in [(32, 1.), (32, 1./128)]:
    r = exp(-E/m)
    R = (1+r)/(1-r)
    k = log(R)
    c = k - 1.5 + 2/R - 0.5/R**2
    count = 4096
    price = sum((1 if i in (0, count) else 4 if i % 2 else 2)
                * (1-exp(k*(i/count-1)))**2 for i in range(count+1)) * k/(3*count)
    assert isclose(price, c, abs_tol=1e-10, rel_tol=0.) and 0 < k-c < 1.5
    print("Gaussian m=%d E=%.8g K=%.8f cross=%.8f" % (m, E, k, c))
# Normalize after the wait, preserving the tiny hidden component in log coordinates.
a, slow, wait = -100., 1/1000, 200
def lognorm(t):
    z = max(-t, a-slow*t)
    return z + log(exp(2*(-t-z)) + exp(2*(a-slow*t-z)))/2
ratios = [exp(lognorm(t+1)-lognorm(t)) for t in (0, wait)]
assert abs(ratios[0]-exp(-1)) < 1e-12 and abs(ratios[1]-exp(-slow)) < 1e-12
print("one unit after waits 0, 200", *(f"{x:.8f}" for x in ratios))
