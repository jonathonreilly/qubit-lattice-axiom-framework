Provenance: Anthropic Claude Fable 5.2 (claude-fable-5-2), reasoning effort max, single agent session on the laptop; check of solution-snapshot.md SHA-256 9f9e3d424bff95461ed86d92f9bd1d8935d7c62ac2efdf4e1ebe66d51768e033 (3530 lines, taken 2026-12-14 12:55Z); scope (126)-(137), lines 2226-2534; not an audit.

# Check of FINISH row 2460, part B2

Status: complete. Sections 1 to 4 were written as the verdicts were reached. Sections 5 and 6 and the RESULT line close the file. After a context reset this checker re-read lines 2084-2548, the briefs, the appendix and the checkpoint, and re-derived (126)-(144) a second time with the same outcome. That second pass is the same checker and the same method. It is not an independent check.

## 0. What was read, and how

Labels follow the brief: PROVED (complete written proof in the draft, re-derived here), CHECKED (by this checker, by reading and re-deriving the step), ARGUED, GUESSED, CITED (file and line). "Draft" means solution-snapshot.md; line numbers refer to it unless a Lean file is named.

Read in full (CHECKED by this checker, line by line): lines 2226-2534 (the scope), lines 1956-2225 ((110)-(125)), lines 1592-1680 ((91)-(92)), lines 1682-1749 ((93)-(97)), lines 1804-1856 ((102)-(104)), lines 1859-1953 ((105)-(109)), lines 1-43, 183-200 ((8)-(9)), 255-356 ((13)-(19) and the repair lemma), 391-498 ((22)-(28)), 526-555 ((30)), 712-744 ((38)-(40) set-up), and the two briefs, the appendix and the author's checkpoint.

Not read: lines 45-182, 202-254, 358-390, 500-525, 557-711, 746-1591 (in particular (74), (84), (86)-(90)), 1750-1803, and everything after line 2548. Where the scope cites these, the citation is recorded below as an input that I did not check.

Lean source. I fetched these files from https://github.com/yang-mills-group/OpenAI-YM-20261104 at commit c1bb5a5566b2bad9d593980d470439f815895317, folder lean/YM, as data (copies in B2/scratch/dl-lean/; nothing was built): RG/Activities.lean, RG/PathActions.lean, RG/Masks.lean, RG/History.lean, RG/Block.lean, RG/Patch.lean, RG/Push.lean, RG/ActivityBounds.lean, Lattice/Support.lean, Lattice/Scale.lean, Gauge/MatrixGroup.lean, Gauge/Curvature.lean, Wilson/Law.lean. Not fetched: Gauge/Colors.lean, Lattice/Box.lean, RG/Measurable.lean, Wilson/Symmetry.lean. The live folder two-slab-2459 was not read.

No Lean job and no numerical job was run. No step in the scope uses an exact finite computation, so there was nothing to send to the kernel.

Inputs taken from outside the scope and NOT re-proved by me (each is used by the scope as stated below; "read" means I read the statement and the proof text, "not read" means I did not):
- (13), (14) large-field bound; repair lemma of (17) step 2; (17) with the anchored form at line 555; (18), (19); (22)-(27); (30). Read, not re-proved.
- (74), (84), (86), (87), (88), (90). Not read.
- (91), (92). Read, not re-proved.
- (95), (96), (97), (104). Read, not re-proved.
- (105)-(109). Read; the algebra from (107) to (105) and the Hellinger step (109) re-derived (CHECKED); the signal (106)-(107) not re-proved.
- (110)-(116). Read; (111), the total-correlation comparison (line 2030-2035) and the chain-rule steps re-derived (CHECKED); (113)-(116) limit argument not re-proved.
- (117)-(124). Read; the logic of (121), (123), (124) and the flip argument re-derived at the level of each step (CHECKED); (119), (120), (122) rest on (74), (90), which I did not read.
- (125). Read.

## 1. The cited Lean source (draft line 2230)

CHECKED by this checker against the fetched files at the pinned commit. Every cited statement exists in the form the draft uses.

| Draft claim (line 2230 and uses) | Source | Found |
|---|---|---|
| Regular addresses contain their anchor | RG/Activities.lean L37-40 | `anchor : site ∈ support` |
| Affine directions, flat log-coordinate Hessian | RG/Activities.lean L30-35 | `IsAffineDirection`; `logHessian F x y` is the second Frechet derivative of `A ↦ F (increment 1 A)` at 0, so at the identity field only |
| Hessian vanishes on pairs of affine directions for nonwrapping supports; value zero at the flat field | RG/Activities.lean L70-75 | `RegularFamily.vanish`, `at_flat` |
| Unmasked regular representatives are gauge invariant, local, smooth to order at least six | RG/Masks.lean L126-137, L155-167 | `Regular.symmetry`, `sites`, `smooth`; `order_ge : 6 ≤ order`; `supBounds` |
| Nonwrapping | Lattice/Support.lean L78 | `10 * separation x o < n.val` |
| Row plus direct metric is the identity at zero momentum | RG/PathActions.lean L145-149, L168 | `metric_zero` |
| Loop has zero constant jet | RG/PathActions.lean L151-156, L172 | `loop_jets` (zeroth and first moments vanish) |
| Whole-label moves | RG/Activities.lean L86-96, L109 | `Moves`, `Valid.moves` |
| Form of F | RG/PathActions.lean L205-229, RG/History.lean L167-170 | `baseTerm`, `principal`, `inChannels`, `exponent`, `eval` |
| First derivative of the curvature is the identity | Gauge/Curvature.lean L76-94 | `leading_curvature` |
| Tag masses and predictions do not use β; each output noise is `penaltyZ β⁻¹ · exp(-β·penalty·price)`, with 0 ≤ price ≤ 2 | RG/Block.lean L44-48, L63-67; Gauge/MatrixGroup.lean L116, L145 | as stated; this gives the "2 c_p δ per output" of line 2289 |
| Step m+1 → m uses the parameter of level m+1 | RG/History.lean L214-218 | `Transfer` |

