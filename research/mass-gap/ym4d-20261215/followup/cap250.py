"""BO250 finite identities and barriers. No proof of asymptotic claims."""
from cmath import cos, sin
from itertools import product
from math import exp, log, pi, sqrt

for k in (1, 8, 27, 125):
    t = log(16*k**(1/3))
    for i in range(48):
        z = i*pi/24 + 1j*t
        a, b = cos(z), sin(z)
        scalar = a**4 - 6*a*a*b*b + b**4
        assert abs(scalar-cos(4*z)) <= 1e-10*abs(scalar)
    # Aligned determinant growth. Single-link comparison has no such power.
    assert cos(4j*t).real > 8*k*cos(1j*t).real
    assert cos(1j*t).real <= k*cos(1j*t).real

# Posterior disclosure of dependent signs changes the second-block law.
def prob(t, bits):
    return sum(0.5 * prod(t if bit == z else 1-t for bit in bits)
               for z in (0, 1))


def prod(xs):
    r = 1.
    for x in xs:
        r *= x
    return r


def affinity(bits):
    return sum(sqrt(prob(.9, bits+(z,))/prob(.9, bits)
                    * prob(.6, bits+(z,))/prob(.6, bits)) for z in (0,1))


for n in range(2, 9):
    joint = sum(sqrt(prob(.9, b)*prob(.6, b))
                for b in product((0, 1), repeat=n))
    ceiling = prod(max(affinity(b) for b in product((0, 1), repeat=i))
                   for i in range(n))
    assert joint <= ceiling + 1e-12
    assert joint < 0.99 < affinity(())
# The real-axis lower for the positive mixture survives arbitrary weights.
for w in (.001, .3, .999):
    for i in range(24):
        x = cos(i*pi/12).real
        l = w*exp(-20*x)+(1-w)*exp(20*x)
        assert log(l) >= -20-1e-12
print("BO250 fourfold growth and dependent affinity checks passed")
