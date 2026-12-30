"""Check the annular test by rational tensor projections in four dimensions.

Compute the three components of the normal decomposition directly
from a matrix. The signed test is assembled after coordinate changes.
"""
from fractions import Fraction as F
from itertools import product
from resource import RUSAGE_SELF, getrusage


axes = range(4)
perms = [(0, 1, 2, 3), (2, 1, 0, 3), (0, 3, 2, 1)]


def tensor(x):
    # H = S times orthogonal projection onto the normal complement.
    # The traceless test matrix A has diagonal (1, -1, 0, 0).
    s = sum(t*t for t in x)
    h = [[s*(i == j) - x[i]*x[j] for j in axes] for i in axes]
    ax = (x[0], -x[1], 0, 0)
    trace = sum(x[i]*ax[i] for i in axes)
    vector = [sum(h[i][j]*ax[j] for j in axes) for i in axes]
    spin = [3*(h[i][0]*h[0][j]-h[i][1]*h[1][j]) + trace*h[i][j]
            for i in axes for j in axes]
    scalar = F(trace**2, s**2)
    return (scalar, -F(sum(t*t for t in vector), s**3),
            F(sum(t*t for t in spin), 18*s**4)-scalar/3)


def coeff(x):
    s = sum(t*t for t in x)
    p = [(x[i]**2-x[j]**2)**2 for i, j, _, _ in perms]
    d = [s*(s-x[i]**2-x[j]**2) for i, j, _, _ in perms]
    c = [p[i-2]*d[i-1]-p[i-1]*d[i-2] for i in range(3)]
    det = sum(c)
    return [-det*t for t in c], det**2


def window(x):
    # Deliberately asymmetric in the four axes.
    return (2*x[1]+3*x[2]-x[3])**2+1


def check():
    count, target = 0, 0
    found = [F(0)]*3
    for x in product(range(-3, 4), repeat=4):
        if not 4 < sum(t*t for t in x) < 16:
            continue
        count += 1
        target += window(x)*coeff(x)[1]
        psi = 0
        for i, perm in enumerate(perms):
            y = tuple(x[j] for j in perm)
            psi += window(y)*coeff(y)[0][i]
        for j, entry in enumerate(tensor(x)):
            found[j] += psi*entry
        assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
    assert target > 0 and found == [0, target, 0]
    print(count, target, found)


if __name__ == "__main__":
    check()
