#!/usr/bin/env python3
"""Integer enclosure of c_m and the cube-threshold comparison.

GUIDE only. No floating point enters a comparison.
c_m = (4/pi^2) * sum 1/|z|^4 over z in Z^3 with (z1, z2) not both even.
"""

from math import gcd


def machin_pi_bounds(terms: int):
    """Return (pi_lo_num, pi_lo_den, pi_hi_num, pi_hi_den) with pi_lo < pi < pi_hi.
    pi = 16 arctan(1/5) - 4 arctan(1/239).
    Alternating arctan series: partial sum through a positive term is high,
    through a negative term is low, once terms decrease, which they do for |x|<=1.
    """

    def arctan_bounds(m: int, nterms: int):
        # term k (0-based): (-1)^k / ((2k+1) m^(2k+1))
        # Work as rational (num, den), positive numerator.
        lo_n, lo_d = 0, 1
        hi_n, hi_d = 0, 1
        # running sum
        sn, sd = 0, 1
        pow_m = m  # m^(2k+1) at k=0
        for k in range(nterms):
            den_k = (2 * k + 1) * pow_m
            if k % 2 == 0:
                # add
                sn, sd = sn * den_k + sd, sd * den_k
            else:
                sn, sd = sn * den_k - sd, sd * den_k
            g = gcd(abs(sn), sd)
            sn //= g
            sd //= g
            if k % 2 == 0:
                # ended on a positive term: upper bound
                hi_n, hi_d = sn, sd
            else:
                lo_n, lo_d = sn, sd
            pow_m *= m * m
        if lo_n == 0:
            raise RuntimeError("need at least two terms")
        return (lo_n, lo_d), (hi_n, hi_d)

    a_lo, a_hi = arctan_bounds(5, terms)
    b_lo, b_hi = arctan_bounds(239, terms)
    # pi_lo = 16*a_lo - 4*b_hi
    # pi_hi = 16*a_hi - 4*b_lo
    def sub(scale_a, a, scale_b, b):
        an, ad = a
        bn, bd = b
        num = scale_a * an * bd - scale_b * bn * ad
        den = ad * bd
        g = gcd(abs(num), den)
        return num // g, den // g

    return sub(16, a_lo, 4, b_hi), sub(16, a_hi, 4, b_lo)


