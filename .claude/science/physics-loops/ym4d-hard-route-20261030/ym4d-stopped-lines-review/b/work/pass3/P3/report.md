# P3: test of the statements in review.md that rest on the reviewer's own argument

Started 23 December 2026. One section per statement, in the order in which they were checked.
Verdicts: RIGHT, RIGHT BUT BADLY WORDED, NOT SHOWN, WRONG. Line numbers are those of `review.md` (938 lines, 206,958 bytes) unless a file is named.

## S1. L96, second use of (FU-B). RIGHT (small wording point). Sure: 95%

- Statement: at fixed beta, (FU-B) on large cubes plus (10) of row 2264 keeps the twist cost below pi^2 beta P/2, which is condition (6) of row 1175 and picks the flux branch once the neutral bound is known. Same bound holds for U(1).
- Derivation: (10) (`cmtei-su2fluxorder-astra62.md`): -log R_s <= beta b A_perp (1 - cos(pi/b)) <= pi^2 beta A_perp/(2b). On the cube b = P, A_perp = P^2, so the bound is pi^2 beta P/2 at every slab height. (FU-B) gives R_t >= R_s. Then log(2+P)/P^2 times the cost is at most const * log(P)/P -> 0, which is (6) of `gap-solve16-astra62.md` (liminf form). U(1): Proposition 4 of `cmtew-crux-carbon.md` gives (pi^2/2) beta on cubes, which is smaller still.
- Wording: (6) is needed separately at each sufficiently fine beta_j, not at one coupling, and only along a subsequence of cubes with 4 | N. "At one fixed coupling" means "at each such coupling, before the cutoff moves".
- Nothing else depends on it.

## S5. L212, (10) of row 2079 against (483). RIGHT. Sure: 90%

- (10) (`gap-uvfix-astra62.md`, section "Two polynomial inequalities at one root") asks for one K_B and, per radius u, one choice valid at all witnesses with u <= h_K^gamma, 0 < gamma < 1/2. (483) is locally uniform in r (T56 L9054-9058), so it gives one onset on each bounded set of radii, not on u <= h_K^gamma. The sides u are discrete, so "radius by radius" and "locally uniform" say the same.
- (3) and (11) there: one exit at one late cutoff suffices, with q m <= h^gamma, that is boxes up to d_A^(1+gamma). "Slowly" means a power below 1/2, in line with the 3/2 of section 1.

## S7. L224, Phi_2(D) <= 410 exp(-D/6). RIGHT. Sure: 99%

- Phi_2 = 8 X_1 + 4 X_2 + 2 X_3 + X_4, X_i = 2 log Z(D; B_i) - log Z(2D; B_i) <= 2 log Tr P_{B_i}^D, with B_i = D^3, 2D x D^2, (2D)^2 x D, (2D)^3. (2016) at t = D gives log Tr P <= e^(-D/6)/10 times 64, 128, 256, 512. Each of the four terms is 102.4 e^(-D/6); the sum is 409.6 e^(-D/6).
- D = 64: 0.00955 < 1/100. D = 63: 0.01128. So "from D = 64 on" is exact for this bound. Valid for 0 <= beta <= 17/20, as (2016) is.


## S4. L199 (last row of the list that ends 1.1): "with the volume bounds on file it lets the box grow only by a factor of about (log d_A)^(1/4)". WRONG as stated, harmless. Sure: 92%

- Statement: suppose the rate |Phi_2(r d_A; beta) - Psi(r)| <= C r^p d_A^(-delta). Then the one good box may exceed a fixed physical size only by a factor of about (log d_A)^(1/4), because of the volume bounds on file.
- Under the row's own assumption the error stays below 1/200 up to r = (d_A^delta/(200 C))^(1/p). That is a power of d_A, not a root of its logarithm.
- Where the 1/4 comes from: `gap-univk-rate-check-astra62.md` L35, "even $e^{D\ell^4}q^K$ pays for some unbounded loss, e.g. $\ell_K=o(K^{1/4})$". That is the volume factor e^(D l^4) of the older account (last row of the table that ends at L31 there), with K ~ log d_A. The first row of the same table has the
  extensive factor C l^4 q^k and allows growth o(q^(-K/4)), a power of d_A.
