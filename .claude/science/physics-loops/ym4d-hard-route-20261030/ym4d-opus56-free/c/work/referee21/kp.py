# python3 -I kp.py : how far would the count of entry (p) carry a Kotecky-Preiss sum over closed connected plaquette sets,
# if M(u) is what the series and the Monte Carlo say?  (Guide only: spin 1/2, no branch lines, M not proved.)
# Condition used: every link of a set X carries at most 3 G(v) (a set through a link has >= 2 of its 6 plaquettes), X has <= 2|X| links,
# so  6 |X| f G(v) <= a |X|  with v = u0 e^a, weight of a set <= f u0^|C|.
import math

def I(n, x):
    s = 0.0
    t = (x / 2) ** n / math.factorial(n)
    k = 0
    while t > 1e-18:
        s += t
        k += 1
        t *= (x / 2) ** 2 / (k * (k + n))
    return s

def ratio(b):
    return I(2, b) / I(1, b)

def beta(u):
    lo, hi = 0.0, 5.0
    for _ in range(80):
        m = (lo + hi) / 2
        if ratio(m) < u:
            lo = m
        else:
            hi = m
    return lo

# u M(u) through u^18, coefficients from series.py
def uM(u):
    return 4*u**6 + 60*u**10 + 20*u**12 + 1092*u**14 + 264*u**16 + 22228*u**18

for f in (4, 1):
    best = (0, 0)
    for i in range(1000, 3600):
        u = i / 10000
        x = uM(u)
        v = u * (1 + x) ** -9
        G = x / (1 + x)
        a = 6 * f * G
        best = max(best, (v * math.exp(-a), u))
    print("factor", f, ": u0 up to %.4f (from u = %.3f), beta up to %.3f" % (best[0], best[1], beta(best[0])))
print("u(0.816) = %.5f, u(0.8165) = %.5f, u(1.2) = %.5f, u = 1/5 at beta = %.4f, u = 0.291 at beta = %.4f, u = 0.23 at %.4f, u = 0.24 at %.4f"
      % (ratio(0.816), ratio(0.8165), ratio(1.2), beta(0.2), beta(0.291), beta(0.23), beta(0.24)))
