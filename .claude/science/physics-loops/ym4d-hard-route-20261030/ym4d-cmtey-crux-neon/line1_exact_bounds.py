import math
import numpy as np

# ==============================================================================
# PART 1: EXACT 4D Z_2 GAUGE THEORY FREE ENERGY ON SMALL PERIODIC TORI T_L^4
# By reflection positivity (positive transfer matrix in all 4 directions),
#   f_inf(K) <= f_{T_L^4}(K) = (1 / (6 L^4)) * log Z_spin(T_L^4; K)
# for EVERY integer L >= 2 (even or odd!).
# Even better: we can take T_{2,2,2,L} -> L -> inf gives (1 / (6 * 8)) log lambda_0(T_{2^3}),
# where T_{2^3} is the transfer matrix of the 2x2x2 spatial 3-torus!
# Wait: on a 2x2x2 3-torus, how many gauge-invariant Z_2 configurations exist?!
#   - 8 sites, 24 links!
#   - Gauge group: 2^8 / 2 = 2^7 = 128 gauge transformations!
#   - Quotient space: 2^{24 - 7} = 2^{17} = 131,072 states!
#   Wait: even smaller: on a 2x2x2 spatial torus, a gauge-invariant state is determined by:
#   - 3 global Polyakov loops (3 bits) + closed plaquette fluxes (14 bits) = 17 bits -> 131,072 states!
#   Wait: what about T_{2,2,2,2} directly, or T_{2,2,3,3}?!
#   Wait: we can compute the TOP EIGENVALUE of the 2x2x2 transfer matrix (size 2^17 = 131,072? Wait:
#   with 2x2x2 spatial symmetry / Walsh-Hadamard fast transform on 17 bits, 1 matrix-vector product takes 5 ms!!)
#   LET'S CHECK! On T_{2,2,2,infty}, f(K) <= f_{2,2,2,infty}(K) = (1/48) log lambda_0(2^3; K)!
#   Wait: even better, on T_{2,2,2,2} (only 2 time slices):
#   Wait: on T_{2,2,2,infty}, is f(K) <= f_{2,2,2,infty}(K)?
#   YES! By positive transfer matrix in all 4 axes:
#     f_{L1, L2, L3, L4}(K) decreases in EACH L_i individually!
#   So f_{inf, inf, inf, inf}(K) <= f_{2, 2, 2, inf}(K) <= f_{2, 2, 2, 2}(K)!
#   WAIT A SECOND! What about 2x2x2 with PERIOD 2? On period 2, a 2x2 sheet wrapping the torus has area ONLY 4!
#   So on 2x2x2, there are extra 4-plaquette closed 2-cycles (t^4 terms!) that don't exist in infinite volume!
#   Check how much t^4 hurts at K_c = 0.440687 (t_c = 0.4142):
#   t_c^4 = 0.0294! On 2x2x2, there are 6 wrap-around 2x2 planes, so per plaquette that's ~6/48 * 0.0294 ~ 0.0037!
#   Let's compute EXACT f_{2,2,2,inf}(K) using exact Fast Walsh-Hadamard Transform (FWHT) right now!!
# ==============================================================================

def fwht_inplace(a):
    """In-place Fast Walsh-Hadamard Transform (unnormalized) on length 2^n array."""
    n = len(a)
    h = 1
    while h < n:
        a_view = a.reshape(-1, 2 * h)
        x = a_view[:, :h].copy()
        y = a_view[:, h:]
        a_view[:, :h] = x + y
        a_view[:, h:] = x - y
        h *= 2

