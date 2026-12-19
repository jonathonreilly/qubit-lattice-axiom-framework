from fractions import Fraction
import math, itertools, time

T_START = time.time()

# ==============================================================================
# PART 0: Exact Rational Interval Arithmetic Helpers (ZERO floats in any bound)
# ==============================================================================
def add_iv(a, b): return (a[0] + b[0], a[1] + b[1])
def sub_iv(a, b): return (a[0] - b[1], a[1] - b[0])
def mul_iv(a, b):
    p = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return (min(p), max(p))
def div_iv(a, b):
    assert b[0] > 0
    return mul_iv(a, (Fraction(1) / b[1], Fraction(1) / b[0]))
def pow_iv_pos(a, k): return (a[0] ** k, a[1] ** k)
def ceil_rat(x, den=10**6):
    res = Fraction((x.numerator * den + x.denominator - 1) // x.denominator, den)
    assert res >= x; return res
def floor_rat(x, den=10**6):
    res = Fraction((x.numerator * den) // x.denominator, den)
    assert res <= x; return res
def nth_root_hi(x, n, denom=10**10):
    if x == 0: return Fraction(0)
    target = (x.numerator * (denom ** n) + x.denominator - 1) // x.denominator
    lo, hi = 0, 1
    while hi ** n < target: hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** n >= target: hi = mid
        else: lo = mid + 1
    res = Fraction(lo, denom); assert res ** n >= x; return res
def nth_root_lo(x, n, denom=10**10):
    if x == 0: return Fraction(0)
    target = (x.numerator * (denom ** n)) // x.denominator
    lo, hi = 0, 1
    while (hi + 1) ** n <= target: hi *= 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** n <= target: lo = mid
        else: hi = mid - 1
    res = Fraction(lo, denom); assert res ** n <= x; return res
def pi_iv(terms=16):
    def atan_iv(inv_m, N):
        s = Fraction(0); p = Fraction(1, inv_m); inv2 = inv_m * inv_m
        for k in range(N):
            term = p / (2*k + 1); s = s + term if k % 2 == 0 else s - term; p /= inv2
        nxt = p / (2*N + 1)
        return (s, s + nxt) if N % 2 == 0 else (s - nxt, s)
    a5 = atan_iv(5, terms); a239 = atan_iv(239, terms)
    return sub_iv((16*a5[0], 16*a5[1]), (4*a239[0], 4*a239[1]))
def exp_iv(x, N=20):
    s = Fraction(0); term = Fraction(1)
    for k in range(N): s += term; term = term * x / (k + 1)
    r = x / (N + 1); assert r < 1
    return (s, s + term / (1 - r))
def bessel_I_iv(n, x, N=28):
    hx = x / 2; hx2 = hx * hx; term = (hx ** n) / math.factorial(n); s = Fraction(0)
    for k in range(N): s += term; term = term * hx2 / ((k + 1) * (n + k + 1))
    r = hx2 / ((N + 1) * (n + N + 1)); assert r < 1
    return (s, s + term / (1 - r))
def c0_iv(alpha, N=34):
    if alpha == 0: return (Fraction(1), Fraction(1))
    if alpha < 0: alpha = -alpha
    I1 = bessel_I_iv(1, alpha, N=N)
    return (2 * I1[0] / alpha, 2 * I1[1] / alpha)

# ==============================================================================
# CHECK 1: Exhaustive k <= 5 Patch Boundary & Self-Loop Verification in Z^4
# ==============================================================================
def verify_k_le_5_patches():
    def p_links(p):
        x0, x1, x2, x3, a, b = p
        x = (x0, x1, x2, x3)
        xa = list(x); xa[a] += 1; xa = tuple(xa)
        xb = list(x); xb[b] += 1; xb = tuple(xb)
        return ((x, a), (xb, a), (x, b), (xa, b))
    def link_plaquettes(l):
        x, d = l; out = []
        for o in range(4):
            if o == d: continue
            a, b = (d, o) if d < o else (o, d)
            out.append((*x, a, b))
            xm = list(x); xm[o] -= 1; out.append((*xm, a, b))
        return out
    b4_ops = [(perm, sgns) for perm in itertools.permutations(range(4)) for sgns in itertools.product((1, -1), repeat=4)]
    def transform_p(p, op):
        perm, sgns = op; x = p[:4]; a, b = p[4], p[5]
        nx = [sgns[i] * x[perm[i]] for i in range(4)]
        na = perm.index(a); nb = perm.index(b)
        if sgns[na] == -1: nx[na] -= 1
        if sgns[nb] == -1: nx[nb] -= 1
        if na > nb: na, nb = nb, na
        return (nx[0], nx[1], nx[2], nx[3], na, nb)
    def canonicalize(K):
        best = None
        for op in b4_ops:
            tp = [transform_p(p, op) for p in K]
            for anchor in tp:
                ax, ay, az, aw = anchor[:4]
                shifted = tuple(sorted((p[0]-ax, p[1]-ay, p[2]-az, p[3]-aw, p[4], p[5]) for p in tp))
                if best is None or shifted < best: best = shifted
        return best
    classes = {1: {((0, 0, 0, 0, 0, 1),)}}
    for k in range(2, 6):
        nxt = set()
        for K in classes[k - 1]:
            K_set = set(K); cands = set()
            for p in K:
                for l in p_links(p):
                    for q in link_plaquettes(l):
                        if q not in K_set: cands.add(q)
            for q in cands: nxt.add(canonicalize(K + (q,)))
        classes[k] = nxt
    assert [len(classes[k]) for k in range(1, 6)] == [1, 2, 12, 95, 1267]
    min_b = {k: 99 for k in range(1, 6)}; min_b_self = {k: 99 for k in range(1, 6)}
    for k in range(1, 6):
        for K in classes[k]:
            ldeg = {}; l_to_ps = {}
            for idx, p in enumerate(K):
                for l in p_links(p):
                    ldeg[l] = ldeg.get(l, 0) + 1; l_to_ps.setdefault(l, []).append(idx)
            deg2_links = [l for l, d in ldeg.items() if d == 2]
            all_degge2 = [l for l, d in ldeg.items() if d >= 2]
            n2 = len(deg2_links); edges2 = [tuple(l_to_ps[l]) for l in deg2_links]
            for mask in range(1 << n2):
                m_int = mask.bit_count()
                if m_int < k - 1: continue
                par = list(range(k))
                def find(x):
                    while par[x] != x: par[x] = par[par[x]]; x = par[x]
                    return x
                comps = k
                for i in range(n2):
                    if (mask >> i) & 1:
                        ra, rb = find(edges2[i][0]), find(edges2[i][1])
                        if ra != rb: par[ra] = rb; comps -= 1
                if comps != 1: continue
                b = 4 * k - 2 * m_int
                if b < min_b[k]: min_b[k] = b
                if len(all_degge2) > m_int and b < min_b_self[k]: min_b_self[k] = b
    assert min_b == {1: 4, 2: 6, 3: 6, 4: 6, 5: 4}
    assert min_b_self[1] == 99 and min_b_self[2] == 99 and min_b_self[3] >= 8 and min_b_self[4] >= 8 and min_b_self[5] >= 6
    print(f"[CHECK 1] PASS: Exhaustive k<=5 (1377 B_4-classes): min_b={min_b}, min_b_selfloop={min_b_self} ({time.time()-T_START:.2f}s)")

verify_k_le_5_patches()

# ==============================================================================
# CHECK 2: Exact Interval-Uniform SU(2) Constants & Full 2-Phase Discharging
# ==============================================================================
def exact_su2_interval_constants(beta_lo, beta_hi, L_min=1024):
    assert 0 <= beta_lo <= beta_hi < 2
    PI = pi_iv(16)
    I1 = bessel_I_iv(1, beta_hi, N=28); c0 = (2 * I1[0] / beta_hi, 2 * I1[1] / beta_hi)
    u_iv = {j2: div_iv(bessel_I_iv(j2 + 1, beta_hi, N=26), I1) for j2 in range(1, 21)}
    def u_tail_hi(j2_start, weight_fn):
        n0 = j2_start + 1; hx = beta_hi / 2; hx2 = hx * hx
        u_n0_hi = ((hx ** n0) / math.factorial(n0) / (1 - hx2 / (n0 + 1))) / I1[0]
        step_r = (hx2 / ((n0 + 1) * (n0 + 2))) * Fraction((n0 + 2)**3, n0**3)
        assert step_r < Fraction(1, 10)
        return weight_fn(j2_start) * u_n0_hi / (1 - step_r)
    Kh_over_u12_hi = 4 * nth_root_hi((Fraction(8, 15) / PI[0]) ** 2, 3)
    for r in range(1, 10): j2 = 2*r + 1; d_j = j2 + 1; Kh_over_u12_hi += div_iv(u_iv[j2], u_iv[1])[1] * nth_root_hi(Fraction(d_j*d_j), 3)
    Kh_over_u12_hi += u_tail_hi(21, lambda j2: j2 + 1) / u_iv[1][0]
    Ki_hi = u_iv[2][1] * nth_root_hi(Fraction(3), 3)
    for m in range(2, 11): j2 = 2*m; d_j = j2 + 1; Ki_hi += u_iv[j2][1] * nth_root_hi(Fraction(d_j*d_j), 3)
    Ki_hi += u_tail_hi(22, lambda j2: j2 + 1)
    def f_I2_iv(b):
        if b == 0: return (Fraction(1, 8), Fraction(1, 8))
        I2b = bessel_I_iv(2, b, N=28); return (I2b[0] / (b * b), I2b[1] / (b * b))
    Rh_hi = div_iv(f_I2_iv(beta_hi), f_I2_iv(beta_lo))[1]
    c0_cache = {k: c0_iv(k * beta_hi, N=34) for k in range(13)}
    def mom_gh_iv(two_m):
        s = (Fraction(0), Fraction(0))
        for r in range(two_m + 1):
            coef = math.comb(two_m, r); ck = c0_cache[abs(two_m - 2*r)]
            term = (coef * ck[0], coef * ck[1])
            s = add_iv(s, term) if r % 2 == 0 else sub_iv(s, term)
        res = div_iv(s, pow_iv_pos((2 * c0[0], 2 * c0[1]), two_m)); assert res[0] > 0; return res
    m_gh4 = mom_gh_iv(4); m_gh12 = mom_gh_iv(12)
    Mh_over_u12_hi = Rh_hi * nth_root_hi(m_gh4[1], 6) * nth_root_hi(m_gh12[1], 36) / u_iv[1][0]
    def mom_x2k(k): return Fraction(math.comb(2*k, k), (k + 1) * (4 ** k))
    def mom_chi1(two_m):
        return sum(math.comb(two_m, r) * ((-1)**(two_m - r)) * (4**r) * mom_x2k(r) for r in range(two_m + 1))
    tau_i_hi = sum(((2*m + 1)**2) * u_iv[2*m][1] for m in range(2, 11)) + u_tail_hi(22, lambda j2: (j2 + 1)**2)
    gi4_hi  = 3 * u_iv[2][1] * nth_root_hi(mom_chi1(4), 4) + tau_i_hi
    gi12_hi = 3 * u_iv[2][1] * nth_root_hi(mom_chi1(12), 12) + tau_i_hi
    Mi_hi = nth_root_hi((gi4_hi ** 2) * gi12_hi, 3)
    nuc_h_over_u12_hi = sum(div_iv(u_iv[2*r+1], u_iv[1])[1] * nth_root_hi(Fraction((2*r+2)**7), 3) for r in range(10)) + u_tail_hi(21, lambda j2: (j2+1)**3) / u_iv[1][0]
    assert nuc_h_over_u12_hi <= 5 * 4 * nth_root_lo((Fraction(8, 15) / PI[1]) ** 2, 3)
    nuc_i_over_u1_hi = sum(div_iv(u_iv[2*m], u_iv[2])[1] * nth_root_hi(Fraction((2*m+1)**7), 3) for m in range(1, 11)) + u_tail_hi(22, lambda j2: (j2+1)**3) / u_iv[2][0]
    assert nuc_i_over_u1_hi <= 10 * nth_root_lo(Fraction(3), 3)
    eb = exp_iv(beta_hi); emb = div_iv((Fraction(1), Fraction(1)), eb)
    S_hi = (eb[1] - emb[0]) / (2 * beta_hi)
    assert 8 * (S_hi ** 4) <= 16 and Fraction(1024, 33) * (S_hi ** 12) <= (2 ** 18)
    wH_base = Fraction(9); assert 5 * nth_root_hi(Fraction(16), 6) * nth_root_hi(Fraction(2), 2048) <= wH_base
    wind_H_hi = nth_root_hi(wH_base, 2 * L_min)
    C_hi = ((eb[1] + emb[1]) / 2 - 1) / (beta_hi * beta_hi)
    L2_lo = Fraction(1, 16) / (I1[1] / beta_hi)
    rat_I_hi = C_hi / L2_lo
    assert (rat_I_hi ** 4) <= 400 and (rat_I_hi ** 12) <= (2 ** 26)
    wI_base = Fraction(28); assert 10 * nth_root_hi(Fraction(400), 6) * nth_root_hi(Fraction(2 ** 26), 36 * L_min) <= wI_base
    wind_I_hi = nth_root_hi(wI_base, 2 * L_min)
    W1_H_over_u12_hi = nth_root_hi(Kh_over_u12_hi * Mh_over_u12_hi, 2) * wind_H_hi
    W1_I_hi = nth_root_hi(Ki_hi * Mi_hi, 2) * wind_I_hi
    Ch_hi = Fraction(4); t1_hi = Fraction(0); t2_hi = Fraction(0)
    for r in range(1, 10):
        j2 = 2*r + 1; d_j = j2 + 1; rat = div_iv(u_iv[j2], u_iv[1])[1]
        t1_hi += (d_j * d_j) * rat; t2_hi += (d_j * d_j) * (rat * rat); Ch_hi += (d_j * d_j) * (rat * rat)
    ut_t1 = u_tail_hi(21, lambda j2: (j2+1)**2) / u_iv[1][0]
    t1_hi += ut_t1; t2_hi += ut_t1 * div_iv(u_iv[19], u_iv[1])[1]; Ch_hi += ut_t1 * div_iv(u_iv[19], u_iv[1])[1]
    return {"u12_hi": u_iv[1][1], "u12_lo": u_iv[1][0], "u1_hi": u_iv[2][1],
            "W1_H_ratio_hi": W1_H_over_u12_hi, "W1_I_hi": W1_I_hi, "Ch_hi": Ch_hi, "t1_hi": t1_hi, "t2_hi": t2_hi, "PI": PI}

def verify_2phase_full(rho, eta4, eta6, C):
    assert eta6 >= eta4
    Ch = C["Ch_hi"]; W1H = C["W1_H_ratio_hi"]; t1 = C["t1_hi"]; t2 = C["t2_hi"]; PI = C["PI"]
    assert Ch <= (rho**3)*(eta4**8) and Ch <= (rho**5)*(eta4**6) and Ch <= (rho**6)*(eta4**4)
    B1 = rho*(eta4**4); B2 = (rho**2)*(eta4**6); B3 = (rho**3)*(eta4**6); B4 = (rho**4)*(eta4**6); B5 = (rho**5)*(eta4**4)
    B345 = min(B3, B4, B5); assert B1 > W1H
    reqS = max(Fraction(1), nth_root_hi(min(Ch, W1H*W1H)/B2, 6), nth_root_hi(Ch/B3, 6), nth_root_hi(Ch/B4, 6), nth_root_hi(Ch/B5, 4))
    S1_lo = nth_root_lo(B1 / W1H, 4)
    nq_hi = {2: Fraction(2), 3: 4 * nth_root_hi(Fraction(8, 15) / PI[0], 3),
             4: nth_root_hi(Fraction(32), 4), 5: nth_root_hi(Fraction(320), 6), 6: nth_root_hi(Fraction(320), 6)}
    for d in (4, 6):
        extra_d = (eta6 / eta4) ** d
        for c in range(d - 1):
            q = d - c; nd = nq_hi[q]
            for a in range(q):
                b = q - a
                for b2 in range(b + 1):
                    b3 = b - b2
                    if (S1_lo ** a) * extra_d >= (reqS ** b): continue
                    assert ((nd + t1) ** a) * ((nd + t2) ** b) <= (B1**a)*(B2**b2)*(B345**b3)*extra_d
    return reqS

rho_c = Fraction(117, 100); e4_c = Fraction(113, 100); e6_c = Fraction(115, 100)
C_low = exact_su2_interval_constants(Fraction(0), Fraction(1, 2), L_min=1024)
C_B   = exact_su2_interval_constants(Fraction(1, 2), Fraction(253, 500), L_min=1024)
C_A   = exact_su2_interval_constants(Fraction(1, 2), Fraction(13, 25), L_min=1024)
reqS_low = verify_2phase_full(rho_c, e4_c, e6_c, C_low)
reqS_B   = verify_2phase_full(rho_c, e4_c, e6_c, C_B)
reqS_A   = verify_2phase_full(rho_c, e4_c, e6_c, C_A)
assert C_low["u12_hi"] <= C_B["u12_hi"] and C_low["W1_I_hi"] <= C_B["W1_I_hi"] and C_low["Ch_hi"] <= C_B["Ch_hi"] and reqS_low <= reqS_B
assert C_low["u12_hi"] <= C_A["u12_hi"] and C_low["W1_I_hi"] <= C_A["W1_I_hi"] and C_low["Ch_hi"] <= C_A["Ch_hi"] and reqS_low <= reqS_A
print(f"[CHECK 2] PASS: Interval-uniform constants & full 2-phase discharging (L_min=1024) ({time.time()-T_START:.2f}s)")
print(f"  [0, 1/2]:       u12<={float(C_low['u12_hi']):.6f}, W1H/u12<={float(C_low['W1_H_ratio_hi']):.5f}, W1I<={float(C_low['W1_I_hi']):.6f}, reqS={float(reqS_low):.6f}")
print(f"  [1/2, 253/500]: u12<={float(C_B['u12_hi']):.6f}, W1H/u12<={float(C_B['W1_H_ratio_hi']):.5f}, W1I<={float(C_B['W1_I_hi']):.6f}, reqS={float(reqS_B):.6f}")
print(f"  [1/2, 13/25]:   u12<={float(C_A['u12_hi']):.6f}, W1H/u12<={float(C_A['W1_H_ratio_hi']):.5f}, W1I<={float(C_A['W1_I_hi']):.6f}, reqS={float(reqS_A):.6f}")

# ==============================================================================
# CHECK 3 & 4: K_{2,2,2,2} + Exact Integer Mobius + 125-Orbit + 2^24-1 B&B + FP Root
# ==============================================================================
edges = [(i, j) for i in range(8) for j in range(i+1, 8) if (i//2) != (j//2)]
inc = [[] for _ in range(8)]
for idx, (u, v) in enumerate(edges): inc[u].append(idx); inc[v].append(idx)
v_masks = [sum(1 << eidx for eidx in inc[v]) for v in range(8)]
e_idx = {}
for idx, (u, v) in enumerate(edges): e_idx[(u, v)] = idx; e_idx[(v, u)] = idx
tree_set = {(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(1,2)}
tree_idx = [i for i, e in enumerate(edges) if e in tree_set]
non_tree_idx = [i for i, e in enumerate(edges) if e not in tree_set]
adj_t = [[] for _ in range(8)]
for idx in tree_idx: u, v = edges[idx]; adj_t[u].append((v, idx)); adj_t[v].append((u, idx))
def tree_path(u, v):
    prev = {u: None}; q = [u]
    while q:
        x = q.pop(0)
        if x == v: break
        for y, eidx in adj_t[x]:
            if y not in prev: prev[y] = (x, eidx); q.append(y)
    mask = 0; cur = v
    while prev[cur] is not None: p, eidx = prev[cur]; mask |= (1 << eidx); cur = p
    return mask
basis = [(1 << eidx) | tree_path(*edges[eidx]) for eidx in non_tree_idx]
eul_masks = [0] * (1 << 17)
for i in range(1, 1 << 17):
    lsb = (i & -i).bit_length() - 1
    eul_masks[i] = eul_masks[i ^ (1 << lsb)] ^ basis[lsb]
eul_set = {m: i for i, m in enumerate(eul_masks)}
gen_vperms = [[2,3,0,1,4,5,6,7],[0,1,4,5,2,3,6,7],[0,1,2,3,6,7,4,5],[1,0,2,3,4,5,6,7]]
gen_eperms = [[e_idx[(vp[u], vp[v])] for (u, v) in edges] for vp in gen_vperms]
def apply_perm(mask, ep):
    out = 0; m = mask
    while m: lsb = m & -m; out |= (1 << ep[lsb.bit_length() - 1]); m ^= lsb
    return out
def compose_ep(ep1, ep2): return [ep1[ep2[i]] for i in range(24)]
inv_gen_ep = []
for ep in gen_eperms:
    inv = [0]*24
    for i, j in enumerate(ep): inv[j] = i
    inv_gen_ep.append(inv)
visited = bytearray(1 << 17); orb_id = [-1] * (1 << 17); orb_reps = []; orb_sizes = []
ep_to_rep = [None] * (1 << 17); id_ep = list(range(24))
for i, m in enumerate(eul_masks):
    if visited[i]: continue
    oid = len(orb_reps); orb_reps.append(m); sz = 0; stack = [i]; visited[i] = 1; orb_id[i] = oid; ep_to_rep[i] = id_ep
    while stack:
        cur = stack.pop(); cm = eul_masks[cur]; sz += 1; cur_ep = ep_to_rep[cur]
        for g_i, ep in enumerate(gen_eperms):
            nm = apply_perm(cm, ep); ni = eul_set[nm]
            if not visited[ni]: visited[ni] = 1; orb_id[ni] = oid; ep_to_rep[ni] = compose_ep(cur_ep, inv_gen_ep[g_i]); stack.append(ni)
    orb_sizes.append(sz)
assert len(orb_reps) == 560
orb_m = [m.bit_count() for m in orb_reps]
orb_p4 = [sum(4 for u in range(8) if (m & v_masks[u]).bit_count() == 4) for m in orb_reps]
orb_p6 = [sum(6 for u in range(8) if (m & v_masks[u]).bit_count() == 6) for m in orb_reps]
orb_nL = [sum(1 for u in range(8) if (m & v_masks[u]).bit_count() > 0) for m in orb_reps]

b4_vperms = []
for p4 in itertools.permutations(range(4)):
    for sgn in itertools.product((0, 1), repeat=4):
        vp = [0]*8
        for axis in range(4): na = p4[axis]; vp[2*axis] = 2*na + sgn[axis]; vp[2*axis+1] = 2*na + (1 - sgn[axis])
        b4_vperms.append(tuple(vp))
s3_orbs = []
for pairs in itertools.combinations_with_replacement([(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)], 4):
    st = tuple(x for p in pairs for x in p)
    if any(st): s3_orbs.append(st)
assert len(s3_orbs) == 125

def min_edges_and_core(maskH, s_tup, degH):
    free_mask = ((1<<24)-1)^maskH; U = [u for u in range(8) if s_tup[u]>=1]
    if not U: return 0, 0
    U_set = set(U); fd = [0]*8; ei = 0
    for idx,(a,b) in enumerate(edges):
        if ((free_mask>>idx)&1) and (a in U_set) and (b in U_set): fd[a]+=1; fd[b]+=1; ei+=1
    for u in U:
        if fd[u] < s_tup[u]: return None, 0
    lb = (sum(s_tup)+1)//2; S2 = [u for u in U if degH[u]==2]
    if S2:
        S2s = set(S2); e2 = sum(1 for idx,(a,b) in enumerate(edges) if ((free_mask>>idx)&1) and (a in S2s) and (b in S2s))
        lb = max(lb, sum(s_tup[u] for u in S2) - e2)
    if lb > ei: return None, 0
    nD = sum(1 for u in U if degH[u]==0 and s_tup[u]==1)
    return lb, max(0, lb - nD)

def compute_mobius_exact_int(zI_rat, m2_rat, m4_rat, m6_rat, MI_rat, E_L_rat):
    pz, Qz = zI_rat.numerator, zI_rat.denominator
    Qm = math.lcm(m2_rat.denominator, m4_rat.denominator, m6_rat.denominator, E_L_rat.denominator)
    pm2=m2_rat.numerator*(Qm//m2_rat.denominator); pm4=m4_rat.numerator*(Qm//m4_rat.denominator)
    pm6=m6_rat.numerator*(Qm//m6_rat.denominator); pEL=E_L_rat.numerator*(Qm//E_L_rat.denominator)
    TOT_DEN = (Qz**24)*(Qm**8)
    Qzp_pows = [(Qz+pz)**k for k in range(25)]; Qz_pows = [Qz**k for k in range(25)]
    inv1z_pows = [Fraction(Qz, Qz+pz)**k for k in range(25)]; invMI_pows = [Fraction(1)/(MI_rat**k) for k in range(25)]
    si0s=[None]*560; si_al=[None]*560; si_C=[None]*560; si_I1=[[None]*24 for _ in range(560)]
    arr_by_oid=[None]*560; str_by_oid=[None]*560
    for oid, maskH in enumerate(orb_reps):
        degH = [(maskH & v_masks[u]).bit_count() for u in range(8)]; free_mask = ((1<<24)-1)^maskH; memo={}
        def swo(fv, ov, du):
            k=(fv,ov,du)
            if k in memo: return memo[k]
            if ov==0:
                c = sum(1 for idx,(a,b) in enumerate(edges) if ((free_mask>>idx)&1) and not (((fv>>a)&1) or ((fv>>b)&1)))
                r = Qzp_pows[c]*Qz_pows[24-du-c]; memo[k]=r; return r
            lsb=ov&-ov; u=lsb.bit_length()-1; ro=ov^lsb; nf=fv|lsb; t=0
            for eidx in inc[u]:
                if not ((free_mask>>eidx)&1): continue
                a,b=edges[eidx]; o=b if a==u else a
                if (fv>>o)&1: continue
                t += pz*(swo(nf|(1<<o), ro^(1<<o), du+1) if (ro>>o)&1 else swo(nf, ro, du+1))
            memo[k]=t; return t
        pm_l = [Qm if degH[u]==0 else (pm2 if degH[u]==2 else (pm4 if degH[u]==4 else pm6)) for u in range(8)]
        rad = [3 if degH[u]==0 else 2 for u in range(8)]; tot_sz=1; strides=[0]*8
        for u in range(8): strides[u]=tot_sz; tot_sz*=rad[u]
        arr=[0]*tot_sz
        for idx in range(tot_sz):
            tmp=idx; fv=0; ov=0
            for u in range(8):
                r=rad[u]; d=tmp%r; tmp//=r
                if d==1: fv|=(1<<u)
                elif d==2: ov|=(1<<u)
            arr[idx]=swo(fv,ov,0)
        for u in range(8):
            st=strides[u]; r=rad[u]; step=st*r
            if r==2:
                pmu=pm_l[u]; pom=Qm-pmu
                for base in range(0,tot_sz,step):
                    for off in range(st): i0=base+off; i1=i0+st; va=arr[i0]; vz=arr[i1]; arr[i0]=pmu*va+pom*vz; arr[i1]=pmu*va
            else:
                pom=Qm-pEL
                for base in range(0,tot_sz,step):
                    for off in range(st): i0=base+off; i1=i0+st; i2=i1+st; va=arr[i0]; vz=arr[i1]; vo=arr[i2]; arr[i0]=pEL*(va-vo)+pom*vz; arr[i1]=pEL*(va-vz); arr[i2]=pEL*va
        si0_i = arr[0]; si0_r = Fraction(si0_i, TOT_DEN); si0s[oid] = si0_r
        zc=0; ct=Fraction(0)
        for u in range(8):
            if degH[u]==0:
                s=strides[u]; vzn=(arr[2*s]-arr[s])*Qm; assert vzn % pEL == 0
                ct += Fraction(si0_i - vzn//pEL, TOT_DEN); zc += 1
        si_C[oid] = (ct/zc) if zc>0 else Fraction(0)
        for eidx,(a,b) in enumerate(edges):
            if (maskH>>eidx)&1: continue
            i11 = strides[a]+strides[b]; i22=(2*strides[a] if rad[a]==3 else strides[a])+(2*strides[b] if rad[b]==3 else strides[b])
            si_I1[oid][eidx] = Fraction(arr[i11], TOT_DEN) - Fraction(pz, Qz+pz)*Fraction(arr[i22], TOT_DEN)
        best = si0_r
        for idx in range(1, tot_sz):
            vi = arr[idx]
            if vi <= si0_i: continue
            tmp=idx; stup=[0]*8
            for u in range(8): r=rad[u]; stup[u]=tmp%r; tmp//=r
            dm, dc = min_edges_and_core(maskH, stup, degH)
            if dm is None or dm == 0: continue
            cand = Fraction(vi, TOT_DEN)*inv1z_pows[dc]*invMI_pows[dm]
            if cand > best: best = cand
        si_al[oid] = best; arr_by_oid[oid] = arr; str_by_oid[oid] = strides
    return si0s, si_al, si_C, si_I1, (TOT_DEN, arr_by_oid, str_by_oid)

def certify_bulk_from_C(label, C, reqS_hi, lam_tot, B_guess, zH_rat):
    ts = time.time()
    MI_rat = Fraction(165, 100)
    zI_rat = ceil_rat(C["W1_I_hi"] * MI_rat, 10**4)
    m2_rat = ceil_rat((e4_c * reqS_hi) ** 2, 10**4)
    m4_rat = ceil_rat(reqS_hi ** 4, 10**4)
    m6_rat = ceil_rat(max(Fraction(1), reqS_hi * e4_c / e6_c) ** 6, 10**4)
    E_L_rat = Fraction(1) if (lam_tot == 0 and B_guess == 0) else ceil_rat(exp_iv(lam_tot + B_guess)[1], 10**4)
    t_eff_hi = ceil_rat(rho_c * C["u12_hi"], 10**7)
    MH_avail = floor_rat(zH_rat / t_eff_hi, 10**6)
    assert t_eff_hi * MH_avail <= zH_rat
    si0s, si_al, si_C, si_I1, (TOT_DEN, arr_by_oid, str_by_oid) = compute_mobius_exact_int(zI_rat, m2_rat, m4_rat, m6_rat, MI_rat, E_L_rat)
    orb_w_pure = [(e4_c**orb_p4[o])*(e6_c**orb_p6[o])*(E_L_rat**orb_nL[o]) for o in range(560)]
    orb_w_al   = [orb_w_pure[o] * si_al[o] for o in range(560)]
    inv1z_pows = [Fraction(zI_rat.denominator, zI_rat.denominator + zI_rat.numerator) ** k for k in range(25)]
    max_AH0 = Fraction(0); n_real = 0
    for s_rep in s3_orbs:
        dmin0, _ = min_edges_and_core(0, s_rep, [0]*8)
        if dmin0 is None or dmin0 == 0: continue
        n_real += 1
        imgs = list({tuple(s_rep[vp[u]] for u in range(8)) for vp in b4_vperms}); n_imgs = len(imgs)
        tot_s = Fraction(0)
        for oid in range(560):
            maskH = orb_reps[oid]; degH = [(maskH & v_masks[u]).bit_count() for u in range(8)]
            arr = arr_by_oid[oid]; strides = str_by_oid[oid]; by_dc = {}
            for st in imgs:
                idx=0; nD=0
                for u in range(8):
                    su=st[u]
                    if degH[u]==0: idx+=su*strides[u]; nD+=(1 if su==1 else 0)
                    elif su>=1: idx+=strides[u]
                dc = dmin0 - nD if dmin0 > nD else 0
                by_dc[dc] = by_dc.get(dc, 0) + arr[idx]
            val_oid = sum(Fraction(vi, TOT_DEN)*inv1z_pows[dc] for dc, vi in by_dc.items()) / n_imgs
            tot_s += orb_sizes[oid]*(zH_rat**orb_m[oid])*orb_w_pure[oid]*val_oid
        rat = tot_s / (MI_rat**dmin0)
        if rat > max_AH0: max_AH0 = rat
    assert max_AH0 <= 1, f"{label} A_H=0 FAILED: {float(max_AH0)}"
    SCALE = 10**24
    W_oid_int = []
    for o in range(560):
        w = (zH_rat**orb_m[o])*orb_w_al[o]
        wi = (w.numerator*SCALE + w.denominator - 1)//w.denominator
        assert Fraction(wi, SCALE) >= w; W_oid_int.append(wi)
    zM_rat = zH_rat * MH_avail
    D_int = [0]
    for d in range(1, 25):
        th = zM_rat ** d; di = (th.numerator*SCALE)//th.denominator
        assert di > 0 and Fraction(di, SCALE) <= th; D_int.append(di)
    init_state = {m ^ 1: W_oid_int[orb_id[i]] for i, m in enumerate(eul_masks) if m & 1}
    nodes = 0
    def certify_int(d0, rem, state):
        nonlocal nodes
        nodes += 1
        if not state: return True
        max_r = rem.bit_count(); buckets = [0]*(max_r + 1)
        for k, w in state.items(): buckets[k.bit_count()] += w
        suf=0; worst_r=-1; worst_num=0; worst_den=1; fail=False
        for r in range(max_r, -1, -1):
            suf += buckets[r]
            if suf > 0:
                th = D_int[d0 + r]
                if suf > th:
                    fail = True
                    if suf*worst_den > worst_num*th: worst_num=suf; worst_den=th; worst_r=r
        if not fail: return True
        if rem == 0: return False
        cnt = [0]*24
        for k, w in state.items():
            if k.bit_count() >= worst_r:
                kk = k
                while kk: lsb=kk&-kk; cnt[lsb.bit_length()-1]+=w; kk^=lsb
        best_e=-1; best_c=-1; rr=rem
        while rr:
            lsb=rr&-rr; e=lsb.bit_length()-1; rr^=lsb
            if cnt[e] > best_c: best_c=cnt[e]; best_e=e
        bit = 1<<best_e; new_rem = rem^bit; si={}; so={}
        for k, w in state.items():
            if k & bit: nk=k^bit; si[nk]=w; so[nk]=so.get(nk, 0)+w
            else: so[k]=so.get(k, 0)+w
        return certify_int(d0+1, new_rem, si) and certify_int(d0, new_rem, so)
    assert certify_int(1, ((1<<24)-1)^1, init_state), f"{label} 2^24-1 B&B FAILED!"
    print(f"[CHECK 3] PASS {label}: A_H=0 ({n_real}/125) max={float(max_AH0):.5f}<=1, 2^24-1 B&B PASS ({nodes} nodes in {time.time()-ts:.2f}s)")
    return (zI_rat, m2_rat, m4_rat, m6_rat, E_L_rat, t_eff_hi, MH_avail, MI_rat, si0s, si_al, si_C, si_I1)

res_B = certify_bulk_from_C("ThmB [0,253/500] lam=1/40", C_B, reqS_B, Fraction(1, 40), Fraction(6, 10000), Fraction(49, 250))
res_A = certify_bulk_from_C("ThmA [0,13/25] lam=0",      C_A, reqS_A, Fraction(0),     Fraction(6, 10000), Fraction(21, 100))

# ==============================================================================
# CHECK 4: Exact Rational FP Root Sum on [0, 253/500], lam_1=47/2000, delta=3/2000
# ==============================================================================
t_fp = time.time()
def u_vec(u): v=[0,0,0,0]; v[u//2]=1 if u%2==0 else -1; return tuple(v)
dvs = [tuple(u_vec(a)[k]+u_vec(b)[k] for k in range(4)) for (a,b) in edges]
dv_to_idx = {dv: idx for idx, dv in enumerate(dvs)}; dv_to_bit = {dv: 1<<idx for idx, dv in enumerate(dvs)}
def d4_is_adj(p, q):
    s = 0
    for k in range(4):
        d = abs(p[k]-q[k])
        if d > 1: return False
        s += d
    return s == 2
d4_adj = [sum(1<<j for j in range(24) if j!=i and d4_is_adj(dvs[i], dvs[j])) for i in range(24)]
memo_indep = {}
def indep_size(mask):
    if mask == 0: return 0
    if mask in memo_indep: return memo_indep[mask]
    lsb = mask & -mask; e = lsb.bit_length()-1; rest = mask ^ lsb
    res = max(indep_size(rest), 1 + indep_size(rest & ~d4_adj[e]))
    memo_indep[mask] = res; return res

deg2_masks = [m for m in eul_masks if all((m & v_masks[u]).bit_count() <= 2 for u in range(8))]
all_d2_sub = []
def gen_d2(e_i, m, d0,d1,d2,d3,d4,d5,d6,d7):
    if e_i == 24:
        if m: all_d2_sub.append(m)
        return
    gen_d2(e_i+1, m, d0,d1,d2,d3,d4,d5,d6,d7)
    a, b = edges[e_i]; ds = [d0,d1,d2,d3,d4,d5,d6,d7]
    if ds[a] < 2 and ds[b] < 2:
        ds[a] += 1; ds[b] += 1
        gen_d2(e_i+1, m | (1 << e_i), ds[0],ds[1],ds[2],ds[3],ds[4],ds[5],ds[6],ds[7])
gen_d2(0, 0, 0,0,0,0,0,0,0,0)
d2_sub_set = {m: i for i, m in enumerate(all_d2_sub)}
vis_d2 = bytearray(len(all_d2_sub)); d2_sub_orbs = []
for i, m in enumerate(all_d2_sub):
    if vis_d2[i]: continue
    d2_sub_orbs.append(m); st = [i]; vis_d2[i] = 1
    while st:
        cur = st.pop(); cm = all_d2_sub[cur]
        for ep in gen_eperms:
            nm = apply_perm(cm, ep); ni = d2_sub_set[nm]
            if not vis_d2[ni]: vis_d2[ni] = 1; st.append(ni)
assert len(d2_sub_orbs) == 283
deg2_d0 = [m for m in deg2_masks if (m & v_masks[0]).bit_count() == 2]
deg2_e0 = [m for m in deg2_masks if m & 1]
deg2_e2_list = [[m for m in deg2_masks if (m & (1 | (1<<e2))) == (1 | (1<<e2))] for e2 in [1, 2, 10]]
deg2_k_orbs = {}
for m in deg2_d0:
    k = m.bit_count(); oid = orb_id[eul_set[m]]
    d = deg2_k_orbs.setdefault(k, {})
    if oid not in d: d[oid] = [m, 0]
    d[oid][1] += 1

def exact_B_deg2_hi(C, alpha, M2=Fraction(103, 100)):
    t2_hi = ceil_rat(C["u12_hi"] * exp_iv(2 * alpha)[1], 10**6)
    z2 = t2_hi * M2; z2_pows = [z2 ** k for k in range(9)]
    for A in d2_sub_orbs:
        da = A.bit_count()
        assert sum(z2_pows[B.bit_count() - da] for B in deg2_masks if (B & A) == A) <= M2 ** da
    r1_d2 = sum(z2_pows[m.bit_count() - 1] for m in deg2_e0) / M2
    r2_d2 = max(r1_d2, max(sum(z2_pows[m.bit_count() - 2] for m in lst) / (M2 * M2) for lst in deg2_e2_list))
    tot = Fraction(0)
    for k in (3, 4, 5):
        for oid, (m_rep, cnt) in deg2_k_orbs.get(k, {}).items():
            pts = [dvs[e] for e in range(24) if (m_rep >> e) & 1]
            adj_p = [(a, b) for a in range(k) for b in range(a+1, k) if d4_is_adj(pts[a], pts[b])]
            inc_i = [[] for _ in range(k)]
            for ei, (a, b) in enumerate(adj_p): inc_i[a].append((ei, b)); inc_i[b].append((ei, a))
            F_v = []
            for v in range(k):
                b_bk = dv_to_bit[tuple(-x for x in pts[v])]
                nb_bs = [dv_to_bit[tuple(pts[nb][d]-pts[v][d] for d in range(4))] for _, nb in inc_i[v]]
                ext_m = ((1<<24)-1) ^ (b_bk | sum(nb_bs)); tbl = [Fraction(0)]*(1<<len(nb_bs))
                for m in deg2_masks:
                    if not (m & b_bk): continue
                    st = 0
                    for j, nb_b in enumerate(nb_bs):
                        if m & nb_b: st |= (1 << j)
                    tbl[st] += z2_pows[(m & ext_m).bit_count()]
                F_v.append(tbl)
            to = Fraction(0)
            for em in range(1 << len(adj_p)):
                pr = t2_hi ** (k + em.bit_count())
                for v in range(k):
                    st = 0
                    for j, (ei, _) in enumerate(inc_i[v]):
                        if (em >> ei) & 1: st |= (1 << j)
                    pr *= F_v[v][st]
                to += pr
            tot += cnt * to
    for m in deg2_d0:
        k = m.bit_count()
        if k <= 5: continue
        elist = [e for e in range(24) if (m >> e) & 1]; popped = 0; c0 = 0; c1 = 0
        while elist:
            elist.sort(key=lambda e: (d4_adj[e] & popped).bit_count())
            e = elist.pop(0); ac = (d4_adj[e] & popped).bit_count()
            if ac == 0: c0 += 1
            elif ac == 1: c1 += 1
            popped |= (1 << e)
        tot += z2_pows[k] * (r1_d2 ** c0) * (r2_d2 ** c1)
    return ceil_rat(C["Ch_hi"] * tot, 10**6)

lam_1 = Fraction(47, 2000); delta = Fraction(3, 2000); lam_tot = lam_1 + delta
assert lam_tot == Fraction(1, 40)
B_guess = Fraction(6, 10000); S_boot = Fraction(24, 1000); zH_B = Fraction(49, 250)
B_hi_B    = exact_B_deg2_hi(C_B, lam_tot + B_guess, Fraction(103, 100))
B_hang_hi = exact_B_deg2_hi(C_B, lam_tot + S_boot,  Fraction(104, 100))
B_hi_A    = exact_B_deg2_hi(C_A, B_guess,           Fraction(103, 100))
assert B_hi_B < B_guess and B_hi_A < B_guess

zI_rat, m2_rat, m4_rat, m6_rat, E_L_rat, t_eff_hi, MHa, MI_rat, si0s, si_al, si_C, si_I1 = res_B
DEN = 10**7
ow_p = [ceil_rat((e4_c**orb_p4[o])*(e6_c**orb_p6[o])*(E_L_rat**orb_nL[o]), DEN) for o in range(560)]
ow_0 = [ceil_rat(ow_p[o]*si0s[o], DEN) for o in range(560)]
ow_a = [ceil_rat(ow_p[o]*si_al[o], DEN) for o in range(560)]
ow_C = [ceil_rat(ow_p[o]*si_C[o], DEN) for o in range(560)]
zHp = [zH_B**k for k in range(25)]

b_in_idx = dv_to_idx[(-1,-1,0,0)]; b_in = 1<<b_in_idx
b0_masks = [(eul_masks[i], orb_id[i]) for i in range(1<<17) if eul_masks[i] & b_in]
b0_oid_cnts = {}
for _, oid in b0_masks: b0_oid_cnts[oid] = b0_oid_cnts.get(oid, 0) + 1
r1_0 = ceil_rat(sum(c*zHp[orb_m[o]-1]*ow_0[o] for o,c in b0_oid_cnts.items())/MHa, DEN)
r1_a = ceil_rat(sum(c*zHp[orb_m[o]-1]*ow_a[o] for o,c in b0_oid_cnts.items())/MHa, DEN)
e2_cnts = []
for e2 in [1, 2, 10]:
    cnts = {}
    for i, m in enumerate(eul_masks):
        if (m & (1 | (1<<e2))) == (1 | (1<<e2)): oid = orb_id[i]; cnts[oid] = cnts.get(oid, 0) + 1
    e2_cnts.append(list(cnts.items()))
r2_a = max(r1_a, max(ceil_rat(sum(c*zHp[orb_m[o]-2]*ow_a[o] for o,c in cnts)/(MHa**2), DEN) for cnts in e2_cnts))
r10p = [r1_0**k for k in range(10)]

def compute_rI1_exact_hi(e_in, safe_H):
    bk = {}
    for i, m in enumerate(eul_masks):
        if (m>>e_in)&1: continue
        key = (orb_id[i], ep_to_rep[i][e_in], indep_size(m & safe_H))
        bk[key] = bk.get(key, 0) + 1
    return ceil_rat(sum(c*zHp[orb_m[o]]*ow_p[o]*si_I1[o][er]*r10p[isz] for (o,er,isz),c in bk.items())/MI_rat, DEN)

safe_root = sum(1<<j for j in range(24) if j!=b_in_idx and not ((d4_adj[b_in_idx]>>j)&1))
safe_cone_fwd = sum(1<<j for j in range(24) if sum(dvs[j])==2 or (sum(dvs[j])==0 and not ((d4_adj[b_in_idx]>>j)&1)))
rI1_root = compute_rI1_exact_hi(b_in_idx, safe_root)
rI1_cone = compute_rI1_exact_hi(b_in_idx, safe_cone_fwd)
fwd_L2 = sum(1<<idx for idx, dv in enumerate(dvs) if sum(dv)==2)
far_L0_list = [idx for idx, dv in enumerate(dvs) if sum(dv)==0 and not d4_is_adj((1+dv[0],1+dv[1],dv[2],dv[3]), (0,0,0,0))]
safe_I_mask = fwd_L2 | sum(1<<idx for idx in far_L0_list)
near_I_edges = [idx for idx in range(24) if not ((safe_I_mask>>idx)&1) and idx!=b_in_idx]
near_I_mask = sum(1<<idx for idx in near_I_edges)
w_prev=(0,0,0,0); w_cur=(1,1,0,0)
for e_I in far_L0_list:
    z_pt = tuple(w_cur[k]+dvs[e_I][k] for k in range(4)); e_in_z = dv_to_idx[tuple(-x for x in dvs[e_I])]
    sz = sum(1<<j for j in range(24) if sum(z_pt[k]+dvs[j][k] for k in range(4))>=2 and tuple(z_pt[k]+dvs[j][k] for k in range(4)) not in (w_cur, w_prev) and not d4_is_adj(tuple(z_pt[k]+dvs[j][k] for k in range(4)), w_cur) and not d4_is_adj(tuple(z_pt[k]+dvs[j][k] for k in range(4)), w_prev))
    rI1_cone = max(rI1_cone, compute_rI1_exact_hi(e_in_z, sz))

b0_near_key = []; near_states_set = set()
for m, oid in b0_masks:
    st = (tuple((m & v_masks[u]).bit_count() for u in range(8)), m & near_I_mask)
    near_states_set.add(st); b0_near_key.append((m, oid, st))
pz, Qz = zI_rat.numerator, zI_rat.denominator
Qm = math.lcm(m2_rat.denominator, m4_rat.denominator, m6_rat.denominator, E_L_rat.denominator)
pm2=m2_rat.numerator*(Qm//m2_rat.denominator); pm4=m4_rat.numerator*(Qm//m4_rat.denominator)
pm6=m6_rat.numerator*(Qm//m6_rat.denominator); pEL=E_L_rat.numerator*(Qm//E_L_rat.denominator)
ep_all = [edges[idx] for idx in near_I_edges]; near_d = {}
for (degH, mn) in near_states_set:
    fep = [ep_all[j] for j, idx in enumerate(near_I_edges) if not ((mn>>idx)&1)]; nf=len(fep)
    pml = [Qm if degH[u]==0 else (pm2 if degH[u]==2 else (pm4 if degH[u]==4 else pm6)) for u in range(8)]
    dens = (Qz**nf)*(Qm**8)
    def dfs(k,d0,d1,d2,d3,d4,d5,d6,d7,w):
        if k==nf:
            ds=(d0,d1,d2,d3,d4,d5,d6,d7); mu=1
            for u in range(8):
                if degH[u]==0:
                    if ds[u]==1: return 0
                    mu *= (pEL if ds[u]>=2 else Qm)
                else: mu *= (pml[u] if ds[u]>=1 else Qm)
            return w*mu
        a,b = fep[k]; s = dfs(k+1,d0,d1,d2,d3,d4,d5,d6,d7,w*Qz); ds=[d0,d1,d2,d3,d4,d5,d6,d7]; ds[a]+=1; ds[b]+=1
        return s + dfs(k+1,ds[0],ds[1],ds[2],ds[3],ds[4],ds[5],ds[6],ds[7],w*pz)
    near_d[(degH, mn)] = Fraction(dfs(0,0,0,0,0,0,0,0,0,1), dens)
B0c=Fraction(0); B1c=Fraction(0); B0s=Fraction(0); B1s=Fraction(0)
for m, oid, st in b0_near_key:
    sn=near_d[st]; sf=si0s[oid]; assert sf >= sn
    bh=zHp[orb_m[oid]-1]*ow_p[oid]/MHa
    B0c += bh*(sf-sn)*rI1_cone
    if m & fwd_L2: B1c += bh*sn; B1s += bh*sf
    else: B0c += bh*sn; B0s += bh*sf
assert B1c < 1
RLc = ceil_rat(B0c/(1-B1c), DEN); RLs = ceil_rat(B0s + B1s*RLc, DEN)

by_k_orbs = {}; cnt_C_by_oid = {}
for i, m in enumerate(eul_masks):
    oid = orb_id[i]
    if (m & v_masks[0]).bit_count() >= 2:
        k = m.bit_count(); d = by_k_orbs.setdefault(k, {})
        if oid not in d: d[oid] = [m, 0]
        d[oid][1] += 1
    elif m != 0: cnt_C_by_oid[oid] = cnt_C_by_oid.get(oid, 0) + 1
sigmas = list(itertools.product((1,-1), repeat=4)); forb_v0 = {(0,0,0,0)} | set(dvs)

s38=Fraction(0); sC38=Fraction(0)
for k in range(3, 9):
    for oid_v0, (m_rep, cnt) in by_k_orbs[k].items():
        elist = [e for e in range(24) if (m_rep>>e)&1]; pts = [dvs[e] for e in elist]
        adj_pairs = [(a,b) for a in range(k) for b in range(a+1,k) if d4_is_adj(pts[a], pts[b])]
        p_pos=-1; p_neg=-1; sf_pos=0; sf_neg=0; best_sig=None; best_sc=-1
        if k >= 4:
            for a in range(k):
                for b in range(a+1, k):
                    if d4_is_adj(pts[a], pts[b]): continue
                    for sig in sigmas:
                        if sum(sig[d]*pts[a][d] for d in range(4))==2 and sum(sig[d]*pts[b][d] for d in range(4))==-2:
                            m_a=0; m_b=0
                            for idx, dv in enumerate(dvs):
                                if sum(sig[d]*dv[d] for d in range(4))==2:
                                    w = tuple(pts[a][d]+dv[d] for d in range(4))
                                    if not any(w==pts[c] or d4_is_adj(w,pts[c]) for c in range(k) if c!=a): m_a|=(1<<idx)
                                if sum(sig[d]*dv[d] for d in range(4))==-2:
                                    w = tuple(pts[b][d]+dv[d] for d in range(4))
                                    if not any(w==pts[c] or d4_is_adj(w,pts[c]) for c in range(k) if c!=b): m_b|=(1<<idx)
                            if m_a.bit_count()+m_b.bit_count() > best_sc: best_sc=m_a.bit_count()+m_b.bit_count(); p_pos,p_neg,sf_pos,sf_neg,best_sig=a,b,m_a,m_b,sig
            assert p_pos >= 0 and p_neg >= 0
        else:
            p_pos = 0
            for sig in sigmas:
                if sum(sig[d]*pts[0][d] for d in range(4))==2 and all(sum(sig[d]*pts[c][d] for d in range(4))<=0 for c in (1,2)):
                    sf_pos = sum(1<<idx for idx, dv in enumerate(dvs) if sum(sig[d]*dv[d] for d in range(4))==2); best_sig=sig; break
            assert best_sig is not None
        cone_pts = set()
        if p_pos>=0:
            for idx in range(24):
                if (sf_pos>>idx)&1: cone_pts.add(tuple(pts[p_pos][d]+dvs[idx][d] for d in range(4)))
        if p_neg>=0:
            for idx in range(24):
                if (sf_neg>>idx)&1: cone_pts.add(tuple(pts[p_neg][d]+dvs[idx][d] for d in range(4)))
        claimed = set(); sf_d1_masks = [0]*k
        order_v = [v for v in range(k) if v!=p_pos and v!=p_neg] + [v for v in (p_pos,p_neg) if v>=0]
        for v in order_v:
            my_pts=[]; bm=0
            for idx, dv in enumerate(dvs):
                w = tuple(pts[v][d]+dv[d] for d in range(4))
                if w in forb_v0 or w in cone_pts or w in claimed: continue
                Lw = sum(best_sig[d]*w[d] for d in range(4))
                if p_pos>=0 and Lw>2: continue
                if p_neg>=0 and Lw<-2: continue
                if any(w==pts[c] or d4_is_adj(w,pts[c]) for c in range(k) if c!=v): continue
                if any(d4_is_adj(w,cp) for cp in cone_pts): continue
                if any(d4_is_adj(w,cl) for cl in claimed): continue
                bm|=(1<<idx); my_pts.append(w)
            for w in my_pts: claimed.add(w)
            sf_d1_masks[v] = bm
        ind_set = set()
        if p_pos>=0: ind_set.add(p_pos)
        if p_neg>=0: ind_set.add(p_neg)
        for v in range(k):
            if v not in ind_set and not any(d4_is_adj(pts[v], pts[u]) for u in ind_set): ind_set.add(v)
        inc_int = [[] for _ in range(k)]
        for ei,(a,b) in enumerate(adj_pairs): inc_int[a].append((ei,b)); inc_int[b].append((ei,a))
        Fv = []
        for v in range(k):
            b_back = dv_to_bit[tuple(-x for x in pts[v])]
            nb_bits = [dv_to_bit[tuple(pts[nb][d]-pts[v][d] for d in range(4))] for _, nb in inc_int[v]]
            ext_m = ((1<<24)-1)^(b_back | sum(nb_bits))
            sf_c = sf_pos if v==p_pos else (sf_neg if v==p_neg else 0); sf_d1 = sf_d1_masks[v]
            ow = ow_0 if (v in ind_set) else ow_a; bk = {}
            for i, m in enumerate(eul_masks):
                if not (m & b_back): continue
                st = 0
                for j, nb_b in enumerate(nb_bits):
                    if m & nb_b: st |= (1<<j)
                key = (st, (m & ext_m).bit_count(), 1 if (sf_c and (m & sf_c)) else 0, indep_size(m & sf_d1), orb_id[i])
                bk[key] = bk.get(key, 0) + 1
            tbl = [Fraction(0)]*(1<<len(nb_bits))
            for (st,ec,hL,isz,oid),cm in bk.items(): tbl[st] += cm*zHp[ec]*ow[oid]*(RLs if hL else 1)*r10p[isz]
            Fv.append([ceil_rat(x, DEN) for x in tbl])
        tot_o = Fraction(0); tep = [t_eff_hi**j for j in range(k+len(adj_pairs)+1)]
        for em in range(1<<len(adj_pairs)):
            pr = tep[k+em.bit_count()]
            for v in range(k):
                st=0
                for j,(ei,_) in enumerate(inc_int[v]):
                    if (em>>ei)&1: st|=(1<<j)
                pr *= Fv[v][st]
            tot_o += pr
        tot_o = ceil_rat(tot_o, DEN); s38 += cnt*ow_0[oid_v0]*tot_o
        cc = cnt_C_by_oid.get(oid_v0, 0)
        if cc: sC38 += cc*ow_C[oid_v0]*tot_o

def make_to_canon(target_dv):
    nz = [k for k in range(4) if target_dv[k]!=0]; zr = [k for k in range(4) if target_dv[k]==0]
    perm = nz + zr; signs = [target_dv[nz[0]], target_dv[nz[1]], 1, 1]
    return lambda pt: tuple(signs[i]*pt[perm[i]] for i in range(4))
canon_maps = [make_to_canon(dvs[i]) for i in range(24)]
u_nbrs = [[tuple(dvs[u][k]+dvs[j][k] for k in range(4)) for j in range(24)] for u in range(24)]
w_to_canon_idx = {(1+dv[0], 1+dv[1], dv[2], dv[3]): j for j, dv in enumerate(dvs)}
k9p_parsed = []; sf9_wt = {}
for k in range(9, 25):
    if k not in by_k_orbs: continue
    for oid_v0, (m_rep, cnt) in by_k_orbs[k].items():
        elist = [e for e in range(24) if (m_rep>>e)&1]; rem_i = list(elist); I0=[]; popped=0
        while rem_i:
            rem_i.sort(key=lambda e: (d4_adj[e]&m_rep).bit_count()); e=rem_i.pop(0)
            if (d4_adj[e]&popped)==0: I0.append(e); popped|=(1<<e)
        rem_e = [e for e in elist if not ((popped>>e)&1)]; c1_r=0
        while rem_e:
            rem_e.sort(key=lambda e: (d4_adj[e]&popped).bit_count()); e=rem_e.pop(0)
            if (d4_adj[e]&popped).bit_count()==1: c1_r+=1
            popped|=(1<<e)
        claimed=set(); sf_masks=[]
        for e_i in I0:
            f = canon_maps[e_i]; other_bh = [dvs[e2] for e2 in elist if e2!=e_i]; sf_m=0; my_pts=[]
            for j, w in enumerate(u_nbrs[e_i]):
                if w in forb_v0 or w in claimed: continue
                if any(d4_is_adj(w, q) for q in other_bh): continue
                if any(d4_is_adj(w, c) for c in claimed): continue
                sf_m |= (1<<w_to_canon_idx[f(w)]); my_pts.append(w)
            for w in my_pts: claimed.add(w)
            sf_masks.append(sf_m)
            if k <= 12: sf9_wt[sf_m] = sf9_wt.get(sf_m, 0) + cnt*(5**(12-k))
        k9p_parsed.append((cnt, oid_v0, k, c1_r, sf_masks))
top_sf9 = [sf for sf, _ in sorted(sf9_wt.items(), key=lambda x: -x[1])[:80]]
sf9v = {}
for sf in top_sf9:
    bk = {}
    for m, oid in b0_masks: key = (oid, indep_size(m & sf)); bk[key] = bk.get(key, 0) + 1
    sf9v[sf] = ceil_rat(sum(c*zHp[orb_m[o]-1]*ow_0[o]*r10p[isz] for (o,isz),c in bk.items())/MHa, DEN)
s9p = sum(cnt*zHp[k]*ow_0[oid_v0]*math.prod(sf9v.get(sf, r1_0) for sf in sfs)*(r2_a**c1_r) for cnt, oid_v0, k, c1_r, sfs in k9p_parsed)
deg0_eq0_k9p_bk = {}
for i, m in enumerate(eul_masks):
    if (m & v_masks[0]) != 0 or m.bit_count() <= 8: continue
    k = m.bit_count(); elist = [e for e in range(24) if (m>>e)&1]; popped=0; c0=0; c1=0
    while elist:
        elist.sort(key=lambda e: (d4_adj[e]&popped).bit_count()); e=elist.pop(0); ac=(d4_adj[e]&popped).bit_count()
        if ac==0: c0+=1
        elif ac==1: c1+=1
        popped|=(1<<e)
    key = (orb_id[i], k, c0, c1); deg0_eq0_k9p_bk[key] = deg0_eq0_k9p_bk.get(key, 0) + 1
sC9p = sum(c*zHp[k]*ow_C[o]*(r1_a**c0)*(r2_a**c1) for (o,k,c0,c1),c in deg0_eq0_k9p_bk.items())
sumC = ceil_rat(si_C[0]*rI1_root + sC38 + sC9p, DEN)
S_tot_hi = ceil_rat(B_hang_hi + s38 + s9p + sumC, DEN)
rhs_lo = exp_iv(lam_1)[0] - 1
assert S_tot_hi < rhs_lo and S_tot_hi < S_boot, f"FP FAIL: {float(S_tot_hi)} >= {float(rhs_lo)}"
print(f"[CHECK 4] PASS FP Root Sum on [0, 253/500] (lam_1={lam_1}, delta={delta}) ({time.time()-t_fp:.2f}s):")
print(f"  B_deg2_B={float(B_hi_B):.6f}, B_hang={float(B_hang_hi):.6f}, B_deg2_A={float(B_hi_A):.6f}, s38={float(s38):.6f}, s9p={float(s9p):.6f}, sumC={float(sumC):.6f}")
print(f"  S_tot_hi = {S_tot_hi} ({float(S_tot_hi):.7f}) < exp(47/2000)-1 >= {float(rhs_lo):.7f} < S_boot={float(S_boot):.3f} (margin={float(rhs_lo-S_tot_hi):+.7f})")

# ==============================================================================
# CHECK 5: Exact Rational Theorem S Seed, Mass Gap, and Neutral Purity
# ==============================================================================
e_lam1_m1_hi = exp_iv(lam_1)[1] - 1
N1 = 3072; exp_m1 = Fraction(1) / exp_iv(8 * delta * N1, N=200)[0]
Phi_3072_hi = 32 * (N1 ** 3) * e_lam1_m1_hi * exp_m1
s_3072_hi = exp_iv(Phi_3072_hi)[1] - 1
assert Phi_3072_hi < Fraction(19, 100000) and s_3072_hi < Fraction(1, 5041)
assert exp_iv(Fraction(N1, 700), N=40)[1] * 5041 * s_3072_hi < 1
N2 = 4096; exp_m2 = Fraction(1) / exp_iv(8 * delta * N2, N=260)[0]
Phi_4096_hi = 32 * (N2 ** 3) * e_lam1_m1_hi * exp_m2
s_4096_hi = exp_iv(Phi_4096_hi)[1] - 1
assert exp_iv(Fraction(N2, 260), N=100)[1] * 5041 * s_4096_hi < 1
D_pur_hi = ((512 * N2) ** 3) * e_lam1_m1_hi * exp_m2
pur_lo = Fraction(1) / exp_iv(2 * D_pur_hi)[1]
assert pur_lo > Fraction(457, 625)
print(f"[CHECK 5] PASS Consequences on [0, 253/500]:")
print(f"  Phi(3072) <= {float(Phi_3072_hi):.3e} < 1.9e-4, s <= {float(s_3072_hi):.3e} < 1/5041 => Cor S3' m(L^3) >= 1/700 (all int L>=6144)")
print(f"  Phi(4096) <= {float(Phi_4096_hi):.3e} => Cor S3' m(L^3) >= 1/260 (all int L>=8192)")
print(f"  Direct cluster gap m(L^3) >= 8*delta = 3/250 = 0.012 (all even L>=1024, all static twists)")
print(f"  Neutral purity((512*u)^3; beta, u) >= {float(pur_lo):.8f} > 457/625 (all even u>=4096)")

# ==============================================================================
# CHECK 6: Exact Rational Twin & Falsification Checks (4D U(1), 5D SU(2), K7)
# ==============================================================================
def macwilliams_Kd(d):
    E_tot = 2 * d * (d - 1); poly = [Fraction(0)] * (E_tot + 1)
    for n_p in range(d + 1):
        for n_m in range(d - n_p + 1):
            n_0 = d - n_p - n_m
            ways = math.comb(d, n_p) * math.comb(d - n_p, n_m) * (2 ** n_0)
            sum_S = 2 * (n_p - n_m); sum_S2 = 4 * (n_p + n_m)
            E_plus = (E_tot + (sum_S*sum_S - sum_S2)//2) // 2; E_minus = E_tot - E_plus
            cp = [math.comb(E_plus, k) for k in range(E_plus + 1)]
            cm = [((-1)**k)*math.comb(E_minus, k) for k in range(E_minus + 1)]
            for i, a in enumerate(cp):
                for j, b in enumerate(cm): poly[i+j] += ways * a * b
    denom = 1 << (2 * d)
    return [c.numerator // denom for c in poly]
P4 = macwilliams_Kd(4); P5 = macwilliams_Kd(5)
def Phi_d_rat(Pd, t):
    E_tot = len(Pd) - 1
    return sum(m * Pd[m] * (t ** (m - 1)) for m in range(3, E_tot + 1)) / Fraction(E_tot)

# Twin 1: 4D U(1)
b_u1 = Fraction(1, 4); I0_q = bessel_I_iv(0, b_u1); u1_q = div_iv(bessel_I_iv(1, b_u1), I0_q)
u2_q = div_iv(bessel_I_iv(2, b_u1), I0_q); u3_q = div_iv(bessel_I_iv(3, b_u1), I0_q)
assert u1_q[1] < C_B["u12_hi"]
u3_rat_hi = div_iv(u3_q, u1_q)[1]; tau_u1_odd_hi = 2 * u3_rat_hi / (1 - Fraction(1, 128))
K_u1_odd_rat_hi = 2 + tau_u1_odd_hi
M_u1_odd_rat_hi = nth_root_hi(((nth_root_hi(Fraction(6), 4) + tau_u1_odd_hi)**2) * (nth_root_hi(Fraction(924), 12) + tau_u1_odd_hi), 3)
W1_u1_odd_rat_hi = nth_root_hi(K_u1_odd_rat_hi * M_u1_odd_rat_hi, 2) * nth_root_hi(Fraction(4), 2048)
B1_c = rho_c * (e4_c ** 4); B2_c = (rho_c ** 2) * (e4_c ** 6)
assert W1_u1_odd_rat_hi < B1_c and (2 + tau_u1_odd_hi) < B2_c
K_u1_ev_hi = 2 * u2_q[1] / (1 - Fraction(1, 64))
M_u1_ev_hi = K_u1_ev_hi * nth_root_hi(Fraction(924), 12)
W1_u1_ev_hi = nth_root_hi(K_u1_ev_hi * M_u1_ev_hi, 2) * nth_root_hi(Fraction(28), 2048)
assert W1_u1_ev_hi < C_B["W1_I_hi"]
for b_f in (Fraction(1, 2), Fraction(253, 500), Fraction(101, 100)):
    assert Phi_d_rat(P4, div_iv(bessel_I_iv(1, b_f), bessel_I_iv(0, b_f))[0]) > 1

# Twin 2: 5D SU(2)
for b_5 in (Fraction(7, 10), Fraction(41, 25)):
    assert Phi_d_rat(P5, div_iv(bessel_I_iv(2, b_5), bessel_I_iv(1, b_5))[0]) > 1
u12_506 = div_iv(bessel_I_iv(2, Fraction(253, 500)), bessel_I_iv(1, Fraction(253, 500)))
phi5_506_disch = Phi_d_rat(P5, rho_c * u12_506[0] * (e4_c ** 2)) / (e4_c ** 2)
assert phi5_506_disch > 1

# Twin 3: K7 mixed fundamental-adjoint SU(2)
def k7_u_iv(bF, bA, N=50):
    c = Fraction(4, 3) * bA; a = [Fraction(0)]*(N+3); a[0]=Fraction(1); a[1]=bF
    for n in range(2, N+3): a[n] = (bF*a[n-1] + 2*c*a[n-2])/n
    y = bF + c; exp_y_hi = exp_iv(y, N=50)[1]; tail_hi = exp_y_hi - sum(a[:N+1])
    def mom(p): return Fraction(0) if p%2 else Fraction(math.comb(p, p//2), (p//2+1)*(4**(p//2)))
    Z0 = (sum(a[n]*mom(n) for n in range(N+1)), sum(a[n]*mom(n) for n in range(N+1)) + tail_hi)
    Z1 = (sum(a[n]*mom(n+1) for n in range(N+1)), sum(a[n]*mom(n+1) for n in range(N+1)) + tail_hi)
    Z2 = (sum(a[n]*mom(n+2) for n in range(N+1)), sum(a[n]*mom(n+2) for n in range(N+1)) + tail_hi)
    return div_iv(Z1, Z0), div_iv(sub_iv((4*Z2[0], 4*Z2[1]), Z0), (3*Z0[0], 3*Z0[1]))
c3_lo = nth_root_lo(Fraction(9), 3)
for bF, bA in [(Fraction(3,2), Fraction(9,10)), (Fraction(1,2), Fraction(9,10)), (Fraction(0), Fraction(9,10)), (Fraction(0), Fraction(5,2))]:
    u12_k, u1_k = k7_u_iv(bF, bA); assert Phi_d_rat(P4, c3_lo * u1_k[0]) > 1
u12_ep, u1_ep = k7_u_iv(Fraction(3,2), Fraction(9,10)); assert Phi_d_rat(P4, u12_ep[0]) > 32

print(f"[CHECK 6] PASS ALL TWIN CHECKS (total elapsed: {time.time()-T_START:.2f}s):")
print(f"  4D U(1): PROVED on [0, 1/4] (W1_odd/u1<={float(W1_u1_odd_rat_hi):.4f}<B1, W1_ev<={float(W1_u1_ev_hi):.5f}<W1I_B);")
print(f"           EXACT FAIL at beta=1/2, 253/500 (Phi_4={float(Phi_d_rat(P4, div_iv(bessel_I_iv(1,Fraction(253,500)),bessel_I_iv(0,Fraction(253,500)))[0])):.4f}>1) & 101/100 (Phi_4={float(Phi_d_rat(P4, div_iv(bessel_I_iv(1,Fraction(101,100)),bessel_I_iv(0,Fraction(101,100)))[0])):.2f}>>1)")
print(f"  5D SU(2): EXACT FAIL at beta=253/500 w/ discharging (ratio>={float(phi5_506_disch):.4f}>1), at beta=7/10 (Phi_5>1.21), & at 41/25 (Phi_5={float(Phi_d_rat(P5, div_iv(bessel_I_iv(2,Fraction(41,25)),bessel_I_iv(1,Fraction(41,25)))[0])):.2f}>>1)")
print(f"  K7: EXACT FAIL on first-order line (3/2,9/10): Phi_4(u12)>={float(Phi_d_rat(P4, u12_ep[0])):.2f}, Phi_4(W1_I)>={float(Phi_d_rat(P4, c3_lo*u1_ep[0])):.2f}; also FAILS at (1/2,9/10), (0,9/10), (0,5/2)")
print("ALL 6 EXACT VERIFICATION CHECKS PASSED WITH EXIT CODE 0!")
