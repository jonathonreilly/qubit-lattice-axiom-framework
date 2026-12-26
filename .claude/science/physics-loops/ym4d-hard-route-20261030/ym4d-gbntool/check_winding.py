"""Exact checks for the one-winding family in FINISH row 2015."""

from collections import Counter
from fractions import Fraction as F
import os
import re
import resource
import subprocess
import sys


def check_memory(start=False):
    if sys.platform == "darwin":
        state = subprocess.check_output(["memory_pressure", "-Q"], text=True)
        percent = int(re.search(r"free percentage:\s*(\d+)", state).group(1))
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    else:
        with open("/proc/meminfo", encoding="ascii") as file:
            entries = dict(re.findall(r"^(MemAvailable|MemTotal):\s*(\d+)", file.read(), re.M))
        percent = 100 * int(entries["MemAvailable"]) // int(entries["MemTotal"])
        rss = 1024 * resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if percent < (50 if start else 40) or rss > 2 * 1024**3:
        raise SystemExit("Memory floor or process limit reached")


def walk_exits(depth):
    exits = [Counter() for _ in range(depth + 1)]
    visited = {(0, 0)}
    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

    def visit(x, y, length):
        exits[length][x, y] += 1
        if length == depth:
            return
        for dx, dy in directions:
            nxt = (x + dx, y + dy)
            if nxt in visited:
                continue
            visited.add(nxt)
            visit(*nxt, length + 1)
            visited.remove(nxt)

    visit(0, 0, 0)
    return exits


def bessel_upper(t, depth):
    # Positive tail set to zero at odd depth gives an upper bound for I_2/I_1.
    if depth % 2 != 1:
        raise ValueError("odd depth required for an upper bound")
    ratio = F(0)
    for k in range(depth, 0, -1):
        ratio = t / (2 * (k + 1) + t * ratio)
    return ratio


def main():
    check_memory(start=True)
    single = F(8, 33)
    q = F(49, 200)
    beta = F(51, 50)
    exits = walk_exits(9)
    counts = [sum(histogram.values()) for histogram in exits]
    mass = [sum(n * single ** (j + 1) for j, n in enumerate(counts[:k + 1]))
            for k in (8, 9)]
    assert mass[0] < 1 < mass[1]
    print("planar simple walks through length 9", counts)
    print("layer mass at 8/33, caps 8 and 9", *mass)

    # On a plane of period at least 66 all displacements here are distinct
    # modulo the periods. Cauchy--Schwarz puts the largest collision weight
    # at coincident starts. Compute it before bounding the private-link mean.
    weights = Counter()
    for length, histogram in enumerate(exits):
        for endpoint, count in histogram.items():
            weights[endpoint] += count * q**(length + 1)
    total_nine = sum(weights.values())
    collision = sum(value**2 for value in weights.values())
    paired_nine = F(7, 9) * total_nine**2 + F(2, 9) * collision
    assert paired_nine < F(7, 8)
    print("cap-9 exit table", len(weights), "entries; paired row at most", paired_nine)

    # Independent lower bound with no enumerated counts.
    line = (1 + single) / (1 - single)
    directed = line / (1 - single * line)
    union = 4 * directed - 2 * line - 4 / (1 - 2 * single) + 4 / (1 - single) - 1
    extra = 8 * single**5
    discarded = 4 * single * (3 * single)**32 / (1 - 3 * single)
    assert single * (union + extra - discarded) > F(1001, 1000)
    print("cap-32 hand family has layer mass above 1001/1000")

    spin = bessel_upper(beta, 3)
    private = bessel_upper(6 * beta, 5)
    assert spin / q < F(999, 1000) and private < F(7, 9)
    print("upper bounds on fundamental and conditional link multipliers", spin, private)

    turn_words = (1 + q + q*q) / (1 - 2*q - 2*q*q - q**3)
    total = q + 4 * q*q * turn_words
    tail = 4 * q*q * (3*q)**15 / (1 - 3*q)
    atom = max(q, (total - q) / 4) + tail
    assert total < F(13, 12) and atom < F(1, 3)
    pair = F(7, 9) * F(13, 12)**2 + F(2, 9) * F(13, 12) * F(1, 3)
    assert pair == F(143, 144)
    print("unbounded layer mass upper bound", total)
    print("wrap tail (length at least 16)", tail)
    print("pair row sum at most", pair)
    check_memory()


if __name__ == "__main__":
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[key] = "1"
    main()
