#!/usr/bin/env python3
"""Row 2438 (cmtex-slab-check). Exact integer counts of cyclically non-backtracking
closed walks on the torus (Z/L)^3, L = 8, by three data paths, and exact rational
receipts for the series bound of the Haar control.

Path A: transfer count on states (position, last direction) with the FIRST direction
        marked; a closed walk is kept when its last step is not the reverse of its
        first step.  N_k/512 = sum over first directions.
Path B: Ihara-Bass spectrum: N_k = sum_p (alpha_p^k + beta_p^k) + (|E|-|V|)(1+(-1)^k),
        alpha_p + beta_p = lambda_p, alpha_p beta_p = 5, exact in Z[sqrt 2].
Path C: depth-first enumeration of walks from the origin (k <= 8).

Everything is integer or Fraction arithmetic. No floating point enters a decision;
floats are printed for reading only.
"""
import sys, json, resource
from fractions import Fraction as Fr
from math import factorial

L = 8
DIRS = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
OPP = [1, 0, 3, 2, 5, 4]


def idx(x, y, z):
    return (x % L) * L * L + (y % L) * L + (z % L)


NB = [[0] * 6 for _ in range(L ** 3)]
for x in range(L):
    for y in range(L):
        for z in range(L):
            for d, (a, b, c) in enumerate(DIRS):
                NB[idx(x, y, z)][d] = idx(x + a, y + b, z + c)


def path_A(kmax):
    """per-site counts N_k/512 for k = 1..kmax, plus the same with the
    cyclic condition dropped (diagonal of the non-backtracking matrix B_k)."""
    cyc = [0] * (kmax + 1)
    diag = [0] * (kmax + 1)
    origin = 0
    for d1 in range(6):
        cur = {}
        cur[(NB[origin][d1], d1)] = 1
        for k in range(1, kmax + 1):
            # cur holds walks of length k
            for dk in range(6):
                c = cur.get((origin, dk), 0)
                if c:
                    diag[k] += c
                    if dk != OPP[d1]:
                        cyc[k] += c
            if k == kmax:
                break
            nxt = {}
            for (p, last), c in cur.items():
                for d in range(6):
                    if d == OPP[last]:
                        continue
                    key = (NB[p][d], d)
                    nxt[key] = nxt.get(key, 0) + c
            cur = nxt
    return cyc, diag