Two things in the source matter for the hypotheses of the scope.
- RG/History.lean L228 (`starts`) sets the top weight to `bare (β N p N)`. The top parameter may depend on the period index p. L230 (`reaches`) fixes `β N p 0 = bar`. No clause makes the top parameter equal across periods. So "common top parameter" is an extra hypothesis relative to `Selected`. It is the literal reading of BRIEF.txt line 10 (top coupling b_{N_*}). The draft says this itself at lines 19 and 2223.
- RG/History.lean L113-116 (`BlockControl.symmetric`) is a statement about the whole step density on a scheduled cube. See remark R1 in section 4 for what the rectangular tori need.

Not checked in the source: the colour normalisation `colorScale` (Gauge/Colors.lean) and the orientation convention of `PlaqAxes`. Gauge/Curvature.lean L72 (`unfold chord colorScale; ring`) indicates colorScale = sqrt(repDim), which gives chord(exp(tc)) = t|c| + O(t^2) (ARGUED). If either convention differed, (128) would read "κ β_h" with one fixed κ, the same for the bare weight (Wilson/Law.lean L29, L58 sum over the same face set). (126) and everything after it would not change.

## 2. Verdicts, results (126)-(136)

### (126), lines 2232-2237. Verdict: HOLDS, conditional on the inputs listed at the end of this entry.

Statement. Precise. The quantifiers are: there is h_0, depending on the reference cube P_0 and the schedule constants only, such that for every cutoff N, every scheduled P ≥ P_0 with β_N^P = β_N^0, and every h with h_0 ≤ h ≤ N, |β_h^P − β_h^0| ≤ exp(−b_h^4). The parameters are those of the given representations (line 2237). Hypotheses (header, line 2228): represented histories with S on both cubes at every N; SU(2) is inherited from (17) and (30). The path-sharing clause (RG/History.lean L226) is not used.

Proof, step by step.

(127)-(128), lines 2241-2263. HOLDS (CHECKED; I re-derived it from the Lean definitions).
- The functional J_r is the second moment of the Hessian row. For a quadratic form Σ K(z−z') ∂_j q(z) ∂_j q(z') it returns the zero-momentum coefficient K^(0). So it reads only the constant jet of every kernel.
- Row sums vanish (line 2256). Adding a constant c to the one-colour i-links is the gauge change g(x) = exp(−c x_i a), which is linear in x_i, commutes with the links, and leaves the other directions at the identity. A nonwrapping local term is invariant. CHECKED.
- The identity −½ Σ H(z_x−z_y)^2 = Σ H z_x z_y follows from zero row and column sums. CHECKED.
- Regular terms: the affine test u(x,i) = x_j a is an affine direction in the sense of RG/Activities.lean L30-32 about any anchor (constants are allowed), so `vanish` gives zero for every retained regular term. Retained terms have diameter below r/2, so they are nonwrapping. CHECKED.
- Direct and row parts: on the affine test the linearised curvature is ±a on the (i,j) faces and zero on the other face types. The second derivative per site is β (c_d + Σ_P symbol0(P,(ij))^2) = β by `metric_zero`. Signed channels map the test to another test of the same kind. CHECKED.
- Loop terms: both legs see the same constant, so the contribution is 2 Σ_k loop_coeff = 0 by the first clause of `loop_jets`. Cubic and quartic atoms have zero Hessian at the identity. CHECKED.
- Tails: path weights decay as exp(−σ·length) with 1/σ = H^{o(1)} under S; regular terms by `supBounds` and the mass budget. The bound exp(−2b^7) follows once r is a large power of b. CHECKED at the level of the stated bounds.

(129), lines 2268-2279. HOLDS, conditional on (13), the repair lemma (lines 339-354), and (30).
- The strengthening of (30) to error exp(−10b^7) is stated in two sentences (line 2275). CHECKED against the proof of (30), lines 546-552: with buffer r = b^D the exceptional probability is C|A_0| exp(−r/L_0) and Σ W_J ≤ C|A_0| exp(−λr/4), with L_0 and 1/λ polynomial in b (lines 448, 469). The no-mark requirement costs poly(b)·exp(−H^{3/2}) = o_h(1) (line 356), because H^{3/2} grows faster than log b.
- The fill u_* has small plaquettes with arbitrary boundary links. This is the two-cell rule of the repair lemma (line 345), which spreads any boundary holonomy. No exterior plaquette changes (line 2277). CHECKED.
- The row "keep" test at central sites (RG/PathActions.lean L197-198) holds because there is no large chord within r_c log(2/τ). The draft covers this by "no original marks in or touching the box" and the buffer. CHECKED.
- Passing from values to Hessians by second differences with step exp(−b^7): error 8 exp(−8b^7) + C b^C exp(−b^7). The third-derivative bound for log k_A comes from the last-noise mixture (each noise factor has derivatives bounded by powers of β times its value). CHECKED.

(130), lines 2284-2289. HOLDS (CHECKED). The top law and the tag laws are common. Each noise factor changes by at most 4 c_p δ_k in the log. The marginal of an ancestor-closed set of variables has the product form, so the ratio bound passes to it and then to any sub-collection. The count C d_{k−1}^4 per step is an over-count for these sub-unit regions.

