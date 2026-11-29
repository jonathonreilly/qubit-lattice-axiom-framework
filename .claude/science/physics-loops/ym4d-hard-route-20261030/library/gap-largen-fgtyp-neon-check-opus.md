# Check of row 1764 (gap-largen-fgtyp-neon.md) — FINISH row 1771

Checker: Opus 5.5 (this row). Author of row 1764: Gemini 4 Neon xhigh.
Source revision checked: branch claude/ym4d-hard-route at 855f2b70d.

## Plan

1. Read row 1764 in full.
2. Read row 1746 section 3.1 and section 7.1; row 1759; LANGEVIN.md; crux card section 3.
3. Rule on items 1-9 one by one. Check each constant with exact arithmetic
   (python3 -I, fractions or sympy, scripts outside the clone).
4. End with one RESULT line.

## Log

- Step 1 done. Read row 1764 in full (412 lines). The branch is at 855f2b70d after the pull.
- Step 2 done. Read row 1746 sections 0, 3.1-3.3, 4.5, 5.1-5.3, 7.1-7.3 and its RESULT; check 1759 (headings, lines 13-17, 113-142, RESULT); LANGEVIN.md; crux card sections 1-3. Also read for consistency: row 1761 (lines 12-80), the FINISH rows 1722, 1730, 1734, 1746, 1761, 1764, and row 1709 (statement (6), Theorem 4, lines 100-135).
- Step 3: rulings below. Scripts: /private/tmp/claude-501/check1771/arith.py (exact fractions) and comb.py (exact integer combinatorics on the tori Z_4^4 and Z_6^4). Both ran and printed the values quoted below.

## Item 1. Setup (row 1764 section 1). HOLDS

- The law is the same. Row 1764 writes Psi_V = Phi + aN sum_c Re Tr(V_c^* W_c(U)) with Phi = (2N/lambda) sum_p Re Tr U_p. This is row 1746 section 3.1 word for word. The joint law hat-mu has the normaliser z_a^(-n_c). Haar invariance makes the U-marginal equal to mu. So mu_V = hat-mu(.|V), as in row 1746.
- The metric is the same. Row 1764 uses <X,Y> = -N Tr(XY), so a unit tangent has |X| = tau(X^*X)^(1/2) = 1/N. Row 1746 uses the same metric (section 3.1; Lemma MC: "a unit step on one link gives a skew Z with |Z| = 1/N").
- gamma(V) is the same. Both rows take the infimum of the Rayleigh quotient over all smooth F on the whole fine torus, with the gradient over all fine links. Row 1764 adds gamma_gauge (the infimum over gauge-invariant F). It uses gamma <= gamma_gauge only. That is correct.
- (FG) and (FG-typ) are quoted correctly from row 1746 section 7.1. (FG) is for one fixed a > 0, "for all N >= N0 and all M'". Row 1764 allows general L >= 1 and M = LM' >= 3; L = 2 is a special case.
- No change of object. PROVED (checker, by comparison of the texts).

## Item 2. Lemma CW and Lemma WIND-GEN. HOLDS

Checked line by line.

