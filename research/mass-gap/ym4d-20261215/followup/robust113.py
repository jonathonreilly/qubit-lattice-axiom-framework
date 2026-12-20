"""RC113 finite self-checks. Python 3 standard library."""
from fractions import Fraction as F
from math import exp, log

# Direct tilt and deletion on a finite law. The oscillation controls both
# the original exponent and its normalizer.
p = [F(2, 5), F(3, 10), F(3, 10)]
y = [-1, F(1, 4), 1]
removed = [F(1, 16), -F(1, 16), F(1, 32)]
for h in (F(1, 5), F(3), F(16)):
    def tilt(cost):
        w = [float(a)*exp(-h*b) for a, b in zip(p, cost)]
        return [z/sum(w) for z in w], -log(sum(w))/float(h)
    q, value = tilt(y)
    r, _ = tilt([z-d for z, d in zip(y, removed)])
    entropy = sum(a*log(a/float(b)) for a, b in zip(q, p))
    mean = sum(a*b for a, b in zip(q, y))
    assert abs(value-mean-entropy/float(h)) < 1e-12
    assert mean < value < sum(a*b for a, b in zip(p, y))
    assert max(abs(log(a/b)) for a, b in zip(q, r)) <= 2*h*max(map(abs, removed))+1e-12
print("tilt entropy, strict signs, and deletion with normalization passed")

def powers(b):
    return 3*12-b, b+4*(2-12)
assert powers(38) == (-2, -2)
assert all(max(powers(b)) < 0 for b in (37, 38, 39))
assert max(powers(36)) == max(powers(40)) == 0
assert 2+(1-2)*32 == -30
# Weighted shell contribution at r=m is m^4, summable at larger radii.
assert 34+4+1-35 == 4 and 4+1-35 < 0
print("pressure, deletion, and Green powers passed, endpoint margins fail")
