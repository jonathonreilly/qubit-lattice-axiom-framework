# Check of FINISH row 2515: single top-effort check of PLAN (row 2514) and its section 5 first attempt

Checker: Claude Opus 5.5 (claude-opus-5-5), run as a subagent of the team lead session, 2026-12-20.
Brief: LANE/committee-Y/BRIEF-2515.txt (read in full).
LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030
PLAN = LANE/library/next-plan-2514-astra63.md

Status: COMPLETE (2026-12-20). Sections 1-14 and the RESULT line below.

## 0. Sources read (primary, in full unless a range is given)

- BRIEF-2515.txt (all 18 lines); BRIEF-2514.txt (all 68 lines).
- PLAN = library/next-plan-2514-astra63.md, all 521 lines, including section 5 (the first attempt).
- FINISH.md rules 12, 13, 14 (lines 69-71), the yardstick (line 73), rows 2337 (line 2426), 2340 (line 2431), 2491 (line 2599), 2499 (line 2607), and rows 2498, 2500-2514 (extracted verbatim to work/rows-2498-2514.txt).

Method. I derive each verdict from the primary definitions first and compare with PLAN afterwards. Exact finite facts that my verdicts use go to my own Lean file (section 9). I do not replay PLAN's Factors.lean, guide.py or verify.py.

Further sources read for this check: the November release declarations that PLAN cites (local copies of N = `_releases/OpenAI-YM-20261104/lean/YangMills` in work/nov/: PerturbativeMatching.lean and its folder, Existence.lean, ScalingLimits.lean, CorrelationHierarchy.lean, StressTensor.lean, FreeFields.lean, OPECoefficientLaws.lean, VacuumReconstruction.lean, Wightman.lean, WilsonProof/Construction.lean, lean/MSOrdinaryOPE.lean, lean/FormalConversion.lean); the outside note detect.md at commit 45d75281d (work/detect-45d75281.md); the Clay statement pp. 5-7 (work/pdftext/clay-p5-7.txt) and arXiv 1703.01239 pp. 13-14 (work/pdftext/pz-p13-14.txt); the check files PLAN cites in its section 1.3; cmteq-owner-decisions-neon.md:55-83; committee-Y/opus/index.md:43-69; next-plan-astra63-check.md:176-205. I read the N declarations as statements. I did not replay any proof in N (brief: do not verify or replay the base).

Labels in this file. PROVED here = a complete written argument in this file. CHECKED (this checker) = I re-derived the step from the primary definitions and it holds. CITED = file and line. ARGUED = reasoned, not proved. Lean = my own file, section 9, arithmetic only.

## 1. The target (PLAN 1.1, lines 15-25)

Primary text: Clay statement pp. 5-6 (my extraction, clay-p5-7.txt lines 31, 55-74). Clay asks for a non-trivial quantum Yang-Mills theory on R^4 for every compact simple G, with "axiomatic properties at least as strong as" the cited axioms, a vacuum unique up to phase, field operators in correspondence with gauge-invariant local polynomials in the curvature and its covariant derivatives, short-distance agreement with asymptotic freedom, "existence of a stress tensor and an operator product expansion, having prescribed local singularities", and no spectrum of H in (0, Delta).

PLAN:19-23 keeps each item: the group quantifier, the Wightman properties or their reconstruction, the joint local curvature fields up to justified mixing, stress and operator products, and 0 < inf spec(H on the vacuum complement) < infinity in the same representation with unique vacuum. The finite bound encodes nontriviality. The every-finite-order reading of the short-distance predictions is labelled as a choice beyond Clay (r8). No isolated particle is required; Clay requires none.

Verdict: HOLD. The target is faithful to Clay with its choices labelled. It also meets the owner's 2026-12-20 frame: PLAN:9 judges the question and keeps the Clay target with a reason (a gap statement alone does not fix which theory).

## 2. The definitions and the two inequalities (PLAN 1.2, lines 27-53)

**Definitions (PLAN:29-37). CHECKED (this checker).** The Gaussian average turns into a probability density in spatial momentum: (2 pi)^-3 integral of exp(-|x|^2/(2L^2)) exp(ik.x) d^3x = L^3 (2 pi)^(-3/2) exp(-L^2|k|^2/2). So Z_AB is the zero-momentum spectral value of the connected correlation, with the measure d^3k/(2E). D is the centered trace of N (CorrelationHierarchy.lean:146-152). The lower endpoint 1 in M_T is a unit choice; section 8 shows why it matters.

**What R and T are worth, derived from the definitions.** Write X0 for liminf_T M_T(Z_X) = 0.

1. Under V, a positive gap gives exponential decay of Z_D, Z_X and K, so R (any c) and T hold. CHECKED.
2. Under V, (6) gives Z_X = (2/3 + 6c) Z_D - 6(K + c Z_D). Along a T-good sequence, R forces M_T(Z_X) -> 0. So R and T imply X0. CHECKED (only (6) is used).
3. Under V and Q, X0 implies a gap, by (9). CHECKED, section 6.
4. Hence under V and Q: R and T together are equivalent to the gap on the selected vacuum. Given T, R is equivalent to the gap; given R, T is equivalent to the gap. Proving one of them leaves a remainder of gap strength on that vacuum.
5. Each one alone is weaker than the gap on outside families: free Maxwell satisfies T and fails R; a free massless scalar with its canonical (unimproved) stress satisfies R with large c and fails T (its trace is -(1/2) box(phi^2) on shell, so Z_D ~ t^-5). These are other families. By r8:50 a comparison on another family shows no strict weakening on the Wilson class.

PLAN states 1, 2, 4 and the falsifiers at PLAN:45-51 ("the pair as a package has gap strength. Dividing it into two jobs earns no progress by itself"). Consistent with my derivation.

**Falsifiers (PLAN:51 and 204). CHECKED (this checker).** For d rho_2 = ds and rho_0 = 0: Z_X(t) = integral s^(3/2) e^(-t sqrt s) ds = 2 Gamma(5) t^-5 = 48 t^-5, Z_D = 0, K = -8 t^-5. Then M_T(K + c Z_D) = -8 for every c and T > 1, so R fails; T holds. For d rho_0 = ds and rho_2 = 0: Z_D = 216 t^-5, K = Z_D/9 >= 0, so R holds with c = 0 and T fails. These are measure-level examples, as PLAN says.

**An observation for the allocation (ARGUED).** T is expected to hold in many gapless theories as well: at an infrared fixed point the trace vanishes, and the corrections decay faster than t^-5, or by a factor log^-2 for a marginally free infrared limit, which still gives M_T(Z_D) -> 0. T fails only for a scale-invariant scalar trace weight at long distance. So almost all of the discriminating content sits in R. R itself is weak whenever the trace carries comparable infrared weight: any rho_0 = a ds with a > 0 passes R for large c. R bites only when the trace weight is small, that is, together with T. I expect R on the Wilson vacuum to be as hard as the gap. This does not change any verdict below; PLAN:9 already calls the sign "the harder bet".

