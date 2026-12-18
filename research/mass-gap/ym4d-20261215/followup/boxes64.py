"""Finite event-polynomial and spatial controls for BX64."""
from collections import Counter
from itertools import combinations, product


def poly(B, h):
    all_bits = (1 << B)-1
    run = Counter({all_bits: 1})
    for t in range(B):
        window = sum(1 << ((t+j) % B) for j in range(B//2+1))
        run[window] += 1
        run[window | (1 << ((t-1) % B))] -= 1
    dense = Counter()
    for j in range(h+1):
        for missing in combinations(range(B), j):
            mask = all_bits ^ sum(1 << i for i in missing)
            for k in range(j+1):
                for take in combinations(missing, k):
                    dense[mask | sum(1 << i for i in take)] += (-1)**k
    union = Counter(run)
    union.update(dense)
    for x, a in run.items():
        for y, b in dense.items():
            union[x | y] -= a*b
    return run, dense, union


def values(coefficients, B):
    # Subset zeta transform on all truth assignments at once.
    out = [coefficients[x] for x in range(1 << B)]
    for i in range(B):
        for x in range(1 << B):
            if x & (1 << i):
                out[x] += out[x ^ (1 << i)]
    return out


def time_checks():
    for B in range(4, 15, 2):
        h = B//4
        policies = poly(B, h)
        assert all(x.bit_count() > B//2 for p in policies for x in p)
        p, q, u = [values(a, B) for a in policies]
        for x in range(1 << B):
            word = format(x, f"0{B}b")
            assert p[x] == ("1"*(B//2+1) in word*2)
            assert q[x] == (word.count("0") <= h)
            assert u[x] == (p[x] or q[x])
        print("Period", B, "assignments", 1 << B, "union true", sum(u))


def space_checks():
    # A cyclic coordinate of translated boxes suffices for interval lifting.
    for R in range(1, 6):
        s = 8*(R+1)
        boxes = [{(i+j) % s for j in range(R+1)} for i in range(s)]
        hits = [b for b in boxes if b & boxes[0]]
        assert len(hits) == 2*R+1
        for a, b in product(hits, repeat=2):
            meet = boxes[0] & a & b
            if meet:
                assert len(meet) == max(meet)-min(meet)+1

    # Each letter stands for a temporal circuit at one of three separated
    # positions. Check common times for all simultaneously marked boxes.
    boxes = [{0}, {1}, {2}, {0, 1}, {1, 2}]
    for word in product(range(3), repeat=8):
        sets = [{i for i, x in enumerate(word) if x in box} for box in boxes]
        marked = [i for i, times in enumerate(sets) if len(times) > 4]
        for i, j in combinations(marked, 2):
            assert sets[i] & sets[j] and boxes[i] & boxes[j]
    # At half, two separated positions can both pass a length-four run.
    two = [0]*4 + [2]*4
    assert all(two.count(x) == 4 for x in (0, 2))
    assert not boxes[0] & boxes[2]
    # With strict minority threshold, (3) can count two starts in one box.
    word = "11101110"
    assert sum(word[t-1] == "0" and (word*2)[t:t+3] == "111"
               for t in range(8)) == 2
    print("Cyclic intersections through R=5 and 6561 anchor words passed")
    print("Half-period separation and double minority start reproduced")


if __name__ == "__main__":
    time_checks()
    space_checks()
