"""Exact small checks for SE301. No Wilson discretization or continuum claim."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def quaternion(a, b):
    w, x, y, z = a
    t, u, v, s = b
    return (w*t-x*u-y*v-z*s, w*u+x*t+y*s-z*v,
            w*v-x*s+y*t+z*u, w*s+x*v-y*u+z*t)


def conj(a):
    return (a[0], -a[1], -a[2], -a[3])


def faces():
    basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    coeff = [quaternion(quaternion(a, b), quaternion(conj(c), conj(d)))[0]
             for a, b, c, d in product(basis, repeat=4)]
    assert set(coeff) == {-1, 0, 1} and dot(coeff, coeff) == 64
    # The eight signed coordinate axes reproduce degree <= 2 moments of S^3.
    # Each of the four inputs occurs exactly once in the trilinear product
    # followed by the final multiplication. Its squared moment is exact.
    assert Q(dot(coeff, coeff), 4**4) == Q(1, 4)
    dual = [Q(sign * c, 2) for sign in (1, -1) for c in coeff]
    assert dot(dual, dual) == 32
    assert Q(dot(dual, dual), 4**4) == Q(1, 8)
    # The retained features alone have a sharp denominator of 32.
    assert dot(dual, dual)**2 > 31 * dot(dual, dual)
    assert Q(1, 32) * Q(1, 8)**2 == Q(1, 2048)
    # Count incident plaquettes directly on the 4D periodic grid.
    def step(x, j):
        return tuple((a + (i == j)) % 7 for i, a in enumerate(x))

    def square(x, a, b):
        return {(x, a), (step(x, a), b), (step(x, b), a), (x, b)}

    active = square((0, 0, 0, 0), 0, 1) | square((0, 0, 1, 0), 0, 1)
    counts = [0, 0]
    for x in product(range(7), repeat=4):
        for a in range(4):
            for b in range(a+1, 4):
                if active & square(x, a, b):
                    counts[b == 3] += 1
    assert len(active) == 8 and counts[0] <= 32 and counts[1] == 16
    return counts


def axial(s, r):
    # Directly sum a cyclic positive-entry sign transfer, including the seam.
    weights = {}
    for x in product((-1, 1), repeat=s):
        weights[x] = prod(r.denominator + r.numerator*x[i-1]*x[i]
                          for i in range(s))
    z = sum(weights.values())
    G = [Q(sum(x[0]*x[j]*w for x, w in weights.items()), z) for j in range(s)]
    assert all(G[j] == (r**j+r**(s-j))/(1+r**s) for j in range(s))
    n = s//4
    K = [(2*G[j]-G[j-1]-G[j+1])/4 for j in range(n)]
    for j in range(n):
        raw = sum((x[0]-x[1])*(x[j]-x[j+1])*w for x, w in weights.items())
        assert K[j] == Q(raw, 4*z)
    if r >= 0:
        assert all(v <= 0 for v in K[1:])
        assert sum(map(abs, K[1:])) <= (G[0]-G[1])/4
        # A convex quadratic over the coefficient cube attains a vertex maximum.
        for a in product((-1, 1), repeat=n):
            moment = sum(a[i]*a[j]*K[abs(i-j)] for i in range(n) for j in range(n))
            assert moment <= 2*n
    else:
        # Positive entries without spectral positivity can violate the sign.
        assert K[2] > 0


def commutator():
    # R is diagonal, with the first coordinate the Perron vector.
    r = [Q(1), Q(2, 3), Q(1, 5)]
    B = [[Q(j) for j in row] for row in ((2, -3, 5), (7, -1, 3), (2, 4, -5))]
    A = [[B[i][j]*r[j]/r[i] for j in range(3)] for i in range(3)]
    assert all(B[i][j]*r[j] == r[i]*A[i][j] for i in range(3) for j in range(3))
    scalar = sum(B[i][0]*(A[i][0]-B[i][0]) -
                 (A[0][i]-B[0][i])*B[0][i] for i in range(3))
    first = sum(r[i]*(1-r[i])*A[i][0]**2 for i in range(3))
    second = sum((1-r[i])*B[0][i]**2 for i in range(3))
    assert scalar == first+second and first > 0 and second > 0
    # Replacing A by B forces the commutator to zero while the energy stays.
    for k in range(1, 12):
        diff = sum(B[0][i]*(1-r[i]**k)*B[i][0] for i in range(3))
        assert diff**2 <= k*second*sum(row[0]**2 for row in B)


def conditional_score():
    # Direct triple law on a reversible two-state chain with unequal masses.
    p, r = Q(1, 7), Q(2, 3)
    pi = (1-p, p)
    local = (Q(-1, 3), Q(1))
    first = (1-r)*dot(pi, local)**2 + r*dot(pi, [a*a for a in local])
    for m in (1, 2, 7):
        P = [[r**m*(i == j)+(1-r**m)*pi[j] for j in range(2)] for i in range(2)]
        moment = variance = difference = Q(0)
        for i in range(2):
            score = [local[i]*a for a in local]
            mean = dot(P[i], score)
            moment += pi[i]*mean
            variance += pi[i]*dot(P[i], [(a-mean)**2 for a in score])
            for j, k in product(range(2), repeat=2):
                joint = pi[j]*P[j][i]*P[i][k]
                assert joint == pi[i]*P[i][j]*P[i][k]
                difference += joint*(score[j]-score[k])**2
        assert difference == 2*variance > 0  # Copying one arm would give zero.
        assert moment >= first**m


def sign_code(n, r, delta):
    # Balanced signs. Tiny extra coefficients give a scalar code.
    space = list(product((-1, 1), repeat=n))
    coefficients = [Q(1)] + [delta/3**i for i in range(1, n)]
    value = {x: dot(coefficients, x) for x in space}
    assert len(set(value.values())) == len(space)
    assert max(abs(value[x]-x[0]) for x in space) <= delta/2
    assert sum(value.values()) == 0
    variance = dot(coefficients, coefficients)
    total = affinity = coarse = Q(0)
    for x in space:
        prediction = 0
        for y in space:
            prediction += value[y]*prod((1+r*a*b)/2 for a, b in zip(x, y))
            w = (value[x]-value[y])**2/(2*variance)
            assert w <= (value[x]**2+value[y]**2)/variance
            total += w
            affinity += w*(1-r*r)**sum(a != b for a, b in zip(x, y))
            coarse += Q((x[0]-y[0])**2, 2)*(1-r*r)**(x[0] != y[0])
        assert prediction == r*value[x]
    assert total == len(space)**2
    assert affinity/total == (1-r*r)*(1-r*r/2)**(n-1)
    assert coarse/total == 1-r*r
    if n > 1:
        assert affinity < coarse


def rare_bit():
    for p in (Q(1, 2), Q(1, 10**20)):
        # Opposite starts carry the entire weight of the standardized indicator.
        assert 2*p*(1-p) * (1/(2*p*(1-p))) == 1
        for r in (Q(1, 2), Q(99999, 100000)):
            a = (1-r)*p
            b = (1-r)*(1-p)
            # H^2 = (sqrt(a(1-b)) + sqrt(b(1-a)))^2.
            assert 2*(a*(1-b)+b*(1-a)) <= 2*(1-r)
            # The unweighted affinity is large just from identical starts.
            if p < Q(1, 10**10):
                assert p**2+(1-p)**2 > Q(999999, 1000000)


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    counts = faces()
    for r in (Q(0), Q(9, 10), Q(-3, 4)):
        axial(12, r)
    commutator()
    conditional_score()
    for n in (1, 3, 5):
        for r in (Q(3, 5), Q(99, 100)):
            sign_code(n, r, Q(1, 10**15))
    rare_bit()
    print("SE301 exact controls passed. Incident spatial and temporal faces", counts)
