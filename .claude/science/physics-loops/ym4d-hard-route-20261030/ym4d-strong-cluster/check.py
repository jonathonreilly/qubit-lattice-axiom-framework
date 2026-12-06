"""Exact secondary replay for FINISH 1886. The research note gives the hand proof."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
import resource
import sys


def require(test, name):
    if not test:
        raise ValueError(name)


def memory_guard():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    scale = 1 if sys.platform == "darwin" else 1024
    if peak * scale > 1_500_000_000:
        raise MemoryError("secondary replay exceeded its memory budget")


def boxes(dim, length):
    for axes in combinations(range(dim), 3):
        for long_axis in (axes[:1] if length == 1 else axes):
            yield tuple(length if axis == long_axis else int(axis in axes)
                        for axis in range(dim))


def box_links(lengths):
    # Every link of these length x 1 x 1 boxes belongs to the shell.
    result = [[] for _ in lengths]
    for point in product(*(range(n + 1) for n in lengths)):
        for direction, n in enumerate(lengths):
            if point[direction] < n:
                result[direction].append(point)
    return result


def contact_offsets(fixed_links, shape):
    offsets = set()
    for fixed, moving in zip(fixed_links, box_links(shape)):
        for p, q in product(fixed, moving):
            offsets.add(tuple(a - b for a, b in zip(p, q)))
    return offsets


def contacts(root, shapes, earlier=False):
    count = 0
    fixed_links = box_links(root)
    for shape in shapes:
        offsets = contact_offsets(fixed_links, shape)
        if earlier:
            # Twice the center coordinates; lexicographic order is exact.
            count += sum(tuple(2*x+d for x, d in zip(offset, shape)) < root
                         for offset in offsets)
        else:
            count += len(offsets)
    return count


def check_cube_pairs():
    base = (1, 1, 1, 0)
    bent = (1, 1, 0, 1)
    shapes = sorted(boxes(4, 1), key=lambda side: side.index(0))
    cases = [(base, (1, 0, 0, 0), [10, 8, 8, 10], 122),
             (bent, (0, 0, 0, 0), [12, 12, 10, 10], 114),
             (base, (1, 1, 0, 0), [4, 4, 8, 8], 134),
             (bent, (1, 0, 0, 0), [6, 8, 6, 6], 132)]
    for other, shift, overlap_counts, union_count in cases:
        overlap = []
        total = 0
        for shape in shapes:
            left = contact_offsets(box_links(base), shape)
            right = {tuple(p + q for p, q in zip(offset, shift))
                     for offset in contact_offsets(box_links(other), shape)}
            overlap.append(len(left & right))
            total += len(left | right)
        require(overlap == overlap_counts and total == union_count,
                "cube pairs by missing axis")

    cube_row = (79, 1026, 3960)
    kp = [cube_row, (114, 0, 0), (132, 0, 0)]
    paths = [cube_row, (114, 9*114, 30*114), (132, 9*132, 30*132)]
    predecessors = [(39, 513, 1980), (57, 0, 0), (66, 0, 0)]
    small = Q(4, 625)
    tests = [(kp, Q(71, 20000), Q(9, 1000), (1, Q(27, 25), Q(6, 5)), Q(7, 19)),
             (paths, Q(11, 1500), Q(3, 200), (1, Q(6, 5), Q(7, 5)), 1),
             (predecessors, small, Q(1, 75), (1, Q(24, 25), Q(11, 10)), Q(3, 8))]
    for matrix, cube, ratio, vector, bound in tests:
        weights = (cube, cube*ratio, cube**2)
        for i, entries in enumerate(matrix):
            value = sum(n*w*v for n, w, v in zip(entries, weights, vector))
            require(value > bound*vector[i], "three-species rational row")
    for t, cube, ratio in [(Q(9, 29), Q(71, 20000), Q(9, 1000)),
                           (Q(7, 20), Q(11, 1500), Q(3, 200)),
                           (Q(12, 35), small, Q(1, 75))]:
        require(4*t**6 > cube and t**4 > ratio, "activity lower bounds")


def shift_axis(point, axis, step):
    return tuple(x + (step if i == axis else 0) for i, x in enumerate(point))


def faces_of_cube(cube):
    missing, corner = cube
    axes = [i for i in range(4) if i != missing]
    return {(tuple(i for i in axes if i != fixed), shift_axis(corner, fixed, side))
            for fixed in axes for side in (0, 1)}


def cubes_at_face(face):
    directions, corner = face
    first, second = [i for i in range(4) if i not in directions]
    return {(missing, shift_axis(corner, third, side))
            for missing, third in [(first, second), (second, first)]
            for side in (-1, 0)}


def shells_at_faces(faces):
    shells = set()
    for face in faces:
        for cube in cubes_at_face(face):
            for shared in faces_of_cube(cube) - {face}:
                for partner in cubes_at_face(shared) - {cube}:
                    shells.add(tuple(sorted((cube, partner))))
    return shells


def face_contacts(faces):
    return set().union(*(cubes_at_face(face) for face in faces))


def face_order(cube):
    missing, corner = cube
    return tuple(2*x + int(i != missing) for i, x in enumerate(corner))


def shell_order(shell):
    left, right = shell
    faces = faces_of_cube(left) ^ faces_of_cube(right)
    positions = sorted(face_order(cube) for cube in face_contacts(faces))
    middle = len(positions)//2
    return tuple(a+b for a, b in zip(positions[middle-1], positions[middle]))


def check_face_cumulants():
    cube = (3, (0, 0, 0, 0))
    faces = faces_of_cube(cube)
    touching = shells_at_faces(faces)
    require(len(face_contacts(faces)) == 19 and len(touching) == 264, "face contacts")
    cube_position = tuple(2*x for x in face_order(cube))
    require(sum(shell_order(s) < cube_position for s in touching) == 132, "shell past")
    for partner, count in [((3, (1, 0, 0, 0)), 32), ((2, (0, 0, 0, 0)), 28)]:
        outer = faces ^ faces_of_cube(partner)
        neighbours = shells_at_faces(outer)
        require(len(face_contacts(outer)) == count and len(neighbours) >= 210,
                "shell face contacts")
        position = shell_order((cube, partner))
        require(sum(shell_order(s) < position for s in neighbours) >= 42,
                "strict shell predecessors")
    matrix = [(19, 264), (28, 210)]
    earlier = [(9, 132), (14, 42)]
    tests = [(matrix, Q(7, 500), Q(23, 1000), (1, Q(5, 4)), Q(7, 19)),
             (matrix, Q(4, 125), Q(1, 25), (1, Q(6, 5)), 1),
             (earlier, Q(33, 1250), Q(7, 200), (1, Q(11, 10)), Q(371, 1000))]
    for rows, c, ratio, vector, bound in tests:
        for i, (cubes, shells) in enumerate(rows):
            require(cubes*c*vector[0] + shells*c*ratio*vector[1] > bound*vector[i],
                    "face-cumulant rational row")
    require(Q(68, 157)**3 > Q(13, 160) and Q(68, 157)**4 > Q(7, 200),
            "large-volume face-cumulant activity")
    require(Q(1365, 3041)**2 > Q(1, 5), "short-period face-cumulant activity")
    require(19*Q(1, 32)+264*Q(1, 512) > 1 and
            28*Q(1, 32)+210*Q(1, 512) > 1, "circle face wall")
    require(Q(31, 54)+Q(732, 1944)*Q(6, 5) > 1 and
            Q(48, 54)+Q(600, 1944)*Q(6, 5) > Q(6, 5), "5D face wall")


def check_obstructions():
    matrix = []
    for length in (1, 2):
        root = next(boxes(4, length))
        matrix.append([contacts(root, boxes(4, n)) for n in (1, 2)])
    require(matrix == [[79, 366], [122, 538]], "4D contact counts")
    earlier = [[contacts(next(boxes(4, i)), boxes(4, j), earlier=True)
                for j in (1, 2)] for i in (1, 2)]
    require(earlier == [[39, 183], [61, 268]], "strictly earlier neighbors")
    w = (4*Q(9, 25)**6, 4*Q(9, 25)**10)
    vector = (2, 3)
    for i, row in enumerate(earlier):
        require(sum(n*a*v for n, a, v in zip(row, w, vector))
                > Q(3, 8)*vector[i], "finite-depth amplification")
    require(268*4*Q(5, 11)**10 > Q(3, 8), "cuboid-only subseries")
    require(contacts(next(boxes(5, 1)), boxes(5, 1)) == 187, "5D cubes")
    for t, vector, threshold in [(Q(3, 8), (15, 23), 1),
                                 (Q(9, 28), (2, 3), Q(7, 19))]:
        z = (4*t**6, 4*t**10)
        for i, row in enumerate(matrix):
            require(sum(n*a*v for n, a, v in zip(row, z, vector))
                    > threshold*vector[i], "path or KP lower row")
    for b, alpha in [(Q(3, 2), Q(2, 3)), (Q(7, 5), Q(6, 5))]:
        t = b/(4+b*b/6)
        require(t*(1+alpha*(1+12/b**2)+9*alpha/(8*b))
                > 3*(1+alpha)/8+3*alpha/b, "mixed-action tilt")
    require(158*Q(4, 9)**6 > 1 and 748*Q(12, 35)**6 > 1, "control walls")


# Upper Haar moments using pi > 25/8. M7 is at most M6.
M = (1, Q(32, 75), Q(1, 4), Q(64, 375), Q(1, 8), Q(256, 2625),
     Q(5, 64), Q(5, 64), Q(5, 64))


def row(fan, known, parity, A, X, Y, odd_root=False):
    terms = sum(comb(fan-known, j)*M[j+int(odd_root)]*X**j
                * (1+Y)**(fan-known-j)
                for j in range(parity, fan-known+1, 2))
    if known == 1 and parity == 0:
        terms -= 1
    return A**known*terms


def check_full_gas():
    A, X, Y = Q(33, 40), Q(3, 7), Q(3, 80)
    for known, parity, cap in [(1, 1, Q(999, 1000)), (2, 0, Q(995, 1000)),
                               (1, 0, Q(62, 100))]:
        require(row(6, known, parity, A, X, Y) < cap, "4D discovery")
    first = row(6, 1, 1, A, X, Y, odd_root=True)
    require(first < Q(61, 100) and (Q(61, 100)*X+Y)/A < Q(4, 11),
            "root cost")
    q = max(Q(36, 215)/(A**3*X), Q(6, 431)/(A**3*Y))
    require(q < Q(23, 33) and Q(23, 33)**12 < Q(1, 75), "large tail")
    middle = 2*360*Q(14, 5)/66**5
    cube = 24*Q(14, 5)*5/24**6
    require(middle < Q(1, 100000) and cube < Q(1, 100000), "small supports")
    require(Q(336, 4125)+2*Q(1, 100000) < Q(1, 12), "KP budget")
    require(24*Q(14, 5)*3/18**6 < Q(1, 100000), "circle cubes")
    A, X, Y = Q(3, 4), Q(3, 10), Q(1, 40)
    for known, parity in [(1, 1), (2, 0), (1, 0)]:
        require(row(8, known, parity, A, X, Y) < 1, "5D discovery")
    b = Q(1, 16)
    require(max(b/(1-b*b/6)/(A**3*X),
                b*b/(2*(1-b*b/12))/(A**3*Y)) < Q(1, 2), "5D tail")


def count_short(area):
    result = 1024
    h = area - 8
    positions = sum(comb(36, k)*3**k for k in range(h//2+1))
    if h >= 6:
        positions += 8*3**6*(1+3*36 if h >= 8 else 1)
    result += 324*positions
    if area >= 14:
        h = area - 12
        result += 1024*sum(comb(108, k)*7**k for k in range(h//2+1))
    return result


def check_sheets():
    bounds = {6: 12, 10: 180, 12: 2_000_000, 14: 70_000_000, 16: 2_200_000_000}
    for area in (12, 14, 16):
        require(count_short(area) < bounds[area], "slice count")
    for short_t, long_t, total in [(Q(3, 20), Q(4, 27), Q(54, 1000)),
                                    (Q(1, 7), Q(17, 120), Q(13, 500))]:
        short = 2*sum(count*short_t**n for n, count in bounds.items())
        tail = Q(17, 25)*(5*long_t)**18
        require(Q(401, 100)*Q(14, 5)*(short+tail) < total, "sheet budget")
    require(360*2*Q(401, 100)*Q(3, 20)**10 < Q(1, 50000), "three discs")
    require(Q(13, 500)+Q(1, 50000)+Q(1, 800) < Q(1, 36), "forest budget")
    face_t = Q(4, 25)
    short = sum(count*face_t**n for n, count in bounds.items())/3
    tail = Q(1, 5)*(5*face_t)**18
    require(Q(401, 100)*Q(14, 5)*(short+tail) < Q(47, 1000), "regular face budget")
    require(66*2*Q(401, 100)*face_t**10 < Q(1, 100000), "eleven-face cumulant")
    require(Q(47, 1000)+Q(1, 100000)+Q(1, 125) < Q(1, 18), "face remainder")


if __name__ == "__main__":
    for check in (check_cube_pairs, check_face_cumulants, check_obstructions,
                  check_full_gas, check_sheets):
        memory_guard()
        check()
        print(check.__name__ + " passed")
    memory_guard()
