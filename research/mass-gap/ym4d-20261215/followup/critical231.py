"""Exact algebra checks for the star, strong-pair centering and orientation average.

Run with Python 3 and no dependencies. Finite identities only. There is no
finite approximation to a Wilson ensemble or a spectral gap calculation.
"""
from fractions import Fraction as F
from itertools import product

def add(x, y):
    return tuple(a + b for a, b in zip(x, y))

def scale(r, x):
    return tuple(r * a for a in x)

def sub(x, y):
    return add(x, scale(-1, y))

def dot(x, y):
    return sum(a * b for a, b in zip(x, y))

def norm(x):
    return dot(x, x)

def conjugate(x):
    return (x[0], -x[1], -x[2], -x[3])

def multiply(x, y):
    a, b, c, d = x
    u, v, w, z = y
    return (a*u-b*v-c*w-d*z, a*v+b*u+c*z-d*w,
            a*w-b*z+c*u+d*v, a*z+b*w-c*v+d*u)

def plane(n, c, x):
    tangent = multiply(c, n)
    return sub(scale(dot(n, x), tangent), scale(dot(tangent, x), n))

units = tuple(tuple(int(a == b) for a in range(4)) for b in range(4))
colors = units[1:]
n = scale(F(1, 5), (2, -1, 2, 4))
x = scale(F(1, 5), (1, 2, 2, -4))
assert norm(n) == norm(x) == 1
v = (0, 2, -3, 1)
w = (0, -1, 4, 2)
half = F(1, 2)

def oriented(n, c, z, right):
    if right:
        return multiply(z, multiply(conjugate(n), multiply(c, n)))
    return multiply(c, z)

def generator(c, z, right, inverted):
    # At identity the reversed variable has the generator conjugated
    # by quaternion inversion. The sign is tracked by the raw products.
    if inverted:
        return conjugate(oriented(units[0], c, conjugate(z), right))
    return oriented(units[0], c, z, right)

def star_and_diagonal():
    for c in (v, w, *colors):
        assert sum(norm(sub(multiply(u, c), multiply(c, u)))
                   for u in colors) == 8 * norm(c)
        for z in (x, n, *units):
            left, right = (oriented(n, c, z, r) for r in (False, True))
            height = dot(n, z)
            tangent = multiply(c, n)
            k = plane(n, c, z)
            assert k == scale(half, add(left, right))
            assert norm(k) == height**2 * norm(c) + dot(tangent, z)**2
            assert dot(k, n) == dot(left, n) == dot(right, n)
            assert dot(k, z) == 0
            assert norm(k) + norm(scale(half, sub(left, right))) == norm(c)
        # Rotation plane kills its tangential compression at a nontrivial pole.
        for a, b in product(colors, repeat=2):
            assert dot(multiply(a, n), plane(n, c, multiply(b, n))) == 0
        # Equal polar angles with the six signed coordinate colors give the
        # full diagonal coefficient by their exact isotropic second moment.
        h, s = F(3, 5), F(4, 5)
        points = [multiply(add(scale(h, units[0]), scale(sign*s, a)), n)
                  for a, sign in product(colors, (-1, 1))]
        lost = sum(h * (norm(c) - norm(plane(n, c, z))) for z in points) / 6
        assert lost == F(2, 3)*h*s*s*norm(c)
    # A right generator copied without transporting its axis fails the score.
    assert dot(multiply(x, v), n) != dot(multiply(v, x), n)

def bilinear(c, d, r, t, i, j, a, b):
    # Remove tangential constant and one-variable terms before projection.
    return dot(generator(c, a, r, i), b) - dot(generator(d, b, t, j), a)

