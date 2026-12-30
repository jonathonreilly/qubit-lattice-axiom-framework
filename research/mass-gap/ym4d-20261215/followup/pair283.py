"""PA283. Exact finite geometry, likelihood and failure controls.

Python 3.12 and SymPy 1.14. No Wilson trajectories.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
import sympy as sy


def plus(x, i):
    return tuple(t + (j == i) for j, t in enumerate(x))


def root_path(x):
    point = (0,) * 4
    chain = Counter()
    for i, count in enumerate(x):
        for _ in range(count):
            chain[point, i] += 1
            point = plus(point, i)
    assert point == x
    return chain


def check_tree(shape):
    """Compute loops by independent root paths, then fill by suffix strips."""
    incidence = Counter()
    points = list(product(*(range(s) for s in shape)))
    tree = set()
    for point in points:
        tree.update(root_path(point))
    assert len(tree) == prod(shape) - 1
    n_bad_sign = n_chords = 0
    for point in points:
        for i in range(4):
            if point[i] + 1 == shape[i]:
                continue
            loop = root_path(point)
            loop[point, i] += 1
            loop.subtract(root_path(plus(point, i)))
            faces = []
            boundary = Counter()
            for j in range(i+1, 4):
                for t in range(point[j]):
                    base = point[:j] + (t,) + (0,)*(3-j)
                    faces.append((base, i, j))
                    incidence[base, i, j] += 1
                    boundary[base, j] += 1
                    boundary[plus(base, j), i] += 1
                    boundary[plus(base, i), j] -= 1
                    boundary[base, i] -= 1
            assert boundary == loop
            assert bool(faces) == ((point, i) not in tree)
            assert len(faces) <= 3 * (max(shape)-1)
            if faces:
                n_chords += 1
                base, _, j = faces[-1]
                corrupted = boundary.copy()
                corrupted[base, j] -= 2
                n_bad_sign += corrupted != loop
    assert n_bad_sign == n_chords > 0
    for (_, _, j), multiplicity in incidence.items():
        assert multiplicity <= prod(shape[j:]) <= max(shape)**3
    return n_chords, max(incidence.values())


def equal(a, b):
    assert sy.simplify(a-b) == 0, (a, b)


def bit(ratio, t):
    v = sy.Matrix([2*t, 1-t*t])/(1+t*t)
    assert v.dot(v) == 1 and all(x > 0 for x in v)
    return ratio*sy.eye(2) + (1-ratio)*v*v.T


def check_laws():
    R = bit(sy.Rational(3, 5), sy.Rational(1, 7))
    M, b = 8, 2
    A, L = R**b, R**(M-b)
    Z = (R**M).trace()
    g = sy.Matrix([sy.sqrt((R**M)[i,i]) for i in range(2)])
    p = A.multiply_elementwise(L)/Z
    m = p*sy.ones(2, 1)
    equal(sum(p), 1)
    assert m[0] != m[1]
    inv_a = inv_ell = cross = 0
    for i,j in product(range(2), repeat=2):
        a = Z*A[i,j]/(g[i]*g[j])
        ell = L[i,j]/(g[i]*g[j])
        equal(a*ell, p[i,j]/(m[i]*m[j]))
        assert sy.simplify(a*ell/Z - p[i,j]/(m[i]*m[j])) != 0
        inv_a += p[i,j]/a
        inv_ell += p[i,j]/ell
        cross += m[i]*m[j]*a
    equal(inv_a, g.dot(L*g)/Z**2)
    equal(inv_ell, g.dot(A*g)/Z)
    equal(cross, inv_ell)
    assert sy.simplify(Z*inv_a) < 1 and sy.simplify(inv_ell) < 1
    # Unequal tilted ends. Compare prescribed and natural reference densities.
    U, V = sy.Matrix([3,4])/5, sy.Matrix([12,5])/13
    f, h = R**2 * U, R**3 * V
    z = U.dot(R**(2+b+3)*V)
    assert z == f.dot(A*h) < 1
    q = sy.diag(*f)*A*sy.diag(*h)/z
    x, y = q*sy.ones(2, 1), q.T*sy.ones(2, 1)
    for r, s in [(V,U), (x.applyfunc(sy.sqrt), y.applyfunc(sy.sqrt))]:
        cost_x = cost_y = 0
        for i,j in product(range(2), repeat=2):
            left = A[i,j]/(r[i]*s[j]) * x[i]*y[j]/q[i,j]
            right = (A*h)[i]/r[i] * (A*f)[j]/s[j]/z
            equal(left, right)
            assert sy.simplify(left-z*right) != 0
            cost_x += q[i,j]*r[i]/(A*h)[i]
            cost_y += q[i,j]*s[j]/(A*f)[j]
        equal(cost_x, f.dot(r)/z)
        equal(cost_y, h.dot(s)/z)
    return R, M, b, Z


def check_exchange(R, M, b, Z):
    A, L = R**b, R**(M-b)
    direct = crossed = overlap = 0
    for x,y,u,v in product(range(2), repeat=4):
        returns = L[y,x]*L[v,u]/Z**2
        d, c = returns*A[x,y]*A[u,v], returns*A[x,v]*A[u,y]
        direct += d
        crossed += c
        overlap += min(d,c)
    equal(direct, 1)
    equal(crossed, (R**(2*M)).trace()/Z**2)
    assert 0 < overlap < crossed < 1
    P = sy.kronecker_product(A, A)
    S = sy.eye(4)
    S.row_swap(1, 2)
    D = (P+S*P)/2
    exterior = (P-S*P)/2
    C = exterior.applyfunc(abs)
    H = D-C
    equal((H*sy.kronecker_product(L,L)).trace()/Z**2, overlap)
    k = M//b
    equal((D**k).trace()/Z**2, (1+crossed)/2)
    equal((exterior**k).trace()/Z**2, (1-crossed)/2)
    assert (D**k-C**k).trace()/Z**2 <= k*overlap
    # For two independent bits, taking absolute values before powering costs.
    Q = sy.kronecker_product(R, R)
    between = sy.kronecker_product(Q,Q)
    indices = [4*j+i for i in range(4) for j in range(4)]
    minor = (between-between[indices,:])/2
    assert (minor**4).trace() < (minor.applyfunc(abs)**4).trace()


def check_ranges():
    v = F(1,44)
    assert 3*v+19*v == F(1,2)
    assert F(3,4)+F(25,8) < 4
    assert F(3,4)+F(13,4) >= 4
    r, theta = sy.symbols("r theta", positive=True)
    cov = sy.Matrix([[1,r],[r,1]])
    equal(cov.det(), 1-r**2)
    equal((sy.eye(2)-theta*(cov-sy.eye(2))).det(), 1-theta**2*r**2)
    j = sy.symbols("j", positive=True)
    weight = sy.integrate(r**2*sy.exp(-2*j*r)/j, (r, 0, sy.oo))
    equal(3/(2*sy.pi**2)*sy.summation(weight, (j,1,sy.oo)), sy.pi**2/240)
    for m in [8, 16, 32]:
        t = sy.Rational(1,m**2)
        slow = bit(1-t,t)
        fast = bit((1-sy.Rational(1,m))**8,t)
        # Both have the same rare stationary atom. Heat still sees both levels.
        assert (2*t/(1+t*t))**2 < sy.Rational(4,m**4)
        assert (slow**m).trace() >= 2-sy.Rational(1,m) > sy.Rational(10,9)
        assert (fast**m).trace() < sy.Rational(10,9)
        assert (slow**(2*m)).trace()/(slow**m).trace()**2 < sy.Rational(41,50)


if __name__ == "__main__":
    for shape in [(2,3,4,5), (5,4,3,2), (4,4,4,4)]:
        print("tree", shape, "chords and max uses", *check_tree(shape))
    check_exchange(*check_laws())
    check_ranges()
    print("pair, exchange, scale and rare-visibility controls passed")

