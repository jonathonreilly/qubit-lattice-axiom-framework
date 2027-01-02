"""Independent exact recheck of the 0.52021 certificate (row 1889, section 7.4.2).

Written by the checker. It imports nothing from ym4d-strong-planar/. It reads only the
rational data file split_witness.json (path given on the command line).

Data paths that differ from the author's code:
  * Bessel: raw series of I_1, I_2 with explicit tail bounds (not the R_j coefficient ratios).
  * Leaf defect: 400-cell monotone Riemann upper sum of the Taylor integral (not the 3-point secant).
  * Child, first-visit and root rows: explicit graph on Z x Z/4 with explicit rungs, explicit
    convolution, no reflection-reduced formulas.
  * Short-circuit credits (14a): circuit counts replaced by enumerated counts of non-backtracking
    walks whose first repeated vertex occurs at step L = 4, 5, 6, 7.
  * Root dual: coefficients re-derived from the primal two-edge system; a float primal solve
    (guide only) checks the transpose direction.
"""
from fractions import Fraction as F
from math import factorial, isqrt, floor
import json
import sys

DATA = json.load(open(sys.argv[1]))
b = F(DATA["beta"])
x0 = b / 4
grid, pgrid = DATA["grid"], DATA["priceGrid"]
out = []


def say(*a):
    s = " ".join(str(v) for v in a)
    out.append(s)
    print(s)


def need(cond, msg):
    if not cond:
        say("FAIL:", msg)
        raise SystemExit(1)


# ---------------------------------------------------------------- A. Bessel enclosures
def series(u, nu, J=40, deriv=False):
    """Enclose S(u)=sum u^j/(j!(j+nu)!) (or its u-derivative). Tail <= 2 x first omitted term."""
    tot = F(0)
    for j in range(J):
        c = F(1, factorial(j) * factorial(j + nu))
        if deriv:
            if j == 0:
                continue
            tot += j * c * u ** (j - 1)
        else:
            tot += c * u ** j
    j = J
    c = F(1, factorial(j) * factorial(j + nu))
    first = (j * c * u ** (j - 1)) if deriv else c * u ** j
    need(u < 4, "tail ratio")
    return tot, tot + 2 * first


def M_upper(t):
    """Upper bound for M(r) = -a'(r)/r at r^2 = t, from a = S2/(2 S1), u = r^2/4.
    M = (S2 S1' - S2' S1) / (4 S1^2)."""
    u = t / 4
    s1 = series(u, 1)
    s2 = series(u, 2)
    d1 = series(u, 1, deriv=True)
    d2 = series(u, 2, deriv=True)
    num = s2[1] * d1[1] - d2[0] * s1[0]
    return num / (4 * s1[0] ** 2)


def a_upper(t):
    u = t / 4
    s1 = series(u, 1)
    s2 = series(u, 2)
    return s2[1] / (2 * s1[0])


# sanity: M(0)=1/48, a(0)=1/4, bound (1) at sample points
need(abs(M_upper(F(0)) - F(1, 48)) < F(1, 10**30), "M(0)")
for t in [F(k, 10) for k in range(0, 80, 3)]:
    need(M_upper(t) <= 1 / (48 + 6 * t) + F(1, 10**25), "bound (1) M at t=%s" % t)
    need(a_upper(t) <= F(1, 4) - t / (96 + 6 * t) + F(1, 10**25), "bound (1) a at t=%s" % t)
say("A. (1) holds at 27 sample points from raw series (guide; the proof is the coefficient argument)")

# coefficient identity used by the author: M = sum R_j d_j u^j / sum d_j u^j
def coeffs(nu, J):
    return [F(1, factorial(j) * factorial(j + nu)) for j in range(J)]


