"""IP232. Rational checks of both extreme cases and two failed prices."""
from fractions import Fraction as F

l, h = F(119, 100), F(11, 2)
q = F(124, 125)
assert 18**3 < q**3*l*h**5
assert q > 17/h**2
assert 1 < (q-17/h**2)**3*h*l**5
assert 18/l**2 < 13
assert 1-F(1, 500)-q > F(1, 200)
assert 18/(l*h) > 1 and 18/l**2 > 1
assert 17**3 > (1-1/l**2)**3*l*h**5
print("IP232 isolated and adjacent controls passed")
