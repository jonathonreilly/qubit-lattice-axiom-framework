# Check of gap-sk-dual-neon.md (row 1811, check of Neon row 1787)

Checker: Opus 5.5 (Claude), FINISH row 1811. Author: Gemini 4 Neon xhigh (row 1787).
Checked file: library/gap-sk-dual-neon.md at the branch head after pull (commit 70d6c3b9a).
Scripts: own exact-rational python3 -I code in a scratch directory outside the clone.

## Plan

1. Read the checked note in full. Read the context: ladders/SU2.md, row 1794 section 7, check 1800, row 1801 Lemma CBG, check 1806, row 1734, row 1708 Lemma 1, row 1741, Neon rows 1781/1783 and checks 1785/1786, crux card section 3.
2. Item 1: Theorem RP-KL, step by step.
3. Item 2: Theorem KL-WALL and the Gaussian benchmark numbers (recompute).
4. Item 3: soft-kernel edge window.
5. Item 4: U1-SW vs SU2-COMM, twin test.
6. Item 5: ORD-S, locate TW-ANISO, check the bound and the CB-S numbers (own code).
7. Item 6: ISO-SD, replay the LDL^T certificates with own code; check the derivation of each block.
8. Item 7: RESULT versus body.
9. RESULT line.

## Steps

### Step 1. Reading (done)

Read in full: the checked note (432 lines); ladders/SU2.md; crux card sections 1 to 3; row 1794 sections 5 to 9; check 1800 in full; row 1801 section 5.1 (Lemma RP, Lemma RP-L, Lemma CBG) and check 1806 lines 1 to 26; row 1734 section 3.4 (Theorem V2); row 1708 sections 2 and 3 (Lemma 1); check 1786 items 3 and 5 (SMALL-ALPHA, L4-TREE).

Where TW-ANISO comes from. No cited source states it. Row 1734 Theorem V2, check 1800 ("TW1-TW3") and row 1801 Lemma CBG all treat the homogeneous Wilson law at one coupling. Check 1806 says so: "All folds take expectation in the same positive, homogeneous Wilson law." TW-ANISO is the same board (site cuts in directions 1, 2; link cuts in 3, ..., d; one 12-plaquette per cell) applied to a law with orientation-dependent couplings. Section 5 below checks that extension.

Scripts: a new directory under the system scratch area (not in the clone). All runs are `python3 -I` with `fractions.Fraction` and integer square roots only.

### Step 2. Item 1: Theorem RP-KL (note lines 82-130)

Setup (2.1)-(2.3). CITED (row 1741 Lemma H, row 1754, row 1783 (5.3); check 1786 item 3 accepts (5.3)). I re-derived the Hessian. With V = exp(t phi T), c(V* W) = cos(t phi) u_c + sin(t phi) xi_c, so H = s <u_c> delta - s^2 Cov(xi, xi). This matches. The J_1 conjugation gives E xi_c = 0. HOLDS.

(1) Direction-1 RP. HOLDS. PROVED. The cut planes are fine SITE planes at x_1 = 4k + 2. The reflection x_1 -> 8k + 4 - x_1 maps 4Z to 4Z, and the opposite plane 4k + 2 + 2M' is again a mid-block plane because M' is even. Given the links in the cut plane, the only coupling across it is exp(s <Theta(A_+), A_+>) for the direction-1 coarse paths. Its power series has nonnegative coefficients and terms f(A_+) f(Theta A_+). So the half-block kernel factorises and T_1 = K* K >= 0. I checked the pair identity (xy)^z (x - y)(x^(M'-2z-1) - y^(M'-2z-1)) >= 0 by expansion. Monotonicity and C >= 0 follow. Infinite volume: C(0) <= S_0 <= 1/s by (3.1), so the C(z_1) are bounded uniformly in M' and subsequential limits exist. Each pair (a, b) gives a rank-one PSD Hankel term lambda_b^M' (lambda_a/lambda_b)^(a+b), so the Hankel and shifted Hankel matrices are PSD; boundedness puts the measure on [0, 1]. This is a second route to the note's Hausdorff step. PROVED.