def build_2x2x2_gauge_reduced():
    """
    On a 2x2x2 periodic 3-torus (8 sites, 24 links):
    Fix a spanning tree of 7 edges to +1!
    Remaining 17 free links completely parameterize the gauge quotient (exact 1-to-1!).
    Wait: what about the temporal transfer operator T?
    In temporal gauge (with gauge projection):
      (T f)(U) = 2^{-8} sum_{g in {+-1}^8} sum_{U' in {+-1}^{24}} W_sp(U)^{1/2} [prod_e exp(K U_e (U'_e)^g)] W_sp(U')^{1/2} f(U')
    When f is gauge-invariant, summing over g just multiplies by 2^8 (cancelling 2^{-8})?
    Wait: CAREFUL!
    Let's write Z(2,2,2,T) = 2^{-32T} sum_{U, U_0} exp(K sum_{sp} + K sum_{temp}).
    For each fixed slice configuration U (all 24 links), the temporal kernel on ONE link is:
      k(u, u') = (1/2) exp(K u u') = (cosh K / 2) * (1 + t u u'),  t = tanh K!
    (Wait: check normalization! In Z_spin = 2^{-4V} sum_sigma exp(K sum_p sigma_p),
     each of the 8 temporal links gives factor 1/2, each of the 24 spatial links gives factor 1/2,
     so per slice we have 2^{-32} sum_{g in {+-1}^8} sum_{U' in {+-1}^{24}} prod_{24} exp(K U_e g_x U'_e g_y) * W_sp(U')!
     When we gauge-fix the 7 spanning-tree links on EVERY slice to +1, each slice gauge-fixing absorbs
     the 7 non-global gauge transformations g (leaving 2 global flips g = +-1 which act trivially on links!),
     Wait: if we fix U_tree = +1 on slice t and U'_tree = +1 on slice t+1, then in the temporal links g_x,
     we STILL must sum over all g in {+-1}^8 (divided by 2^8), because fixing tree on BOTH slices leaves
     the relative gauge transformation g between slice t and slice t+1 UNFIXED!
     Check: Z = 2^{-32T} sum_{U_t, g_t} ...
     Fixing tree on each slice removes 2^7 redundancy per slice -> 2^7 / 2^32 = 2^{-25} ->
     Wait: on 17 free links + 8 g's = 25 bits, divided by 2^25!
     WAIT A SECOND! That means the transfer matrix on the 17-bit space has:
       (T f)(x) = 2^{-25} sum_{g in {+-1}^8} sum_{y in {+-1}^{17}} W_sp(x)^{1/2} W_sp(y)^{1/2} exp(K * dot(x, y^g)) f(y)
     where dot(x, y^g) sums over ALL 24 links (the 7 tree links have x_e = y_e = +1, so contribution is g_x g_y!).
     Let's double check at K = 0!
     At K = 0: W_sp = 1, exp(0) = 1. Sum over g (2^8) and y (2^17) divided by 2^25 gives 1!
     So T(K=0) is rank-1 projection onto constant with lambda_0 = 1, so f(0) = 0! EXACT!
     Even better: check for fixed g!
     For a FIXED g in {+-1}^8 (only 2^7 = 128 distinct link-flip patterns, since g and -g give the same!):
     - The 7 tree links contribute a scalar factor exp(K * sum_{e in tree} g_x g_y).
     - The 17 non-tree links contribute prod_{i=1}^{17} exp(K x_i (g_i y_i))!
     Wait: the convolution sum_{y} prod_{i=1}^{17} exp(K x_i (g_i y_i)) h(y) is JUST:
       1. Permute/flip y by g: h_g(z) = h(z XOR g_links),
       2. Convolve with prod (cosh K)(1 + t z_i) via ONE FWHT (taking 2 ms)!!
     Wait: even simpler!! Since T acts on gauge-invariant functions and sum_g averages over g,
     instead of summing over 128 g's, we can just do 128 FWHTs? No: 128 * 131072 = 1.6e7 ops -> 0.1s per power iteration!
     WAIT EVEN FASTER! Do the FWHT of h ONCE!
     Wait: if H = FWHT(h), then flipping y by g_links multiplies each Fourier mode k by (-1)^{k . g_links}!
     And the convolution with prod exp(K x_i z_i) multiplies Fourier mode k by (2 cosh K)^{17} t^{|k|}!
     WAIT A SECOND!! Look at the gauge-averaging sum over g in {+-1}^8:
       sum_{g in {+-1}^8} exp(K sum_{e in tree} g_x g_y) * (-1)^{k . g_links}!!
     THE SUM OVER g DEPENDS *ONLY* ON THE 17-BIT FOURIER MODE k (NOT ON x OR y)!!
     It is a DIAGONAL multiplier D[k] in Fourier space (computed ONCE in 10 ms)!!
     OH!! THAT'S INSANELY FAST AND 100% EXACT!!
    """
    # Build 2x2x2 torus sites (0..7) and 24 links
    sites = [(x, y, z) for x in range(2) for y in range(2) for z in range(2)]
    site_idx = {s: i for i, s in enumerate(sites)}
    links = []
    link_idx = {}
    for s in sites:
        u = site_idx[s]
        for d in range(3):
            s2 = list(s); s2[d] = (s2[d] + 1) % 2
            v = site_idx[tuple(s2)]
            link_idx[(u, d)] = len(links)
            links.append((u, v, d))
    # Spanning tree of 8 vertices (7 edges): BFS from vertex 0
    visited = {0}
    tree_edges = []
    queue = [0]
    while queue:
        u = queue.pop(0)
        for ei, (a, b, d) in enumerate(links):
            if a == u and b not in visited:
                visited.add(b)
                tree_edges.append(ei)
                queue.append(b)
            elif b == u and a not in visited:
                visited.add(a)
                tree_edges.append(ei)
                queue.append(a)
    assert len(tree_edges) == 7
    tree_set = set(tree_edges)
    free_edges = [ei for ei in range(24) if ei not in tree_set]
    assert len(free_edges) == 17
    free_pos = {ei: idx for idx, ei in enumerate(free_edges)}

    # Build the 24 spatial plaquettes of 2x2x2 torus!
    # Each plaquette is a bitmask over the 17 free edges (since tree edges are +1!)
    plaq_masks = []
    for s in sites:
        for (d1, d2) in [(0,1), (0,2), (1,2)]:
            u = site_idx[s]
            s1 = list(s); s1[d1] = (s1[d1] + 1) % 2
            s2 = list(s); s2[d2] = (s2[d2] + 1) % 2
            u1 = site_idx[tuple(s1)]
            u2 = site_idx[tuple(s2)]
            e_list = [link_idx[(u, d1)], link_idx[(u1, d2)], link_idx[(u2, d1)], link_idx[(u, d2)]]
            mask = 0
            for ei in e_list:
                if ei in free_pos:
                    mask ^= (1 << free_pos[ei])
            plaq_masks.append(mask)

    # Precompute spatial plaquette sum S_sp[x] = sum_{p=1}^{24} sigma_p(x) for all x in 0..2^17-1
    N = 1 << 17
    xs = np.arange(N, dtype=np.int32)
    S_sp = np.zeros(N, dtype=np.int32)
    for pm in plaq_masks:
        # parity of popcount(x & pm): +1 if even, -1 if odd
        v = xs & pm
        # fast parity of 17-bit int
        v ^= v >> 8
        v ^= v >> 4
        v ^= v >> 2
        v ^= v >> 1
        S_sp += 1 - 2 * (v & 1)

    # Precompute popcount(k) for k in 0..2^17-1
    pop = np.zeros(N, dtype=np.int32)
    for b in range(17):
        pop += (xs >> b) & 1

    # Precompute for each g in 0..127 (fixing g_0 = 0):
    # - tree_agree[g]: sum_{e in tree} (+1 if g_u == g_v else -1)
    # - g_free_mask[g]: 17-bit mask of free edges where g_u != g_v
    tree_agree = np.zeros(128, dtype=np.int32)
    g_free_mask = np.zeros(128, dtype=np.int32)
    for g in range(128):
        # site 0 has bit 0, site i (1..7) has bit (g >> (i-1)) & 1
        def gbit(u):
            return 0 if u == 0 else ((g >> (u - 1)) & 1)
        ta = 0
        for ei in tree_edges:
            u, v, _ = links[ei]
            ta += 1 if gbit(u) == gbit(v) else -1
        tree_agree[g] = ta
        fm = 0
        for idx, ei in enumerate(free_edges):
            u, v, _ = links[ei]
            if gbit(u) != gbit(v):
                fm |= (1 << idx)
        g_free_mask[g] = fm

    return S_sp, pop, tree_agree, g_free_mask

