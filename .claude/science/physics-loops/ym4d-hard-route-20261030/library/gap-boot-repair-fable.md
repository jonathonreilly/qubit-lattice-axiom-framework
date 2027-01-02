# Row 2161, gap-boot-repair-fable: repair round for row 2156 (BOOT-T)

Author: Claude Fable 5.2 (repair author under FINISH rule 13 (g); row 2156 was written by Codex gpt-6.2-astra).
Sources read: FINISH.md rows 2141, 2156, 2157, 2158; `library/gap-bootstrap-astra62.md` (whole); `library/gap-mechanism-lit-luna.md` (rank 1 and the centre-flux section).
Nothing here is checked by a second reader. Labels: PROVED, CITED, ARGUED, GUESSED.

## Falsifier criteria (fixed before any computation)

F1. The separation-indexed family must exclude the periodic copies of row 2156. Criterion: an exact, strictly nonzero residual of one named template on the copy at separation kn.
F2. Normalisations: second moment of one coordinate on S^3 is 1/4, tenth is 21/512; one-face series z'/z = beta/4 - beta^3/96 + O(beta^5).
F3. Twist test (the candidate gapless feasible point). In the exactly solvable 2D SU(2) torus with 16 faces, exact rational power series through beta^21: the one-link plaquette Schwinger-Dyson residual must vanish identically in BOTH the periodic and the centre-twisted sector, and the plaquette means must differ, with first nonzero coefficient 2/4^16 at beta^15. If the twisted residual is nonzero, the claim "twisted sectors pass every local template" is refuted. If the difference is zero, the twist mixture gives no plateau.
F4. A certified gapless feasible point at beta = 1 kills the family (K3). "Certified" means every input is proved; an input that is only expected is reported as such and gives no certified kill.

## Falsifier run