(2) Diamagnetic sum rule. HOLDS. PROVED. I re-derived D(0) = -(1/|Lambda'|) d^2/dt^2 log Z(t). The character expansion of the crossing factor at x_2 = 4k + 2 gives D^(j)_nm(A_+) conj(D^(j)_nm(Theta A_+)) e^(-2imt), because A_- = (Theta A_+)^-1 as a function. So T_2(t) = K* U(t) K with U(t) diagonal and unitary. Z(t) is real and positive, and Z(t) = Tr((U B)^M') <= sum s_k(UB)^M' = Tr(B^M') = Z(0) (Lidskii and Weyl; standard, CITED; the note marks the theorem number UNVERIFIED, which is honest). The maximum at t = 0 gives D(0) >= 0. Fatou gives rho({1}) = 0. PROVED.

(3) Kallen-Lehmann formula. HOLDS AFTER CORRECTION. I re-derived the geometric series: 1 - 2r cos q + r^2 = (1 - r)^2 + r w(q), and the difference is r(1 + r) w / ((1 - r)((1 - r)^2 + r w)). Correct. Correction: the note does not prove that the finite-volume Y_out(q) converges to the formula (3.2). Mass of rho near r = 1 can escape in the limit (a constant mode C = c/M' adds c to S_0 and tends to 0 pointwise; the note uses exactly this in Theorem 2 (3)). Fatou gives only that the formula is at most the lim inf. So (3.2) is the DEFINITION of the infinite-volume Y_out, or a lower bound on lim inf of the finite-volume values. Read so, it is PROVED.

(4) One-link SD bound. HOLDS. PROVED. e_1 lies on one coarse path only, so |F| <= s + 2(d - 1) beta. Given the rest, U_e1 is von Mises-Fisher, E[U | rest] = m(r) F/r, so E[c(W_c) | rest] <= m(r). On S^3 the angle density is sin^2 theta e^(r cos theta); integration by parts gives 3m = r(1 - E cos^2) < r(1 - m^2). I re-derived r m_*^2 + 3 m_* - r = 9r/(2r + 3)^2. The positivity of sum cos(q z_1) C(z_1) as a mean square is right. (3.4) follows. Own interval replay (bounds.py) of the widths at q = pi/4: see Step 8.

U(1) twin. HOLDS. The uniform shift by t/4 on all fine direction-2 links leaves every plaquette fixed and shifts every W_(z,2) by t, so Z(t) is constant and D_U(1)(0) = 0. On S^1: m = r(1 - E cos^2) < r(1 - m^2), and r m_*^2 + m_* - r = r/(2r + 1)^2 >= 0 at m_* = 2r/(2r + 1). 5D: HOLDS (only R_max changes).

Scope. The enclosure (3.4) is the one THIS row reaches. Its width s u_bar/(4 w(q)) says nothing yet about other duals. That is Theorem 2's job.

Verdict item 1: HOLDS AFTER CORRECTION (the infinite-volume Y_out is defined by (3.2), not shown to be the limit of finite-volume values).

### Step 3. Item 2: Theorem KL-WALL (note lines 134-196)

Quantifiers. The theorem is about an abstract feasible set M_R: positive measures on [0, 1) with the moments C_0, ..., C_R fixed and the sum-rule cap S_bar. "Every finite-range RP plus sum-rule dual" means "every dual whose only data are these moments, the sum rule and the Kallen-Lehmann positivity". With that reading the statement is right. A dual with other data (for example an identity or a variational bound that controls sum_z z^2 C(z), which is 8 Y_out(0+)/s^2) is not in this class.

(1)-(2). HOLDS AFTER CORRECTION. PROVED after repair. The spike nu_eta = (c eta/2) delta_(1-eta) has moments O(eta), sum-rule weight c(1 - eta/2), and Y_out(q) contribution (s^2 c/8)(1 - eta)(2 - eta)/(eta^2 + (1 - eta) w(q)). I re-derived all three. Gap: the note takes the compensating measure rho_tilde "supported on [0, 1/2] with TV distance O(eta) from rho_0". These two demands conflict when rho_0 has mass on (1/2, 1), and C need not be interior to the moment cone of [0, 1/2]. Repair (mine): put rho_eta = (1 - eps) rho_0 + eps sigma' + nu_eta with eps = K eta, K large. sigma' represents C - m(nu_eta)/eps, which is interior for K large. An interior point of the cone of [0, 1) lies inside a simplex of interior points with finitely supported representing measures, so sigma' can be chosen with support in [0, r_max], r_max < 1, and bounded sum-rule weight. The extra weight is O(eta); take c = Delta S(R) - 2 delta to keep the cap. Then (4.1) and the divergence at q -> 0+ follow as in the note.

(3) Finite torus. HOLDS AFTER CORRECTION. The constant mode arithmetic is right: sum over z_1 of (1 - cos(q_1 z_1)) c/M' = c, and w(q_1) = 4 sin^2(pi/M'). The "small interior adjustment" to keep C(0), ..., C(R) is not written; the repair of (1)-(2) on the torus spectrum does it. ARGUED as written.

