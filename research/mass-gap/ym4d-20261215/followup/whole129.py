"""WH129, exponent checks and centered level recombination."""
from fractions import Fraction as F
from itertools import product
from math import log, sqrt

for delta, alpha, zeta, ce in [
    (F(1), F(0), F(1, 50), F(19, 10)),
    (F(5, 2), F(1, 5), F(1, 20), F(2, 5)),
    (F(0), F(1), F(1, 10), F(14, 5))
]:
    assert delta+2*alpha+zeta < 3
    assert delta+ce+zeta < 3
    assert 1-zeta > zeta/2
assert F(5, 2)+2*F(1, 4)+F(1, 20) > 3
assert F(32, 9) < F(80, 21)

p = [F(1, 23), F(5, 23), F(17, 23)]
def mean(f):
    return sum(x*y for x, y in zip(f, p))
def cov(f, g):
    return mean([x*y for x, y in zip(f, g)]) - mean(f)*mean(g)
events = [list(a) for a in product([0, 1], repeat=3) if any(a)]
count = 0
for r in (F(1, 8), F(1, 2), F(15, 16)):
    z = max(r*cov(a, a)/mean(a) for a in events)
    for a, b in product(events, repeat=2):
        bound = min(float(mean(a)), float(mean(b)), float(z)*sqrt(float(mean(a)*mean(b))))
        assert abs(float(r*cov(a, b))) <= bound + 1e-14
    for f in product([-15, -1, 0, 1, 4, 100], repeat=3):
        norm = mean([x*x for x in f])
        assert float(r*cov(f, f)) <= float(2*z*norm)*(1-log(z)) + 1e-12
        count += 1
    a = events[0]
    assert r*cov(a, a) < r*mean(a) + (1-r)*mean(a)**2
print("Centered returns tested", count, "and exponent controls passed")