S_sp, pop, tree_agree, g_free_mask = build_2x2x2_gauge_reduced()

def exact_2x2x2_transfer_top(K):
    """Compute exact top eigenvalue of 2x2x2 spatial torus transfer matrix at coupling K."""
    N = 1 << 17
    t = math.tanh(K)
    ch = math.cosh(K)
    W_half = np.exp(0.5 * K * S_sp)
    # Build diagonal Fourier multiplier D[k] = 2^{-25} * 2 * (2 cosh K)^17 * t^{pop[k]} * sum_{g=0}^{127} exp(K * tree_agree[g]) * (-1)^{popcount(k & g_free_mask[g])}
    # Wait: check the factor of 2! g has 256 values (g and -g give identical link flips), so 2 * 2^{-25} = 2^{-24}.
    # Also in FWHT: sum_y (prod_i exp(K x_i z_i)) f(z) where z_i = y_i * (-1)^{g_i}:
    # Note exp(K x_i z_i) = cosh K (1 + t x_i z_i), so sum_{z} prod (1 + t x_i z_i) f_g(z) = sum_k t^{|k|} (-1)^{k.x} (sum_z (-1)^{k.z} f_g(z)).
    # And sum_z (-1)^{k.z} f(z XOR m) = (-1)^{k.m} * FWHT(f)[k]!
    # And inverse FWHT is (1/2^17) * FWHT!
    # Wait: check at K = 0 (t = 0):
    # Only k = 0 survives: sum_y f(y) = FWHT(f)[0].
    # Times ch^17 = 1, times sum_{g=0}^{127} 1 = 128, times 2 * 2^{-25} = 2^{-24} -> total factor 128 * 2^{-24} = 2^{-17}!
    # And FWHT^{-1} of (2^{-17} * FWHT(f)[0] at k=0) gives 2^{-17} * sum_y f(y) = average of f(y)!
    #Wait: check (1/2^17) * FWHT of (delta_{k,0} * A) is A / 2^17, so we want NO extra 2^{-17} if we multiply by 2^{-17} at the end!
    # Let's check exact normalization at K=0:
    # (T f)(x) = 2^{-25} * 2 * 128 * sum_y f(y) = 2^{-17} sum_y f(y).
    # In FWHT: FWHT(T f)[k] = D_hat[k] * FWHT(f)[k], where at K=0, D_hat[0] = 1, D_hat[k>0] = 0!
    # Check: T f = 2^{-17} FWHT(D_hat * FWHT(f)): for f = 1, FWHT(f) = (2^17, 0, ...), * D_hat -> (2^17, 0, ...), FWHT * 2^{-17} -> (1, 1, ...).
    # So D_hat[k] = 2^{-7} * (cosh K)^17 * t^{pop[k]} * sum_{g=0}^{127} exp(K * tree_agree[g]) * (-1)^{k . g_free_mask[g]}!
    # Wait: check factor of 2^17!
    # sum_{y in {0,1}^17} prod_i (cosh K (1 + t (-1)^{x_i + y_i + g_i})) f(y)
    # = (cosh K)^17 sum_{k} t^{|k|} (-1)^{k.x} (-1)^{k.g} (sum_y (-1)^{k.y} f(y))
    # = (cosh K)^17 * FWHT( k -> t^{|k|} (-1)^{k.g} FWHT(f)[k] )[x]!
    # Now multiply by 2^{-25} * 2 * exp(K * tree_agree[g]) and sum over g=0..127:
    # = 2^{-17} * FWHT( k -> [ 2^{-7} (cosh K)^17 t^{|k|} sum_{g=0}^{127} exp(K * tree_agree[g]) (-1)^{k.g} ] * FWHT(f)[k] )[x]!
    # CHECK AT K = 0: 2^{-7} * 1 * 1 * 128 = 1!
    # CHECK AT K -> infinity (t -> 1):
    #   Only g = 0 has tree_agree = +7 (all others <= 5), giving 2^{-7} (e^K / 2)^17 * e^{7K} = 2^{-24} e^{24 K}!
    #   Wait: on the all-0 configuration x = 0, S_sp[0] = 24, so W_sp(0) = e^{24 K}!
    #   And total weight per slice at K -> inf should be 2^{-24} e^{48 K} (Wait: 3V = 24 bits fixed, 6V = 48 plaquettes -> f(K) = K - (1/2) log 2 => log lambda_0 / 48 = K - (1/2) log 2 => lambda_0 = 2^{-24} e^{48 K}!!).
    #   Check our formula at K -> inf: W_sp(0) = e^{24K}, times 2^{-24} e^{24K} = 2^{-24} e^{48K}!! EXACT!!
    ks = np.arange(N, dtype=np.int32)
    g_sum = np.zeros(N, dtype=np.float64)
    for g in range(128):
        w = math.exp(K * int(tree_agree[g]))
        v = ks & int(g_free_mask[g])
        v ^= v >> 8
        v ^= v >> 4
        v ^= v >> 2
        v ^= v >> 1
        g_sum += w * (1.0 - 2.0 * (v & 1))
    D_hat = (2.0 ** -7) * (ch ** 17) * (t ** pop) * g_sum

    # Power iteration on symmetric positive operator T = W_half * F^{-1} D_hat F * W_half
    v = np.ones(N, dtype=np.float64)
    v /= np.linalg.norm(v)
    lam = 1.0
    for it in range(40):
        u = W_half * v
        fwht_inplace(u)
        u *= D_hat
        fwht_inplace(u)
        u *= (2.0 ** -17) * W_half
        new_lam = np.linalg.norm(u)
        if abs(new_lam - lam) < 1e-13 * new_lam:
            lam = new_lam
            break
        v = u / new_lam
        lam = new_lam
    # Also compute exact Z(2,2,2,2) = Tr(T^2)? Wait: f_{2,2,2,inf} = (1/48) log(lam) is ALREADY sharper than f_{2,2,2,2}!
    return math.log(lam) / 48.0, lam

