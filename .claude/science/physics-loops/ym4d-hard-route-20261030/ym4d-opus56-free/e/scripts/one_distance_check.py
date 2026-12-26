# Check of the algebra of the "one distance" corollary (Section 3).
# Data: S nonincreasing, S(t) <= C(1+t^{-2d}), L > max(4,d), a = L/(L-4).
# Claim: with b = (2 e sqrt(C)/eps)^(1/(L-4)) and R = b t0^a,
#   sup_t R^4 S(t)^{1/2}/(1+R/t)^L <= eps/e   as soon as  S(t0) <= (eps/e)^2 b^{-8} t0^{-8a}.
# Second claim (scale free): if t^8 S(t) <= C0 for t <= t0, lam = min(1,(eps/(e sqrt(C0)))^(1/(L-4))), R = t0/lam,
#   the same holds as soon as t0^8 S(t0) <= lam^8 (eps/e)^2.
import math, random
random.seed(1)
worst1 = worst2 = 0.0
for trial in range(4000):
    d = random.uniform(0, 12)
    L = max(4, d) + random.uniform(0.3, 6)
    C = 10**random.uniform(0, 6)
    eps = 10**random.uniform(-8, 0)
    t0 = 10**random.uniform(0, 4)
    a = L/(L-4)
    b = (2*math.e*math.sqrt(C)/eps)**(1/(L-4))
    # work with logarithms; the extremal S is C(1+t^{-2d}) below t0 and the constant S(t0) beyond
    lR = math.log(b) + a*math.log(t0)
    lS0 = 2*math.log(eps/math.e) - 8*math.log(b) - 8*a*math.log(t0)
    best = -1e300
    for k in range(-400, 401):
        t = t0*10**(k/40)
        lt = math.log(t)
        if t <= t0:
            lS = math.log(C) + (math.log1p(math.exp(-2*d*lt)) if -2*d*lt < 700 else -2*d*lt)
        else:
            lS = lS0
        x = lR - lt
        lden = L*(x + math.log1p(math.exp(-x)) if x > 0 else math.log1p(math.exp(x)))
        best = max(best, 4*lR + lS/2 - lden)
    worst1 = max(worst1, best - math.log(eps/math.e))
    C0 = 10**random.uniform(-3, 6)
    lam = min(1.0, (eps/(math.e*math.sqrt(C0)))**(1/(L-4)))
    lR = math.log(t0/lam)
    lS0 = 8*math.log(lam) + 2*math.log(eps/math.e) - 8*math.log(t0)
    best = -1e300
    for k in range(-400, 401):
        t = t0*10**(k/40)
        lt = math.log(t)
        lS = math.log(C0) - 8*lt if t <= t0 else lS0
        x = lR - lt
        lden = L*(x + math.log1p(math.exp(-x)) if x > 0 else math.log1p(math.exp(x)))
        best = max(best, 4*lR + lS/2 - lden)
    worst2 = max(worst2, best - math.log(eps/math.e))
print("largest log(left side) - log(eps/e): first claim %.3e, second claim %.3e (must be <= 0 up to rounding)" % (worst1, worst2))