J = 30
c1, c2 = coeffs(1, J), coeffs(2, J)
dc1 = [(j + 1) * c1[j + 1] for j in range(J - 1)]
dc2 = [(j + 1) * c2[j + 1] for j in range(J - 1)]
num = [sum(c2[i] * dc1[j - i] - dc2[i] * c1[j - i] for i in range(j + 1)) / 4 for j in range(J - 1)]
den = [sum(c1[i] * c1[j - i] for i in range(j + 1)) for j in range(J - 1)]
for j in range(J - 1):
    d = F(factorial(2 * j + 2), factorial(j) * factorial(j + 1) ** 2 * factorial(j + 2))
    R = F(2 * j + 3, 2 * (j + 2) * (j + 3) ** 2 * (j + 4))
    need(den[j] == d and num[j] == R * d, "coefficient identity j=%d" % j)
    if j >= 1:
        need(48 * R * d + 24 * F(2 * j + 1, 2 * (j + 1) * (j + 2) ** 2 * (j + 3)) *
             F(factorial(2 * j), factorial(j - 1) * factorial(j) ** 2 * factorial(j + 1)) <= d,
             "(48+6r^2)M<=1 coefficient j=%d" % j)
say("A. coefficient identity M = sum R_j d_j u^j / sum d_j u^j: exact for j<29; (48+24u) comparison exact for j<29")

# ---------------------------------------------------------------- B. leaf defect, independent
def defect_upper(bb, cells=400):
    """25 b^4 int_0^1 (1-v) M(sqrt((26-10v) b^2)) dv; M decreasing in t, t decreasing in v."""
    tot = F(0)
    for k in range(cells):
        v0, v1 = F(k, cells), F(k + 1, cells)
        w = (v1 - v0) - (v1 ** 2 - v0 ** 2) / 2  # int (1-v) dv
        tot += w * M_upper((26 - 10 * v1) * bb * bb)
    return 25 * bb ** 4 * tot


Dmine = defect_upper(b)
Dmine525 = defect_upper(F("0.525"))
say("B. independent leaf defect at b=0.52021: <= %.9f ; at 0.525: <= %.9f (author: 4a rounded, 2.3 uses 0.01051)"
    % (float(Dmine), float(Dmine525)))
need(Dmine525 <= F("0.01051"), "2.3 defect 0.01051")

# ---------------------------------------------------------------- C. prices
def A(n, D, E=F(0)):
    T = n * D + E
    need(T <= F(1, 16), "T<=1/16")
    return (1 + F(7, 90) * T) / (1 - n * D / 4 - E)


xq, d2q, c2q, d4q, c4q = [F(v, pgrid) for v in DATA["childPrices"]]
Ccap = {2: F("0.9975"), 3: F("1.0011"), 4: F("1.0047")}
need(x0 <= xq, "x")
need(x0 * A(2, Dmine) <= d2q, "d2 with my defect")
need(x0 * A(4, Dmine) <= d4q, "d4 with my defect")
need(x0 ** 2 * Ccap[2] <= c2q and x0 ** 2 * Ccap[4] <= c4q, "c2,c4 from 2.3 caps")
say("C. child prices dominate b/4, (b/4)A_m(D_mine), (b/4)^2 C_m(2.3): slack d2 %.3e d4 %.3e c2 %.3e c4 %.3e"
    % tuple(float(v) for v in (d2q - x0 * A(2, Dmine), d4q - x0 * A(4, Dmine), c2q - x0 ** 2 * Ccap[2],
                                c4q - x0 ** 2 * Ccap[4])))