(4) Spectral-gap floor (4.2). ARGUED, not PROVED. The spike at r_* has mass c(1 - r_*)/(1 + r_*), which is not small unless r_* is near 1. The note's moment matching ("subtracting O(1 - r_*) ... or directly bounding the upper envelope") is a sketch. The arithmetic of the contribution, (s^2 c/4) r_*/(1 - r_*)^2, is right. Also S_min must then be taken over [0, r_*], not [0, 1).

(5) Gaussian benchmark. HOLDS. The identity s^2 Delta S(0) = (1/2 pi) integral of D_Gauss holds because S_min(0) = C_0 (all mass at r = 0). With L4-TREE (CITED, check 1786 item 5 HOLDS) D_Gauss >= 4w/(1 + A w). I re-derived the Poisson integral: (4/A)(1 - 1/sqrt(1 + 4A)) = 16/(u(u + 1)), u = sqrt(1 + 4A). The four hand fractions 64/171, 125/252, 240/391, 15/22 and the five-digit bounds replay exactly (Step 8). These are widths of the R = 0 information class in a Gaussian model. They are not widths of an SU(2) dual.

Conclusion "an exterior-integrated spectral gap is a prerequisite". FAILS as stated; true in a weaker form. What is PROVED: inside the moment-plus-sum-rule class, extra information that controls the mass of rho near r = 1 is needed. A spectral gap supplies it: on [0, r_*], r(1 + r)/(1 - r)^3 <= ((1 + r)/(1 - r)) r_*/(1 - r_*)^2, so Y_out(0+) <= (s^2/4) S_bar r_*/(1 - r_*)^2. It is not shown to be the only route. Two other routes are on file in kind: a direct bound on the second moment sum z^2 C(z) = 8 Y_out(0+)/s^2, and a variational upper bound on D(q) (Theorem 3 (1) is one for U(1); it needs no gap). Also SMALL-ALPHA (row 1783) bounds Y_out for s < 1/2 by a coarse-site contraction, with no gap of mu_(V=I) at order-one beta as input. So "prerequisite" is ARGUED.

Item 4.1 (2) "local plaquette width wall, PROVED via Theorem 5". FAILS as labelled. Dual certificates give valid bounds; they show the relaxation's width is AT MOST 0.6687. A lower bound on the relaxation's width needs primal feasible points. None are given (the 0.619 and 0.706 values are float GUIDE). As a wall it is GUESSED.

Verdict item 2: HOLDS AFTER CORRECTION for (1), (2), (3), (5) and the benchmark numbers; (4) ARGUED; the "prerequisite" conclusion FAILS as a PROVED claim (ARGUED in the weak form above).

### Step 4. Item 3: the soft-kernel edge window (note lines 184-196)

Input. SMALL-ALPHA (row 1783), CITED; check 1786 item 3 HOLDS AFTER CORRECTION (cite Corollary V1 of gap-vmf-lip.md). The bound s^3/(12(1 - 2s)^2) for s < 1/2 holds for every gauge-invariant fine action.

