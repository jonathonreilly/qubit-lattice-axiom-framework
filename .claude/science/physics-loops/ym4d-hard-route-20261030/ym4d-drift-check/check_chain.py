"""Row 2053 checker script (Claude Opus 5.5). Exact arithmetic only (fractions, integers).

Checks for rows 2039 and 2050:
  A. Row 2050 (6): reduced layer system, its solution, v_4 = 22/329.
  B. Row 2050: explicit-lattice verification that the type-constant vectors solve
     (I - C) v = B1 and (I - C) w = 1_{Y4} site by site (n = 4 and n = 6), max row sum
     of C, and the column sums of the restricted G.
  C. Row 2050: free-base reduced system (half spatial weight at Y_4).
  D. Row 2050 (3), (8), (9) and the q values.
  E. Row 2050 (12) and the final passing arithmetic.
  F. Row 2039 (10) and section 5 constants.
Run: python3 -I check_chain.py   (no arguments, no files written)
"""
from fractions import Fraction as Fr
import itertools

fails = 0
tests = 0
def ok(cond, label):
    global fails, tests
    tests += 1
    if not cond:
        fails += 1
        print("FAIL", label)

beta = Fr(1, 4)

def solve(A, b):
    n = len(A)
    M = [list(map(Fr, row)) + [Fr(x)] for row, x in zip(A, b)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

# ---------- A. reduced system (6), types 0..8 = gL, Y1..Y7, gR; equations times 16 ----------
L = [[0]*9 for _ in range(9)]
L[0][0], L[0][1] = 10, -6
L[1][1], L[1][0], L[1][2] = 4, -2, -1
for t in range(2, 7):
    L[t][t], L[t][t-1], L[t][t+1] = 4, -1, -1
L[7][7], L[7][6], L[7][8] = 4, -1, -2
L[8][8], L[8][7] = 10, -6
rhs = [16*6*beta, 16*beta] + [0]*7
v = solve(L, rhs)
claimed = [Fr(k, 31255) for k in (140187, 108625, 29106, 7799, 2090, 561, 154, 55, 33)]
ok(v == claimed, "A: numerator vector over 31255")
ok(v[4] == Fr(22, 329), "A: v_4 = 22/329")
w = solve(L, [0, 0, 0, 0, 16, 0, 0, 0, 0])
ok(beta*(2*w[0] + w[1]) == Fr(22, 329), "A: column sum beta(2 w_0 + w_1) = 22/329")

# ---------- B. explicit lattice: factors and exact site equations ----------
def lattice_check(n, free=False):
    sites = {}
    def sid(key):
        if key not in sites:
            sites[key] = len(sites)
        return sites[key]
    V = list(itertools.product(range(n), repeat=3))
    def add(v_, mu):
        u = list(v_); u[mu] = (u[mu] + 1) % n; return tuple(u)
    links = [(a, mu) for a in V for mu in range(3)]
    T = 4 if free else 7
    for a in V: sid(('gL', a))
    for t in range(1, T+1):
        for e in links: sid(('Y', t, e))
    if not free:
        for a in V: sid(('gR', a))
    factors = []  # (weight, list of sites)
    for t in range(1, T+1):
        wgt = Fr(1, 2) if (free and t == T) else Fr(1)
        for a in V:
            for mu in range(3):
                for nu in range(mu+1, 3):
                    ls = [(a, mu), (add(a, mu), nu), (add(a, nu), mu), (a, nu)]
                    factors.append((wgt, [sid(('Y', t, l)) for l in ls]))
    for t in range(1, T):
        for e in links:
            factors.append((Fr(1), [sid(('Y', t, e)), sid(('Y', t+1, e))]))
    for (a, mu) in links:
        b = add(a, mu)
        factors.append((Fr(1), [sid(('gL', a)), sid(('gL', b)), sid(('Y', 1, (a, mu)))]))
        if not free:
            factors.append((Fr(1), [sid(('gR', a)), sid(('gR', b)), sid(('Y', T, (a, mu)))]))
    N = len(sites)
    C = [dict() for _ in range(N)]
    for wgt, fs in factors:
        assert len(set(fs)) == len(fs)
        for x in fs:
            for y in fs:
                if x != y:
                    C[x][y] = C[x].get(y, Fr(0)) + wgt * beta / 4  # Corollary V1: 1/4 per unit staple change
    rowmax = max(sum(r.values()) for r in C)
    sym = all(C[y].get(x) == c for x in range(N) for y, c in C[x].items())
    B1 = [Fr(0)]*N
    for (a, mu) in links:
        for s in (sid(('gL', a)), sid(('gL', add(a, mu))), sid(('Y', 1, (a, mu)))):
            B1[s] += beta
    inv = {s: k for k, s in sites.items()}
    def typ(s):
        k = inv[s]
        return 0 if k[0] == 'gL' else (T+1 if k[0] == 'gR' else k[1])
    return sites, inv, C, B1, rowmax, sym, typ, links, add, T

for n in (4, 6):
    sites, inv, C, B1, rowmax, sym, typ, links, add, T = lattice_check(n)
    ok(rowmax == Fr(15, 16), f"B n={n}: max row sum of C = 15/16 (got {rowmax})")
    ok(sym, f"B n={n}: C symmetric")
    good = all(v[typ(s)] - sum(c*v[typ(y)] for y, c in C[s].items()) == B1[s] for s in range(len(C)))
    ok(good, f"B n={n}: type-constant v solves (I-C)v = B1 at every site")
    e4 = [Fr(1) if typ(s) == 4 else Fr(0) for s in range(len(C))]
    goodw = all(w[typ(s)] - sum(c*w[typ(y)] for y, c in C[s].items()) == e4[s] for s in range(len(C)))
    ok(goodw, f"B n={n}: type-constant w solves (I-C)w = 1_Y4 at every site")
    # column sums of G restricted to middle rows: sum_j G_ji = (B^T w)_i
    colsums = set()
    for (a, mu) in links:
        s3 = [sites[('gL', a)], sites[('gL', add(a, mu))], sites[('Y', 1, (a, mu))]]
        colsums.add(beta*sum(w[typ(s)] for s in s3))
    ok(colsums == {Fr(22, 329)}, f"B n={n}: every column sum = 22/329")
    nmid = sum(1 for s in range(len(C)) if typ(s) == 4)
    ok(nmid == len(links), f"B n={n}: as many middle as end links")

# ---------- C. free base ----------
Lf = [[10, -6, 0, 0, 0], [-2, 4, -1, 0, 0], [0, -1, 4, -1, 0], [0, 0, -1, 4, -1], [0, 0, 0, -1, 10]]
vf = solve(Lf, [16*6*beta, 16*beta, 0, 0, 0])
ok(vf[4] <= Fr(22, 329), f"C: free-base row sum {vf[4]} <= 22/329")
wf = solve(Lf, [0, 0, 0, 0, 16])
ok(beta*(2*wf[0] + wf[1]) <= Fr(22, 329), "C: free-base column sum <= 22/329")
for n in (4,):
    sites, inv, C, B1, rowmax, sym, typ, links, add, T = lattice_check(n, free=True)
    good = all(vf[typ(s)] - sum(c*vf[typ(y)] for y, c in C[s].items()) == B1[s] for s in range(len(C)))
    ok(good, "C n=4: type-constant free v solves its system at every site")
    ok(rowmax <= Fr(15, 16), "C n=4: free max row sum <= 15/16")

# ---------- D. (3), (8), (9), q values ----------
# e^{3/2} < 9/2: partial sum to degree 5 plus geometric tail from degree 6 with ratio 3/14
x = Fr(3, 2); fact = 1; part = Fr(0)
for k in range(6):
    if k > 0: fact *= k
    part += x**k / fact
tail = x**6 / (fact*6) / (1 - Fr(3, 14))
e15_upper = part + tail
ok(e15_upper < Fr(9, 2), "D: e^(3/2) < 9/2")
ok(Fr(9, 2) / (1 + Fr(9, 32)) == Fr(144, 41), "D: (9/2)/(1+9/32) = 144/41")
ok(Fr(144, 41) < 4, "D: 144/41 < 4")
# 8 + r^2 - 2r > 0 for all r: discriminant 4 - 32 < 0
ok(4 - 32 < 0, "D: e^r/(1+r^2/8) increasing")
# (8) at n = 2048: n^3 (15/16)^(n/2-2) <= 2^-30
n = 2048; d = n//2 - 2
ok(n**3 * 15**d * 2**30 <= 16**d, "D: (8) at n=2048")
ok(15**16 * 2 < 16**16, "D: (15/16)^16 < 1/2")
ok(Fr(2050, 2048)**3 * Fr(15, 16) < 1, "D: (8) ratio n -> n+2 below 1")
ok(Fr(192, 2**30) < Fr(1, 2), "D: exponent of M below 1/2")
total = Fr(144, 41)*Fr(22, 329) + Fr(12288, 2**30)
ok(total < Fr(1, 4), f"D: (9) total {float(total)} < 1/4")
ok(Fr(64)*4*16 == 4096, "D: 64 M^2 t_n with M=2, t_n=16 alpha^d gives 4096 alpha^d")
ok(3*4096 == 12288, "D: 3 n^3 * 4096 alpha^d = 12288 n^3 alpha^d")
# q: unit weight A=B=1/4 -> q^2 - 4q + 1 = 0 ; plaquette weight A=B=sqrt3/4 -> q^2 - (4/sqrt3) q + 1 = 0
# check by squaring: (2 - sqrt3) root: (2-s)^2 - 4(2-s) + 1 = 4 - 4s + 3 - 8 + 4s + 1 = 0 (s^2 = 3)
ok(4 + 3 - 8 + 1 == 0, "D: 2 - sqrt3 is the small root")
ok(Fr(1, 3) - Fr(4, 3) + 1 == 0, "D: 1/sqrt3 is the small root for A = sqrt3/4")
ok(Fr(3, 2)**2 < 3, "D: 2 - sqrt3 < 1/2")

# ---------- E. (12) and the passing arithmetic ----------
D_block_hand = 2 * 64 * 8 * Fr(17, 10)       # crude: 8 incident links per vertex, weight <= 17/10
ok(D_block_hand <= 2048, "E: D <= 2048")
Cbound = 8 * 2048 * 6*beta / (1 * (1 - Fr(83, 85)) * Fr(1, 3))
ok(Cbound < 2**22, f"E: C <= 2^22 (bound {Cbound})")
ok(Fr(4, 9) < Fr(1, 2), "E: (2/3)^(1/8) < 2^(-1/16)")
ok(Fr(3, 2) * beta * Fr(1, 4) < Fr(11, 100), "E: s beta K(0) = 3/32 < 11/100, tau = 1")
ok(55 + 4*11 - 2048//16 == -29, "E: 2^55 a^4 2^(-a/16) at a = 2048 is 2^-29")
for k in range(2048, 2048+64):       # n = 1024 k, n >= 2^21
    nn = 1024*k; a = 2*(nn//2048); u = nn//512
    ok(a >= 2048 and nn <= 2048*a and u - a >= a, f"E: side conditions at n = {nn}")
ok(Fr(1, 8) < Fr(1, 6), "E: s_n(u) <= 1/8 < 1/6")
ok(36*625 >= 49*457, "E: 36/49 >= 457/625")

# ---------- F. row 2039 section 5 ----------
ok(Fr(8, 5)**2 / 4 == Fr(4, 5)**2, "F: (8/5)^2/4 = (4/5)^2")
ok(4*Fr(4, 5)*Fr(2, 5) == Fr(32, 25) and Fr(32, 25) > 1, "F: 4AB >= 32/25 > 1")
ok(Fr(2, 5) * (1 + 2*8*Fr(3, 8)/2) == Fr(8, 5), "F: J(0) >= (2/5)(1 + 3) = 8/5")
ok(Fr(1, 2) - Fr(1, 64) >= Fr(3, 8), "F: K(0) >= 3/8 when T_0^2 > 64")
ok(Fr(2, 5)*200 > 64, "F: T_0^2 = 2t/5 > 64 for t >= 200")
ok(Fr(1, 2) - Fr(1, 2*200) >= Fr(1, 4), "F: saddle draw probability >= 1/4")
# v_j = 2^-j / beta solves (aI - beta N) v = e_1 + beta v_{m+1} e_m with a = 5 beta / 2 (beta = 1 wlog)
a5 = Fr(5, 2)
for m in range(1, 9):
    vv = [Fr(1, 2**j) for j in range(1, m+2)]
    res = []
    for j in range(m):
        s_ = a5*vv[j] - (vv[j-1] if j > 0 else 0) - (vv[j+1] if j < m-1 else 0)
        res.append(s_)
    target = [Fr(0)]*m; target[0] += 1; target[m-1] += vv[m]
    ok(res == target, f"F: Green bound vector m={m}")
print(f"tests {tests} failures {fails}", "PASS" if fails == 0 else "FAIL")