## 3. The scalar measurement (1): normalization, identity mixing, degree-four sector, spectators and limit orders (PLAN 5.3, lines 216-273)

U is the content of one MatchedRefinement (PLAN:210). The declarations exist as PLAN cites them: MatchedRefinement with `continuum`, `measurement`, `maxwellLimit : AllRadii.Laws ... scaling measurement.frame`, `correlations`, `operatorProducts` (PerturbativeMatching.lean:20-40); the OPE remainder uniform over spectators with clearance c and no upper distance bound (CorrelationHierarchy.lean:67-70, 84-88); the anomaly test on the time axis with limit 3 finrank/pi^4 (CorrelationHierarchy.lean:177-197); the Ward action and its covariance (StressTensor.lean:59-92); the color-invariant free sector (FreeFields.lean:54-56) and the free stress value -(energy - delta trace/4) (FreeFields.lean:91-95); the measured frame and frame equivariance (PerturbativeMatching/Measurement.lean:21-50); the order-zero product bound (PerturbativeMatching/OperatorProducts.lean:20-26, 53-60). The release proves `matchedRun` (WilsonProof/Construction.lean:95-103). I did not replay it.

**Degree-four sector. CHECKED, with an independent argument (PROVED here).** In the color-invariant free sector of weight at most 4 there are the unit and the 21 symmetric products F_B.F_C of face curvatures (linear jets carry no color invariant for simple g). An axis flip changes the sign of F_B for faces containing that axis, so F_B.F_C with B != C is odd under some flip (Lean: `distinct_faces_flip_odd`). The flip-invariant part is span{1, f_B} (7 dimensions). Under the permutations of the four axes the six faces form the permutation module on 2-subsets of {1,2,3,4}, which is trivial + standard (3) + a 2-dimensional module. The diagonal stresses J_mumu are flip-invariant and span trivial + standard. The standard module occurs once in span{1, f_B}, spanned by the tau_i - tau_j. By Schur's lemma any equivariant identification maps {J_ii - J_jj} onto a multiple of {tau_i - tau_j}. This gives the second line of (2) exactly, as PLAN's stabilizer argument does. The first line of (2) follows because the invariant subspace span{1, P} contains 1 and D, and D is not a multiple of 1: a centered multiple of the unit is 0, which contradicts the anomaly.

**Leading coefficients. CHECKED (this checker), Lean.** With G = 1/(4 pi^2 |x|^2), 4 pi^2 d_i d_j G at e_mu is -2 delta_ij + 8 delta_i,mu delta_j,mu. The face covariance at e_mu is diagonal with entries sigma_mu,B / pi^2, sigma = 1 - 2[mu in B] (Lean `face_table`, all 4 axes and 36 face pairs). Electric faces are negative on the time axis, as reflection positivity requires after the reflection sign (Lean `time_axis_signs`). Two contractions give 2 d sum_B sigma^2 / pi^4 = 12 d / pi^4 (Lean `pp_two_contractions`). One contraction gives (4/pi^2) sum_B sigma f_B = (8/pi^2) tau_mu, and 2 times N's stress coefficient equals sigma face by face (Lean `one_contraction_is_stress`), so tau_mu is exactly N's diagonal stressValue.

**Normalization of the angular difference. CHECKED (this checker).** The measured unit coefficient for inputs a(r)D is a^2 <DD>(r); with the anomaly <DD>(r) ~ 3d/(pi^4 r^8 l^2) and the free value 12d/pi^4 this gives a^2 ~ 4 r^8 l^2, that is (4) (Lean `anomaly_constants`). The averaged output difference is h(r)(tau_i - tau_j) with h -> 8/pi^2, and M_r(tau_i - tau_j) = k(J_ii - J_jj) with k/r^4 -> 1 from the all-radii stress limit (ScalingLimits.lean:106-114; the frame there is the measurement frame by PerturbativeMatching.lean:36). So q = (pi^2/2) r^4 l^2 h k / a^2 -> (pi^2/2)(8/pi^2)(1/4) = 1 (Lean `q_normalization`). The sign of q is +1 relative to N's J; K and Z_D are quadratic in J, so an overall sign convention for J cannot change them.

**Identity mixing. CHECKED.** The unit is identified by detection (PLAN:239): a full-rank minor of free spectator tests persists under the scaled limit, and two grade-four units that delete their slots in all such tests coincide. b(r) -> 0 from the one-point Maxwell limit. The measured input P - b(r)1 has physical value exactly a(r)D. After averaging over the signed permutations with the same Ward action as in frame equivariance, the output family is exactly equivariant, so the unit coefficients for shapes e_i and e_j coincide and cancel exactly in U_i - U_j. No o(1) lower coefficient is multiplied by the large factor r^4 l^2 / a^2 ~ r^-4.

**Spectators and limit orders. CHECKED.** The remainder for two fixed D inputs and output cutoff 4 is r^(4+1-8-eps) = r^(-3-eps), uniform for all spectators at clearance delta and at any larger distance (CorrelationHierarchy.lean:84-88: the conditions are Within and Clear only). Multiplied by (pi^2/2) r^4 l^2, this gives the error C r^(1-eps) l^2 in (1). The averaged remainder keeps the bound because covariance maps the finite set of transformed spectator labels to fixed labels with the same clearance. In the successive fusion (PLAN:273) the first limit uses the second pair as two fixed spectators at separation s (so delta <= s), the second limit one stress spectator at distance >= t. Within-pair products cancel by rotation; cross products of two-point functions are bounded and vanish after the factor r^4 l^2; singletons vanish by centering. The Gaussian integral is taken after both limits; no interchange is claimed there.

One point PLAN uses without saying it: extending the time-axis anomaly to other directions (needed in section 5.7) uses the rotation covariance of the Ward action (StressTensor.lean:59-92), under which D is a scalar. That covariance is part of U.

Verdict on (1) and the successive fusion: HOLD, conditional on U.

## 4. The rest projection, the null part, (5) and (6) (PLAN 5.4, lines 276-312)

**(6). CHECKED (this checker), Lean.** At rest, transversality kills the time components, so Y_i reads J_ii. With the rest form s^2{|tr Q|^2 rho_0 + [tr(Q*Q) - |tr Q|^2/3] rho_2}, the measure d^3k/(2E) and the Gaussian density: the trace tests Q = I (form 9 rho_0), the shear tests diag(1,-1,0) (form 2 rho_2), and Y_1, Y_2 test E_11, E_22 (polarized form rho_0 - rho_2/3). Division by 2 sqrt(s) gives Z_D = (9/2) int s^(3/2) e^(-t sqrt s) d rho_0, Z_X = int s^(3/2) e^(-t sqrt s) d rho_2 and K = Z_D/9 - Z_X/6. Lean `rest_forms` checks the four form values; `rest_projection` checks 6Z_D = 3a + 6b = 27 rho_0, 6Z_X = 2(a - b) = 6 rho_2 and 18K = 2Z_D - 3Z_X with a = 3 rho_0 + 2 rho_2, b = 3 rho_0 - rho_2; `shear_from_pair` checks 3Z_X = 2Z_D + 18cZ_D - 18(K + cZ_D); `rest_upper_only` checks that Z_X >= 0 gives only K <= Z_D/9.

