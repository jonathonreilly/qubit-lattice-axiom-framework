"""Finite OU49 identities over rationals. No lattice trajectory or fitted input."""
from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def affine_contact():
    # Exact through degree 4 in each standard normal variable.
    weights = [F(1, 12), F(1, 6), F(1, 2), F(1, 6), F(1, 12)]
    assert [sum(p*x**k for x, p in zip(range(-2, 3), weights))
            for k in range(5)] == [1, 0, 1, 0, 3]
    mat = ((1, -2), (3, 2))
    shift = (2, -3)
    trace_square = sum(mat[i][j]*mat[j][i] for i, j in product(range(2), repeat=2))
    wrong = sum(dot(row, row) for row in mat)
    lhs = rhs = flipped = 0
    for x, y in product(range(-2, 3), repeat=2):
        p = weights[x+2]*weights[y+2]
        v = tuple(dot(row, (x, y))+c for row, c in zip(mat, shift))
        score = dot(v, (x, y))-sum(mat[i][i] for i in range(2))
        f = x*x + 2*x*y - y
        grad = (2*x + 2*y, 2*x - 1)
        contact = 2*dot(v, grad) - dot(v, v) - trace_square
        lhs += p*f*f
        rhs += p*((f-score)**2 + contact)
        flipped += p*((f+score)**2 + contact)
    transposed = rhs + trace_square - wrong
    assert lhs == rhs and lhs != transposed and lhs != flipped
    print("Gaussian affine contact, direct / formula / transpose / flipped:",
          lhs, rhs, transposed, flipped)


def shell():
    # Gradient of a mean-zero periodic scalar, 1D. Project by removing the mean.
    n = 72
    w = [F(int(i == 0)) for i in range(n)]

    def covariance(a, z):
        return dot(a, z) - sum(a)*sum(z)/n

    def test(radius):
        # Discrete tent on a circle, negative second difference compact.
        h = [F(max(0, radius-min(i, n-i)), 2) for i in range(n)]
        b = [2*h[i]-h[i-1]-h[(i+1) % n] for i in range(n)]
        sigma = [a-z for a, z in zip(w, b)]
        return b, sigma

    b, s = test(5)
    other, u = test(8)
    direct = covariance(w, w)
    twice = dot(b, w) + dot(b, s) + covariance(s, s)
    mixed = dot(b, w) + dot(other, s) + covariance(u, s)
    spurious = dot(b, w) + dot(other, s) + covariance(u, u)
    assert direct == twice == mixed and direct != spurious
    print("Circle, direct / same shell / mixed / false square:",
          direct, twice, mixed, spurious)


def external_shift():
    # Open scalar path. Solve d*d phi = a by integrating the source at each cut.
    m = 12
    phi = [F(max(-3, min(i-m, 3)), m) for i in range(2*m+1)]
    dphi = [y-x for x, y in zip(phi, phi[1:])]
    a = [x-y for x, y in zip([0]+dphi, dphi+[0])]
    restored = [-sum(a[:i+1]) for i in range(2*m)]
    assert sum(a) == 0 and restored == dphi
    assert not any(a[m-2:m+3]) and restored[m] != 0
    # Isolate a symmetric quadratic form using coordinate and pair sums.
    mat = [[(i+2)*(j+2) - 4*int(i == j) for j in range(4)] for i in range(4)]

    def read(indices):
        u = [restored[m]*int(i in indices) for i in range(4)]
        return dot(u, [dot(row, u) for row in mat])

    diag = [read([i]) for i in range(4)]
    off = [(read([i, j])-diag[i]-diag[j])/2 for i in range(4) for j in range(i)]
    assert [m*m*z for z in off] == [mat[i][j] for i in range(4) for j in range(i)]
    assert any(off)
    print("Exterior shift, interior increment / scaled mixed entries:",
          restored[m], *(m*m*z for z in off))


def powers():
    eta, local, link = F(1, 10**5), F(1, 1000), F(1, 20)
    margins = [local-12*eta, link-3*local, 1-eta-4*local,
               F(1, 2)-F(1, 20)-16*3*eta-F(1, 4)]
    assert min(margins) > 0
    print("Strict power margins, shell / polynomial / shifts / hats:", *margins)


if __name__ == "__main__":
    affine_contact()
    shell()
    external_shift()
    powers()
