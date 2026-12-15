"""Finite rational controls for slab.md. No Yang–Mills bound is inferred."""
from fractions import Fraction as Q
from itertools import product


def check_transfer():
    # Kernel (I + every-entry-1/3)/2, order-three spatial translation.
    # Compare direct path summation against the constant and doublet spectrum.
    period = 8
    mark = [1, -1, 0]
    total = 0
    sums = {(s, a): 0 for s in (1, 2, 3, 4) for a in (0, 1, -1)}
    unit_sums = {s: 0 for s in (1, 2, 3, 4)}
    for path in product(range(3), repeat=period):
        # Each equal step has numerator 4 over 6, others numerator 1.
        weight = 4 ** sum(x == y for x, y in zip(path, path[1:] + path[:1]))
        total += weight
        for s in unit_sums:
            unit_sums[s] += weight * mark[path[0]] * mark[(path[s] + 1) % 3]
        for s, a in sums:
            sums[s, a] += weight * mark[path[0]] * mark[(path[s] + a*s) % 3]
    r = Q(1, 2)
    z = 1 + 2 * r**period
    assert total == z * 6**period
    unit_loss = {}
    for s in (1, 2, 3, 4):
        shifted = Q(sums[s, 1] + sums[s, -1], 2 * total)
        unshifted = Q(sums[s, 0], total)
        # (1-r^s)J/3 + r^s I, with J all ones. The circular
        # product of kernels contains a doublet–doublet term too.
        expected = 2 * (r**s + r**(period-s) + r**period) / (3*z)
        assert unshifted == expected
        unit_loss[s] = unshifted - Q(unit_sums[s], total)
        assert unit_loss[s] == Q(3, 2)*expected
        if s == 3:
            assert shifted == unshifted  # shift by t wrapped around
            assert unit_loss[s] > 0
            continue
        assert shifted == -expected/2
        loss = unshifted - shifted
        assert loss == Q(3, 2)*expected > 0
        assert loss != (r**s + r**(period-s))/z  # dropped doublet term
        assert unshifted + shifted != loss  # wrong sign
    for s in (2, 3):
        assert unit_loss[s]**2 <= unit_loss[s-1]*unit_loss[s+1]


def check_thresholds():
    g, power = 33, 274
    assert Q(g, 8) - 4 == Q(1, 8)
    assert Q(power, 2) - 4*g - 4 == 1
    assert Q(32, 8) - 4 == 0  # no strict saving at the resolution boundary
    assert Q(272, 2) - 4*g - 4 == 0
    assert 8 + 10*Q(1, 50) == Q(41, 5)
    assert 8 + 8*Q(1, 40) == Q(41, 5) < 8 + Q(1, 4)
    assert Q(1, 2)**10 == Q(1, 1024)
    assert Q(50, 8) - 5 > 0  # array error
    assert Q(412, 2) - 4*50 - 5 == 1  # shifted ratio floor
    assert Q(420, 2) - 4*50 - 5 == 5  # shifted ratio locality error
    for n in range(4, 100):
        strict = Q(1, 256) * Q(n-1, n)**2
        assert Q(1, 512) < strict < Q(1, 256)
        assert n*n*256*strict == (n-1)**2


if __name__ == "__main__":
    check_transfer()
    check_thresholds()
    print("Exact transfer, shift and exponent controls passed")
