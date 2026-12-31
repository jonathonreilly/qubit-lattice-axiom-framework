"""Exact scalar checks for CV309. Run python3 collision309.py."""
from fractions import Fraction as F

a = F(15, 32)
assert (1 - a)**(-3) - 1 < F(89, 15)
# 30 negative logarithmic derivative numerator at zero.
assert (208, -178, 30) == (16*13, -(16*3+10*13), 10*3)
assert 3**30 * 89**89 < 8**30 * 64**89

def collision(t):
    return (1 + 2*t)**2 / (1 + 2*t*t)

# Weights at n/2 are 1, 11/50, 11/50.
z = F(11, 50)
u = F(243, 1000)
assert z**15 < u**16 and u < 1 and collision(u) < 2
assert z**3 < F(104, 1000)**2
assert (1 + 2*z)**3 > 2 * (1 + 2*F(104, 1000))**2
# Threshold is tight for two static labels. The old half-period
# scalar constraint still admits a collision count below two.
x = F(1, 3)
q = (1+x)**(-7)
assert (1+x+q)**2 < 2*(1+x*x+q*q)
assert (1+1)**2 == 2*(1+1)
# Four equal times give no multiplicative boost at a common frozen label.
assert F(1, 2) > F(1, 2)**4
print("CV309 scalar bound, separation, threshold and repeat controls passed")