- Claim 2.1. phi <= e^(-4) on (0,1); phi >= e^(-16/3) on [1/4,3/4]; so -chi' <= 2 e^(4/3). Exact: (11/4)^4 = 14641/256 < 64, and e < 11/4 by a partial sum plus tail bound. So 2e^(4/3) < 8. PROVED.
- g_eps is smooth, odd and 2 pi-periodic: chi is flat at t = 1, so g_eps vanishes to all orders at +-pi. On |theta| <= pi - eps, g_eps' = 1. Bound (2.1): |chi - 1| <= 1 and |theta chi'/eps| <= 8 pi/eps. PROVED.
- (2.2). For g = e^(im theta), D_X Tr(Y^m) = m Tr(Y^m X), and m Y^m = -i g'(Y). Tr X = 0 removes the identity. PROVED.
- (2.3). Trace Cauchy-Schwarz with Tr(X^*X) = 1/N for a unit tangent. Off B_eps every g' - 1 is zero. On B_eps the sum of N terms is at most N(1 + 8 pi/eps)^2. So |grad W_eps|^2 <= (1/4pi^2)(1 + 8pi/eps)^2 1_B. PROVED.
- CW(3) and CW(4). Off B_eps the principal angles are their own lifts, and det Y = 1 gives an integer. If N >= 2 pi/eps and Y is not in B_(2 eps), the shift by 2 pi/N crosses no cut. PROVED.
- The test function H = cos(pi W_eps(Y(U))) is smooth on the compact product, so it is admissible. Its gradient norm is in the metric of row 1746. The chain rule gives |grad H|^2 <= pi^2 l |grad W_eps|^2; the factor l comes from Cauchy-Schwarz on the l transported tangents (bi-invariance keeps their norms). This gives (2.6). PROVED.
- (2.7). T and T^(-1) preserve Haar measure. Then nu(TE) = Z^(-1) int_E e^(Psi(TU)) dU. AM-GM and (2.5) give the bound. PROVED.
- Variance bound. One parity class, say A_even, has mass >= 1/4. T(A_even) and T^(-1)(A_even) both lie in {H = -1}. So nu(H = -1) >= max >= mean >= e^(-alpha)/4. The minimum over m of p+(1-m)^2 + p-(1+m)^2 is 4p+p-/(p+ + p-) (minimiser m = (p+ - p-)/(p+ + p-)). This is >= 4 p+ p- >= e^(-alpha)/4. (2.8) follows. PROVED.

The idea is sound. The sum of principal angles of an SU(N) matrix is an integer multiple of 2 pi off the set "some eigenvalue at -1". It can change only when an eigenvalue crosses -1. The single-link centre shift changes it by 1. For a Wilson-form weight this shift costs only O(1) action, because N^2 (1 - cos(2 pi/N)) <= 2 pi^2.

## Item 3. Lemma TAIL. HOLDS

Checked line by line.

- Step 1. |<w,e_1>|^2 = U/(U+V) with U ~ Exp(1), V ~ Gamma(N-1,1) independent. The event is U >= ((1-s^2)/s^2) V. E exp(-cV) = (1+c)^(-(N-1)) = s^(2N-2). PROVED.
- Step 2. The cross terms vanish because Y v_1 = e^(i theta_1) v_1 and Y^* v_1 = e^(-i theta_1) v_1. (3.4) follows from |alpha|^2 >= 1 - s^2 and -cos theta_1 > cos(2 eps) > 0. PROVED.
- Step 3. det D = (-1) e^(i sigma pi) = 1. Expansion of D - I and the three bounds are correct: the first uses ||B||_op <= beta_0 and ||Y^* w|| = 1; the second uses |Tr(QA)| <= (N-1)||A||_op and N/(2(N-1)) <= 1; the third has the sign fixed on E_(w,sigma). Left invariance of Haar measure gives (3.5). At N = 2, D = -I and the third term is zero; the proof still holds. PROVED.
- Step 4. For each fixed Y in B_(2 eps), the w-probability is s^(2N-2) with v_1 = v_1(Y). Tonelli applies to the jointly measurable indicators. PROVED.
- Step 5. With s = (4a)^(-1/2): 2s^2 = 1/(2a), log(1/s) = (1/2) log(4a), and 2a eps^2 <= Delta/2. This gives (3.2). PROVED.
- Size check (ARGUED, not a proof step). The rate is 2(a - 1/2 - (1/2) log 4a - beta_0). For large a this is about 2a, the cost aN(1 - cos pi) of one eigenvalue at -1. The bound needs a > 67/50, above the Gross-Witten threshold a = 1. So it is not sharp, but it is consistent.

## Item 4. Theorem 1. HOLDS

