# Check 2517 — the one top-effort check of row 2516 (text R of the row 2514 plan)

Checker: Claude Fable 5.2 (laptop session, max effort). I am not the author of INPUT.
INPUT: LANE/library/plan-2514-R-astra63.md (row 2516, gpt-6.3-astra at max effort; 552 lines; cited below as INPUT:line).
BRIEF: LANE/committee-Y/BRIEF-2516.txt. PLAN: LANE/library/next-plan-2514-astra63.md (row 2514).
Task text: LANE/committee-Y/BRIEF-2517.txt (the plan's text C, unchanged). Order-table line for this check (PLAN:64): "Test the claimed bound, especially its sign, phase and cost in trace weight."
LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030. N = the November release, lean/YangMills (statements read, not replayed).

Status of this file: COMPLETE. The final line begins "RESULT:".

## 0. Method of this check

1. I derived the load-bearing steps myself before I read the earlier verdicts (the row 2515 check, the lead's rerun logs). Each derivation is given in section 4 next to its verdict.
2. I rebuilt every finite computation that a proof step uses in the Lean 4.36.0 kernel, in my own file, from my own statements and data paths (section 11). I did not re-run the author's four Lean files. The lead did (row 2516); that is a reproduction.
3. I tested the author's controls and the new obstruction (22) at their actual quantifiers (sections 6 and 7).
4. Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line). A verdict "HOLD — CHECKED (this checker)" means: I read the argument line by line, wrote my own derivation of each step, and found no failing step. It is one check by one model. It is not an audit.
5. Floating-point runs are guides only (section 12). No verdict rests on one.

## 1. Verdict in brief

**R stays OPEN. INPUT claims no proof of R and no weakening, and I confirm both.** I found no failing step in anything INPUT labels PROVED.

| Verdict | Count | Items (section 4) |
|---|---|---|
| HOLD | 34 | C1–C34 |
| FAIL | 0 | none |
| OPEN | 4 | O1: R, in the equivalent form (24). O2: the spectral reading V on the selected Wilson phase (assumed, not derived from N). O3: the short-distance input U with PLAN's single-arm estimate (conditional input, checked once by row 2515, not re-derived here). O4: Q and T (inherited; INPUT does not use them). |

- **First unproved step: (24), INPUT:449–455. It is equivalent to R in both directions under V (C25). It is a restatement, not a weakening.**
- **Corrections: none.** No estimate changes. Four minor notes are in section 13 (a unit slip in one of the author's Lean lines; an unneeded branch; one hypothesis stronger than needed; one cited reason that needs one more cited line).
- New proved inputs, each at its own scope (section 8.3): (2), (3); (4), (8) conditional on U and V; (10)–(21) on the fine tail of the running family; (22) at every coupling on finite SU(2) tori. None of them is consumed by a proof of R. None is at a named coupling in the band, except the negative statement (22) and trivial ones (section 9.3).
- No estimate of sections 4–6 of INPUT separates the 4D SU(2) Wilson vacuum from the controls (section 6). The only statement that fails on a control and is wanted on Wilson is (24) itself.
- PLAN triggers (section 9): no K1 against R, no K2. Four method failures at exact scopes. The remainder is open with no failed step. Rule 13 (c) as written applies after two rounds; I flag one scope question on it. PLAN rule 3: nothing moves. PLAN rule 6: I find no earned repair on this return.

## 2. Sources read, and what I did not verify

Read in full: INPUT (twice, the second time against line numbers); BRIEF-2516; BRIEF-2517; the author's four Lean files, run.zsh and checkpoint.md in LANE/ym4d-plan-2514/R-2516/; PLAN lines 34–72 and 177–194 (targets, order table, return rules) and 206–460 (input U, the single-arm statement, V, the one-sided comparison, the conditional detector with Q, the short-distance sign test and PLAN's own open step); FINISH.md rules 12–14 and the yardstick (lines 69–73), the lead's kill-kind note at line 75, rows 2269, 2337, 2340, 2491, 2499–2517; library/test-registry.md line T-06; the row 2515 check lines 44–60 and 200–212, and the row 2499 check lines 183–204 (both after my own derivations); library/next-plan-astra63.md:425–442 (the coexistence twins).

N statements read (file:line, statements only): Phases.lean:13–48; CorrelationHierarchy.lean:10–50, 64–88, 114–143, 177–197; LatticeFields.lean:20–27, 49–54, 64–66, 77–83; WilsonLattice.lean:11–33, 44–47, 70–77; CutoffTrajectory.lean:26–39; PerturbativeMatching.lean:17–59; FiniteVolume.lean:33–42; Existence.lean:20–37; StressTensor.lean:59–92; FreeFields.lean (full); ScalingLimits.lean:85–140; PhysicalOPE/FusionTree.lean (full), Tree.lean:28–66, SingleCluster.lean:10–29; PerturbativeMatching/Measurement.lean:21–50, Correlations.lean:31–46, OperatorProducts.lean:17–60, NativeLattice.lean:12–36; Wightman.lean:222–280; VacuumReconstruction.lean:88–150. Sibling YM files for (16): Source/Insertion.lean:77–89, Work/D01.lean:92–94, Lattice/Scale.lean:108, RG/History.lean:70–74, Labels/Reference.lean:58–61, Source/Local.lean:85–106.

Not verified (stated so that nobody reads more into this check):

1. No proof inside the release was replayed (the brief forbids it). Every use of N is a use of its statements as INPUT reads them. I compared those readings with the statement text.
2. Y/Work/D01 (the coordinate bound behind (16)) is CITED only.
3. PLAN's single-arm estimate (PLAN:216–271, eq. (1)) is CITED with its one check (row 2515, Claude Opus 5.5, "HOLD, conditional on U"). I did not re-derive it.
4. V is an assumption. I did not derive it from N's per-phase Wightman data.
5. The kernel checked finite algebra only. All limits, probability arguments and the operator-product bounds are written arguments.
6. Q and T are not addressed by INPUT and not by this check.
7. INPUT:550 says the author read a staged outside thread "for context". No step of INPUT cites it as an input, and I did not read it.

## 3. Witness fingerprint and scales (PLAN rule 2)

| Field | Value in INPUT | Checked against |
|---|---|---|
| Group and action | SU(2), defining representation, n = 2. Wilson weight exp(−β Σ_p H_p), H_p = 1 − ReTr(U_p)/n = ½‖I − U_p‖², ‖B‖² = Tr(B*B)/n, normalized Haar, no twist (INPUT:163–167). | WilsonLattice.lean:25–33 (wilsonEnergy = Σ(1 − ReTr/(n+1)), n+1 the matrix size; product Haar prior; density exp(−β·energy) for real β). |
| Scope of each lemma in the group | (10)–(17), (20), (21): any compact Lie group in a faithful unitary representation, d_G > 0. (18), (19): finite centre. Loop reading INPUT:334–336 and (22): SU(2) only. (2)–(8): N's hierarchy for the fixed run. | section 4 |
| Normalization | Z_AB(t) = lim_L (2π)^-3 ∫ exp(−|x|²/2L²) ⟨A(x,t)B(0)⟩_c d³x; M_T f = (log T)^-1 ∫_1^T t⁴ f dt; V_ij = (π²/2) r⁴ log²(1/r) [U_i − U_j]; q_r real, → 1. | BRIEF-2516:23–27; INPUT:34, 86–90 |
| Trajectory | N's cutoff trajectory: bare β in [center/2, 2·center], center = reference + 2·oneLoop·log m. INPUT uses only c_0 log m ≤ β ≤ C_0 log m, m = 1/a. | CutoffTrajectory.lean:26, 37–39 |
| Periods | Hypercubic tori, side = period × m links, 4 ∣ period, any strictly increasing period sequence. INPUT needs: four even sides, each ≥ m links (in fact only the fit of the boxes and (1/V + 3/L_4) log β bounded). | CutoffTrajectory.lean:35 (periodFour); WilsonLattice.lean:11, 45–46 (side = period × denominator) |
| Extraction | One MatchedRun and its MatchedRefinement; tokens are N's native lattice family (for (16)). | PerturbativeMatching.lean:20–53 (refinement for every strictly increasing period sequence); NativeLattice.lean:12–36 |
| Hierarchy, character | The refinement's hierarchy; the selected character. (2) is proved for every character. | Phases.lean:43–48; CorrelationHierarchy.lean:117–143 |
| Implementing tensor | N's Ward stress J; X = J_11 − J_22, Y_i = J_ii − J_44, D = centered four-diagonal trace. The only scalar realization is the pair product in V_ij (through U). | StressTensor.lean:59–92 |
| Limit order | mesh (m → ∞) at a fixed large period → period → train spacing → concentration of the filter → spatial discretization and truncation → L → ∞ → time quadrature → T → ∞ (INPUT:439–440). For (8): L = t^(5/2), r = (1+t)^-10, t large. | WilsonLattice.lean:70–77 (mesh limit at each fixed volume, then the volume limit); INPUT:132 |
| Additional assumptions | V (PLAN:278–283); U through PLAN's single-arm estimate; N's operator-product tree laws; D01 for (16), or polynomial boundedness of tokens as a separate input. Q and T not used. | INPUT:19–24, 41, 96, 302 |

Named scale of the Wilson lemmas: spatial boxes of side in [w, 2w] links with w → ∞ and w⁵ = o(log m), for example w = ⌊(log m)^(1/6)⌋; time collars and strips of D = ⌈√m⌉ steps; centre neighbourhood of radius h → ∞, h = o(w). In physical units w/m, D/m and h/m tend to zero. So (10)–(21) are statements at vanishing physical scale along β ≍ log m. They hold "on the fine tail": the thresholds and constants are not explicit.

## 4. Claim register

Format: claim (INPUT lines) — verdict — label. Then my derivation or the decisive point, the exact hypotheses, and the strongest surviving statement when it differs from INPUT's. Kernel theorems are in my file `Check2517.lean` (section 11). Notation: d = Z_DD, x = Z_XX, K = Z_{Y1Y2}.

### 4.1 Question, scale, first test (INPUT:7–41)

**C1. "Suppression of one averaged stress channel cannot by itself give a lower spectral edge for all states" (INPUT:7). HOLD — CHECKED (this checker).** Under V take dρ_2 = 1_(0,1) s^ε ds, dρ_0 = 0. Then d = 0 and x(t) ≤ C t^(−5−2ε), so R holds with c = 0 and T holds, and the support reaches zero. So R, even with T, gives a gap only through a further premise on the whole space (PLAN's Q). This is a statement about measures. It claims nothing about implementing charges.

**C2. Rest algebra, target (1), cheap falsifier (INPUT:19–39). HOLD under V — CHECKED (this checker); finite algebra in the kernel.**
Derivation. With time entries zero at rest (conservation), a spatial symmetric Q gives the rest form tr Q_1 tr Q_2 ρ_0 + (tr Q_1Q_2 − tr Q_1 tr Q_2/3) ρ_2, with the factor s², the wave e^(−t√s) and the measure 1/(2√s) at zero momentum. D ↔ Q = I gives 9ρ_0, so d = (9/2)∫ s^(3/2) e^(−t√s) dρ_0. X ↔ diag(1,−1,0) gives 2ρ_2, so x = ∫ s^(3/2) e^(−t√s) dρ_2. Y_i ↔ e_i e_iᵗ gives Z_{YiYi} = d/9 + x/3 and K = d/9 − x/6. The matrix is (d/9)11ᵗ + (x/2)(I − 11ᵗ/3); its all-ones form is d and its first-difference form is x (`rest_entries`, `rest_sums`, `falsifier_signs`).
Target. R at c says M_T(d/9 − x/6 + c d) ≥ −o(1). Multiply by −6: limsup M_T(x − A d) ≤ 0 with A = 2/3 + 6c (`allowance_grid`, `allowance_all`). The direction is right: shear weight x ≥ 0 enters K with a minus sign, trace weight d ≥ 0 with a plus sign, and c ≥ 0 is one constant independent of T.
Examples. dρ_2 = ds, ρ_0 = 0: x = 2 t^-5 ∫ u⁴ e^-u du = 48 t^-5, M_T x = 48 for every T > 1, d = 0, so (1) fails for every A. A gapped measure passes (exponential decay). The soft tail of C1 passes. dρ_0 = ds, ρ_2 = 0: d = 216 t^-5, x = 0, R holds with c = 0 while M_T d = 216. This last example is the G2 test: R asks for no control of the trace channel.
Point bound. For separation w ≥ 1 along time, the integrand is at most C E³ e^(−wE) ≤ C w^-3 e^(−wE/2), and 2E ≥ |k| + √s gives ∫ d³k e^(−w|k|/4) = C w^-3 and a bounded mass integral for measures finite near zero with polynomial growth. So all stress entries are at most C w^-6. The null term has density O(|k|³) at k = 0 and gives nothing at zero momentum.
Hypotheses: V exactly as INPUT:19–24 (no atom at the origin, both measures finite near zero, polynomial growth, optional null term). Surviving statement: as INPUT.

**C3. Why R matters; Q and the trace assertion are not used (INPUT:41). HOLD as a conditional statement — CITED (PLAN:339–411), CHECKED (this checker) for the logic only.** If a gapless vacuum forces liminf M_T x > 0 (this needs Q), then (1) and liminf M_T d = 0 contradict it: on the subsequence where M_T d → 0, (1) gives M_T x → 0. R must hold on every late T for this; a favourable subsequence of R would not combine with T's subsequence. INPUT keeps the liminf over all T throughout.

### 4.2 Reflection positivity and the equal-arm estimate (INPUT:45–154)

**C4. (2): separated reflection positivity in every character (INPUT:45–68). HOLD given N — CHECKED (this checker).**
Derivation. (a) Finite lattice, even time side: condition on the spatial links of the two fixed rows. The two halves are conditionally independent and are mirror images under LatticeFields.lean:20–27, 64–66 (the reflection law for tokens). So E[F·ΘF] = E|E[F | rows]|² ≥ 0. This needs no sign of β. N's tori have 4 ∣ period, so the time side is even. (b) Limits: mesh at fixed period, then periods (WilsonLattice.lean:70–77). This gives (2) for the unselected table. (c) Selection: Phases.lean:45–48 says that the unselected reading of a train converges to ∫ ∏_j (signature or its conjugate) dμ. For F and a polynomial P of signatures realized by a remote train, positivity of the unselected table on F·P_n′ gives ∫ |P(χ)|² ⟨(ΘF)F⟩_χ dμ ≥ 0. The signatures separate characters (Phases.lean:44), the algebra contains constants and conjugates, and the character space is compact, so Stone–Weierstrass gives ∫ φ ⟨(ΘF)F⟩_χ dμ ≥ 0 for every continuous φ ≥ 0. Continuity in χ and full support (CorrelationHierarchy.lean:125, 131–132) then give ⟨(ΘF)F⟩_χ real and ≥ 0 at every χ.
Hypotheses: N's Law (separates, trains), mixture, characterContinuity, fullSupport, the token reflection law. The odd-period branch (INPUT:55–59) is the standard link-reflection argument with the positive-definite kernel exp(β ReTr(UV*)/n), β ≥ 0. I read it and found no defect, but N's tori never need it (note 2 in section 13).

**C5. (3): monotone decay and the Cauchy–Schwarz bound (INPUT:70–80). HOLD — CHECKED (this checker).** (2) and time translation give g_B((s+t)/2)² ≤ g_B(s) g_B(t). g_B is bounded on late half-lines: rotate by a fixed generic rotation so that all time gaps are at least a fixed positive number, then use VacuumReconstruction.lean:119–124 (sliceGrowth: a bound K·gap^-m uniform in all positions) with covariance and permutation symmetry. If g_B(w) > g_B(u) > 0 for some w > u, the midpoint inequality on u, w, 2w − u, … gives ratios at least g_B(w)/g_B(u) > 1 at every step, so geometric growth; this contradicts boundedness. A zero propagates forward by the same inequality. The mixed bound is Cauchy–Schwarz across a plane at distances at least u/2 and v/2, with spatial translation invariance and the monotonicity.

**C6. (4): the equal-arm norm estimate, with (5), (6), (7) and a real q_r (INPUT:84–128). HOLD, conditional on U through PLAN's single-arm estimate and on N's operator-product laws — CHECKED (this checker); exponents in the kernel.**
Statement: g_{V_ij(r) − q_r S_ij}(w) ≤ C_α r^(2α) for every α < 1, small r, every pair of axes, every w ≥ 1.
Derivation, step by step.
(i) Real q. The mixed entry ⟨V_ij(0) S_ij(w_0 e_4)⟩ is real: (2) makes the Gram Hermitian, and time reflection with permutation symmetry exchanges the two orders, because V_ij and S_ij are each invariant under reflection of their own time offsets. ⟨S_ij S_ij⟩(w_0) > 0 for small fixed w_0 by the free limit: the face covariance on the time axis is diagonal with entries ∓1/π² (`maxwell_time_axis`), S_ij has four face coefficients of modulus one, and the Wick sum is 8 dim g/π⁴ (`maxwell_unit_time`). So Im q(r) is bounded by the single-arm error, and q_r = Re q(r) serves.
(ii) (5). Finitely many frozen spectator tests detect the grade-H space: FreeFields.lean:108–110 (detected) on the finite-dimensional free sector, carried to the physical fields by the frame (ScalingLimits.lean:92) and the mixed limit at one small fixed radius (ScalingLimits.lean:111–114), where a maximal minor stays nonzero. Against each test, P_H − V costs r^(H−3−ε) (CorrelationHierarchy.lean:84–88 with the factor r⁴ log²) and V − q_r S costs r^(1−ε) log² (single-arm input). So the coordinate vector of P_H − q_r S is O(r^(1−ε)).
(iii) (6). With root radius u = r^δ and pair radius r, FusionTree.lean:23–26, 42–49 give the root remainder u^(h+1−8n−4l) (r/u)^(−8n) up to logs. The normalization returns r⁴ per pair, which gives r^(−4n) u^(−4l) u^(h+1). The error from replacing coefficients by iterated ones carries the cutoff gain (r/u)^(H+1) (FusionTree.lean:39–41; the gain is defined at Tree.lean:44–45 as the sum over branches of ratio^(D+1)). Both laws hold for root radius u → 0 and ratios below a fixed β < 1 (FusionTree.lean:16–19, 37, 46); here the ratio is r^(1−δ) → 0. The spectator set may be empty (the compact set is a point).
(iv) (7). For child grades j, k the normalized coefficients are r^(j−4), r^(k−4) up to logs (SingleCluster.lean:17–21, or CorrelationHierarchy.lean:81–83 with an ε), and the ordinary remainder at root cutoff h is u^(h+1−j−k); for two pairs the product is r^-8 u^(h+1) (r/u)^(j+k).
(v) Exponents. δ(h+1) > 12 and (1−δ)(H+1) > 12 with 4n + 4lδ ≤ 8 give exponents above 4 > 3 in both terms (`tree_margins`). So replacing each V by P_H costs O(r³) in each whole moment.
(vi) After cancellation. The part of P_H − q_r S through grade four is r^(1−ε); grade j ≥ 5 is r^(j−4−ε); two fixed fields of grades j, k at separation u cost u^(−j−k−ε) (CorrelationHierarchy.lean:81–88 at cutoff zero). The square of r^(1−ε)u^-4 + Σ_j r^(j−4−ε)u^-j is r^(2(1−5δ)−…) at worst (`grade_margin`). With 1 − 5δ > α this is O(r^(2α)). Example δ = 1/64, H = 13, h = 768, α = 9/10: 769/64 > 12, 882/64 > 12, 59/64 > 9/10 (`tree_example`).
(vii) Reach w ≥ 1 from w = u by the monotonicity in (3); this needs u > r, which holds.
Hypotheses: U as PLAN:210 states it (one simple adjoint colour form, signed-axis equivariance, anomaly normalization); PLAN eq. (1); N's SeparatedNestedPowerLog, OperatorProductExpansion, AllRadii.Laws, FreeFields.detected. The constant depends on α and on the frozen spectators. Surviving statement: as INPUT. There is no factor from the clearance of a second arm; that is the new content relative to PLAN's one-sided comparison.

**C7. (8): the window L = t^(5/2), r = (1+t)^-10 (INPUT:132–147). HOLD given (4) and V — CHECKED (this checker); exponents in the kernel.** With φ = κ·N(0, L²/2), κ² = (2π)^-3 (2πL²)^(3/2), one has φ*φ = (2π)^-3 exp(−|x|²/2L²) and (∫φ)² = C L³. Four errors: Gaussian tail of the stress part C L^-2 ∫|z|²(t²+|z|²)^-3 d³z = C L^-2/t = t^-6; diagonal error C L³ r^(2α) = t^(−21/2); mixed C L^(3/2) r^α t^(−3/2) = t^(−27/4); cross pairings L³ r⁸ log⁴ t^-12 = o(t^-6). The within-arm disconnected product cancels exactly by covariance (the two orientations have the same ⟨DD⟩(r)). In quarter units of the exponent: −24, −42, −27, −338 (`window_exponents`). t⁴·t^-6 is integrable, so the error contributes o(1) to M_T at every late endpoint. At L = t² the first error is t^-5 and is not negligible after the logarithmic mean; INPUT says so. Second line: Y_1 − Y_2 = X.

**C8. Exact comparison: K may be replaced by W_12 (INPUT:149–154). HOLD — CHECKED (this checker); kernel. It is an equivalence, not progress.** With B = d/9 ≥ 0, N = x/6 ≥ 0 and v = q_r² ∈ [1/2, 2], the two inequalities are (v − 1/2)B + (2 − v)N ≥ 0 and (4 − 2v)B + (2v − 1)N ≥ 0 (`comparison_identity_all`, `comparison_all`). Consequences: R with K and c implies R with W_12 and c′ = 2c + 1/6; R with W_12 and c′ implies R with K and c = 2c′ + 1/3. One finite constant survives in both directions. INPUT:154 says "neither a weakening nor a solution". I agree.

### 4.3 The Wilson conditional estimates (INPUT:158–309)

Common hypotheses for C9–C22, except C12 (deterministic) and C18 (a statement about functions): a compact Lie group in a faithful unitary representation, d_G > 0; a 4D torus with four even sides; β in a window c_0 log m ≤ β ≤ C_0 log m with (1/V + 3/L_4) log β bounded; box side w with w → ∞ and w⁵ = o(log m); m beyond a threshold that is not explicit ("fine tail"). Constants depend on the group, the representation and c_0, C_0. C17 and C19 need a finite centre in addition. C15 is specific to the November tokens; on any other law read "polynomially bounded marks" in its place.

**C9. (10): conditional decoupling through box interiors (INPUT:162–181, 270–279). HOLD — CHECKED (this checker); sign-chain algebra in the kernel.**
Statement: E_π |Cov(A, B | S)| ≤ C M_A M_B n_* Σ_i [e^(−c D_i w³) + exp(−c D_i e^(−C w⁵))] for bounded gauge-invariant marks in two time windows with empty arcs D_1, D_2 ≥ 4, where S is the history of all links in the partition faces.
Derivation. (a) Every plaquette uses hidden links of at most one box, so the boxes are independent given S. (b) Replica identity 2 Cov(A,B|S) = E[(A¹−A²)(B¹−B²)|S]. (c) In one box, use the aligned frames of C12 and the row-exchange group of C13. The orbit average over the 2^(L_4) label patterns is exact: for a finite group acting by reference-measure-preserving maps, ∫Φρ = ∫ [Σ_g Φ(gx)ρ(gx)/Σ_g ρ(gx)] ρ(x), with or without stabilizers. (d) The label weights form an Ising ring with couplings J_i. Summing an empty arc gives 1 + p σ_left σ_right with p = ∏ tanh J_i (`ising_eliminate_grid`, `ising_chain3_grid`). The window weights are even and the replica differences are odd under a flip of the whole window. So only the terms linear in one p survive in the numerator, and the denominator is at least (1 − |p_1 p_2|) times the window normalizations (`ising_windows_parity_grid` proves this for two-sign windows with general even weights and odd differences; the general window is the same parity argument, written). Hence the orbit average is at most C M_A M_B (|p_1| + |p_2|). (e) Several boxes: telescope the product law one box at a time; the changing box contributes a single-box covariance of functions with the same sup norms, and only boxes met by both marks contribute. (f) Take the absolute value inside the average over S and use (12) and (14) for the two replicas; each replica has the Wilson law after averaging.
Exact hypotheses beyond the common ones: the marks must be bounded and invariant under gauge changes supported in box interiors (CorrelationHierarchy.lean:16–18 gives this for N's tokens). The average over S of the absolute value is part of the statement; the bound is not uniform over pinned faces.

**C10. (11): simultaneous plaquette cost (INPUT:185–202). HOLD — CHECKED (this checker); counts in the kernel.**
Statement: E exp((β/8) Σ_{p∈E_0} H_p) ≤ exp(C|E_0|).
Derivation. Each plaquette lies in exactly 4 unit 4-cubes and a unit 4-cube has 24 plaquettes (`plaquette_in_cubes_4d`, `plaquettes_per_cube_4d`, by enumeration). With F_Q = exp((β/8) Σ_{p⊂Q} H_p) the full product has mean Z(β/2)/Z(β). Site-plane reflection positivity (as in C4, plane links allowed) gives the chessboard bound E ∏_{Q∈S} F_Q ≤ a^|S|, a = (Z(β/2)/Z(β))^(1/V). I checked the maximizer argument: for a maximizer, both reflected patterns are maximizers; from one cube a segment doubles until it holds ℓ consecutive cubes between two antipodal site planes, then one reflection fills the circle; this works for every even side, also with odd half-side; repeat per direction. Cover each requested plaquette by one cube and use H_p ≥ 0.
Pressure. Lower bound: gauge-fix a spanning tree; 4V − (V−1) = 3V + 1 free links (`free_links`); restrict them to the ball of radius z^(−1/2); then H_p ≤ 8/z on 6V plaquettes, so Z(z) ≥ e^(−48V) (c z^(−d_G/2))^(3V+1). Upper bound: temporal gauge except the wrap, drop spatial and wrapping plaquettes; the 3V/L_4 open chains of L_4 − 1 steps give Z(z) ≤ (C z^(−d_G/2))^(3V(1−1/L_4)). Together V^-1 log[Z(β/2)/Z(β)] ≤ C + (d_G/2)(1/V + 3/L_4) log β (`pressure_algebra_all`).
Remark on scope. At any one fixed coupling (11) is trivial with C = β/4, since H_p ≤ 2. Its content is the uniformity as β → ∞.

**C11. (12): half of the steps are good (INPUT:204–209). HOLD — CHECKED (this checker).** If more than half of D steps have β(E_i¹ + E_i²) > B_0 w³, one copy has β Σ_i E_i > B_0 D w³/4 (`good_step`). Markov with (11) on at most C D w³ plaquettes gives exp(C D w³ − B_0 D w³/32) (`tail_constants`). Only the single-copy marginals are used.

**C12. (13): matching the frames at a cut (INPUT:213–245). HOLD — CHECKED (this checker); floating-point guide in section 12 not refuted.**
Statement: two spatial connections on a box row that agree on the boundary tangential links, with w²E small, have vertex gauges equal to the identity on the boundary, measurable and equivariant under exchange, with Σ_e |U¹^(g¹)_e − U²^(g²)_e|² ≤ C w² E.
Derivation. Transport along the first axis: T_x^a(e) = P_x^a(y) U^a_{x,e} P_x^a(y′)^-1; consecutive values differ by ‖I − U_p‖, so |T_x^a(e) − U_0(e)| ≤ s_e with Σ_e s_e² ≤ C b_1 E. The far face gives R_y T² R_{y′}^-1 = T¹ with R_y = B_y¹(B_y²)^-1, hence |R_y − U_0 R_{y′} U_0^-1| ≤ 2 s_e and R_y = I on the transverse boundary. Summing along straight lines: max_y |I − R_y|² ≤ C w² E and Σ_y |I − R_y|² ≤ C w³ E. The gauges h^1_x = R_y^(−x/2b_1) P_x^1, h^2_x = R_y^(x/2b_1) P_x^2 agree at x = 0, at x = b_1 (because B¹ = R B²) and on the transverse boundary. Multiplying both by their common inverse there keeps every bond discrepancy (unitary invariance). Longitudinal links become R_y^(±1/2b_1), total cost (C/b_1) Σ_y |I − R_y|² ≤ C w² E. Transverse links are within C s_e of U_0(e) in both copies, total cost C (b_1+1) Σ_e s_e² ≤ C w² E. The argument is the same in any dimension. No coupling enters: this is a deterministic lemma.

**C13. Swap bound and (14) (INPUT:249–268). HOLD — CHECKED (this checker).** In the coordinates (spatial rows, transformed temporal links) the reference measure is product Haar and a row label exchanges the two copies of that row and of its outgoing temporal links. Spatial costs cancel. A temporal plaquette uses one arrival link; at a label change it switches to its mate, so ‖I − U_p^new‖ ≤ ‖I − U_p^old‖ + (arrival discrepancy), and H_new ≤ 2H_old + disc² (`swap_square_all`). On a good step β·(old cost) ≤ B_0 w³ and β·disc² ≤ C β w² E ≤ C B_0 w⁵, so |2J_i| ≤ C w⁵ and 1 − |tanh J_i| ≥ e^(−C w⁵). |J_i| does not depend on the representative of the orbit, and goodness is needed only for the sample actually drawn. With at least D/2 good steps, |∏ tanh J_i| ≤ exp(−c D e^(−C w⁵)).

**C14. (15): local predictions (INPUT:285–295). HOLD — CHECKED (this checker).** E|g − E[g | S_local]| ≤ E|g(S) − g(S′)| for copies independent given S_local, and g(S) is an average of the bridge mean φ over the end rows. So it suffices to bound E|φ(ends) − φ(ends′)|. Telescope by boxes; each term is a difference of two bridges with common lateral links. The row-exchange average with fixed end labels gives factors (1 + p_1 σ_first)(1 + p_2 σ_last); the constant and the p_1 p_2 terms vanish against the odd difference. The step that arrives at an end row is not aligned and is given up ("at most two steps"). Each bridge has the Wilson marginal after averaging, which is all that (12) uses.

**C15. (16): token bound sup|A| ≤ C_ε m^(j+ε) (INPUT:297–302). HOLD as a deduction from CITED release statements — CITED (Y/Work/D01.lean:92–94 and the files listed in section 2), deduction CHECKED (this checker).** D01 is not re-verified. INPUT:302 offers polynomial boundedness of fixed tokens as a separate input instead; every later use needs only a polynomial bound.

**C16. (17): whole separated words (INPUT:304–309). HOLD — CHECKED (this checker).** Different spatial points lie in different boxes for large m, so their conditional moment factors exactly. The same spatial point at different times has two arcs of order m steps, and (10) applies with one window against the hull of the others. Then (15) and (16): the errors are exp(−m^(1/2−o(1))) against polynomial norms.

### 4.4 Removing the centre (INPUT:313–345)

**C17. (18): centre removal (INPUT:313–332). HOLD for finite centre on the fine tail — CHECKED (this checker).**
Statement: |E[(f − E[f | 𝒜]) G]| ≤ C ‖f‖ ‖G‖ (1 + |K_0|) e^(−cβh), f gauge invariant on the complex K_0, 𝒜 the links modulo the centre within distance h of K_0, G outside twice that neighbourhood.
Derivation. Two copies independent given 𝒜 give E[(f − E[f|𝒜])G] = ½E[(f¹−f²)(G¹−G²)]. Link ratios z_e lie in the centre; defect plaquettes b_p = (dz)_p ≠ 1 cost H_p(U¹) + H_p(U²) ≥ c_Z > 0. Peierls with (11): a fixed connected set of k defects has probability at most 2 exp(Ck − β c_Z k/16), and there are at most C_1^k such sets at a root. So, except on an event of probability C|K_0|e^(−cβh), every defect component that meets K_0 has fewer than h/20 faces and lies well inside the observed patch. Each such component is a closed, compactly supported centre 2-cochain, so it has a primitive a in an enclosing box (compactly supported cohomology of a box vanishes in degree 2; INPUT's chain homotopy is this). The map (U¹, U²) ↦ (aU¹, a^-1U²) swaps the two plaquette matrices on the selected defects and changes no other plaquette, so it preserves the product weight, 𝒜 and the exterior. With the same filling rule for a support and its inverse it is an involution. It permutes lifts in the centre fibres, so it preserves the conditional two-copy law. After it, copy 1 differs from the old copy 2 on K_0 by a closed centre 1-cochain, which is a vertex gauge because K_0 is simply connected. So f¹ and f² exchange while G¹, G² stay, and the good part of the replica covariance vanishes.
Hypotheses: finite centre (c_Z > 0); β large enough that β c_Z/16 exceeds the entropy constant; K_0 simply connected and unwrapped. Surviving statement: as INPUT. The proof needs G only outside the observed patch itself (note 3 in section 13).

**C18. SU(2): bounded local loops (INPUT:334–336). HOLD as a statement about measurable functions — CHECKED (this checker); quaternion algebra in the kernel.** The adjoint trace is (Tr_2 U)² − 1 (`adjoint_trace_grid`), the adjoint image is a rotation (`adjoint_orthogonal_grid`), its skew part is 4a[v]_× for U = a + v (`adjoint_skew_grid`), and commutator and Frobenius pairing of skew matrices are the cross and twice the dot product (`skew_algebra_grid`). Two link-disjoint plaquettes at a vertex give a frame almost surely. Gram matrices and transported pairings are traces of adjoint closed words of at most 4 plaquettes plus an edge and its inverse, length at most 18 (`loop_lengths`). These data fix the projective links up to vertex rotations. The norms of the resulting functions are not bounded uniformly in the cutoff; INPUT:345 says so.

**C19. (19): sparse reconstruction at the named scale (INPUT:338–345). HOLD — CHECKED (this checker).** Telescope (18) over the tokens with (15)–(17). e^(−cβh) = m^(−c′h) beats every polynomial because βh/log m → ∞. The observed links lie within h + O(1) layers of the faces, a fraction O(h/w) → 0, for marks moving on a fixed partition.

### 4.5 Trying to remove the remaining links (INPUT:349–423)

**C20. (20): separation by two sparse strips (INPUT:353–368). HOLD at fixed physical period — CHECKED (this checker); kernel sample for the tanh bound.** Give each outside component one exchange label σ, τ and each box row inside the strips its own label. Each box chain contributes 1 + p_j στ. The correlation of σ and τ is tanh(Σ_j artanh p_j), at most Σ_j |p_j| by subadditivity of tanh on [0, ∞) (`two_sign_bound_grid` is a finite sample of this inequality, not its proof). The step that arrives at an end row is not aligned, so D − 2 steps count. The number of chains is polynomial in m at fixed period. Gauges are the identity outside the strips, so a function on an outside cut need not be gauge invariant.

**C21. (21): near equality of the predictors at the reflection cuts (INPUT:372–384). HOLD — CHECKED (this checker).** With G the conjugate of p_F − E[b_F | Z_0], which is a function of the two cut rows bounded by 2‖F‖, ‖p_F − E[b_F|Z_0]‖² = E[(F − b_F)G] = E Cov(F, G | ℬ). On the time circle the complement of the two strips has one component with F and one with both cut rows, so (20) applies.

**C22. "What disjoint support cannot do" (INPUT:388) and the failed raw L² step (INPUT:386). HOLD — CHECKED (this checker).** By (21) two sparse predictions with disjoint strips have projections on the cuts that differ by less than any power, so their normalized reflected overlap tends to one when the limiting reflected norm is positive. Sparsity and disjointness therefore give no contraction in the norm that enters R. The raw L² attempt is reported as failed and I agree with the reason: with full rows at unequal arcs the squared norm is not the reflected moment at the original period. Nothing later uses raw L² convergence.

**C23. (22): negative covariance of two increasing squared-trace events (INPUT:394–423). HOLD at its stated scope — CHECKED (this checker); trace algebra in the kernel.** See section 7 for the quantifiers.
Derivation. Tr_2(U²) = (Tr_2U)² − 2 (`double_traversal_all`), so the second event is {z ≤ ε} ∪ {z ≥ 4 − ε} (`threshold_all`), that is L_ε + H_ε, and the first is 1 − L_ε. Given the two cut rows the halves are independent mirror images, so Cov(L_ε(−j), L_ε(j)) = Var(h_ε) ≥ 0 exactly, with h_ε = E[L_ε(j) | cuts]. P(L_ε) is of order √ε (the real quaternion coordinate has density ∝ √(1−s²) and z = 4s²), and E[H_ε | cuts] = O(ε^(3/2)) uniformly. So the covariance in (22) is −Var(h_ε) + O(ε²), and Var(h_ε)/ε → Var(h). h is not constant: otherwise T^j(ν − λ dx)T^(l−j) = 0, and the uniformly dense ranges of T^j and T^(l−j) on invariant continuous functions give ν = λ dx, impossible because ν lives on {z = 0}. Dense range: C(x,y) = ∏_e exp(β x_e·y_e) has a quadratic form Σ_α c_α |moment_α|² with all c_α > 0, so no nonzero invariant measure annihilates the range.
Hypotheses: SU(2), defining representation, any β > 0, any even time length, 0 < j < l. The threshold ε_0 depends on the finite system and on j.

### 4.6 The residual (INPUT:427–465)

**C24. (23): the positive Wilson experiment (INPUT:427–440). HOLD under V and N — CHECKED (this checker).** Σ_i Z_{YiYi} = x + d/3 and the all-ones form divided by 3 is d/3 (`rest_sums`), so the targets s_T = M_T(x + d/3) and g_T = M_T(d/3) are right. At a finite stage v_i = E[b_{F_i} | Z_0]. By (16) and (21), replacing v_i by E[F_i | Z_0] costs less than any power of 1/m, also in products. E[E[F_i|Z_0]·conj E[F_k|Z_0]] is the reflected moment of F_i and F_k on the unselected table. The remote train and the filter with |P|² dμ → δ_selected then give the selected Gram, as in C4; the filter exists for a character of zero mass because μ has full support. Order of limits as in section 3. The marks F_i contain the train, so the period must be large for each fixed train spacing; INPUT takes the limits in that order.

**C25. (24) is equivalent to R, in both directions (INPUT:442–463). HOLD — CHECKED (this checker); algebra in the kernel. (24) itself is OPEN (O1).**
M_T(K + c d) = ((3 + 18c) g_T − s_T)/6 (`score_grid`, `score_all`). So R at c is liminf (g_T − κ s_T) ≥ 0 with κ = 1/(3 + 18c) ≤ 1/3. The score R_cut = |v_1+v_2+v_3|²/(3S) lies in [0,1] because 3Σ|v_i|² − |Σv_i|² is a sum of squares (`cut_score_all`). Its size-biased mean tends to g_T/s_T.
R ⟹ (24): for late T with s_T ≥ ε, g_T/s_T ≥ κ/2; for a variable in [0,1], P(R_cut ≥ δ) ≥ mean − δ; so δ = κ/4 works (`late_ratio`).
(24) ⟹ R: mean ≥ δ·P(R_cut ≥ δ) ≥ δ² on late T with s_T ≥ ε, so g_T ≥ κ s_T there with κ = min(1/3, δ²); on the other late T, g_T − κ s_T ≥ −κε because g_T ≥ 0 (`late_deficit`). Let ε → 0. Then c = (1/κ − 3)/18 ≥ 0.
Quantifiers of (24): ∃δ ∈ (0,1) ∀ε > 0 ∃T_0 ∀T ≥ T_0 with s_T ≥ ε: the iterated lower limit of P_{*,S}{R_cut ≥ δ} is at least δ. One δ for all ε and all late T. No subsequence is lost in either direction.
Consequence: (24) is R in another coordinate, on the same class, with the same quantifiers. Under FINISH rule 13 (d) and PLAN rule 3 it is not progress. INPUT:465 claims none.

**C26. "Failure after the alternatives" (INPUT:465). HOLD — CHECKED (this checker).** The decisive identity is the law of total covariance: Cov(F,G) = E Cov(F,G | S) + Cov(E[F|S], E[G|S]). (10) and (20) make the first term negligible. The sign of R lives in the second term, and (21) shows that the second term carries the whole reflected response. An argument that reads (10) as independence replaces one summand by the other. INPUT names this error and does not make it.

### 4.7 Controls and scope (INPUT:469–488), and the Lean record (INPUT:492–552)

**C27. Free Maxwell (INPUT:469–474). HOLD — CHECKED (this checker); kernel and exact moments.** From N's definitions (FreeFields.lean:58–62, 91–95) I computed the double curl with 4π²|x|⁶ ∂_i∂_j G = −2δ_ij|x|² + 8x_ix_j and the face coefficients of J_ii − J_jj. For X the contraction sum Σ_{p,q} c_p c_q (curl_pq)² at a general point is 32[2|x|⁴ − 4(x_1²+x_2²)|x|² + 4(x_1²−x_2²)²] (`maxwell_shear_general_point`; the bracket is tr(ASAS), `maxwell_trace_form`). The two-point function per colour is twice this sum over 16π⁴|x|^12, which is INPUT's C_X = (4/π⁴R⁸)[2 − 4(n_1²+n_2²) + 4(n_1²−n_2²)²]. Moments for the weight R^-8 d³y from Beta integrals: E n_i² = 1/8, E n_i⁴ = 3/80, E n_i²n_j² = 1/80 (`maxwell_moments`); the bracket averages to 6/5. So x = c_X t^-5 with c_X > 0 and d = 0 (`maxwell_traceless`), and R fails for every c.
Additional exact values, mine, not needed later: the same computation for the Y's gives angular means −1/5 (crossed), 2/5 (diagonal) and 0 (all-ones) in the units where the shear is 6/5 (`maxwell_angular_means`, with E n_4⁴ = 7/16 and E n_i²n_4² = 1/16). So K = −x/6, Z_{YiYi} = x/3 and Z_{J44J44} = 0 on free Maxwell. This confirms the rest matrix of C2 by a path that does not use V.

**C28. Weak 4D U(1) (INPUT:476). HOLD with the stated premises — CHECKED (this checker).** (10)–(15), (20), (21), and (17) for polynomially bounded marks, use only compactness, d_G > 0, a faithful unitary representation and reflection positivity, so they hold for U(1). (18) fails: the centre is the whole group and c_Z = 0. If t⁵x → a > 0 and t⁵d → 0 then M_T(K + c d) → −a/6 for every c. INPUT does not claim these asymptotics for the compact model, and they are not proved.

**C29. Weak 5D SU(2) (INPUT:478). HOLD — CHECKED (this checker); counts in the kernel.** Each plaquette lies in 8 unit 5-cubes (`plaquette_in_cubes_5d`), so β/16 replaces β/8; a row has O(w⁴) plaquettes and the frame cost stays C w²E, so the exponent is w⁶ (`control_exponents`). The interior argument does not see the dimension. Scope break for R itself: a degree −10 two-point reading gives t^-6 after four spatial integrations, and the weight t⁴ of the 4D question would not see it.

**C30. Coexistence twins and mixtures (INPUT:480–482). HOLD — CHECKED (this checker); source read at LANE/library/next-plan-astra63.md:425–442.** For the weights e^(−bH) + e^v e^(−κbH), the slope of V = −log(weight/weight(0)) is a weighted mean of b and κb, and b = y(1+e^v)/(1+κe^v) lies in [y/κ, y]. Then (11) holds with b/8 through Z_W(b/2)/Z_W(κb), the swap price uses κb, and the defect switch exchanges whole plaquettes, so it holds for every plaquette-local weight. Hence (10)–(21) hold, with polynomially bounded marks in place of (16), for laws that have a macroscopic phase variable. For a mixture, Cov_mix = λCov_1 + (1−λ)Cov_2 + λ(1−λ)(⟨F⟩_1 − ⟨F⟩_2)², and the last term diverges like L³ under the Gaussian projection when it occurs for the trace.
G1′ third clause. INPUT:482 says a mixture is not the selected character "by the separated-word condition and the train selection". This holds, with one more line (note 4 in section 13).

**C31. Hidden spectator (INPUT:484). HOLD — CHECKED (this checker).** With J⊗1 the measured connected readings are those of the gapped factor, so R and T pass while the theory is gapless; the charges of J⊗1 commute with 1⊗B, so the full-action premise fails. With the full stress of a decoupled Maxwell spectator the connected readings add, so x gains c_X t^-5 and d gains nothing, and R fails.

**C32. Slabs and G3 (INPUT:486). HOLD as a scope statement — CHECKED (this checker).** The lemmas need the boxes to fit and (1/V + 3/L_4) log β bounded. No physical box size is fixed by INPUT. A fixed number of links in a spatial direction does not fit (9).

**C33. G2 (INPUT:488). HOLD — CHECKED (this checker).** (10) is a conditional bound averaged over true boundaries. It is not a finite-box seed, not a uniform covariance decay, not a bound on low states and not a trace bound. (24) is passed by a pure scalar measure with nonzero trace mean (C2), so it entails no trace control.

**C34. Lean record and RESULT line (INPUT:492–552). HOLD — CHECKED (this checker, by reading the four files; the lead re-ran them, row 2516).** The 31 statements are finite algebra as INPUT:492–497 describes, and INPUT:492 states their limits correctly. One line has a unit slip that does not affect its truth (note 1 in section 13). INPUT's RESULT line states what was proved, what failed and the first unproved step accurately.

### 4.8 Open items

- **O1. R, equivalently (24).** No proof, no counterexample on the Wilson witness. First unproved step.
- **O2. V on the selected phase of N.** INPUT:19 takes it as input. (1), (8), (23) and (24) are conditional on it.
- **O3. U with PLAN's single-arm estimate, and N's laws as statements.** (4) and (8) are conditional on them.
- **O4. Q and T.** Needed for any use of R toward the gap (PLAN:49). Not addressed here.

## 5. The order-table test: sign, phase, cost in trace weight

INPUT claims no bound on R. The bounds it claims are (4), (8) and (10)–(21). I tested the three named aspects on every step that touches R.

**Sign.**
1. K = d/9 − x/6: the shear enters with a minus sign, the trace with a plus sign. Kernel: `rest_entries`. Independent confirmation on free Maxwell without V: `maxwell_angular_means` gives crossed = −shear/6 with zero trace.
2. R ⟺ limsup M_T(x − A d) ≤ 0, A = 2/3 + 6c ≥ 2/3. Kernel: `allowance_all`.
3. (8): W_12 = q_r² K + O(t^-6) with q_r² > 0. A positive factor keeps the sign; the comparison C8 handles the fact that the factor is not 1. The error is absolutely integrable against t⁴, so it is o(1) in M_T at every late T, for bounded and for unbounded means.
4. (24): M_T(K + c d) = ((3+18c) g_T − s_T)/6. Kernel: `score_all`.
5. (10)–(21) bound absolute values. They carry no sign and cannot give the sign of K. (22) is a sign statement about another covariance. INPUT:345 and INPUT:423 say both.
6. One sign trap, checked: on the time axis the Euclidean covariance of the faces that contain time is −1/π² and of the others +1/π² (`maxwell_time_axis`); the Wick sum for S_ij is still positive, 8/π⁴ per colour (`maxwell_unit_time`). The argument for a real q_r needs this positivity.
7. Scale of the sign statement, checked: R does not depend on the length unit. A change of unit moves both endpoints, adds the integral over a compact interval of positive times (finite) and changes log T by a bounded amount (INPUT:15; PLAN:37). The short-distance negativity of K + c Z_D for every c (PLAN:427, t → 0) therefore does not enter R; INPUT:474 says so.

**Phase.**
1. Complex phase: q_r is real (C6 (i)). A complex q would have left a cross term in (8).
2. Thermodynamic phase: (2) holds in every character, not only in the mixture; (3)–(8) are used in the selected character; (23) applies one filter on both sides of the reflection and works for a selected character of zero mass. N's laws that I read quantify over every phase (FusionTree.lean:47 "∀ phase"; CorrelationHierarchy.lean:86 "∀ s"; ScalingLimits.lean:114).
3. A coexistence mixture: C30 and note 4. A mixture with two trace means would make Z_DD infinite (the extra term grows like L³) and would pass R for a trivial reason (ARGUED), so the third clause of G1′ matters; the selected character is not such a mixture because its Wightman theory has a unique vacuum (Wightman.lean:228–236 and 273–277, through CorrelationHierarchy.lean:118 for the selected theory and VacuumReconstruction.lean:94 for every phase).

**Cost in trace weight.**
1. One finite constant throughout: c in R; A = 2/3 + 6c in (1); c′ = 2c + 1/6 and c = 2c′ + 1/3 in C8; κ = 1/(3+18c) and δ = κ/4 in (24); back, κ = min(1/3, δ²) and c = (1/κ − 3)/18. No constant depends on T or on ε.
2. (4) and (8) cost no trace weight: their error is integrable.
3. What the allowance can hide (PROVED, trivial): if M_T d ≥ η > 0 and M_T x ≤ M on all late T, then R holds with A = max(2/3, M/η). So R has content only where the trace mean is small, that is together with T. The row 2515 check says the same (ARGUED there). INPUT:5 names this risk ("the proposed trace allowance may hide the hard step"), and no step of INPUT leans on the allowance.
4. R asks for no trace bound: the scalar measure of C2 passes with M_T d = 216.

## 6. Controls at their actual quantifiers

| Control | What INPUT claims | My test | Result |
|---|---|---|---|
| Free Maxwell | x = c_X t^-5, c_X > 0, d = 0; R fails for every c; (2), (3) hold. | Own Wick computation from N's definitions, kernel plus exact Beta moments (C27). | Confirmed. Positivity alone cannot give R. |
| Soft tail s^ε on (0,1) | Passes R without a gap. | x ≤ C t^(−5−2ε). | Confirmed. R is not a gap statement. |
| Weak 4D U(1) | §§4.1–4.4 and (20) hold; (18) fails; adverse asymptotics not proved. | Checked each lemma's use of the group (C28). | Confirmed. |
| Weak 5D SU(2) | Same lemmas with w⁶ and β/16. | Enumeration: 8 cubes per plaquette (C29). | Confirmed. |
| Coexistence twins | (10)–(21) hold at y ≍ log m. | Slopes b ≤ V′ ≤ κb from the source; each lemma re-read (C30). | Confirmed. |
| Hidden spectator | R and T blind; full-action premise fails. | C31. | Confirmed. |
| Thin slab | Scope statement. | C32. | Confirmed. |

What still fails to distinguish the controls. Every estimate in (10)–(21) holds for the twins and, with w⁶, in five dimensions; all except (18) hold for U(1). (On these laws read "polynomially bounded marks" for (16).) (2) and (3) hold for free Maxwell. (4) uses the anomaly normalization, which Maxwell lacks, but (4) is a short-distance statement and says nothing about late times. So nothing proved in INPUT separates the 4D SU(2) Wilson vacuum from a radiative or a coexisting control at late times. The separating statement is (24) itself: its score is zero on free Maxwell at positive activity. BRIEF-2516:30 says an external control cannot refute a Wilson-only statement; none is used that way.

## 7. The new obstruction (22) at its actual quantifiers

Statement as proved: for SU(2) in the defining representation, ∀β > 0, ∀ even time length 2l, ∀ j with 0 < j < l, ∀ nondegenerate spatial torus and plaquette, ∃ε_0 > 0 such that ∀ε ∈ (0, ε_0): Cov(1{z_{−j} > ε}, 1{(Tr_2(U_{p,j}²))² ≥ (2−ε)²}) < 0.

- The two events are increasing in two different coordinates: z = (Tr_2U_p)² at −j, and the squared trace of the doubled plaquette at +j. In the coordinate z at +j the second event is {z ≤ ε} ∪ {z ≥ 4−ε}, which is not monotone.
- So what is refuted is exactly this: positive association for all increasing functions of all squared loop traces when repeated walks are allowed. It is a counterexample to that method input, on the actual finite Wilson law, at every coupling.
- What is not refuted: association on a cone without repeated walks; any statement at fixed ε through the limits (ε_0 is not uniform); anything about R. INPUT:423 states these limits correctly.
- The first term is structural: Cov(L_ε(−j), L_ε(j)) = Var(E[L_ε | cuts]) ≥ 0 by reflection, for every ε. The proof only has to show that this variance is of exact order ε and dominates the O(ε²) term.

## 8. Residual, inputs, spectrum, compatibility

**8.1 Residual against its predecessor, both directions.** New residual: (24). Predecessor: R, which is PLAN's own open step (PLAN:460: no bound on the negative part of K + c Z_D in logarithmic mean on the large-time Wilson vacuum). On the selected character of the fixed witness, under V and N: R ⟹ (24) and (24) ⟹ R (C25). So neither is strictly weaker. INPUT makes no strict claim. The intermediate form with W_12 (C8) is also equivalent, under U and V.

**8.2 First unsupported step.** (24), INPUT:449–455. Everything before it that INPUT labels PROVED holds under its stated inputs.

**8.3 New proved inputs and their actual use.**

| Input | Scope | Conditional on | Used by |
|---|---|---|---|
| (2), (3) | every character of N's hierarchy; separated words | N's statements | (4), (8), (23) |
| (4) | continuum, r → 0, all w ≥ 1, all axis pairs | U, PLAN eq. (1), N's product laws | (8) |
| (8), C8 | t large, L = t^(5/2), r = (1+t)^-10 | (4), V | the equivalent form of R with W_12 |
| (10)–(17) | lattice, fine tail of β ≍ log m, w⁵ = o(log m) | (16) cited | (19), (20), (21), (23) |
| (18), (19) | same, finite centre; loops for SU(2) | — | an alternative route to (23) |
| (20), (21) | same, fixed physical period | — | (23) |
| (22) | finite SU(2) tori, every β > 0 | — | closes one method |
| (23), (24) ⟺ R | selected character | V, N | a restatement of R |

None of these is used by a proof of R, because there is none. Under PLAN rule 3 a conditional theorem is recorded as conditional, and a formal equivalence leaves the obligation open.

**8.4 Scalar condition against the whole spectrum.** R is one averaged condition on two stress channels of one vacuum. It does not bound the spectrum: the soft tail (C1) and the hidden spectator (C31) pass it. The step from R and T to a gap needs Q on the same theory and V. INPUT:41 says it uses neither Q nor the trace assertion; I confirm that no step does.

**8.5 Compatibility with T.** T is liminf M_T(Z_D) = 0 (PLAN:42). R is stated on all late T, so it combines with T's subsequence: 0 ≤ M_T(x) ≤ A·M_T(d) + o(1) there (PLAN:49). INPUT's witness is any one MatchedRun with any strictly increasing period sequence, so it specializes to whatever admissible witness T uses. The lattice lemmas hold for every law in the window of section 4.3, so they add no restriction on the witness.

## 9. Stops, corrections and decision triggers in PLAN

I separate four things, as the task text asks.

- **Counterexample to the target:** none. No Wilson witness violates R or (24). INPUT:465 says the same.
- **Wrong inference:** none found in INPUT. INPUT itself names the inference to avoid (C26).
- **Failed methods,** each at its exact scope:
  - F1. "The positive 3×3 Gram alone gives R." False: the measure dρ_2 = ds (C2) and free Maxwell, an actual reflection-positive theory (C27). Scope: every argument that uses only (2) and (3).
  - F2. "Sparse or disjoint supports contract the reflected overlaps." False by (21) (C22). Scope: the reflected norm; strips at distance D to 10D from the cuts; any two partitions.
  - F3. Raw L² convergence of b_F − p_F through full rows at unequal arcs (INPUT:386). Not obtained; ARGUED by INPUT, and I agree with the reason. Scope: that route only. Nothing depends on it.
  - F4. "Increasing functions of all squared loop traces are positively associated." False by (22) (C23, section 7). Scope: repeated walks allowed; finite SU(2) tori; every β > 0; ε_0 not uniform.
- **Open problem:** (24), equivalent to R. Open with no failed step.

**9.1 PLAN rule 2 (one check per return; fingerprint).** This file is the one check. The fingerprint is in section 3. I supply no replacement proof. The extra Maxwell values in C27 are a control computation and no later step uses them.

**9.2 PLAN rule 3 and FINISH rule 13 (d) (what moves).** Text, FINISH.md:70: "(d) no bridge, wrapper or reformulation row: a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one". Scope: it decides what the record may call progress; it rejects no mathematics. Applied here: the reduction R → (24) has no new input, and this check shows equivalence, not strict weakening (C25). So nothing moves. PLAN:185 says the same for this plan ("A formal equivalence, a new coordinate for the remainder, a favorable simulation, and a calculation in another regime leave the physical obligation open"). The W_12 form (C8) is also an equivalent form. The proved inputs of section 8.3 are ingredients with stated conditions; none is a strict weakening of R and none pays a consumer yet. INPUT claims no progress either (INPUT:154, 465). No band endpoint moves (PLAN:185; INPUT:465 and INPUT:550 say the same).

**9.3 PLAN rule 5 and FINISH rule 13 (c) (the two-round stop, K4).**
Text. FINISH.md:70, rule 13 (c): "the brief states a kill rule, and two rounds of a line without a proved lemma at a named coupling in the band end that line". PLAN:187 quotes this clause word for word (CHECKED, this checker) and adds: "A scale, a running family or a conditional restatement adds no exception. Count §5 here as round one of R, the R dispatch as round two". The added sentence removes exceptions; it adds none. That is what the row 2499 check asked for (LANE/library/next-plan-astra63-check.md:187–195: "apply 13(c) verbatim"), and the row 2515 check accepted the count (LANE/library/next-plan-2514-astra63-check.md:208). The count convention is PLAN's. The owner's text does not define "round".
Facts for the rule.
1. Rounds on line R: two (PLAN section 5; row 2516).
2. Couplings of the proved statements: (2)–(8) are continuum statements; (10)–(21) hold on the fine tail of the running family with thresholds that are not explicit; (13) has no coupling; (11) at one fixed coupling is trivial (C10); (22) and finite-lattice reflection positivity hold at every β > 0. Two earlier checks already read the clause on such statements, both by Claude Opus 5.5: statements proved for large β with no named coupling "do not reset the count" under 13 (c) as written (row 2499 check, lines 190–191), and "A continuum estimate is never 'a lemma at a named coupling in the band'" (row 2515 check, line 208). I read the clause the same way.
3. No lemma that enters a proof of R is proved at a named coupling in the band.
My reading of the scope. Rule 13 (c) as written applies: line R ends for ordinary attempts (K4). One scope question remains, and I flag it instead of deciding it: (22) is a proved lemma that holds at every coupling, so also at every named coupling in the band. Does it count as "a proved lemma at a named coupling in the band"? The owner's text does not say. I read it as not counting, for three reasons. (a) Rule 13 (a) ties a row to one inequality that the row tries to prove, and (c) follows it; (22) is a negative statement about another inequality and is no step toward R at that coupling. (b) The yardstick uses the same phrase, "Lemmas proved inside the band: none strictly above 816009490/10^9" (FINISH.md:73), for lemmas of the gap proof at a coupling, and row 2516 changes nothing there. (c) Lane usage: row 2269 (FINISH.md:2355) proved an identity "at every pin and every lambda" and still records "no proved lemma at a named order-one coupling means this stiffness-step line ends". That row gives the probe's own reading and was not checked by another model, so it shows usage, not a checked ruling. If the lead or the owner reads the clause the other way, K4 does not apply and R stays a live line with two rounds used. PLAN rule 4 gives the same next steps in both cases.
What K4 does and does not do. "K4 ends ordinary attempts. It leaves the truth of the claim open." (PLAN:187). "Only a K1 kill or a failed repair round closes a line." (FINISH.md:70). R stays mathematically open.
Rule 14. A K4 used to end R is a test (rule 14 (a): "kill verdicts K1-K4"). Rule 14 (b) asks that "its exact text and scope are pinned and it is checked once, by a model other than its author, at top effort, deriving its own verdict from the primary sources". This subsection is such a check of the text and scope of this one application, by a model that wrote neither the rule, nor PLAN, nor INPUT. Recording it (rule 14 (c), registry line T-06) is the lead's step. The registry notes that T-06 has no check of the classification rule itself (LANE/library/test-registry.md:26); this is a check of one application, not of the rule.

**9.4 Kill kinds (FINISH rule 13 (g)): facts for the lead's labels.** The lead labels (rule 13 (g): "The lead labels every kill with its kind"). Text, FINISH.md:70: "K1, the target inequality (or the method's own input) is false, shown by a counterexample to it"; "K3, one proof style fails (a sufficient condition or a necessary test for that style fails) while the target stays open". The facts: no K1 against R; no K2 (no failed step in a claimed proof); F1–F4 are failures of four styles while R stays open, which is the wording of K3; F1 and F4 are each shown by a counterexample to the method's own input, which is the wording of K1 for an input (lane usage: the lead's note on row 2114 in FINISH.md:75, "K1 for its input"), at the scopes above; the remainder is open with no failed step, which PLAN:187 calls "neither". In INPUT's order the last failure is F4, then the open remainder.

**9.5 PLAN rule 6 (repair).** PLAN:188 requires "the precise correction or changed style identified in FINDING", "a surviving bound and a named consumer", and says "No ordinary encore for K1 or an open remainder." Facts: there is no K2, so there is no correction to make. INPUT names two possible changed styles and gives neither a mechanism: association on a cone without repeated walks (INPUT:423), which by INPUT:392 would still need a further comparison because the stress contrasts are not monotone; and the sentence "A bound specific to the *surviving*, orientation-dependent Wilson response is needed" (INPUT:465), which names a need and no mechanism. Neither comes with a surviving bound that a named consumer uses. I do not supply one; the task text forbids turning a check into a replacement proof. **On these facts I find no earned repair on R from this return.** Under rule 13 (g) alone the line can still be "eligible" if the lead labels the last failure K3; the slot is the lead's decision.

**9.6 PLAN rule 4 (branches).** R stays open. The order table sends T next ("Send even if R simply stays open. Use the same primary witness specification, hide the author’s R argument", PLAN:65). "If both merely stay open, finish S+ and any earned repair. No third physical proxy by default." (PLAN:186).

**9.7 PLAN rule 7 (tests and review).** F1–F4 are obstructions. If a later brief uses one to steer, this file is its one check, at the scopes written above (rule 12 (g): the common failure is scope inflation; so use the scopes exactly). I see no scientific review trigger in the content: no checked discriminator with a consumer, no checked path, and F4 closes a method that the allocation did not plan to use. Whether row 2516 is a trigger under row 2340 is a logistics reading.

**9.8 Corrections.** None. The usable estimates are exactly those of section 8.3, with their conditions.

## 10. What the next proof may use, and what it may not

May use, as checked here once, each with the hypotheses of section 4:

1. Under V: the rest algebra, (1) with A = 2/3 + 6c, the point bound C w^-6, and the identity M_T(K + c d) = ((3+18c) g_T − s_T)/6.
2. From N's statements: (2) in every character and (3).
3. Conditional on U, PLAN eq. (1) and N's product laws: (4) with a real q_r → 1; and with V: (8) on the window L = t^(5/2), r = (1+t)^-10, and the two-sided replacement of K by W_12 with c′ = 2c + 1/6, c = 2c′ + 1/3.
4. On even 4D tori on the fine tail of β ≍ log m, any compact Lie group in a faithful unitary representation: (11), (12), (13) (deterministic, any dimension), the swap bound with (14), (10), (15), (17) (with (16) as a cited input or polynomial boundedness as a hypothesis), (20), (21).
5. For finite centre: (18), (19). For SU(2): the reading through squared traces of loops of length at most 18.
6. On finite SU(2) tori at every β > 0: (22), as an obstruction at the scope of section 7.
7. The construction (23) and the equivalence (24) ⟺ R.

May not use:

1. R or (24). They are open.
2. Any of F1–F4 as a method.
3. (10) or (20) as independence of the two marks: the covariance of the conditional means remains (C26).
4. (10)–(21) at a fixed coupling in the band with explicit constants: the proofs give no threshold. At one fixed coupling (11) is trivial, and then the swap cost is of order β w³ per step, not w⁵.
5. (22) with a threshold ε that is uniform in the volume, the separation or the cutoff.
6. V on the selected phase as a proved fact, or Q, or T.
7. Uniform bounds on the sup norms of the sparse predictions of (15) and (19): they grow with the cutoff (INPUT:345).

## 11. Lean record of this check

File: `~/ym4d-runs/check-2517/Check2517.lean` on the Mini; copy with logs in `~/ym4d-lead/check-2517/work/lean/` (sha256 of the file e0a3d92c…81ad7bc, of `run1.log` 27a62aa7…f18bdce). Lean 4.36.0 core only, no imports. 54 theorems, each followed by `#print axioms`. No sorry, no native_decide. All statements are mine; none is copied from the author's files.

By method: `decide +kernel` 30, `grind` 10 (one after `simp only` unfolds two definitions), `omega` 8 (one after `by_cases`), plain `decide` 5, and one explicit proof term (`comparison_all`, with `omega` for two side goals). The process appendix says "Use plain decide or a proof term". I state my reading so that the lead can judge it: `decide +kernel` is `decide` with the kernel doing the evaluation of the decision procedure, and `omega` and `grind` build proof terms that the kernel then checks. None of them uses a compiled evaluator. The axiom lists below confirm it: none contains `Lean.ofReduceBool` or `Lean.trustCompiler`, and the largest list is the standard [propext, Classical.choice, Quot.sound].

Runs, all with `~/.elan/bin/lean -j1 -M 4000` from that folder, after a preflight (no other Lean or Lake process; free memory read with memory_pressure):

| Run | Toolchain | Free memory | Result |
|---|---|---|---|
| try1 | 4.37.1, see below | 65 % | exit 1. My range helper had a type error; 22 of the 41 theorems of that first version failed and printed sorryAx. Log kept. Not a record. |
| try2 | 4.37.1, see below | 64 % | exit 0, the same 41 theorems after the helper fix. Wrong toolchain, so not the record. |
| GrindTry | 4.36.0 (pin added) | 59 % | exit 0; three throwaway identities to see that `grind` closes ring identities in core. |
| **run1** | **4.36.0** | **59 %** | **exit 0 in 34 s, 54 theorems. This is the record.** |

Toolchain of try1 and try2: my folder had no toolchain pin yet, and my preflight filter cut the version line in those two records. `lean --version` in the same folder directly afterwards printed 4.37.1. I then added the pin `leanprover/lean4:v4.36.0`, made the preflight refuse any other version, restated `late_deficit` with the hypotheses the argument really has, added 13 theorems, and ran run1.

What the kernel checked, by kind:

- For all integers (19): `rest_entries`, `rest_sums`, `late_ratio`, `late_deficit`, `comparison_all`, `tree_margins`, `grade_margin`, `free_links`, `good_step`, `allowance_all`, `score_all`, `cut_score_all`, `comparison_identity_all`, `pressure_algebra_all`, `swap_square_all`, `ising_eliminate_all`, `ising_two_arcs_all`, `double_traversal_all`, `threshold_all`.
- Closed evaluations (12): `falsifier_signs`, `tree_example`, `window_exponents`, `tail_constants`, `loop_lengths`, `maxwell_time_axis`, `maxwell_unit_time`, `maxwell_moments`, `maxwell_traceless`, `maxwell_moment_sum_rule`, `maxwell_angular_means`, `control_exponents`.
- Enumerations of lattice cells (3): `plaquette_in_cubes_4d`, `plaquette_in_cubes_5d`, `plaquettes_per_cube_4d`.
- Polynomial identities on a product grid with more points per variable than the degree in that variable, which determines the polynomial (17): `allowance_grid`, `score_grid`, `cut_score_range_grid`, `comparison_grid`, `pressure_algebra_grid`, `swap_square_grid`, `ising_eliminate_grid`, `ising_chain3_grid`, `ising_two_arcs_grid`, `ising_windows_parity_grid`, `double_traversal_grid`, `adjoint_trace_grid`, `adjoint_orthogonal_grid`, `adjoint_skew_grid`, `skew_algebra_grid`, `maxwell_shear_general_point`, `maxwell_trace_form`. The degree bound is stated at each theorem.
- Finite samples only, no general claim (3): `two_sign_bound_grid`, `threshold_grid`, `twin_slopes_grid`; also the inequality parts of `cut_score_range_grid`, `comparison_grid` and `swap_square_grid`. The general inequalities are the written arguments of section 4.

Not in the kernel: every limit, every probability statement, reflection positivity, the chessboard and Peierls arguments, the frame matching, the operator-product bounds, the Beta integrals behind the moments (written; the kernel checks the rational arithmetic after them), and (22) as a probability statement.

Relation to the author's files. `ising_windows_parity_grid`, the two cell enumerations, `adjoint_orthogonal_grid`, `maxwell_shear_general_point` from N's double-curl definition, and `maxwell_angular_means` have no counterpart there; the rest restate the same finite facts in my own form.

`#print axioms` output of run1, verbatim (54 lines):

~~~text
'Check2517.rest_entries' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.rest_sums' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.falsifier_signs' does not depend on any axioms
'Check2517.allowance_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.score_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.cut_score_range_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.late_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.late_deficit' depends on axioms: [propext, Quot.sound]
'Check2517.comparison_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.comparison_all' depends on axioms: [propext, Quot.sound]
'Check2517.tree_margins' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.tree_example' does not depend on any axioms
'Check2517.grade_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.window_exponents' does not depend on any axioms
'Check2517.plaquette_in_cubes_4d' does not depend on any axioms
'Check2517.plaquette_in_cubes_5d' does not depend on any axioms
'Check2517.plaquettes_per_cube_4d' does not depend on any axioms
'Check2517.free_links' depends on axioms: [propext, Quot.sound]
'Check2517.pressure_algebra_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.tail_constants' does not depend on any axioms
'Check2517.good_step' depends on axioms: [propext, Quot.sound]
'Check2517.swap_square_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.ising_eliminate_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.ising_chain3_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.ising_two_arcs_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.ising_windows_parity_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.two_sign_bound_grid' does not depend on any axioms
'Check2517.double_traversal_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.adjoint_trace_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.adjoint_orthogonal_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.adjoint_skew_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.threshold_grid' does not depend on any axioms
'Check2517.skew_algebra_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.loop_lengths' does not depend on any axioms
'Check2517.maxwell_time_axis' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.maxwell_unit_time' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.maxwell_shear_general_point' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.maxwell_trace_form' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.maxwell_moments' does not depend on any axioms
'Check2517.maxwell_traceless' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.maxwell_moment_sum_rule' does not depend on any axioms
'Check2517.maxwell_angular_means' does not depend on any axioms
'Check2517.control_exponents' does not depend on any axioms
'Check2517.twin_slopes_grid' does not depend on any axioms
'Check2517.allowance_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.score_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.cut_score_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.comparison_identity_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.pressure_algebra_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.swap_square_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.ising_eliminate_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.ising_two_arcs_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.double_traversal_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2517.threshold_all' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

## 12. Guides (floating point; never a proof step)

**Frame matching (13).** Script `~/ym4d-lead/check-2517/work/guide/frame_guide.py`, log `frame_guide.log` there; seed 2517; numpy, one thread, nice, well under 2 GB. Criteria fixed in the script before the run: not refuted if the ratio Σ_e|U¹^(g¹) − U²^(g²)|²/(b²E) stays below 10 and does not grow with the box side b, and the two gauges agree on every boundary vertex to rounding; refuted if the ratio grows with b at fixed small b²E. Direction: chosen configurations give a lower bound on the supremum of the ratio; a small value never proves (13). The gauges are built literally by INPUT's recipe. Result on 72 SU(2) pairs in boxes b = 4, 6, 8, 12, 16, 24: random near-flat pairs with independent interior gauges, ratio 0.0245 at b = 4 falling to 0.0047 at b = 24; lowest transverse mode, ratio 0.107 at b = 4 and 0.1015 at b = 24, flat in b; largest boundary gauge gap 4.3e-15. b²E ranged from 2e-3 to 4.2, so some pairs were outside the small-energy hypothesis and still stayed below the bound. Raw discrepancies before alignment were 2e2 to 8e4. **Not refuted by the tested configurations.** The flat value for the mode family suggests that the power w² in (13) is the right one (GUESSED).

**Radial integrals for C27.** Script `moments_guide.py`, log `moments_guide.log` in the same folder. I(a,b) = ∫_0^∞ ρ^a (1+ρ²)^-b dρ by quadrature against the closed forms π/32, 3π/256, 3π/512, 7π/512, 3π/512 for (2,4), (4,5), (6,6), (2,6), (4,6): agreement to 1e-17; moments 1/8, 3/80, 1/80, 7/16, 1/16; bracket 6/5. These integrals are Beta functions, I(a,b) = ½B((a+1)/2, b − (a+1)/2); the guide only guards against a slip in my hand evaluation.

No guide was run for (22). Its sign comes from the exact identity Cov(L_ε(−j), L_ε(j)) = Var(E[L_ε | cuts]); a simulation on a 4D torus would not resolve a covariance of order ε.

## 13. Minor notes (none changes an estimate)

1. Author's `Estimates.window`, fourth conjunct `(3*10-8*40-12 : Int) < -24`: the first three conjuncts count the exponent of t in quarter units, where t^-12 is −48, not −12. The inequality is true with either number (−302 or −338). INPUT:147 uses only "o(t^-6)", which holds.
2. INPUT:55–59 (odd time period) is not needed on N's tori, where 4 divides the period (CutoffTrajectory.lean:35). It can stay as a remark.
3. INPUT:315 asks G "outside twice the neighborhood". The proof of (18) changes links only inside the observed patch, so G outside that patch is enough. The stated hypothesis is stronger than needed and is met in (19).
4. INPUT:482, the reason why a mixture is not the selected character. ARGUED (this checker): the separating words and the train law, with (2), give clustering for μ-almost every character. The functions ⟨(ΘF) τ_n F⟩_χ − |⟨F⟩_χ|² are nonnegative (Cauchy–Schwarz in (2)), decrease in n (C5), and their μ-integral tends to zero (Phases.lean:45–48 with CorrelationHierarchy.lean:133–134). Their limit is upper semicontinuous and vanishes almost everywhere, which does not decide one character of zero mass. For the selected character itself add the line that N already states (CITED): its Wightman theory satisfies W0 with `uniqueVacuum` (Wightman.lean:228–236, 273–277; CorrelationHierarchy.lean:118 with VacuumReconstruction.lean:143; for every phase VacuumReconstruction.lean:94). A state with a unique invariant vector is not a mixture of two invariant states with different means. INPUT cites these files at INPUT:18 and INPUT:51. The conclusion stands.

Scratch that the lead should not land: `~/ym4d-lead/check-2517/work/N/` held my read-only copy of the release's Lean sources; I removed it after writing this file.

RESULT: R stays OPEN; this check finds HOLD 34, FAIL 0, OPEN 4 and no correction. Proved (written proofs of row 2516, each checked once here with my own derivation, under their stated inputs): the rest algebra and target (1) under V; reflection positivity (2) in every character and (3) from N's statements; the equal-arm estimate (4) and the window (8) conditional on U, PLAN's single-arm estimate, N's product laws and V; the Wilson estimates (10)–(21) on the fine tail of β ≍ log m with (16) as a cited input; the negative association (22) on finite SU(2) tori at every β > 0 with a non-uniform threshold; the construction (23) and the equivalence (24) ⟺ R in both directions. Failed: nothing in INPUT's proofs; four methods fail at exact scopes, as INPUT reports (positivity alone; sparse or disjoint supports; raw L² at unequal arcs; unrestricted association of squared loop traces). Nothing separates the Wilson vacuum from the controls except (24) itself; (24) is a restatement of R, so nothing moves under rule 13 (d) and no endpoint moves. Kernel: 54 own theorems in Lean 4.36.0, exit 0, axioms at most [propext, Classical.choice, Quot.sound], no sorry, no native_decide. The first unproved step is (24), INPUT:449–455: one δ ∈ (0,1) such that, for every ε > 0 and all late T with s_T ≥ ε, the size-biased share of the cut experiment with score R_cut ≥ δ is at least δ, on the selected Wilson vacuum.
