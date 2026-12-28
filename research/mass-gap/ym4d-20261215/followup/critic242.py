"""CC242. Exact finite controls only. Run with Python 3."""
from fractions import Fraction as Q
from itertools import product


def scalar():
    one = Q(1)
    for m in (2, 7, 31):
        M = 4*m
        b, a = one/M**7, one/M**8
        Z = 1+b*b+2*a*b
        p = (b*b+a*b)/Z
        q, r = a*b/(Z*p), a*b/(Z*(1-p))
        assert q == one/(M+1) and r == one/(M**15+1)
        lam = 1-q-r
        W = 1-lam**2
        assert 0 < W < one/m and p*q == (1-p)*r
        # Direct signed/absolute predictions, apart from the common scale.
        for x, y in product((p/2, p, Q(1, 100), Q(1, 4), Q(7, 8)), repeat=2):
            A = (1-x)*p+x*(1-p)
            B = (1-y)*p+y*(1-p)
            num = B*(x-p)+A*(y-p)
            den = A+B
            assert num/den + p == (B*x+A*y)/(A+B)
            direct = ((B+(1-2*p)*(y-p))*den-num*(1-2*p))/den**2
            assert direct == 2*B**2/den**2
            assert direct**2*x <= 8*(y+p)
            if x != y:
                assert direct != B/den  # Freezing the harmonic weights fails.
    theta = Q(999, 1000)
    for lo, hi, tau_max, separation in [
        (20, 21, Q(1, 4), 4),
        (32, 33, Q(3, 16), 7),
    ]:
        rare = 14 + theta*8*Q(lo, 100)**2/tau_max
        common = theta*8*(1-Q(hi, 100))**2/tau_max
        mixed = 7 + theta*(8+32*Q(separation, 100)**2)
        assert min(rare, common, mixed) > Q(1504, 100)
        assert 7+theta*8 < 15  # Omitting mixed-pair displacement loses.
    t = Q(1, 9)
    x = (1+7*t)/16
    assert x == t and -7+8*(1-2*x)/(1-t) == 0
    assert -7+8*(1-2*x)/t == 49
    assert 32*(Q(1, 4)-Q(21, 100))**2 == Q(32, 625)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def imul(q):
    w, x, y, z = q
    return (-x, w, -z, y)


def gauge():
    # One directed square and a nonconstant test spin on each vertex.
    # Multiplication by a unit real+i quaternion is c I + u imul.
    c, u = Q(399, 401), Q(40, 401)
    assert c*c+u*u == 1
    spins = [(Q(1), 0, 0, 0), (Q(3, 5), Q(4, 5), 0, 0),
             (0, Q(3, 5), Q(4, 5), 0), (0, 0, Q(5, 13), Q(12, 13))]
    mean = tuple(sum(v)/4 for v in zip(*spins))
    assert all(dot(a, a) == 1 for a in spins)

    def compare(pairs):
        original = const = gradient = linear = shifted = 0
        for x, y in pairs:
            a, b = spins[x], spins[y]
            rot = tuple(c*i+u*j for i, j in zip(b, imul(b)))
            diff = sub(a, b)
            original += dot(sub(a, rot), sub(a, rot))/2
            const += 1-c
            gradient += c*dot(diff, diff)/2
            linear += u*dot(diff, imul(b))
            shifted += u*dot(diff, imul(sub(b, mean)))
        assert original == const+gradient-linear
        return linear == shifted

    cycle = [(0, 1), (1, 2), (2, 3), (3, 0)]
    assert compare(cycle)
    assert not compare(cycle[:-1])  # Nonzero divergence breaks cancellation.
    assert 1+2*(c*c-u*u) == 3-4*u*u


def regularized():
    # Add a third state at zero. All three kernel values are exact.
    M = 8
    a, b, c = (Q(1, M**power) for power in (8, 7, 2))
    k = ((1, a, c), (a, 1, c), (c, c, 1))
    lam = 1 - a/(a+b) - a*b/(1+a*b)
    errors = []
    for eps in (Q(1, M**24), Q(1, M**48), 0):
        rho = (1, b, eps)
        F = [dot(row, rho) for row in k]
        Z = dot(F, rho)
        hs = sum(rho[i]*rho[j]*k[i][j]**2/(F[i]*F[j])
                 for i, j in product(range(3), repeat=2))
        # Test the centered minus indicator in stationary measure.
        p = b*F[1]/Z
        ray = (b*b/Z - p*p)/(p*(1-p))
        assert ray*ray <= hs-1
        errors.append(abs(hs-1-lam*lam)+abs(ray-lam))
        if eps:
            assert ray*ray < hs-1
    assert errors[0] > errors[1] > errors[2] == 0


def nested_windows():
    l_exp, d_exp = Q(21, 100), Q(1, 100)
    assert 1+2*d_exp == Q(51, 50)
    assert d_exp-Q(5, 2)*l_exp == -Q(103, 200)
    assert d_exp-l_exp/2 < 0 and 3*l_exp < 1
    assert 2*(l_exp+d_exp) == Q(11, 25) < Q(9, 20)
    assert 2*(l_exp+2*d_exp) > Q(9, 20)  # Larger orbit loses this saving.
    for ell in (3, 4, 13, 1000):
        alpha = Q(1, ell)
        theta = 1-alpha**2/4
        rare = 2+4*theta*alpha**2/9
        common = 4*theta*(1-alpha/2)**2
        mixed = 1+theta*(1+alpha**2)
        assert min(rare, common, mixed) > 2
        assert mixed-2 == alpha**2*(3-alpha**2)/4
        assert 1+Q(1, 2)*(1+alpha**2) < 2  # Fixed half-tilt fails.


if __name__ == "__main__":
    scalar()
    gauge()
    regularized()
    nested_windows()
    print("CC242 exact finite controls passed")
