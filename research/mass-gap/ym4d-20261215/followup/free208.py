"""FS208. Exhaust a small affine sign law, including all prefix sets."""
from collections import defaultdict
from fractions import Fraction
from itertools import product


def bit(x, i):
    return (x >> i) & 1


def weight(x):
    gaps = (1, 3, 2, 6, 4, 5)
    return Fraction(1, 2 ** sum(c * bit(x, i) for i, c in enumerate(gaps)))


def constraints(x):
    return tuple(bit(x, i) ^ bit(x, i + 1) for i in (0, 2, 4))


def compare():
    trials = blocked = suppressed = 0
    weights = list(map(weight, range(64)))
    for syndrome in product(range(2), repeat=3):
        free = [x for x in range(64) if constraints(x) == syndrome]
        for sector in (0, 1):
            true = [x for x in free if bit(x, 2) ^ bit(x, 4) == sector]
            for pins in range(64):
                joint = {}
                for x in true:
                    candidates = [y for y in free if (x ^ y) & pins == 0]
                    den = sum(weights[y] for y in candidates)
                    for y in candidates:
                        joint[x, y] = weights[x] * weights[y] / den
                    for component in (3, 12, 48):
                        event = [y for y in candidates if (x ^ y) & component]
                        if not event:
                            continue
                        ratio = weights[event[0]] / weights[event[0] ^ component]
                        suppressed += ratio < 1
                        for y in event:
                            assert y ^ component in candidates
                            assert weights[y] == ratio * weights[y ^ component]
                            blocked += (y ^ component) not in true and y in true
                        assert sum(weights[y] for y in event) <= den * min(1, ratio)

                # Only the first pair has a relative primitive in this model.
                # Track exterior and prefix together with the transformed draw.
                left, right = defaultdict(Fraction), defaultdict(Fraction)
                for (x, y), val in joint.items():
                    change = (x ^ y) & 3
                    xt, yt = x ^ change, y ^ change
                    assert joint[xt, yt] == val
                    assert (xt ^ yt) & 3 == change
                    assert (x ^ yt) & 3 == 0
                    left[x & pins, x >> 4, y] += val
                    right[x & pins, x >> 4, yt] += val
                    trials += 1
                assert left == right
    assert blocked and suppressed
    print(f"Joint atoms checked {trials}, forbidden single-sector flips {blocked}, "
          f"strict tilt bounds {suppressed}")


if __name__ == "__main__":
    compare()
