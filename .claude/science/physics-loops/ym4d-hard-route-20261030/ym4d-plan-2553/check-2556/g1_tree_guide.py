# Check 2556, guide G1 (floating point; a guide, never a proof step).
# Independent data path for U1 steps 1-3 in the limit of large girth: s_T = E sum_v w(v)^2 on the k-regular tree,
# rate 1 per edge. Two different formulas, both written by the checker:
#   (direct)          s_T = sum_D u_2T(D) sum_v w_D(v)^2,  v classified by its projection i on the geodesic and its height h
#   (mass transport)  s_T = sum_{y,z} p_T(o,y)^2 p_T(o,z)^2 / p_2T(y,z),  pairs classified by (|y|,|z|,confluence c)
# Direction fixed before the run: U1 is contradicted at guide level if the two formulas disagree beyond 1e-6 relative,
# if 2 s_T falls below the written lower bound (8/9)/((k+1)(12kT+1)), or if 2 s_T differs from the author's logged q(T)
# (tree_guide.log) by more than 2e-5. A pass proves nothing.
import math, sys
L = math.log
def radial(k, T, N):
    # law of |x_T| by uniformisation at total rate k: from 0 up w.p. 1; from r>=1 up w.p. (k-1)/k, down w.p. 1/k
    mean = k * T; M = int(mean + 14 * math.sqrt(mean) + 60)
    v = [0.0] * N; v[0] = 1.0; out = [0.0] * N
    for m in range(M + 1):
        wgt = math.exp(-mean + m * L(mean) - math.lgamma(m + 1))
        for r in range(N): out[r] += wgt * v[r]
        nv = [0.0] * N
        for r in range(N):
            x = v[r]
            if x == 0.0: continue
            if r == 0:
                nv[1] += x
            else:
                if r + 1 < N: nv[r + 1] += x * (k - 1) / k
                nv[r - 1] += x / k
        v = nv
    return out
def lsig(k, r): return 0.0 if r == 0 else L(k) + (r - 1) * L(k - 1)
def run(k, T, ref=None):
    N = int((k - 2) * 2 * T + 14 * math.sqrt(2 * k * T) + 50)
    uT = radial(k, T, N); u2 = radial(k, 2 * T, N)
    NEG = -1e300
    lg = [L(x) - lsig(k, r) if x > 0 else NEG for r, x in enumerate(uT)]       # log p_T at distance r
    lg2 = [L(x) - lsig(k, r) if x > 0 else NEG for r, x in enumerate(u2)]
    # direct formula
    s_dir = 0.0; norm_err = 0.0
    for D in range(N):
        if u2[D] < 1e-15: continue
        tot = 0.0; sq = 0.0
        for i in range(D + 1):
            for h in range(0, 80):
                if i + h >= N or D - i + h >= N: break
                if h == 0: lm = 0.0
                elif D == 0: lm = L(k) + (h - 1) * L(k - 1)
                elif i in (0, D): lm = h * L(k - 1)
                else: lm = L(k - 2) + (h - 1) * L(k - 1)
                lw = lg[i + h] + lg[D - i + h] - lg2[D]
                if lw < -700: continue
                tot += math.exp(lm + lw); sq += math.exp(lm + 2 * lw)
        norm_err = max(norm_err, abs(tot - 1.0)); s_dir += u2[D] * sq
    # mass transport formula
    s_mt = 0.0; R = N // 2
    for r1 in range(R):
        if uT[r1] < 1e-18: continue
        for r2 in range(R):
            if uT[r2] < 1e-18: continue
            base = 2 * lg[r1] + 2 * lg[r2]
            for c in range(min(r1, r2) + 1):
                if r1 == 0 or r2 == 0:
                    ln = lsig(k, r1) + lsig(k, r2)
                elif c == r1 == r2: ln = lsig(k, r1)
                elif c == r2: ln = lsig(k, r1)                              # z is the ancestor of y at depth r2
                elif c == r1: ln = lsig(k, r1) + (r2 - r1) * L(k - 1)       # z extends y
                else:
                    first = (k - 1) if c == 0 else (k - 2)
                    ln = lsig(k, r1) + L(first) + (r2 - c - 1) * L(k - 1)
                D = r1 + r2 - 2 * c
                if D >= N: continue
                e = ln + base - lg2[D]
                if e > -700: s_mt += math.exp(e)
    low = 8 / (9 * (k + 1) * (12 * k * T + 1))
    q = 2 * s_dir
    line = (f"k={k} T={T:5.2f}: s_T direct={s_dir:.7f} mass-transport={s_mt:.7f} rel.diff={abs(s_dir-s_mt)/s_dir:.1e} "
            f"norm.err={norm_err:.1e}  q=2s_T={q:.5f}  q*sqrt(T)={q*math.sqrt(T):.4f}  bound={low:.2e}  2p_2T(o,o)={2*u2[0]:.2e}")
    bad = abs(s_dir - s_mt) > 1e-6 * s_dir or q < low or norm_err > 1e-6
    if ref is not None:
        line += f"  author's q={ref:.5f}"
        bad = bad or abs(q - ref) > 2e-5
    print(line + ("   AGAINST" if bad else "   ok"), flush=True)
    return not bad
ok = True
for k, T, ref in ((3, 1, 0.39368), (3, 2, 0.23831), (3, 4, 0.14462), (3, 8, 0.09057), (3, 16, 0.05941),
                  (6, 0.5, 0.40340), (6, 1, 0.25567), (6, 2, 0.17024), (6, 4, 0.11697),
                  (6, 0.1, None), (6, 0.2, None), (6, 0.3, None), (4, 1, None), (4, 4, None)):
    ok = run(k, float(T), ref) and ok
print("GUIDE PASS (proves nothing)" if ok else "GUIDE SPEAKS AGAINST")
sys.exit(0 if ok else 1)
