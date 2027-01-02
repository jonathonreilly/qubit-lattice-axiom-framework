"""Row 2024, item W5: exact rational arithmetic behind row 1883's decision.

Reads the 48-point group sums (read only), re-adds them, forms [L, H], and
compares with rational bounds on c = 11 log 3 / (3 pi^2). No floats are used
in any comparison. Floats are printed only as labels.

It also prints the margins that show which inputs the decision depends on:
the window that b_ch must hit for a pass, the factor on b_ch that would flip
the verdict, the geodesic-parent reading (b^0 - 100/243), and the CURV-L
entry bracket.

Usage: python3 -I -B w5_exact.py <path to row1883-midpoint48.tsv>
"""
from fractions import Fraction as F
import sys


def log3_bounds(n):
    # log 3 = 2 artanh(1/2) = sum_{j>=0} 4^{-j}/(2j+1); all terms positive.
    s = sum(F(1, 4**j * (2*j+1)) for j in range(n))
    tail = F(4, 3) * F(1, 4**n * (2*n+1))  # geometric bound on the rest
    return s, s + tail


def atan_bounds(v, n):
    # arctan(1/v) alternating series; partial sum to an odd count of terms
    # (last term negative) is a lower bound, adding the next is an upper bound.
    terms = [F((-1)**j, (2*j+1) * v**(2*j+1)) for j in range(2*n)]
    lo = sum(terms)                     # ends with a negative term
    hi = lo + F(1, (4*n+1) * v**(4*n+1))
    assert lo < hi
    return lo, hi


def pi_bounds(n):
    a_lo, a_hi = atan_bounds(5, n)
    b_lo, b_hi = atan_bounds(239, n)
    return 16*a_lo - 4*b_hi, 16*a_hi - 4*b_lo


def main(path):
    lines = open(path).read().splitlines()
    assert lines[0] == "# row1883 midpoint N=48 signed endpoint units 1e-8"
    count = 24**4
    tot = [0, 0, 0, 0]
    first = 0
    for ln in lines[1:]:
        a, b, cl, cu, nl, nu = map(int, ln.split())
        assert a == first and b == min(a+128, count) and cl <= cu and nl <= nu
        tot = [t+v for t, v in zip(tot, (cl, cu, nl, nu))]
        first = b
    assert first == count and len(lines)-1 == 2592
    d48 = 10**8 * count
    assert d48 == 33177600000000
    assert tot == [17153852442666, 18514391278139, 7858582381347, 7863869217186], tot
    cl, cu, nl, nu = (F(t, d48) for t in tot)
    tail = F(1, 625)
    L = cl + nl - tail
    H = cu + nu + tail
    assert L == F(8319783554671, 11059200000000)
    assert H == F(1057253786213, 1327104000000)
    print("group sums re-added:", tot, "over", d48)
    print("L =", L, "~", float(L), "; H =", H, "~", float(H))

    l3lo, l3hi = log3_bounds(12)
    plo, phi = pi_bounds(6)
    c_lo = 11*l3lo / (3*phi**2)
    c_hi = 11*l3hi / (3*plo**2)
    assert c_lo < c_hi
    print("c in [", float(c_lo), ",", float(c_hi), "] (rational bounds)")
    w_lo, w_hi = c_lo - F(1, 16), c_hi + F(1, 16)

    # 1. The decision.
    assert L > c_hi + F(1, 16)
    print("DECISION: L - (c + 1/16) >", float(L - c_hi - F(1, 16)))
    # Wider variants of row 1860: 5/32 (total budget) and 7/32 (wider chart).
    for k in (F(5, 32), F(7, 32), F(9, 32)):
        print("  L - (c +", k, ") >", float(L - c_hi - k), "positive:", L > c_hi + k)

    # 2. Sufficient finite target (row 1883 L203) with the hand neutral bound.
    assert F(3, 10) - tail + F(239, 1296) > F(5, 12) + F(1, 16)
    assert c_hi < F(5, 12)
    print("charged grid lower end", float(cl), "vs sufficient 3/10")

    # 3. What b_ch would have to be for a pass (two neutral inputs).
    for name, (nlo, nhi) in {"neutral grid": (nl - F(1, 2**44), nu + F(1, 2**44)),
                             "neutral hand (13)": (F(239, 1296), F(20, 81))}.items():
        lo = w_lo - nhi
        hi = w_hi - nlo
        print(f"  pass needs b_ch in [{float(lo):.6f}, {float(hi):.6f}] using {name}")
        # factor lam on the computed charged interval that could land inside
        bch_lo, bch_hi = cl - tail, cu + tail
        lam_lo, lam_hi = lo / bch_hi, hi / bch_lo
        print(f"    a factor lam on b_ch flips the verdict only if lam in "
              f"[{float(lam_lo):.4f}, {float(lam_hi):.4f}]")
        print("    lam = 1/2 inside:", lam_lo <= F(1, 2) <= lam_hi,
              "; lam = 1/4 inside:", lam_lo <= F(1, 4) <= lam_hi)

    # 4. Geodesic parent (row 1868 (6): Wilson minus geodesic = 100/243).
    gL, gH = L - F(100, 243), H - F(100, 243)
    print("geodesic parent b^0 in [", float(gL), ",", float(gH), "]")
    print("  entirely above window:", gL > w_hi, "; entirely below:", gH < w_lo,
          "; inside:", gL >= c_hi - F(1, 16) and gH <= c_lo + F(1, 16))
    print("  -> undecided (overlaps window):", gL < c_hi - F(1, 16) < gH)

    # 5. CURV-L entry bracket c + 100/243 +- 1/16.
    e_lo, e_hi = c_lo + F(100, 243) - F(1, 16), c_hi + F(100, 243) + F(1, 16)
    print("CURV-L bracket within [", float(e_lo), ",", float(e_hi), "]")
    print("  L below bracket lower edge:", L < c_lo + F(100, 243) - F(1, 16),
          "; H inside:", H < e_lo + F(1, 8))

    # 6. Truncation arithmetic of row 1883 (as corrected by check 1903).
    MX = 7800000
    S = 248*(1040000000*MX**2 + 99000*MX) + F(4, 9)
    assert 8*S / (2**96 - 1) < F(1, 625)
    assert 5000*(248*(1040000000*MX**2 + 99000*MX) + 1) < 79*10**27 < 2**96 - 1
    assert (17*1650+3840)**2 + 2*1650*4480 < 1040000000
    print("truncation: 8 S/(2^96-1) / (1/625) =", float(8*S/(2**96-1)*625))
    print("ALL ASSERTIONS PASSED")


if __name__ == "__main__":
    main(sys.argv[1])