# Verify at K = 0.0 and K = 5.0!
f0, _ = exact_2x2x2_transfer_top(0.0)
f5, _ = exact_2x2x2_transfer_top(5.0)
print(f"Sanity check: f(0) = {f0:.2e} (exp 0), f(5) - (5 - 0.5 ln 2) = {f5 - (5 - 0.5*math.log(2)):.2e}")

Kc = 0.5 * math.asinh(1.0)
fc_ub, _ = exact_2x2x2_transfer_top(Kc)
print(f"\nExact f_{{2,2,2,inf}}(K_c) = {fc_ub:.8f}  (compare log cosh K_c = {math.log(math.cosh(Kc)):.8f})")
print(f"Excess over log cosh K_c: {fc_ub - math.log(math.cosh(Kc)):.8f}")

print("\nRIGOROUS UPPER BOUND ON m(K) and m*(t) via convexity from f_{2,2,2,inf}(K_c):")
for K2_label, K2 in [("K_c", Kc), ("0.42", 0.42), ("0.40", 0.40), ("0.38", 0.38)]:
    f2_ub, _ = exact_2x2x2_transfer_top(K2)
    best_eff_z = 0.0
    best_info = None
    for i in range(1, 300):
        K1 = K2 - i * 0.001
        if K1 <= 0.15:
            break
        t1 = math.tanh(K1)
        # Lower bound on f(K1): log cosh K1 + (1/6)*log(1 + ...) -> even trivially log cosh K1!
        # Wait: even better lower bound: tile Z^4 by disjoint unit 3-cubes!
        # How many disjoint unit 3-cubes can be packed per site? At least 1/8 per site = 1/48 per plaquette!
        # Even simpler: f(K1) >= log cosh K1 + (1/48) log(1 + t1^6) (100% rigorous by GKS deleting all plaquettes outside disjoint cubes!).
        f1_lb = math.log(math.cosh(K1)) + (1.0/48.0) * math.log(1.0 + t1**6)
        m_ub = (f2_ub - f1_lb) / (K2 - K1)
        if m_ub >= 1.0 or m_ub <= t1:
            continue
        m_star_ub = (m_ub - t1) / (1.0 - t1 * m_ub)
        eff_z = t1 / ((1.0 + t1 * m_star_ub) ** 9)
        if eff_z > best_eff_z:
            best_eff_z = eff_z
            best_info = (K1, t1, m_ub, m_star_ub, eff_z)
    if best_info:
        K1, t1, m_ub, ms_ub, ez = best_info
        print(f"  K2={K2_label:4s} (f2_ub={f2_ub:.6f}): best at K1={K1:.3f} (t1={t1:.4f}) | m<={m_ub:.4f}, m*<={ms_ub:.4f} | eff_z={ez:.5f} (mu<={1/ez:.3f})")