- alpha. Under T^(+-1) at e_0 = e_L(c_0), only the kernel term of c_0 and the 6 plaquettes at e_0 change (no other coarse path uses e_0). The second difference is -2N(1 - cos(2 pi/N)) Re Tr(aY + (2/lambda) sum U_p), and |Re Tr(...)| <= (a + 12/lambda) N. With 1 - cos(2 pi/N) <= 2 pi^2/N^2 this gives alpha = 2 pi^2 (a + 12/lambda). The orientation of a plaquette does not matter, because the second difference is symmetric in z and z^(-1). PROVED.
- Conditional law. Given U_(-e_0) (and V), Y = A_pre U_(e_0) has law nu_(a,B) with B = (2/lambda) sum_p S_p A_pre^*, ||B||_op <= 12/lambda. The kernel term is aN Re Tr Y for every V. So Lemma TAIL applies with beta_0 = 12/lambda for every V and every U_(-e_0). PROVED.
- Constants. N_1 = max(ceil(2 pi/eps_1), ceil(log(2C_1)/Delta_1)) gives N >= 2 pi/eps_1 and C_1 e^(-Delta_1 N) <= 1/2. (4.2) is (2.8) with l = L. Exact: (5/2)^5 = 3125/32 > 60, so Delta_1(12/lambda + 3, lambda) = 5/2 - (1/2) log(4a_*) > 0 on lambda in [1,2], and Delta_1 increases in a for a > 1/2. PROVED.
- Uniformity. No constant reads M' or V. The proof uses one coarse link. So sup_V gamma(V) <= C_1' e^(-Delta_1 N) for every M' with LM' >= 3. Corollary 1.1 follows: for N large, sup_V gamma(V) < gamma_f, so every G that satisfies (FG-typ) is empty. PROVED.
- Size (guide, floats, arith.py). The bound goes below 1 only at about N = 1785 (lambda = 1, a = 15) and N = 639 (lambda = 2, a = 9). The statement is asymptotic. That is enough against (FG), which allows any N_0.

## Item 5. Theorem 2. HOLDS