- The bounds of the row that the entry is about (row 2456) are extensive too, not exponential in the volume: T56 (418) L7828 (moments of order 1 + M^4 log(2+x)), (458) L8568 (no upper bound on the periods), (460) L8596 and (461) L8606 (constant times (D/l)^4), (479) L8960 (n^4). (473) and (474) hide the top grid in C_{h,n,n'};
  the proof uses only the moments of (418) and a convergent sum there, so it is polynomial in n. I did not trace every constant.
- Correct statement: with the rate as assumed the box may be larger than a fixed physical size by a power of d_A, up to about d_A^(delta/p) (p = 4 for extensive bounds). Only with the exponential volume factor of the older account does the gain shrink to (log d_A)^(1/4).
- It also contradicts section 1 of the review itself. The row calls (A1) of row 1332 "the same estimate". (A1) is eps_K <= C_U l^4 q^K (`gap-shrink-box-fable.md` L155), that is p = 4. With the expected q = L^(-2) (delta = 2) it lets l grow up to d_A^(1/2), so the box up to d_A^(3/2). That is the power 3/2 of L27. The same comes out of (A3) of Theorem T: c kappa/log L < 1 + log(1/q)/(4 log L) = 3/2 (`gap-shrink-box-fable.md` L146-L176, reread).
- What changes: this reason has to go, and the "Little." of L320 is a bit too strong (a rate is the price named at L28-L30 for the slack form of the seed). The verdict of the row stands on its other reasons: no infrared statement on file gives an entrance on the larger box, free photons have the same rate, and for a box of
  fixed physical size (483) and (494) already do it. No line to reopen.

## S8. L264 (rows 2216, 2322): (1) of row 2569 joined with (6.2) of row 2576. RIGHT, one step should be named. Sure: 95%

- (1), `next-plan-2569-astra63.md` L60-L64: y(t) <= l(t), and l(t) < kappa gives m >= eta/t. (6.2), `plan-2569-P-astra63.md` L300: l(t) <= C_d sup over 0 < v <= t/L_0 of (v/t)^(d-5) y(v). Together: a gap >= eta/t as soon as the weighted supremum lies below kappa/C_d at one t.
- (6.2) has a supremum, the review says "one weighted average". The step is easy: v^(-5) y(v) = ||exp(-vH)F Omega|| falls with v, so (v/t)^(d-5) y(v) <= C_d' times the integral over u in [v/2, v] of (u/t)^(d-5) y(u) du/u. So the integral average over (0, t] dominates the supremum. For an average of the pair itself (y^2) add Cauchy-Schwarz.
- "Fixed small number": it depends on d only, and d has to exceed 5 and the ultraviolet exponent p of L303 there.
- Free photons: y does not become small, so there is no contradiction. A neutral spectator adds to y; the statement then speaks of the whole theory, as it should.

## S9. L325: perturbation theory gives order 1/B for a change of the action with zero curvature form. RIGHT BUT BADLY WORDED. Sure: 90%

- (474), T56 L8874-L8882, compares two starting densities with the same leading action B A_d, the same depth and the same table; they differ by cold corrections of bounded size, not multiplied by B ((477), T56 L8915-L8919), and by the hot part. One loop: a term c Tr log(1 + (c'/B) Delta) moves the later couplings by O(1/B), and the
  factor by which the shift is carried on is 1 + O(1/x). So 1/B is right for such a change.
- Wording: "a change of the action with zero curvature form" also covers a change of order B (for example Wilson action to an improved action with the same naive continuum limit). That moves the later couplings by O(1). Better: "a bounded change of the exponent (not multiplied by B) with zero curvature form".
- Nothing depends on it. (474) claims less than perturbation theory expects, as the review says.

## S10. L440 (T3), the count for the held repair. RIGHT in the exponents, one detail wrong. Sure: 90% (exponents), 97% (detail)

- Exponents. Remainder kept: beta^(-1) (beta^(-1/2) R)^(n+1). Tail with the identity used once: beta^(-1) R^(-2); on both factors: beta^(-1) R^(-4). Balancing gives R = beta^((n+1)/(2(n+3))) and relative error beta^(-(n+1)/(n+3)); on both factors R = beta^((n+1)/(2(n+5))) and beta^(-2(n+1)/(n+5)). All ten entries of the table are right.
- Smooth cut: square norm c R^(-4). My own FFT on 32^4 (`t3_tail.py`, full kernel norm 0.49999952 against 1/2 exact) gives c between 0.13 and 0.49 depending on the shape and on whether G or its first difference is cut. The range 0.10 to 0.35 is that of the reviewer's shapes; the order is right.
- Detail wrong: "a sharp cut gives only R^-3". If the Green function itself is cut sharply at R, as the sentence says, the square norm of the tail falls only like R^(-1) (computed: R times norm = 0.058, constant for R = 3 to 13). R^(-3) belongs to a sharp cut of its first difference (R^3 times norm = 0.037). Reason: the jump sits on about
  2 pi^2 R^3 sites and has size R^(-2) for G and R^(-3) for dG. (`t3_sharp.py`.) No consequence: the count uses the smooth cut.
- Remark (70% sure, same model): the tail can be expanded again with larger radii, scale by scale. Then n = 1 reaches power 1 up to a logarithm. So "three extra integrations" is what one radius needs, not a proven minimum. The verdict "Dropped" does not rest on this: (S0) is one ultraviolet number and holds for U(1).

## S11. L495 (T5): (16) should hold for SU(2) at every physical thickness, with or without a gap. RIGHT as a count of powers. Sure: 90%

- (16) bounds the change of the mean of a middle plaquette under one end link by 1/(4 b^3), row and column sums by 1/4, for every pair of end slices. Free photons: entries go like b^(-4), sums like 1/b. At a fixed physical thickness b ~ exp(kappa beta_K).
- Missing in the text: for every pair of end slices test T7 costs a factor of order beta. beta/b still goes to 0, so the conclusion stands for bad slices as well. Worth one clause, since T7 is used against (F) on the same page.

## S12. L496 (T5): in (F) SU(2) behaves like free photons while the coupling at scale b is weak. RIGHT. Sure: 90%

- The factor of a wave omega is 1/(2 cosh(omega b)); it exceeds 1/16 if cosh(omega b) < 8, omega b < 2.769, wavelength > 2.27 b ("2.3 b" is right). The boxes of (F) are far wider than 2.3 b, so such waves exist. At weak coupling at scale b the SU(2) response is the photon response up to O(1/coupling).

## S14, S15, S2, S20. L528, L560, L167, L796 (T7): one bad end slice multiplies the response by about beta; (F) should fail at all late cutoffs at every fixed thickness. RIGHT as an argument, not a proof (the review says ARGUED). Sure: 85%

- (F) (`gap-driftcal-astra62.md` L102-L109): one array h, independent of both pins, row and column sums <= 1/16, for an infinite set of cutoffs, with b_0 fixed beforehand. So failure at all late cutoffs refutes it. A test function f with response larger than sum_j h_ji E|grad_j f| at one pin pair is enough.
- Ordinary response. The Dirichlet form gives sum_j E|grad_j f|^2 = 2 beta E Var f. With E ~ 1/b and about b^3 links: |grad_j f| ~ (2 beta)^(1/2) b^(-2). A smooth end slice answers with b^(-2). Quotient beta^(-1/2). Agrees with L558.
- Patch. The direction u in S^2 is free up to small costs. Exact identity: d E f/d delta = 0.99 beta Cov(f, u-component). The covariance is that of the full law, so short-wave pinning of u does not matter. For nearly uniform u: response beta (p/3) b^(-2), p of order one. Quotient against the gradient beta^(1/2). It grows, so 1/16 is passed
  whatever the constant e^(-mb).
- Why the rest of the slice must not be central: a global colour rotation would then turn u without changing a gauge-invariant f. The review says so.
- U(1): two directions instead of a sphere, the same factor beta. So (F) fails without a gap as well. A neutral spectator changes nothing.
- Missing for a proof: a lower bound at a physical thickness on Cov(f, u) in the interacting law for one neutral f; and the first moment E|grad f| instead of the root mean square (that only helps: the first moment is smaller).
- The O(4) table supports the direction, not the powers: from beta = 1.6 to 2.5 the ordinary response falls like beta^(-0.93) and the quotient grows like beta^(2.5).
- Not rechecked: 0.99, 1.67, 14.7 beta (see the last section for what I recomputed). The entropy 3 kappa beta = 8.08 beta is right.
- Dependence: L55 ("should be false"), L161-L168, L498, L560, L796. If the argument were wrong, (F) would be open again, but it would still contain the neutral half of the seed, so no line would come back as cheap.

## S16. L576 (T8), two-loop count for I_s(b). RIGHT. Sure: 97%

- b = 4/g^2 gives db/dlog(length) = -(g_1 + g_2/b) with g_1 = 11/(3 pi^2) = 0.3715, g_2 = 17/(3 pi^4) = 0.0582. If y is the coupling after log s: dy/db - 1 = (g_2/y - g_2/b)/(g_1 + g_2/b) = g_2 log s/(b y) up to higher order, y = b - g_1 log s. Positive.
- The scheme constant adds O(1/y^2); for b >= beta and log s <= sqrt(beta) (the range of (9), `cmtel-wallrunning.md` L183) this is O(1/b^2), as written.
- `cmtel-checkwallrunning-opus.md` L297-L300 has the same size and no sign. Right.
- The two T8 tables agree with each other: -c at b = 24 is 1.10(4), 1.08(11), 0.8(3) against 1.140, 0.904, 0.751.
- U(1) has g_1 = g_2 = 0 without monopoles, so (9) holds there. Right.

## S18. L652-L664 (N1), Fisher-zero route. RIGHT. Sure: 92%

- On the axis of a strip of half-width w the harmonic measure falls like (4/pi) exp(-pi beta/(2w)) (Lemma HM, `gap-skeleton-max-b.md` L302). The strong-coupling exponent is kappa_0 D with D = r exp(kappa beta). Needed: pi/(2w) <= kappa, w >= pi/(2 kappa) = 11/(6 pi) = 0.5836. Right.
- Larger strip: exponent r exp(eps beta) against a bound that is polynomial in D on the edge, so Phi_2 -> 0 at every fixed r > 0. That contradicts (66) of row 2456 for small r. Right.
- Slack: D ~ exp((3/2) kappa beta) gives w > 11/(9 pi) = 0.389. Right, and "above" is needed.
- The larger slack of row 2573 (any power below 2, L30) does not open the torus either: it needs w > pi/(2 p kappa) with p < 2, so more than 11/(12 pi), and that is the height at which torus zeros are expected (S19).
- One point to add: at exactly w = 11/(6 pi) the exponent is only r times a constant. With a bound on the edge that is polynomial in D (all that is proved, Borel-Caratheodory) this is not enough at a fixed r; one needs a bounded edge value, or r of order beta, or the long-time form (Theorem ZB, L460 there). This strengthens the verdict.
- Row 2075: `gap-adjoint-astra62.md` (I) at L470 and "any fixed $W>11/(6\pi)$" at L480-L492. Right.
- U(1): zeros pinch the real axis at the transition, so nothing is claimed there. Fine.

## S19. L667 (N1), zeros at half the height on a periodic torus. RIGHT as a heuristic. Sure: 88%

- A sheet that spans two directions weighs exp(-sigma_L n^2), sigma_L ~ exp(-2 kappa beta). Its real part vanishes at 2 kappa |Im beta| = pi/2, so |Im beta| = pi/(4 kappa) = 11/(12 pi) = 0.2918. `gap-skeleton-max-b.md` L452-L456 says the same and calls the old expectation wrong. The zeros of 1 + N exp(-sigma_L n^2) lie where the
  real part equals log N > 0, a little below that height at finite n; this fits the 0.18 to 0.22 on 4^4 (`gap-skeleton-final.md` L133), which is far from the scaling region anyway.

## S3. L194 (FZ-WALL). RIGHT, wording. Sure: 82%

- With t the factor on the slab plaquettes and b = t beta_K, the covariance vanishes at b = 0 to order about w - 1 (`panel-fable-2142.md` L130-L132), w ~ exp(kappa beta_K) at a physical thickness. The Green function of a tube of half-width W around [0, beta_K] with pole at 0 is about exp(-pi beta_K/(2W)) at beta_K. So W >= 11/(6 pi) again. The
  note's own width delta(w) = C/log w in t (L155) is the same condition: C = kappa W, and C > pi/2.
- On the torus the slab still holds sheets that span two spatial directions, with the complex coupling on them. So half the height. Right.
- Wording: (a) decay needs the version with insertions, five integrals without zeros (Lemma B, L134, itself only ARGUED), so "(ZF_B) for a slab" should say "with insertions"; without them one gets the gap only at couplings slightly below. (b) 11/(9 pi) is only necessary: no note derives the slack form of the seed (stated for cubes) from decay
  across one slab.
- Nothing depends on it. The verdict (at least as strong as a gap) stands.

## S17. L605 (T9), how often the remainder method of row 2389 can be repeated. RIGHT. Sure: 88%

- The note (`redo-2022-1.md` L73, L82): D scalar coordinates per label support, cost H_0 >= (2 M_*/m)^(D/2) per label, h of order 1/H_0, remainder 2 b^(-2) h^(-6)/Y (L135). So log2(1/h) grows like D, and Y = 2^(2^41) allows log2 of h^(-6) up to 2^41.
- One step: 4 x 81 - 80 = 244 free links per cell, 3 x 244 x 625 = 457,500 scalars. Joint law of n layers on cells of side 3^n: 244 (81^(n-1) + ... + 1). Factor 82, then 81.01. Table recomputed (27.2; 33.6 to 34.2; 39.9 to 41.0; 46.3 to 47.7): right.
- With the note's own looser constants (H_0 = 2^(2^26), h = 2^(-2^30)) the entries are 32.6, 39.0, 45.3: second step still inside, third outside. So "borderline" holds only with the sharper bookkeeping of `work/t10/`.
- Steps to order one: 2^41 log10(2) = 6.62 x 10^11, minus log10(0.408): right.
- Not shown, and the review does not claim it: that the joint two-layer law has a coercivity near 2^(-32) to 2^(-64). The count is linear in the logarithm of it, so it does not matter much.

## S13. L514 (T6): SU(2) with many massless quarks should keep the sign; ENT leaves exactly the scale-invariant limits. RIGHT BUT BADLY WORDED. Sure: 85%

- The sign says that Phi_2 at fixed lattice size rises with beta, so in the limit it falls (weakly) with the physical size. Then log W(D) = sum over j of 16^(-j-1) Phi_2(2^j D) falls too, tau >= 0 in the notation of row 1031, and Corollary ENT (`gap-afield-a-max.md` L754-L757) leaves only minimal sets on which D_E(b) is constant.
  Right. To exclude them is what (W) needs.
- Free photons: Phi_2 = 15[(3/2) log(2 pi b) + 6 log theta(b)] + const is symmetric under 2 pi b -> 1/(2 pi b) and rises only for b > 1/(2 pi). The Coulomb phase of compact U(1) lies there, so "keep the sign" is right at weak coupling.
- "Many" has to mean inside the conformal window. There the coupling runs monotonically to a fixed point and Phi_2 follows it (clear for a weak fixed point). With few massless quarks the chiral symmetry breaks, and each Goldstone boson adds 15 log(f D) to Phi_2 (zero mode +2 log D + log f, det' gives -log D). Then Phi_2 grows with D and
  the sign fails, although the theory is asymptotically free and has no gap.
- "The same ultraviolet running" is not right either: asymptotic freedom with a much smaller coefficient. Better: "which is asymptotically free too".
- Consequence: none for the verdict. It gives a use: the sign is false in one gapless theory (few flavours) and true in another (conformal window), so it is no test for a gap in either direction. This supports "dropped".

## S21. L849 (row 2236): the first step looks provable by Laplace's method. RIGHT. Sure: 93%

- The step (`cmteg-windingcol-opus.md` L403-L404): at fixed width h, a gap 1 - rho_1(h, beta_K) >= N^(-1+epsilon) with N ~ exp(kappa beta_K). The free-boundary cube has no flat field except the trivial one up to gauge, so the Hessian of the action is positive across the gauge orbits. In the scale beta^(-1/2) the transfer operator tends to a
  Gaussian kernel with a gap that does not depend on beta. Fields with spatial action >= delta contribute at most exp(-beta delta) relative to z^(n_t), while lambda_0/z^(n_t) stays bounded below, so no second well can interfere. The gap tends to a positive constant, far more than N^(-1+epsilon). The note says the same as ARGUED
  (L213-L216, a toy gives 3.51).
- "Bounds on columns of fixed width say nothing about the torus" is Theorem 4 there (L348-L367, for the coexistence weight). Right as "no inference is valid without a property that this weight lacks".
- "The second is ultraviolet and holds for U(1) too": right for a free-boundary cube of fixed physical side at weak renormalised coupling; the note leaves open whether the unit cell is there (L277-L279).

## S22. L860: Phi_2 is at most a constant times R^2, from (1692). RIGHT. Sure: 96%

- (1692), B53 L26702-L26716: log M_a(t; L_1, L_2, L_3) <= C L_1 L_2 L_3/R for t, L_i >= R, after the limsup a -> 0 at fixed R. With Phi_2(R) = 8 X_1 + 4 X_2 + 2 X_3 + X_4 and X_i <= 2 log M(R; B_i), |B_i| = R^3, 2R^3, 4R^3, 8R^3: each term is at most 16 C R^2, the sum 64 C R^2.
- Shorter: the first line of (1692) gives log W(R^4) <= C R^2, and Phi_2 <= 16 log W(R^4). The four doublings are not needed.
- Massless fields: Phi_2 bounded. Few massless quarks: 15 log(f R) per Goldstone boson, also far below R^2. So the bound says nothing about the seed, as the review states.

## S23. L887 (rows 2432/2433), two statements. Both RIGHT. Sure: 90%

- (a) "An extension that rotates with the interior gauge meets the same obstruction." Take B(U) = Ad of the forest gauge of U applied to the classical extension. Then |delta_U B|^2 equals its value in the slice, zero at the minimiser and O(1/b) in the mean, so the curl cost b E|delta_U B|^2 stays bounded while the stiffness grows like b
  ((1.4), checked at `cmtew-crux-carbon-check.md` L62-L66). The all-pin bound fails at the pins with small constant flux. This is in fact what the note of row 2432 wanted to say in (1.3) and (1.5).
- (b) "A fixed extension pays in full on every interior link." Average over independent gauge rotations at the interior vertices: the four insertions of a plaquette sit at three vertices, so E|delta_U B|^2 = |B_1|^2 + |B_2|^2 + |B_3|^2 + |B_4|^2 - 2 a_p B_1.B_4, with a_p = E tr Ad(U_p)/3. Summed over plaquettes this is at least
  (d-1) times the sum of |B_e|^2 over interior links. A mass term, not a curl. So B = 0 inside is about the best choice, and the twist is paid in the first layer. Right.
- (N1)-(N3): `gap-pinned-cell-gauge-max.md` L488-L501. Right.

## Note on the rules (own slip)

- One call (the correction of two line references in this file, 23:57) used a here-document without setting `TMPPREFIX` first. zsh then puts its temporary file for the here-document in its default place, outside this folder, and removes it itself. Nothing else was written outside `work/pass3/P3/`. All other here-documents had the variable set.

## Numbers of sections 1.1 and 2 that I recomputed

Recomputed with own code or by hand and right (no entry means: not touched):
- T1: threshold 5.364 = 1/r + 5r, r = I_2(1)/I_1(1) = 0.240194. Row of prices from the raw output: 18.73, 27.67, 50.15, 91.55, 147.27. 147.3 + 5.4 = 152.7.
- T2: all differences and quotients of the table (three pairs with both ratios 1; the other seventeen from 3.1 standard errors up). Growth like n^2 and n on n^3 x 2: 1.82 against 1.78 and 1.34 against 1.33.
- T3: all ten exponents; 49/32 - 1 = 17/32.
- T5: the whole table (`num_t5_t11.py`: 1.155, 0.582, 0.363, 0.262, 0.206, 0.170, 0.126, 0.084, 0.062; entries 0.48 to 0.03).
- T7: quotients in the first table and 14.7, 15.5, 15.9; b/xi = 2.04, 2.00, 2.07, 2.03; first hop 1.673 rad and steering strength sin(1.673) = 0.995 (`t7_patch.py`, own relaxation of 8^3, six layers).
- T6: the one number for Z_2 (n = 2, beta = 0.45): own heat bath -99.4 +- 0.9 (cold start) and -96.4 +- 1.6 (hot start) against -99.2 +- 0.4 (`z2_check.py`).
- T8: F(2), F(3), F(4) = -0.21994, -0.50965, -0.79146 from an own one-loop determinant (`t8_gauss2.py`), equal to the raw output used. First table, s = 2, own Monte Carlo (`t8_mc2.c`, `t8_mc2.out`): c = -0.914(2), -0.996(3), -1.086(6) at b = 4, 8, 24, against -0.910(5), -1.004(8), -1.10(4); it extrapolates to about -1.13, in line with 1.140.
- T9: whole table; 10^(6.6 x 10^11). T10: 6 pi^2 = 59.218 and the row "holonomy -1" from 3 L^4 (1 - cos(2 pi/L^2)) = 59.170, 59.208, 59.215, 59.216 (the entry 59.22 at L = 16 should read 59.21; no matter).
- T11: formula re-derived (4V link angles, gauge volume, four holonomies, six fluxes). Constant 25.5182, c(D) = 87.0, 83.2, 56.1, 50.6, 49.5; limits 51.28, 66.87, 118.68; minimum 32.98 at b = 0.1592 = 1/(2 pi).
- N1: 0.584, 0.389, 0.292. N4: s <= 1/6, 36/49 > 457/625, t = 128 b = n/512 for n = 2^16 b. Item 1: (4) and 1/18003 agree with `cmtei-periodicflux-astra62.md` L36-L40 and L248; 0.67 and 0.10 at beta = 2.3 on 6^4 agree with the raw output (0.666, 0.097).

Wrong or misleading:
- **L566 (T7), "inside a box a patch costs an action of about 14.7 beta".** This is twice the filling action of one side (own value 2 x 7.358 = 14.72). It leaves out the eight plaquettes of the slice itself at the rim of the 2 x 2 patch, each equal to -1, 2 beta each. Together 16 beta + 14.7 beta = 30.7 beta. The conclusion (bad slices are rare
  against 8.1 beta for the positions) gets stronger. Sure: 95%.
- **T4, L472-L474, "The smallest relative gain is 2.3 x 10^-6 at beta = 1 and 3.4 x 10^-4 at beta = 1.85".** These numbers are the relative gain of the cross ratio Z(J+j) Z(J-i)/(Z(J) Z(J-i+j)), that is of one minus the density, and practically the absolute gain of the density. The density itself (0.00077 and 0.018) grows by at least 0.29% and 1.8%
  (own code, `num_t4_t2.py`). "The density never falls" is confirmed for all seven couplings. The margin is larger than stated. Sure: 97%.
- **L440 (T3), "a sharp cut gives only R^-3"**: see S10.

## Line numbers: review.md was changed while I worked

- At 00:18:36 on 24 December somebody else inserted eight lines after L59 (a paragraph on the third pass and the small theorem at L63-L67). The file now has 946 lines and 208,397 bytes. Everything I quote above from L60 on now stands eight lines lower: L96 -> L104, L167 -> L175, L194 -> L202, L199 -> L207, L212 -> L220,
  L224 -> L232, L264 -> L272, L320 -> L328, L325 -> L333, L440 -> L448 (the clause on the sharp cut is L449), L472-L474 -> L480-L482, L495/L496 -> L503/L504, L514 -> L522, L528 -> L536, L560 -> L568, L566 -> L574, L576 -> L584, L605 -> L613, L652 -> L660, L667 -> L675, L796 -> L804, L849 -> L857, L860 -> L868, L887 -> L895.
  I compared the current text at every one of these places with what I had judged: unchanged.

## S24 (extra; not in the list of the sheet). New L63-L67: among the neutral states one number is enough (48 levels, 24 D). RIGHT. Sure: 96%

- Statement: P = one step of the Wilson transfer in ground units, e = b(1 - w). More than 48 levels, flux-free and at rest, with e <= D force the lightest excited one that is also cube-invariant to have e <= 24 D.
- Own proof, found before I read section 9.2 of `work/pass3/P2/report.md`. The 48-element cube group has irreducible representations of dimension d = 1, 2, 3 (all real), sum of d^2 = 48. So more than 48 levels put at least m = d + 1 copies of some rho at or below D. If rho is trivial, one of the two copies is the wanted level. Otherwise
  let A(x) be the d x m matrix of these eigenfunctions, scaled so that E[A^T A] = 1. A(gx) = rho(g) A(x), so |A| = (A^T A)^(1/2) has invariant entries. The map A -> |A| has Lipschitz constant 2^(1/2) in the square norm (Araki-Yamagami), so the entries of |A| have total Dirichlet form at most 2 m D/b. C = E|A| satisfies
  C^2 <= E[A^T A] = 1, so tr C^2 <= tr C <= E (d^(1/2) |A|_HS) <= (d m)^(1/2), and the total variance is at least m - (d m)^(1/2). Hence e_2 <= 2 D/(1 - (d/m)^(1/2)) = 6.83 D, 10.90 D, 14.93 D for d = 1, 2, 3. So 24 is safe, and 15 is enough.
- The proof of section 9.2 is a different one (M M*/|M|); I followed every step, the Lipschitz constant 2^(1/2) included, and found no error. 2 d (d+1) = 24 at d = 3.
- Numbers (`lemma_check.py`): both maps reach 1.41421 and not more in 20,000 random matrices; 400 random chains with S_3 symmetry give a ratio of at most 1.51 against the bounds 12 and 10.9.
- The use: (2127) (T56 L37447-L37458) with k = 48 needs the 49th neutral level at rest (vacuum counted) at or above D(A,48); the lemma gives this if the scalar level is at or above 24 D(A,48). Right. (2127) is not only "author only": its header says "conditional and unreviewed" and it lists the continuum hypotheses it needs. One word to add.
- `gap-channel-astra.md` L984 is quoted correctly. Free photons and a neutral spectator satisfy the lemma, as the text says. Nothing depends on it.

## Further checks at the end (nothing wrong found)

- T6, first pass: table rebuilt from the raw output (`work/agentB/table.py`, prints only). Sixteen pairs, 3.2 to 62.8 standard errors, four of the twenty single steps below 2.5, no wrong sign. Second pass, raw output: 7.3, 25.7, 22.2, 11.1 at n = 6; -1.5, -0.2, +3.4, +4.8 at n = 4; Z_2 -99.15 +- 0.43 at beta = 0.45, above the transition at 0.4407.
- Item 2: 344716/10^6, -24.96 and -0.34, 168,007 receipts, -0.503, -2.066, +0.005 +- 0.004, the two orders of magnitude (907 - 906): all as in the sources at the lines given.
- Item 3: heights beta^(1/30) and about beta^(1/15), (9) for b from beta to s^16: as in the source. Integrating (9) over b gives an error C (1 + log s)^2/beta, so O(1) at log s = beta^(1/2) and of order beta at log s of order beta: as the text says.
- Table that ends 1.1, row 2214: C >= 0 says Phi >= V + N, a bound from below; for free photons rho does not depend on the scale and C = (q^4 - 1) log(1 + rho) >= 0. Right. Row 2340: 7 = 2d - 1. Right.

## Count

- 23 statements of the list (22 places, L887 holds two; L7, L219 and L929 skipped as the sheet says), plus the new lemma (S24).
- WRONG: 1 (S4, L199). RIGHT BUT BADLY WORDED: 2 (S9 L325, S13 L514). RIGHT with one wrong clause: 1 (S10, L440). RIGHT as an argument with a named missing step: S14, S15, S2, S20 (one argument, four places). All others RIGHT.
- Numbers of 1.1 and 2 that are wrong or misleading: L566 (14.7 beta) and L472-L474 (relative gain).
- No verdict of the review changes. No wrong statement hides a line worth reopening.

## What I did not check

- The volume dependence of the constants C_{h,n,n'} in (473) and (474) of T56 (S4).
- The Monte Carlo runs of T1, T2, T6 for SU(2), T7 (gauge model and O(4)) and T8 for s >= 3; the exact two-loop sums of T8; the search in T10. For these I checked arithmetic and raw output only.
- The joint coercivity of two layers in T9 (the review does not claim it).
- The proofs of (1692), (1698), (2411), (66), (2127) in B53 and T56, of Theorem ZB and of Corollary ENT. I took the statements as they stand.
- Sections 1.2 to 1.5, remark N2 and the rest of section 3, apart from the statements in the list.

## Second own slip

- To find the raw output of T6 I listed the file names in `work/`, `work/pass2/`, `work/pass3/`, `work/agentF/` and `work/agentG/` and ran one keyword search over all `work/agent*/` folders. Only `work/agentB/` and `work/agentH/` are named as evidence (L356 of the new version). The search printed file names only, all from those two. I read nothing else there.
