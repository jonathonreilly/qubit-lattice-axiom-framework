"""PC47 algebra controls, exact finite sums. Run with python3 rpcritic47.py.

The short step is four on a two-state circle with d=2. This tests the time
argument (which only needs h>d), not the Wilson diagonal derivative estimate.
The cyclic occupancy control sums a grid both by tuples and by rooted gaps.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, prod


def matrix_product(a, b):
    return (a[0]*b[0] + a[1]*b[2], a[0]*b[1] + a[1]*b[3],
            a[2]*b[0] + a[3]*b[2], a[2]*b[1] + a[3]*b[3])


def scaled(a, c):
    return tuple(x*c for x in a)


def transpose(a):
    return a[0], a[2], a[1], a[3]


def trace(*matrices):
    a = (1, 0, 0, 1)
    for b in matrices:
        a = matrix_product(a, b)
    return a[0]+a[3]


def norm_below(a, c):
    # All principal minors of c^2 I - a^*a.
    u, v, w, z = matrix_product(transpose(a), a)
    return c*c >= max(u, z) and (c*c-u)*(c*c-z) >= v*w


def weighted_paths(n, stay):
    for x in product(range(2), repeat=n+1):
        yield x, stay**sum(i == j for i, j in zip(x, x[1:]))


def even(x, i):
    # Four times the even part of the mark (x_i+x_{i+1})/2.
    return x[i]+2*x[i+1]+x[i+2]


def odd(x, i):
    return x[i]-x[i+2]


def clip(s):
    # Current in units of the clipping height 1/4.
    return max(-1, min(1, s))


def joint_is_iid(joint):
    sx, sy = Counter(), Counter()
    total = sum(joint.values())
    for (i, j), w in joint.items():
        sx[i] += w
        sy[j] += w
    return sx == sy and all(joint[i, j]*total == sx[i]*sy[j] for i in sx for j in sy)


def circle(stay):
    # Positive transfer P/(stay+1), period 28. The non-vacuum ratio
    # is (stay-1)/(stay+1). Include the rank-one case.
    p = (stay, 1, 1, stay)
    powers = [(1, 0, 0, 1)]
    for _ in range(28):
        powers.append(matrix_product(powers[-1], p))
    z28 = trace(powers[28])
    z14 = trace(powers[14])
    row = stay + 1
    assert z28 == row**28+(stay-1)**28

    # Path enumeration of all three adjacent increments with the unused
    # arc integrated by the two-state transition count.
    hist = [Counter(), Counter()]
    joints = {(cut, first, other): Counter()
              for cut, first, other in product([3, 7], range(2), range(2))}
    raw = [Counter(), Counter()]
    clipped = 0
    for x, w in weighted_paths(14, stay):
        e = [even(x, i) for i in (0, 4, 8, 12)]
        dif = [a-b for a, b in zip(e, e[1:])]
        j = [clip(t) for t in dif]
        weight = w*powers[14][2*x[-1]+x[0]]
        hist[0][j[0]+j[2]] += weight
        hist[1][j[1]] += weight
        clipped += weight*(dif != j)
        pair_even = (dif[0], -dif[2])
        pair_odd = (odd(x, 0), -odd(x, 4))
        for idx, (cut, pair) in enumerate(((7, pair_even), (3, pair_odd))):
            raw[idx][pair] += weight
            for other in range(2):
                weight_cut = (w*powers[cut][2*x[-1]+other]
                              * powers[14-cut][2*other+x[0]])
                joints[cut, x[cut], other][pair] += weight_cut
    assert all(sum(t.values()) == z28 for t in hist)
    assert 0 < clipped < z28
    assert all(joint_is_iid(t) for t in joints.values())
    missed_cut = 0
    for cut, first in product([3, 7], range(2)):
        partial = joints[cut, first, 0]+joints[cut, first, 1]
        missed_cut += not joint_is_iid(partial)
    if stay > 1:
        assert missed_cut > 0
    for dist in raw:
        for exponent in [2, 4, 8, 16, 32]:
            a = sum(w*(2*x)**exponent for (x, y), w in dist.items())
            b = sum(w*(3*(x+y))**exponent for (x, y), w in dist.items())
            assert 0 < a <= b

    # Assemble one slab by its endpoints, independently of the three-step
    # path contractions above. No shared-link resampling.
    slots = [Counter() for _ in range(4)]
    for x, w in weighted_paths(6, stay):
        slots[2*x[0]+x[-1]][clip(even(x, 0)-even(x, 4))] += w
    assert tuple(sum(t.values()) for t in slots) == powers[6]
    a = tuple(sum(w*j for j, w in t.items()) for t in slots)
    assert transpose(a) == scaled(a, -1) and any(a)

    def tilted(q, remove_sign=False):
        return tuple(sum(w*q**(abs(j) if remove_sign else j) for j, w in t.items())
                     for t in slots)

    wrong_gap = 0
    for q in [F(3, 2), F(9, 8), F(65, 64)]:
        # Here |lambda|u = log(q) <= q-1. The proof gives
        # 1+t^2+exp(t)t^2/2 <= 1+2(q-1)^2.
        norm_cap = 1+2*(q-1)**2
        for direction in [q, 1/q]:
            t = tilted(direction)
            assert transpose(t) == tilted(1/direction)
            assert norm_below(scaled(t, F(1, row**6)), norm_cap)
            from_trace = (trace(t, powers[2], t, powers[14]), trace(t, powers[22]))
            for i in [0, 1]:
                from_path = sum(w*direction**j for j, w in hist[i].items())
                assert from_path == from_trace[i]
                assert from_path <= z14*row**14*norm_cap**(2-i)
            # Change the intervening gap, keeping the same total period.
            wrong_gap += trace(t, powers[3], t, powers[13]) != from_trace[0]
    if stay > 1:
        assert wrong_gap > 0
    broken = tilted(F(65, 64), True)
    assert not norm_below(scaled(broken, F(1, row**6)), 1+2*F(1, 64)**2)
    print("stay", stay, "both cuts iid", len(joints), "single cut failures", missed_cut,
          "tilted path/trace pairs", 12, "wrong gaps caught", wrong_gap,
          "unsigned current fails quadratic bound", "yes",
          "clip probability", F(clipped, z28))


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for j in range(total+1):
        for rest in compositions(total-j, parts-1):
            yield (j,)+rest


def grid(r, v):
    # Direct circular distances, ties included.
    q = 2*v
    direct = F(0)
    for labels in product(range(r), repeat=q):
        weights = []
        for i, x in enumerate(labels):
            dist = min(min(abs(x-y), r-abs(x-y)) for j, y in enumerate(labels) if i != j)
            weights.append((1+dist)**2)
        direct += F(1, prod(weights))
    # A rooted cyclic gap list labels the first point as the root. If
    # several points coincide, each tied batch has factorially many orders
    # (including the positions of the root within its own tied batch).
    by_gaps, no_tie_divisor = F(0), F(0)
    for gaps in compositions(r, q):
        bins = Counter()
        x = 0
        for g in gaps:
            bins[x % r] += 1
            x += g
        den = prod((1+min(gaps[j-1], gaps[j]))**2 for j in range(q))
        term = F(r*factorial(q-1), den)
        no_tie_divisor += term
        by_gaps += term/prod(factorial(k) for k in bins.values())
    assert direct == by_gaps < no_tie_divisor
    return direct/r**q


if __name__ == "__main__":
    for stay in (1, 3, 7):
        circle(stay)
    for r in range(2, 6):
        print("grid side", r, "one-axis nearest weights v=1,2,3",
              *(grid(r, v) for v in (1, 2, 3)))
    print("All tuple and rooted-gap sums agree. Removing the tie divisor changes each sum.")
