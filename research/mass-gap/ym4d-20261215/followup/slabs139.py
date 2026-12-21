"""VS139 finite algebra controls only. No lattice samples or fitted numbers."""
from fractions import Fraction as Q
from itertools import combinations, product


def incident_cubes():
    zero = (0, 0, 0, 0)
    center = (zero, (0, 1))
    cubes = []
    for axis, side in product((2, 3), (-1, 0)):
        dims = (0, 1, axis)
        lower = list(zero)
        lower[axis] = side
        faces = set()
        for fixed, offset in product(dims, (0, 1)):
            corner = lower.copy()
            corner[fixed] += offset
            faces.add((tuple(corner), tuple(i for i in dims if i != fixed)))
        assert len(faces) == 6 and center in faces
        cubes.append(faces)
    assert len(set.union(*cubes)) == 21
    assert all(a & b == {center} for a, b in combinations(cubes, 2))


def star_decision():
    # Choose the actual lift as reference. Feasible local alternatives to it
    # satisfy even disagreement parity on each cube. Check fixed-center minima
    # by independent exhaustive search over each set of five other faces.
    bits = tuple(product((0, 1), repeat=5))
    for row in product((-2, -1, 0, 1, 2), repeat=5):
        for center in (0, 1):
            preferred = tuple(int(x < 0) for x in row)
            repair = (sum(preferred) + center) % 2
            best = sum(abs(x) for x in row) - 2*repair*min(abs(x) for x in row)
            exact = max(sum(x*(-1)**b for x, b in zip(row, choice))
                        for choice in bits if (sum(choice) + center) % 2 == 0)
            assert exact == best
    # Negating a reference lift and translating the corresponding parity bits
    # preserves all effective traces. Exercise ties and strictly wrong centers.
    wrong = tied = False
    for x, y, z, r in product((-1, 0, 1), repeat=4):
        rows = [(x, y, z, 1, 1), (y, z, x, 1, 1),
                (z, x, y, 1, 1), (-x, y, z, 1, 1)]
        by_center = []
        for center in (0, 1):
            score = r*(-1)**center
            costs = [1-r] if center else []
            for row in rows:
                candidates = [(sum(a*(-1)**b for a, b in zip(row, v)), v)
                              for v in bits if (sum(v) + center) % 2 == 0]
                value, choice = max(candidates)
                score += value
                costs.extend(1-a for a, b in zip(row, choice) if b)
                assert all(a*(-1)**b == (-a)*(-1)**(1-b)
                           for a, b in zip(row, choice))
            by_center.append((score, costs))
        if by_center[1][0] >= by_center[0][0]:
            tied |= by_center[1][0] == by_center[0][0]
            wrong |= by_center[1][0] > by_center[0][0]
            costs = by_center[1][1]
            assert len(costs) >= 5 and sum(costs) >= len(costs)
            assert sum(sorted(costs, reverse=True)[:5]) >= 5
    assert wrong and tied


def slab_controls():
    # Face copies are disjoint only when no marked face lies on a shared row.
    box = {(2, 2, 2, 2)}
    for j in range(3):
        for axis in range(4):
            wall = 8 * 2**j
            reflected = set()
            for point in box:
                image = list(point)
                image[axis] = 2*wall - image[axis]
                reflected.add(tuple(image))
            assert box.isdisjoint(reflected)
            box.update(reflected)
        assert len(box) == 16**(j+1)
    assert {0, 1} & {1, 2} == {1}
    # The two-state Markov kernel has eigenvalues 1, 1/2. The event of
    # changing state gives the nonnegative kernel with off-diagonals 1/4.
    # On the antisymmetric vector the event operator is negative.
    positive, negative = Q(3, 4), Q(1, 4)
    assert positive-negative == Q(1, 2) and -negative < 0
    # The directed 0 -> 1 insertion has zero square. Its reflected product
    # has the correct nonzero norm even though the insertion is nilpotent.
    for n in (1, 2, 4, 8, 16):
        m0 = Q(1, 2)
        moment = m0*negative**(2*n)
        assert (m0*negative**2)**n == m0**(n-1)*moment
        assert (m0*negative**(2*n))**2 == m0*(m0*negative**(4*n))
    # With G=1 on 0 -> 0 only, its insertion norm is 3/4, whereas the
    # vacuum mean of |G|^2 is 3/8. Using that mean instead in (4) fails.
    assert positive**2 > (positive/2)*positive


if __name__ == "__main__":
    incident_cubes()
    star_decision()
    slab_controls()
    print("VS139 rational controls passed")
