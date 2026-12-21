"""CC139. Exact finite controls, with no Wilson simulation or asymptotic test."""
from fractions import Fraction as Q
from itertools import product


def block_bounds():
    # Compare the symmetric 2-by-2 envelope to the claimed scalar multiple of I.
    for ell in (Q(1), Q(1, 3), Q(1, 256), Q(1, 10**8)):
        for j in range(17):
            h = ell * j / 256
            x = 4 * h
            # Majorize the exponential tail from degree two by a geometric sum.
            remainder = x*x / (2 * (1 - x/3))
            assert remainder <= 16 * h*h
            assert x + remainder <= 8*h <= ell/2
            a, b, c = 1 + 16*h*h, 8*h, 1 - ell/2
            upper = 1 + (16 + 128/ell)*h*h
            assert upper >= a and upper >= c
            assert (upper-a)*(upper-c) >= b*b
            if j:
                # Paying only the vacuum entry would fail for this envelope.
                assert (a-a)*(a-c) < b*b


def clip(y, delta):
    return max(Q(0), min(Q(1), y/delta-1))


def thresholds():
    for delta in (Q(1, 10**7), Q(1, 10**10)):
        eps = delta / 200
        d = (2-eps)*delta
        assert d - delta > delta/2
        assert clip(d, delta) == 1-eps
        for i, j in product((-1, 0, 1), repeat=2):
            u = d + i * eps*delta/4
            y = u + j * eps*delta/2
            assert delta < y < 2*delta
            assert clip(y, delta) == y/delta - 1
        # A common static bit has the same one-site marginals for all array sizes.
        # Its clipped mean is exactly 1-eps even though its mean differs from d.
        p = 1-eps
        assert p*clip(2*delta, delta) + (1-p)*clip(0, delta) == 1-eps
        assert 2*p*delta != d
        assert d - 4*(delta/16) > delta
        # At z=1/2 the smoothing integral is >= z^(1/16) for xi<=1/4.
        assert Q(1, 2)**35 > d**16


def comparisons():
    for m in (8, 16, 32, 128):
        s = m**12
        assert s // (2*32*m) == m**11 // 64
        for n, k in product((2, 4*m, 16*m), (32, 64, 256)):
            side = n
            while side < k*m:
                side *= 2
            assert k*m <= side < 2*k*m
            # This perturbation has bounded price on the comparison box.
            beta, a = Q(m+1, 3), Q(1, 10**6)
            b = beta * (1-a/m**4)
            assert beta/2 <= b < beta
            assert side**4 * (beta-b)/beta <= (2*k)**4 * a
            # Applying the same perturbation estimate at the actual s^4 fails.
            assert s**4 * (beta-b)/beta == a*m**44
    # Compare the restored shift at 1/8 and a finite uniform time average
    # by direct counting of the two independent smoothing indices.
    m = 32
    q = Q(31, 32)
    z = q**(4*m)
    k = m//8
    actual = sum(q**(2*k+i+j)*(z-z*z)
                 for i, j in product(range(k+1), repeat=2))/(k+1)**2
    smoothing = (1-q**(k+1))/((1-q)*(k+1))
    assert actual == q**(2*k)*z*(1-z)*smoothing**2
    assert (q**(2*k)*z)**16 == z**17
    assert actual < z*(1-z)*smoothing < z*(1-z)


if __name__ == "__main__":
    block_bounds()
    thresholds()
    comparisons()
    print("CC139 rational controls passed")