(131), lines 2301-2306. HOLDS, conditional on the anchored (17) and on the reverse replacements of (96), which rest on (74) (not read).
- The mean TV between the conditional given Z_0 and the conditional given all other level-h links is the left side of (17) for (A, near, far). CHECKED: the proof of (17) (lines 469-482) and its anchored form (line 555) give prefactor |A| b^C and rate b^{−C}, as line 2299 says. With gap about d_h^{2/3} lattice steps this is below exp(−c d_h^{1/3}).
- The higher annulus is redrawn from level-h links at distance at least u_h, which do not include A. After the replacement, A is conditionally independent of the higher annulus given the other level-h links. Returning costs twice the replacement error. Conditional Jensen then gives (131). CHECKED as a derivation from those inputs.

(132), lines 2308-2313. HOLDS, conditional on (91)-(92). The TV integrand is one fixed function of local data. (92) moves its mean to the larger cube with the reference parameters; (130) then changes the parameters at cost exp(E_h). I re-derived (92) from the text at lines 1665-1679 (reflection doubling, compression by the trace power bound, pressure monotonicity, K_i > r_i/n). CHECKED. (91) is not re-proved.

(133), lines 2315-2325. HOLDS (CHECKED; self-contained). Both k^P_z and the intermediate density are mixtures over y with the same mixing law. For fixed (z,y) the interior weights differ by a factor in exp(±C E_h). The A-links enter only through their own step-(h+1) noise factors, so each derivative multiplies the integrand by a polynomial in β_{h+1} with bounded coefficients. The log-derivative formulas give the bound C b^C E_h, linear in E_h.

(134), lines 2328-2335. HOLDS (CHECKED). The failure probabilities for the reference extension are functions of z in [0,1] with small mean on the reference cube. The transfer after (132) makes their mean small under the larger cube's law of Z_0. Markov and a union bound give one z and two extensions with all the properties. The common z contains the boundary of A, so u_* is common.

Line 2337 (small TV gives a small uniform log difference). HOLDS (CHECKED). A log difference above exp(−b^9) at one point persists on a product of balls of radius exp(−2b^9). That set has Haar mass at least exp(−C b^9 |A|), and the densities are at least exp(−C b |A|). With |A| polynomial in b this contradicts TV ≤ exp(−d_h^{1/4}), because d_h is exponential in b_h.

(135) and the induction, lines 2339-2344. HOLDS (CHECKED). C b_h^C E_h ≤ C b_h^C Σ_{k>h} exp(C b_k − b_k^4) ≤ exp(−b_h^4 − c b_h^3), using b_k ≥ b_h + (k−h) g_G log 3. The induction runs downward from δ_N = 0 and uses the hypothesis only at levels above h. Lateness is uniform in P and N.

Inputs of (126) that I did not re-prove: (13), the repair lemma, (17) with its anchored form, (30), the (74)/(96) reverse replacements at the reference cube, (91).

What I tried in order to break (126). (i) A representation that moves part of the kinetic coefficient into regular, loop or row terms: excluded by `vanish`, `loop_jets`, `metric_zero`. (ii) A mismatch between the Hessian that the affine clause controls (at the identity field) and the Hessian the proof needs (at u_*): the short terms read only the central box where u_* is the identity, so they agree. (iii) Hidden use of (126) at a coarser level: none; the law of U_h depends only on β_k, k > h. (iv) Non-uniformity in P: the P-cube estimates are uniform in P, and (92) costs exp(A) with A fixed by P_0. None of these attempts succeeded.

### (136), lines 2349-2365. Verdict: HOLDS AFTER CORRECTION, conditional on (126) and on the inputs (91), (92), (95), (96), (104), (105), (109), (111)-(116), (117)-(124). The correction is R1 in section 4: state the reflection covariance of the local block rule on the rectangular tori as an explicit hypothesis (the proof uses it at line 2363).

Statement. Precise. For every sufficiently late fixed m there are C_m, c_m > 0 such that for every scheduled p ≥ P_0 the joint liminf over M_min → ∞, N → ∞ of d_TV is at least 1 − C_m exp(−c_m p). The measure is the two-slab law at level m on the rectangle (p, M_1, M_2, M_3), built with the Wilson law at the common top parameter and the local block maps with the step parameters of the p-cube. A joint liminf covers both iterated orders.

