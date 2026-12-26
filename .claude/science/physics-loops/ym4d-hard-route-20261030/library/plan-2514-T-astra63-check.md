# Check 2519: single top-effort check of INPUT = library/plan-2514-T-astra63.md (row 2518)

Checker: Claude Opus 5.5 (max effort), FINISH row 2519, order 2c of the row 2514 plan.
Brief: committee-Y/BRIEF-2519.txt (plan text C + process appendix + footer).
Status: COMPLETE (written as the check went; the RESULT line is at the end).

## 0. Sources read (primary)

- INPUT: LANE/library/plan-2514-T-astra63.md, read in full (623 lines); its Lean file, script, logs and checkpoint in LANE/ym4d-plan-2514/T-2518/.
- BRIEF: LANE/committee-Y/BRIEF-2518.txt (owner frame, text T, appendix, footer), read in full. C text: LANE/ym4d-plan-2514/C.txt.
- PLAN: LANE/library/next-plan-2514-astra63.md, read in full (521 lines), in particular the order table (line 66: "Test scale summation, subtractions, and actual infrared content."), §3 rules 1-7 (lines 177-189), §5.3-5.7.
- FINISH.md rules 12-14 (lines 69-71) and rows 2514-2519.
- N = November release (on the Mac mini, staged by the lead): CorrelationHierarchy.lean (OPE law lines 80-88; Reconstructed 117-143; centeredTrace 150-152; TraceTest 177-197), Existence.lean, PerturbativeMatching.lean, WilsonProof/Construction.lean, Wightman.lean (W0-W3), VacuumReconstruction.lean (minkowskiStress 35-40; ContinuedStress 52-87; PhaseSource 92-136; Phases 139-149), StressTensor.lean (Ward laws 41-91), FreeFields.lean (covariance 58-75; stressValue 90-95), MaxwellReference.lean, PerturbativeMatching/{Measurement, Correlations, OperatorProducts, Reference}.lean, lean/MSOrdinaryOPE.lean (ExteriorExpansion 43-64).
- I derived the load-bearing steps below before reading the earlier verdicts (row 2515 check of PLAN). The outside thread was not used: INPUT does not rely on it (T-2518/checkpoint.md).

## 1. Verdict

**VERDICT (CHECKED, this checker).** T is OPEN on every matched witness. INPUT gives no proof and no counterexample, and I find none. The PROVED items of INPUT hold as written proofs at their stated hypotheses. One arithmetic slip in §8 changes no conclusion. No load-bearing step fails.

Counts over the 50 consequential claims of §3 below: **47 HOLD, 1 FAIL, 2 OPEN.** The FAIL is the slip in INPUT L505. The two OPEN items are T itself and its restatement (31).

**First unproved step: T itself.** Its plainest equivalent on the same witness is the E form of (6):

    liminf_{R→∞} (log R)^(-1) ∫_{1/R ≤ m < 1} dμ(s)/s = 0,   μ = σ_D/s^2 = 9 ρ_0,  m = √s,

equivalently (17), liminf_U U^(-1) ∫_1^U f = 0, or (31). The proved infrared content stops at μ((0,1]) < ∞, that is (2): Z = o(t^-3) and ∫_1^∞ t^2 Z < ∞. The missing step is one more inverse power of s, with logarithmic tolerance and only along a subsequence.

**New proved input.** The two-point part of PLAN's hypothesis V (PLAN:276-283, 300-312) holds on the selected phase of any matched witness. It follows from N's Wightman axiom W0 (with its unique vacuum) and N's phase source. Its consequences are (1) and (2). Hypothesis Q (PLAN:348-352) is not touched.

**Corrections (pinned in §11).** (a) INPUT L505: the left side of (28) divided by U tends to 3f_*/2, not f_*. (b) INPUT L521 and L9: (31) is T in new coordinates. By (26) and (29) its finite-arm three-point readings are fixed functionals of the trace two-point function, up to errors that (31) absorbs. A proof of (31) needs exactly the late two-point information that T needs. Under PLAN rule 3 it is "a new coordinate for the remainder", not a new target.

## 2. Setting of the estimate

- **Group and action.** Any compact simple g (N/Geometry.lean:25-45), SU(2) included. The November Wilson density with the fundamental trace (N/WilsonLattice.lean:20-33, 54-57).
- **Witness.** One frozen MatchedRun, strictly increasing periods, and the refinement returned on that input (INPUT L23). The result is universal over these choices, so PLAN rule 2's fingerprint condition holds by specialization. Neither INPUT nor I replay the base.
- **Field.** D = centeredTrace of the selected character (N/CorrelationHierarchy.lean:150-152), the Ward trace of the continued stress, and J^c = J - <J>. D has zero mean, so the connected and full correlators agree.
- **Coupling.** Only N's measured coupling g_a at short radii a, with ℓ_a g_a^2 → κ in (0,∞) by the one-loop law. No bare coupling. No coupling in the band.
- **Physical scale.** One fixed physical unit. All late scales r = e^u, t, U, V use it.
- **Limit order.** N's order (full mesh limit at fixed volume, then volume; N/WilsonLattice.lean:70-77), then the selected phase (N/VacuumReconstruction.lean:139-149), then L → ∞ in the Gaussian at fixed t > 0, then the lower limit in T. For P_n: b ↓ 0 at fixed r, then u → ∞. For (29)-(31) the arms b_j = r^(-p_j) move with r; there is no collision limit. N(r) needs R → ∞ at fixed r, but (22)-(31) do not use it (H_p uses R = 2r).
- **Uniformity.** (7) holds uniformly in r ≥ 1. The constants in (20) depend on the witness, the cutoff and ε only. C_* in (29) is independent of u. The endpoint conversions keep one witness and one sequence of good endpoints (§5).
- **Compatibility with the other inputs.** No step of the T return uses R, Q, the infrared content of PLAN's U, or PLAN (9). The proved V part can replace the V hypothesis in the two-point steps of R (PLAN (5), (6)). I did not check R's other uses of V.
- **Scalar condition, not a spectral bound.** T constrains the trace channel ρ_0 only. It bounds neither ρ_2 nor any other sector. INPUT says this (L5, L519).

## 3. Claim register

Hypotheses: **N-W** = the frozen witness and N's statements read as hypotheses (W0-W3, ContinuedStress, PhaseSource, Ward laws, OPE law CorrelationHierarchy.lean:80-88, Measurement, Reference). "Checked" means checked by me in the derivations of §4, unless a Lean theorem of §12 is named. "Surviving" gives the strongest statement I can certify.

