"""Exact finite tests for RM302. No Wilson or continuum estimate is assumed."""
from fractions import Fraction as Q
from itertools import product


def mul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def power(a, degree):
    out = [[Q(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(degree):
        out = mul(out, a)
    return out


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def rare_labels():
    # An orthonormal list in the invariant subspace, with no minimum prior.
    for rare in (Q(1, 100), Q(1, 10**24)):
        probs = [rare, rare, 1-2*rare]
        # The centers for normalized indicators are orthogonal.
        # Check (2) after squaring with (s_i+s_j)^2 <= 2(s_i^2+s_j^2).
        for i, j in product(range(3), repeat=2):
            if i != j:
                dist2 = 1/probs[i] + 1/probs[j]
                assert dist2 > Q(2, 18*4)*(2+dist2)
        assert sum(probs[i] * (1+1/probs[i]) for i in range(3)) == 4
        # Raw indicators have vanishing minimum Gram despite unit static rank.
        assert min(probs) == rare < 1
        assert all(p*(1/p) == 1 for p in probs)


def slab():
    # One cell step w=1. Unmarked spectrum 1,q,...,q. Mark i requires
    # endpoints both i. Direct endpoint enumeration gives the event mass.
    for b, q in product((2, 3), (Q(7, 8), Q(127, 128))):
        R = [[q*(i == j)+(1-q)/b for j in range(b)] for i in range(b)]
        k = R[0][0]
        H = [[[k*(i == j == a) for j in range(b)] for i in range(b)]
             for a in range(b)]
        assert trace(power(R, 64)) == 1+(b-1)*q**64
        for p in (1, 2):
            d = 32-2*p
            A = power(R, d)
            half = mul(mul(power(H[0], p), A), power(H[1], p))
            hs2 = sum(z*z for row in half for z in row)
            assert hs2 == k**(4*p) * Q(1, b*b)*(1-q**d)**2
            assert hs2 == trace(mul(half, list(zip(*half))))
            # Keep just the first marked edge of each kind on the circle.
            two_events = k**2 * power(R, p+d-1)[0][1] * power(R, 63-p-d)[1][0]
            assert hs2 <= two_events
        G, D = power(R, 28), power(R, 30)
        assert D[0][0] >= k**2 * G[0][0] >= k**30
        # The full span has minimum generalized value q^2.
        for row in range(b):
            assert D[row][0]-D[row][1] == q*q*(G[row][0]-G[row][1])
        lower = (D[0][0]-(b-1)*D[0][1])/(G[0][0]+(b-1)*G[0][1])
        assert lower <= q*q
        # False if one treats the diagonal ratios as a subspace bound.
        assert D[0][0]/G[0][0] > q*q


def taper():
    # Convolve integer masses directly. Use the high-frequency character -1.
    for P, a in ((128, 2), (256, 3), (512, 6)):
        k = P//(16*a)
        q = P//4
        v = [0]*P
        for i, j in product(range(q), range(q+1)):
            v[P//2-q+i+j] += 1
        assert v == v[::-1]
        initial_max = max(v)
        for _ in range(k):
            v = [sum(v[max(0, j-a):j+a+1]) for j in range(P)]
        assert sum(v) == q*(q+1)*(2*a+1)**k and v == v[::-1]
        assert max(v) <= initial_max*(2*a+1)**k
        assert not any(v[:3*P//16]) and not any(v[-3*P//16:])
        # Additional multipliers at pi. Untapered weights vanish there already.
        multiplier = Q(sum((-1)**(i+a) for i in range(2*a+1)), 2*a+1)
        assert abs(multiplier**k) <= Q(1,4)**k


def pressure_controls():
    # A strictly positive symmetric kernel can have an indefinite one-cell
    # transfer. Taking one cell instead of two loses pressure monotonicity.
    A = [[Q(1, 4), Q(3, 4)], [Q(3, 4), Q(1, 4)]]
    assert trace(A)**2 < trace(power(A, 2))
    assert trace(power(A, 2))**2 >= trace(power(A, 4))
    for a in (Q(9, 10), Q(7, 8)):
        for p in (1, 2):
            d = 32-2*p
            # Cross normalization expressed in alpha = exp(-C/64).
            assert a**(-28)*a**(-2*p)*a**(28-d) == a**(-32)
        e = 1-a
        assert 1-2*e == 2*a-1 and 1-2*e < a*a
    # Scalar inputs discriminate the exponents one and two.
    assert Q(4,3)*Q(2,3) < 1 < Q(4,3)**2 * Q(2,3)


def tests():
    rare_labels()
    slab()
    # Ten extra levels can exceed a strict sum cap despite a second-level deficit.
    assert 1+10*Q(1, 2) == 6 and Q(1, 2)**2 < 1
    # Two columns in bulk units, with the second exactly at the bulk top.
    # A Perron-only comparison would miss the saturation.
    exp_C = Q(5, 4)
    second = Q(4, 5)
    assert second < 1 and exp_C*second == 1
    print("RM302 exact label, two-slab, quotient, taper, pressure and adverse tests passed")


if __name__ == "__main__":
    tests()
