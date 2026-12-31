"""TM317. Exact finite checks. No sampling and no interacting gap input."""

from fractions import Fraction as F


def strip_kernel():
    # X = tanh(x), Y = tan(y). Return tanh(x+iy) in rational coordinates.
    def tanh_pair(X, Y):
        den = 1 + (X * Y) ** 2
        return X * (1 + Y**2) / den, Y * (1 - X**2) / den

    def cos_double(t):
        return (1 - t**2) / (1 + t**2)

    def norm2(point):
        return sum(x * x for x in point)

    for X, Y, U, V in [(F(1, 3), F(-1, 10), F(3, 5), F(1, 3)),
                       (F(9, 10), F(1, 20), F(-1, 7), F(-3, 4)),
                       (F(999, 1000), F(0), F(7, 8), F(1, 5))]:
        w, a = tanh_pair(X, Y), tanh_pair(U, V)
        diff = norm2((w[0] - a[0], w[1] - a[1]))
        exp2g = 1 + (1 - norm2(w)) * (1 - norm2(a)) / diff
        T, B = (X - U) / (1 - X * U), (Y - V) / (1 + Y * V)
        ch = (1 + T**2) / (1 - T**2)
        num = 2 * cos_double(Y) * cos_double(V)
        assert exp2g == 1 + num / (ch - cos_double(B))
        assert exp2g != 1 + num / (ch + cos_double(B))


def comparison():
    for n in (16, 32, 80):
        for a in (F(1, 4), F(1, 2), F(31, 32)):
            r = a / 8
            low = (a - r) / (1 - r * a)
            assert low >= a**2
            for w in (low, a, (a + r) / (1 + r * a)):
                ratio = n * w ** (n - 1) * (1 - w**2) / (1 - w**(2*n))
                # With the extra power, 2*r**(theta-1) = a**(2*n).
                assert a**(2*n) <= w**(n-1) <= ratio <= 1
                # With only the nearest center's first power, the majorant fails.
                assert 2 > ratio


def split_cluster():
    # The two quadratics have disjoint, nonreal conjugate unit roots.
    linear = [2 * (1 - j) for j in (F(1, 2), F(1, 3))]
    assert len(set(linear)) == 2 and all(a*a < 4 for a in linear)
    # Rouché at a finite physical box. Use e < 3 and a coarse dyadic bound.
    m = b = 2**20
    n, t = 4 * b, F(m-1, m)
    q = t
    D = n * (1 - q) / (1 + q)
    assert (1 + q) / (1 - q) > 3**12 and D > 1
    # r=2**(-2*n), epsilon=r**2, radius r/16 in the w plane.
    r_upper = F(1, m**2)
    assert 2*n >= 2*20
    assert r_upper**2 < 3 * (1 - t**4)
    assert F(1, 2) + r_upper / 16 < F(3, 5)
    assert 4 * (1 - F(3, 5)**4) * (1-r_upper/16) / 16 > r_upper
    assert 1 - F(3, 5) / 2 > F(1, 4)  # inclusion in d < r/4
    # For X=1-d(q,w)^2, X/2 <= G_q(w) <= X/[2(1-X)].
    h = r_upper / 16
    low = (1-q*q) * (1-(F(1, 2)+h)**2) / (1+q*q/4+3*h)
    high = (1-q*q) * (1-(F(1, 2)-h)**2) / (1+q*q/4-3*h)
    assert 0 < low < high < 1
    G_lo, G_hi = low/2, high/(2*(1-high))
    assert 8*b*G_lo/D > F(239, 100)
    assert 8*b*G_hi/D < F(241, 100)
    theta = 2 + F(1, 2*n)
    assert 2*theta*G_hi/D < F(1, 10**5)


def leading_product():
    # Independent plaquette modes form a control, without Wilson interactions.
    # xi=(w/4)**n. Per unit spatial volume the log is
    # g=3*log(1+xi^2)-6*log(1+xi), leading term -6*xi.
    n, side = 16, 2**128
    for k in (6, 9, 12, 15):
        r = F(1, 2**k)
        xi = (r / 4)**n
        # On |w|=r or smaller both ordinary traces are nonzero.
        assert xi < 1
        error = 3*xi**2/(1-xi**2) + 6*xi**2/(1-xi)
        assert error < 6*xi/4
        target_scale = side**3 * 6 * xi
        # [M/3,2M/3] contains an odd multiple of pi since its length > 2*pi.
        assert target_scale/3 > 8
        # Rouché gives marks. None of these roots can lie inside r/2.
        assert 2*target_scale/3 + side**3 * error < target_scale
        assert side**3*(6*xi/2**n + error) < target_scale/3
        assert 6*xi + error < 3  # the unit-volume comparison misses all marks
    # A cover center in the admissible range cannot account for both shells.
    assert F(2, 8) < F(1, 3)


def physical():
    # NC316 at the endpoint. This uses exact powers, no spectral fitting.
    m, b = 256, 512
    v = F(m-1, m+1)
    gapped, slow = v**4, v**4 * (5 - 4*v)
    assert 0 < gapped < slow < 1
    for ratio, passes in ((gapped, True), (slow, False)):
        y = ratio**b
        p = (1 + y*y) / (1+y)**2
        assert (p >= F(79, 100)) == passes
        # Rare centered indicator has the same exact return factor.
        rare = F(1, 10**60)
        u, v0 = 1-rare, -rare
        assert rare*u + (1-rare)*v0 == 0
        assert rare*u*u + (1-rare)*v0*v0 == rare*(1-rare)
        assert (rare + (1-rare)*ratio)*u + (1-rare)*(1-ratio)*v0 == ratio*u
        assert rare*(1-ratio)*u + (1-rare + rare*ratio)*v0 == ratio*v0


if __name__ == "__main__":
    strip_kernel()
    comparison()
    split_cluster()
    leading_product()
    physical()
    print("TM317 rational controls passed")