| ID | INPUT | Claim | Hyp. | Verdict | Proof or objection | Surviving statement |
|---|---|---|---|---|---|---|
| C1 | L19 | Free massless scalar: C_D = 96 g0^2/r^8, t^5 Z constant; compensator identity | free field | HOLD | Δ r^p = p(p+2) r^(p-2); (1/4)·2·8·24 = 96 (Lean `scalarAndGamma`); identity by parts | as stated; an outside control that fails the UV test |
| C2 | L25 | Minkowski stress entries; metric trace = Euclidean trace label | N-W | HOLD | read against VacuumReconstruction.lean:35-40 | as stated |
| C3 | L33-39 | Positive matrix measure on the closed forward cone, no origin atom, polynomial growth, unique | N-W (W0 incl. unique vacuum) | HOLD | P({0}) = vacuum projection; centered vectors orthogonal to Ω; bump tests give growth | as stated |
| C4 | L41-47 | Phase-source Euclidean correlators = Laplace transform of that measure | N-W (PhaseSource) | HOLD | holomorphic tube functions with equal tempered boundary values agree (Cauchy-Riemann in Fourier variables); argument checked, N declarations read, not replayed | as stated |
| C5 | L49-58 | Orbit smoothing; rest form s^2{\|trQ\|^2 ρ0 + (‖Q‖^2 - \|trQ\|^2/3) ρ2}; null orbit only pp, trace zero | C3, C4 | HOLD | standard orbit argument (also checked for PLAN:300-310 in row 2515) | as stated |
| C6 | L60-68 | T_44 numerator \|k\|^4(dρ0 + (2/3)dρ2); ρ_i((0,1]) < ∞; μ = 9ρ0, σ_D = s^2 μ | C5 | HOLD | test kk^T/s; annulus 1 ≤ \|k\| ≤ 2 bound (Lean `restContractions`) | as stated |
| C7 | L70-76 | (1) for C_D(x,t) and Z(t); Z > 0 | C3-C6 | HOLD | Gaussian → (2π)^3 δ(k); monotone convergence | as stated |
| C8 | L81-93 | (2): Z = o(t^-3), C_D = o(r^-6), ∫_1^∞ t^2 Z < ∞, ∫_1^∞ r^5 C_D < ∞; C_D decreasing | (1) | HOLD | C_D = 2π r^-2 ∫ s^2 Q(mr) dμ, Q = zK_1(z) ≤ (1+z)e^-z; dominated convergence; Γ(3,m) | as stated, no rate |
| C9 | L95-101 | (3): t^5 ℓ_t^2 Z → AI, F(1/q) ~ AI/log q | (2), anomaly (CorrelationHierarchy.lean:194-196) | HOLD | rescaling, t^8 C_D(tR) ≤ C R^-6, split at R = t^(-1/2) | as stated |
| C10 | L103-117 | (4), (5): F(T) = 12∫P(mT)dμ/s; E(1/q) ~ B(1/q) ~ AI/(12 log q) | (1), (3) | HOLD | 4! = 24 (Lean); band bound O(1/log^2 b); doubling bands | as stated |
| C11 | L119-125 | (6): F-test ⟺ E-test (T = √R); B-test sufficient | (5), C8 | HOLD | below 1/R: P(z) ≤ z^5/120, cost T^5 R^-3 μ(0,1] → 0 | as stated |
| C12 | L128-132 | L repair: L ≥ E/4, L(R^(1/3)) ≤ E(R) + R^(-2/3) μ(0,1] | (1) | HOLD | kernel [s/(s+z)]^2 | L-test ⟺ E-test ⟺ T |
| C13 | L134 | Atoms: E-test passes, B-test fails; dμ = c ds gives 24c; ds/log(1/√s) gives T with divergent inverse moment; o(t^-3) optimal | positive measures | HOLD | atom bounds recomputed | B-test strictly stronger than T on positive measures |
| C14 | L136 | UV-completed falsifiers keep coefficient A; two-point only | positive measures | HOLD | unit density → 24 t^-5, constant 24/I | positive covariant transverse data with N's anomaly can fail T |
| C15 | L140-159 | (7) uniform in r ≥ 1; (8) for p > 16 | N-W | HOLD | from (9) and the OPE law at its actual quantifiers (§4.3) | as stated |
| C16 | L161-165 | (9) exact finite Ward identity | N-W (StressTensor.lean translation flux) | HOLD | divergence of z_b G_ab; hole terms 2A_b + r C_D' | as stated |
| C17 | L171-178 | Signed-axis invariants through weight 4 = span{1,P}; M_a P = α_a D + β_a 1; \|a^4/α_a\| = O(1/ℓ_a) | N-W | HOLD | colour + flips + permutations (Lean `invariantDimensions`, `axisSigns`, `twoContractionNorm`) | as stated; reflections needed (orientation-preserving group also fixes F∧F) |
| C18 | L180 | V_a, U_a expansions to o(g_a^2) on separated compacts | N-W | HOLD | argument level; uses Reference series and compact uniformity | as stated |
| C19 | L182 | Free three-P function vanishes on every separated triangle, collinear included | free field | HOLD | Λ^2(reflection) anticommutes with Hodge star ⇒ tr(ABC) = 0; double curl = (4/\|x\|^2)Λ^2(S') proved by hand (Lean `doubleCurlIsWedgeReflection`, `reflectionAnticommutesHodge`, `freeThreePVanishes`, control `twoReflectionsNonzero`) | as stated |
| C20 | L184-188 | tr H_a = o(g_a^2) | C18, C19 | HOLD | θ_a = O(g^2), <UUU> = O(g) | in fact O(g^3) |
| C21 | L190-198 | (10) h = 2B_a - O_a + o(g^2); (11) h = 8 - 2/ℓ + o(1/ℓ) | C16, C20, oneLoop | HOLD | integrate ∂_ℓ log C_D order by order; linear coefficient must vanish (else √ℓ term) | as stated |
| C22 | L201-218 | (12); outer coefficients vanish as K → ∞; inner flux constant in v; λ(b) = 4 - (1+o(1))/ℓ_b; (7) with uniform O(b^(1/2)) | N-W incl. MSOrdinaryOPE | HOLD | form of (12) matched to MSOrdinaryOPE.lean:43-64; λ := A_b(1)/C_D(1) and C_D(r) ≤ C_D(1) give the uniform error; FormalConversion not read | as stated |
| C23 | L223-263 | Exterior: N(r) exists; only the null stress orbit can contribute; \|A^out_R - N\| ≤ C d w(R) | N-W | HOLD | bound arithmetic and null-only step checked; OS vector construction checked as an argument only; not load-bearing for (22)-(31) | as stated |
| C24 | L268-273 | (14) collar integral = -(1+o(1)) C_D(r)/(2 log(1/b)) at fixed r | (7) | HOLD | A_b - A_{b^2}; λ(b) - λ(b^2) = -(1+o(1))/(2ℓ_b) | pointwise positivity of the three-trace function on all separated triangles is false on every witness |
| C25 | L275-282 | (15) W, H_40 with errors e^-2u, e^-12u | (8) | HOLD | 2/20 - 2/40 = 1/20 (Lean `collarCoefficients`) | as stated |
| C26 | L284-288 | (16) ∫_{-∞}^U e^(8u)(S_* - N) du = -f(U) | (7), (9), (3) | HOLD | S_* - N = -(r∂_r + 8)C; f(-∞) = 0 | as stated |
| C27 | L290-294 | (17) T ⟺ liminf U^(-1)∫_1^U f = 0 | (2), anomaly | HOLD | hemisphere at radius T and T^2; spatial tail o(T^-1); T = e^(U/2) | as stated (same residual as PLAN (14), now without V) |
| C28 | L296-305 | (18) B_U = U f(U) - f(1) + ∫(1+o(1)) f + O(1); upper bound ⟺ T | (15) | HOLD | integration by parts; U in [V/2, V] | as stated |
| C29 | L307-319 | (19) one-sided smoothed test ⟺ T | (15) | HOLD | v g' + (3/2) g ≤ [J]_- + C v e^(-2v); exchange of integrals | as stated |
| C30 | L321 | Sign guide: H_40 ≥ (1+ε)W eventually ⇒ f = O(u^-c); bare sign insufficient | (15) | HOLD | (u^c f)' ≤ C u^c e^(-2u) | as stated |
| C31 | L326-333 | (20) \|A_b - λ C_D\| ≤ C_ε(b^(2-ε) r^-1 √C_D + b^(7-ε)) | N-W, (21) | HOLD | OPE through cutoff 10; grades ≤ 5 cancel exactly; C_D ≤ C r^-2 | as stated |
| C32 | L335-346 | (21) \|<X(0) D(r e_4)>\| ≤ C_X r^-1 √C_D(r) | N-W (implements, VacuumReconstruction.lean:65-72) | HOLD | timelike projection only; boost bound via Weyl trick; ∫ e^(-rk) k dk = r^-2 | as stated |
| C33 | L348-350 | No signed-axis invariant at weight 5 | free field | HOLD | central inversion acts by (-1)^w | as stated |
| C34 | L352-371 | (22)-(25), p = 8/5, q = 32, γ = 1/10; (25) ⟺ T | (20), (7) | HOLD | 19/16, -9/8, 1/8 margins (Lean `collarCoefficients`, `powerCounting`) | as stated |
| C35 | L373 | (25) is not a strict reduction | - | HOLD | equivalence both ways | as stated |
| C36 | L378-394 | (26) P_∥ = C + 2h_0 > 0, 3P_⊥ = C - 2h_0 | N-W, (7), (27) | HOLD | §4.6 | as stated |
| C37 | L396-406 | (27); dλ/d log b = (-1+o(1))/ℓ_b^2; four-axis average = sphere average = C/2 | N-W | HOLD | expansion of (27) through g^4; equal fixed spaces for O(4) and signed axes | as stated |
| C38 | L408-418 | P_i - P_j = -2<(J_ii - J_jj) D>, P_i = C - 2<J_ii D>; ℓ_b^2 θ_b^2 → 1/4 | N-W, free field | HOLD | single contraction 8τ_k/π^2; N's stressValue gives J_kk = τ_k (Lean `stressIsTauAndSingleEdge`, `axisSigns`) | as stated |
| C39 | L420-424 | a + 3d = C, (r^4 a)' = r^3 C, a = -h_0; spectral cross-check | (1), conservation | HOLD | Lean `conservationCoefficients`, `restContractions`; (r^4 I_4)' = -3 r^3 s I_2 by parts | as stated |
| C40 | L426-434 | (28) and its equivalence to T | (26) | HOLD | B_0' = 4B_0 - f; U in [V/6, V/3] (Lean `sectionSevenIdentities`) | as stated |
| C41 | L436 | Constant-tail values; pointwise (u+1)L ≤ 9uT_⊥ stronger than T on spectral data; L ≤ 9T_⊥ at all distances false; T_⊥ > 0 at arbitrarily large r | (26), (2) | HOLD | B_0(-∞) = 0; (r^6 h_0)' = r^5(2h_0 - C) | as stated |
| C42 | L441-487 | (29) finite-arm bound; (30) | N-W, (20), (21) | HOLD | Lagrange weights kill the quadratic (Lean `lagrangeAtZero`); √u z_j → A^(1/4)/√p_j; grade 5 costs ℓ_b^2 b^(1-ε)(C + h_0) | as stated |
| C43 | L489-500 | (31) necessary and sufficient for T on the frozen witness | (28), (29) | HOLD | 4∫B_0 = ∫f + B_0(U) - B_0(u_0); absorb δ(∫f + B_0(U)) | as stated |
| C44 | L505 | §8: spectral positivity cannot give (31); "(28) divided by U tends to f_*" | positive data | **FAIL** (value only) | f → f_*, B_0 → f_*/4 give f_* + 2·f_*/4 = 3f_*/2 | (28)/U → 3f_*/2 > 0; the refutation of the positivity method survives |
| C45 | L507 | Fixed-length danger: a mixed scalar can dominate at r^-6 | positive data | HOLD | radial substitution | as stated (a guide) |
| C46 | L509-517 | Controls table | each row's scope | HOLD | §8; FormalConversion citation in the U(1) row not checked; gap-select/gap-wpar/WilsonLattice lines read | as stated |
| C47 | L519 | Gap ⇒ T; refutation of T on a witness rules out a gap there | (1) | HOLD | threshold exponential | as stated |
| C48 | L9, L521 | First unproved step is (31); "a question about the actual Yang-Mills scalar three-point function" | - | **OPEN**, with correction | (31) ⟺ T by C43; its readings are two-point functionals by (26), (29) | §11 (b) |
| C49 | L9, L622 | T for pure SU(2) (and general g) | - | **OPEN** | no proof, no counterexample | - |
| C50 | L527-531 | Author's Lean scope: arithmetic only, 23 theorems | - | HOLD | as described; lead re-ran it (FINISH row 2518); my reconstruction is independent (§12) | as stated |

Not counted (not consequential): the expert prompt and question audit (L1-5), and the KS, PZ and HM citations (L21). I did not check those citations; INPUT uses none of them in a proof.

## 4. My derivations of the load-bearing steps (CHECKED, this checker)

I derived each step below before reading any earlier verdict.

### 4.1 Spectral input: (1) and (2)

- W0 gives a spectral representation of translations, positive energy and a unique vacuum. The spectral projection of {0} projects onto translation-invariant vectors, which are multiples of Ω. Each centered stress vector v_j(f) = A_j(f)Ω is orthogonal to Ω. Hence the matrix measure dM_jl has no atom at p = 0. Positivity and forward support follow from the PVM. Polynomial growth follows from rescaled bump tests.
- Conservation gives p^μ M_{μν,·} = 0. Covariance and the orbit argument give the rest form. At rest the momentum is (0,0,0,m), the transverse space is spatial, and the D test is Q_D = -I (Minkowski trace). Then (D,D) = 9 s^2 ρ_0. The T_44 test in a frame with spatial momentum k is Q_44 = kk^T/s (the time row of the boost on rest legs). Then (44,44) = |k|^4(ρ_0 + (2/3)ρ_2) and (44,D) = -3 s|k|^2 ρ_0 = -s|k|^2 μ/3. Lean `restContractions` checks these three contractions as exact coefficient pairs.
- Local finiteness of M on the relatively compact set {0 < s ≤ 1, 1 ≤ |k| ≤ 2} gives (ρ_0 + (2/3)ρ_2)((0,1]) < ∞, because E ≤ √5 there. Hence μ((0,1]) < ∞, which is ∫_(0,1] s^-2 dσ_D < ∞.
- The Gaussian normalization: (2π)^-3 ∫ e^(ikx) e^(-|x|^2/(2L^2)) d^3x = (2π)^(-3/2) L^3 e^(-L^2|k|^2/2), which tends to δ(k). So Z(t) = ∫ s^2 dμ e^(-tm)/(2m) = (1/2)∫ s^(3/2) e^(-t√s) dμ. This is (1).
- ∫ d^3k e^(-rE)/(2E) = 2π r^-2 Q(mr) with Q(z) = ∫_z^∞ (u^2 - z^2)^(1/2) e^-u du = z K_1(z) ≤ (1+z) e^-z, decreasing. So C_D(r) ≥ 0 and decreasing. t^3 Z = (1/2)∫ (tm)^3 e^(-tm) dμ → 0 by dominated convergence: the integrand is bounded on (0,1] where μ is finite, and is dominated by C m^3 e^-m for m ≥ 1 and t ≥ 1. ∫_1^∞ t^2 Z dt = (1/2)∫ Γ(3,m) dμ < ∞. This is (2). No rate is proved, and the atoms of C13 show that none follows from positivity alone.

### 4.2 The ultraviolet end and the test family (3)-(6)

- (3): with x = ty and R = (1+|y|^2)^(1/2), ℓ_t^2 t^5 Z = ℓ_t^2 (2π)^-3 ∫ t^8 C_D(tR) d^3y. For tR ≤ t^(1/2) the integrand is at most C R^-8 and tends to A R^-8. In general t^8 C_D(tR) ≤ C R^-6: use w^8 C_D(w) bounded for w ≤ 1 and C_D(w) = o(w^-6) for w ≥ 1. The far region costs O(t^(3/2) ℓ_t^2).
- (5): ∫_0^T t^4 (1/2) s^(3/2) e^(-tm) dt = (1/2) s^(3/2) m^-5 · 24 P(mT) = 12 P(mT)/s.
- (6): E(T) ≤ F(T)/(12 P(1)). Conversely, at T = √R: the part m ≥ 1/R costs at most 12 E(R), and the part m < 1/R costs at most (T^5/10) R^-3 μ(0,1] = O(R^(-1/2)), since P(z) ≤ z^5/120. B ≥ E/2, so the B-test is sufficient. The atoms m_j = e^(-v_j), v_{j+1} = e^(4 v_j), weights 2^-j make the B-test fail while the E-test passes. I recomputed both bounds.
- L(a) = ∫ s/(s+z)^2 dμ with z = a^-2: L ≥ E/4, and L(R^(1/3)) ≤ E(R) + R^(-2/3) μ(0,1]. So the L-test is equivalent to T.
- Falsifiers: dμ = c ds gives Z = c ∫ m^4 e^(-tm) dm = 24c t^-5 and M_T → 24c. Adding (AI/24) ds/log^2 m at m > e restores t^5 ℓ_t^2 Z → AI. These are positive, covariant, transverse two-point data with N's anomaly normalization. They fail T.

### 4.3 The Ward identity (9) and the flux law (7) at N's actual quantifiers

- (9): away from the three points ∂_a G_ab = 0, so ∂_a(z_b G_ab) = G_aa = <DDD>. Each hole costs its local flux A_b plus its center times the ordinary flux, and N's translation law (StressTensor.lean) makes the ordinary flux the derivative of C_D. The two translation terms add to r C_D'(r). A constant mean tensor gives zero ordinary flux.
- N's OPE law (CorrelationHierarchy.lean:80-88, re-read): for all small r, for all inputs within M·r of the center with pairwise separation at least η·r, for all spectators with clearance c, and for every character, the remainder through output dimension D is at most r^(D+1-weight-ε). There is no dependence on spectator distance. With weight 8, D = 4 and ε = 1/2 this is b^(-7/2), so b^(1/2) after the flux factor b^4. Spectator D(x_-) at distance r ≥ 1 has clearance 1.
- Projection: the flux integrand n_i n_j J_ij(x_+ + bn), averaged over n, is rotation invariant about x_+. So A_b(r) depends only on r, and one may average the spectator over signed axis permutations. Pulling the action onto the outputs projects them onto the invariant subspace of grade 4, which is span{1, D}. Against the centered spectator the unit drops. Hence A_b(r) = λ~(b) C_D(r) + O(b^(1/2)) with one coefficient λ~(b) for all r ≥ 1. With λ(b) := A_b(1)/C_D(1) and C_D(r) ≤ C_D(1), the error stays at most 2·O(b^(1/2)). This is (7) with its uniform error.
- Leading coefficient: (10) holds because the punctured shape integral of tr H_a is o(g_a^2). (11) follows from log C_D(e^-ℓ) = 8ℓ - 2 log ℓ + log A + o(1) and ℓ g^2 → κ: a nonzero linear coefficient would give a √ℓ term, and the quadratic coefficient times κ must be -2. Outer coefficients vanish as K → ∞ (form (12), matched to MSOrdinaryOPE.lean:43-64), so B_a(δ) = 4 - 1/ℓ_a + o(1/ℓ_a). The value 4 is the CFT dilatation value: the hole terms then give -(r∂_r + 8)C_D = -2C_D/ℓ_r.

### 4.4 Collars and the signed budget (14)-(19)

- (14): the annulus integral equals A_b - A_{b^2} by divergence with z - x_+, and λ(b) - λ(b^2) = -1/ℓ_b + 1/(2ℓ_b) + o(1/ℓ_b). At fixed r the O(b^(1/2)) error is o(C_D(r)/ℓ_b).
- (8) and (15): r^8(S - A^out) = -f' + 8f - 2λ(b) f + O(r^(8-p/2)) = -f' + (2/p + o(1)) f/u + O(r^(8-p/2)), with ℓ_b = pu. For p = 20, 40 the errors are e^(-2u) and e^(-12u).
- (16): with both holes shrunk, S_* - N = -(r∂_r + 8)C_D, and e^(8u)(-(r∂_r + 8)C_D) = -f'. The ultraviolet end is negative because f' = (8 - h)f = (2/ℓ)f > 0.
- (17): the strip 0 < t < T contains the hemisphere ball of radius T and lies in the hemisphere ball of radius T^2 plus a region with |x| ≥ T^2/2, which costs T^5 · o(T^-6). The factor (2π)^-3 ∫_{n_4>0} n_4^4 dω is positive.
- (18): -uQ = u f' + (2 + o(1)) f + O(u e^(-2u)); integrate by parts. Both directions as in INPUT.
- (19): with g(v) = ∫ψ(u/v) f(u) du/u one has ∫ψ(u/v)(-f') du = -v g'(v), hence v g' + (3/2) g ≤ [J]_- + C v e^(-2v), and ∫_1^V g ≥ c_ψ ∫_2^V f. Necessity: ∫_1^V |J| ≤ C log 2 ∫_1^{2V} f + C.

### 4.5 Equal-weight cutoffs (20)-(25)

- (20): OPE through cutoff 10. Grades up to 5 project to span{1, D}: there is no weight-5 invariant because the central inversion, a product of four flips, acts by (-1)^w on a weight-w monomial of free jets (F is a 2-form; each derivative is odd). These terms cancel exactly against the distance-one reading times C_D(r)/C_D(1). Grades j = 6..10 have coefficient bound b^(j-4-ε) after the flux factor, and (21) bounds their readings. The remainder is b^(7-ε). The subtracted reading obeys the same bound because C_D ≤ C r^-2.
- (21): D has no null part and no origin atom, so only the strictly timelike part of the X-D mixed measure enters. A boost generator in a finite-dimensional representation is diagonalizable with real eigenvalues (Weyl trick from exp(2πJ) = 1), so the transported rest density at small |k| is bounded by its angular average on the annulus 1 ≤ |k| ≤ 2, which is locally finite. Then ∫_0^1 e^(-rk) k dk = O(r^-2), and Cauchy-Schwarz against C_D(r) at the same time separation gives the bound. N's `implements` field (VacuumReconstruction.lean:65-72, re-read) gives the action within a grade along smooth one-parameter proper Lorentz curves, which is what INPUT uses.
- (22)-(24): normalized errors r^(3-p(2-ε))√f and r^(8-p(7-ε)). With ε = 1/16: (8/5)(31/16) = 31/10 > 3 and (8/5)(111/16) = 111/10 > 8, margin γ = 1/10. 2/p - 2/q = 5/4 - 1/16 = 19/16 and 2·(2/q) - 2/p = 1/8 - 5/4 = -9/8.
- (25): -∫u Q_* = U f(U) - f(1) + ∫(1/8 + o(1)) f + O(1). Equivalence as for (18). On a constant tail the limit is 9f_*/8.

### 4.6 Three-point limits (26)-(28)

- (27) is the scale derivative of the divergence identity: d A_b/d log b = b^4 ∫ G_aa(bn) dω. Its expansion in g_b through order 4 and (7) force dλ/d log b = (-1 + o(1))/ℓ_b^2. So the probability-sphere average of P_n is π^2 · C/(2π^2) = C/2.
- The single contraction of P with P at the axis e_k is 4 Σ_B σ_kB f_B/π^2 = 8τ_k/π^2, with σ_kB = 1 - 2·1_{k∈B} and τ_k = P/2 - Σ_{B∋k} f_B. N's stressValue (FreeFields.lean:90-95, re-read) is J_ab = -(Σ_l <F_al, F_bl> - δ_ab (1/4) Σ |F|^2), so J_kk = τ_k. With ℓ_b^2 θ_b^2 → 1/4 the τ part of P_n is -2<J_nn D> + C/2. Its four-axis average is zero because Σ_n τ_n = 0. Hence P_n = C - 2<J_nn D>.
- Conservation of <J_ij(x) D(0)> = α n_i n_j + β δ_ij gives α' + 3α/r + β' = 0. With a = α + β (radial) and d = β (tangential): a + 3d = C and r a' + 4a = C, so (r^4 a)' = r^3 C. Integrating from infinity gives a = -h_0, because r^4 a → 0. Spectral check: a = -(2π/3)∫ s I_4(r) dμ, and (r^4 I_4)' = -3 r^3 s I_2 by integrating ∂_k(k^3 E e^(-rE)); with C = 2π ∫ s^2 I_2 dμ this gives (r^4 a)' = r^3 C again. So P_∥ = C + 2h_0 and P_⊥ = C - 2(C + h_0)/3 = (C - 2h_0)/3.
- (28): L = f + 2B_0 and 9T_⊥ = 3f - 6B_0. B_0' = 4B_0 - f because r h_0' = -4h_0 - C. Then L - 9T_⊥ = 8B_0 - 2f = 2B_0', and ∫_1^U [(u+1)L - 9uT_⊥] = ∫_1^U f + 2U B_0(U) - 2B_0(1). Lean `sectionSevenIdentities` checks these identities. Converse: B_0(u) = ∫_u^∞ e^(-4(v-u)) f(v) dv, and f = o(e^(2u)) by (2), so ∫_1^{V/3} B_0 ≤ (1/4)∫_1^V f + O(V e^(-2V/3)).

### 4.7 Finite arms (29)-(31)

- (30) follows from the projected output a_b 1 + c_b P + d_b τ_n of U_b U_b, with M_b P = α_b D + β_b 1, M_b τ_n = k_b(J_nn - tr J/4) and b^8 C(b) = m_b θ_b^2. I re-derived the prefactor -(π^2 A/m_b)[(c_b/θ_b) C + d_b (k_b/b^4)(<J_nn D> - C/4)].
- z_j = (b_j^8 C(b_j))^(1/4) ~ A^(1/4)/√(p_j u), with three distinct limits after multiplying by √u, so the Lagrange weights are bounded. They reproduce the value at zero of any quadratic (Lean `lagrangeAtZero` on four node triples). The series in z leaves O(z^3) = O(u^(-3/2)) times (C + h_0), which is (f + B_0) after the factor r^8.
- Grade 5 costs ℓ_b^2 b^(1-ε)(C + h_0): its even stabilizer projection lies in span{1, P, τ_n}. Grades 6-10 cost ℓ_b^2 b^(2-ε) r^3 √f by (21). The remainder costs r^8 ℓ_b^2 b^(7-ε). With p_1 = 2 these are at most C(1 + u^2) e^(-u/2)(1 + f).
- (31): the integrated error is at most C_δ + δ'(∫_{u_0}^U f + B_0(U)), using 4∫B_0 = ∫f + B_0(U) - B_0(u_0). It is absorbed into the two nonnegative terms on the right of (28).

### 4.8 Section 8 and the controls

- L > 0 and |3T_⊥| = |f - 2B_0| ≤ f + 2B_0 = L, so the integrand of (28) lies between (1 - 2u)L and (1 + 4u)L. For the constant low density plus ultraviolet completion, f = f_* + O(e^(-cr)) with f_* = 24c/I, because the difference from the full constant-density model has a positive mass threshold. Then B_0 → f_*/4, and the left side of (28) divided by U tends to f_* + 2·f_*/4 = 3f_*/2. INPUT L505 writes f_*. The conclusion, a positive limit, stands.
- Fixed-length danger: for the rank-one shell matrix (s,1)^T(s,1) ds, C_DX(r) = 2π r^-2 ∫ s Q(mr) ds ~ r^-6, while C_DD ~ r^-8.
- Controls: Maxwell trace is zero (Σ_a τ_a = 0, Lean `stressIsTauAndSingleEdge`). The five-dimensional exponents (Green r^-3, curvature covariance r^-5, square r^-10, t^-6 on four spatial coordinates, t^-7 on three) are checked in Lean `scalarAndGamma`. The mixture formula is the law of total covariance; a constant v gives (2π)^(-3/2) v L^3. The cited lines gap-select-astra62.md:253-269 (projected higher mode in the plaquette weight) and gap-wpar-astra62.md:19-25, 41-43 (two stiffnesses) differ from the single Wilson density of WilsonLattice.lean:20-33, 54-57, as INPUT says. The spectator and slab rows are scope checks and hold as stated.

## 5. The items text C and the PLAN order line name for T

PLAN:66 asks this check to "Test scale summation, subtractions, and actual infrared content." Text C asks for positivity, subtraction and sublogarithmic growth on one extraction.

- **Positivity (HOLD).** C_D(r) ≥ 0 and decreasing, and Z(t) > 0 for every t > 0, from (1) with μ ≥ 0 and μ ≠ 0 (the anomaly coefficient is positive). Positivity is a property of the actual selected-phase measure, not an assumption.
- **Subtraction (HOLD).** D is centeredTrace with the selected one-point value. Since <D> = 0 the connected correlator is the full one. t > 0 keeps the points separated, so no contact subtraction enters (INPUT L76). In the three-point budget the outer flux A^out_R is kept, not dropped by clustering (L159, L263). H_p uses R = 2r, so (22)-(25) need no exterior limit. The mixture is never replaced by a selected reading inside a volume return (L23).
- **Sublogarithmic growth (OPEN).** T asks ∫_1^T t^4 Z = o(log T) along a subsequence. The proved bound is ∫_1^∞ t^2 Z < ∞, which gives only ∫_1^T t^4 Z = O(T^2). The short-time end is finite: F(1/q) ~ AI/log q. So the needed sublogarithmic growth is exactly the open content.
- **One extraction (HOLD).** Every conversion stays on the frozen witness and its selected phase: T = √R in (6), T = e^(U/2) in (17), U in [V/2, V] in (18), V = U/2 in (19), U in [V/6, V/3] in (28), and the same U in (31). No change of period sequence, regulator or vacuum occurs at the large endpoints (L500).
- **Scale summation (HOLD).** The doubling-band sums in (4) and the band bound O(1/log^2 b) are summed on one witness with two-sided errors. The collar sums in (15) use fixed exponents p = 20, 40 (or 8/5, 32) with errors summable in u. Nothing is summed over a running family of scales with a constant that grows along the family.
- **Actual infrared content (HOLD for what is proved).** The only infrared statement proved about the selected vacuum is (2), equivalently μ((0,1]) < ∞. Every other infrared statement in INPUT is an equivalence with T or a statement about controls.

## 6. Residuals compared in both directions

Predecessor: PLAN's T on the same witness class, and PLAN (14) (its radial form, which row 2515 checked as an equivalent residual under U and V).

| Residual | Implies T | Implied by T | Class and quantifiers | Status |
|---|---|---|---|---|
| E form of (6) | yes (T = √R) | yes | same witness, all good endpoints | equivalent |
| L form (L128-132) | yes | yes | same | equivalent |
| B form of (6) | yes | no on positive measures (atoms) | positive measures | strictly stronger; not a weakening |
| (17) = PLAN (14) | yes | yes | same; now without V | equivalent; hypotheses reduced |
| (19), (25), (28), (31) | yes | yes | same witness, same endpoints up to fixed conversions | equivalent |
| H_40 ≥ (1+ε)W eventually | yes (f = O(u^-c)) | not shown | same witness | sufficient, stronger |
| (u+1)L ≤ 9uT_⊥ late, pointwise | yes (finite moment) | no on spectral data (ds/log(1/m)) | spectral data | strictly stronger |
| Pointwise three-trace positivity | - | - | all separated triangles | false on every witness by (14) |

No residual is strictly weaker than T on the matched class. INPUT claims none (L521). No strict claim fails its "reason the reverse fails" test: each strict claim in INPUT is a "stronger than" claim with a counterexample class for the reverse.

## 7. New proved input

1. **(N1) The two-point part of V, on any matched witness.** The ten centered Minkowski stress components have a positive, covariant, transverse matrix spectral measure on the closed forward cone. It has no origin atom and polynomial growth. Its massive part has the rest form with positive ρ_0, ρ_2 and ρ_i((0,1]) < ∞. Its null part is pp only, with zero trace. The selected-phase Euclidean correlators are its Laplace transforms. Consequences: (1) and (2). Source: INPUT §2 from N's W0 (unique vacuum), ContinuedStress and PhaseSource. PLAN:312 had left this reading conditional, and row 2515 kept V as a hypothesis while noting that N supplies most of it.
2. **(N2) The soft field bound (21)** for any fixed field label against the trace.
3. **Ultraviolet statements on the actual hierarchy:** (3), (4), (7), (11), (14), (20), (26), (29).

What N1-N3 are worth: they are proved ingredients on the selected vacuum. They do not move any band endpoint, they give no lemma at a named coupling in the band, and they do not move the gap (G). The only infrared ingredient is (2).

## 8. Controls: what still fails to distinguish them

- Every proved infrared statement of INPUT, namely (2), holds for the positive scalar continuum with ultraviolet completion (C14), which fails T with M_T → 24c. So no proved statement separates the Yang-Mills vacuum from that control.
- The three-point statements (26) and (29) are not new discriminators. At the precision that T needs they are fixed functionals of f and B_0, which are two-point data.
- **An added control (ARGUED, not a proof and not on a matched pure Yang-Mills witness).** Massless QCD with spontaneous chiral symmetry breaking would satisfy the analogues of every structural input used in INPUT: Wightman axioms with a unique vacuum, a conserved symmetric stress with Ward laws, an asymptotically free OPE, and a positive trace anomaly with C_D ~ A'/(r^8 ℓ^2). At leading chiral order its stress allows no improvement term, so the trace has the two-Goldstone matrix element q^2 (a standard low-energy result of chiral perturbation theory; ARGUED from general knowledge, no source checked here). This gives dμ ≈ c ds near s = 0, the INPUT's constant-density control, so T would fail. If this is right, T cannot follow from the structural inputs alone. A proof must use something specific to pure Yang-Mills that excludes a scale-invariant trace weight at long distance, for example the absence of massless states coupling to the trace. That is close to gap strength in the trace channel. This control is consistent with row 2515's observation (ARGUED there) that T fails only for a scale-invariant scalar trace weight at long distance.
- The controls INPUT lists (free scalar, Maxwell, U(1), five-dimensional SU(2), coexistence twins, hidden spectator, thin slab) are tested at their stated scopes (§4.8). None is a counterexample on a matched witness, and INPUT claims none.

## 9. Adverse tests, pinned (PLAN rule 7; FINISH rule 14)

Version pinned: INPUT = LANE/library/plan-2514-T-astra63.md, sha256 72306e121af9f2c7673a1a583ce97e2edff50412b16ffc7b2e06a7f4fbb604e8 (last commit 672e24c58 in the lead clone). Each test below is checked once here by a non-author at top effort, with my own derivation from the primary sources (FINISH rule 14 (b)). Where a finite part can go to Lean, it is in §12. I make no registry entry; rule 14 (c) leaves that to the lead.

- **T-a. Two-point insufficiency (INPUT L134, L136, L511).** Exact form: there are positive, Lorentz-covariant, transverse stress spectral data with no origin atom, μ finite near 0, null part pp only, and r^8 ℓ_r^2 C_D(r) → A = 3 dim_R g/π^4, for which liminf_T M_T(Z) = 24c > 0. Scope: two-point data only. The data need not satisfy multi-point Ward or OPE laws or have a Wilson realization (L136). It may reject: a proof of T whose only inputs are positivity, covariance, conservation and local finiteness of the stress two-point measure plus the ultraviolet trace normalization. It may not reject T, or a route that uses multi-point dynamics, the Wilson realization, R or Q. Kind: K3 for that method. Check: HOLD (§4.2). Lean: Γ(5) = 24 and 24/2 = 12 in `scalarAndGamma`.
- **T-b. Collar sign (14) (INPUT L268-273).** Exact form: (14) on every matched witness, at each fixed r > 0, as b ↓ 0. It may reject: any argument that needs the connected three-trace function to be nonnegative on all separated triangles (that input is false by counterexample on the witness, the K1 sense of rule 13 (g) for the input, not for T). It may not reject late positivity with all three sides large, averaged positivity, or (31). Check: HOLD (§4.4).
- **T-c. Rest-overlap positivity for (31) (INPUT L505).** Exact form, corrected: for the constant low density with ultraviolet completion, L > 0 and |3T_⊥| ≤ L hold, and the left side of (28) divided by U tends to 3f_*/2 > 0. It may reject: a proof of (31) from these two inequalities and the ultraviolet normalization alone. Kind: K3. Check: HOLD with the corrected constant. Lean: 1 + 2·(1/4) = 3/2 in `collarCoefficients`.
- **T-d. Bare collar sign (INPUT L321).** Exact form: on a tail with f → f_* > 0 and u f' → 0, H_40/W → 1 with both positive. It may reject: H_40 ≥ 0 (without a margin) as a sufficient condition for T. Kind: K3 for that sufficient condition. Check: HOLD (§4.4).

## 10. Stops, repair, branches and triggers

- **K1 for T: none.** No counterexample at T's quantifiers on a matched witness. The falsifiers are outside controls, which text T says cannot refute T (row 2515, item 3).
- **K2: none in the attack on T.** The slip at L505 sits in a control computation. It is corrected in §11 and no step of the T argument uses it.
- **K3: yes.** The failed styles are T-a, T-c and T-d. T-b shows that the input of a pointwise-positivity route is false. So the return is OPEN with failed methods, not "OPEN with no failed step" (PLAN rule 5).
- **Count (FINISH 13 (c); PLAN rule 5 as corrected by row 2515).** T is round one of its line. It proves no lemma at a named coupling in the band; a continuum estimate is not one (row 2515, item 4). A second round of the T line without such a lemma ends the line by K4. That K4 is itself a test and needs its own rule 14 check before use.
- **Repair (FINISH 13 (g); PLAN rule 6).** The K3 makes the T line eligible for one repair round by a different model. PLAN rule 6 asks for "a surviving bound and a named consumer". Surviving bounds: (2), (20), (21), (29). Named consumer: the residual (17), in any of its equivalent forms. The changed style must add an input that fails for the constant-density control, and also for massless QCD if the ARGUED control of §8 is right. A repair that again uses only two-point positivity with ultraviolet and OPE data falls under T-a. PLAN rule 6 orders repairs R, T, S+, with one repair P in this allocation.
- **Branches (PLAN rule 4).** T does not hold, so "only T holds" and "both hold" do not apply. The R check (row 2517) has no result in FINISH yet. If R stays open, the rule reads: "If both merely stay open, finish S+ and any earned repair. No third physical proxy by default." If R holds, the rule reads: "If only R holds, prioritize T on its admissible witnesses."
- **What moves (PLAN rule 3).** N1 is a proved new input with its use (it replaces the two-point part of V) and its assumptions (N's statements as hypotheses). The reformulations (17), (19), (25), (28) and (31) are formal equivalences and move nothing. No band endpoint moves.
- **Review triggers (PLAN rule 7).** I find no checked physical-scale or in-band discriminator with a consumer, no checked path, and no obstruction that changes the choice: T-a to T-d refute methods, and T stays necessary for a gap. Row 2340's trigger list (Neon's recommendation, applied by the lead in that row) includes "new top model crux return". Whether a planned return fires it is a reading of row 2340 for the lead. If it does, the earlier R return already fired it. PLAN rule 7 also says not to reconvene a committee or repeat the briefs automatically.

## 11. Corrections, pinned

- **(a) INPUT L505.** Text: "Thus (28) divided by U tends to f_* > 0." Correction: the limit is 3f_*/2 > 0. Usable estimates just before it: f = f_* + O(e^(-cr)) and B_0 = f_*/4 + O(e^(-cr)) on that example (L505), and the exact identity (28). Effect: none on any conclusion. The refutation of the positivity-only method stands.
- **(b) INPUT L521, with L9.** Text: "This is a question about the actual Yang-Mills scalar three-point function and requires more than its leading short-distance Ward coefficients." The second clause is right. The first misdirects the next step. Correct reading: (31) is equivalent to T on the same witness (C43). By (26) and (29), r^8 times its two readings are f + 2B_0 and (f - 2B_0)/3, up to C_*[u^(-3/2)(f + B_0) + (1 + u^2) e^(-u/2)]. So the integrand of (31) is 2uB_0' + f + 2B_0 plus errors that (31) absorbs. A proof of (31) must supply exactly the late two-point information that T needs. A three-point input helps only if it bounds f or B_0. Usable estimates just before: (28) and (29). Effect: a next T attempt should not count a three-point sign argument as a separate target, or as progress, unless it yields a new bound on f or B_0.

## 12. Lean: independent kernel reconstruction

- **File.** ~/ym4d-runs/check-2519/Check2519.lean on the Mac mini. Identical local copy: ~/ym4d-lead/check-2519/work/lean/Check2519.lean (sha256 cee59d27216f092a4fc4c9ae1ad3f990427dde458d82563be386a9767371f783 for both). Logs: run1.pre, run1.log, run2.pre, run2.log in both folders.
- **Preflight** (run1.pre, run2.pre): no lean or lake process; "System-wide memory free percentage: 61%"; "Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)".
- **Command.** `nice ~/.elan/bin/lean -j1 -M 4000 Check2519.lean` in ~/ym4d-runs/check-2519/.
- **Run 1: failed (exit 1).** `omega` could not prove a nonlinear goal in `sectionSevenIdentities` (run1.log line 11). The log then shows `sorryAx` for that theorem through elaborator recovery. That line is not evidence. I proved the step as a separate lemma `distribute` (rewrite with Int.add_mul, Int.one_mul, Int.mul_sub, then omega).
- **Run 2: exit 0.** 16 theorems, 16 `#print axioms` lines. 13 theorems use [propext, Classical.choice, Quot.sound]; `distribute` and `sectionSevenIdentities` use [propext, Quot.sound]; `twoReflectionsNonzero` uses [propext]. No sorryAx. The file has no `sorry` and no `native_decide`; the proofs are `decide +kernel`, `omega` and one `rw`.
- **Independence.** My encoding is my own: integer scaled reflections S' = |x|^2 I - 2xx^T, the double curl in the form of N's curvatureKernel (FreeFields.lean:58-75), N's stressValue (FreeFields.lean:90-95), and a character-formula count over the 384 signed permutations. It does not reuse the author's Trace.lean, which uses adapted frames and listed values.
- **Scope.** Exact finite arithmetic, and sample checks of identities that §4 proves by hand in general. The double-curl identity is proved by hand: with H = -2δ + 8nn^T, δ_kb H_al - δ_lb H_ak - δ_ka H_bl + δ_la H_bk = 4(I_ak I_bl - I_al I_bk) for I = 1 - 2nn^T; the kernel confirms it at 7 integer directions. The Hodge anticommutation holds for every reflection because * Λ^2(g) = det(g) Λ^2(g) *; the kernel confirms it at 7 directions and confirms the vanishing trace on 5 triangles, 2 of them collinear. All continuum estimates, asymptotics and signs are written proofs outside Lean.

| Theorem | What the kernel checks |
|---|---|
| `doubleCurlIsWedgeReflection` | \|x\|^2 · doubleCurl(Hessian) = 4 Λ^2(S') at 7 directions (face covariance = Λ^2(1 - 2nn^T)/(π^2 \|x\|^4)) |
| `axisSigns` | at e_k the face covariance is diagonal with entries 1 - 2·1_{k∈B} |
| `twoContractionNorm` | tr(Λ^2 S')^2 = 6\|x\|^8, so <PP> = 12 dim g/(π^4 \|x\|^8) |
| `reflectionAnticommutesHodge` | Λ^2(S') * = - * Λ^2(S') at 7 directions |
| `freeThreePVanishes` | tr of the triple product of side reflections is 0 on 5 triangles, both cyclic orders |
| `twoReflectionsNonzero` | control: a product of two reflections has nonzero trace |
| `stressIsTauAndSingleEdge` | N's stressValue gives J_aa = τ_a; single contraction 4Σσ_kB f_B = 8τ_k; Σ_a τ_a = 0 |
| `restContractions` | (D,D) = 9s^2 ρ_0, (44,44) = \|k\|^4(ρ_0 + (2/3)ρ_2), (44,D) = -3s\|k\|^2 ρ_0 |
| `scalarAndGamma` | Laplacian factors 8, 24; free-scalar 96; 4! = 24; five-dimensional exponents |
| `conservationCoefficients` | coefficient bookkeeping for a + 3d = C ⇒ r a' + 4a = C |
| `distribute` | (u+1)X - uY = u(X - Y) + X |
| `sectionSevenIdentities` | L - 9T_⊥ = 2B_0'; P_∥ + 3P_⊥ = 2C; integrand split; P_i = C - 2<J_ii D> on both axes |
| `collarCoefficients` | 1/20, -2, 19/16, -9/8, margins 1/8 and 1; constant-tail values 3/2, 1/6 |
| `powerCounting` | OPE exponents and the margins for p = 8/5, 32, 2 at ε = 1/16 |
| `lagrangeAtZero` | three-node Lagrange weights at 0 reproduce constants and kill z, z^2 on 4 node triples |
| `invariantDimensions` | signed permutations (384): one invariant quadratic face form (P), no invariant linear form; rotation subgroup (192): two (P and F∧F); axis stabilizers (96 and 48): two (P, τ_k) |

**Verbatim run2.log:**

~~~text
'Check2519.doubleCurlIsWedgeReflection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.axisSigns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.twoContractionNorm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.reflectionAnticommutesHodge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.freeThreePVanishes' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.twoReflectionsNonzero' depends on axioms: [propext]
'Check2519.stressIsTauAndSingleEdge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.restContractions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.scalarAndGamma' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.conservationCoefficients' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.distribute' depends on axioms: [propext, Quot.sound]
'Check2519.sectionSevenIdentities' depends on axioms: [propext, Quot.sound]
'Check2519.collarCoefficients' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.powerCounting' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.lagrangeAtZero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2519.invariantDimensions' depends on axioms: [propext, Classical.choice, Quot.sound]
nice ~/.elan/bin/lean -j1 -M 4000 Check2519.lean  9.04s user 0.56s system 99% cpu 9.652 total
~~~

## 13. After my derivation: comparison with the row 2515 check of PLAN

I read LANE/library/next-plan-2514-astra63-check.md only after §§3-12 were derived.

- Row 2515 checked PLAN's shell-form argument (its C19) and kept V as a hypothesis, calling that "conservative, not an error"; it did not replay N's declarations. INPUT §2 supplies the missing link from N's W0 and phase source. My check agrees with both.
- Row 2515 checked PLAN (14) as an equivalent residual under U and V (its C32). INPUT (17) is the same residual, now with the two-point part of V proved.
- Row 2515's ARGUED observation that T fails only for a scale-invariant scalar trace weight at long distance agrees with my §8, and the massless-QCD control of §8 is an instance of that weight.
- Row 2515's count reading (T is round one; a continuum estimate is not a lemma at a named coupling in the band) is what §10 uses.
- I found no disagreement with row 2515.

## 14. Determination for the lead

- **The next proof may use** (proved in writing, checked here): N1, that is (1), (2) and the shell form, with no V hypothesis for the two-point part; the ultraviolet normalization (3)-(4); the flux law (7) and its sharpening (20) with uniform errors; (14); (21); (26)-(27); the finite-arm formula (29); and the equivalences of T with the E and L forms of (6), (17), (18), (19), (25), (28) and (31).
- **It may not use:** the non-two-point parts of V, or Q (not proved); any rate in (2) (none follows from positivity, C13); a three-point sign as a new input (by (26) and (29) it is two-point data); the B form of (6) as an equivalent (it is strictly stronger).
- **First unproved step:** T itself, plainest as liminf_R (log R)^(-1) ∫_{1/R ≤ m < 1} dμ(s)/s = 0 for μ = σ_D/s^2 on the frozen witness; equivalently (17) or (31).
- **Stops and triggers:** no K1 and no K2; K3 for the styles T-a, T-c, T-d; T is round one of its line; the line is eligible for one repair with a changed style (PLAN rule 6 order R, T, S+, one repair in this allocation); the branch under PLAN rule 4 waits for the R check (row 2517). No band endpoint moves.
- **Corrections:** §11 (a) and (b).

RESULT: VERDICT T OPEN on every matched witness (INPUT's OPEN verdict holds); register 47 HOLD, 1 FAIL, 2 OPEN. PROVED in writing and checked here: the two-point part of PLAN's V on any matched witness with (1)-(2) (Z = o(t^-3), ∫_1^∞ t^2 Z < ∞), the ultraviolet results (3)-(4), (7), (11), (14), (20)-(21), (26)-(27), (29), and the equivalence of T with the E and L forms of (6), (17), (18), (19), (25), (28), (31). FAILED: the constant in INPUT L505 (the limit is 3f_*/2, not f_*; no downstream effect); methods refuted at their stated scopes: two-point positivity with the ultraviolet normalization (T-a), pointwise three-trace positivity (false on every witness by (14), T-b), rest-overlap positivity for (31) (T-c), and the bare sign H_40 ≥ 0 (T-d). First unproved step: T itself, liminf_R (log R)^(-1) ∫_{1/R ≤ m < 1} dμ/s = 0 for μ = σ_D/s^2, equivalently (17) or (31); (31) is T in three-point coordinates, not a new target. Lean: ~/ym4d-runs/check-2519/Check2519.lean on the Mac mini, 16 theorems, standard axioms or fewer, no sorry, no native_decide.
