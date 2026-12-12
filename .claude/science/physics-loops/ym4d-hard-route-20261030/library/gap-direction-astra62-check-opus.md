# Check of row 1968, `gap-direction-astra62.md` (FINISH row 1971)

Read in full: `library/gap-direction-astra62.md` (310 lines); `library/gap-purity-crux-card.md` (64 lines); `library/gap-solve5-astra62.md` sections 1 (lines 11-37) and 10 (lines 326-355, eq. (25) and its proof); `lean/gapchain/GapChain/Transfer.lean` lines 512-555 (the kernel); `ym4d-direction-astra/RECEIPT-MarkedCut.md`; the limit statement lines of `lean/gapchain/GapChain/PurIo.lean` (grep, lines 174-405). Not read: rows 1944-1966 cited in the twin tests, GL3 of the Sussman-Alpoge outline, `MarkedCut.lean` itself.

checker: Opus 5.5 (laptop subagent), 2026-11-30. Line-by-line hand check. Exact rational arithmetic in python3 -I (fractions) was used as a guide only, in a scratch folder outside the repo.

## Plan

1. Read the note in full, the crux card in full, and row 1151 (`gap-solve5-astra62.md`) section 10 and section 1.
2. Check the eight groups of PROVED steps named in the row brief, in order. Give each a verdict.
3. Redo the rational arithmetic exactly (the pi bound, 457/625 comparison, the constants).
4. Answer (a) and (b). Write the summary and the RESULT line.


## 1. Eq. (1), T = sum a_w |f_w><f_w|, trace norm, neutral projection

Verdict: **HOLDS.**