def orientation_and_pair():
    # Inverting [6,-1;-1,6] in sum and difference coordinates gives
    # variances 1/10 and 1/14 for half the sum and half the difference.
    var_plus, var_minus = F(1, 2*(6-1)), F(1, 2*(6+1))
    # Polarizing a skew quadratic yields a term linear in each independent
    # coordinate. Rademacher cubature is exact on its square by second moments.
    signs = [(0, *p) for p in product((-1, 1), repeat=3)]
    for i, j in product((False, True), repeat=2):
        for c, d in ((v, w), (v, v), (v, scale(-1, v))):
            mean = 0
            for r, t in product((False, True), repeat=2):
                def pair(a, b):
                    return bilinear(c, d, r, t, i, j, a, b)
                observed = var_plus * var_minus * sum(
                    (pair(a, b)-pair(b, a))**2
                    for a, b in product(signs, repeat=2)) / len(signs)**2
                # Independent target from the compressed left/right cross products.
                q = add(scale((-1)**r, c), scale((-1)**t, d))
                target = F(2, 35)*norm(q)
                assert observed == target
                if c == d and r == t:
                    # Planted defect: replacing the skew difference by the sum.
                    wrong = sum((dot(generator(c, a, r, i), b)
                              + dot(generator(d, b, t, j), a))**2
                                for a, b in product(colors, repeat=2))
                    assert wrong == 0 and observed > 0
                mean += observed / 4
            assert mean == F(2, 35)*(norm(c)+norm(d))
    # The 18 neighbors are ordered. Both endpoint squares contribute.
    average = F(2, 35)*2*18/6
    assert average == F(12, 35)
    assert F(1, 3) - average/3 == F(23, 105)
    # Equal choices of orientation at both ends can double the average.
    assert F(2, 35)*norm(add(v, v)) == 2*F(2, 35)*(norm(v)+norm(v))

def accounting():
    alpha = F(4, 23)**2
    k = F(12, 1000)
    assert alpha + (2*alpha+k)/7 < F(1, 24)
    assert 1 + alpha - 15*(2*alpha+k)/7 > F(2, 3)
    # The higher-degree contribution loses its margin if the variable
    # part is paid at full strength, even with the flat correlation.
    assert 2*F(1, 6)**2 > F(1, 24)
    for u in ((v, v, v, v), (v, w, scale(-1, v), scale(-1, w)),
              (v, w, colors[0], colors[2])):
        total = tuple(map(sum, zip(*u)))
        a = sum(map(norm, u))
        raw = 2 * sum((6 if k == l else 4)*norm(add(u[k], u[l]))
                      for k, l in product(range(4), repeat=2))
        assert raw == 80*a + 16*norm(total)
        assert F(8, 21) <= F(raw, 35*6*a) <= F(24, 35)


def scalar_wait_controls():
    # The normalized scalar zero-momentum transfer solves
    # r^2 - (2 + mu^2) r + 1 = 0 on (0,1). Enclose its root by
    # bisection with exact rational signs, independently of any asymptotic.
    m = 64
    for mu, light in ((F(1, m*m), True), (F(4, m), False)):
        low, high = F(0), F(1)
        for _ in range(24):
            mid = (low+high)/2
            if mid*mid - (2+mu*mu)*mid + 1 > 0:
                low = mid
            else:
                high = mid
        assert 0 < low < high < 1
        # Waits cancel at the transfer eigenvector. A fictitious bound
        # using the prefactor from a long prior wait would fail this check.
        for wait in (0, 17, 5*m):
            assert low**(wait+m)/low**wait == low**m
        if light:
            assert low**m > F(9, 10)
        else:
            assert high**m < F(1, 10)


def radial_coefficients():
    # An independent Fourier moment calculation for the Haar radial law
    # sin(theta)^2 dtheta. The normalized constant Laurent coefficient
    # of (z + 1/z)^d (2 - z^2 - 1/z^2) gives its d-th cosine moment.
    def moment(d):
        data = {0: 2, 2: -1, -2: -1}
        for _ in range(d):
            new = {}
            for power, value in data.items():
                for step in (-1, 1):
                    new[power+step] = new.get(power+step, 0) + value
            data = new
        return F(data.get(0, 0), 2**(d+1))
    # Compare normalized tilted integrals after clearing the normalizer
    # and taking d derivatives at zero coupling.
    for d in range(25):
        first = d * (moment(d-1) - moment(d+1)) if d else 0
        second = d * (moment(d)-moment(d+2))
        assert first == 3 * moment(d+1)
        assert second == 4*moment(d+2)-moment(d)
        if d and d%2 == 0:
            # Folding away the cosine in the radial gain would change parity.
            assert second != first

if __name__ == '__main__':
    star_and_diagonal()
    orientation_and_pair()
    accounting()
    scalar_wait_controls()
    radial_coefficients()
    print("Exact star, quaternion, Gaussian pair, ordered-sum, Haar radial and scalar wait checks passed.")