# section 2.3 caps: my own implementation of the bracket of 2.1/2.3
def sqrt_up(q, scale=10**7):
    r = F(isqrt(q.numerator * scale * scale // q.denominator) + 1, scale)
    need(r * r >= q, "sqrt")
    return r


def caps_23():
    b1, b0, s0 = F("0.525"), F("0.519"), F("0.515")
    D, Ds = F("0.01051"), F("0.00467")
    need(b1 * b1 * (b1 + F(3, 4)) ** 2 / 96 <= Ds, "Ds")
    res = {}
    for m in (2, 3, 4):
        n = m - 1
        En = b1 * b1 * n * D / (4 * (1 - n * D))
        cen = A(n, D)
        cols = [F("0.986") * cen * A(1, D, En), F("0.986") * cen * A(1, Ds, En),
                (s0 / b0) ** 2 * cen * A(1, Ds, En)]
        for k, P in [(F("0.5"), F(0)), (F("1.41"), F("0.00658"))]:
            best = F(0)
            for l, u in [(F(0), F("0.45")), (F("0.45"), F("0.75")), (F("0.75"), F(1))]:
                T = n * D + u * u * b1 * b1 / 96
                eT = 1 / (1 - T)
                CY = eT * sqrt_up((2 + F(3, 5) * k * k) / (96 * (1 + k * k / 8)))
                CR = eT * sqrt_up((F(1, 8) + 3 * k * k / 64) / (3 * (1 + k * k / 8)))
                g = (F(7, 90) + F(1, 4)) / (1 - T / 4)
                v = 1 / (24 + F(3, 2) * (u * u + b1 * b1))
                c0 = 1 + g * n * D - v * s0 * s0 - P
                c1_ = 16 * CY * b1 / (48 + 6 * (l * l + s0 * s0))
                c2_ = v - g * b1 * b1 / 96 - CR * b1 * (u + b1) / 24
                need(c2_ > 0, "concave")
                r = min(u, max(l, c1_ / (2 * c2_)))
                best = max(best, c0 + c1_ * r - c2_ * r * r)
            cols.append(best)
        res[m] = max(cols)
        need(res[m] < Ccap[m], "2.3 cap m=%d" % m)
    return res


r23 = caps_23()
say("C. 2.3 crossing caps recomputed:", {m: round(float(v), 6) for m, v in r23.items()},
    "< (0.9975, 1.0011, 1.0047)")

# root prices p_d from (6a)/(14c)
inv = [F(v, pgrid) for v in DATA["inverseRoots"]]
for z, q in zip(inv, (1 - 4 * x0, 1 - 4 * x0 ** 2, 1 + 4 * x0)):
    need(z * z * q >= 1, "inverse root")
Gs = (inv[0] + 2 * inv[1] + inv[2]) / 4
gnn = sum(F(factorial(2 * k + 1), factorial(k) * factorial(k + 1)) ** 2 * x0 ** (2 * k + 1) for k in range(5))
tail = 1 - 4 * x0 ** 2 - 1 / Gs - 22 * x0 ** 4
need(tail >= 0, "tail sign (guide)")
pq = dict(zip((2, 3, 4), [F(v, pgrid) for v in DATA["rootPrices"]]))
for d in (2, 3, 4):
    n4 = 3 * d + d * (d - 1) - 2 * (d == 4)
    Fd = tail + n4 * x0 ** 4
    if d < 4:
        m = 4 - d
        al = F(13 if d == 2 else 14, 100)
        V = Gs - 2 * m * al * gnn + m * al * al * (Gs + (m - 1) * (Gs - 1))
        Fd = min(Fd, 1 - d * x0 ** 2 - 1 / V)
    p = x0 * A(d, Dmine) / (1 - Ccap[d] * Fd)
    need(p <= pq[d], "p_%d" % d)
# degree one
Fd1 = tail + 3 * x0 ** 4
C1 = A(1, b * b * (b + F(3, 4)) ** 2 / 96)
need(x0 * A(1, Dmine) / (1 - C1 * Fd1) <= pq[2], "p_1 <= p_2")
need(3 * pq[3] < 1, "3p3<1")
say("C. root prices p2,p3,p4 (and p1<=p2) dominate (6a)/(14c) with my defect")

# ---------------------------------------------------------------- D. child, explicit graph
W = 12
H_tab = [[[F(v, grid) for v in row] for row in part] for part in DATA["normalParts"]]
R_tab = [[F(v, grid) for v in row] for row in DATA["rungParts"]]
rad = len(H_tab[0]) - 1


def ang(i):
    i %= 4
    return min(i, 4 - i)


def hpar(p, t, i):
    return H_tab[p][abs(t)][ang(i)] if abs(t) <= rad else F(0)


def rpar(p, t):
    return R_tab[p][abs(t)] if abs(t) <= rad else F(0)


def nb(t, i):
    return [(t - 1, i % 4), (t + 1, i % 4), (t, (i - 1) % 4), (t, (i + 1) % 4)]


L = {(t, i): hpar(0, t, i) + hpar(1, t, i) for t in range(-W, W + 1) for i in range(4)}
Rr = {t: rpar(0, t) + rpar(1, t) for t in range(-W, W + 1)}
mlow = {(t, i): L[t, i] + Rr[t] for t in range(-W, W + 1) for i in range(4)}
supp = [k for k, v in mlow.items() if v]
Lsupp = [k for k, v in L.items() if v]


def wsrc(t, i):
    s = F(int((t, i) == (0, 0)))
    for (a, c) in Lsupp:
        k = (t - a, (i - c) % 4)
        if k in mlow:
            s += L[a, c] * mlow[k]
    return s


Wt = {(t, i): wsrc(t, i) for t in range(-W, W + 1) for i in range(4)}
need(all(Wt[t, i] == 0 for t in range(-W, W + 1) for i in range(4) if abs(t) > 2 * rad), "w support")
minslack = [None, None]
for p in (0, 1):
    h = lambda t, i: hpar(p, t, i)
    r = lambda t: rpar(p, t)
    lift = lambda t, i: sum(h(a, c) for a, c in nb(t, i)) + r(t)
    sl = []
    for t in range(-W, W + 1):
        for i in range(4):
            if (t + i) % 2 == p:
                rhs = d4q * (Wt[t, i] + r(t)) + c4q * sum(lift(a, c) - h(t, i) for a, c in nb(t, i))
            else:
                rhs = xq * lift(t, i)
            sl.append(rhs - h(t, i))
        if t != 0:
            same = [i for i in range(4) if (t + i) % 2 == p]
            oth = [i for i in range(4) if (t + i) % 2 != p]
            rhs = d4q * 0 + d2q * (r(t - 1) + r(t + 1) + sum(h(t, i) for i in same))
            rhs += c2q * sum(lift(t, i) - r(t) for i in oth)
            sl.append(rhs - r(t))
        else:
            need(r(0) == 0, "pin")
    need(min(sl) >= 0, "child lower row parity %d" % p)
    minslack[p] = min(sl)
say("D. child lower rows (8) hold on the explicit graph |t|<=12, both parities; min slack %.3e, %.3e"
    % tuple(float(v) for v in minslack))

# explicit unpinned retained operator: column sums by type, and first-visit lower tables
def transitions(p, src):
    """Retained-comparison transitions from retained site src in the parity-p child row (unpinned).
    Returns dict target -> price. Normals are (t,i); rungs are ('P',t)."""
    outd = {}
    def add(k, v):
        outd[k] = outd.get(k, 0) + v
    if src[0] == 'P':
        t = src[1]
        for i in range(4):
            if (t + i) % 2 == p:
                add((t, i), d4q)
            else:
                for k in nb(t, i):
                    add(k, c4q)  # eliminated (t,i): its 4 normal neighbours are retained
                # its rung is the source itself: excluded
        add(('P', t - 1), d2q)
        add(('P', t + 1), d2q)
    else:
        t, i = src
        add(('P', t), d2q)
        for e in nb(t, i):
            for k in nb(*e):
                if k != (t, i):
                    add(k, c4q)
            add(('P', e[0]), c2q)
    return outd


C = [[F(0)] * 2 for _ in range(2)]
for col, src in ((0, (0, 0)), (1, ('P', 0))):
    for k, v in transitions(0, src).items():
        C[1 if k[0] == 'P' else 0][col] += v
need(C == [[12 * c4q, 2 * d4q + 8 * c4q], [d2q + 4 * c2q, 2 * d2q]], "type matrix columns are sources")
say("D. explicit graph gives type matrix C (rows targets, columns sources) =",
    [[float(v) for v in row] for row in C], "as in 7.3")

hn = [F(v, grid) for v in DATA["hits"][0]]
hp = [F(v, grid) for v in DATA["hits"][1]]
nval = lambda t: hn[abs(t)] if abs(t) < len(hn) else F(0)
pval = lambda t: hp[abs(t)] if abs(t) < len(hp) else F(0)
fv_sl = []
for p in (0, 1):
    for t in range(-W, W + 1):
        for i in range(4):
            if (t + i) % 2 != p:
                continue
            rhs = sum(v * (pval(k[1]) if k[0] == 'P' else nval(k[0]))
                      for k, v in transitions(p, (t, i)).items())
            fv_sl.append(rhs - nval(t))
        if t != 0:
            rhs = sum(v * (pval(k[1]) if k[0] == 'P' else nval(k[0]))
                      for k, v in transitions(p, ('P', t)).items())
            fv_sl.append(rhs - pval(t))
need(pval(0) == 1 and min(fv_sl) >= 0, "first-visit lower tables")
say("D. first-visit lower tables are subsolutions of the explicit stopped equations; min slack %.3e"
    % float(min(fv_sl)))

saved = d4q * sum(Wt[t, i] * nval(t) for t in range(-W, W + 1) for i in range(4))
det = (1 - C[0][0]) * (1 - C[1][1]) - C[0][1] * C[1][0]
inv2 = [[(1 - C[1][1]) / det, C[0][1] / det], [C[1][0] / det, (1 - C[0][0]) / det]]
Hc, Bc = [F(v, grid) for v in DATA["caps"]]
need(sum(L.values()) <= Hc and sum(Rr.values()) <= Bc, "lower masses within caps")
need(C[0][0] < 1 and C[1][1] < 1 and det > 0, "(I-C) positive inverse")
rewards = [(1 + 4 * xq, 2 * xq), (F(0), F(1))]
for nu, (rN, rP) in enumerate(rewards):
    phiN = rN * inv2[0][0] + rP * inv2[1][0]   # row vector times inverse, column N
    phiP = rN * inv2[0][1] + rP * inv2[1][1]   # column P
    U = d4q * phiN
    gain = saved * phiP
    cap = [Hc, Bc][nu]
    need(U * (1 + Hc * (Hc + 4 * Bc)) - gain <= cap, "upper mass test nu=%d" % nu)
    # wrong-direction variant (inverse transposed)
    phiN_T = rN * inv2[0][0] + rP * inv2[0][1]
    phiP_T = rN * inv2[1][0] + rP * inv2[1][1]
    say("D. type %s: U=%.6f gain=%.6f lhs=%.6f cap=%.6f | transposed inverse would give U=%.6f gain=%.6f lhs=%.6f"
        % ("NP"[nu], float(U), float(gain), float(U * (1 + Hc * (Hc + 4 * Bc)) - gain), float(cap),
           float(d4q * phiN_T), float(saved * phiP_T),
           float(d4q * phiN_T * (1 + Hc * (Hc + 4 * Bc)) - saved * phiP_T)))
say("D. first-visit weight sum d4*sum w n = %.9f" % float(saved))

# ---------------------------------------------------------------- E. root, explicit graph
PIN = (0, 0)
Z = F(DATA["far"], grid)
dfar = F(DATA["farCredit"], grid)
near = {tuple(s): F(v, grid) for s, v in zip(DATA["rootSites"], DATA["near"])}
cred = {tuple(s): F(v, grid) for s, v in zip(DATA["rootSites"], DATA["credits"])}
WR = 16


def cls(t, i):
    return (abs(t), ang(i))


def zv(k):
    return F(0) if k == PIN else near.get(cls(*k), Z)


def dv(k):
    return F(0) if k == PIN else cred.get(cls(*k), dfar)


def free_nb(k):
    return [v for v in nb(*k) if v != PIN]


def deg(k):
    return len(free_nb(k))


p = pq
S = {}
for k in (3, 4):
    for r in range(k + 1):
        ak = p[k - 1]
        D_ = 1 + r * ak * p[2] / (1 - ak * p[2]) + (k - r) * ak * p[3] / (1 - ak * p[3])
        S[k, r] = p[k] / D_
T = {(k, j): p[j - 1] / (p[j] * (1 - p[k - 1] * p[j - 1])) for k in (3, 4) for j in (3, 4)}
Sq = dict(zip([(3, 0), (4, 0), (4, 1), (4, 2)], [F(v, pgrid) for v in DATA["sourcePrices"]]))
Tq = dict(zip([(3, 4), (4, 3), (4, 4)], [F(v, pgrid) for v in DATA["stepPrices"]]))
for key in Sq:
    need(S[key] <= Sq[key], "S%s" % (key,))
for key in Tq:
    need(T[key] <= Tq[key], "T%s" % (key,))
say("E. S_kr and T_kj re-derived from the primal two-edge system are below the quoted roundings")


# enumerated first-repeat counts
def first_repeat_counts(j, Lmax=7):
    cnt = [0] * (Lmax + 1)
    stack = [([j], None)]
    while stack:
        path, prev = stack.pop()
        cur = path[-1]
        for v in nb(*cur):
            if v == PIN or v == prev:
                continue
            Lnow = len(path)
            if v in path:
                cnt[Lnow] += 1
            elif Lnow < Lmax:
                stack.append((path + [v], cur))
    return cnt


Msum = sum(mlow.values())
mmax = max(v for k, v in mlow.items() if k != PIN)
gmin = 1 + (Msum - mmax) / 2
Mcap = Hc + 4 * Bc
suff = (1 + 2 * x0) / (1 - 6 * x0 ** 2)
far_site = (40, 0)
sites = [(t, i) for t in range(-WR, WR + 1) for i in range(4) if (t, i) != PIN] + [far_site]
need(min(near.values()) >= F(1, 4), "z>=1/4")
rslack = []
cnt_rows = {}
for k in sites:
    cnt = first_repeat_counts(k)
    need(min(cnt[7:8]) >= 7, "N7>=7 at %s" % (k,))
    Dj = gmin * x0 ** 5 * suff * (cnt[4] + x0 * cnt[5] + x0 ** 2 * cnt[6] + x0 ** 3 * cnt[7])
    need(dv(k) <= Dj, "credit at %s" % (k,))
    cnt_rows[cls(*k)] = tuple(cnt[4:8])
    kk = deg(k)
    r3 = sum(deg(v) == 3 for v in free_nb(k))
    if k == far_site:
        deficit = F(0)
        rest = 4 * T[4, 4] * (Z + dfar)
    else:
        deficit = sum(mlow[a] * (Z - zv((k[0] - a[0], (k[1] - a[1]) % 4))) for a in supp)
        rest = sum(T[kk, deg(v)] * (zv(v) + dv(v)) for v in free_nb(k))
    rhs = S[kk, r3] * (1 + 2 * Mcap * Z - 2 * deficit + rest)
    need(zv(k) + dv(k) >= rhs, "root (14b) at %s" % (k,))
    rslack.append(zv(k) + dv(k) - rhs)
# sites beyond the window: all neighbours far, degree 4, deficit >= 0; covered by far_site row.
say("E. root (14b) holds at all %d sites |t|<=16 and far row, with exact S,T (not rounded); min slack %.3e"
    % (len(sites), float(min(rslack))))
say("E. enumerated first-repeat counts (N4,N5,N6,N7) by class:",
    {k: v for k, v in sorted(cnt_rows.items()) if k[0] <= 3})

# float primal guide: response of the non-backtracking system, transpose direction
def primal_guide():
    import itertools
    Wp = 30
    V = [(t, i) for t in range(-Wp, Wp + 1) for i in range(4) if (t, i) != PIN]
    idx = {v: n for n, v in enumerate(V)}
    fl = lambda q: float(q)
    a = {v: fl(p[deg(v) - 1]) for v in V}
    ps = {v: fl(p[deg(v)]) for v in V}
    Dd = {v: 1 + sum(a[w] * a[v] / (1 - a[w] * a[v]) for w in free_nb(v) if w in idx) for v in V}
    g = {}
    for v in V:
        if abs(v[0]) <= WR:
            deficit = sum(fl(mlow[q]) * (fl(Z) - fl(zv((v[0] - q[0], (v[1] - q[1]) % 4)))) for q in supp)
        else:
            deficit = 0.0
        g[v] = 1 + 2 * fl(Mcap) * fl(Z) - 2 * deficit
    # primal response h to unit source at s, then cost sum_j g_j h_j
    def cost(s):
        h = {v: 0.0 for v in V}
        for _ in range(400):
            hn_ = {}
            for v in V:
                src = ps[v] if v == s else 0.0
                hn_[v] = (src + sum(a[v] / (1 - a[w] * a[v]) * h[w] for w in free_nb(v) if w in idx)) / Dd[v]
            h = hn_
        return sum(g[v] * h[v] for v in V)
    # wrong (non-transposed) dual: z_v = (p_v/D_v) [g_v + sum_w a_v/((1-a_v a_w) p_v)... ] i.e. K instead of K^T
    def dual(transpose=True):
        z = {v: 0.0 for v in V}
        for _ in range(400):
            zn = {}
            for v in V:
                if transpose:
                    s_ = sum(a[w] / ((1 - a[v] * a[w]) * Dd[w]) * z[w] * Dd[w] / ps[w] for w in free_nb(v) if w in idx)
                    zn[v] = ps[v] / Dd[v] * (g[v] + s_)
                else:
                    s_ = sum(a[v] / ((1 - a[v] * a[w]) * Dd[v]) * z[w] * Dd[w] / ps[w] for w in free_nb(v) if w in idx)
                    zn[v] = ps[v] / Dd[v] * (g[v] + s_)
            z = zn
        return z
    zt, zw = dual(True), dual(False)
    for s in [(0, 1), (1, 0), (1, 1), (2, 0)]:
        say("E. guide (float): site %s primal cost %.6f | dual(K^T) %.6f | dual(K, wrong) %.6f | table z+d %.6f"
            % (s, cost(s), zt[s], zw[s], float(zv(s) + dv(s))))


primal_guide()

# ---------------------------------------------------------------- F. outer test
u, aa = near[0, 1], near[1, 0]
need(1 <= 2 * aa / u <= 3, "v_P range")
q = (2 * u * (1 + Hc) + 8 * aa * Bc) / (1 - Hc)
lam = b / F(27, 50)
fin = (2976 + 496 / (1 - lam)) / F(2) ** DATA["power"]
margin = 1 - q - fin
need(margin > 0, "outer")
say("F. q_bulk =", q, "finite =", fin, "margin =", margin, "~ %.4e" % float(margin))
# smallest power of two that passes
pw = 1
while 1 - q - (2976 + 496 / (1 - lam)) / F(2) ** pw <= 0:
    pw += 1
say("F. smallest square power passing at 0.52021:", pw)
# 0.52 smaller square
xi = F(13, 25) / b
H1 = xi ** 2 * Hc + (xi - xi ** 2) * d4q
B1 = xi ** 2 * Bc
u1 = xi ** 2 * u + (xi - xi ** 2) * p[3]
a1 = xi ** 2 * aa + (xi - xi ** 2) * p[3]
need(1 <= 2 * a1 / u1 <= 3, "vP small")
q1 = (2 * u1 * (1 + H1) + 8 * a1 * B1) / (1 - H1)
fin1 = (2976 + 496 / (1 - F(13, 25) / F(27, 50))) / F(2) ** 24
need(1 - q1 - fin1 > 0, "0.52 square")
say("F. 0.52 at 2^24: margin %.4e" % float(1 - q1 - fin1))
say("ALL CHECKS PASSED")
