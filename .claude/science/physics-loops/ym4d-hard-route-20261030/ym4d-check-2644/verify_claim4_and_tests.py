"""
Lightweight single-threaded guide & exact-combinatorial checks for Claim 4 and Adversary Tests.
House rule: floating-point numbers are a guide, never a proof step; finite steps not kernel-checked.
Memory: < 30 MB, 1 thread.
"""
import math
import random
from itertools import combinations

random.seed(264404)

print("=== 1. kernel-rate.md Lemma 1: Alias Filter Difference Rate (a_K/a_m)^2 ===")
# Test B^N(u) = prod_v sinc(u_v/2)^J * sinc(u_v/(2M))^{-J} for constant J=4, L=3, depths K vs N=K+2
def sinc(z):
    if abs(z) < 1e-12:
        return 1.0 - z * z / 6.0
    return math.sin(z) / z

J_val = 4
u_test = [0.7, -0.4, 1.1, 0.3]

def B_filt(M):
    prod = 1.0
    for uv in u_test:
        prod *= (sinc(uv / 2.0) / sinc(uv / (2.0 * M))) ** J_val
    return prod

def D_lap(M):
    return sum((uv ** 2) * (sinc(uv / (2.0 * M)) ** 2) for uv in u_test)

prev_dB = None
prev_dD = None
for k_step in range(1, 6):
    M_K = 3 ** k_step
    M_N = 3 ** (k_step + 3)
    dB = abs(B_filt(M_N) ** 2 - B_filt(M_K) ** 2)
    dD = abs(D_lap(M_N) - D_lap(M_K))
    if prev_dB is not None:
        print(f"M_K=3^{k_step}: |d(B^2)|={dB:.3e} (ratio={prev_dB/dB:.4f}), |dD|={dD:.3e} (ratio={prev_dD/dD:.4f})")
        if k_step >= 3:
            assert 8.95 < prev_dB / dB < 9.05 and 8.95 < prev_dD / dD < 9.05
    prev_dB, prev_dD = dB, dD

print("\n=== 2. rect-two-cutoff.md Section 8: Exact Macrolabel Identities (8.1)-(8.3) ===")
# Exact rational/float check on a 1D ring of 10 sites with 3 bad regions and random polymer labels
# (not kernel-checked)
from fractions import Fraction

def subsets(seq):
    seq = list(seq)
    n = len(seq)
    for mask in range(1 << n):
        yield tuple(seq[i] for i in range(n) if (mask >> i) & 1)

N_ring = 10
# Fix 3 disjoint regions on Z/10Z: R0={0,1}, R1={4}, R2={7,8}, with Bad_0={0}, Bad_1={4}, Bad_2={7}
regions = {0: {0, 1}, 1: {4}, 2: {7, 8}}
bad_map = {0: {0}, 1: {4}, 2: {7}}

def collar(X_set):
    out = set(X_set)
    for x in X_set:
        out.add((x - 1) % N_ring)
        out.add((x + 1) % N_ring)
    return out

def active_bad(J_set):
    res = set()
    for c in J_set:
        res |= bad_map[c]
    return res

def eval_gas_direct(J_set, use_tilde=False):
    b_J = active_bad(J_set)
    total = Fraction(0, 1)
    for fam in subsets(labels):
        used = set()
        ok = True
        d_union = set()
        for (_, X_a, D_a, _, _, _) in fam:
            if used & X_a or D_a != (b_J & X_a):
                ok = False
                break
            used |= X_a
            d_union |= D_a
        if ok and d_union == b_J:
            prod = Fraction(1, 1)
            for lbl in fam:
                prod *= (lbl[5] if use_tilde else lbl[4])
            total += prod
    return total

def compat(P1, P2):
    fam1, R1, _, _ = P1
    fam2, R2, _, _ = P2
    if R1 & R2:
        return False
    for l1 in fam1:
        for l2 in fam2:
            if l1[1] & l2[1]:
                return False
    for l1 in fam1:
        for c2 in R2:
            if l1[3] & regions[c2]:
                return False
    for l2 in fam2:
        for c1 in R1:
            if l2[3] & regions[c1]:
                return False
    return True