Arithmetic. HOLDS (own exact replay, Step 8): at s = 19/50 the bound is exactly 6859/86400 < 13/32; 5D at s = 1/3 gives exactly 1/9. At alpha = 19/100, y = 1 gives s = 19/25 > 1/2. Correction: the window is not "the single endpoint y = 1/2". At alpha = 19/100 the decrement is certified on an interval y in [1/2, y_1) with y_1 near 0.576 (Step 8). This does not change the verdict.

Why it is void. HOLDS, as a reading (ARGUED, with PROVED parts). (a) Action-blind: PROVED by the form of SMALL-ALPHA; a bound that holds for every action reads the kernel softness, not the Wilson law. (b) Fails at y = 1: PROVED (s leaves the domain). O1-STEP fixes one alpha_0 for all y in [1/2, 2], so a window near y = 1/2 cannot carry it. (c) 5D sign test: PROVED arithmetic; the same mechanism certifies a decrement in 5D, where the tree value grows (4y, check 1786 item 5), so by crux card (Q3) it does not read the dimension. (d) U(1) twin at alpha = 1/16, s = 1/8: UNVERIFIED. The note states the conclusion only; check 1786 item 3 left the U(1) route of SMALL-ALPHA UNVERIFIED. (a) to (c) suffice for "void".

Verdict item 3: HOLDS AFTER CORRECTION (window is an interval near y = 1/2, not one point; the U(1) twin line is UNVERIFIED and not needed).

### Step 5. Item 4: Theorem U1-SW vs SU2-COMM (note lines 200-229)

