"""BP130. Reflection and cut-edge labels in finite examples, no Wilson asymptotics."""
from fractions import Fraction as Q
from itertools import product


def face(i, a, side, pos):
    # A generic pattern with different faces and tangential order.
    return a, side ^ (i[a] % 2), tuple(
        3 - x if i[j] % 2 else x for j, x in enumerate(pos) if j != a
    )


for i, a, pos in product(product(range(4), repeat=3), range(3),
                         product(range(4), repeat=3)):
    j = list(i)
    j[a] = (j[a] + 1) % 4
    assert face(i, a, 1, pos) == face(j, a, 0, pos)
    assert face(i, a, 1, pos) != face(i, a, 0, pos)

# Z2 electric transfer on two ladders of length two, closed in the long direction.
# A box has left/right ends on each rail. Each cut carries scalar c=1/4 on bit 1.
square = [(0, 1), (2, 3), (0, 2), (1, 3)]
edges = square + [(i+4, j+4) for i, j in square] + [(1, 4), (3, 6), (5, 0), (7, 2)]
c = Q(1, 4)


def flux(word, graph, size):
    parity = [0]*size
    for bit, (v, w) in zip(word, graph):
        parity[v] ^= bit
        parity[w] ^= bit
    return tuple(parity)


for t in (1, 2, 4, 8):
    direct = sum(c**(sum(w)*t) for w in product(range(2), repeat=len(edges))
                 if not any(flux(w, edges, 8)))
    boxes = {}
    for w in product(range(2), repeat=4):
        a, b, d, e = flux(w, square, 4)
        k = (a, d), (b, e)
        boxes[k] = boxes.get(k, 0) + c**(sum(w)*t)*Q(1, 2)**(sum(k[0]+k[1])*t)
    matched = sum(v*boxes[right, left] for (left, right), v in boxes.items())
    assert direct == matched
    assert max(boxes.values())**2 <= direct < sum(boxes.values())**2
    assert sum(all_bits*boxes[right, left]*4**(sum(left+right)*t)
               for (left, right), all_bits in boxes.items()) != direct
print('12288 face comparisons and four cut-transfer traces passed')

for width in range(4, 33):
    occupied = set()
    for i in range(width):
        depth = width-i
        far = 2*width-1-i
        path = {(x, y) for x in (i, far) for y in range(1, depth)}
        path.update((x, depth) for x in range(i, far+1))
        assert not occupied.intersection(path)
        occupied.update(path)
print('29 disjoint collar routings passed')

# SU(2) invariant tensor dimensions on an open path whose two outside ends
# have the same spin j. Normalized c_j=(1/3)^j is a comparison spectrum.
for links in range(1, 6):
    for power in (4, 8):
        for j in range(1, 11):
            factor = Q(1, 3)**j
            left = factor**((links+1)*power)
            right = (j+1)**2 * factor**power
            assert left <= right < 1
print('100 fixed-end path inequalities passed')