def is_compat_family(S_fam):
    for i in range(len(S_fam)):
        for j in range(i + 1, len(S_fam)):
            if not compat(S_fam[i], S_fam[j]):
                return False
    return True

def Xi_macro(J_set, S0_fam=(), use_tilde=False):
    total = Fraction(0, 1)
    cand = [P for P in macrolabels if P[1] <= J_set and all(compat(P, Q) for Q in S0_fam)]
    for fam in subsets(cand):
        if not is_compat_family(fam):
            continue
        r_union = frozenset().union(*(P[1] for P in fam)) if fam else frozenset()
        if r_union == J_set:
            prod = Fraction(1, 1)
            for P in fam:
                prod *= (P[3] if use_tilde else P[2])
            total += prod
    return total

def expand_8_3(rem_J, prev_S):
    ans = eval_gas_direct(rem_J, False)
    cands = [P for P in macrolabels if P[1] <= rem_J and not all(compat(P, Q) for Q in prev_S)]
    for S_next in subsets(cands):
        if not S_next or not is_compat_family(S_next):
            continue
        r_next = frozenset().union(*(P[1] for P in S_next))
        sign = Fraction(-1, 1) ** len(S_next)
        prod_wt = Fraction(1, 1)
        for P in S_next:
            prod_wt *= P[2]
        ans += sign * prod_wt * expand_8_3(rem_J - r_next, S_next)
    return ans

# Run 40 random trials of exact rational check of (8.1)-(8.3), plus planted control without (c3)
nonzero_trials = 0
control_failures = 0
for trial in range(40):
    labels = []
    for idx in range(5):
        size = random.randint(1, 3)
        start = random.randint(0, N_ring - 1)
        X_set = {(start + j) % N_ring for j in range(size)}
        all_bad = set().union(*bad_map.values())
        D_set = X_set & all_bad
        if not D_set:
            c_pick = random.choice([0, 1, 2])
            X_set |= bad_map[c_pick]
            D_set = X_set & all_bad
        K_v = Fraction(random.randint(-5, 5), 7)
        Kt_v = Fraction(random.randint(-5, 5), 7)
        labels.append((idx, frozenset(X_set), frozenset(D_set), frozenset(collar(X_set)), K_v, Kt_v))

    macrolabels = []
    for J_sub in subsets([0, 1, 2]):
        if not J_sub:
            continue
        J_set = frozenset(J_sub)
        b_J = active_bad(J_set)
        for fam in subsets(labels):
            if not fam:
                continue
            used = set()
            ok = True
            d_union = set()
            for (_, X_a, D_a, _, _, _) in fam:
                if used & X_a or D_a != (b_J & X_a):
                    ok = False
                    break
                used |= X_a
                d_union |= D_a
            if not (ok and d_union == b_J):
                continue
            nodes = [("L", lbl[0]) for lbl in fam] + [("R", c) for c in J_set]
            adj = {nd: set() for nd in nodes}
            for lbl in fam:
                for c in J_set:
                    if lbl[3] & regions[c]:
                        adj[("L", lbl[0])].add(("R", c))
                        adj[("R", c)].add(("L", lbl[0]))
            vis = {nodes[0]}
            stack = [nodes[0]]
            while stack:
                cur = stack.pop()
                for nxt in adj[cur]:
                    if nxt not in vis:
                        vis.add(nxt)
                        stack.append(nxt)
            if len(vis) == len(nodes):
                wt = Fraction(1, 1)
                wtt = Fraction(1, 1)
                for lbl in fam:
                    wt *= lbl[4]
                    wtt *= lbl[5]
                macrolabels.append((fam, J_set, wt, wtt))

    for J_sub in subsets([0, 1, 2]):
        J_s = frozenset(J_sub)
        assert eval_gas_direct(J_s, False) == Xi_macro(J_s, (), False)
        assert eval_gas_direct(J_s, True) == Xi_macro(J_s, (), True)

    J_full = frozenset([0, 1, 2])
    lhs_diff = eval_gas_direct(J_full, True) - eval_gas_direct(J_full, False)
    if lhs_diff != 0:
        nonzero_trials += 1

    all_compat_fams = [fam for fam in subsets(macrolabels) if fam and is_compat_family(fam)]
    rhs_8_3 = Fraction(0, 1)
    for S1 in all_compat_fams:
        r1 = frozenset().union(*(P[1] for P in S1))
        prod_d = Fraction(1, 1)
        for P in S1:
            prod_d *= (P[3] - P[2])
        rhs_8_3 += prod_d * expand_8_3(J_full - r1, S1)
    assert lhs_diff == rhs_8_3

    # Planted control: drop condition (c3) from compat
    def compat_no_c3(P1, P2):
        if P1[1] & P2[1]:
            return False
        return all(not (l1[1] & l2[1]) for l1 in P1[0] for l2 in P2[0])

    cand_all = [P for P in macrolabels if P[1] <= J_full]
    bad_sum = Fraction(0, 1)
    for fam in subsets(cand_all):
        if all(compat_no_c3(fam[i], fam[j]) for i in range(len(fam)) for j in range(i + 1, len(fam))):
            r_u = frozenset().union(*(P[1] for P in fam)) if fam else frozenset()
            if r_u == J_full:
                p_val = Fraction(1, 1)
                for P in fam:
                    p_val *= P[2]
                bad_sum += p_val
    if bad_sum != eval_gas_direct(J_full, False):
        control_failures += 1