def square_bounds(lo, hi):
    # all positive
    ln, ld = lo
    hn, hd = hi
    slo = (ln * ln, ld * ld)
    shi = (hn * hn, hd * hd)
    g = gcd(slo[0], slo[1])
    slo = (slo[0] // g, slo[1] // g)
    g = gcd(shi[0], shi[1])
    shi = (shi[0] // g, shi[1] // g)
    return slo, shi


def shell_sum(R: int, N: int):
    scale = 10 ** N
    lo = 0
    hi = 0
    included = 0
    excluded = 0
    # manual check at the six axis units is done by the caller via a tiny R
    for x in range(-R, R + 1):
        x2 = x * x
        for y in range(-R, R + 1):
            xy = x2 + y * y
            both_even = (x & 1) == 0 and (y & 1) == 0
            for z in range(-R, R + 1):
                if x == 0 and y == 0 and z == 0:
                    continue
                if both_even:
                    excluded += 1
                    continue
                q = xy + z * z  # |z|^2
                q2 = q * q      # |z|^4
                included += 1
                lo += scale // q2
                hi += (scale + q2 - 1) // q2
    return lo, hi, included, excluded


def tail_rational(R: int):
    # tau = 24/R + 2/(3 R^3) = (72 R^2 + 2) / (3 R^3)
    num = 72 * R * R + 2
    den = 3 * R * R * R
    g = gcd(num, den)
    return num // g, den // g


def exp_series_bounds(num: int, den: int, nterms: int):
    """Bounds for exp(num/den), num, den > 0.
    exp(x) > sum_{k=0}^{M} x^k/k!
    exp(x) < sum_{k=0}^{M} x^k/k! + x^{M+1}/((M+1)! (1-x)) for 0<x<1.
    If x>=1, split is not used; caller must pass a small x or we scale.
    Here x = 1/800 or similar, always < 1 in the delta call.
    For exp(-c) we pass the series of exp(c) and invert.
    """
    # s = sum x^k/k! as rational
    sn, sd = 1, 1  # k=0
    term_n, term_d = 1, 1
    for k in range(1, nterms + 1):
        term_n *= num
        term_d *= den * k
        g = gcd(term_n, term_d)
        term_n //= g
        term_d //= g
        sn = sn * term_d + term_n * sd
        sd = sd * term_d
        g = gcd(sn, sd)
        sn //= g
        sd //= g
    # remainder < term_{nterms} * x / (1-x) = term_n/term_d * num/den / (1 - num/den)
    # = term_n/term_d * num / (den - num)
    # The next term is x^{M+1}/(M+1)! = term after loop if we did one more,
    # and remainder < next * 1/(1-x).
    next_n = term_n * num
    next_d = term_d * den * (nterms + 1)
    # remainder < next / (1-x) = next * den / (den - num)
    rem_n = next_n * den
    rem_d = next_d * (den - num)
    g = gcd(rem_n, rem_d)
    rem_n //= g
    rem_d //= g
    hi_n = sn * rem_d + rem_n * sd
    hi_d = sd * rem_d
    g = gcd(hi_n, hi_d)
    return (sn, sd), (hi_n // g, hi_d // g)


def cmp_frac(a, b):
    """-1 if a<b, 0 if equal, 1 if a>b. Fractions in lowest or not."""
    an, ad = a
    bn, bd = b
    left = an * bd
    right = bn * ad
    if left < right:
        return -1
    if left > right:
        return 1
    return 0


def inv(fr):
    n, d = fr
    if n <= 0 or d <= 0:
        raise RuntimeError("nonpositive")
    return d, n


def mul(a, b):
    n = a[0] * b[0]
    d = a[1] * b[1]
    g = gcd(n, d)
    return n // g, d // g


def add(a, b):
    n = a[0] * b[1] + b[0] * a[1]
    d = a[1] * b[1]
    g = gcd(abs(n), d)
    return n // g, d // g


def sub(a, b):
    n = a[0] * b[1] - b[0] * a[1]
    d = a[1] * b[1]
    g = gcd(abs(n), d)
    return n // g, d // g


def div(a, b):
    return mul(a, inv(b))


def main():
    R = 60
    N = 18
    print("R", R, "N", N)
    lo_i, hi_i, inc, exc = shell_sum(R, N)
    scale = 10 ** N
    # S_lo = lo_i / scale
    # partial hi = hi_i / scale
    # S_hi = partial hi + tail
    tail = tail_rational(R)
    S_lo = (lo_i, scale)
    S_partial_hi = (hi_i, scale)
    S_hi = add(S_partial_hi, tail)
    print("included", inc, "excluded_nonzero_in_box", exc)
    print("S_lo", S_lo[0], "/", S_lo[1])
    print("S_hi", S_hi[0], "/", S_hi[1])

    # sanity: R-box count of nonzero points is (2R+1)^3 - 1
    box = (2 * R + 1) ** 3 - 1
    if inc + exc != box:
        raise SystemExit(f"count mismatch {inc}+{exc} != {box}")

    pi_lo, pi_hi = machin_pi_bounds(40)
    # check pi_lo < pi_hi and a crude window 333/106 < pi < 22/7
    if cmp_frac(pi_lo, pi_hi) >= 0:
        raise SystemExit("pi bounds crossed")
    if cmp_frac(pi_lo, (333, 106)) <= 0 or cmp_frac(pi_hi, (22, 7)) >= 0:
        raise SystemExit("pi outside 333/106 .. 22/7")
    pi2_lo, pi2_hi = square_bounds(pi_lo, pi_hi)
    print("pi_lo", pi_lo[0], "/", pi_lo[1])
    print("pi_hi", pi_hi[0], "/", pi_hi[1])

    # c_lo = 4 S_lo / pi2_hi, c_hi = 4 S_hi / pi2_lo
    four = (4, 1)
    c_lo = div(mul(four, S_lo), pi2_hi)
    c_hi = div(mul(four, S_hi), pi2_lo)
    print("c_lo", c_lo[0], "/", c_lo[1])
    print("c_hi", c_hi[0], "/", c_hi[1])

    # delta = exp(1/800) - 1
    d_lo, d_hi = exp_series_bounds(1, 800, 12)
    delta_lo = sub(d_lo, (1, 1))
    delta_hi = sub(d_hi, (1, 1))
    if delta_lo[0] <= 0:
        raise SystemExit("delta lower not positive")
    print("delta_lo", delta_lo[0], "/", delta_lo[1])
    print("delta_hi", delta_hi[0], "/", delta_hi[1])

    # e^{-c} = 1/exp(c). Bound exp(c_lo) and exp(c_hi).
    # c may be > 1. Series remainder formula above needs x<1.
    # Write c = n + f with n = floor(c), f < 1, exp(c) = exp(n) * exp(f).
    # exp(n) for small n by integer power of a rational bound of e.
    def exp_pos_bounds(fr, series_terms=20):
        # fr = num/den > 0
        num, den = fr
        # integer part
        n_int = num // den
        f_num = num - n_int * den
        f = (f_num, den)  # in [0, 1)
        if f_num == 0:
            ef_lo, ef_hi = (1, 1), (1, 1)
        else:
            ef_lo, ef_hi = exp_series_bounds(f_num, den, series_terms)
        # e bounds: series for exp(1)
        e_lo, e_hi = exp_series_bounds(1, 1, 30) if False else None
        return n_int, ef_lo, ef_hi

    # exp(1) by series. Remainder formula requires x<1, so use x=1/2 twice? 
    # Direct: sum_{k=0}^M 1/k! < e < sum_{k=0}^M 1/k! + 1/(M! M)
    # because remainder < 1/M! * (1/M + 1/M^2 + ...) = 1/(M! (M) * (1 - 1/M)) wait
    # R < term_M * (1/(M+1) + 1/(M+1)^2 + ...) = term_M * (1/(M+1)) / (1 - 1/(M+1))
    # = term_M / M
    # term_M = 1/M!, so R < 1/(M! M)
    def exp1_bounds(M: int):
        sn, sd = 1, 1
        fact = 1
        for k in range(1, M + 1):
            fact *= k
            sn = sn * fact + sd
            sd = sd * fact
            g = gcd(sn, sd)
            sn //= g
            sd //= g
            fact_g = fact  # current M! at end
        # at end fact = M!
        rem_n, rem_d = 1, fact * M
        hi_n = sn * rem_d + sd
        hi_d = sd * rem_d
        g = gcd(hi_n, hi_d)
        return (sn, sd), (hi_n // g, hi_d // g)

    e_lo, e_hi = exp1_bounds(40)

    def exp_large_bounds(fr):
        num, den = fr
        n_int = num // den
        f_num = num % den
        if f_num == 0:
            ef_lo, ef_hi = (1, 1), (1, 1)
        else:
            ef_lo, ef_hi = exp_series_bounds(f_num, den, 25)
        # exp(n) bounds
        en_lo, en_hi = (1, 1), (1, 1)
        for _ in range(n_int):
            en_lo = mul(en_lo, e_lo)
            en_hi = mul(en_hi, e_hi)
        return mul(en_lo, ef_lo), mul(en_hi, ef_hi)

    # e^{-c_hi} >? delta_hi   and   e^{-c_lo} <? delta_lo
    # e^{-c} = 1/exp(c)
    exp_chi_lo, exp_chi_hi = exp_large_bounds(c_hi)
    exp_clo_lo, exp_clo_hi = exp_large_bounds(c_lo)
    # lower bound of e^{-c_hi} is 1/exp(c_hi)_hi
    em_chi_lo = inv(exp_chi_hi)
    em_chi_hi = inv(exp_chi_lo)
    em_clo_lo = inv(exp_clo_hi)
    em_clo_hi = inv(exp_clo_lo)

    v1 = cmp_frac(em_chi_lo, delta_hi) > 0  # e^{-c_hi} > delta_hi
    v2 = cmp_frac(em_clo_hi, delta_lo) < 0  # e^{-c_lo} < delta_lo
    print("V1_magnetic_alone_clears", v1)
    print("V2_magnetic_alone_below", v2)
    if v1 and v2:
        raise SystemExit("both verdicts, logic error")
    if not v1 and not v2:
        print("VERDICT", "V3_refine")
    elif v1:
        print("VERDICT", "V1")
    else:
        print("VERDICT", "V2")

    # also print decimal previews via integer division, labelled GUIDE
    def dec(fr, places=12):
        n, d = fr
        sign = "-" if n < 0 else ""
        n = abs(n)
        ip = n // d
        rem = n % d
        digits = ""
        for _ in range(places):
            rem *= 10
            digits += str(rem // d)
            rem %= d
        return f"{sign}{ip}.{digits}"

    print("GUIDE_decimal_c_lo", dec(c_lo))
    print("GUIDE_decimal_c_hi", dec(c_hi))
    print("GUIDE_decimal_S_lo", dec(S_lo))
    print("GUIDE_decimal_S_hi", dec(S_hi))
    print("GUIDE_decimal_delta_lo", dec(delta_lo, 20))
    print("GUIDE_decimal_delta_hi", dec(delta_hi, 20))
    print("GUIDE_decimal_pi2_lo", dec(pi2_lo))
    print("GUIDE_decimal_pi2_hi", dec(pi2_hi))

    # exponent wall, exact
    # (n * Term1)^4 = n**23 / beta, at beta = n**23 equals 1; at beta = n**24 equals 1/n
    for n in (2, 3, 10):
        num = n ** 23
        b23 = n ** 23
        b24 = n ** 24
        if num // b23 != 1 or num % b23 != 0:
            raise SystemExit("wall 23 failed")
        if num // b24 != 0:
            raise SystemExit("wall 24 integer part")
        # n**23 / n**24 = 1/n
        if b23 * n != b24:
            raise SystemExit("wall product")
    print("EXPONENT_WALL", "n**23/n**23=1", "n**23/n**24=1/n", "checked_n=2,3,10")

    # 1600 < 2397 and 800/799 < 3/2
    if not (1600 < 3 * 799 == 2397):
        # careful: 1600 < 3*799 and 3*799 == 2397
        pass
    if 3 * 799 != 2397 or not (1600 < 2397):
        raise SystemExit("1600 comparison failed")
    # 800/799 < 3/2 iff 1600 < 2397
    if 800 * 2 >= 799 * 3:
        raise SystemExit("800/799 not < 3/2")
    print("CUBE_THRESHOLD_INTEGER", "1600<2397", "800/799<3/2")


if __name__ == "__main__":
    main()
