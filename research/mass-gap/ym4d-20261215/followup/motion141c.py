"""MC141. Rational checks, including failures of two unjustified extensions."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

if not __debug__:
    raise RuntimeError("enable assertions")


def expupper(x):
    assert 0 < x < 12
    return sum(x**j/factorial(j) for j in range(40)) + x**40/factorial(40)/(1-x/41)


def explower(x):
    return sum(x**j/factorial(j) for j in range(24))


# Comparison and threshold constants.
assert 8*59 < 2*(32-16)**2
assert explower(Q(12)) > 8
assert explower(Q(24)) > 8*44
assert Q(12)-3-Q('3.767')*(1+Q(1,1024)) > 0 and explower(Q(3)) > 8
assert Q(1,2)/expupper(Q(19,2)) > Q(2,10**6)/Q(9,10)
assert (1-1/explower(Q(3)))/5 > Q(1,6)

# Discrete triangular displacement and the variance margin.
for xi in [Q(1,8), Q(1,5), Q(1,7), Q(1,48), Q(9,37)]:
    k = -(-12//xi)
    assert k*xi/2 >= 6
    for m in [1024, 2048]:
        w = int(xi*m)
        p = Q(sum(2*(w+1-a) for a in range(1,w+1) if 2*a >= xi*m),(w+1)**2)
        assert p >= Q(1,5)
    B = 1-Q(1,10*k*k)
    Bp = 1-Q(1,7*k*k)
    assert 1-Q(1,6*k*k) < Bp < B < 1

# A raw centered vector on a cyclic translation space.
n = 401
f = [Q(1,2) if i<24 else -Q(1,2) if i<48 else Q(0) for i in range(n)]
def corr(d):
    return sum(x*f[(i+d)%n] for i,x in enumerate(f))
V = corr(0)
for a,k in [(1,48),(3,20),(5,12)]:
    assert corr(k*a) == 0
    assert k*k*(V-corr(a)) >= V-corr(k*a)
    assert V-corr(a) < V-corr(k*a)  # omission of the telescoping cost

# Second derivative signs after removing positive factors. The wrong extension
# from the small spectral interval to the entire unit interval can fail.
def curv(z,p,a):
    return -a*(p-a)+(a+1)*(p-a-1)*z

for a,p in product([Q(17,16),Q(9,8),Q(19,16)],[Q(3),Q(13,4),Q(10),Q(1000)]):
    assert curv(Q(1,2),p,a) < 0
    assert a-(a+1)*Q(1,2) > 0
assert curv(1,10,Q(17,16)) > 0
# Exact Jensen test with power p=3. Use the single exponent a=17/16 of the
# averaging family. Mix two powers to a rational sixteenth power.
x,y,z = Q(1,4),Q(1,2),Q(2,3)
w = (z**48-y**48)/(z**48-x**48)
b = lambda x: x**17*(1-x**16)
assert 0 < w < 1 and w*x**48+(1-w)*z**48 == y**48
assert w*b(x)+(1-w)*b(z) < b(y)

# Maximum norm shells, then a Bessel example with centered translates and
# a positive trace. One constant vector has been removed from every column.
for a in range(1,8):
    assert (2*a+1)**3-(2*a-1)**3 == 24*a*a+2
assert 1+24*6+2+192*6 < 1300  # e > 2, e^T >= T^3/6
for size in [4,8,16]:
    sites = size**3
    # v_i = e_i - mean(e_j), R^M is the identity on the mean and r on
    # centered vectors. Evaluate diagonal and off-diagonal Gram entries.
    diag = (1-Q(1,sites))**2 + (sites-1)*Q(1,sites**2)
    off = -2*(1-Q(1,sites))/sites + (sites-2)*Q(1,sites**2)
    r = Q(1,3)**size
    heat = (sites-1)*r
    assert diag+(sites-1)*off == 0
    assert diag+(sites-1)*abs(off) < 2
    assert sites*diag*r == heat
    # For one repeated common bit, the sum is sites times the centered heat.
    assert sites*r > 2*r
print("MC141: finite margins, smoothing, spectral concavity, shells and shared-bit failure passed")
