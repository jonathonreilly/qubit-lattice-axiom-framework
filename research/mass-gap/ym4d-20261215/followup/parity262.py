"""Exact JP262 thresholds, Fourier control and finite geometry. No Wilson data."""
from fractions import Fraction as Q
from itertools import product


def parity_bounds():
    x, e, a = Q(13, 20), Q(649, 1000), Q(387, 1000)
    eta = x**8
    assert (1+x*x)/(1+x)**2 == Q(569, 1089)
    assert e**8 + 7*a**8/128 < eta < Q(1, 31)
    assert a**8/128 < Q(1, 250000)
    assert 3*Q(1, 250000) < Q(1, 10000)
    caps = (Q(19, 100), Q(13, 50), Q(13, 40))
    for i, (q, lower) in enumerate(zip(caps, (5227, 5240, 5318)), 1):
        n = 2**(i-1)
        eps = Q(1, 10000) if i > 1 else Q(0)
        delta = (2*n-1)*eps
        b = 1-(2-Q(1, n))*q
        assert 0 < b-delta < b+delta+Q(1, 100000)
        ai = (q/n+eps)/(b-delta)
        assert ai*(1+e) < a
        weighted = sum(Q(1, 2**v.bit_count()) for v in range(1, 2*n))
        assert weighted == Q(3, 2)**i-1
        gross = ((1-2*q)/((1+eta)*(b+delta)))**2
        floor = gross-weighted*ai**2
        target = (1+e*e)/(1+e)**2
        assert floor > Q(lower, 10000) > target > Q(1, 2)
        # Allowing a single weight per label loses this certificate.
        assert gross-(2*n-1)*ai**2 < target
        for v, w in product(range(1, 2*n), repeat=2):
            # A path via the union avoids label zero at the same length.
            distance = ((v | w) ^ v).bit_count() + ((v | w) ^ w).bit_count()
            assert distance == (v ^ w).bit_count() <= i
    assert 2*Q(1, 4)*Q(3, 4) > caps[-1]
    assert Q(1, 2) < Q(569, 1089)
    # One odd vector in a swapped reset pair need not have a partner.
    odd = Q(1, 3)
    assert odd**2 > odd**2/2


def check_fourier():
    for dim in (1, 2):
        n = 2**dim
        masses = [3*w*w+5*w+7 for w in range(2*n)]

        def sign(s, w):
            return (-1)**((s & w).bit_count())

        traces = [sum(sign(s, w)*(masses[w]-masses[w+n])
                      for w in range(n)) for s in range(n)]
        inverse = [sum(sign(s, w)*traces[s] for s in range(n))
                   for w in range(n)]
        assert inverse == [n*(masses[w]-masses[w+n]) for w in range(n)]
        assert any(x != traces[0] for x in inverse[1:])


def spin_shifted(nx, ny, duration):
    # Isotropic three-dimensional Ising, matching weight four per bond.
    # A short periodic direction keeps every directed positive-axis bond.
    width = nx*ny
    states = range(1 << width)
    mask = (1 << width)-1

    def rot(x, s):
        return ((x << s) & mask) | (x >> (width-s))

    def col(x, s):
        keep = sum(((1 << (nx-s))-1) << (j*nx) for j in range(ny))
        return ((x & keep) << s) | ((x & (mask ^ keep)) >> (nx-s))

    def agree(x, y):
        return width - (x ^ y).bit_count()

    space = [agree(x, col(x, 1))+agree(x, rot(x, nx)) for x in states]
    out = []
    for spectator in (False, True):
        shifted = [rot(col(x, nx//2), width//2 if spectator else 0)
                   for x in states]
        if duration == 1:
            out.append(sum(4**(space[x]+agree(x, shifted[x])) for x in states))
        else:
            assert duration == 2
            out.append(sum(4**(space[x]+space[y]+agree(x, y)
                               +agree(y, shifted[x]))
                           for x in states for y in states))
    return out


if __name__ == "__main__":
    parity_bounds()
    check_fourier()
    # t=1, M=2 in a spin control only. Both shifts have the same cover.
    left = spin_shifted(4, 4, 1)
    right = spin_shifted(2, 4, 2)
    assert left == right and left[1] != right[0]
    print("JP262 bounds, joint Fourier inversion and spectator shifts passed")


"""Exact directional reset-bit controls for JP262."""
from fractions import Fraction as Q


def reset_control():
    caps = (Q(19, 100), Q(13, 50), Q(13, 40))
    for first, c in enumerate((Q(1, 10), Q(1, 50), Q(1, 250)), 1):
        assert 1-2*c > Q(569, 1089)
        for i in range(1, first):
            assert 8**i*c/2 < caps[i-1]
        assert (1-1/(1+8**first*c))/2 > caps[first-1]
    # Eight sites permuted by the three commuting flips of a binary cube.
    z = Q(1, 5)
    amplitudes = []
    for shift in range(8):
        # Diagonal occupations are indexed by subsets of the eight sites.
        amplitudes.append(sum(z**mask.bit_count() for mask in range(256)
                              if all((mask >> j) & 1 == (mask >> (j ^ shift)) & 1
                                     for j in range(8))))
    assert amplitudes[0] == (1+z)**8
    assert amplitudes[1:] == [(1+z*z)**4]*7
    assert amplitudes[0] > amplitudes[1]
    sectors = [sum((-1)**((s & v).bit_count())*amplitudes[s]
                   for s in range(8))/8 for v in range(8)]
    assert sectors[0] > sectors[1] > 0
    assert len(set(sectors[1:])) == 1


if __name__ == "__main__":
    reset_control()
    print("JP262 directional reset controls passed")


def orbit_checks():
    # Positive definite convolution on the group of three half shifts.
    a = [24, 2, 3, 2, 1, 3, 2, 1]
    den = sum(t*t for t in a)
    for v in range(8):
        sign = [(-1)**((v & s).bit_count()) for s in range(8)]
        target = Q(sum(sign[s]*a[g]*a[g ^ s]
                       for s in range(8) for g in range(8)), 8*den)
        got = sum(Q(a[g]**2 * sum(sign[s]*a[g ^ s] for s in range(8))**2,
                    den*8*sum(a[g ^ s]**2 for s in range(8))) for g in range(8))
        assert target == got
    assert (Q(22, 7*16))**2 + (Q(22, 7*8))**6 < Q(1, 20)
    assert (1-7*Q(1, 20))/8 > Q(8115, 100000)
    assert 4*(Q(8115,100000)+Q(1,10000)) == Q(13,40)
    assert 2*(Q(1299,10000)+Q(1,10000)) == Q(13,50)


if __name__ == "__main__":
    orbit_checks()
    print("JP262 orbit score and scalar rejection passed")


def flat_labels():
    # Complete character inversion, including all simultaneous signs.
    for signs in product((-1, 1), repeat=7):
        epsilon = Q(1, 100)
        shifts = [Q(1)] + [epsilon*s for s in signs]
        probs = [sum((-1)**((s & v).bit_count())*a
                     for s, a in enumerate(shifts))/8 for v in range(8)]
        assert sum(probs) == 1
        assert max(abs(p-Q(1, 8)) for p in probs) <= 7*epsilon/8
        assert probs[7] > Q(8115, 100000)
    assert probs[7] == (1-epsilon)/8


if __name__ == "__main__":
    flat_labels()
    print("JP262 all simultaneous parity errors passed")
