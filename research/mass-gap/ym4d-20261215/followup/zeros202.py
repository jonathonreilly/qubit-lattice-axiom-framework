"""Test the signed multiplicity and the smooth-test failure in FZ202."""
import cmath
import math
from fractions import Fraction


def angles(k):
    return [cmath.exp((2*j+1)*math.pi*1j/k) for j in range(k)]


for n in (2, 4, 8, 16, 32):
    k = 4*n
    U, V = angles(k), angles(2*k)
    signed = [(v, 2) for v in U]+[(v, -1) for v in V]
    # product over roots of 1 + x^k, including the two copies
    for j in range(k):
        assert abs(sum(t*v**j for v, t in signed)) < 1e-10
    assert abs(sum(t*v**(-k) for v, t in signed)/k+2) < 1e-11
    assert sum(t for v, t in signed) == 0
    assert len(U)-len(V) != 0
    for energy in (1/n, .7):
        z = math.exp(-energy/4)
        h = 2*math.log1p(z**k)-math.log1p(z**(2*k))
        logs = sum(t*math.log(abs(1-z/v)) for v, t in signed)
        assert abs(logs-h) < 1e-11
        if energy == 1/n:
            assert h > .49
    # Uniform mesh input energies in (0,1] give pressure of order 1/n.
    r = 32*n
    p = sum(2*math.log1p(math.exp(-n*j/r)) -
            math.log1p(math.exp(-2*n*j/r)) for j in range(1, r+1))/r
    assert .3 < p*n < 2.1

# Test the Wilson contact normalization algebra, with exact rational coefficients.
for B in (4, 6, 10):
    s, a = 8, Fraction(7, 3)
    value = 2 * (3*s**3) * (2*a/4)**(4*B) / s**3
    assert value == 6*(a/2)**(4*B)
# Circular means preserve the real logarithmic kernel and inverse moments.
v, q0 = .42+.23j, .5
def test(z):
    return math.log(abs(1-q0/z))+sum(((q0/z)**k).real/k for k in range(1, 12))
good = [test(v+.025*u) for u in angles(64)]
bad = [math.log(abs(v+.4*u-q0)) for u in angles(128)]
assert abs(sum(good)/len(good)-test(v)) < 1e-12
assert abs(sum(bad)/len(bad)-math.log(abs(v-q0))) > .2
print("FZ202 charge signs, high angular frequency, pressure controls OK")