Proof.
- Line 2359: the p-cube step parameters on the reference torus change the augmented law by a factor in exp(±ξ_h), ξ_h ≤ exp(−b_h^4/2). CHECKED from (126) and the count in (130) over the volume P_0^4. The top factor and the first step use the common β_N.
- (119) for the new law with error δ_h^* + 2(exp(ξ_h) − 1): CHECKED (triangle inequality and contraction).
- (122) with threshold exp(−b_h^3): E m_x ≤ C exp(−b_h^4/2 + b_h^3). CHECKED (if TV(P,Q) ≤ δ then Q(|log dP/dQ| > ε) ≤ 4δ/ε).
- (118) with the new forward rule: the reference expectation is taken under "Wilson plus new forward rule" on the reference torus, which is the law of line 2359. CHECKED. I re-derived (118) from lines 2107-2109 (chessboard bound, then the compression of (92)).
- Short range, line 2361: the new interior conditional is within exp(2ξ_h) − 1 of the old one for the same pins and annulus; (92) then moves the mean error to the rectangle. CHECKED.
- Widths w_h = p b_h^{−3/2}: their sum over h > m is at most (2/(g_G log 3)) p b_m^{−1/2} < p/16. CHECKED. The exponent c p b_h^{3/2} beats d_h^4 ≤ exp(C b_h).
- (114) with the reference maps (line 2363): correct, because the mutual information of two raw shells is a property of the Wilson law alone, and the Markov chain "record, shell, shell, rest" holds for any local block rule. CHECKED.
- (105) is a statement about Z(n)/λ_0^n for the Wilson law at β_N (lines 1861-1867). The block maps in its proof are a device. So "(105) concerns just the top" (line 2365) is correct. CHECKED.
- Conclusion: (111) divided by V_s and (113) give limsup α_0 ≤ C exp(Cp − c' p b_m^{3/2}). CHECKED.

(136) is implied by (137) when (137) holds. Its own proof needs (113)-(116), which (137) does not need (line 2437).

## 3. Verdict, result (137) with (138)-(144)

### (137), lines 2370-2376. Verdict: HOLDS AFTER CORRECTION, conditional on (126) and on the inputs (91), (92), (95), (96), (104), (105), (109), the first line of (111), and (117)-(124). The correction is R1 in section 4 (an explicit covariance hypothesis for the rectangular tori). The inequality itself needs no change. I found no failing step inside lines 2368-2534. One step there is asserted and not proved in the scope text: the reflection covariance of the block maps on the rectangle (line 2393; remark R1 in section 4).

Statement. Precise. For every sufficiently late fixed m there are C_m (depending on m and the reference cube) and C (depending on the reference cube only, through (105)) such that for all N > m, all scheduled p ≥ P_0 and all M_1, M_2, M_3 ≥ P_0 that are multiples of four,
1 − d_TV(q, (σ_1)_2 q) ≤ C_m exp(Cp) M_1^{−1/8}.
The measure q is the two-slab law at level m on the rectangle (p, M_1, M_2, M_3): Wilson law at the common top parameter, then the local block maps with the step parameters of the p-cube at that cutoff. σ_1 is the shift by one physical unit in direction 1. The bound is uniform in N, in M_2 and M_3, and needs growth of M_1 only. It is empty unless M_1 > C_m^8 exp(8Cp). There is no limit in the statement, so no order of limits enters.

Hypotheses actually used (collected from lines 2228, 2349, 2370 and the inputs): SU(2); represented histories with S for the reference cube P_0 and for the p-cube, at every N, with β_N^p = β_N^0; the rectangular experiment of line 714 with a covariant local block rule (remark R1); all lengths multiples of four and at least P_0.

Proof, step by step.

(a) Reflection estimate and (139), lines 2389-2409. HOLDS (CHECKED), given reflection positivity of the observations on the rectangle (R1).
- θ_j = T^{2j}θ and θ_j G = −T^{2j} G for G = F − θF. CHECKED.
- On the torus the reflection has the two fixed planes x_1 = j and x_1 = j + M/2. G must sit strictly between them, which is the stated condition on j and M/2 − j. CHECKED.
- The variance identity: the square equals (2/M) Σ_{d=0}^{M/2−1} E[G T^{2d} G]; at most 2(a + R_m + 3) terms are not ≤ 0, each at most 4. CHECKED.
- R is invariant under joint unit translations (q and q' are, so min(q,q') is). Then E_R G is the R-mean of the average, and Cauchy-Schwarz with R ≤ q/α gives the bound. CHECKED.
- The conjugate reflection for q' reduces to the same estimate for F∘σ. The composition of the two reflections is the identity on the first slab and the shift by two units on the second. CHECKED.
- Toy check (ARGUED, a guide only): for a Gaussian ring with covariance cosh(μ(M/2 − d)) and F = X_1, E[G T^{2j}G] is minus a second difference of a convex function, so it is ≤ 0.

(b) (140), lines 2411-2415. HOLDS, conditional on the proof of (104) and on (95).
- The record of one strip, the first shell, the second shell and the rest form a Markov chain for the Wilson law and any local block rule, so I_Q(record; rest) ≤ I(shell_1; shell_2). CHECKED.
- The shell bound C_m p V_⊥ is the argument of (104) with direction 1 as the transfer direction; the transverse volume is then p·M_2·M_3. It uses the reference maps only as a device. CHECKED as an application; (104) itself not re-proved.
- TC_R ≤ log(1/α) + α^{−1}(TC_Q + 1). CHECKED (I re-derived it: compare with the product of Q-marginals, split the log ratio through Q, bound the positive part by 1/α times its Q-mean, the negative part has Q-mean at most 1/e).

(c) (138), lines 2417-2437. HOLDS (CHECKED), given (139) and (140).
- Telescoping: at most K(L+g_0)/2 two-unit shifts, each with support radius at most K(L+g_0)+L, gives ξ. L and g_0 even keeps all displacements even. CHECKED.
- One-link log-ratio bound C_m for q, q', their minimum and all marginals, hence |log density| ≤ C_m·(number of links) for every normalised marginal of R. CHECKED (the factor 1/α does not enter, because the density is normalised and its oscillation is bounded).
- Entropy continuity: |H(f) − H(g)| ≤ (1 + sup|log|)·∫|f − g|. CHECKED.
- Σ_i I(A_i;B_1) ≤ I((A_i);B_1) + TC((A_i)). CHECKED.
- I(A;B) ≤ Σ_s I(A^s;B^s) + TC(combined records) + C_m·(omitted links). CHECKED.
- Exponents: with K, L of order M^{1/8}, ξ is of order α^{−1/2} M^{3/8−1/2} = α^{−1/2} M^{−1/8}; the other terms are M^{−1/8}, α^{−1}M^{−1/8}, M^{−1/8}, M^{−7/8}. CHECKED.
- Attempt to break (c): the law of (X, τ_U X), with U a uniform random translation, is exactly invariant under relative shifts and has extensive mutual information. It does not contradict (138), because it violates the area bound (140): there the information between one strip record and the rest is of volume order. So (140) is the step that excludes shared information of this kind, and the proof uses it at exactly that place. I could not find a law that satisfies (139) and (140) and violates (138).

