# Exact certificate for Theorem A of gap-nodeweights-fable-2133.md.  Integers and fractions only.
# Run: python3 -I cert.py out_N14_h0.txt
# Input: the output of bridges.c (irreducible bridge counts by start type, end type and length).
# It checks, exactly:
#  C0  normalisations (S^3 moments 1/4 and 21/512; polygon integral 4/2^m; cube 4 r^6 identity);
#  C1  graph facts used in the proof (degree, steps, translations by (2Z)^4, the three reflections, the root);
#  C2  the decomposition identity: bridges counted directly = bridges built from irreducible bridges;
#  C3  strong connectivity of the type graph of irreducible bridges;
#  C4  for a rational x0: a rational positive vector v with Lambda_N(x0) v >= v, entry by entry;
#  C5  certified bracket of r_1(beta) and the comparison r_1(beta) > x0.
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I drops the script folder
from graph import table, neighbours, colour

def r1_bracket(beta, depth=14):
    """R_i = I_(i+1)/I_i = beta/(2i+2+beta R_(i+1)); 0 < R_depth < beta/(2 depth+2). Returns (lo, hi) for R_1."""
    vals = []
    for end in (Fr(0), Fr(beta) / (2 * depth + 2)):
        R = end
        for i in range(depth - 1, 0, -1):
            R = Fr(beta) / (2 * i + 2 + Fr(beta) * R)
        vals.append(R)
    return min(vals), max(vals)

def c0():
    # moments of one coordinate of S^3 (equivalently tr U / 2 under Haar): M_2j = binom(2j, j) / (4^j (j+1))
    from math import comb
    M = lambda j: Fr(comb(2 * j, j), 4 ** j * (j + 1))
    assert M(1) == Fr(1, 4) and M(5) == Fr(21, 512)
    # second-moment tensor of S^3 is delta/4 (trace 1, isotropy).  A cycle of m factors 2<x_i, x_(i+1)>:
    # 2^m * trace((1/4)^(m-1) * identity_4 / 4 * 4)  =  2^m * 4 * 4^(-m)
    for m in (4, 6, 8, 10):
        val = Fr(2) ** m * 4 * Fr(1, 4) ** m
        assert val == Fr(4, 2 ** m)
    assert Fr(2) ** 6 * 4 * Fr(1, 4) ** 6 == Fr(1, 16)        # cube: Haar integral of six characters
    # activity of the cube: b_1^6 / 16 with b_1 = 2 r_1  ->  4 r_1^6
    r = Fr(6, 25)
    assert (2 * r) ** 6 * Fr(1, 16) == 4 * r ** 6
    lo, hi = r1_bracket(1)
    assert Fr(240193, 10 ** 6) < lo <= hi < Fr(240194, 10 ** 6) and hi - lo < Fr(1, 10 ** 20)
    print("C0 normalisations: PASS   r_1(1) in (0.240193, 0.240194)")

def tid(z, i):
    return sum((z[k] & 1) << k for k in range(4)) * 4 + i

def c1():
    T = table()
    assert len(T) == 32
    for (z, i), lst in T.items():
        assert len(lst) == 6
        for d, i2 in lst:
            assert all(abs(x) <= 1 for x in d)          # one step moves each site coordinate by at most 1
    # translations by (2Z)^4: the colour depends on z mod 2 only
    import itertools
    for z in itertools.product(range(2), repeat=4):
        for i in range(4):
            for k in range(4):
                w = list(z); w[k] += 2
                assert colour(tuple(w), i) == colour(z, i)
    # reflections z_k -> -z_k (k = 1, 2, 3) about the site hyperplane through the origin:
    # link (z, i) -> (z', i), z'_j = z_j (j != k), z'_k = -z_k (i != k) or -z_k - 1 (i = k)
    def refl(v, k):
        z, i = v
        w = list(z); w[k] = -z[k] - (1 if i == k else 0)
        return (tuple(w), i)
    root = ((0, 0, 0, 0), 0)
    assert colour(*root) == 0
    for k in (1, 2, 3):
        assert refl(root, k) == root
        for z in itertools.product(range(-2, 3), repeat=4):
            for i in range(4):
                if colour(z, i) in (0, 1):
                    v = (z, i)
                    assert colour(*refl(v, k)) == colour(z, i)
                    assert sorted(refl(w, k) for w in neighbours(z, i)) == sorted(neighbours(*refl(v, k)))
                    # the height 2 z_0 + [i = 0] is unchanged
                    assert refl(v, k)[0][0] == z[0]
    print("C1 graph facts (degree 6, unit steps, (2Z)^4 translations, three reflections fix the root and the height): PASS")

def load(fn):
    lam = {}; br = {}; cur = None; N = None
    for line in open(fn):
        p = line.split()
        if p[0] == 'type':
            cur = int(p[1]); assert int(p[3]) == 0; N = int(p[5])
        elif p[0] == 'lambda':
            lam[(cur, int(p[1]))] = [0] + [int(x) for x in p[2:]]
        elif p[0] == 'bridges':
            br[cur] = [0] + [int(x) for x in p[1:]]
    return lam, br, N