`ym4d-boot-repair/twist2d.py` (exact rationals, one process, under a second; log `ym4d-boot-repair/twist2d.log`). All criteria passed:
M2 = 1/4, M10 = 21/512; one-face z'/z = beta/4 - beta^3/96 + beta^5/1536; the one-face collision identity holds to all kept orders with defect 1 - E[x^2] = 3/4 + O(beta); the 16-face 2D torus one-link equation -3u + beta(1 - E x_p^2) + beta(E x_{pq} - E x_p x_q) = 0 has zero residual through beta^21 in the periodic and in the twisted sector; u_per - u_tw = 2 beta^15/4^16 + higher.
Limit of this test: in 2D every representation sector solves the local equation separately, so the twisted-sector pass is automatic there. The run checks my normalisations (the Fierz sign, the rectangle coefficient d'/d) and the sign and order of the mean difference. It is a diagnostic, not a proof step. The 4D statements below have written proofs.

## Setting and the family tested

Notation as in row 2156: x = Tr/2, S = sum of x(U_p), weight e^{beta S}, left generators D_e^a, SD equation E[D f] = -beta E[f D S].
A **window** is a box of side at most b. A **two-window** R = W1 u W2 is a union of two windows. An **interior link** of R is a link whose six plaquettes lie in R. The family (F_b), indexed by the displacement d of W2 from W1 (every d on the torus, in particular every time separation t):

- (SD_d) E[Delta_e f] + beta E[grad_e f . grad_e S] = 0 for every polynomial f of the links of R and every interior link e. When the two windows are disjoint, the second window enters only as a spectator.
- (H_d) Haar and trace identities, and positivity of ordinary moment matrices, on R.
- (RP_d) reflected Gram matrices for a window and its mirror image across a time plane (site or link), at every distance from the plane; the same across x3 planes.
- (TM) transfer positivity in time: for bounded-order blocks, Hankel positivity of the sequences t -> E[F; H_t] with the circle kernel.
- (CONS) one set of variables: the value of E[G] depends only on G. Two templates that contain the same observable use the same number. In particular E[F H^{+1}_t] = E[F H_{t+1}] when H and its unit time translate both lie in W2.

Every Wilson Gibbs state on every even torus with periods at least 26 satisfies all of these (PROVED: SD is Haar integration by parts with the star of e inside R; RP and the transfer form are the standard Wilson facts, used in row 2156 and in the Sussman-Alpoge account with Claude and Codex as cited there). The templates are the loop-equation and reflected-Gram templates of Anderson-Kruczenski (arXiv:1612.08140) and Kazakov-Zheng (arXiv:2203.11360), taken at finite N with two insertions as in rows 2141 and 2156. I take all polynomial tests in a window; every conclusion below that a point is feasible holds a fortiori for any finite sub-list.

## Lemma A (what a two-window equation says). PROVED.

Let mu be a probability law on the links of R with density rho with respect to Haar. Then (SD_d) holds for all polynomial f and all interior e if and only if D_e^a(log rho - beta S_R) = 0 for all interior e and a, where S_R is the sum over plaquettes in R. Equivalently rho = e^{beta S_R} h, with h a function of the non-interior ("boundary") links only.

Proof. Integrate by parts: E[D f] + beta E[f D S] = -Int f (D rho - beta rho D S_R) dU. This vanishes for all polynomial f iff D rho = beta rho D S_R. (For a law without density the same statement holds for the distribution.) QED.

So (F_b) at displacement d says exactly: the two windows are filled with the Wilson measure given their boundaries, and the joint law h_d of the two boundaries is free. For a small cluster F deep in W1 this gives E[F; H] = Cov_{h_d}(gamma_1 F, gamma_2 H), with gamma_i the Wilson conditional expectation given the boundary of W_i. A bounded-size property of the box (influence of the boundary on the centre at most delta_b) then gives |E[F; H_t]| <= delta_b^2 ||F|| ||H|| / 4 at every t: a constant, not a rate.

## Lemma B (homogeneity; what links two separations). PROVED.

For disjoint windows, subtract the product of one-window values. The connected form C_d(F, H) = E[F H] - E[F] E[H] satisfies C_d(Delta_e f + beta grad_e f . grad_e S, H) = 0 and the same in the second slot, and C_d(1, H) = 0. These equations are linear and homogeneous in C_d and do not contain d. Hence, at fixed d, (SD_d) cannot bound C_d by C_{d'}: if C is admissible so is a C for any real a, and the form of any other disjoint displacement is admissible at d. The only relations of (F_b) that couple different separations are (CONS) and the positivity conditions (RP_d), (TM).

## Lemma C (the periodic copies are excluded). PROVED. Criterion F1 met.

Template T_t: p a spatial plaquette at time 0, e a link of p, spectator p_t, 2 <= t <= L/2:
-3 E[p p_t] + beta E[(grad_e p . grad_e S) p_t] = 0.
It holds in every Wilson state on a torus with time period L >= 26, because p_t does not contain e. On the copy of the n^4 Wilson field at t = kn one has p_t = p pointwise. The n^4 equation with test p^2/2 reads -3 E[p^2] + E|grad_e p|^2 + beta E[p grad_e p . grad_e S] = 0, and |grad_e p|^2 = 1 - p^2 (same computation as the one-face identity (1 - x^2) f' - 3 x f of row 2156; replayed exactly in `ym4d-boot-repair/twist2d.py`). So the residual of T_{kn} on the copy is
-(1 - E_n[p^2]) <= -(3/4) e^{-12 beta} < 0.
The bound: given all other links, the density of U_e relative to Haar is at least e^{-12 beta} (row 2156's argument), and the Haar mean of 1 - x^2 is 3/4. The copy also fails the bounded Hankel template c_{t-1} c_{t+1} >= c_t^2 (a positive combination of exponentials is log-convex; a log-convex sequence that returns to its value, c_n = c_0 > c_1, does not exist). Row 2156 noted the second failure; the first is the one that uses the large-torus loop equation.

## Attempt 1: templates at each separation without (CONS). KILLED, K3, certified at beta = 1 (and at every beta).

Family: (SD_d), (H_d), (RP_d) with each two-window pair carrying its own variables (the weakest reading of "a bounded template applied anew at every separation"; row 2156's three-lag system is of this kind beyond lag 2).
Feasible point on any even torus with periods >= 26 and time period L4 >= 2b + 8 (every admissible torus if b <= 9): put s0 = b + 2. For a pair of windows with time gap g >= s0, assign the genuine Wilson law of the same torus for the same pair moved to gap s0 or s0 + 1 (the one with the parity of g, so that mirror pairs go to mirror pairs). For smaller gaps assign the Wilson law.
Check. Each assigned object is a Wilson two-window law, so (SD), (H) hold by Lemma A and the reflected Grams are Wilson Grams. Lemma C's template is satisfied; the copies are still excluded. The plaquette connected value at every t >= s0 equals the Wilson value c_{s0} or c_{s0+1}. Both are strictly positive: c_s = Sum_{ij} lambda_i^{L-s} lambda_j^s |A_ij|^2 / Tr K^L with A the centred multiplier, and A is not zero (row 2156, proof of (1)). So the point has a plateau. The plateau is not exponentially small in L4: at fixed spatial torus, as L4 grows, c_{s0} tends to ||K^{s0/2}(1 - P_0) p Omega||^2 > 0 (K injective, top eigenvector simple, p not constant; all from row 2156). So no (C, m) uniform in L4 fits: gapless. No Wilson number is needed beyond positivity.
Where it fails as a witness for the honest family: (CONS). The window W2 holds H and H^{+1}. The frozen assignment gives E[F H^{+1}_t] = Wilson value at s0 + 1 inside one pair law and the Wilson value at s0 from the neighbouring pair. These agree only if C_{s0+1} = C_{s0}, which is false (strict decrease, row 2156 (1), D > 0).
Conclusion: without (CONS) the residual of row 2156 is dead. With (CONS) the variables are a state on two-cluster observables, and the question changes to the next two attempts.

## Attempt 2: the honest family (F_b) with (CONS). A second exact local solution: the spatially twisted sector.

Take a torus with L1, L2 >= max(26, 2b + 6), any even L3, L4 >= 26. Let sigma be the set of 12-plaquettes at one fixed 12-position (a1, a2), for all (x3, x4). Let mu_sigma be the law with the sign of beta reversed on sigma ('t Hooft's centre twist in the 12-plane; row 2141's centre-flux section).

**Lemma D. PROVED.** For a two-window R (stars included) choose (a1, a2) outside the 12-projection of R; this is possible because 2 (b + 2)^2 < L1 L2. Define omega_tau(G) = mu_sigma(G) for gauge-invariant G on R. Then:
(i) omega_tau(G) does not depend on the choice of (a1, a2). Two choices differ by a sign flip of the 2-links on a strip. On each window the flipped set is a closed Z2 1-cochain of a box, hence the coboundary of a site set, hence a gauge transformation by -1 on those sites; G is invariant.
(ii) omega_tau is a translation-invariant, consistent assignment (it satisfies (CONS)), and on each R it is the restriction of a genuine probability law.
(iii) (SD_d) and (H_d) hold exactly: every plaquette of every star in R carries the untwisted weight.
(iv) (RP_d) across time planes and x3 planes holds: sigma is invariant under those reflections and contains no plaquette that crosses such a plane, so the Osterwalder-Seiler factorisation applies to mu_sigma unchanged. (TM) holds: mu_sigma is Tr K_sigma^{L4} with K_sigma = M_sigma C M_sigma; only the positive multiplier M changes.
(v) Every convex combination Omega_w = w0 omega_0 + w1 omega_tau satisfies (i)-(iv). For neutral local F, H:
Omega_w(F; H_t) = w0 C^0_t(F, H) + w1 C^tau_t(F, H) + w0 w1 Delta_F Delta_H, Delta_F = omega_0(F) - omega_tau(F).
For F = H = p spatial both connected terms are nonnegative (thermal trace formula), so Omega_w(p; p_t) >= w0 w1 Delta_p^2 for every 0 < t < L4.

So every family made of the listed constraint types, with (CONS), has the feasible points Omega_w. The periodic copies needed the small torus; the twisted sector lives on the large torus itself and no template of side b sees it.

**Not proved for Omega_w:** reflection positivity across x1 and x2 planes. In the x1-transfer picture the twist is the centre operator P on the flux sectors, and the Gram of omega_tau is (even part - odd part)/Z_tau. For weights w1/w0 <= Z_tau/Z_0 the odd coefficient is nonnegative and positivity holds (ARGUED, standard identification, not written out). For other weights it is open.

**Consequences (necessary conditions for BOOT-T).**
(N1) If the family has no x1/x2-reflection template: w = (1/2, 1/2) is feasible. Forced decay with constants uniform in L4 requires |Delta_p(L1, L2, L3, L4)| <= 2 sqrt(C) e^{-m L4/4} for all L4. As L4 grows at fixed spatial torus, Delta_p tends to the difference of the plaquette means in the ground states of the two magnetic sectors. There is no reason for it to vanish. I did not prove that it is nonzero at a given beta in the band (GUESSED nonzero; in the 2D replay the difference is 2 beta^15/4^16 for 16 faces). If it is nonzero, this family has a gapless feasible point and is dead.
(N2) With x1/x2-reflection templates: weights w1/w0 = Z_tau/Z_0 are feasible (ARGUED above). Then w1 is about e^{-E_tau L4}, with E_tau the twisted-sector energy of the spatial torus L1 x L2 x L3. Forced decay at rate m requires m <= 2 E_tau(L1, L2, L3) for every admissible spatial torus, in particular for L1 = L2 = max(26, 2b + 6), L3 = 26, and for all larger cross-sections (given Delta_p nonzero there). A proof of BOOT-T by such a family therefore contains a proof that E_tau stays bounded below over all cross-sections, or else the family must contain a template that sees a whole 12-section of the torus (side at least the period). The expected behaviour in a confined phase is E_tau -> 0 as the cross-section grows; then no uniform rate exists for any twist-blind family.
What is provable now: Z_tau/Z_0 = E_0[exp(-2 beta Sum_sigma x_p)] >= exp(-2 beta u L3 L4) by Jensen, so E_tau <= 2 beta u L3. With L3 = 26 and beta = 1 this caps m only at 4 beta u L3 = 104 u (104 from u <= 1; about 26 if u is near 1/4). The cap is above any plausible gap. **No certified kill.** The sharp input is the twist free energy, which is exactly the Tomboulis-Yaffe quantity of row 2141, rank 3.

## Attempt 3: a signed propagation bound from bounded templates. FAILS at a named step.

Lemma A gives the contraction E[F; H] = Cov_{h_d}(gamma_1 F, gamma_2 H). To gain a factor per unit of separation one must apply the same step to gamma_1 F. That function lives on the whole boundary of W1 (b^3 links). It lies inside a window of side b + 2 but not in the deep interior of any window of side b. The Dobrushin-Shlosman constructive argument (recalled, not read for this row; not load-bearing) iterates with test functions whose support grows by b at each step, so after t/b steps it uses SD equations for functions supported on a set of diameter t. Those are not bounded templates. With bounded templates the failing step is:
sup over functions of a whole window boundary of |C_t| <= const x sup over small clusters of |C_{t-1}|.
Nothing in (F_b) gives it, and the joint boundary law h_t may carry its correlation in collective functions of the boundary. Also the single-link constant is too large in the band: the conditional density ratio for one link is e^{12 beta}, and row 2156's centred Ward cost is 11 beta/6 > 1.

One-dimensional control (ARGUED, by hand, generic simple spectrum, not replayed): for a finite positive Markov chain on a ring of length L, with windows = intervals, the pair family with (CONS) can be solved in the eigenbasis of the transfer matrix. The non-chain components of a solution at gap g are multiples a_j (lambda_i/lambda_j)^g; they grow with the gap, and they are the wrapped rings of row 2156. Only the closure of the ring, gap g identified with gap L - 2b - g, fixes a_j = lambda_j^L. So in the one case I could solve, the information that removes the copies is the antipodal closure, and it gives uniqueness of the state, not an inequality with a rate. In four dimensions Lemma D shows that uniqueness itself fails (the twisted sector).

## Attempt 4: bounded Hankel and log-convexity templates at every t. FAILS.

They exclude the copies (Lemma C) and hold for Wilson states, but c_t = c_0 (1 + t)^{-2}, and the measures of row 2156 with atoms q_j -> 1, satisfy them. They constrain shape, not rate. Combined with (SD) and (CONS) they do not exclude Omega_w (Lemma D (iv)).

## Status

- PROVED: Lemma A, Lemma B, Lemma C (copies excluded, explicit residual (3/4) e^{-12 beta}), the Attempt-1 kill, Lemma D (i)-(v).
- ARGUED: x1/x2 reflection positivity of the flux-even mixture; the 1D control; the reading of (N2).
- GUESSED: Delta_p nonzero in the band; E_tau -> 0 with the cross-section.
- CITED: Anderson-Kruczenski arXiv:1612.08140 and Kazakov-Zheng arXiv:2203.11360 for the template style; row 754 (loop equation), row 824 (moment interpolation), row 2156 (copies, transfer positivity, Haar checks), row 2141 (ranking; Tomboulis-Yaffe via Kanazawa arXiv:0808.3442); Sussman-Alpoge with Claude and Codex for the transfer form, as cited in row 2156.
- Not done: no SDP, no Lean; the only computation is the exact replay above. No cross-check by another model.
- Yardstick: no change. Strong endpoint 353/500, band lemma at 71/100, weak endpoint existential.

What would move it: (a) a proof that Delta_p is nonzero for the spatial twist on 26 x 26 x 26 x L4 at one beta in the band would turn (N1) into a certified K3 for every time-only local family; (b) an upper bound on E_tau far below the Jensen bound would do the same for families with all reflections; (c) a positive result needs a template that sees a full section of the torus, or the twist free-energy bound as a separate lemma. Each of (a)-(c) is the centre-flux problem, not a bootstrap closure.

RESULT: killed (K3), certified at beta = 1 (and every beta), for the residual family of row 2156 read without cross-separation consistency: an exact gapless feasible point passes every per-separation template and still excludes the periodic copies. For the family with consistency, BOOT-T is not proved and not refuted: the spatially twisted sector is an exact second solution of every bounded local template (PROVED), so any such proof must contain a twist free-energy bound; the gapless twist mixture is not certified (Delta_p nonzero and small E_tau are unproved). No beta certified for BOOT-T.
