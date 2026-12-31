"""FM311. Exact polynomial and finite reversible-row controls, no Wilson estimate."""
from fractions import Fraction as F
from itertools import product
from math import comb


def coefficients(d):
    return {
        d + i: (-1)**i * sum(comb(d+k-1, k) * comb(k, i) for k in range(i, d))
        for i in range(d)
    }


def bernstein(d, x):
    return sum(comb(2*d-1, k) * x**k * (1-x)**(2*d-1-k)
               for k in range(d, 2*d))


for degree in range(1, 19):
    coeff = coefficients(degree)
    assert sum(map(abs, coeff.values())) <= 8**degree
    # Interpolate through as many distinct rational points as coefficients.
    for j in range(2*degree+1):
        q = F(j, 2*degree)
        val = sum(c*q**l for l, c in coeff.items())
        assert val == bernstein(degree, q) and 0 <= val <= 1
        for ratio in (1, 2, 5):
            # Raise the error estimate to ratio, with g/a = 1/ratio.
            assert q**degree * (1-val)**ratio <= F(3, 4)**degree

# Two independent reversible signs, uniform stationary law.  One time
# increment has eigenvalues 1/2, 1/3 on the two linear characters.
states = list(product((-1, 1), repeat=2))
marks = [2*x-y+x*y for x, y in states]
eig = (F(1), F(1, 2), F(1, 3), F(1, 6))
char = [(1, x, y, x*y) for x, y in states]
d, b, u = 3, 2, 1  # unit increment, a=d
co = coefficients(d)


def propagate(k, z):
    return [sum(v * (1+x*p*F(1, 2)**k) * (1+y*q*F(1, 3)**k) / 4
                for v, (p, q) in zip(z, states))
            for x, y in states]


def inner(x, y):
    return sum(F(a)*b for a, b in zip(x, y))/4


def centered_pair(t, v):
    z = [a*b for a, b in zip(marks, propagate(v, marks))]
    return [a-sum(z)/4 for a in propagate(t, z)]


def covariance(k):
    return inner(marks, propagate(k, marks))


# Expand the translated words directly in row coordinates.
grid = [(b+l+t, u+m, s*cl*cm) for l, cl in co.items() for m, cm in co.items()
        for t, s in ((0, 1), (d, -1))]
direct = [sum(c*centered_pair(t, v)[i] for t, v, c in grid) for i in range(4)]
assert sum(direct) == 0

# Independently expand the two insertions in the character basis.
amp = [inner(marks, v) for v in zip(*char)]


def filtered(drop_inner=False):
    def p(r):
        return bernstein(d, r)
    out = [F(0)]*4
    for i, r in enumerate(eig):
        for j, s in enumerate(eig):
            mij = sum(F(z[i]*z[j]*m, 4) for z, m in zip(char, marks))
            out[i] += (1-r**d)*r**b*p(r)*mij*s**u*amp[j]*(1 if drop_inner else p(s))
    return [sum(c*v for c, v in zip(z, out)) for z in char]


assert direct == filtered() and direct != filtered(True)
assert inner(direct, direct) > 0
ordinary = crossed = cumulant = F(0)
for (t, v, c), (s, w, k) in product(grid, repeat=2):
    a = covariance(t+s) * covariance(t+s+v+w)
    f = covariance(t+s+v) * covariance(t+s+w)
    ordinary += c*k*a
    crossed += c*k*f
    # Raw four-point moment by advancing along the full line.
    z = marks
    for length in (w, t+s, v):
        z = [m*y for m, y in zip(marks, propagate(length, z))]
    cumulant += c*k*(sum(z)/4 - covariance(v)*covariance(w) - a - f)

first = second = F(0)
for (r, x), (s, y) in product(zip(eig, amp), repeat=2):
    shared = x*x*y*y*(r*s)**(2*b)*(1-(r*s)**d)**2 * bernstein(d, r*s)**2
    first += shared * s**(2*u)*bernstein(d, s)**2
    second += shared * (r*s)**u*bernstein(d, r)*bernstein(d, s)
assert first == ordinary and second == crossed and first > second > 0
assert first + second <= 2*covariance(2*b)**2
assert cumulant == inner(direct, direct)-first-second
assert cumulant != inner(direct, direct)-first
print("FM311 exact finite controls passed. No Wilson heat or native-field estimate.")