def c2(lam, br, N, types):
    # B[n] = sum_{m=1..n} Lambda[m] B[n-m], B[0] = identity (integer matrices); row sums = direct bridge counts
    idx = {t: k for k, t in enumerate(types)}
    n_t = len(types)
    L = [[[0] * n_t for _ in range(n_t)] for _ in range(N + 1)]
    for (a, b), c in lam.items():
        for n in range(1, N + 1):
            L[n][idx[a]][idx[b]] = c[n]
    B = [[[1 if i == j else 0 for j in range(n_t)] for i in range(n_t)]]
    for n in range(1, N + 1):
        M = [[0] * n_t for _ in range(n_t)]
        for m in range(1, n + 1):
            Lm, Bm = L[m], B[n - m]
            for i in range(n_t):
                row = Lm[i]
                for k in range(n_t):
                    x = row[k]
                    if x:
                        Bk = Bm[k]; Mi = M[i]
                        for j in range(n_t):
                            Mi[j] += x * Bk[j]
        B.append(M)
    for t in types:
        for n in range(1, N + 1):
            assert sum(B[n][idx[t]]) == br[t][n], (t, n)
    print("C2 decomposition identity for all 32 start types, n = 1..%d: PASS" % N)
    return L, B

def c3(L, N, n_t):
    adj = [[any(L[n][i][j] for n in range(1, N + 1)) for j in range(n_t)] for i in range(n_t)]
    for s in range(n_t):
        seen = {s}; stack = [s]
        while stack:
            u = stack.pop()
            for w in range(n_t):
                if adj[u][w] and w not in seen:
                    seen.add(w); stack.append(w)
        assert len(seen) == n_t
    print("C3 type graph of irreducible bridges is strongly connected: PASS")

def matrix_at(L, N, n_t, x0, M=None):
    M = M or N
    A = [[Fr(0)] * n_t for _ in range(n_t)]
    xp = [Fr(1)]
    for n in range(1, M + 1):
        xp.append(xp[-1] * x0)
    for n in range(1, M + 1):
        for i in range(n_t):
            for j in range(n_t):
                if L[n][i][j]:
                    A[i][j] += L[n][i][j] * xp[n]
    return A

def c4(L, N, n_t, x0, M=None, quiet=False):
    """exact test: is there a positive rational v with A v >= v?  v from float power iteration, rounded."""
    A = matrix_at(L, N, n_t, x0, M)
    Af = [[float(a) for a in row] for row in A]
    v = [1.0] * n_t
    for _ in range(4000):
        w = [sum(Af[i][j] * v[j] for j in range(n_t)) for i in range(n_t)]
        s = max(w); v = [y / s for y in w]
    vq = [Fr(int(round(y * 10 ** 9)), 10 ** 9) for y in v]
    if min(vq) <= 0:
        return False
    ok = all(sum(A[i][j] * vq[j] for j in range(n_t)) >= vq[i] for i in range(n_t))
    return ok

def beta_threshold(x0):
    """smallest beta = j/1000 with certified r_1(beta) > x0 (r_1 increases with beta; each beta checked by itself)."""
    j = 700
    while True:
        lo, hi = r1_bracket(Fr(j, 1000))
        if lo > x0:
            return Fr(j, 1000)
        j += 1

if __name__ == "__main__":
    fn = sys.argv[1]
    c0(); c1()
    lam, br, N = load(fn)
    types = sorted(br)
    assert len(types) == 32
    L, B = c2(lam, br, N, types)
    c3(L, N, 32)
    lo1, hi1 = r1_bracket(1)
    print("C4/C5 by truncation length M (x0 = smallest j/100000 that passes the exact test; mu >= 1/x0):")
    for M in range(8, N + 1, 2):
        # scan down from a passing value
        j = 26000
        assert c4(L, N, 32, Fr(j, 100000), M)
        lo_j, hi_j = 15000, j
        while hi_j - lo_j > 1:
            mid = (lo_j + hi_j) // 2
            if c4(L, N, 32, Fr(mid, 100000), M):
                hi_j = mid
            else:
                lo_j = mid
        x0 = Fr(hi_j, 100000)
        assert c4(L, N, 32, x0, M)
        bt = beta_threshold(x0)
        print("  M = %2d  x0 = %s = %.5f  certified mu >= %.4f  r_1(1) > x0: %s   kill for every beta >= %s"
              % (M, x0, float(x0), float(1 / x0), lo1 > x0, bt))
    print("r_1(1) lower bracket: %.12f" % float(lo1))
    lo5, hi5 = r1_bracket(Fr(8222, 10000)); lo6, hi6 = r1_bracket(Fr(8223, 10000))
    print("5 r_1(0.8222) < 1: %s ; 5 r_1(0.8223) > 1: %s" % (5 * hi5 < 1, 5 * lo6 > 1))
