"""GUIDE: give an oracle the complementary mark of each short piece."""
from collections import defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ym4d-walk45-check"))
from geometry import faces, other, sides


def measure(seed, depth):
    masses = defaultdict(lambda: defaultdict(float))
    link_bits = {}
    visits = defaultdict(int)
    t0 = 1 + (17 / 20) ** 2 / 24

    def extend(tail, face, mark, mass, steps):
        if steps == depth:
            masses[tail, face][mark] += mass
            return
        for link in sides(face)[2:]:
            mark ^= 1 << link_bits.setdefault(link, len(link_bits))
        head = other(tail, face)
        previous = visits[head]
        factor = 2 * t0 / (previous + 2) if previous else 1
        visits[head] += 1
        for following in faces(head):
            if following != face:
                extend(head, following, mark, mass * factor, steps + 1)
        visits[head] -= 1

    extend(*seed, 0, 1.0, 0)
    all_marks = sum(sum(bins.values()) for bins in masses.values())
    prescribed = sum(max(bins.values()) for bins in masses.values())
    return all_marks, prescribed


if __name__ == "__main__":
    node = (1, 0, 0, 0)
    for depth in (2, 3, 4, 5, 6):
        for slot in (0, 4):
            full, fixed = measure((node, faces(node)[slot]), depth)
            print(f"{depth} {slot} {full:.6f} {fixed:.6f} {fixed**(1/depth):.6f}")
