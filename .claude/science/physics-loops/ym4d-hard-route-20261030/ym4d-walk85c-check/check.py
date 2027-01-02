"""Row 2185. Independent rational evaluation from source tables (run with python3)."""

import ast
import csv
import re
import resource
import sys
from fractions import Fraction as F
from pathlib import Path


LANE = Path(__file__).resolve().parents[1]
FABLE = LANE / "ym4d-walk85c"
BETA = F(17, 20)
R_LO = 6 * BETA / (24 + BETA**2)
RHO_MIN = F(2, 3) * (1 + BETA**2 / 24)


def memory_check():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    if peak > 2_000_000_000:
        raise MemoryError("2 GB limit exceeded")


def enclosure(label, value, digits=12):
    scale = 10**digits
    lower = value * scale // 1
    print(f"{label}: [{lower}, {lower + 1}) / 10^{digits}")


def literal(source, name):
    line = next(line for line in source.splitlines() if line.startswith(f"def {name} :"))
    return ast.literal_eval(line.split(":= #", 1)[1])


def load_tables(lean):
    with (LANE / "ym4d-e85/returns.tsv").open() as stream:
        rows = list(csv.reader(stream, delimiter="\t"))[1:]
    long = []
    for index, (kind, size) in enumerate(zip("OMC", (57, 47, 47)), 1):
        by_length = {int(r[0]): int(r[index]) for r in rows if r[index] != "NA"}
        assert sorted(by_length) == list(range(0, size, 2))
        assert [by_length.get(i, 0) for i in range(size)] == literal(lean, "paths" + kind)
        long.append([by_length[n] for n in range(0, size, 2)])
    source = (LANE / "ym4d-walk45-lean/Tables.lean").read_text()
    short = [literal(source, f"counts{k}") for k in range(4)]
    assert all(s == literal(lean, f"counts{k}") for k, s in enumerate(short))
    return long, short


def short_cap(a, b, component, i):
    return 4 * a[i-1][component] + 2 * b[i-1][component]


def coefficients(long, short):
    finite, paired = [], []
    ordinary_rays = {}
    for kind, column in enumerate(long):
        caps, collisions = {}, {}
        discarded = first = double = 0
        # first and double are convolution states for the unweighted and
        # linearly weighted common-prefix/suffix sums respectively.
        for i in range(2, len(column) + 1):
            wind = 240 * 64**i * F(4, 25)**26 if i >= 13 else F(0)
            collisions[i] = 6 * 5**i + 5 * wind + 16 * double
            if i == len(column):
                break
            ray = column[i] - discarded
            assert ray >= 0
            if kind == 0:
                if i <= 11:
                    ray = min(ray, short_cap(short[0], short[1], 0, i))
                ordinary_rays[i] = ray
            else:
                ray = min(ray, ordinary_rays[i])
                if kind == 1 and i <= 10:
                    ray = min(ray, short_cap(short[2], short[3], 0, i))
            caps[i] = min(ray + wind, collisions[i])
            flats = 4 if i % (4 if kind == 1 else 2) == 0 else 0
            sixes = (168 if kind == 0 or i % 6 == 0 else 24) if i % 3 == 0 else 0
            discarded = 5 * discarded + 4 * (flats + sixes)
            first = 5 * first + ray
            double = 5 * double + first
        finite.append(caps)
        paired.append(collisions)
    assert [f[3] for f in finite] == [168, 24, 36]
    peaks = {i: short_cap(short[2], short[3], 1, i) for i in range(4, 11)}
    return finite, paired, peaks


def subtotal(coeffs, s):
    """Horner evaluation in s=x^2, including absent low powers."""
    value = F(0)
    for i in range(max(coeffs), -1, -1):
        value = s * value + coeffs.get(i, 0)
    return value


def columns(tables, x, middle, marked=None):
    finite, paired, peaks = tables
    s = x*x
    end = [paired[k][r] * s**r * middle for k, r in enumerate((29, 24, 24))]
    if marked is not None:
        end[1] = marked
    u = 2 * (subtotal(finite[0], s) + end[0]) - 48*s**3
    z = 2 * (subtotal(finite[1], s) + end[1])
    c = min(u, 2 * (subtotal(finite[2], s) + end[2]) - 48*s**3)
    last = dict(peaks)
    last.update({i: paired[1][i] for i in range(11, 24)})
    h = 4 * (subtotal(last, s) + end[1])
    residue = {i: min(finite[0][i] - 24*(i == 3), paired[2][i]) for i in range(2, 24)}
    j = min(u, 2 * (subtotal(residue, s) + end[2]))
    return u, z, c, h, j


def price_parts(x, cols):
    u, z, c, h, j = cols
    assert 0 <= 2*u < 1 and 8*x*x < 1
    chain = u * (h + 32*x**6) / (1-2*u)
    extra = 4*x**4 * (1-8*x*x) * (c + 2*u*j/(1-2*u))
    return z, chain, extra


def bessel_upper(b):
    value = b/12
    for denominator in (10, 8, 6, 4):
        value = b/(denominator + b*value)
    return value


def ceiling(x):
    h = 4*bessel_upper(BETA)**6
    f = 4*x**6
    def at(rho):
        saving = F(49,10)*(h+rho*f) + F(77,20)*(h+f)
        return (x/R_LO - 1 + saving)/(2 + F(7,10)*(1+rho))
    return max(at(RHO_MIN), at(F(1)))


