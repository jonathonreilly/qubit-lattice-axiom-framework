"""Exact checks for the geometric cycle bound. The proof gives the finite formulas."""

from fractions import Fraction as F
from itertools import permutations, product
from math import comb


def two_ray_counts(forbid_direct, first=None, last=None):
    counts = [int(not forbid_direct)] + [0]*6
    for size in range(1,7):
        for middle in permutations((1,3,4,5,6,7),size):
            if middle[0] == first or middle[-1] == last:
                continue
            walk = (0,) + middle + (2,)
            if all((u ^ 1) != v for u,v in zip(walk,walk[1:])):
                counts[size] += 1
    return tuple(counts)


def missing_edge_counts(both_odd):
    # Bits a,b,c,d specify the signs on the first two opposite pairs.
    # With one odd ray per pair, each intact pair has signed size polynomial
    # 1-X^2, because its two mixed sign assignments cancel.
    histogram = [0] * 24
    for a, b, c, d in product(range(2), repeat=4):
        for j in range(3):
            m = a + b + c + d + 2*j
            crossing = m*(8-m) - (a ^ b) - (c ^ d) - (a ^ (c if both_odd else d))
            histogram[crossing] += (-1)**(a+c+j) * comb(2, j)
    nums = []
    for size in range(2, 8):
        coefficient = sum(
            n * (-1)**k * comb(cut, k) * comb(23-cut, size-k)
            for cut, n in enumerate(histogram)
            for k in range(size+1) if k <= cut and size-k <= 23-cut
        )
        assert coefficient % 256 == 0
        nums.append(coefficient // 256)
    return nums


def projection_bound(span, allowance):
    positions = 3 * span**2 * (span + 1)
    total = 0
    for area in range(0, allowance+1, 2):
        if area in (2, 4, 8):
            continue
        cells = span**3
        max_volume = max(v for v in range(cells+1) if 216*v*v <= area**3)
        solids = sum(comb(cells, v) for v in range(1, max_volume+1)) if area else 1
        repeats = sum(comb(positions, j) * (2**span-1)**j for j in range((allowance-area)//2+1))
        total += solids * (span+1)**area * repeats
    return total


def short_counts():
    counts = {6: 4, 8: 0, 10: 60}
    for area in range(12, 33, 2):
        cut = 4*area*counts.get(area-4, 0)
        cut += 2*area*sum(n * counts.get(area-2-i, 0) for i, n in counts.items())
        boxes = 128 + 4*sum(projection_bound(span, area-6*span) for span in range(2, (area-4)//6+1))
        counts[area] = cut + (area*boxes+5)//6
    return counts


def main():
    z = F(6, 25)
    direct = two_ray_counts(True)
    others = {two_ray_counts(False,i,j) for i,j in product((3,4,5,6,7),(1,4,5,6,7))}
    assert direct == (0,4,17,60,160,280,248) and len(others) == 5
    assert all(sum(n*z**j for j,n in enumerate(row,1)) < F(43,50) for row in others|{direct})
    print("two-ray rows", direct, sorted(others))
    odd = missing_edge_counts(True)
    mixed = missing_edge_counts(False)
    assert odd == [2, 12, 63, 260, 793, 1936]
    assert mixed == [3, 14, 63, 266, 804, 1904]
    assert sum(n*z**i for i, n in enumerate(odd, 2)) < 1
    assert sum(n*z**i for i, n in enumerate(mixed, 2))-2*z**3-z**4 < 1
    counts = short_counts()
    short = sum(F(n, 5**area) for area, n in counts.items())
    tail = z*(F(5, 6)**34)*F(43, 50)**2*F(12, 19)
    winding = F(9, 40)*F(8, 9)**104
    scale = 10**9
    ceiling = lambda x: -(-x.numerator*scale//x.denominator)
    print("area bounds", list(counts.items()))
    print("per-area upper billionths", [ceiling(F(n, 5**area)) for area,n in counts.items()])
    print("upper billionths, short, lifted tail, winding", *(ceiling(x) for x in (short, tail, winding)))
    assert short + tail + winding < F(529, 10**6)


if __name__ == "__main__":
    main()
