"""TH145 finite identities and adverse controls. Standard library, no Wilson data."""
from fractions import Fraction as Q
from math import exp, log, log1p, prod


def matrix(func):
    return tuple(tuple(Q(func(i, j)) for j in range(4)) for i in range(4))


def adj(a):
    return tuple(zip(*a))


def matmul(a, *others):
    for b in others:
        a = tuple(tuple(sum(x*y for x, y in zip(row, col))
                        for col in adj(b)) for row in a)
    return a


def power(a, n):
    return matmul(identity, *([a]*n))


def tr(a):
    return sum(a[i][i] for i in range(4))


def avg(items):
    items = list(items)
    return matrix(lambda i, j: sum(t[i][j] for t in items)/len(items))


identity = matrix(lambda i, j: i == j)
u = matrix(lambda i, j: (i-j) % 4 == 1)
r = matrix(lambda i, j: Q([7, 2, 1, 2][(i-j) % 4], 12))
bands = [matrix(lambda i, j: Q(1, 4)),
         matrix(lambda i, j: Q([1, 0, -1, 0][(i-j) % 4], 2)),
         matrix(lambda i, j: Q((-1)**(i-j+4), 4))]
eigs = (Q(1), Q(1, 2), Q(1, 3))
for b, lam in zip(bands, eigs):
    assert matmul(r, b) == matrix(lambda i, j: lam*b[i][j])
    assert matmul(b, b) == b
assert sum(map(tr, bands)) == 4
p = matrix(lambda i, j: identity[i][j]-bands[-1][i][j])
assert matmul(p, p) == p and tr(p) == 3
mark = matrix(lambda i, j: ((5*i + 3*j + i*j) % 7)-2)
ks = [matmul(power(u, j), mark, power(adj(u), j)) for j in range(4)]
slots = (0, 1, 3)
s, w = 12, 1
z = tr(power(r, s))
d = power(r, s-2*w)


def shifted_matrix(v):
    return avg(matmul(ks[x], d, v, adj(ks[x])) for x in slots)


def rectangle(h, right_shift=1):
    return sum(tr(matmul(h, adj(ks[(x+1) % 4]), ks[(y+right_shift) % 4],
                         h, adj(ks[y]), ks[x]))
               for x in slots for y in slots)/len(slots)**2


a = shifted_matrix(u)
norm_sq = tr(matmul(a, adj(a)))
assert norm_sq == rectangle(d)
assert tr(matmul(p, a))**2 <= tr(p)*norm_sq
assert norm_sq != rectangle(d, 0)  # omitting one of the common shifts
assert norm_sq != rectangle(power(r, s//2-2*w))
assert norm_sq != tr(matmul(a, a))  # forgetting the conjugate
nu1 = tr(matmul(power(r, s), u))/z
mu0 = tr(matmul(p, shifted_matrix(identity)))/z
mu1 = tr(matmul(p, a))/z
b2 = sum(tr(matmul(power(r, s-4*w), power(matmul(adj(ks[x]), ks[x]), 2)))
         for x in slots)/len(slots)/z
assert (mu0-mu1)**2 <= (2-2*nu1)*b2
assert 0 < nu1 < 1 and abs(mu1) < mu0
# Formula (8) with an asymmetric cluster.
assert tr(matmul(power(r, 2*s-w), mark))**2 <= (
    tr(matmul(power(r, s-2*w), adj(mark), mark))*tr(power(r, 3*s)))
# A translation-invariant identity factor repeats every block.
for copies in (2, 17, 10**6):
    expanded_z = copies*z
    assert copies*tr(matmul(power(r, s), u))/expanded_z == nu1
    assert copies*tr(matmul(p, a))/expanded_z == mu1
    assert (copies*tr(p))*(copies*norm_sq)/expanded_z**2 == tr(p)*norm_sq/z**2
# Quadratic form of density 1+cos(2*pi*t) on alternating tent coefficients.
for n in (1, 3, 16, 100):
    c = [(-1)**abs(j)*Q(n+1-abs(j), n+1) for j in range(-n, n+1)]
    assert c[n] == 1
    density_norm = sum(v*v for v in c)+sum(a*b for a, b in zip(c, c[1:]))
    assert density_norm == Q(1, n+1)
    assert sum(v*v for v in c) >= 1  # Haar control
    b = Q(2, 5)
    c = [Q(1)]+[-Q(1, n)]*n
    mixed = b*sum(c)**2+(1-b)*sum(v*v for v in c)
    assert mixed == (1-b)*(1+Q(1, n))


def log_ratio(side, g):
    t = 3*log(side)
    return side**3*(log1p(exp(-g*t))-log1p(exp(-g*side)))


for side in (64, 256, 1024):
    assert 0 < log_ratio(side, 1) < 1
    assert log_ratio(side, 1/side) > side**3/5
# Test both choices in (12) using a nonintegral s/B and a static multiplicity.
B, side = 8, 2057
energies = [0, .0004, .0011, .0037, .089, .091]


def log_z(a):
    return log(sum(exp(-a*e) for e in energies)) + log(10000)


for ell in (side//B, (2*side+B-1)//B):
    v = (2*ell-1)*B
    dr = (log_z(side)-log_z(v))/(v-side)
    log_ratio_shifted = log_z(B)-log_z(side)+(B-side)*dr
    log_curv = log_z(B)+log_z(v)-2*log_z(ell*B)
    assert dr > 0  # top rescaled eigenvalue exceeds one
    assert 0 < log_ratio_shifted <= max(1, (side-B)/(v-side))*log_curv
    if ell == side//B:
        assert 29*side/15 < v < 2*side
        assert log_z(3*side)+3*side*dr > log_z(side)+side*dr
    else:
        assert v >= 3*side
        assert log_z(3*side)+3*side*dr <= log_z(side)+side*dr

# Exact grid interpolation. An off-disk simple pole gives a nonzero remainder.
for n in (2, 6, 16, 40):
    size = 10_003
    nodes = [Q(round(size*(-Q(3, 10)+Q(3*j, 100*(n-1)))), size)
             for j in range(n)]
    nodes[0] = Q(-3*size//10+1, size)
    nodes[-1] = Q(-27*size//100, size)
    assert all(-Q(3, 10) <= b <= -Q(27, 100) for b in nodes)
    assert min(y-x for x, y in zip(nodes, nodes[1:])) >= Q(1, 50*n)
    weights = [prod(-y/(x-y) for y in nodes if y != x) for x in nodes]
    assert sum(weights) == 1 and sum(map(abs, weights)) < 200**n
    assert sum(w*x**(n-1) for w, x in zip(weights, nodes)) == 0
    err = 1 - sum(w/(1+x) for w, x in zip(weights, nodes))
    assert err and abs(err) <= Q(10, 3)*Q(3, 4)**n
print("TH145 transfer, moment, quadratic form, interpolation and spectral controls agree.")