class Z2:
    """a + b sqrt(2), integers."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = a
        self.b = b

    def __add__(self, o):
        return Z2(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return Z2(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        return Z2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def scale(self, m):
        return Z2(self.a * m, self.b * m)


TWOCOS = [Z2(2), Z2(0, 1), Z2(0), Z2(0, -1), Z2(-2), Z2(0, -1), Z2(0), Z2(0, 1)]


def path_B(kmax):
    V, E = L ** 3, 3 * L ** 3
    tot = [Z2(0) for _ in range(kmax + 1)]
    for p1 in range(L):
        for p2 in range(L):
            for p3 in range(L):
                lam = TWOCOS[p1] + TWOCOS[p2] + TWOCOS[p3]
                t0, t1 = Z2(2), lam
                tot[0] = tot[0] + t0
                if kmax >= 1:
                    tot[1] = tot[1] + t1
                for k in range(2, kmax + 1):
                    t0, t1 = t1, lam * t1 - t0.scale(5)
                    tot[k] = tot[k] + t1
    out = [None] * (kmax + 1)
    for k in range(kmax + 1):
        assert tot[k].b == 0
        out[k] = tot[k].a + (E - V) * (1 + (-1) ** k)
    return out  # whole-torus N_k


def path_C(k):
    """DFS from the origin; returns per-site cyclically NB closed walk count."""
    origin = 0
    count = 0

    def rec(p, last, first, steps):
        nonlocal count
        if steps == k:
            if p == origin and last != OPP[first]:
                count += 1
            return
        for d in range(6):
            if d == OPP[last]:
                continue
            rec(NB[p][d], d, first, steps + 1)

    for d1 in range(6):
        rec(NB[origin][d1], d1, d1, 1)
    return count


def main():
    KMAX = 40
    cyc, diag = path_A(KMAX)
    NB_tot = path_B(KMAX)
    res = {"L": L, "per_site_cyclic_A": cyc, "per_site_diagBk_A": diag,
           "torus_total_B": NB_tot}
    print("k  N_k/512 (A)            N_k (B)/512     6*5^(k-2)   A==B")
    okAB = True
    for k in range(1, KMAX + 1):
        same = (512 * cyc[k] == NB_tot[k])
        okAB = okAB and same
        if k <= 16 or k % 8 == 0:
            print(k, cyc[k], Fr(NB_tot[k], 512), 6 * 5 ** (k - 2) if k >= 2 else "-", same)
    print("paths A and B agree for k <= %d: %s" % (KMAX, okAB))
    for k in (4, 6, 8):
        c = path_C(k)
        print("path C: k=%d per-site count %d (A: %d)" % (k, c, cyc[k]))
        assert c == cyc[k]
    assert cyc[2] == 0 and cyc[4] == 24 and cyc[6] == 264 and diag[6] == 360
    assert all(cyc[k] == 0 for k in range(1, KMAX + 1, 2))
    assert all(cyc[k] <= 6 * 5 ** (k - 2) for k in range(2, KMAX + 1))
    print("checks: N_2=0, N_4/512=24, N_6/512=264, diag B_6=360, odd k zero, N_k/512<=6*5^(k-2): ok")

    # ---- exact rational receipts -------------------------------------------------
    s = Fr(17, 20)
    z = s * s / 8
    assert z == Fr(289, 3200)
    a = 3 * 512 * z ** 4
    t6 = Fr(512 * 264, 12) * z ** 6
    w = 5 * z
    tail8 = Fr(512 * 6, 25) * w ** 8 / (16 * (1 - w * w))
    Sub = a + t6 + tail8
    print("a      =", float(a), " 1/10 < a < 103/1000:", Fr(1, 10) < a < Fr(103, 1000))
    print("t6     =", float(t6), " < 7/1000:", t6 < Fr(7, 1000))
    print("tail8  =", float(tail8), " < 17/1000:", tail8 < Fr(17, 1000))
    print("S bound=", float(Sub), " < 127/1000:", Sub < Fr(127, 1000))
    S0 = Fr(127, 1000)
    fin = S0 + S0 * S0 / (2 * (1 - S0)) - Fr(3, 4) * Fr(1, 10)
    print("final  =", fin, float(fin), " == 106921/1746000:", fin == Fr(106921, 1746000),
          " < 1/16:", fin < Fr(1, 16))
    # sharper: exact partial sums of S with the 6*5^(k-2) tail after K
    for K in (6, 8, 12, 20, 40):
        Sp = sum(Fr(512 * cyc[k], 2 * k) * z ** k for k in range(4, K + 1, 2))
        tl = Fr(512 * 6, 25) * w ** (K + 2) / (2 * (K + 2) * (1 - w * w))
        Sx = Sp + tl
        # e^S - 1 <= S + S^2/(2(1-S))
        up = Sx + Sx * Sx / (2 * (1 - Sx)) - Fr(3, 4) * a
        print("K=%2d  S_partial=%.12f  tail<=%.3e  S<=%.12f  bound e^S-1-3a/4 <= %.10f"
              % (K, float(Sp), float(tl), float(Sx), float(up)))
        res["S_upper_K%d" % K] = [str(Sx), float(Sx)]
        res["bound_K%d" % K] = float(up)
    # Ihara-Bass determinant at z: det(I - zB) = (1-z^2)^(E-V) prod_p (1 - lam_p z + 5 z^2)
    # exact in Q(sqrt 2): keep pairs (rational a, rational b)
    pa, pb = Fr(1), Fr(0)
    for p1 in range(L):
        for p2 in range(L):
            for p3 in range(L):
                lam = TWOCOS[p1] + TWOCOS[p2] + TWOCOS[p3]
                fa = 1 + 5 * z * z - lam.a * z
                fb = -lam.b * z
                pa, pb = pa * fa + 2 * pb * fb, pa * fb + pb * fa
    assert pb == 0
    det = (1 - z * z) ** (3 * L ** 3 - L ** 3) * pa
    # exp(2S) = 1/det.  Compare with the K=40 enclosure using rational bounds on exp.
    S40 = sum(Fr(512 * cyc[k], 2 * k) * z ** k for k in range(4, 41, 2))

    def exp_lo(x, n=30):
        return sum(x ** j / factorial(j) for j in range(n))

    def exp_hi(x, n=30):
        return exp_lo(x, n) + 2 * x ** n / factorial(n)

    lo = exp_lo(2 * S40)
    hi = exp_hi(2 * (S40 + Fr(1, 10 ** 12)))
    print("1/det(I-zB) = %.15f ; exp(2 S_40) in [%.15f, %.15f]" % (float(1 / det), float(lo), float(hi)))
    print("Ihara-Bass consistent with path A sums:", lo <= 1 / det <= hi)
    res["inv_det"] = float(1 / det)

    # ---- lower bound receipt (section 1.3) ---------------------------------------
    h = s / 2

    def bessel_lo(m, J=6):
        return sum(h ** (2 * j + m) / (factorial(j) * factorial(j + m)) for j in range(J))

    def bessel_hi(m, J=6):
        # tail: terms decrease by factor <= h^2 each step
        last = h ** (2 * J + m) / (factorial(J) * factorial(J + m))
        return bessel_lo(m, J) + last / (1 - h * h)

    r1_lo = bessel_lo(2) / bessel_hi(1)
    r1_hi = bessel_hi(2) / bessel_lo(1)
    print("r_1 in [%.12f, %.12f]" % (float(r1_lo), float(r1_hi)))
    c1_hi = 2 * r1_hi ** 2
    print("c_1 = 2 r_1^2 <= %.10f <= z = %.10f : %s" % (float(c1_hi), float(z), c1_hi <= z))
    rl = Fr(2063, 10000)
    assert r1_lo >= rl
    lb = 1536 * 4 * rl ** 8 + 11264 * 4 * rl ** 12
    print("lower bound Z_1 - 1 >= 6144 r^8 + 45056 r^12 at r=2063/10000: %.8f  > 204/10000: %s"
          % (float(lb), lb > Fr(204, 10000)))
    res["lower_bound"] = float(lb)
    res["r1_interval"] = [float(r1_lo), float(r1_hi)]
    with open(sys.argv[1] if len(sys.argv) > 1 else "walks.json", "w") as f:
        json.dump(res, f, indent=1)
    print("max RSS MB:", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 20)


if __name__ == "__main__":
    main()