(1) U1-SW. HOLDS. PROVED. I re-derived it. The shift is Haar-preserving and W_(z,2)(Psi_t theta) = W + t cos(q z_1), so Phi'_W(V(t)) - Phi'_W(I) = log E_(V=I) exp(Phi_W(Psi_t) - Phi_W). Jensen gives the lower bound by the mean; E sin theta_p = 0 by charge conjugation, so the first-order term drops (the note's AM-GM with plus and minus t does the same). (2, nu) plaquettes cancel because both direction-2 links share x_1. The (1, 2) differences: psi(x+1) - psi(x) = -(1/2) sin(q/8) sin(q x/4 + q/8). The sums over z_1 equal M'/2 because 2q is not in 2 pi Z. Then 64 sin^2(q/8) cos^2(q/8) cos^2(q/4) = w(q). Result (5.1) with the factor 4^(d-4). Correct.

(2) SU2-COMM. The identity (5.2) HOLDS. PROVED. Telescoping: U'_k = g_k^-1 e^(t psi T) g_(k+1), so the product of the four is e^(4 t psi T) W. The map is triangular, so Haar is kept. Second derivative: -d^2/dt^2 c(e^(a T_1) A e^(-a T_2) B) = 2 psi^2 (c(U_p) + c(T_1 A T_2 B)); I re-derived it. The vertex y = (x_1, 4 z_2, x_perp) is not in 4Z^d. It can be an INTERIOR vertex of a direction-1 coarse path (for example y = (1, 0, 0, 0)); the gauge move keeps that path's holonomy, so the note's reason "y is never an endpoint" is the right one. Both cases (k = 0 and k = 1, 2, 3) of the action of h_y check, and the Haar mean of h^-1 T h is 0.

The blow-up claim. ARGUED, not PROVED. It needs E_(V=I) c(U_p) >= c_0 > 0 for the transverse plaquettes, uniformly. The note's reason, "by Link-RP across x_2 or x_nu on S_(V=I)", does not apply: a link reflection x -> 2j + 1 - x never maps 4Z to 4Z, so the kernel term breaks every link-plane symmetry of mu_(V=I). Site planes give no sign for one plaquette. So E c(U_p) > 0 is UNVERIFIED (likely true). Also the blow-up is of THIS move's upper bound, not of Y_out. The true SU(2) Y_out(q) may be finite; no other SU(2) move is excluded.

Twin test (crux card section 3). The SU(2) failure comes from T_1 = g(x)^-1 T g(x) and T_2 = g(x + e_nu)^-1 T g(x + e_nu): the adjoint action of the parallel transport on the shift generator. For U(1) the adjoint action is trivial, so T_1 = T_2 and the cross-term cancels exactly. This is the operation the card names ("the adjoint action"). The separation is between two proof moves, made by an operation that is trivial for U(1). It is not a signed estimate about the SU(2) law, and it reads no dimension (the 5D line is the same with 255/256). So it is a real difference between the methods, and it does not pass the card's test as a group-reading step.

Verdict item 4: U1-SW HOLDS; identity (5.2) HOLDS; the Omega(beta/w(q)) blow-up of the move's bound is ARGUED (E c(U_p) > 0 under mu_(V=I) UNVERIFIED; the cited Link-RP does not apply); "explains the sharp group contrast" FAILS the twin test as a law-level separation: it is a method separation driven by the adjoint action.

### Step 6. Item 5: Theorem ORD-S (note lines 233-300)

Lemma 6.1 (RP-SPIN1). HOLDS. PROVED. The half-link split across the two link cuts in direction 1 keeps Haar. For p in P_12 at the cut, c(U_p) = <A_+, A_->, with A_+ = (g_a^+)^-1 U_(+,2) g_b^+ and A_- = Theta(A_+) (the reflection keeps direction 2, so U_(+,2) -> U_(-,2)). The crossing couplings are b >= 0 (P_12) and beta_(1 rho) >= 0, so the expansion has nonnegative coefficients. The identity sum Q_mn(x) Q_mn(y) = 4 (x.y)^2 - 1 checks (it is chi_1 = 4c^2 - 1). Needs only N_1 even.

Lemma 6.2 (TW-ANISO). HOLDS, with a correction to its citation. Found: no cited source (CA-II 8.7 as read by check 1800; row 1734 Theorem V2; check 1800 "TW1-TW3"; row 1801 Lemma CBG, check 1806) states the anisotropic form; all treat one coupling beta. I checked the extension. (i) The staggered flip at odd x_1 flips exactly P_12 (each 12-plaquette has its two 2-links at x_1 and x_1 + 1; a (2, nu) plaquette has both at one x_1); so the full product has mean Z_(-b)/Z_b = 1. PROVED. (ii) Board M_12: site cuts in directions 1, 2, link cuts in 3, ..., d; one 12-plaquette per cell. Site RP (row 1734 3.4 (i), row 1801 Lemma RP): conditioning on the plane links; the proof uses only that the couplings are mirror symmetric, so it holds for any real couplings that depend on orientation only. Link RP (row 1801 Lemma RP-L): the crossing kernel exp(sum_e beta_e <W_e, V_e>) is positive definite when every crossing coupling is >= 0. Crossing plaquettes of a cut in direction sigma >= 3 lie in planes (sigma, mu); P_12 never crosses. So b can have any sign, as the note says. (iii) The run-length step of CBG uses only these Cauchy-Schwarz inequalities in one law. So the dissemination E[e^(-2bc)] <= (E prod)^(1/|Lambda|) = 1 holds. PROVED here as an extension of the CITED board. Side two: CBG is proved for even sides >= 4 (check 1806); side two rests on check 1800 ("distinct labelled parallel bonds"). CITED.

Lemma 6.3 (EXP-QUAD). HOLDS. PROVED. h(0) = h'(0) = h(1) = 0, h'' decreasing, h''(0) = 2(1 - t + t^2/2 - e^(-t)) > 0. Convex on [-1, 0]; h' concave with h'(0) = 0 on [0, 1]. I also checked h(-1) = 2 sinh t - 2t >= 0.

Theorem 4. HOLDS. PROVED given the CITED board. 1 >= E e^(-2bc) >= 1 - 2b mu + A E c^2 >= 1 - 2b mu + A/4, A = 2b - 1 + e^(-2b) > 0. So mu_12 >= A/(8b). The other couplings are arbitrary and >= 0, and every link is integrated. f is increasing; f(b) - 1/8 changes sign between b = 79/100 and 4/5 (Step 8), so "f > 1/8 for b >= 4/5" holds. The table values hold (Step 8). Sharpness (4): HOLDS; I re-derived E chi_j under mu_* = (3/4) delta_0 + (1/4) delta_1: (2j + 1)/4, (2j + 4)/4, (2j - 2)/4 for half-integer, even, odd j. U(1) twin: HOLDS (E cos 2 theta >= 0 gives 1/2; ceiling witnessed by (1/2)(delta_0 + delta_1)). 5D: HOLDS (dimension-blind).

CB-S consequences (6.6). HOLDS given CB-S. CB-S: row 1794 Proposition CB-S, check 1800 HOLDS on the cube and AFTER CORRECTION on rectangular tori (use the sum of the five I_j); the note uses that sum. I_j(beta - 1) = integral over [1, beta] of mu_j >= integral of f. I re-derived 8f - 1 = 1 - (1 - e^(-2b))/b and the exponent (beta - 1) - log beta + integral of e^(-2b)/b. My own interval code (Step 8) puts the exact right-hand side of (6.6) in [0.70308, 0.70352], [0.18946, 0.18984], [0.006930, 0.006963] at beta = 2, 4, 8. So P(C_x = 1) <= 0.7044, 0.1906, 0.00703 hold, and the note's 40-step Riemann bounds also replay (0.704395, 0.190579, 0.007022). Scope: as check 1800 says, this makes C_x = 1 subunit and does not pay S1's absolute budget; the note states this (line 300).

Correction. The summary's "unconditionally" (line 44) is too strong: Theorem 4 and CB-S are PROVED given the CITED chessboard estimate (CBG / CA-II 8.7), and TW-ANISO is an extension that this check, not a source, supplies.

Verdict item 5: HOLDS AFTER CORRECTION (TW-ANISO is not in the cited sources; it holds as an extension checked here; side two CITED; "unconditionally" means "given the cited chessboard").

### Step 7. Item 6: Theorem ISO-SD (note lines 304-403)

The two SD equations. HOLDS. PROVED, by two routes. Route 1: row 1708 Lemma 1 at N = 2, beta = 4 beta_1708. s = (p_1): n_e = t_e = 1, t^2/N^2 = 1/4, the last term is zero (traces real), and c(U_p^-1 U_p1) - c(U_p U_p1) = 2 v_p . v_1; this gives 3u = beta(1 - q2 + vp + K vc). s = (p_1, p_1): n_e = t_e = 2, t^2/N^2 = 1, two ordered merges to tr(U_p1^2) = 2c_1^2 - 1 with factor 1/4, insertion terms 2 beta_1708 sum_p E[c_1 v_1 . v_p]; this gives 4 q2 - 1 = beta(u - q3 + wp + K wc). Route 2 (independent, one-link Laplacian on S^3): for f = <U, S_1-bar>, Delta f = -3f and grad f . grad <F, U> = sum_p beta (v_1 . v_p) give SD1; for f^2, Delta f^2 = -6 c_1^2 + 2(1 - c_1^2) gives SD2. Both routes agree with (7.1).

The eight blocks. HOLDS. PROVED for the isotropic even cube (they use the hypercubic symmetry to identify, for example, E v_2 . v_s = K v_c, the opposite-pair mean in plane 1 nu with q12, and E c_k c_k' with q13). (1) ImGram4: Gram of v_1, v_2, v_s, c_1 v_1; entry (3,3) = K(1 - q2) + K vp + K(K - 2) vc checks (one opposite partner, K - 2 perpendicular ones). (2) ImRP2_3 and (5) ScalRP2_3: site RP across x_2 in {0, N/2}; r_2 maps p_1 to p_2 as loops based at 0 and fixes p_3, ..., p_(2d-2); every entry checks, including (3,3) of block 5 = (q2 + q12 + (K - 2) q13)/K. (3), (4): Gram and Hamburger. (6) spin32: chi_(3/2) = 8c^3 - 4c, link RP across x_1 = 1/2. (7) chair_ge0: c(U_p1 U_p3^-1) = c_1 c_3 + v_1 . v_3 = c(S_1^-1 S_3); the six-link loop crosses x_1 = 1/2 on two direction-1 links and is mirror symmetric (I traced it); so its mean is <A_+, Theta A_+> >= 0. (8) mono_R: f(a + b + 1) is a reflection Gram for the cut x_2 = 1/2, so the shifted Hankel matrix is PSD; f(2^j + 1)^2 <= f(1) f(2^(j+1) + 1) with all odd-index values >= 0; this gives R <= u^(1 - 2^-k) for N >= 2^k + 2, then Young. (7.2) holds.

The certificate logic. HOLDS. S(x) >= 0 (infinite volume) or S(x) >= c_mono 2^-k (u - 1) (finite cube), with |x_v| <= 1, gives exactly the four displayed bound formulas; I re-derived the two finite-cube cases.

Replay (own code iso_sd.py, written from the note's text, not from any author script). For all five certificates: every Z_b is symmetric and positive definite by exact LDL^T AND by Sylvester's leading minors (Leibniz determinants, a second method); the linear form S built from lambda_1 SD1 + lambda_2 SD2 + sum Tr(Z_b B_b) equals the printed 10000 S entry by entry; res equals the printed value; the bounds are exactly 719/5003, 8123/9999, 1678/10001, 1684/10001, 809/6000, and on finite cubes 20365/157453, 136665/166681, 23787/156955, 11605/78141 (N >= 18), 11111/94167 (N >= 18) and 24055/190167 (N >= 34). All 4D finite-cube lower bounds and the 5D N >= 34 bound exceed 1/8. Smallest pivot 2.33 x 10^-5.

Scope. ISO-SD is for the isotropic law only. It does not give (ORD-S) (the note says so, 7.3 (2)). As the note's own table shows, it is group-blind in kind (a U(1) version exists). The interval [0.1437, 0.8124] at beta = 2 is what these certificates reach; it is not a lower bound on the relaxation's width (Step 3).

Verdict item 6: HOLDS. The 8 blocks follow from reflection positivity, Gram positivity and isotropy; the two SD equations are right; every certificate replays verbatim; all stated bounds, infinite-volume and finite-cube, follow.

### Step 8. Exact arithmetic record

Two scripts in a fresh scratch directory outside the clone (row1811-check/iso_sd.py, bounds.py; logs iso_sd.log, bounds.log). Each run: `python3 -I <script>`. Standard library only (fractions.Fraction, math.isqrt). e^x by Taylor partial sums with a geometric tail bound, rounded outward to multiples of 2^-160; log 2 by 2 artanh(1/3) with tail bound; square roots by isqrt brackets; the integral of e^(-2b)/b on [1, beta] by left and right Riemann sums (200 steps, outward rounding to 2^-120), and again by the note's 40 right-endpoint steps. Run time under one second each. No Lean run.

| Quantity | Replay |
|---|---|
| ISO-SD, 5 certificates | all Z_b PD (LDL^T and Sylvester); S equals printed; bounds equal printed exactly (Step 7) |
| f(b) at 4/5, 1, 2, 4, 8 | 0.1252963, 0.1419169, 0.1886447, 0.2187605, 0.2343750 (all above the note's values); U(1) 2f(2/5) = 0.155831 |
| f(b) = 1/8 crossing | between 79/100 and 4/5 |
| (6.6) exact right side | beta = 2: [0.70308, 0.70352]; 4: [0.18946, 0.18984]; 8: [0.006930, 0.006963]; 40-step bounds 0.704395, 0.190579, 0.007022; hand beta e^(1 - beta) <= 0.73576, 0.19915, 0.00730 |
| Theorem 1 widths at q = pi/4 | 0.38263, 0.80700, 1.62030 |
| Gaussian benchmark | s^2 Delta S(0) > 0.901832, 1.215595, 1.477592, 1.658761; width_0(pi/4) > 0.384881, 0.518788, 0.630602, 0.707921; hand fractions 64/171, 125/252, 240/391, 15/22 reproduced exactly |
| Soft kernel | 6859/86400 exactly; 5D 1/9 exactly; window at alpha = 19/100 is y in [1/2, y_1), 289/500 <= y_1 < 579/1000 |

### Step 9. Item 7: does the RESULT claim more than the body proves?

Yes, in five places.
1. "proving an exterior-integrated spectral gap (G-k) is a prerequisite for (S-k)" (RESULT (2); also ladder rows S2k and S2 "any viable S2 proof must control (G-k) first"). The body proves that moments to range R plus the sum rule cannot bound Y_out(0+). It does not prove that a gap is necessary; a second-moment bound or a variational upper bound on D(q) would also do (Step 3). ARGUED.
2. "even with a spectral gap r_* < 1 have width(0+) >= ..." is listed as PROVED. The body's part (4) is a sketch. ARGUED.
3. "KILLED EARLY ... every finite-range RP + sum-rule dual". True only for the class whose data are C(0), ..., C(R), the sum rule and Kallen-Lehmann positivity. The restriction "s >= 1" has no role in the theorems (they hold for every s > 0).
4. "(3) ... creating an O(beta/w(q)) bulk Proca blow-up". The body shows a blow-up of one variational move's upper bound, given E c(U_p) > 0 under mu_(V=I), which is not proved (the cited Link-RP does not apply). It says nothing about Y_out itself for SU(2). The separation is driven by the adjoint action (twin test).
5. "(4) PROVED (... citing mixed-board chessboard TW-ANISO from CA-II s8.7 / row 1734 / check 1800)". The sources state the homogeneous form only. The anisotropic form holds (Step 6), but by an extension, not by citation. The summary's "unconditionally" means "given the cited chessboard".
Also outside the RESULT: section 4.1 (2) labels the local-plaquette width 0.6687 a PROVED wall; certificates give an upper bound on that width only.

The RESULT's (1), (4) main formula and CB-S numbers, and (5) are what the body proves.

RESULT: (1) RP-KL HOLDS AFTER CORRECTION (RP, Kallen-Lehmann, sum rule D(0) >= 0, one-link bound u_bar and the enclosure -y <= Y_out - y <= s u_bar/(4w) all PROVED; the infinite-volume Y_out is defined by (3.2), its convergence from finite volume is not shown); (2) KL-WALL HOLDS AFTER CORRECTION for sup Y_out(0+) = infinity and the width bounds (moment-matching step repaired), Gaussian benchmark 64/171 and 15/22 HOLD (exact replay), the gap floor (4.2) is ARGUED, and "an exterior-integrated spectral gap is a prerequisite" FAILS as PROVED (ARGUED: shown only that moments plus the sum rule are insufficient); (3) soft-kernel window void HOLDS AFTER CORRECTION (6859/86400 and 1/9 exact; the window is an interval y in [1/2, about 0.578), not one point; U(1) twin line UNVERIFIED, not needed); (4) U1-SW HOLDS and the SU2 identity (5.2) with exact cross-term cancellation HOLDS, but the Omega(beta/w) blow-up is of one move's bound and ARGUED (E c(U_p) > 0 under mu_(V=I) UNVERIFIED, cited Link-RP does not apply), and as a group separation it FAILS the twin test: it is driven by the adjoint action, trivial for U(1), and is a method difference, not a law estimate; (5) ORD-S HOLDS AFTER CORRECTION: mu_12(b, beta) >= (2b - 1 + e^(-2b))/(8b) PROVED for arbitrary other couplings >= 0 with all links integrated, given the cited chessboard, but TW-ANISO is in none of the cited sources (CA-II 8.7, row 1734 V2, check 1800, row 1801 CBG are homogeneous) and holds as an extension checked here (site RP needs only mirror-symmetric couplings, link cuts in directions 3..d never cross P_12); CB-S bounds 0.7044, 0.1906, 0.00703 HOLD (own intervals [0.70308, 0.70352], [0.18946, 0.18984], [0.006930, 0.006963]); "unconditionally" means given the cited chessboard; side two CITED; (6) ISO-SD HOLDS: both N = 2 SD equations re-derived two ways, all 8 blocks follow from RP, Gram positivity and isotropy, all five certificates replay verbatim (PD by LDL^T and by Sylvester, S matches), and 719/5003, 8123/9999, 1678/10001, 1684/10001, 809/6000 and the finite-cube bounds (N >= 18; 5D N >= 34) follow exactly; (7) the RESULT OVERCLAIMS in five places: (G-k) "prerequisite" and the gap floor stated as PROVED, the kill class broader than the information class proved, the Proca blow-up stated without "of this move" and with an unproved positivity input, and TW-ANISO attributed to sources that state only the homogeneous form; section 4.1 (2)'s local-plaquette "wall" is an upper bound on a width, not a wall.
