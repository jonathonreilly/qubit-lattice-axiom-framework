"""Exact finite checks of BC103i and MB103i. The synthetic weights are not Wilson data."""

import itertools as it
import math
import os
import resource
import sys
from fractions import Fraction as F


def chess():
    # Reflect either half around the two gaps. Test propagation for non-dyadic lengths.
    count = 0
    for n in range(4, 13, 2):
        for pattern in it.product((0, 1), repeat=n):
            x = pattern
            run = 1
            while run < n:
                half = [x[(run-1-j) % n] for j in range(n//2)]
                other = [x[(run+j) % n] for j in range(n//2)]
                assert 2*sum(half) + 2*sum(other) == 2*sum(x)
                x = tuple(reversed(half)) + tuple(half)
                start = n//2 - min(run, n//2)
                x = x[start:] + x[:start]
                run = min(2*run, n)
                assert len(set(x[:run])) == 1
            count += 1
    print("Half-copy patterns reaching a constant", count)


def axial_paths():
    # Enumerate all interchanges from all bases and oriented positive edges.
    peak = F()
    for size in it.product(range(1, 5), repeat=3):
        sites = list(it.product(*(range(k) for k in size)))
        counts = {}
        for root, v, i in it.product(sites, sites, range(3)):
            if v[i]+1 == size[i]:
                continue
            for j in reversed(range(i+1, 3)):
                for a in range(min(v[j], root[j]), max(v[j], root[j])):
                    square = (v[:j] + (a,) + root[j+1:], i, j)
                    counts[square] = counts.get(square, 0) + 1
        for multiplicity in counts.values():
            peak = max(peak, F(multiplicity, len(sites)*max(size)))
    assert peak <= 1
    print("Mean strip multiplicity divided by longest vertex side, maximum", peak)


def coeff(vector):
    partial = 0
    result = []
    for x in (*vector, 1):
        result.append(x*max(0, min(1, 2-2*partial)))
        partial += x*x
    return result


def norm2(row):
    return sum(x*x for x in row)


def stops():
    levels = [F(i, 4) for i in range(5)]
    count = 0
    for v in it.product(levels, repeat=4):
        a = coeff(v)
        assert F(1, 2) <= norm2(a) <= 3
        for i, x in enumerate(v):
            if x < 1:
                w = v[:i]+(x+F(1, 4),)+v[i+1:]
                delta = [p-q for p, q in zip(a, coeff(w))]
                assert norm2(delta) <= 64*F(1, 4)**2
                count += 1
    print("Cutoff coefficient neighbors", count)


def increment_lists(length, budget):
    for inc in it.product(range(-budget, budget+1), repeat=length):
        if sum(map(abs, inc)) <= budget:
            yield inc


def paths():
    # In one varying coordinate put three possible unit square positions at each step.
    # Tangential y,z data are common to them. x bases wrap across the spatial cut.
    side, radius, steps, budget = 48, 2, 4, 3
    base = [side-1, 0, 1]
    each = len(base)
    full = (1 << (steps*each))-1
    digits = list(range(1 << each))

    def allowed(left, right):
        return sum(1 << j for j, x in enumerate(base)
                   if (x-left) % side < right-left)

    boxes = [allowed(i, i+radius) for i in range(side)]
    choices = [[j for j, box in enumerate(boxes) if d & box == d] for d in digits]
    distance = lambda x, y: min((x-y) % side, (y-x) % side)
    signed = [0]*(full+1)
    wanted = [0]*(full+1)
    union = [0]*(full+1)
    counts = [0, 0, 0]
    for word in it.product(digits[1:], repeat=steps):
        mask = sum(d << (each*i) for i, d in enumerate(word))
        signed[mask] = ((mask*mask + 17*mask + 53) % 127) - 63
        # Direct classification by every possible path. Anchor by true minimum.
        anchor = base[(word[0] & -word[0]).bit_length()-1]
        stationary = any(sum((word[(start+k) % steps] & box) == word[(start+k) % steps]
                             for k in range(3)) == 3
                         for start in range(steps) for box in boxes)
        moving = any(p[0] == anchor and sum(distance(a, b) for a, b in zip(p, p[1:])) <= budget
                     for p in it.product(*(choices[d] for d in word)))
        wanted[mask] = int(moving)
        union[mask] = int(moving or stationary)
        counts[0] += moving and not stationary
        counts[1] += stationary and not moving
        counts[2] += moving and stationary

    # Turn synthetic subtractions into maximum-set defects by direct zeta transform.
    defects = signed.copy()
    for j in range(steps*each):
        for mask in range(full+1):
            if mask & (1 << j):
                defects[mask] += defects[mask ^ (1 << j)]

    # Form stationary event coefficients by union of the allowed run masks.
    # Intersections with no possible square in a time slot have zero defect.
    def viable(mask):
        return all((mask >> (each*i)) & 7 for i in range(steps))

    stable = {}
    for start, box in it.product(range(steps), set(boxes)):
        run = sum((box if (i-start) % steps < 3 else 7) << (each*i) for i in range(steps))
        if not viable(run):
            continue
        old = list(stable.items())
        stable[run] = stable.get(run, 0) + 1
        for current, sign in old:
            joint = current & run
            if viable(joint):
                stable[joint] = stable.get(joint, 0) - sign
    stationary_sum = sum(c*defects[mask] for mask, c in stable.items())
    intersection_sum = 0
    obtained = [0]*(full+1)
    via_defects = 0
    paths_count = 0
    for anchor in base:
        for inc in increment_lists(steps-1, budget):
            loc = anchor
            factors = []
            for t, move in enumerate((0,)+inc):
                loc += move
                tests = [(allowed(loc, loc+radius), 1)]
                if t == 0 or move < 0:
                    tests.append((allowed(loc+1, loc+radius), -1))
                if move > 0:
                    tests.append((allowed(loc, loc+radius-1), -1))
                factors.append(tests)
            paths_count += 1
            for term in it.product(*factors):
                mask = sum(d << (each*i) for i, (d, _) in enumerate(term))
                sign = math.prod(c for _, c in term)
                via_defects += sign*defects[mask]
                intersection_sum += sign*sum(c*defects[mask & old] for old, c in stable.items())
                sub = mask
                while sub:
                    if viable(sub):
                        obtained[sub] += sign
                    sub = (sub-1) & mask
    assert min(counts) > 0
    assert obtained == wanted
    total = sum(x*y for x, y in zip(signed, wanted))
    assert via_defects == total
    combined = sum(x*y for x, y in zip(signed, union))
    assert via_defects + stationary_sum - intersection_sum == combined
    assert intersection_sum != 0
    print("Stationary, intersection and union signed sums", stationary_sum, intersection_sum, combined)
    assert paths_count <= len(base)*2**budget*math.comb(steps-1+budget, budget)
    print("Moving only, stationary only, both", *counts)
    print("Projected motion groups", paths_count, "synthetic direct and inverted sums", total, via_defects)


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    chess()
    axial_paths()
    stops()
    paths()
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss*(1 if sys.platform == "darwin" else 1024) < 1_500_000_000
    print("Finite bookkeeping controls only")
