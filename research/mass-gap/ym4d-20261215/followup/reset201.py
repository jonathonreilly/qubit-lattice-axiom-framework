"""Small period-two row analogue of the reset and its two-copy input bins."""
from collections import defaultdict
from math import exp, floor, isclose


def check_row():
    # Six sites, random period-two sign multiplication, plus full refresh.
    n = 6
    size = 2**n
    subgroup = {0, 0b010101, 0b101010, 0b111111}
    D = len(subgroup)
    B = size // D
    rate = 0.5
    eps = 0.01
    u = 19.0
    s = 0.75

    def entry(t, i, j):
        p = exp(-rate*t)
        q = exp(-eps*t)
        return q*(p*(i == j) + (1-p)*((i ^ j) in subgroup)/D) + (1-q)/size

    def heat(t):
        return 1 + (B-1)*exp(-eps*t) + (size-B)*exp(-(eps+rate)*t)

    def char(mask, state):
        return (-1)**((mask & state).bit_count() % 2)

    def energy(mask):
        has_charge = any(char(mask, g) == -1 for g in subgroup)
        return eps*(mask != 0) + rate*has_charge

    def close(a, b):
        assert isclose(a, b, rel_tol=2e-11, abs_tol=1e-11), (a, b)

    close(sum(entry(u, i, i) for i in range(size)), heat(u))
    close(sum(entry(s, 0, j) for j in range(size)), 1)
    assert min(entry(s, 0, j) for j in range(size)) > 0
    for mask in range(size):
        close(sum(entry(s, 0, j)*char(mask, j) for j in range(size)),
              exp(-s*energy(mask)))

    def bridge(a, b):
        return sum(entry(u-s, i, j)*entry(s, j, i)*char(a, i)*char(b, j)
                   for i in range(size) for j in range(size))/heat(u)

    for mark in [1, 2, 3, 5]:
        val = sum(exp(-(u-s)*energy(mask)-s*energy(mask ^ mark))
                  for mask in range(size))/heat(u)
        close(bridge(mark, mark), val)
    close(bridge(1, 2), 0)
    close(bridge(1, 1), bridge(3, 3))  # Two residues, one clock.
    assert bridge(5, 5) > bridge(3, 3)  # Repeated residue in this small box.
    assert abs(bridge(3, 3)-bridge(1, 1)**2) > 0.1

    for origin in (0, eps/2):
        bins = defaultdict(float)
        # One-site multiplier translates the character by XOR with one.
        for mask in range(size):
            d = energy(mask)
            f = energy(mask ^ 1)
            if abs(f-d-rate) <= 2*eps:
                bins[floor((d-origin)/0.1)] += exp(-u*d)/heat(u)
        p0 = 1/heat(u)
        pa = (B-1)*exp(-u*eps)/heat(u)
        close(sum(bins.values()), p0+pa)
        close(sum(x*x for x in bins.values()),
              (p0+pa)**2 if origin == 0 else p0*p0+pa*pa)
        assert sum(x*x for x in bins.values()) >= pa*pa - 1e-12


def check_late_wait():
    # A long finite truncation only. The proof takes the layer limit first.
    def norm2(t):
        return sum(4.0**(-j)*exp(-2*t/j) for j in range(1, 251))
    ratios = [(norm2(t+1)/norm2(t))**0.5 for t in (0, 10, 100, 1000, 10000)]
    assert all(a < b for a, b in zip(ratios, ratios[1:]))
    assert ratios[-1] > 0.99


if __name__ == '__main__':
    check_row()
    check_late_wait()
    print("Reset and input-bin checks passed")