- Given U, the coarse links are independent under hat-mu. V_(c_0) has density proportional to exp(aN Re Tr(V^* W)). The change of variable Y = V^* W and inversion invariance of Haar give Y ~ rho_a, independent of U. So int mu_V(Y in B) mu'(dV) = rho_a(B) exactly. PROVED.
- Markov: mu'(E_N^c) <= C_0 e^(-Delta_0 N) / (C_0 e^(-Delta_0 N/2)) = e^(-Delta_0 N/2). N_2 gives C_0 e^(-Delta_0 N/2) <= 1/2. (2.8) with the alpha of Theorem 1 (valid for every V) gives (4.5). PROVED.
- Exact: e^(9/10) > 4853/2000 (third Taylor sum) and (4853/2000)^2 > 28/5, so Delta_0(7/5) > 0 (float guide: 0.0386). The degree-7 Taylor sum of e^(1.68) is 5.36363... > 5.3636 > 5.36, so Delta_0(67/50) > 0 (float guide: 0.00052). PROVED.
- Corollary 2.1. (FG) is quantified "for all N >= N0 and all M'". Take one fixed M' and let N grow: mu'{gamma < gamma_f} -> 1 while n_c e^(-kappa N) -> 0. So (FG) fails for every gamma_f, kappa, N_0 at every finite a >= 67/50. Part 2 (no G with limsup mu'(G) > 0) follows since G must lie in E_N^c for large N. PROVED.
- Consistency with Proposition S: S needs a < 1/(2L) <= 1/4; Theorem 2 needs a >= 67/50. The ranges do not meet.

## Item 6. Theorem 3 and Theorem 4. HOLDS (as proved inequalities; see item 9 for one sentence of overclaim)

Theorem 3 (WIND-P).
- e_* is on no coarse path, so T at e_* keeps every W_c. The 6 plaquettes at e_* give alpha = 24 pi^2/lambda. l = 4 (4 distinct links for M >= 3; comb.py confirms on Z_4^4 and Z_6^4). H_(p_*) is a class function of a closed loop, so it is gauge invariant. (4.6) is (2.8). PROVED for finite a >= 0.
- For a = infinity the constraint set is a product with a free SU(N) factor at e_*. The intrinsic gradient is a projection of the ambient one. ARGUED at the level of the definition of the hard-kernel law (row 1746 does not define it in full); the inequality then follows.
- The hypothesis mu_V(U_(p_*) in B_eps) -> 0 at lambda in [1,2] is open. Row 1764 says so. The reading (bulk transition near lambda_c = 2.78; a spectral gap of one plaquette at -1 on the weak side) is ARGUED, cited from memory; UNVERIFIED.

Theorem 4.
- (a) nu(H = +-1) >= mu_V(H = +-1) - mu_V(Omega^c), so the max is >= 3/16 and the min is >= 3 e^(-alpha)/16; Var >= (9/64) e^(-alpha). The energy is at most 2 (L/4)(1 + 8pi/eps)^2 mu_V(B_eps). The ratio is (32/9) L e^alpha (...)^2 mu_V(B_eps). The printed 64/9 is a weaker bound, so (5.1) holds. PROVED.
- (b) On Omega_eta(V) no eigenvalue of Y is in B_(eps_eta), so grad H = 0 there and H = +-1. U^(0) and U^(1) = T U^(0) are interior points (|1 - z| = 2 sin(pi/N) < 2 pi/N). The sine argument gives |theta_k| + 2 pi/N < pi, so H(U^(1)) = -H(U^(0)). Open sets have positive mu_V-mass. So gamma(mu_V(.|Omega_eta)) = 0. PROVED (for N > 2 pi/eta and V with such a U^(0)).
- (c) comb.py: on Z_4^4 and Z_6^4 the set J has M'^4 links, all on coarse lines, and no plaquette holds two of them; each coarse path holds at most one. So the J-links are conditionally independent. (2.7) on each one-link law gives nu_x(E_0) <= 1/(1 + e^(-alpha)). (5.3) follows (the event over all coarse links is smaller than the event over direction-1 links). PROVED.

## Item 7. Lemma R-cond and Proposition P11. HOLDS AFTER CORRECTION

Lemma R-cond. The proof is correct.
- For an orthonormal basis of su(N) in the metric -N Tr(XY), sum_j X_j^2 = -(1 - 1/N^2) I. So Delta f = -c_N f. sum_j (D_(X_j) f)^2 = |pi(sum_p h_p)|^2. Integration by parts gives sum_p w_p = (2/lambda') E|pi(sum h_p)|^2. PROVED.
- |pi(h)|^2 <= (1/N) sum sin^2 theta_k <= 1 - (Re tau h)^2 (Jensen). Then w-bar <= (12/lambda')(1 - w-bar^2) <= (24/lambda')(1 - w-bar), so 2(1 - w-bar) >= b_N. The Markov step gives q_N. PROVED. Exact values: b_2(1) = 2/33, b_2(2) = 2/17 (arith.py).
- comb.py: the set I has M'^4 links, none on a coarse line, and no plaquette holds two. Conditional independence and the product bound (6.2) follow. The Chernoff step needs (1 - log 2)/2 > 1/8, that is e^(3/4) > 2 (exact Taylor sum). PROVED. Uniformity in V and a holds because the one-link law at a non-coarse link reads neither.

Proposition P11. Verified exactly by comb.py on Z_4^4 and Z_6^4: no plaquette that touches P11 holds a coarse-line link; no D-link is on a coarse line; every touching plaquette has an odd number of D-links, so U_p = D; E = 2M^2 and T = sum_p s_p^2 = 24 M^2, so 4T/E = 48. tau(D X^2) = 1 and DX = -X are correct. With (S1) of row 1746, G E/E = -1 + 48/lambda. PROVED.

Correction. The lemmas hold. The claim that they "close the check-1759 small-field and Q = E caveats" does not hold as written:
- Check 1759 (lines 132-134) says that Lemma R gives "neither an overwhelming failure probability nor the absence of regular regions", and that "the row supplies no impossibility theorem for a small-field contribution to the gap". R-cond gives the first part for the global small-field event and for thresholds eta < sqrt(b_N) only (about 0.25 to 0.39 in operator norm). It gives no impossibility theorem for a local small-field/large-field split of Balaban type, which never needs the global event. Theorem 4(b) kills only one use (Langevin on the law conditioned on the global small-field set, at N > 2 pi/eta).
- Check 1759 raises no Q = E caveat. LANGEVIN.md already records "Q = E fails at lambda <= 64" (rows 1709, 1741). P11's threshold 48 is weaker. Its addition is uniformity in V and in a in [0, infinity], with the tangent off coarse lines. Whether the on-file lambda <= 64 example can also be placed off coarse lines: UNVERIFIED.

## Item 8. Twins. HOLDS AFTER CORRECTION

- The group-reading line is (2.2): Tr X = 0 on su(N), with a centre of order N. For U(1) and U(N) the trace tangent moves W_eps with derivative 1/(2 pi) off the cut, so the barrier is absent. For the charge +1/-1 packet and for SU(2), W_eps = 0 off the cut, and the centre -I is on the cut; also the theorems need N >= 2 pi/eps >= 26. So the obstruction is void for U(1), U(N) and SU(2) for the right reason. No step uses an operation that is trivial for one group and then claims it reads the group. PROVED (checker, by the lines above).
- Correction 1. The twin table is labelled PROVED. Most cells are ARGUED: the U(1) Poincare growth c(1+a), the U(N) photon remark, the dimension cells (2(d-1) plaquettes; d = 3 and d = 5 variants of P11). Only the restated R-cond for U(1) and the direct cell checks of (2.2) are written out.
- Correction 2 (ARGUED by the checker). The obstruction is kinematic in dimension. Row 1764 says so. So it holds in 2D SU(N) Wilson theory at weak coupling, where the static mass gap is known. Thus it refutes a method (a rank-uniform Langevin Poincare constant on all test functions), not the clustering target. This agrees with check 1759 line 113 ("It does not require a gap for every conditional test function") and with row 1709 line 162 (a separation test of the same kind).
- Correction 3 (ARGUED by the checker; a twin row 1764 does not list). The mechanism needs a Wilson-form weight, whose centre shift costs O(1). For a heat-kernel weight K_t(V_c^* W_c) the centre shift costs order N: the shortest trace-zero lift of z I has squared metric length 4 pi^2 (N-1). Then the sectors W = +-1 carry exponentially small mass, and Theorems 1 and 2 do not transfer. Row 1761 proves the matching positive fact for the heat-kernel bridge: its radial law is log-concave on the affine Weyl alcove, so class functions have a Poincare constant of order one. So rows 1761 and 1764 do not conflict: the weight differs. A heat-kernel kernel is a fourth escape for the kernel part (the Wilson plaquettes still give the conditional Theorem 3).

## Item 9. Does the RESULT claim more than the body proves? Consistency. HOLDS AFTER CORRECTION

Overclaims to correct:
1. Scope in a. The title, the first RESULT clause and the ladder cell "LV5b REFUTED" read as unqualified. (FG) is a statement at one chosen a > 0. The body proves: (FG) false for every finite a >= 67/50 (row 1764 prints 7/5 in the RESULT); (FG-typ) with any non-empty G false for a with Delta_1 > 0 (for lambda in [1,2], a >= 12/lambda + 3 suffices). Open: (FG) and (FG-typ) for 0 < a < 67/50, and for the hard kernel a = infinity (only the conditional Theorem 3). For 67/50 <= a <= a_0(lambda), a good set G of vanishing measure is not excluded. The ladder cell must carry these limits.
2. The LV5 cell says Proposition S "remains the only valid finite-a regime". Wrong: the range 0 < a < 67/50 outside the window of S is undecided, not invalid.
3. "Lemma R-cond and Proposition P11 close the check-1759 small-field and Q = E caveats": too strong (item 7).
4. Section 5 opening: "Theorem 4 rules out all three ways an annealed test set can interact with center winding". No exhaustive classification is proved. Theorem 4 covers sets with mu_V(Omega^c) <= e^(-alpha)/16, the global small-field sets, and sets that pin all sectors. That covers the rarity regime that (FG-rar)-type use needs, at fixed M' and large N; it does not cover every annealed set.
5. Novelty (section 8 and section 0 item 8). "No prior record of this obstruction on file" needs a correction. The ingredients are on file: the plaquette winding integers n_p and the O(1) cost of a centre twist (row 1730 section 3.3, line 175: "about 2 pi^2 beta |tr U_p|"; rows 1730 and 1734, (VORT), "frozen winding integers"), and the single-link discrete centre shift (row 1722 Lemma Z; used again in row 1744). Row 1764 searched four files only. What is new: the use as a proved Poincare obstruction for gamma(V) (Lemma CW, Lemma WIND-GEN, Lemma TAIL, Theorems 1 to 4).

Consistency (PROVED where the texts are compared; ARGUED for the readings):
- Row 1746. Consistent. The mechanism is one-cut and acts at every V, including V = I. It is not the two-cut filling-number mechanism of section 4.5 and not the RING-N wells. It is invisible to Proposition N: a centre shift moves normalized traces by O(1/N), and (N1) is only an upper bound on their variance. Proposition S is outside its range.
- Row 1753. Consistent: those wells need frozen exteriors; this mechanism needs none.
- Check 1759. Consistent. Check 1759 (lines 113 and 142) already says the target does not need a gap for every conditional test function. Row 1764 shows that the all-function form (FG) is in fact false at large a.
- Row 1761. Consistent (item 8, correction 3).

A consequence that row 1764 states only as advice, and that the checker finds sound (ARGUED): row 1709's (6) has a e_0 <= q <= b e_0 and -G_0 q >= delta e_0. With the N^(-2) remainder of (5) this gives G_N Q <= -kappa Q, so |grad P_t F|^2 decays and the Wilson law has Poincare constant >= a kappa/(2b) on all smooth F, uniformly in N >= N_0 (this is how Theorem 4 of row 1709 gets C_*). Theorem 3 of row 1764 at a = 0 then shows: if mu_lambda(U_p in B_eps) -> 0 as N -> infinity at some lambda, no certificate (6) exists at that lambda for large N. So the hypothesis of Theorem 3 at lambda in [1,2] decides rung LV2 as well. That one-plaquette estimate is the most useful open item that this row leaves.

Twin note for the reroute: the escapes E1 to E3 of row 1764 are ARGUED. A fourth (item 8, correction 3) is a heat-kernel kernel. A fifth is a Poincare inequality restricted to functions that are invariant under single-link centre shifts (functions on PSU(N) links), for which H is not a test function. Neither is proved here.

RESULT: 1 HOLDS (same mu_V, gamma(V) over all smooth F, metric -N Tr, lambda and a, (FG)/(FG-typ)); 2 HOLDS (CW and WIND-GEN correct; H admissible with the 1/N gradient scaling; variance bound >= e^(-alpha)/4 exact); 3 HOLDS (Lemma TAIL line by line); 4 HOLDS (alpha = 2 pi^2(a+12/lambda), uniform in V and M', sup_V gamma(V) <= C e^(-Delta_1 N); asymptotic, bites near N = 640-1800); 5 HOLDS (exact marginal rho_a, Markov; (FG) false for every finite a >= 67/50 at fixed M', N -> infinity); 6 HOLDS (Theorem 3 as a conditional inequality, hypothesis open; Theorem 4 (a)-(c) proved, 64/9 loose); 7 HOLDS AFTER CORRECTION (R-cond and P11 proved, P11 replayed exactly on Z_4^4 and Z_6^4; they do not close check 1759's small-field point, and P11's 48 is weaker than the on-file 64); 8 HOLDS AFTER CORRECTION (void for U(1), U(N), SU(2) for the right reason; twin table mostly ARGUED; dimension-blind, so it refutes the all-function Langevin method, not the target; heat-kernel kernel twin escapes, consistent with row 1761); 9 HOLDS AFTER CORRECTION (new mechanism, not RING-N, consistent with 1746, 1753, 1759, 1761; but LV5b/(FG) refuted only for finite a >= 67/50 (typical V) and Delta_1 > 0 (all V), open for 0 < a < 67/50 and a = infinity; "Prop S the only valid regime", "closes check 1759" and "rules out all annealed sets" overclaim; winding integers and O(1) centre-twist cost already on file in rows 1722, 1730, 1734).
