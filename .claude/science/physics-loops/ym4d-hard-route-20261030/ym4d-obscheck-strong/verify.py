"""Row 2022 finite comparisons. Run with python3 -I verify.py."""

from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from math import comb, factorial
from pathlib import Path
import resource
import runpy
import sys


RADIX = 2**2048


def check(condition, name):
    if not condition:
        raise ValueError(name)


def check_memory():
    # Darwin reports bytes, Linux KiB. All jobs here are single-process.
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform.startswith("linux"):
        peak *= 1024
    check(peak < 2 * 1024**3, "RSS limit")


def convolve(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        check_memory()
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def head(n):
    # First path: signed rational coefficients from the binomial formula.
    coeff = [Q((-8)**j * comb(2*j, j), factorial(j)) for j in range(n + 1)]
    cube = convolve(convolve(coeff, coeff), coeff)
    direct = 32 * sum(c / (j + 1) for j, c in enumerate(cube))

    # Second path: unsigned scaled coefficients by recurrence, one integer cube.
    scale = factorial(n)
    digits = [scale]
    for j in range(n):
        a, rem = divmod(digits[-1] * 16 * (2*j + 1), (j + 1)**2)
        check(rem == 0, "nonintegral scaled coefficient")
        digits.append(a)
    check(sum(digits)**3 < RADIX, "cube has a carry")
    packed = 0
    for a in reversed(digits):
        packed = packed * RADIX + a
    packed = packed**3
    common = factorial(3*n + 1)
    num = 0
    for j in range(3*n + 1):
        packed, digit = divmod(packed, RADIX)
        num += (-1)**j * digit * (common // (j + 1))
    check(packed == 0, "surplus cube digits")
    check(direct == Q(32*num, common * scale**3), "head implementations disagree")
    return direct


def atan_bounds(inverse, pairs):
    lo = sum(Q((-1)**j, (2*j + 1) * inverse**(2*j + 1)) for j in range(2*pairs))
    return lo, lo + Q(1, (4*pairs + 1) * inverse**(4*pairs + 1))


def tail():
    lo5, hi5 = atan_bounds(5, 6)
    lo239, hi239 = atan_bounds(239, 2)
    lo_pi, hi_pi = Q(314159, 100000), Q(314160, 100000)
    check(lo_pi < 16*lo5 - 4*hi239 <= 16*hi5 - 4*lo239 < hi_pi, "Machin endpoints")
    check(8**16 > 5000000 * 3**16, "exponential bound")
    # Bound (2*pi)^(3/2) by squaring positive endpoints.
    c_lo, c_hi = Q(157495, 10000), Q(157498, 10000)
    check(0 < c_lo**2 < (2*lo_pi)**3 < (2*hi_pi)**3 < c_hi**2, "tail denominator")

    def numerator(digits):
        coeff = [Q(d, 512) for d in digits]
        cube = convolve(convolve(coeff, coeff), coeff)
        return sum(c / ((2*j + 1)*16**j) for j, c in enumerate(cube))

    lower = numerator([512, 64, 36]) / c_hi - Q(3, 1280 * 5000000)
    upper = numerator([512, 64, 36, 75]) / c_lo + Q(1, 4 * 5000000)
    return lower, upper


def decimals(lower, upper, places=12):
    scale = 10**places
    def fixed(n):
        units, parts = divmod(n, scale)
        return f"{units}.{parts:0{places}d}"
    return f"[{fixed(lower * scale // 1)}, {fixed(-(-upper * scale // 1))}]"


def path_test():
    # Use the cited recount, including its 40 downward-rounded iterations.
    # Its last display calls float only to format results. Bind that name to
    # Fraction, so the display and the calculation both use exact rationals.
    source = Path(__file__).resolve().parents[1] / "strong-planar-check-opus/obstruction_0p5466.py"
    with redirect_stdout(StringIO()):
        data = runpy.run_path(str(source), init_globals={"float": Q})
    for name, (required, counted) in data["claims"].items():
        check(len(required) == len(counted), name)
        check(all(a <= b for a, b in zip(required, counted)), name)
        print(f"{name}: PASS")
    check(all(a <= b for a, b in zip(data["no_max"], [0, 1, 2, 10, 12, 48, 192])),
          "normal loss at one displacement")
    check(data["no_tot"][6] - data["no_max"][6] >= 390, "improved six-edge normal floor")
    print("normal displacement upper bounds and improved six-edge floor: PASS")
    q = data["q"]
    check(data["need"] > 0 and data["H"] < 1 and q > Q(10004, 10000), "path recursion")
    print(f"path ratio = {q} > 10004/10000")


def main():
    if not __debug__:
        raise RuntimeError("the cited recount needs assertions enabled")
    check(Q(9, 10)**2 + Q(1, 10)**2 == Q(41, 50) > Q(457, 625), "purity")
    check(1 - (6*Q(11, 25))**2/24 == Q(887, 1250), "chord floor")
    cover = 3*2*8**2 + 3*9*8
    charged = 3*2*(2*8**2 + 4*8) + 3*9*(4*8 + 2)
    check((cover, charged) == (600, 1878), "block counts")
    check(Q(3, 10) * charged / cover == Q(939, 1000) < 1, "block ratio")
    check(2**(2*(3*6**2) + 1) > 10**65, "dense dimension")
    print("purity = 41/50 > 457/625; floor = 887/1250")
    print("cover = 600; charged = 1878; ratio = 939/1000 < 1; 2^217 > 10^65")

    h_lo, h_hi = head(109), head(110)
    t_lo, t_hi = tail()
    scale = 10**15
    check(946920913968531 < h_lo * scale <= h_hi * scale < 946920913968532, "head margins")
    check(64001818872462 < t_lo * scale <= t_hi * scale < 64004073855972, "tail margins")
    lower, upper = h_lo + t_lo, h_hi + t_hi
    check(Q(101092, 100000) < lower < upper < Q(101093, 100000), "Watson enclosure")
    check(Q(1010922732840, 10**12) < lower < upper < Q(1010924987825, 10**12),
          "reported row 2022 enclosure")
    print("head (direct = packed at each degree):", decimals(h_lo, h_hi, 15))
    print("tail:", decimals(t_lo, t_hi, 15))
    print("Watson:", decimals(lower, upper))
    path_test()


if __name__ == "__main__":
    main()
    check_memory()