print(f"Exact Fraction check of (8.1)-(8.3): 40/40 passed ({nonzero_trials} nonzero), "
      f"planted no-(c3) control failed in {control_failures}/40 trials.")
assert nonzero_trials >= 20 and control_failures >= 1

print("\n=== 3. Adversary Tests: Free Photon, Many Species, Two Coexisting Phases ===")
for ratio_Lu in [8.0, 16.0]:
    logM_photon = 0.0
    M_cut = 50
    for kx in range(-M_cut, M_cut + 1):
        for ky in range(-M_cut, M_cut + 1):
            for kz in range(-M_cut, M_cut + 1):
                if kx == 0 and ky == 0 and kz == 0:
                    continue
                uk = 2.0 * math.pi * math.sqrt(kx * kx + ky * ky + kz * kz) / ratio_Lu
                if uk < 40.0:
                    logM_photon += -2.0 * math.log(1.0 - math.exp(-uk))
    stefan_boltzmann = (math.pi ** 2 / 45.0) * (ratio_Lu ** 3)
    rel_err = abs(logM_photon - stefan_boltzmann) / stefan_boltzmann
    print(f"Free U(1) photon at L/u={ratio_Lu}: log M = {logM_photon:.4f} vs (pi^2/45)(L/u)^3 = {stefan_boltzmann:.4f} (rel diff={rel_err:.4f})")
assert rel_err < 0.01

# (b) Many gapped species: N_sp free bosons of mass m > 0 at scale u:
# log M(u; L^3) ~ N_sp * (L/u)^3 * (u m / (2 pi))^{3/2} exp(-m u)
# Even for huge N_sp = 10^6, once u >> (1/m) log(N_sp / c_0), (8.1) holds, while for u <= 1/m it violates (8.1) if N_sp is large.
N_sp = 10 ** 6
m_gap = 1.0
for u_val in [1.0, 30.0]:
    approx_coeff = N_sp * ((u_val * m_gap / (2 * math.pi)) ** 1.5) * math.exp(-m_gap * u_val)
    print(f"N_sp=10^6 gapped bosons (m=1) at u={u_val}: log M / (L/u)^3 ~ {approx_coeff:.3e}")

print("ALL CLAIM 4 & ADVERSARY GUIDE CHECKS PASSED.")