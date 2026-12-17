"""AH45. Exact small path enumeration, including common-height controls."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def paths(length):
    # Build the first half by explicit jumps, then reverse its reflection.
    scales = []
    b = 1
    while 4*b <= length:
        scales.append(b)
        b *= 2
    for choices in product(*(list(product(range(d, 2*d), range(2*d)))
                             for d in scales)):
        jumps = dict(choices)
        y = 0
        route = []
        for x in range(b):
            h = jumps.get(x, y)
            route.extend(('v', x, k) for k in range(min(y,h), max(y,h)))
            route.append(('h', x, h))
            y = h
        reverse = [(kind, length-x-int(kind == 'h'), k)
                   for kind, x, k in reversed(route)]
        route.extend(('h', x, y) for x in range(b, length-b))
        route.extend(reverse)
        assert len(route) == len(set(route))
        assert all(0 < x < length for kind,x,_ in route if kind == 'v')
        yield route


def inner(left, right):
    return sum(count * right[edge] for edge, count in left.items())


def test(w, length):
    a = w.bit_length()
    offsets = [i*w//a for i in range(a)]
    assert len(set(offsets)) == a
    counts = [Counter() for _ in offsets]
    for n, route in enumerate(paths(length), 1):
        assert max(y + int(kind == 'v') for kind,_,y in route) < w
        for c, h in zip(counts, offsets):
            c.update((kind, x, y+h) for kind,x,y in route)
    merged = sum(counts, Counter())
    assert max(y for _,_,y in merged) < 2*w
    b = 1
    scales = 0
    while 4*b <= length:
        at_scale = [Q(k, n*a) for (_,x,_), k in merged.items() if b <= x < 2*b]
        assert sum(at_scale) <= 3*b
        assert max(at_scale) <= Q(1,a*b) + Q(2,w)
        assert sum(p*p for p in at_scale) <= Q(3,a) + Q(6*b,w)
        b *= 2
        scales += 1
    # Cross-check the sum of squares by averaging conditional intersections.
    mu = [Q(inner(c,d), n*n) for c,d in product(counts, repeat=2)]
    mean = Q(inner(merged, merged), (n*a)**2)
    assert mean == sum(mu)/a**2 <= 24
    fixed = Q(inner(counts[0], counts[0]), n*n)
    assert fixed >= scales and fixed > mean
    # Conditional means for two blocks multiply given the two full heights.
    # Resampling heights independently in each block drops their covariance.
    covariance = sum(v*v for v in mu)/a**2 - mean**2
    assert covariance > 0
    return n, mean, fixed, covariance


if __name__ == '__main__':
    for width in range(4, 10):
        for length in range(width, 2*width+1):
            test(width, length)
    print('all integer lengths, widths 4 through 9')
    print('routes per height, averaged, fixed, shared-height covariance',
          *test(8, 16))