def witness_checks(tables):
    for row, x, c, rho, pending, birth in (
        (2178, F(199876962,10**9), F(4700771602,10**12), F(687,1000), F(137,100), F(21,1000)),
        (2182, F(200071898,10**9), F(4783242978,10**12), F(68502,10**5), F(1023,1000), F(22417,10**6)),
    ):
        w = 25*x*x
        t = 1 - birth/(pending+1/(1-rho))
        q = w*t*t
        assert 0 < q < 1
        base = sum(w**k for k in range(5))
        full = base + w**5/(1-q)
        common = sum(price_parts(x, columns(tables, x, full)))
        margin = c - x**14 - common
        enclosure(f"{row} common-tail witness slack", margin, 16)
        if row == 2178:
            assert F(1,10**12) < margin < F(2,10**12)
        else:
            z = F(2101,10**4)
            trunc = base + w**5 * sum(q**k for k in range(166))
            marked = tables[1][1][24]*x**48*trunc + 6*z*489*(x/z)**390
            hybrid = sum(price_parts(x, columns(tables, x, full, marked)))
            hybrid_slack = c-x**14-hybrid
            assert margin < 0 < hybrid_slack
            enclosure("2182 split-tail witness slack", hybrid_slack, 16)


def grid_checks(tables, lean):
    grid = [tuple(map(F, line.split())) for line in (FABLE/"grid.txt").read_text().splitlines()]
    embedded = []
    for k, n in enumerate((7, 7, 7, 6)):
        line = next(s for s in lean.splitlines() if s.startswith(f"def grid{k} :"))
        nums = list(map(F, re.findall(r"\((\d+/\d+) : Rat\)", line)))
        assert len(nums) == 2*n
        embedded.extend(zip(nums[::2], nums[1::2]))
    assert grid == embedded and len(grid) == 27
    assert grid[0][0] == R_LO and grid[-1][1] == F(215191,10**6)
    assert all(b == a2 for (_, b), (a2, _) in zip(grid, grid[1:]))
    margins, left_only = [], []
    for a, b in grid:
        assert a < b and 12*b*b < 1
        p = sum(price_parts(a, columns(tables, a, 1)))
        margins.append(p - ceiling(b))
        left_only.append(p - ceiling(a))
        assert margins[-1] > 0
        memory_check()
    pole = 2*columns(tables, grid[-1][1], 1)[0]
    assert pole >= 1
    for label, values in [("interval", margins), ("same-left-point", left_only)]:
        i = values.index(min(values))
        enclosure(f"minimum {label} slack (interval {i+1}, left {grid[i][0]})", values[i])
    enclosure("2U at the right end", pole)


def diagnostic_checks(tables):
    s = F(2105, 10000)
    for x, sign in ((F(21,100),-1), (F(21005,10**5),1), (F(21243,10**5),1), (F(2125,10**4),-1), (s,1)):
        slack = ceiling(x)-sum(price_parts(x, columns(tables, x, 0)))
        assert slack * sign > 0
    slack0 = None
    for middle in (0, 1):
        cols = columns(tables, s, middle)
        parts = price_parts(s, cols)
        for label, value in zip(("U","Z","chain","residue","total"), (cols[0], *parts, sum(parts))):
            enclosure(f"0.2105 T={middle} {label}", value)
        if middle == 0:
            slack0 = ceiling(s)-sum(parts)
            before = sum(parts)
        else:
            increase = sum(parts)-before
    assert 0 < slack0 < F(3,10**4) and increase > F(4,10**4)
    enclosure("0.2105 relaxed room", ceiling(s))
    enclosure("0.2105 zero-tail slack", slack0)
    enclosure("0.2105 cost of one unit", increase)

    for x, sign in ((R_LO,-1),(F(21,100),-1),(s,-1),(F(2107,10000),1)):
        square = 2*(F(964,1000)*(x+x**3)+F(617,1000)*x*x+x**4)/(1-x**4)
        ratio = square*(1+4*x/(1-x))
        assert (ratio-1)*sign > 0
        enclosure(f"formal patch ratio x={x}", ratio)
        bias = (1+x**6)/((1+x*x)*(1+x**4))
        pair = bias*bias+(1-bias)**2
        print("  fixed adjacent factors valid at this x (one, two):",
              bias**144 <= F(964,1000)**169, pair**144 <= F(964,1000)**338)
        if x == R_LO:
            assert bias > F(45,47) and pair > F(2029,2209)
            assert F(2029,2209)**3 > F(774,1000) > F(241,250)**7
            assert F(144,169) < F(6,7) and pair**144 > F(964,1000)**338


def piece_checks():
    z, v, b, delta = F(2366,10000), F(2318,10000), F(1,50), F(1,88)
    eta = F(999,1000)
    q = eta*v/F(21,100)
    assert (z/F(6,25))**13 < F(5,6) and v/(1-b) <= z
    assert 0 < delta <= 1 and delta*(6*z+6*z*z) < b
    assert 5*(1+BETA**2/24)**2 <= (203*delta)**2
    assert q**15 >= 4 and q**55 >= 203 and q**46 >= 88 == 1/delta
    assert 2*999**1000 <= 1000**1000 and b/2**15 < F(1,10**6)
    print("pieceSector: q =", q, "and tail at N=15000 bounded by", b/2**15)


def main():
    lean = (FABLE/"Walk85c.lean").read_text()
    tables = coefficients(*load_tables(lean))
    assert R_LO == F(2040,9889) < bessel_upper(BETA) < F(2064,10**4)
    assert RHO_MIN == F(9889,14400) < F(687,1000)
    print("rLo, rHi, rhoMin:", R_LO, bessel_upper(BETA), RHO_MIN)
    witness_checks(tables)
    grid_checks(tables, lean)
    diagnostic_checks(tables)
    piece_checks()
    memory_check()
    print("All exact rational checks passed.")


if __name__ == "__main__":
    main()