- I checked the kernel against `Transfer.lean` 548-555. It is M(u)M(v) times a Haar vertex-gauge integral of prod_e exp(-beta(1 - halfTrace(g_z v_e g_z'^-1 u_e^-1))). Dropping e^{-beta|E|} leaves exp(beta g_z . R_e g_z') with R_e an SO(4) map. This is the integrand that row 1151 (25) expands.
- Row 1151 (25) expands exp(v_e g.Rg') in m_e copies with beta^m/m!. Unit-vector moments in R^4 of degree 2r are the sum over pairings divided by 4*6*...*(2r+2). I checked this denominator (d(d+2)...(d+2r-2) at d=4). Each closed strand gives the real trace of g -> X g Y^-1, which is tr X tr Y in ordinary 2x2 traces. So the weight of (1) carries no extra 4. This matches "factor four in the weight, two normalized traces with 1/2".
- Trace norm: ||f_w||^2 <= 4^{#walks} since |tr| <= 2 and M <= 1. The sum of a_w 4^{#walks} is the electric integral at two identity fields, which is at most e^{beta|E|}. So the positive series converges in trace norm.
- Neutral projection: a centre translation flips the links of one direction on one plane. f_w gets the sign (-1)^(sum of m_e over the flipped edges). So each f_w is a character vector. P0 keeps f_w exactly when all three crossing parities are even, that is, zero mod-2 homology. The parity depends only on m_e mod 2.
- (2): sum_w a_w |T0^s f_w><T0^s f_w| = T0^{2s+1}. So the mean of R_w under pi is T0^v/Z_v. 1024 | n gives u = n/512 even, so v = u-1 is odd. HOLDS.
- "Support and moves" (not in the brief list): the logic holds given strict positivity of the one-link electric multipliers (cited to GL3; I did not read GL3). The 1/8 containment probability is (1/2)^3. HOLDS, GL3 NOT CHECKED.

## 2. (3) implies purity >= 3/4

Verdict: **HOLDS.**

- Apply the first bound of (3) to g_k(w) = <E_k, R_w>_HS for an orthonormal basis E_k of real self-adjoint Hilbert-Schmidt operators. |g_k| <= 1. Sum over k (Tonelli; all terms nonnegative). The left side is E_{pi Q}[(1/2)||R_w - R_w'||^2], because under pi Q the two draws are conditionally independent given the exterior. For unit rank-one projectors (1/2)||R - R'||^2 = 1 - |<x,x'>|^2/(||x||^2||x'||^2). The right side is gamma(1 - Tr Rbar^2). With the second bound, 1 - Tr Rbar^2 <= 1/4.
- Monotonicity: h(t) = log sum lambda_i^t is convex (Holder, or log-sum-exp). Secant slopes of a convex function increase in both endpoints. [2v, 2v+2] lies to the right of [v, v+1] for v >= 0. So (h(2v+2) - h(2v))/2 >= h(v+1) - h(v). This is h(2v+2) - 2h(v+1) >= h(2v) - 2h(v), i.e. purity(v+1) >= purity(v). Zero eigenvalues drop out.
- 3/4 > 457/625 and 4/3 < 625/457 (1828 < 1875). Checked exactly.

## 3. Four ends (4), six ends (5), coefficient 32, sign test

Verdict: **HOLDS.**

- Four ends: the rest pairs the four ends into two based excursions. The three pairings give tr A tr B, tr(AB), tr(AB^-1). B + B^-1 = (tr B) I gives t0 = t+ + t-. Counts are fixed, so a_w is common. Rewiring at a vertex keeps m_e mod 2, so all three are neutral together. ||z||^2 <= 2(||x||^2 + ||y||^2) gives each probability <= 2/3, and the same for x = z - y, y = z - x.
- Variance: 1 - Tr Rbar^2 = 2 sum_{i<j} p_i p_j (1 - c_ij) = 2 sum Gram_ij / S0^2. The Gram determinant is invariant under a unimodular change of the pair, so Gram(x, x+y) = Gram(y, x+y) = Gram(x,y). This gives 6 Gram(x,y)/S0^2.
- Six ends: 15 pairings = 1 (three loops) + 6 (one loop and a joined pair) + 8 (one walk). Quaternion algebra gives Re(ABC) = (even part) - a.(b x c) and Re(ACB) = (even part) + a.(b x c). So tr(AB^e C^h) - tr(AC^h B^e) = -4 e h d. I checked this identity numerically on 2000 random SU(2) triples (error 9e-16) as a guide. For h+k, h-k with k = -2ehd F: 2|h><h| + 2|k><k|, and 2|k><k| = 8|Fd><Fd|. Four sign pairs give 32. The rest is a sum of positive rank-one terms in even data.
- Sign test: I enumerated the 15 pairings at A=i, B=j, C=+-k. Sum t^2 = 32 and the cross sum = -32. HOLDS. The three squares on direction pairs (+1,+2), (-2,+3), (-3,-1) use six distinct edges at the centre and are edge-disjoint.

## 4. (6), the marking, J_j, P_j, (9), b_beta, (7)

Verdict: **HOLDS** (one implicit step; see correction C1).

- (6): petal coefficient beta^12 4^-9 /(4*6*8). The 32-term is one of 15 positive terms, so it is a lower bound. Exterior diagrams with m_e = 0 on D factor off: their sum is the neutral diagonal kernel K_out with couplings on D deleted. The petals have zero homology, so neutrality passes to the exterior. In each of the 8 centre-twisted diagonal vertex integrals the integrand is positive and each restored factor exp(beta x) is <= e^beta. So the full neutral diagonal is <= e^{beta|D|} K_out. Private links: 3 links, at most 12 spatial plaquettes, each of M^2 weight beta(1 - halfTrace) in [0, 2beta]. So the conditional density is >= e^{-24 beta} Haar. E d^2 = sum eps_ijk^2 /4^3 = 3/32. Product: 32 * 3/32 = 3. HOLDS.
- V and J_j: V V* = T0 and V is Hilbert-Schmidt. Families w^+ are disjoint (remove the last two labels on the 12 edges). b is a unit vector. sum b_pi t_pi = 4 * (-4d/sqrt 8) = -4 sqrt2 d; its square is 32 d^2. (8): 24 factorial factors each <= H+2; 2*9 + 6 = 24 vertex factors each <= H+14 (2r_x <= H because all incident edges lie in D_j). So r >= beta^24/(H+14)^48. Norm: rho^H <= e^{-H/t}, and (H+14) e^{-H/(48t)} <= 48t/e + 14 <= 64t. So c_w^2 <= e^{-61}/1024 < 1. V J_j e_w = sqrt(kappa rho^H a_w) d_j^2 f_w. HOLDS.
- Commutation: membership, the scalar c_w and r(w) read only counts and pairings on D_j. D_j and D_k are disjoint. J_j, J_k, J_j*, J_k* commute, so prod P_j = (prod J)(prod J)*. Outcomes prod P^[F] are products of commuting positive contractions, hence positive, and sum to I. HOLDS.
- (9): exp(rho beta X) = exp(beta X) exp(-beta(1-rho) X), so the success kernel is the positive Wilson integrand times h_j. Petals are contractible, so d_j is invariant under the centre twists. Bound: beta(1-rho) = beta/t < 1, so the exponential is <= e^60; |d| <= 1. **C1:** the step also needs kappa <= e^{-61}. It holds because beta^24 <= t^24 <= (64t)^48, but the note does not say it.
- Conditional success: under the full link measure of the cylinder (all spatial and temporal links and the centre sign), a private link has conditional density exp(z.u) with |z| <= 4 beta (four spatial plaquettes, full weight from M^2) + 2 beta (two time-like plaquettes) = 6 beta. Other flags' factors read only D_k and links at the two slices away from the six private links. So conditioning on them keeps the tilted-sphere law.
- b_beta: for h <= 1, density >= e^-1/e^1 times Haar, so entries >= e^-2/4. For h >= 1, the rotation identity E[u_0 - h u_i^2] = 0 gives E u_i^2 = E u_0/h; E u_0 increases in h; at h = 1 it is >= e^-2/4; so the entry is >= e^-2/(4h) >= e^-2/(24 beta) >= b_beta. Longitudinal >= 1/4 by the Chebyshev (two-copy) inequality for u_0^2 and cosh(h u_0). HOLDS.
- Tower: each step conditions on all other links, not on a marginal. So each step uses the exact tilted-sphere conditional. The chain gives b|bxc|^2, then 2b^2|c|^2, then 6b^3, and 36 b^6 for both slices. (7) follows by revealing failures in turn. HOLDS.

## 5. Sizes (10), (11), (12), and 8 alpha < 3

Verdict: **HOLDS.**

- c_*: exponents e^{-61-60-12} = e^{-133} and t^{24-48-6} = t^{-30}. Checked.
- Grid: spacing 8; petal vertices at offset <= 1 and D_j edges reach offset 2, so D_j are disjoint and patches are >= 6 apart. A wrapped interval of length n/2 has a piece >= n/4, giving >= n/64 grid points for large n. (10) is a union bound over n^3 translates. HOLDS.
- alpha: `PurIo.lean` (lines 174, 356, 370) states the limit 11/(3 pi^2). I did not reread its proof (kernel-checked consumer). With n = l L^K, beta/log n -> alpha.
- (11): erasing S removes beta on S. The new factor is e^{-beta X_e}. Upper bound kappa e^{-h beta} e^{(60-h)beta(1-rho)} e^{h beta} <= e^{-1}. Lower bound kappa e^{-60-2h beta} d^2 d^2. With S deleted, the vertex integral does not read the erased links and M and d_j are centre invariant. So the success kernel is phi(x_A,t_A) phi(x_B,t_B) G(t_A,t_B): rank one at fixed exteriors. HOLDS.
- pi bound (exact, fractions): sum of the truncated series minus 47/60 = 407/362880. 9(47/15)^2 = 2209/25 > 88. So pi^2 > 88/9 and 8 alpha < 3. Numerically 3 - 8 alpha = 0.0279.
- (12): each link (x, x+e_i) is the +i departure of the patch centred at x; over 8^3 offsets and 3 orientations each link appears once. Retained cuts for one link are 1536 apart, so their private links and seams are disjoint. 1 - 2 alpha = 0.257 > 0. HOLDS.
- "Distances": requires 8 alpha/3 < 1, true. HOLDS.

## 6. (13), (13a), (13b)

Verdict: **HOLDS.**

- Pi_j: phi_j = M d_j^2 is gauge invariant (d_j is a triple product, invariant under SO(3) conjugation at the centre) and centre invariant. The fibre maps are measure-preserving. So Pi_j acts on the neutral physical space.
- (13): S_j = V P_j V* has kernel phi phi G, so S_j = Pi_j S_j Pi_j <= Pi_j T0 Pi_j <= lambda_* Pi_j. sum_j S_j = sum_F |F| V K_F V* >= sum_{F != 0} V K_F V*. So T0 <= B + lambda_* sum Pi_j. The weighted sum is bounded by Tr(T0^{v-1} B)/Z_v <= (1-p)^m. HOLDS.
- Commutation of the Pi_j: no unit plaquette meets two erased sets. At fixed links outside the union, phi_j = (scalar not depending on x_j) * M_j(x_j, rest) d_j(x_j, rest)^2. The normalized fibre projection drops the scalar. So Pi_j acts on its own tensor factor L^2(dx_j). HOLDS.
- (13a): E 2^-Y <= (1-p/2)^m and Markov give exp(-(1-log 2)mp/2). For F_j = 1, K_F <= P_j (commuting positive factors), so V K_F V* <= S_j, hence V K_F V* = Pi_j (.) Pi_j. On the intersection of ranges for |F| >= mp/2, N_J >= |F|, so the range lies in H. T0 <= B' + lambda_* H follows. The band estimate follows. HOLDS.
- (13b): all Pi_j on one cut commute, so all H(C) commute and H_all is their product. With sigma = (1 + 8alpha/3)/2, 3 sigma - 8 alpha = 3/2 - 4 alpha = 0.0140 > 0, so min_C m_C p -> infinity. This margin is very small; the limit holds, but only at astronomically large n (c_* is about e^{-333}). Logically this does not matter for "infinitely many k". HOLDS.

## 7. (15)

Verdict: **HOLDS** (conditional on (14), as the note states).

- T_G = sum_{F in G} V K_F V* <= T0. The mean of R_a under pi_G is rho_G = T0^s T_G T0^s / Z_G. The projector proof of item 2 applies verbatim to (14) and gives Tr rho_G^2 >= 3/4.
- T0^v/Z_v = (1-eps) rho_G + eps rho_B with both positive trace class. Tr(rho_G rho_B) >= 0. So Tr[(T0^v/Z_v)^2] >= (1-eps)^2 3/4.
- eps = 1 - Z_G/Z_v = Tr(T0^{v-1}(T0 - T_G))/Z_v, which is exactly eps_G of (13b). So eps <= 1/100 at late cutoffs.
- (99/100)^2 * 3/4 = 29403/40000 > 29248/40000 = 457/625. Checked exactly. The convexity step of item 2 then gives the purity at u.
- (16): g = 1_A in the first bound and D_G <= gamma/4 give it in one line. HOLDS.

## 8. Twin tests and the two failed routes

- U(1) and Z_2: **HOLDS.** Abelian holonomies commute, so the two orders have equal traces and the success vector b has zero column. The success operator is zero.
- SPIN: **HOLDS** (flat transports telescope). ANISO: **HOLDS WITH A CAVEAT.** The argument (fixed-frame products of one diagonal D commute) is sound as stated. I did not read rows 1944-1950 to confirm that this is their ANISO law. NOT CHECKED against source.
- TWIN, rows 1948 and 1953: **HOLDS.** The functional equation w(rho x) = w(x) e^{-beta(1-rho)x} on [-1,1] forces w = w(0) e^{beta x}. For row 1953, (log w)'' is the variance of the slopes b, Rb, strictly positive, so log w is not linear. Continuity and full Haar support of the half-trace give a positive Haar mean. The forms of the row 1948 and 1953 weights are taken from the note; I did not read those rows.
- BUMP: logic **HOLDS** given the stated premise (a common circle subgroup before gauge). Premise NOT CHECKED against row 1962.
- Matched marginals: the uniqueness argument (ratio independent of each link, hence constant) **HOLDS**. The explicit row-1963 member: the counting (6N^4 = 3d/2 plaquettes, density <= e^{3yd}, d/16 edge-disjoint even plaquettes, no atoms) **HOLDS**. The use of row 1963's bounds (1)-(4) and its constants is **NOT CHECKED**.
- Neutral spectators: **HOLDS.** With orthogonal spectator rays, (14) would need gamma/2 <= Pr(g != g') <= D_G <= gamma/4.
- Failed route 1 (four-end switches): **HOLDS.** At A = exp(i pi/4 sigma_3), B = exp(+-i pi/4 sigma_3) the three traces /2 are (1,0,1) and (1,1,0). I computed the 2x2 state exactly for m = 2, 4, 6: diagonal (9/10, 1/10), off-diagonal 3/(10*2^m), purity 0.831, 0.8207, 0.8200, all > 0.82. Each switch probability is <= 2/3. A = {some minus} has variance > 1/25 while its mean conditional variance is <= 2^{-m/2}. So the first bound of (3) fails with purity above threshold.
- Failed route 2 (two binary variables): **HOLDS.** Each T_j = M (K_j tensor all-ones) M is positive with K_j eigenvalues 1 +- zeta. All entries of T_j - P are <= e^{-n}, so ||T_j - P|| <= 4 e^{-n} (Frobenius). Purity -> 1/2. The never-erased event is the two constant words, of weight about 2^{1-v}.

## (a) Is (14) a genuine reduction of (PUR-io)?

No. It is a sufficient condition at least as hard as (PUR-io).

- What (14) asks beyond (PUR-io). (PUR-io) states one trace ratio. (14) asks for two things with one constant gamma: (i) a Poincare inequality with constant gamma for half-side block resampling of the full marked diagram law pi_G, for every L^2 function of the labels (counts, pairings, flags), not only the ray projector; (ii) the ray bound D_G <= gamma/4: one cube resample must move the midpoint ray, after T0^s of physical time l/1024, by at most a quarter of the mixing rate.
- (14) is strictly stronger in general. Failed route 1 is a positive law with purity 0.82 in which bound (i) fails for every uniform gamma. So purity does not imply (14).
- A proof of (14) contains the whole mass-gap content. (14) gives purity >= 457/625 at the selected cutoffs by the proved steps (items 2 and 7), which are a few lines each. (PUR-io) then gives the mass gap through the kernel-checked consumer. So any proof of (14) is a proof of the gap.
- The marking does not enter that derivation except through eps_G <= 1/100. The four-link rank-one factorization and (13b) are not used in (15). The note does not show how they make (14) easier. (13b) puts the low band in H_all but gives no bound on the dimension of H_all; the note says so itself. Bound (ii) is a statement that local perturbations do not move the midpoint state, which is clustering at physical time l/1024.
- Against the card: (PUR-io) follows from (14) by local steps alone, so (14) fails item 3 of the "new" gate. It is a restatement of comparable (likely greater) difficulty.

## (b) Does the marking separate 4D from 5D SU(2)?

The note's ARGUED statement is right.

- Every PROVED marking step is local: the six-end identity (5), the J_j construction, (9), the tilted-sphere bound, (11) and the Pi_j algebra. Each holds verbatim with three petals in a spatial 3-plane of a 4-dimensional spatial slice. Only constants change (for example |z| <= 8 beta, |D_j| larger).
- The size steps are easier in 5D. There is no logarithmic running to force beta -> infinity. At fixed beta >= 1, p_beta is fixed and n^4 p_beta -> infinity. The 3 - 8 alpha margin is a 4D coefficient fact, not a mechanism that reads the dimension.
- So the marking produces the same output in weak-coupling 5D SU(2). There the standard expectation (not proved here) is a Coulomb phase with no gap, where purity at time n/512 fails. And in gapped 3D compact U(1) the mark has zero weight. So the mark is neither sufficient for a gap nor necessary for one.
- Implication for (14): (14) must carry the full dimension test (Q3 of the card). It must fail in weak-coupling 5D SU(2) and hold in 4D, and no part of its proof can be an argument that also runs in 5D. The marking does not reduce what (14) must read.

## Corrections

- C1 (item 4, after (9)): add "kappa <= e^{-61}, since beta^24 <= t^24 <= (64t)^48" to the proof of h_j <= e^{-1}.
- C2 (Verification paragraph): "Its kernel run is pending on the lead side" is out of date. The receipt `ym4d-direction-astra/RECEIPT-MarkedCut.md` records a clean kernel run (8 theorems, standard axioms).
- C3 (twin tests): the ANISO, BUMP, row 1948/1953 and row 1963 items rest on the definitions in those rows. They should say that the premise is quoted, or cite the exact lines.
- C4 (13b): state the margin 3 sigma - 8 alpha = 3/2 - 4 alpha (about 0.014) so a reader sees that eps_G <= 1/100 holds only at very large n. This changes no claim.

## Summary

All PROVED steps in the eight groups hold by hand. The positive decomposition of the neutral Wilson transfer, the four-link erasure, (13)-(13b) and the purity bookkeeping (15) are correct. Item 4 has one implicit inequality (C1). Several twin tests rest on premises from rows I did not read. The new content is a positive local mark that is dimension-blind. The open lemma (14) implies (PUR-io) by short steps and is strictly stronger than purity in general. It carries the whole gap content.

RESULT: HOLDS WITH CORRECTION (C1-C4; no step fails). (a) (14) is not a genuine reduction: it is a stronger sufficient condition (a uniform block Poincare inequality on the marked diagram law plus a midpoint ray bound D_G <= gamma/4), it implies (PUR-io) by local steps, and any proof of it contains the whole mass-gap content; the marking enters only through eps_G <= 1/100. (b) Yes, the marking does not separate 4D from 5D SU(2) (and gives zero weight in gapped 3D U(1)); so (14) must carry the entire dimension test by itself.