**(5) and the null part. CHECKED.** The boost changes each rest test matrix by O(u^2/s) because 2(E/m - 1) + (E/m - 1)^2 = u^2/s. The numerator error C(s u^2 + u^4) becomes C(u^2 m + u^3) e^(-tm) after division by 2E (use E >= u when u > m). The multiplier change costs C u^2 m (1 + tm) e^(-tm). Against the Gaussian density these give L^-2 and L^-3, uniformly for t >= 1, since rho_i are finite near 0 with polynomial growth. The null term (p p)(p p) times a finite constant contributes O(L^-3) and vanishes in the limit; it is longitudinal, so its curl vanishes (used in (12)).

**Shell form (PLAN:300-310). CHECKED at the level of a written proof.** The orbit argument (smooth covariant densities by group averaging; rotation invariance at rest; the unipotent stabilizer forcing only p p on the null orbit; finiteness of rho_i near 0 from the 00,00 entry, which carries |k|^4 (rho_0 + (2/3) rho_2)) is standard and correct as written.

**Where V comes from.** N supplies most of V's substance: the Wightman phase axioms with spectral representation, positive energy and unique vacuum (Wightman.lean:226-271), a symmetric, tensorial, conserved continued stress that implements the charges with compact time tests (VacuumReconstruction.lean:52-87), and the Euclidean continuation of the phase correlations (VacuumReconstruction.lean:92-136). The shell form then follows from the matrix-measure argument above. PLAN keeps V as a hypothesis (PLAN:211, 283, 312). That is conservative, not an error. I did not replay these N declarations.

Verdict on (5), (6) and the shell form: HOLD, conditional on V.

## 5. The finite-window bound (7), its exact strength, (8) and the failed sign argument (PLAN 5.5, lines 315-336)

**(7). CHECKED (this checker).** With L = t^3 and r = (1+t)^-32: (1) at eps = 1/2 costs C r^(1/2) log^2(1/r) per point, and the Gaussian integral multiplies it by a constant times L^3, giving C t^9 (1+t)^-16 (32 log(1+t))^2. The spectator Y_2(0) is at distance >= t >= 1 from the pair, and (1) is uniform in larger distances, so the x-integral over all of R^3 is allowed. (5) costs C L^-2 = C t^-6. Z^L_{Y1Y2} is real (Hermitian real readings), so Re(q Z^L) - Re(q) K is bounded by 2|Z^L - K|. Both error terms are integrable against t^4: t^-2 and t^-3 log^2 t. HOLD under U and V.

**Exact strength (PLAN:325). CHECKED.** With K = B - N, B = Z_D/9, N = Z_X/6 and 1/2 <= lambda <= 2: lambda K >= B/2 - 2N = 2K - 3B/2, and G <= 2B - N/2 + e gives K >= 2G - 3B - 2e. So R for K with constant c gives R for G with constant 2c + 1/6, and conversely; the integrable e costs o(1) in M_T. Equivalent, as labelled. Not progress (rule 13 (d)).

**(8). CHECKED under U, V and the extra reflection positivity.** The reflected Gram positivity of V_12 - lambda X gives Z^L_VV >= lambda^2 Z^L_XX - 2|lambda| |mixed error|. Within-pair products cancel in the difference U_1 - U_2; each cross product of two-point functions at time separation >= 1 is bounded by <D(0,1)D(0)>^2 (Cauchy-Schwarz in the reflection inner product and monotone decay of a positive Laplace transform); their integrated cost O(L^3 r^8 l^4) is negligible. Only a single OPE enters, in the mixed term. HOLD.

**Use and failure (PLAN:336). CHECKED.** Positivity leaves the norm of the component of V_12 orthogonal to X free at a fixed mixed term, so no upper bound on B_4 follows from (8). This is the failure of one method (the reverse use of the Gram matrix), not a refutation of R or of the Wilson bound. The same holds for PLAN:204: positivity of the rest matrix allows d = 0, x > 0, K = -x/6 (eigenvalues d/3 and x/2 stay nonnegative), so positivity alone cannot give R (Lean `control_matrix` checks the 3x3 control matrix: all-ones form 18d, first-difference form 18x, after clearing 18).

## 6. Transfer from the logarithmic measurement to the whole low spectrum: (9) and Q (PLAN 5.6, lines 339-411)

I re-derived each step under V and Q as PLAN states them (PLAN:348-352).