(d) (141), lines 2444-2448. HOLDS (CHECKED). At most (p/8)d_h time values, d_h^3 fractional positions and C(1+s)^3 colours. Small transverse periods do not hurt the greedy colouring.

(e) (142) for s ≥ 1 and (143), lines 2467-2488. HOLDS, conditional on (117)-(124) as extended at line 2359.
- (143): disjoint initial segments, k|I| distinct interior departures; either half are costly, and (121) applies to their union, or k|I|/(2D') distinct edges with coefficient at most ε_h are active. (121) is stated for arbitrary sets of interior cells (line 2147), so it covers several segments at once. CHECKED.
- Tilt: under Q the levels at and above h are independent of the levels below h−1 given the full U_{h−1}, and dR/dQ is a function of level m ≤ h−1. So the R-law of the upper levels is the Q-law tilted by r(U_{h−1}). CHECKED.
- Identity "TV of the two triples = E_R e_i": the tilt is a function of (Z_*, D_i) because D_i contains every missing U_{h−1} link; the second copy is drawn from Q(· | Z_*). CHECKED.
- Flip: on the complement of E_i the flipped components contain no target cell and no non-interior cell. Unobserved coarse links are inputs of non-interior cells (line 2147, 2199), so the first copy's U_{h−1} is unchanged and the tilt is preserved. The flip is a measure-preserving involution of the untilted experiment, and E_i is flip-invariant. CHECKED.
- Moment: E exp(T_J) ≤ exp((e−1)|J| exp(−c b_h^3 s)) by expansion and (143); the tilt multiplies by at most 1/α; Jensen gives the first line. b_h^3 s = p b_h^{3/2}/2. CHECKED.
- Second line: R ≤ Q/α and (117) with pins Z_* and target D_i; its distance hypothesis holds because s = w_h/2, the opposite window is at distance at least p/4, and batch peers are farther than 20(1+s). CHECKED.

(f) (142) for s < 1, lines 2490-2497. HOLDS, conditional on (118) and the short-range estimate of line 2361. e_i ≤ E_Q[H_i | Z_*, D_i] by the annulus Markov property and conditional Jensen; the same conditional expectation holds under R; the product bound for the H_i is (118) with the new forward rule; exp(x) ≤ 1 + (e−1)x on [0,1]. CHECKED.

(g) (144), lines 2502-2508. HOLDS (CHECKED), given the one-site density bounds exp(±b_h^C) (lines 1490, 1841, not re-proved). The chain-rule identity for the increment, the replacement of the denominator by normalised trial densities, the monotonicity under added conditioning for a kernel that is measurable in the smaller conditioning, the identification of the enlarged conditional with Q(X_i | Z_*, D_i), and D(f‖g) ≤ 4 b^C d_TV(f,g) are all correct.

(h) Summation and conclusion, lines 2510-2530. HOLDS (CHECKED).
- Levels with d_h ≤ M^{1/16}: the log(1/α) cost is C p(1+p)^3 log(1/α) Σ b_h^C d_h^4 ≤ C p(1+p)^3 log(1/α) M^{1/4}(1+log M)^C, and V_s ≥ M.
- Levels with d_h > M^{1/16}: Σ p b_h^C d_h^4 exp(−c p b_h^{3/2}) ≤ C M^{−1}, because b_h ≥ β̄ + (g_G/16) log M and the power 3/2 beats the linear exponent. For small M the constant absorbs the bound.
- First line of (111): −2 log ∫ sqrt(dP_1 dP_2) ≤ D(P'‖P_1) + D(P'‖P_2), with P_1 the Wilson law of the two raw slices, P_2 the product of the R-marginals, P' the R-law. The affinity of the two-slice law with any product law is at most (λ_0^n/Z(n))^{1/2}. CHECKED.
- Result: c exp(−Cp) ≤ C_m p(1+p)^3 M^{−1/8} α^{−1} + C exp(−c' p b_m^{3/2}); for late m the last term is at most half the left side for all p ≥ P_0. CHECKED. The constant C in exp(Cp) comes from (105) and does not depend on the observation level m.

Why the batch device is needed (CHECKED): with only the second line of (142) the error is C α^{−1} exp(−c' p b_m^{3/2}), which does not decay in M and gives only (136). With only the first line the cost (number of batches)·log(1/α) grows like d_h^4 and diverges with N. The split at d_h = M^{1/16} is consistent.

Consistency checks on (137) (ARGUED, guides only).
- If q = q' then (137) fails for large M. So (137) asserts that the two slabs carry position-dependent correlation of extensive total size; this is what (105) supplies, and it is the expected behaviour at a fixed time period.
- A general lower bound α ≥ ½ exp(−D(q‖q')) with D of order V_s·(local divergence) is compatible with a polynomial upper bound in M.
- For a product over sites of correlated pairs, 1 − d_TV decays exponentially in M, far faster than M^{−1/8}. The bound is weak, not suspicious.

Uniformity in the cutoff. Every N-dependent quantity in the proof is one of: a sum over levels h > m of terms that decay faster than geometrically (uniform in N); the top Wilson law, used through (91), (92), (105) with constants that the inputs state uniformly for all large N; the level range d_h ≤ M^{1/16}, which does not depend on N. I found no hidden N-dependence. The uniformity therefore stands or falls with (91), (105) and the reverse estimates behind (117)-(124).

## 4. Remarks and corrections

R1. Covariance on rectangular tori (lines 714, 737, 1848, 1912, 2363, 2393). The scope uses reflection covariance of the multi-step block kernel for an observation set that wraps around the time circle and both transverse circles of a rectangle. The cited clause (RG/History.lean L113-116) is about the full step density on a scheduled cube. It does not formally give covariance for a wrapping set on a rectangle: the kernel sums over frame tags that are shared around each cycle, so its law on a wrapping set is not determined by its laws on sets that embed in a cube ("extension into the original cube", line 737, covers bounded reads only). What is needed is covariance of the local rule on the cover, with a relabelling of tags. From RG/Patch.lean L76-173 and RG/Block.lean L31-67 this looks true: each ingredient is a price, a chord, a uniform average over patch points and coordinate orders, a unique minimiser, or a symmetric weight, and the noise uses price(V Q^{-1}), which is invariant under inversion and conjugation (Gauge/MatrixGroup.lean L161-166). Status: ARGUED by this checker from those definitions; I did not read Lattice/Box.lean (`route`, `Order`) or the draft's (75). The draft asserts it at lines 1848 and 1912. Correction asked for: state "the local block rule is covariant under the signed coordinate maps on the cover" as an explicit hypothesis of the rectangular experiment, next to line 714. This is a hypothesis on an experiment that the draft itself defines. It is not a failing step.

R2. Unit shift only. (136) and (137) are stated and proved for the shift by one physical unit. The brief's variant says "one fixed physical length". The proof of (139) uses only that the shift is a symmetry of the level-m lattice that commutes with joint translations; for a shift by s the two reflections compose to a relative shift by 2s, and the strip argument works when L + g_0 is a multiple of 2s, with constants that depend on s (ARGUED by this checker; not written in the draft).

R3. Normalisation in (128). See the end of section 1. No effect on (126) or later results.

R4. The checkpoint cites (168). That is the period-dependent-top version (line 2853), outside this scope. Within the scope the common-top version is (137).

No other correction. I looked for arithmetic slips in the exponents (M^{−1/8}, M^{1/16}, M^{1/4}, b_h^{3/2}, the widths, the counts (130) and (141)) and found none.

## 5. What the scope establishes as a whole

### 5.1 The statement that the scope supports

Conditional on the inputs of section 0 and on R1, lines 2226-2534 establish this (CHECKED by this checker as a derivation from those inputs; the inputs themselves are not re-proved here).

Let G = SU(2). Fix a scheduled reference cube P_0. Let p ≥ P_0 be scheduled. Suppose that at every cutoff N the histories of the P_0-cube and of the p-cube are represented with S (appendix-A lines 9-21), and that their top parameters are equal, β_N^p = β_N^0 (draft line 2232). On the rectangle with time period p and spatial periods M_1, M_2, M_3 ≥ P_0 (multiples of four) take the Wilson law at β_N and the local block maps with the step parameters of the p-cube (draft lines 714, 2349, 2370). Then for every sufficiently late fixed level m there are C_m and C with

1 − d_TV(q, (σ_1)_2 q) ≤ C_m exp(Cp) M_1^{−1/8} for all N > m,

where q is the law of the two full slabs at level m and σ_1 is the shift by one physical unit (draft lines 2370-2375).

Two side statements come with it.
- (126), draft lines 2232-2237: under the same hypotheses the step parameters of the two cubes differ by at most exp(−b_h^4) at late levels, uniformly in P and N. This is what allows the p-cube's own step parameters.
- With the step parameters of the reference cube on every rectangle (the convention of (125), draft lines 2205 and 2370), (126) is not needed. Then only the reference cube must be represented, and p need not be scheduled. This is the version with the fewest hypotheses (ARGUED by this checker from the structure of the proof: lines 2359-2361 are the only place where the p-cube enters).

### 5.2 Which readings of the brief's variant are refuted

The variant is BRIEF.txt line 19: shift by one fixed physical length, spatial periods to infinity before the conclusion. The brief does not define the field on a rectangular torus. Every answer to the variant therefore needs an extension. The draft's extension is at line 714: same Wilson weight, same local block maps, all parameters frozen while the spatial periods vary.

Order of limits. (137) is a bound at finite M_1 and N, uniform in N. So, under the hypotheses of 5.1:

| Reading | What (137) gives | Refuted? |
|---|---|---|
| Space first: M_1 → ∞ at fixed N and p, then N → ∞ | d_TV → 1 at each N | Yes |
| Cutoff first: N → ∞ at fixed M and p, then M_1 → ∞ | liminf_N d_TV ≥ 1 − C_m exp(Cp) M_1^{−1/8} → 1 | Yes |
| Joint limit in (M_1, N), p fixed | d_TV → 1 | Yes |
| Any of the above, then p → ∞ through the schedule | the limit is 1 for every scheduled p ≥ P_0, so no bound exp(−κp) holds | Yes |
| p → ∞ together with M_1 ≥ exp(C′p), C′ > 8C | d_TV → 1 (draft line 2376) | Yes |
| M_1 at most polynomial in p, including M_1 = p | the bound exceeds 1 for large p | No statement |

Only M_1, the period in the direction of the shift, has to grow. M_2 and M_3 may stay at P_0.

Coupling schedule.
- Covered: one top parameter common to the periods at each N. The literal calendar value b_N of BRIEF.txt line 10 is such a choice. Step parameters: the p-cube's own ((136), (137)) or the reference cube's ((125), remark at line 2370).
- Not covered by this scope: a top parameter that depends on the period. That is what the Lean clause `starts` allows (RG/History.lean L228, with `reaches` at L230). The draft treats it in (145)-(168) (lines 2535-2853), which I did not check.

Other limits of the result.
- Level: every sufficiently late fixed m. Nothing for early levels. BRIEF.txt line 11 asks for m_* "large but constant", so the levels the brief asks about are covered. A target reading that allows a small m_* is not refuted.
- Shift: one physical unit. Other fixed lengths are not written (R2).
- Existence: the result says that every pair of represented histories with S and a common top fails the variant. Neither the draft nor the cited Lean source shows that such histories exist (`Selected` is a hypothesis structure; draft line 19: "No existence proof of the history is being invoked here"). If none exists the statement is empty.
- Extension: the result is for the draft's rectangular extension, with the covariance of R1.

### 5.3 The main half-period cube statement

The scope says nothing about the target of BRIEF.txt lines 11-17 (cube of side P, shift by P/2, limsup over N).
- At M_1 = p the right side of (137) is C_m exp(Cp) p^{−1/8}, which is above 1 for large p.
- The mechanism is a comparison of two extensive quantities at a fixed time period: the lower bound c V_s exp(−Cp) of (105) against the information that an almost shift-invariant common part can carry, C_m p V_s α^{−1} M^{−1/8} by (138). On the cube V_s = p^3 and the first quantity tends to zero. No contradiction arises (CHECKED: this is the arithmetic of line 2526 with M = p).
- The shift on the cube is P/2. The reflection estimate (139) moves the second slab by two units at a cost C_m sqrt((1+a)/(αM)) per step. It gives nothing for a shift of order M.

So the scope neither supports nor weakens the cube statement. It shows only that the variant is not a route to a positive answer under the common-top schedule.

### 5.4 Comparison with the author's own scope statements

| Draft | Author's statement | This check |
|---|---|---|
| line 19 | `starts` uses β_{N,p,N}; equality to b_N is not in that clause; no existence proof is invoked | Agrees with RG/History.lean L228-230 (CHECKED) |
| line 714 | the rectangular experiment is an interpretation; no representation theorem on rectangles is presumed | Accurate. The scope uses representations on cubes only. It does use covariance of the block rule on rectangles (R1), which line 714 does not state |
| line 2223 | a fixed top with reference step parameters is what (125) covers; none of these estimates concerns an equal-period cube | Accurate |
| line 2228 | "PROVED for the selected histories with S and a common top parameter" | Accurate as a conditional statement. A common top is an extra hypothesis relative to `Selected`. The scope does not use `reaches` or `path_shared` (CHECKED for lines 2226-2534 only; I cannot speak for the inputs) |
| line 2237 | (126) is a stability statement for the parameters of the given representations | Accurate |
| line 2357 | the cutoff-first variant fails "for this choice of rectangular extension under the literal top specification" | Accurate, with the conditions of 5.2 |
| line 2365 | the proof of (113) gives nothing on cubes | Accurate |
| line 2376 | (137) disproves exponential forgetting in the fixed-unit-shift, infinite-space variant, literal top, in either order or jointly; M ≥ exp(C′p) suffices as p → ∞ | Accurate given (137). This sentence leaves out three conditions that the draft states elsewhere: the choice of rectangular extension (line 2357), late fixed m (line 2370), and existence of the represented histories (line 19). A final statement should carry them |
| line 2532 | no spatial Gibbs rule and no exchange of limits is used; no subexponential lower bound on the cube | Accurate (CHECKED: (137) is a finite-volume inequality; the only limit statements, (113)-(116), are bypassed, line 2437) |
| checkpoint line 5 | cites (168): the same bound with period-specific top, M_i ≥ p, constants independent of p | Outside this scope. Within the scope the bound is (137), with common top and the factor exp(Cp) |
| checkpoint line 9 | the equal-period cube is still open | Consistent with 5.3 |

The "PROVED" labels at lines 2228, 2241, 2268, 2284, 2349, 2370, 2382, 2442, 2502 and 2532 mark proofs that are complete relative to what they cite. They rest on earlier results that this check did not re-prove, and on R1. I found no place in the scope where the author claims more than the proof gives.

## 6. Answer to the brief's question on (137)

Question: does 1 − d_TV ≤ C_m exp(Cp) M^{−1/8} really hold, uniformly in the cutoff, with the stated hypotheses (the S schedule condition and the common literal top coupling)?

Answer: I could not break it. Every step in lines 2368-2534 checks (section 3). The inequality holds if the following hold.
1. The inputs, with the uniformity in N that they state: (91) and (92) (pressure bound and transfer at the reference cube), (95), (96), (104) (near kernel and the shell information bound), (105) (extensive lower bound with constants independent of the four lengths and of N), (109) (Hellinger step), (117)-(124) (exchange estimate), and behind them (13), (17), (30), (74), (84), (86)-(90).
2. (126), if the p-cube's step parameters are used. I checked (126) in full and found no failing step (section 2).
3. R1: the local block rule on the rectangle is covariant under reflection in the shift direction.
4. The hypotheses: SU(2); represented histories with S on the reference cube and on the p-cube; one top parameter for both at each N; m sufficiently late. The header at line 2370 names only "S with common top parameter as in (136)". The other hypotheses come in through (136) and its inputs.

Why the bound is uniform in the cutoff (CHECKED): the cutoff enters lines 2368-2534 in three ways. (i) Sums over the levels h from m+1 to N. Each has terms that decay faster than geometrically, and line 2522 uses no upper bound on N. (ii) The top Wilson law, through (91), (92), (105), whose constants are stated for all large N. (iii) The split of the levels at d_h = M^{1/16}, which does not involve N. The device that makes (i) work is the batch estimate (142): its first line costs log(1/α) once for a batch and not once for a site, and its second line costs 1/α only at levels where the sum is already below 1/M. I re-derived both lines, the tilt argument at lines 2474-2481, and the summation at lines 2510-2530.

What would falsify (137) (ARGUED): a failure of the area bound (140), or of the lower bound (105), on rectangles with M_1 much larger than p. Both are inputs from (104)-(105), outside this scope. A law with volume-order shared information between one strip and the rest would defeat (138). An example is a second slab that is a copy of the first, moved by a uniform random translation: it is exactly invariant under relative shifts and has extensive mutual information. The proof excludes such laws only through (140).

## 7. Table: statement and verdict for each numbered result in the scope

"Precise" means that quantifiers, constants, measure and uniformity can be read from the statement and its header. Every HOLDS is conditional on the inputs named (not re-proved here) and on the hypotheses of 5.1.

| Result | Lines | Statement precise? | Verdict | Inputs it rests on |
|---|---|---|---|---|
| (126) | 2232-2237 | Yes. Uniform in P and N; late h ≤ N; needs β_N^P = β_N^0 | HOLDS | (127)-(135) |
| (127) | 2241-2246 | Definition. r is a fixed power of b; unwrapped chart | (definition) | none |
| (128) | 2248-2263 | Yes. At the identity field, either cube, late h | HOLDS | Lean clauses of section 1; path and regular bounds of (18) |
| (129) | 2268-2279 | Mostly. The event and u_* are defined in the proof text (2275-2277). Uniformity of o_h(1) in P and N is implied, not written | HOLDS | (13), (30) in the stronger form of line 2275, repair lemma (lines 339-354) |
| (130) | 2284-2289 | Yes. C_1 depends on the size of the bounded physical region | HOLDS | RG/Block.lean L44-67 |
| (131) | 2301-2306 | Yes. Reference cube, mean over the reference law | HOLDS | anchored (17) (line 555, 2299); (96) with (74) |
| (132) | 2308-2313 | Yes. Larger cube with its own parameters; reference kernels as fixed functions | HOLDS | (91), (92), (130) |
| (133) | 2319-2325 | Yes. Uniform in the A-assignment, almost every z, derivative orders 1 and 2 | HOLDS | (130) |
| (134) | 2328-2335 | Yes. An existence statement: one z and two extensions, with probability tending to one | HOLDS | (129), (131), (132), line 2313 |
| (135) | 2339-2344 | Yes | HOLDS | (128), (129), (133), (134) |
| (136) | 2349-2356 | Yes. Joint liminf in M_min and N; late fixed m; scheduled p ≥ P_0; common top | HOLDS AFTER CORRECTION (R1) | (126), (105), (111)-(116), (117)-(124), (91), (92) |
| (137) | 2370-2375 | Yes. No limit; uniform in N > m and in the lengths; C_m depends on m, C does not (from (105)) | HOLDS AFTER CORRECTION (R1) | (138), (142)-(144), (105), (109), first line of (111) |
| (138) | 2382-2437 | Yes. Bounded M is covered by a larger constant (line 2387) | HOLDS | (139), (140) |
| (139) | 2389-2409 | Yes. F bounded by 1, reads first coordinates in [−a, a], 1 ≤ a < M/8, both slabs | HOLDS given R1 | cut argument of (8), lines 183-189 |
| (140) | 2411-2415 | Yes. Any J strips with gap g_0; also for one observation alone | HOLDS | (95), proof of (104), comparison before (115) (lines 2030-2035) |
| (141) | 2444-2448 | Yes | HOLDS | none |
| (142) | 2456-2497 | Yes. Per batch; constants independent of h, p, M, N | HOLDS | (117)-(124) as extended at lines 2359-2361; (118); (143) |
| (143) | 2467-2472 | Yes. Uniform over subsets I of the batch; untilted two-copy experiment, averaged over the pins | HOLDS | (121), (124) |
| (144) | 2502-2508 | Yes. Sum over both sides | HOLDS | one-site density bounds, lines 1490 and 1841 |

RESULT: No failing step found in lines 2226-2534. (126) with (127)-(135): HOLDS. (136): HOLDS AFTER CORRECTION (also a corollary of (137)). (137) with (138)-(144): HOLDS AFTER CORRECTION, that is 1 − d_TV ≤ C_m exp(Cp) M_1^{−1/8} uniformly in N > m and in M_2, M_3; (138), (140)-(144) HOLD; (139) HOLDS given the correction. The one correction, which is also the first unproved step in the scope: line 2393 (and 2363) asserts reflection covariance of the block maps on the rectangular tori "by the patch symmetries", while the cited Lean clause (RG/History.lean L113-116) is stated for scheduled cubes only; state it as an explicit hypothesis of the rectangular experiment of line 714 (it looks true from RG/Patch.lean and RG/Block.lean; ARGUED, not proved). All verdicts are conditional on inputs not re-proved here: (13), (17) anchored form, (30), the repair lemma, (74), (84), (86)-(90), (91), (92), (95), (96), (104), (105), (109), (117)-(124); and on the hypotheses SU(2), represented histories with S on the reference cube and the p-cube, one common top parameter at each N (not a clause of the Lean `Selected`, RG/History.lean L228; existence of such histories is not shown), and sufficiently late fixed m. The scope establishes: for the common-top (literal calendar) schedule and the draft's rectangular extension, the fixed-unit-shift, infinite-space variant fails at every sufficiently late fixed level in every order of the spatial and cutoff limits (d_TV → 1 as M_1 → ∞ at each fixed scheduled p, and jointly with p when M_1 ≥ exp(C′p)); it does not cover a period-dependent top (the draft's (145)-(168), not checked here), early levels, or shifts other than one unit; it says nothing about the half-period cube statement (the bound is vacuous at M_1 = p), which matches the author's own statements at lines 2223, 2365, 2376 and 2532. No Lean job and no numerical job was run; nothing in the scope uses an exact finite computation. Not an audit.