- **Envelope rescaling. CHECKED.** If U(A) <= 1 then ||P'_y F P'_y|| <= C'(1+y)^d0 for all y: compression below 1; U for 1 <= y <= 1/A; and above 1/A, A^-5 C (1+Ay)^p <= C' y^d0 A^(d0-5) <= C' y^d0 since d0 > max(p,5) and A <= 1.
- **Rotation step and (10). CHECKED, with one imprecision.** The charge of the curl F_ij rotates J'_ik into J'_jk; the cutoff to the causal ball of radius R + 2 does not change the commutator by locality; the frequency-cut part of the dilated time test has no block between energies <= u and >= u + l; its removal costs O_l((R l)^-l). Imprecision at PLAN:362: the charge carries the dilated test b_R, not b. Its band compression is bounded by x(u+l) only up to the factor 1/(1 - int |t| b) from inverting the b-average on bands of energy <= 1. So "at most 2x(u+l)^2" holds with a fixed constant instead of 2. The constant is absorbed in C_l of (10). No effect on any conclusion.
- **Iteration. CHECKED, constants re-derived.** l_n = 2^(-n-2), R_n = 4 D0 4^n, R_n l_n = D0 2^n, R_n^5 = 4^5 D0^5 2^(10n). The induction x_n <= (2 K b0)^-1 b0^-n needs D0^-l <= (2 K b0)^-2, that is D0^(l-10) >= (2 C'_l b0)^2 with K = C'_l D0^5, and b0^(2n) <= 2^(ln), that is l >= 20. PLAN's l > 20 suffices. x(1/2) = 0, then invertibility of the averaging on the band H' <= 1/2 gives P_{A/2} W_ij P_{A/2} = 0.
- **Frequency hole. CHECKED.** For psi in P_e (e < a0) and a compact word Y, the two orderings of <psi, [W(t,x), Y] Omega> have time frequencies <= e - a0 and >= a0. The quadratic spatial moment is constant in time by Q item 2, so it vanishes; then the rotation generators annihilate the band, covariance forces zero momentum, and a pure boost moves the joint spectral support off itself, which strong continuity forbids for a nonzero vector orthogonal to Omega.
- **(11) and the vacuum comparison. CHECKED.** For f(v) = <e^(ivC) xi, K_pm e^(ivC) xi> >= 0 with f(0) <= 2E and f'' <= C r^2/R^3, |f'(0)|^2 <= 2 f(0) sup f''; integrating C sqrt(E) r R^(-3/2) from 1/E to infinity gives 2C E r. In the comparison, ||(1 - Q0) w|| <= 1/16 + eta sum |c_j| <= 1/8 and ||w|| >= 1/2 give <w, Q0 w>/||w||^2 >= 15/16; (11) at E = 2 with cost <= 1/4 gives omega(Q0) >= 11/16 >= 1/2, so ||V0 Omega||^2 >= eta^2/(2n). The density of transforms of tests supported in (-r/4, r/4) in C_0([0,infinity)) is correct (holomorphic extension to the upper half plane and boundary uniqueness).
- **(12) and the logarithmic cost. CHECKED.** With k along axis 1, T_0j = (u/m) T_1j at rest for j = 2, 3; the curl adds u; each off-diagonal rest test has traceless square 1/2; so the summed curl measure is u^4 s d rho_2 d^3k/(2E). On E <= LB this is at most C_L B^6 times e^L B^4 h(1/B). With T = 1/A, v = 1/B: h(v) >= c1 (T/v)^alpha at some v in [1, T]; monotone h(v)/v^4 gives the integral bound on [v/2, v]; Tonelli with int_{T >= u} (u/T)^alpha dT/T = 1/alpha gives int_{1/2}^R h(u) du/u >= c2 alpha log R; splitting at inner time S = R^2 and Z_X(w) <= C w^-3 gives int_{1/2}^S w^4 Z_X dw >= 2 c2 alpha log S - O(1). So liminf M_T(Z_X) >= 2 c2 alpha > 0.

Verdict on (9): HOLD, conditional on V and Q. The conclusion (PLAN:411) follows: R, T, V, Q and nontriviality give 0 < m* < infinity on the selected phase.

**Controls (looking for a false conclusion). CHECKED.** Free Maxwell satisfies V and Q, is gapless, and has liminf M_T(Z_X) = (4dI/pi^4)(6/5) > 0: consistent with (9). The canonical massless scalar satisfies R and fails T: no conclusion is drawn. A gapped theory satisfies R and T: correct conclusion. A tensor product with a decoupled massless sector, measured with the first factor's stress, can satisfy R and T while gapless; it fails Q item 2 (the stress does not rotate the whole space), so the chain draws no conclusion. A coexistence mixture fails unique vacuum. I found no control on which the proof forces a false conclusion. The rotation argument is exactly what excludes low states that do not couple to the stress from the vacuum: operator norms of curl compressions on the whole space are turned into vacuum norms by (11).

**Is Q supplied by the November release? No.** Q item 1 needs energy bounds ||P_b W_ij P_b|| <= C(1+b)^p for the point curls, closability of time-smeared point fields and affiliation of their closures with a covariant local von Neumann net, and cyclicity of local algebras. Item 3 needs energy bounds for products and adjoint words. The Wightman phase axioms in N (Wightman.lean:226-271) give smeared fields, temperedness, a common domain, covariance and locality; they do not give these. VacuumReconstruction.lean:52-87 gives a charge implementation for the smeared continued stress with compact time tests, which is close to a smeared form of item 2 only. PLAN says the same (PLAN:53, 212, 312, 460). Q is OPEN on the Wilson phase.

## 7. The outside detector argument (detect.md) insofar as it enters

Provenance (CHECKED by me with git on the lane clone): `research/mass-gap/ym4d-20261215/parts/detect.md` entered the outside thread in commit 63fee77a9 (2026-12-15). It is present, unchanged, at 72bfea1c61 (the commit that row 2487's check examined) and at 45d75281d. The row 2487 check file never mentions it. So it is unchecked, as PLAN:214 says. PLAN:80 calls the earlier checks "earlier scopes"; "other items" would be exact, since the file was present at the checked commit but outside the checked items. No action changes.

What enters PLAN: only the method of section 5.6 - the rotation envelope U(A) (detect.md:18-43), the frequency hole (45-51), the local vacuum comparison (53-69) and the zero-momentum test h(t) (104-119). PLAN does not invoke detect.md's conclusions. It re-proves each step it uses, with three changes: a polynomial frequency cutoff (R l)^-l instead of exp(-c R l); radii R_n = D0 2^n / l_n instead of D(n+1)/l_n; and a Tonelli logarithmic mean instead of detect.md's balancing argument for the pointwise statement (A). My section 6 checks every step that enters. detect.md's (A), its pointwise form of (5), its mixture statements and its sparse-spectrum example do not enter; I did not check them, and they keep no status. Note that detect.md's (A) claims more than PLAN uses: a pointwise lower bound for gapless theories, where PLAN needs only the logarithmic mean.

## 8. The short-distance coefficient (13), its spatial tail, the scope of the sign failure, and (14) (PLAN 5.7, lines 414-460)

**Independent recomputation (different route from PLAN). CHECKED (this checker), Lean.** PLAN integrates by parts on R^3. I used two other routes.

1. Tensor structure. The free Maxwell stress is a conformal primary, so <tr(AJ)(x) tr(BJ)(0)> = C_T tr(A S B S)/|x|^8 for traceless A, B, with S = 1 - 2nn^T. The axis normalization fixes C_T: X = sum_B c_B f_B with c_B = A_aa + A_bb, A = diag(-1,1,0,0), so <XX>(e_mu) = 2d sum c_B^2 sigma^2 / pi^4 = 8d/pi^4 = C_T tr(A^2) = 2 C_T, hence C_T = 4d/pi^4 (Lean `shear_axis_normalization`). PLAN's route through L_A agrees: tr on two-forms of L_A L_B = 2 tr(AB) + tr A tr B (Lean `induced_trace`, all 256 pairs of matrix units, extended by bilinearity by hand).
2. Moments. The gnomonic map y -> n = (y,1)/R_y has d omega = R_y^-4 d^3y on S^3, so R_y^-8 d^3y = n_4^4 d omega. The weighted moments are ratios of uniform S^3 moments E[prod n_i^(2a_i)] = prod (2a_i - 1)!! / (4 . 6 ... (2|a| + 2)). Lean `weighted_moments`: E n_1^2 = 1/8, E n_1^4 = 3/80, E n_1^2 n_2^2 = 1/80, E n_4^2 = 5/8, E n_4^4 = 7/16, E n_1^2 n_4^2 = 1/16; `sphere_consistency` checks sum_i E n_i^2 = 1 and E n_1^2 = sum_j E n_1^2 n_j^2.

Results. tr(ASAS) = 2 - 4(n_1^2 + n_2^2) + 4(n_1^2 - n_2^2)^2 has weighted mean 6/5 (Lean `shear_bracket`). For K directly, without (6): tr(A_1 S A_2 S) with A_1 = diag(1,0,0,-1), A_2 = diag(0,1,0,-1) is 1 - 4 n_4^2 + 4(n_1^2 - n_4^2)(n_2^2 - n_4^2), with weighted mean -1/5 (Lean `crossed_bracket`). With I = (2 pi)^-3 int (1 + |y|^2)^-4 d^3y = 1/(64 pi) (radial integral pi/32; Lean `radial_constants` checks the rationals):

- t^5 l^2 Z_D -> 3dI/pi^4 = 3d/(64 pi^5), from D ~ -P/(2l) and <DD> ~ 3d/(pi^4 |x|^8 l^2) (N's anomaly constant 3 finrank/pi^4 with finrank = d);
- t^5 Z_X -> (4dI/pi^4)(6/5) = 3d/(40 pi^5);
- t^5 K -> (4dI/pi^4)(-1/5) = -d/(80 pi^5), equal to -(1/6) of the shear limit, as (6) requires when Z_D is of lower order;
- K/(l^2 Z_D) -> (-1/80)/(3/64) = -4/15 (Lean `short_distance_ratios`, both by the direct bracket and through (6)).

All three limits in (13) HOLD under U and V. The ratio 8/5 = (4 . 6/5)/3 for Z_X/(l^2 Z_D) also checks.

**Passage to the infinite spatial integral and the tail. CHECKED.** For t <= 1, t^8 times the integrand at x = ty is bounded by C R_y^-8 where tR_y <= 1 (compact all-radii bound) and by C t^2 R_y^-6 where tR_y >= 1 (the bound C w^-6 under V), so C R_y^-6 dominates. For the trace with the extra l^2, on R_y <= t^(-1/2) one has log(1/(tR_y)) >= l/2 and the anomaly gives C R_y^-8. PLAN's tail O(l^2 t^(3/2)) is correct (int_{R_y > t^-1/2} R_y^-6 d^3y ~ t^(3/2)). The tail is in fact O(l^2 t^(5/2)): between t^(-1/2) and 1/t the integrand is at most C l^2 R_y^-8, and beyond 1/t it is at most C l^2 t^2 R_y^-6, which integrates to O(l^2 t^5). The large-distance bound C w^-6 under V holds: each boosted rest leg costs E/sqrt(s), so the numerator is at most C E^4, and the spatial integral of E^3 e^(-wE) gains w^-3 twice, uniformly in mass. The extension of the time-axis anomaly to all directions uses the rotation covariance in U (section 3).

**Scope of the sign failure. CHECKED.** At leading order K + c Z_D = (d/(pi^5 t^5)) [-1/80 + 3c/(64 l^2)] (1 + o(1)), which is negative exactly when l^2 > 15c/4 (Lean `sign_failure_threshold` checks the rearrangement after multiplying by 5 l^2 > 0, which is the step done by hand). Pinned as a test: under U and V, on the selected matched vacuum, for each finite c >= 0 there is t0(c) > 0 with K(t) + c Z_D(t) < 0 for 0 < t < t0(c). It refutes, conditional on U and V and on the existence of the matched vacuum, (i) any claim that K + c Z_D >= 0 at all small t, and (ii) any R-type mean with lower endpoint 0: t^4 K ~ -d/(80 pi^5 t) makes int_0^1 t^4 (K + c Z_D) dt diverge to minus infinity. It does not bear on R as stated: with lower endpoint 1 in fixed units, a fixed bounded interval costs O(1/log T). This is the refutation of a stronger statement than R, not the failure of an inference and not a refutation of R. PLAN:427 and 460 state this scope correctly.

**(14). CHECKED.** C_D >= 0 by the spectral representation on the time axis and O(4) invariance. With t^4 d^3x dt = w^7 n_4^4 dw d omega: the strip 0 < t < T contains the positive-time hemisphere up to w = T, so (2 pi)^3 int_0^T t^4 Z_D >= Omega_+ int_0^T w^7 C_D; points with w > T^2 and t < T have |x| >= T^2/2, so int_0^T t^4 Z_D <= (Omega_+/(2 pi)^3) int_0^{T^2} w^7 C_D + C/T. With T = sqrt(R) both directions follow; the near-zero integral is finite by the anomaly. An equivalent residual, as PLAN says. Also CHECKED: int_0^{t0} t^4 Z_D ~ (3dI/pi^4)/log(1/t0).

**Citation PLAN:456.** arXiv 1703.01239 section 2.4 (pp. 13-14 of the fetched file) is titled "UV and IR Convergence [of] the Delta b-bar Integral Representation" and discusses int d^4x x^4 <Theta(x) Theta(0)>_c near fixed points. The citation is accurate as to topic. It carries no proof weight.

## 9. My own kernel work (Lean 4.36.0, arithmetic only)

File: work/lean/Check2515.lean (211 lines, SHA-256 410569180434fbeb52f017a9013f69bdecf14f1cc1cdf4fd4a0386180bc9447d), copied to my own folder on the Mac mini, "(SSD)/lean-replay/check-2515/", with a lean-toolchain file pinning leanprover/lean4:v4.36.0. Core Lean only. Proofs are plain `decide` (Bool and Int arithmetic over finite lists) or `omega` proof terms. No native_decide, no decide +kernel, no sorry, no Mathlib. Free memory before the run: 73 percent (memory_pressure). Command: ~/.elan/bin/lean -j1 -M 4000 Check2515.lean, run from that folder. One run, exit 0, about 4 s. Log: work/lean/run1.log.

What the kernel checks (and nothing more): the rest-projection integer identities and quadratic-form values (section 4); the control matrix (section 5); the face covariance table at the four axis points, the two-contraction count, the one-contraction stress coefficients, flip parity of distinct faces and the time-axis signs (section 3); the induced trace on two-forms for all pairs of 4x4 matrix units and the axis normalization C_T = 4d/pi^4 in units of d/pi^4 (section 8); the weighted S^3 moments computed from the uniform-moment formula (the formula itself is a hand input; the consistency sums cross-check it), the brackets 6/5 and -1/5, the ratios 8/5 and -4/15, the sign-threshold rearrangement, and the rational parts of q, a^2 and I. No analytic integration, limit, operator statement, existence claim or sign at large time is machine-checked.

Verbatim output:

~~~text
System-wide memory free percentage: 73%
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'Check2515.rest_forms' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2515.rest_projection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2515.shear_from_pair' depends on axioms: [propext, Quot.sound]
'Check2515.rest_upper_only' depends on axioms: [propext, Quot.sound]
'Check2515.control_matrix' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2515.face_table' does not depend on any axioms
'Check2515.pp_two_contractions' does not depend on any axioms
'Check2515.one_contraction_is_stress' does not depend on any axioms
'Check2515.distinct_faces_flip_odd' does not depend on any axioms
'Check2515.time_axis_signs' does not depend on any axioms
'Check2515.induced_trace' does not depend on any axioms
'Check2515.shear_axis_normalization' does not depend on any axioms
'Check2515.weighted_moments' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2515.sphere_consistency' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2515.shear_bracket' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2515.crossed_bracket' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2515.short_distance_ratios' depends on axioms: [propext, Classical.choice, Quot.sound]
Check2515.lean:191:45: warning: Variable name `hl` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hl

Note: This linter can be disabled with `set_option linter.unusedVariables false`
'Check2515.sign_failure_threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2515.q_normalization' does not depend on any axioms
'Check2515.anomaly_constants' does not depend on any axioms
'Check2515.radial_constants' does not depend on any axioms
~/.elan/bin/lean -j1 -M 4000 Check2515.lean  1.38s user 0.38s system 46% cpu 3.764 total
exit=0
~~~

21 theorems, 21 `#print axioms` lines, only the standard axioms or none. The one warning is a linter note: the positivity hypothesis in `sign_failure_threshold` is not needed for the integer rearrangement; it marks the hand step (multiplying by 5 l^2 > 0). I did not replay PLAN's Factors.lean, guide.py or verify.py.

## 10. Assertions about actual Wilson input, kept apart from conditional implications

Assertions about the actual matched Wilson theory, and their status:

- Existence of a MatchedRun and its refinements: CITED (WilsonProof/Construction.lean:95-103). Not verified here (house rule; brief). PLAN does not claim to have verified it (PLAN:208).
- The content of U (frame, Ward action, anomaly, OPE, correlation and product matching at order zero): CITED; the declarations say what PLAN says they say (section 3). Not replayed.
- The marked inputs of the all-radii laws are exactly r^4 J (PLAN:431): CITED, matches ScalingLimits.lean:96-114.
- What VacuumReconstruction specifies (PLAN:312): CITED, matches lines 35-40, 52-87, 92-136.
- "Neither estimate is in hand" (PLAN:9), "I cannot bound the negative part ... on the actual large-time Wilson vacuum" (PLAN:460), the weak U(1) infrared identification "not proved" (PLAN:458): accurate.
- The section 1.3 statements about the A, B, F, S and methods returns and their checks: CHECKED against the files: plan-A-astra63-check.md:118-145, 251 (Claude Opus; A not proved; reductions two-sided except the one-way (13)); plan-B-astra63-check.md:740-756 (Claude Fable; B open; (44) equivalent); plan-F-astra63-check.md:80-90 (Claude Opus; a method failure, not a counterexample); plan-F-reopened-astra63-check.md:248-280, 444 (Claude Opus; (22) equivalent to F); plan-repair-F-fable-check.md:406-445, 545 (gpt-6.3-astra check of the Claude Fable repair; repair failed its deliverable; W:(45) first unproved); prior/openai-dec-methods-astra63-check.md:187-245 (Claude Opus; no strict reduction); plan-S-astra63-check.md:341-355, 528-548, 563 (Claude Opus; (14) argued, (21) first missing). All accurate.

Conditional implications (true as implications, by my check): (6) under V; R and T imply X0 under V; X0 implies a gap under V and Q; a gap implies R and T under V; (1) and the successive fusion under U; (7) under U and V; (8) under U, V and the extra reflection positivity; (13) and (14) under U and V.

The extra hypotheses, tested against what PLAN claims:

- V: most of its substance is in N (section 4). PLAN keeps it as a hypothesis. Safe.
- Q: not in N (section 6). PLAN never claims it for the Wilson phase. N gives a smeared form of the charge identity and a cyclic vacuum; the point-field energy bounds, the net affiliation and the product bounds are absent.
- The reflection positivity for (8): N's phases carry positive Wightman inner products and a Euclidean continuation; the point-insertion form PLAN uses (separated limits of Gaussian translates with finite quadratic forms) is an extra input, labelled as such (PLAN:327).
- No hidden domain, charge or locality assumption enters (1), (5), (6), (7), (13) or (14) beyond U and V.

## 11. Allocation, gates, counts, stops, repair and tests (PLAN 1.3 and 3)

**Allocation against the returns.** PLAN's ranking (PLAN:74-80) rests on accurate statements of the A, B, F, S and methods returns and checks (section 10). "No further F allocation now" is an allocation choice, not a test: it closes nothing, and F stays open (row 2513). The ranking itself is ARGUED; nothing in the record contradicts it. Each author job is one wave; each return gets one check by a model other than its author at top effort (Claude Fable or Claude Opus for gpt-6.3-astra authors; gpt-6.3-astra for a Claude repair), which meets rule 14 (b) as amended by row 2491. The repair author differs from the line's author, as rule 13 (g) requires. S+ is a new comparison, not a verification or replay of the base, which the owner's 2026-12-19 rule forbids (PLAN:79 draws the same line).

**Decision tests I would use, pinned.**

1. Gate check before each author dispatch (row 2337 logistics: the lead checks the G1' header, the G2 blocklist and G3 mechanically, at most one current-model proof brief per wave; checks exempt). R, T and S+ each carry the three-line header. G3: sides free in all three. G1': R and T name their discriminating step and controls (free Maxwell, weak 4D U(1) and 5D SU(2), coexistence twins, a hidden spectator, a thin slab); S+ names its handover gap (14) -> (21). My record search found no earlier row or K3 on this mechanism. G2 blocklist (cmteq-owner-decisions-neon.md:67): the named items are (3.7)/L_low, (BI)/(BI-chi) and H4/cylinder tail; R, T and S+ are none of these. Its clause "stronger than target in a comparator" means a comparator where the gap holds and the brief's inequality fails; under V a gap implies R and T, so neither is hit. Its clause "sandwiched between trace bounds" comes from row 2335 and means the heat-trace thresholds theta(k), theta(2k); it does not mean the stress trace in T. A string-level reading would misfire on T, so pin that clause to its row 2335 meaning before any use. G2 has had no rule 14 (b) check, so it can defer a run, not reject one (committee-Y/opus/index.md:46-50; row 2499). Neon's reversal trigger for Q5 (cmteq-owner-decisions-neon.md:71, "tighten to strict G1-G3" after waves without a checked low-block estimate) is not in row 2337's logistics, is unchecked, and predates the owner's 2026-12-20 request for this plan; it cannot block these dispatches unless pinned and checked first.
2. Progress (house rule; rule 13 (d); r8:50). A return moves only if it proves a new input on the selected vacuum, with its witness fingerprint (PLAN rule 2), and its one check confirms it; or if a check shows a strict weakening on the Wilson class with the converse failing on that class. An outside comparator shows no strict weakening. Equivalent forms (the G form of R in (7), (14), X0 given R and T) do not move. A proved R or a proved T is a proved new input; given it, the remaining one is of gap strength on that vacuum (section 2).
3. Kill kinds (rule 13 (g)). K1 only by a counterexample on the Wilson vacuum at the stated quantifiers; an outside control cannot refute R or T (both texts say so). K2 a failed step with room for correction; K3 a failed style; OPEN with no failed step is neither.
4. Counts (rule 13 (c), verbatim: "two rounds of a line without a proved lemma at a named coupling in the band end that line"; row 2499: no added exceptions). R: PLAN section 5 is round one, the R dispatch round two. A continuum estimate is never "a lemma at a named coupling in the band", so unless the R dispatch brings a checked proof or a checked K1, the R line ends by K4 after it. T: round one. S+: see the corrected sentence below. Any K4 used to end a line is itself a test under rule 14 (a) and needs one rule 14 (b) check of its text and scope first (row 2499 note; PLAN rule 7).
5. Repair (rule 13 (g); PLAN rule 6). One repair P in this allocation, for an eligible K2 or K3, or a K4 end whose last failure was K2 or K3. Author: the Claude model that did not diagnose; check 4c by gpt-6.3-astra. A failed repair closes the repaired line. Other eligible lines wait for a new decision; they are not closed. My check finds no defect in order 0 that needs the slot, so it stays free for R, T or S+.
6. Tests (rule 14). Any verdict used to stop or steer (a K-label, a gate, a scope finding) is pinned with its text and checked once at top effort by a non-author before use, and recorded in library/test-registry.md; a wrong test reopens what it rejected, in registry order. This check is the one check for the scoped obstruction (13) and for the two method failures (PLAN:204, 336); their pinned scopes are in sections 5 and 8.
7. Review triggers. Row 2340 triggers (a new top-model crux return, a concrete G1'-passing mechanism from a scan or row, an owner target or gate change) plus PLAN rule 7's list. Both R and T holding on one witness triggers immediate review of Q and the same-theory map (PLAN rule 4).

**Wording that changes action, and a corrected sentence.** PLAN:187 says: "Count §5 here as round one of R, the R dispatch as round two, T as one, row 2506 and S+ as two on that comparison if counted as one line." The clause "if counted as one line" leaves open what happens after S+. Under PLAN's next sentence the S+ check will identify S+ as the continuation of row 2506 (the S+ G1' line says so). If rule 13 (c) then applies, S+ ends the S line whatever it returns, because no perturbative comparison can contain a lemma at a named coupling in the band; that would stop the (S) obligation of the finish contract by a crux kill rule. Rule 13 applies "to every crux row", and rule 13 (a) describes a crux row as naming one inequality at a named coupling or scale; S+ names an identification equality. Corrected sentence (my proposal, ARGUED from the rule text):

> Count §5 as round one of R and the R dispatch as round two; T is round one. S+ continues the comparison of row 2506 and is recorded as its round two. Rule 13 governs crux rows, which name one inequality at a named coupling or scale; S+ names an identification equality, so rule 13 (c) does not end the S line, and any S work after S+ needs a new decision under rule 4. If the lead or the owner instead treats the S comparison as a crux line, S+ is its last ordinary round whatever it returns, and that use of rule 13 (c) is a test that needs its rule 14 (b) check before it stops the line.

**Dispatches that survive a failure elsewhere.**

- S+ survives every outcome of R and T and every failure in PLAN section 5. It depends on none of U's infrared content, V, Q, (1) or (9).
- T survives a failure of (1), (7), (8), Q or R. It is stated with J directly. Under V it is necessary for a gap, so a checked refutation on the Wilson vacuum would refute the gap for that vacuum (under V), and a proof is a real infrared input.
- R survives a failure of the scalar realization ((1), (7), (8)) and of Q as a standalone Wilson estimate. Its use toward the gap needs T, V and Q on the same witness.
- The pairing "R and T give the gap" needs V and Q. If Q cannot be supplied or replaced on the selected phase, suspend the pairing (PLAN rule 1); R and T then keep only their standalone value.

## 12. Claim register

Premises: U = content of one MatchedRefinement (PLAN:210); V = spectral reading (PLAN:211, 278-283); Q = PLAN:348-352; RP = the extra reflection positivity of PLAN:327. "None found" in the last column means I found no unsupported line in that claim.

| ID | PLAN lines | Claim | Premises | Verdict | Reasoning | First unsupported line, kind |
|---|---|---|---|---|---|---|
| C1 | 19-23 | Target: Clay existence and gap in one vacuum, finite-order predictions | none | HOLD | sec. 1 | none found |
| C2 | 29-37 | Definitions of J, D, X, Y_i, Z_AB, M_T; Gaussian convention | none | HOLD | sec. 2 | none found |
| C3 | 41-42 | R and T on the matched Wilson vacuum | none | OPEN | nobody proves either | PLAN:41 is the first unproved physical premise |
| C4 | 45-48 | Z_X = (2/3) Z_D - 6K | V | HOLD | sec. 4; Lean | none found |
| C5 | 49 | R and T give M_T(Z_X) -> 0 on the T-good sequence; with Q, a gapless theory has a positive lower log mean of Z_X | V; V, Q | HOLD | secs. 2, 6 | none found |
| C6 | 51 | A gap gives R and T; spin-two and scalar falsifiers; the pair has gap strength; no strict separation on the Wilson class | V | HOLD | sec. 2 | none found |
| C7 | 53, 425 | K/Z_D ~ -(4/15) log^2(1/t) as t -> 0 | U, V | HOLD | sec. 8; Lean | none found |
| C8 | 74-80 | Background on A, B, F, S, methods and the outside thread | none | HOLD | sec. 10 | PLAN:80 "earlier scopes" is loose (detect.md was at the checked commit, outside the checked items); no action changes |
| C9 | 56-72 | Allocation: models, one author per wave, one non-author check per return, repair author | rules 13 (g), 14 (b); rows 2337, 2491 | HOLD | sec. 11 | none found |
| C10 | 99-174 | Texts R, T, S+, C, P are dispatchable; gate headers present | row 2337; owner frame 2026-12-20 | HOLD | sec. 11 | none found |
| C11 | 183-186, 188-189 | Return rules 1-4, 6, 7 | rules 12-14 | HOLD | sec. 11 | none found |
| C12 | 187 | Return rule 5 (counts) | rule 13 (c); row 2499 | HOLD for R and T; OPEN for S+ | sec. 11 | PLAN:187 "if counted as one line" leaves the S+ consequence undecided; corrected sentence in sec. 11 |
| C13 | 193 | No owner input needed | house rules | HOLD | none | none found |
| C14 | 202 | Falsifier guide | none | GUIDE only, as labelled | not a proof step | none found |
| C15 | 204 | Control matrix; positivity alone gives no lower sign | none | HOLD | sec. 5; Lean | none found; a method failure, not a refutation of R |
| C16 | 210-214 | U, V, Q stated as hypotheses; detect.md unchecked and used only as a source of method | none | HOLD | secs. 3, 4, 6, 7 | none found |
| C17 | 218-271 | The angular fusion (1) with q -> 1, uniform in spectator distance | U | HOLD | sec. 3; Lean | none found |
| C18 | 273 | Successive fusion gives <Y_1 Y_2>_c | U | HOLD | sec. 3 | none found |
| C19 | 278-283, 300-310 | Shell form of V from a positive covariant transverse matrix measure | that measure and the Euclidean reading | HOLD | sec. 4 | none found |
| C20 | 285-298 | (5), (6), K <= Z_D/9 only | V | HOLD | sec. 4; Lean | none found |
| C21 | 312 | What N's VacuumReconstruction specifies | none | HOLD (CITED) | sec. 4 | none found |
| C22 | 317-323 | (7) | U, V | HOLD | sec. 5 | none found |
| C23 | 325 | The G form of R is equivalent to R | U, V | HOLD (an equivalence; not progress) | sec. 5 | none found |
| C24 | 327-334 | (8) | U, V, RP | HOLD | sec. 5 | none found |
| C25 | 336 | The reverse Gram use fails; R is not refuted | none | HOLD | sec. 5 | none found; a method failure |
| C26 | 341-409 | (9): envelope, (10), iteration, frequency hole, (11), vacuum comparison, (12), logarithmic cost | V, Q | HOLD | sec. 6 | PLAN:362 "at most 2x(u+l)^2" needs a fixed constant in place of 2; absorbed in (10); no effect |
| C27 | 411 | Conditional detector and its converse | V, Q, nontriviality | HOLD | sec. 6 | none found |
| C28 | 416-426 | The three limits in (13) | U, V | HOLD | sec. 8; Lean; recomputed by a different route | none found |
| C29 | 427, 460 | For each c, K + c Z_D < 0 at all small t; no bearing on R's late mean | U, V | HOLD | sec. 8 | none found; refutes a stronger statement, not R |
| C30 | 429-431 | Domination; tail O(l^2 t^(3/2)) | U, V | HOLD (tail is in fact O(l^2 t^(5/2))) | sec. 8 | none found |
| C31 | 433-446 | Shear integral; bracket 6/5; moments | U (Maxwell point limit) | HOLD | sec. 8; Lean | none found |
| C32 | 448-454 | (14) | U, V | HOLD (an equivalent residual) | sec. 8 | none found |
| C33 | 456 | Procházka-Zwicky section 2.4 topic | none | HOLD (topic only) | sec. 8 | none found |
| C34 | 458 | Controls and their scopes | none | HOLD (ARGUED; scopes accurate) | secs. 6, 8 | none found |
| C35 | 460 | First physical step OPEN; positive part bounded by (1/9 + c) Z_D | V | HOLD | sec. 5 | none found |
| C36 | 465-517 | Author's Lean record | none | not replayed (reproduction is not a check); my own kernel work covers the arithmetic my verdicts use | sec. 9 | none |
| C37 | 521 | RESULT line | none | HOLD | all sections | none found |
| C38 | 348-352 | Q on the selected Wilson phase | none | OPEN | sec. 6 | first unproved premise of the pairing after R and T |
| C39 | 141-147 | The S+ equalities (14), then (21) | none | OPEN | row 2507 | as in row 2507 |

**FAIL: none.** No inference in PLAN fails. No conclusion of PLAN is refuted. The only refutation in PLAN is its own (C29): conditional on U and V it refutes the all-scales sign, a stronger statement than R. The two failures in PLAN (C15, C25) are failures of methods, not refutations of R. The first unsupported line in the mathematics: none found. The first unproved premise on the actual Wilson vacuum: R (PLAN:41), then T (PLAN:42) and Q (PLAN:348-352) on the same phase. The first wording that changes action: PLAN:187.

## 13. What survives, and what is missing on a common physical vacuum

**Proved new input or strict weakening: none survives on the Wilson class, and PLAN claims none.** Every result in section 5 is a conditional implication or an equivalence. Under V and Q, R and T together are equivalent to the gap; given either one, the other is equivalent to the gap. The separations by free Maxwell and the canonical scalar are on other families (r8:50). What survives is a set of checked conditional tools: (1) and the successive fusion (U); (5), (6) and the shell-form lemma (V); (7) and the equivalence of its G form (U, V); (8) (U, V, RP); (9) (V, Q); (13) and (14) (U, V); and the scoped obstruction to an all-scales sign.

**Missing quantities on one common physical vacuum** (one MatchedRun, one period sequence, one refinement, one selected character, one stress, one extraction):

1. R: liminf_T M_T(K + c Z_D) >= 0 for one finite c, against every late T.
2. T: liminf_T M_T(Z_D) = 0 on the same witness.
3. Q on the same phase: energy bounds ||P_b W_ij P_b|| <= C(1+b)^p for the point curls; closable time-smeared point fields affiliated with a covariant local von Neumann net, with cyclic local algebras; the rotation-charge identity on the whole space for compact time averages; energy bounds for products and adjoint words.
4. V on the same phase: the shell form and its Euclidean reading derived from N's reconstruction (the substance is in N; not replayed).
5. The identification obligation on the same theory: (14), then (21), then z -> 0, T -> infinity, calibration, several insertions and the operator product expansion (row 2507).
6. Nontriviality is supplied by the anomaly (C28). Unique vacuum per phase is CITED from N's phase axioms. The full group quantifier remains: PLAN works at SU(2) with a group-free implication.

## 14. Verdict: what is safe to send

1. **Order 0 (this check) clears the plan.** I found no false statement and no failed inference in PLAN or its section 5. Every proved claim holds at its stated premises. The first attempt proves conditional tools, not Wilson input.
2. **Safe to send now, in PLAN's order, each with its one check: R, T and S+, with the texts as written** (plus the lead's frame, the process appendix and a footer). All three pass the row 2337 mechanical gate check. G2 can defer, not reject. Before S+ returns, settle its count with the corrected sentence in section 11.
3. **Not safe:** no use of any section 5 result as a Wilson estimate; no use of the pairing toward a gap without V and Q on the same phase; no use of (13) against R as stated (with lower endpoint 1).
4. **What survives a failure elsewhere:** S+ (fully independent); T (independent of the scalar realization, Q and R); R as a standalone estimate (independent of the scalar realization and Q).
5. **What remains to be proved:** R, T and Q on one common witness, V from N, the identification chain from (14), and the gap.

Expected difficulty (ARGUED, no effect on the verdict): the discriminating content sits almost entirely in R; I expect R on the Wilson vacuum to be as hard as the gap.

RESULT: PLAN and its section 5 HOLD at their stated premises; nothing FAILED. CHECKED here, by my own derivations and my own Lean 4.36.0 file (21 theorems, standard axioms or none, exit 0): (1) and the successive fusion under U; (5), (6) and the shell form under V; (7), (8) and the equivalence of the G form of R; the full-spectrum implication (9) under V and Q; (13), recomputed by a different route (t^5 l^2 Z_D -> 3dI/pi^4, t^5 Z_X -> (24/5) dI/pi^4, K/(l^2 Z_D) -> -4/15, I = 1/(64 pi)), with tail O(l^2 t^(3/2)) (in fact O(l^2 t^(5/2))); and (14) as an equivalent residual. The sign failure refutes, under U and V, only a sign valid at all small times or a mean starting at 0; it does not bear on R. No proved Wilson input or strict weakening survives; R and T together are of gap strength under V and Q. Safe to dispatch: R, T, S+ as written, with one check each. One wording repair: PLAN:187 (the S+ count) changes action; corrected sentence in section 11. First unproved step: R on one matched vacuum, then T and Q on the same phase.
