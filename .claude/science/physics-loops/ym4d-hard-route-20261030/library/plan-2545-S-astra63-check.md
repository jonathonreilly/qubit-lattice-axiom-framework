# Check 3c of the row 2545 plan · run S (row 2551) · FINISH row 2552

Checker: Claude Fable 5.2, maximum effort, fresh session, not the author. The author of the source is gpt-6.3-astra.

- **SRC** = `LANE/library/plan-2545-S-astra63.md`, the return of row 2551 (410 lines, SHA-256 `e62715d625d1e971…`), with its files in `LANE/ym4d-plan-2545/S-2551/`.
- **LANE** = `.claude/science/physics-loops/ym4d-hard-route-20261030`.
- **P** = `LANE/library/next-plan-2545-astra63.md`, revision 2545.1. **Check 0** = `LANE/library/next-plan-2545-astra63-check.md`. **D** = `LANE/library/plan-2524-D-astra63.md`.
- **N** = `_releases/OpenAI-YM-20261104/lean/YangMills`, the November statements. They are used as hypotheses only. Nothing in that construction was verified or replayed.
- **S** (the target) is the third estimate of P (7): 𝓛(Sₙ/Yₙ) > 0, with 𝓛 = liminf over T, then liminf over t, then liminf over the star limits, in that order from outside in.

Labels: PROVED (a complete written proof; I say whose), CHECKED (by whom and how), ARGUED, GUESSED, CITED (file and line). A finite example or a floating-point run is a guide and never a proof step.

Status of this file: FINAL. Section 0 is the answer. The last line begins with RESULT.

## 0 · Answer

1. **No material claim of the return fails.** I found no wrong proof step, no wrong citation and no overstated scope. Every claim is listed with its location and verdict in section 12.
2. **S stays OPEN.** The return does not prove a positive lower bound for 𝓛(Sₙ/Yₙ) on the matched SU(2) preparation and does not refute one. Its only certified number for that limit is zero, and it says so (SRC:9, 279, 410).
3. **What holds, and at which scope.**
   - HOLD at every finite stage of the periodic SU(2) Wilson law, with no continuum import: the compression (S1)–(S2), the reflected test (S3), the trace-norm inequality (S5), the loss bound (S7) with its floor and its selective form, the identity half of (S9), the scalar test (S10)–(S12), the two operator prices (S13)–(S14), the equivalence of (S17) with the test of SRC §4.2, and the algebra of the consumer (S18).
   - HOLD conditional on the November statements named in section 7 and on the normalization of P (which Check 0 cleared): the far-row comparison (S4), the L¹ bound (S6), the strip (S8) with the limit half of (S9), the joint restriction, and (S15).
   - HOLD outside the Wilson class, as the source states: the three-sign falsifier of SRC §1 and the spin control (S16).
4. **First failure:** none. **First outstanding step:** a margin ζ > 0 in (S17) on the nested tails. In substance this is an upper bound for the bounded price J_ℓ of (S10) that stays far enough below 1 when weighed against the four spectral moments of the test. J_ℓ measures how much the empty kernel grows when the arc is lengthened by 2n steps, on the pairs of rows that carry the predicted square. A positive margin in (S14), or in (S7) with the restrictions of SRC:205, would serve as well. These are sufficient conditions only. Failing one of them would not refute S.
5. **Decision under PLAN §3** (section 11). The input list gains section 7; the target S is unchanged. There is no K1, no K2, and no K3 that meets rule 5 (the spin control is a fact of K3 type about an inference the return tests and does not use), so this return earns no repair R. With this verdict V, K and S all have their one check, none earned R, and (7) is established on no tuple: rule 7 (exhaustion) now applies and calls for a fresh decision by the lead, with three named unpaid inputs. No endpoint moves. No mass gap is proved.
6. **How this was checked.** I re-derived every display by hand (derivations in section 3, by a different route wherever one exists). I wrote two Lean 4.36.0 files of my own from the text of the source, with 26 theorems, no `sorry` and no `native_decide` (section 8). I ran five numerical guides (section 9). In my own work three things went wrong and were fixed: one script crashed on a case list of mine, one Lean theorem failed in its first build, and a preset failure criterion was met in two guides and traced, by recomputation at 60 and 80 digits, to rounding. They are reported in sections 8 and 9.

## 1 · The packet

Read in full: `./BRIEF.txt` (this run), SRC, the brief the author received (`LANE/committee-Y/BRIEF-2551.txt`), P (490 lines), Check 0 (513 lines), the checks of V and K (`LANE/library/plan-2545-V-astra63-check.md`, `plan-2545-K-astra63-check.md`; rows 2548 and 2550), and every file of `LANE/ym4d-plan-2545/S-2551/` (three Lean sources, `checkpoint.md`, `guard.sh`, `audit.sh`, two audit logs, five Lean logs, six preflight logs).

Opened at the lines the source cites, as hypotheses only: N/WilsonLattice, LatticeFields, CutoffTrajectory, FiniteVolume, Existence, Phases, PerturbativeMatching, CorrelationHierarchy, VacuumReconstruction. Opened where cited: D:215–284, `LANE/GOAL.md`:8–26, `LANE/library/cmtev-contract-r8.md`:36–104, `LANE/library/plan-2533-H-astra63.md`:322–366.

SHA-256 prefixes: SRC `e62715d625d1e971`, P `c8f36d4ed45392df`, Check 0 `1c843c25b4ca2f57`, D `dfddc6647870c23f`, BRIEF-2551 `ff6033771621ae02`, Joint.lean `86fe7fed9a7d471f`, Bounds.lean `143440aa8214db32`, Margin.lean `c8c8ae83969872ef`. These equal the values in the author's `checkpoint.md` and `audit-final.log`. For the record: V check `4732aa5f50fa4bf5`, K check `c239e89d0c25a64a`, my brief `022cec47cba659b3`.

Not used as inputs:
- The new arguments of earlier checkers (section 15 of Check 0, section 12 of the V check, sections 12 and 20 of the K check). The V and K checks are used only for their verdicts, in section 11.
- The outside thread staged under `./_astra-thread/`. I listed it and searched it for the source and for its tags. It holds neither, and the source cites nothing from it.

## 2 · Method and limits

**Method.** For each claim I (a) read the cited lines, (b) re-derived the step by hand, by another route where one exists, (c) put the exact finite content into the Lean kernel in my own statements, and (d) tested the finite inequalities and the limit statements on small models with a failure criterion fixed before each run.

**What is independent of the author's work.**

| Step of the source | The author's route | My route |
|---|---|---|
| Sign falsifier, SRC §1 | Row sums of the mark | Conditional sums from the joint law of all three signs (`CheckS1.signModel`) |
| (S1)–(S2), compression and contraction | Conditional expectation on kernels | Enumeration of all closed paths of small chains against the kernel formulas (guide G1; exact in `CheckS1`), and a direct proof of T_x ≤ I at fixed x (3.5) |
| (S5), first inequality | Matrix entries in the eigenbasis of U; a second proof by a Gram matrix | Hölder's inequality for Schatten norms (3.7), a grid of exact 2×2 instances (`CheckS2.s5_grid`), guide G2 |
| (S4), (S6), limits | `trains` applied to one composite word | Line-by-line re-derivation (3.8, 3.9) and a limit test on a chain with three coexisting phases (guide G3) |
| (S11), angle step | One polynomial identity for the margin (`Bounds.angleSlack`) | The whole inequality by monotonicity and the addition formulas, with a case split (`CheckS2.angleFull`, `s11`, `marginFloor`) |
| (S16), spin control | Closed form from (S1) and a path argument | Enumeration of all 2⁸ and 4⁶ closed paths in the kernel (`CheckS1`), exact fractions and 60-digit limits (guide G4) |
| (S17) | One direction, with the trial retention (`Margin.fromPrice`) | The equivalence in both directions (`CheckS2.s17_iff`) |

**Limits of this check.**
- I did not verify N, the translation invariance of phase readings (D:240–249; Check 0 §2.3 item 6), the detector, or P's inequality (5). They enter as cleared dependencies or as hypotheses.
- The Lean files check rational and finite statements. They do not check operator theory on the row space, Wilson integration, the train limits or any asymptotic statement.
- The guides are small matrix models in floating point, with flagged cases recomputed at 60 or 80 digits. They can refute a step and cannot prove one.
- I did not search LANE for earlier attempts on S beyond the packet.
- Two context compactions happened during this session. After each I read the source again in full, and I took every number below from the logs on disk (section 14).

## 3 · Line by line

Each item gives the source lines, the verdict and the labels, then what I did. "Mine" marks a derivation that differs from the source's.

Notation of the source, kept here. The time circle has 2L steps and mesh a, and n = ⌊T/a⌋. Row x is at time −n, row z at L−n, row r at L. U is the one-step transfer operator on L² of a row with product Haar measure; k = Uⁿ, B₋ = U^{L−n}, D₀ = U^L, B₊ = U^{L+n}, Z = Tr U^{2L}. A is the kernel from x to z with Q inserted, a₀ = A/√(ZY), ρ_A = Σ_α A_α*A_α/(ZY). V is the same kernel with the central insertion replaced by 1 (same train), σ = ρ_V = V*V/‖V‖², e = ‖ρ_A − σ‖₁. Norms ‖·‖₁, ‖·‖₂ are the trace and Hilbert–Schmidt norms.

### 3.1 Scope, audit and imports (SRC:3–13, 32). HOLD

- SRC:3–5 is a prompt the author wrote for its own run and labels "not a quotation". It makes no claim.
- SRC:11, ARGUED. The target is the Clay goal for each group, with identification of the theory; one matched SU(2) witness is a first case; an estimate under the zero-edge hypothesis already serves the gap consumer, while S of (7) also asks at a positive edge. CHECKED (this checker, by reading `LANE/GOAL.md`:10–24, r8:38–50, P:102–107): consistent. P's (8) uses S only under m_W = 0.
- SRC:13, 32, CITED. I opened each cited range. Each says what the source uses it for. Two ranges are a little wider than the statement they point to (`fixedPeriod` is N/FiniteVolume:37–42, `pointwise` is N/Existence:24–26). Nothing depends on this.
- "No use of run K or new checker arguments" (SRC:13). CHECKED: the text uses neither. V and K occur only as names of the companion estimates in (S18).

### 3.2 The preregistered falsifier (SRC:15–27). HOLD, outside the Wilson class

Claim. X, Z, R are independent fair signs and the mark is XZ. Every one-row prediction is 0, the prediction from (X, Z) has squared norm 1, and the prediction from (X, R) is 0. So the inference "a small far-only term and small separate predictions give a positive lower comparison by projection and shielding alone" is rejected.

PROVED (source, two ways); CHECKED (this checker). E[XZ | X, R] = X·E[Z] = 0 because Z is independent of (X, R); E[XZ | X, Z] = XZ has square 1; the one-row means vanish for the same reason. The shielding premise holds trivially, since the mark is a function of (X, Z). Kernel: `CheckS1.signModel` computes all five families of conditional sums from the joint law of (X, Z, R) (section 8).

Scope. The model is three abstract variables. It is not a periodic path measure and not a Wilson insertion. The source says so (SRC:17, 19: "The test is against an inference only", "This does not implement a separated Wilson insertion"). Check 0 §7.3 (lines 270–274) already has an exact ring with Yₙ > 0 and Sₙ = 0, so this result confirms what was on record; it adds nothing against S.

The source's Lean output at SRC:23–27 is verbatim that of `lean-02.log`. My rerun gives the same three lines.

### 3.3 The two cuts and the normalization (SRC:34–42). HOLD; the limits are conditional on N and D

PROVED (source); CHECKED (this checker, re-derivation).

- *Factorization.* Rows x and z are L steps apart on a circle of 2L steps. A spatial plaquette lies in one row. A temporal plaquette joins two adjacent rows and the time bonds between them, so it lies in one closed arc. Given the two cut rows, the two open arcs (with their time bonds) are therefore independent.
- *Mirror.* The reflection τ ↦ −2n − τ fixes row x and maps row L−n to row −n−L, which is row L−n again. It exchanges the two open arcs and preserves Haar measure and the weight.
- *Y.* Write f = E[Q | x, z]. Then E[Q_α·Θ_x Q_α] = E[f_α·conj(f_α)] by the two facts above, so Y = ‖f‖² = Σ_α E[Q_α Θ_x Q_α] (SRC:36–37).
- *S ≤ Y.* Row r = L lies in the arc that does not contain Q. So E[Q | x, z, r] = f and E[Q | x, r] = E[f | x, r], a projection of f (SRC:40).
- *The pair (x, r) is not diametric.* No mirror fixes both rows, and the source never identifies S with a two-point function. Its reflected test (S3) gives only Y² ≤ S·R₋ with R₋ ≠ Y (3.6).
- *Limits* (SRC:42). The order "mesh at fixed period, refined periods, train spacing, localization, spatial differences" is the star of P:47. Y →* C(t+2T) and S₀ = Y₀ →* C(t) are P's normalizations, cleared in Check 0 §2.3 (lines 54–70). The source adds nothing to them and takes no macroscopic time inside the star.

Guide G1 compares Y = E[Q Θ_x Q] with ‖E[Q | x, z]‖² by enumerating paths: agreement to 3·10⁻¹³ in 8 cases.

### 3.4 The transfer operator (SRC:46–50). HOLD

PROVED (source); CHECKED (this checker, re-derivation).

- U(y, y′) = m(y)·K(y, y′)·m(y′), with m = exp(−½β·spatial action) > 0 and K the Haar integral over the time bonds of the temporal plaquette weights. It is real, symmetric, continuous and strictly positive.
- In temporal gauge the temporal weight of one spatial link is exp(β q·q′) up to a constant, because ½ Re tr(y y′⁻¹) = q·q′ for unit quaternions. Since exp(β q·q′) = Σ_j β^j ⟨q^{⊗j}, q′^{⊗j}⟩/j!, it is a positive definite kernel for β ≥ 0. A product over links of such kernels is one too. Call the product K₀.
- A time bond field v acts on the second row as a gauge transformation, and the plaquette weight with v is K₀(y, g_v·y′). Integrating v gives K = K₀ P_G, where P_G is the orthogonal projection onto gauge-invariant functions. K₀ commutes with the gauge action because it is invariant under simultaneous transformations. So K = P_G K₀ P_G ≥ 0 and U = m K m ≥ 0.
- β > 0 holds by N/CutoffTrajectory:37–39 (`bare`). A continuous kernel on a compact space is Hilbert–Schmidt, so U is compact. Z = Tr U^{2L} = ‖D₀‖₂² by composition.

Nothing here replaces the finite periodic system by a ground-state chain.

### 3.5 The compression (S1)–(S2) (SRC:52–62). HOLD

PROVED (source); CHECKED (this checker; re-derivation, a second proof of the contraction, exact path enumeration).

- *Pair densities.* The two arcs between x and z both have length L, so the density of (x, z) is D₀(x, z)²/Z. The arcs between x and r have lengths L+n and L−n, so the density of (x, r) is B₊(x, r)B₋(x, r)/Z.
- *Predictors.* E[Q | x, z] = A·D₀/D₀² = A/D₀. On the long arc from x to r the kernel with Q is Ak, so E[Q | x, r] = (Ak)/B₊. Divisions and products of kernels here are pointwise.
- *(S1).* ZY = ∫|A/D₀|² D₀² = ‖A‖₂². ZS = ∫|Ak/B₊|² B₊B₋ = ‖(Ak)·√(B₋/B₊)‖₂² = ‖𝒞A‖₂².
- *Contraction, the source's proof.* The joint density of (x, z, r) is D₀(x, z)k(z, r)B₋(r, x)/Z. For any kernel H the function H/D₀ of (x, z) has squared norm ‖H‖₂²/Z, because ∫k(z, r)B₋(r, x)dr = D₀(z, x). Its conditional expectation given (x, r) is (Hk)/B₊, with squared norm ‖𝒞H‖₂²/Z. Hence ‖𝒞H‖₂ ≤ ‖H‖₂ and 𝒟 = I − 𝒞*𝒞 lies in [0, I]. (S2) follows.
- *Contraction, mine, at fixed x.* 𝒞*𝒞 is the direct integral over x of T_x = k·mult(B₋(x, ·)/B₊(x, ·))·k (SRC:148). Fix x and a function ψ of z. Under the law of (z, r) given x, which is proportional to D₀(x, z)k(z, r)B₋(r, x), the function ψ/D₀(x, ·) has conditional expectation (kψ)/B₊(x, ·) given r. Comparing the two squared norms gives ⟨ψ, T_xψ⟩ ≤ ‖ψ‖². So 0 ≤ T_x ≤ I for every x, without the density and continuity argument of SRC:151.

Data paths. Guide G1: brute-force enumeration of the paths of small chains reproduces Z, Y, S, the two pair densities and both predictors to 8·10⁻¹³ (8 cases, real and complex marks, up to 3 components). `CheckS1` computes Y and S of a spin chain from their definitions, by enumerating all closed paths in the kernel, and finds the value that (S1) predicts (3.14). Guides G2 and G5 find 0 ≤ 𝒞*𝒞 ≤ I in all 334 instances where the operator was built as a matrix.

### 3.6 The reflected test (S3) (SRC:64–70). HOLD

PROVED (source, two ways); CHECKED (this checker).

- J is the kernel from x to row L−2n with Q, so Jk = A = kM. It exists once Q with its train fits before row L−2n. That holds on the tails of the period sequence for each fixed train (SRC:42, "each extra fixed physical translate below fits on the requisite tails").
- The mirror about x maps the interval [−n, L−2n] onto the short arc from r to x. So E[Θ_x Q | x, r] = conj(J)/B₋, with squared norm R₋ = Z⁻¹∫|J|²B₊/B₋.
- ⟨Ak, J⟩ = Tr(kA*J) = Tr(A*Jk) = ‖A‖₂² = ZY, because k is self-adjoint. The Cauchy–Schwarz inequality with weights √(B₋/B₊) and √(B₊/B₋) gives (ZY)² ≤ ZS·ZR₋.
- Second route (source): Q and Θ_x Q lie in the two arcs between x and r, so Y = E[E[Q | x, r]·E[Θ_x Q | x, r]] ≤ √(S·R₋).
- The negative remark is right: R₋ carries the inverse weight 1/B₋ of the short arc. It is bounded by E|Q|², which has no bound uniform in the cutoff (P:39 presumes none). So (S3) does not give S ≥ const·Y.

Guides G1 and G5: Y² ≤ S·R₋ in 248 cases, no violation.

### 3.7 The trace-norm inequality (S5) (SRC:86–107). HOLD

Claim. For W = U^{L−d} X U^{L−d} with X = Σ b_i H_i*H_i, real b_i and 2d < L:
‖W‖₁²/Z² ≤ Tr(X U^q X U^q)/Z ≤ Tr(X² U^{2q})/Z, with q = L − 2d.

PROVED (source, two ways for each inequality); PROVED (this checker, first inequality by a third route).

- *First inequality, mine.* L is even (N/CutoffTrajectory:35) and L/2 ≥ d. Write W = U^{L/2}·F·U^{L/2} with F = U^{L/2−d} X U^{L/2−d}. Hölder's inequality for Schatten norms with 1 = ¼ + ½ + ¼ gives ‖W‖₁ ≤ ‖U^{L/2}‖₄ ‖F‖₂ ‖U^{L/2}‖₄. Now ‖U^{L/2}‖₄⁴ = Tr U^{2L} = Z and ‖F‖₂² = Tr(X U^q X U^q). So ‖W‖₁² ≤ Z·Tr(X U^q X U^q).
- *The source's first proof.* Pair W with a contraction E. Then Tr(WE) = Tr(F·U^{L/2}EU^{L/2}) and ‖U^{L/2}EU^{L/2}‖₂² = Σ λ_i^L λ_j^L |E_ij|² ≤ ½Σ(λ_i^{2L} + λ_j^{2L})|E_ij|² ≤ Z, since the rows and columns of a contraction have square sum at most 1. Correct. Its second proof (signed rank-one tests in the eigenbasis of W) is also correct.
- *Second inequality.* Tr(X U^q X U^q) = Σ|X_ij|² λ_i^q λ_j^q ≤ Σ|X_ij|² λ_j^{2q} = Tr(X² U^{2q}), using 2ab ≤ a² + b² and |X_ij| = |X_ji|. Equivalently it is ⟨U^qX, XU^q⟩ ≤ ‖U^qX‖₂‖XU^q‖₂.
- All traces are finite at a finite stage: each H_i is a bounded continuous kernel, so X is trace class.

Kernel: `CheckS2.amgmSum` proves Σ 2xy·a ≤ Σ (x² + y²)·a for lists with weights a ≥ 0, which is the eigenvalue step in both inequalities. `CheckS2.s5_grid` checks (S5) itself on 5488 exact 2×2 integer instances (a guide, exact). `CheckS2.s5_equality` records that U = 1, X = 1 gives equality, so the constant 1 in the first inequality cannot be lowered. Guide G2: 182 random instances, no violation, the ratio of the two sides reaches 1.0000.

### 3.8 The limit of the last term of (S5) (SRC:109–123). HOLD, conditional on N

Claim. With lim₀ = mesh, then periods, then station spacing s, and with a·d → m·s for a fixed integer m above the largest station index: lim₀ Tr(X² U^{2L−4d})/Z = ∫h² dμ, where h = Σ b_i |P_i|²⟨(ΘQ_i)Q_i⟩_χ.

PROVED conditional on N (source); CHECKED (this checker, line by line against the statements of N).

- *What the trace is.* X(y, y′) = Σ b_i ∫conj(H_i(x, y))H_i(x, y′)dx is a path of 2d steps through row x that carries the word of H_i after x and its conjugate mirror before x. So Tr(X² U^{2L−4d})/Z is a periodic expectation of two such reflected words, the second being the first shifted by 2d steps, followed by 2L − 4d empty steps. The middle term of (S5) is the same with the two words L steps apart, at opposite points of the circle. The source bounds the middle term by the last one before any limit and makes no claim about clustering at half a period (SRC:123). Correct.
- *It is one separated word.* Each H_i ends with blank steps, so no two insertions coincide at the join. After the polynomials are expanded, each term is a finite list of token insertions at distinct sites. Reflected insertions are again token insertions, by `reflection` and `translate` (N/LatticeFields:55–66).
- *Mesh and period.* `fixedPeriod` (N/FiniteVolume:37–42) is uniform over lattice sites within δ of a compact set of separated continuum points inside the period. So the roundings, including a·d → m·s, do no harm. `pointwise` (N/Existence:24–26) then gives the unselected infinite-volume correlation at those points.
- *Train.* `trains` (N/Phases:45–48) takes any finite family of clusters, each a fixed separated word that may be empty and may be reflected, puts cluster j at time j·s, and gives the limit ∫ Π_j (reading of cluster j at χ) dμ(χ) as s → ∞. Translate the earliest station to 0. The first reflected word occupies clusters 0, …, 2J: the reflected station words, then the central pair, then the station words. The second occupies clusters 2m, …, 2m+2J. They are disjoint because m > J. A fixed offset inside a station (the shift T) is part of the cluster. All clusters are read at the same character, which is what `trains` states.
- *Result.* The product of the readings of one term is h_i(χ)h_j(χ); summing with b_i b_j gives h². The weight |P_i|² uses the translation invariance of each phase reading (D:240–249; Check 0 §2.3 item 6), an import.
- *Reality.* h must be real for 3.9. For every signature polynomial P, ∫|P|²⟨(ΘQ_i)Q_i⟩_χ dμ is the limit of a squared norm, hence ≥ 0. The functions |P|² are uniformly dense in the nonnegative continuous functions, by Stone–Weierstrass on the compact metric character space (N/CorrelationHierarchy:34–38) applied to square roots. The reading is continuous (`characterContinuity`, :131–132) and μ has full support (:125). So the reading is real and nonnegative at every χ, as SRC:117 says.

One small point the source leaves implicit: "empty central pairs have reading 1" (SRC:117). It follows from N: for two empty clusters `trains` gives ∫c₀² dμ = 1 and ∫|c₀|² dμ = 1 for the empty reading c₀, while ∫c₀ dμ = 1, so c₀ = 1 almost everywhere and then everywhere by continuity and full support. (My derivation; it uses that the finite-cutoff expectation of the empty word is 1.) The unit token of N/LatticeFields:46–47 (`unit`, `unitFinite`) is an alternative.

### 3.9 The L¹ bound (S6) and the far-row comparison (S4) (SRC:75–84, 125–141). HOLD, conditional on N

Claims. (S6): limsup₀ ‖W‖₁/Z ≤ ∫|h| dμ. (S4): limsup* ‖ρ_A − ρ_V‖₁ = 0 at each fixed t, T.

PROVED conditional on N (source); CHECKED (this checker, re-derivation with the normalization step written out; limit test G3).

- *(S6).* Let P₊, P₋ be signature polynomials close to √h₊, √h₋ in the uniform norm, and V₊, V₋ the kernels with empty centre and these trains. Add (V₊, −1) and (V₋, +1) to the list, with a larger m. By 3.7 and 3.8, limsup₀ ‖W − V₊*V₊ + V₋*V₋‖₁/Z ≤ ‖h − |P₊|² + |P₋|²‖_{L²(μ)}. Also ‖V±*V±‖₁/Z = ‖V±‖₂²/Z → ∫|P±|² dμ, a diametric reading with empty centre. The triangle inequality gives limsup₀ ‖W‖₁/Z ≤ ‖h − |P₊|² + |P₋|²‖_{L²} + ∫|P₊|² dμ + ∫|P₋|² dμ. Let the approximation improve: the first term tends to 0 and the others to ∫h₊ + ∫h₋ = ∫|h| dμ. The auxiliary trains are a device of proof; the experiment keeps its own selector.
- *Apply it.* Take W = Σ_α A_α*A_α − c·V*V with c = g(χ*), where g(χ) = Σ_α⟨(ΘQ_α)Q_α⟩_χ is the central reading at fixed differences and χ* is the selected character. Then h = |P_tr|²(g − c) and limsup₀ ‖W‖₁/Z ≤ ε_P := ∫|P_tr|²|g − c| dμ.
- *Normalization, written out (mine).* Put W₁ = ΣA_α*A_α/Z, W₂ = V*V/Z, y = Tr W₁ = Y, v = Tr W₂. Then ρ_A − ρ_V = (W₁ − cW₂)/y + (c/y − 1/v)W₂, and |cv − y| = |Tr(cW₂ − W₁)| ≤ ‖W₁ − cW₂‖₁. Hence ‖ρ_A − ρ_V‖₁ ≤ 2‖W₁ − cW₂‖₁/y. After lim₀ the right side is at most 2ε_P/y_P with y_P = ∫|P_tr|² g dμ. Under localization ε_P → |g(χ*) − c| = 0 and y_P → c. For small differences c > 0, since c → C(t+2T) > 0. So the nested upper limits are 0. This is (S4).
- *Quotients.* The only division is by y, whose limit c is positive at the stage where it is used. No limit of a quotient is replaced by a quotient of limits with a vanishing denominator.
- *What (S4) does and does not say* (SRC:84). It controls every contraction on the far row, uniformly. It does not control functions of the pair (x, z). The source says exactly this.
- The L² bound alone would need ∫|P_tr|⁴(g − c)² dμ → 0, a fourth-moment condition on the selector. (S6) removes it. Correct.

Limit test G3 (a chain with three blocks of top eigenvalue 1, so the periodic trace is an equal mixture of three "phases"; outside the Wilson class). ‖W‖₁/Z tends to 0.37272507, which is the L¹ norm of h to 10⁻¹⁴. The (S5) bound tends to the L² norm 0.38475862. ‖ρ_A − ρ_V‖₁ tends to 0.000000 with a selector supported on one phase, to 0.027323 with a nearly selected one, and to 0.564000 with no selection; the last two numbers equal the mean of |P|²|g − c| divided by c. So (S6) is sharp in this model, and (S4) fails without selection, as it should.

### 3.10 The loss bound (S7), the floor, the selective form (SRC:144–178). HOLD

Claim (S7): √(1 − S/Y) ≤ √δ(σ) + √e, where δ(σ) is the supremum of ‖𝒟^{1/2}H‖₂² over all countable lists H of kernels with H*H = σ.

PROVED (source); CHECKED (this checker, re-derivation; guides).

- *Polar step.* a₀ = W₀√ρ_A, with W₀ a partial isometry from the far-row space into the direct sum of copies of the near-row space. Enlarge the direct sum by one more copy and extend W₀ to an isometry Ŵ on the whole far-row space. Then H = Ŵ√σ has H*H = σ, and ‖a₀ − H‖₂ = ‖√ρ_A − √σ‖₂.
- *Square roots.* With P = √ρ_A, Q′ = √σ, J′ = P − Q′: P² − Q′² = PJ′ + J′Q′, and Tr((PJ′ + J′Q′) sign J′) = Tr(|J′|(P + Q′)). In an eigenbasis of J′ with eigenvalues j_i this is Σ|j_i|(P_ii + Q′_ii) ≥ Σ|j_i||P_ii − Q′_ii| = Tr J′². The left side is at most ‖ρ_A − σ‖₁ = e. So ‖a₀ − H‖₂² ≤ e. This is the Powers–Størmer inequality.
- *Triangle.* √(1 − S/Y) = ‖𝒟^{1/2}a₀‖ ≤ ‖𝒟^{1/2}H‖ + ‖a₀ − H‖ ≤ √δ(σ) + √e. With (S4), liminf* S/Y ≥ 1 − limsup* δ(σ).
- *Floor* (SRC:165–170). S/Y = ∫|a₀k|²B₋/B₊ ≥ b‖a₀k‖₂² = b·Tr(k²ρ_A) with b = min B₋/B₊ > 0. The trace is positive: if Ak = 0 then the range of A* lies in ker U, but A ends with a blank power of U, so that range is orthogonal to ker U and A = 0. The same argument gives 1 − δ(σ) ≥ b·Tr(k²σ). The source claims the floor at a fixed cutoff only. Correct.
- *Selective form* (SRC:172–176). ‖a₀(I − P)‖₂² = Tr((I − P)ρ_A) ≤ Tr((I − P)σ) + e; apply the contractions 𝒞 and 𝒟^{1/2}. Correct, with no factor for rank or volume.
- *The stall* (SRC:161, 178, ARGUED). The supremum runs over every way of attaching right vectors to near rows. The source does not claim that δ(σ) < 1. This is an accurate statement of what (S7) gives: a valid bound, optimal given the right density alone, with no positive number attached.

Guides G2 and G5: (S7) with H = Ŵ√σ in 640 cases, Powers–Størmer in 400, the floor in 640, the selective form in 800 tests; no violation. In G5 the retained fraction S/Y goes down to 0.024.

### 3.11 The strip (S8), the identity (S9), the joint restriction (SRC:185–205). HOLD; the limits are conditional on N

PROVED (source); CHECKED (this checker, re-derivation; guide for the identity).

- *Entries.* In the eigenbasis of U, with u_i = λ_iⁿ: A = kM′k and A′ = k²M′, where M′ is the kernel with Q from row 0 to row L−2n. M′ ends with a blank step, so M′_ij = 0 when λ_j = 0. Hence A′_ij = (u_i/u_j)A_ij = d_ij A_ij on the positive support and both vanish elsewhere. No inverse acts on general data.
- *Identity.* Σ|d_ij − b|²|A_ij|² = ‖A′ − bA‖₂². Guide G2: relative difference below 10⁻⁸ in 400 cases.
- *Limit.* ‖A‖₂²/Z = Yₙ →* C(t+2T). ‖A′‖₂²/Z is the diameter reading with the preparation 2n steps from its near cut, →* C(t+4T). ⟨A′, A⟩/Z is a reflected word whose two central marks are (2T + t/2) + (T + t/2) = t + 3T apart, with the same train weight by translation invariance, →* C(t+3T). So ‖A′ − bA‖₂²/(ZY) →* [C(t+4T) − 2bC(t+3T) + b²C(t+2T)]/C(t+2T), which is the right side of (S9). The denominator has a positive limit.
- *Late t.* With b = τ = e^{−T m_W} the integrand (e^{−TE} − τ)² is bounded, continuous and zero at the edge. The law proportional to e^{−(t+2T)E}dν concentrates at the edge as t → ∞. Fix t₀ > 0. For t > t₀ the mass of e^{−(t+2T)E}dν above m_W + ε is at most e^{−(t−t₀)(m_W+ε)}·C(t₀ + 2T), and the total mass is at least e^{−(t+2T)(m_W+ε/2)}·ν([m_W, m_W + ε/2]), which is positive by the definition of the edge. The quotient is e^{−tε/2} times a constant that does not depend on t. So the right side of (S9) tends to 0.
- *(S8).* ‖(1 − Π)a₀‖₂² ≤ η⁻² Σ|d_ij − τ|²|a₀,ij|² by Chebyshev's inequality. Take limsup*, then t → ∞.
- *Joint restriction* (SRC:205). The list H = Ŵ√σ of 3.10 has ‖(1 − Π)H‖ ≤ ‖(1 − Π)a₀‖ + √e, which tends to 0 in the order star, then t. So the supremum in (S7) may be restricted to lists within ε of the strip. For a test M with ‖M‖ ≤ 1: |⟨a₀, Ma₀⟩ − ⟨Πa₀, MΠa₀⟩| ≤ 2‖(1 − Π)a₀‖ (guides: 153 cases).

Physical reading. d_ij = (λ_i/λ_j)ⁿ compares the two transfer energies over the physical time T. (S8) says that the predicted square sits on pairs whose energy difference is the edge m_W. Neither n nor any energy is fixed in lattice units, as SRC:203 says. The strip does not bound either energy by itself (SRC:205, last sentence).

### 3.12 The scalar test (S10)–(S12) (SRC:207–250). HOLD

Claim (S11): Sₙ/Yₙ ≥ ℱ(p, b) = [√(pb) − √((1−p)(1−b))]₊², with p = m_g²/m_{g²}, b = (ℓ/m_{g²})[m_w²/J_ℓ − m_{w²}]₊, J_ℓ = ∫ℓ/(ℓ + h_c) dγ, h_c = c²B₋/B₊, dγ = |a₀|².

PROVED (source); CHECKED (this checker, re-derivation; the angle step and the margin in the kernel by another certificate; guides, including flagged cases).

- *Trial vector.* v = a₀g/√m_{g²} is a unit list and ⟨a₀, v⟩ = m_g/√m_{g²} = √p.
- *Its retention.* gk = cw, so ‖𝒞(a₀g)‖² = ∫|a₀gk|²B₋/B₊ = ∫h_c|a₀w|², both factors taken at the same pair of row configurations (SRC:209).
- *Weighted Cauchy–Schwarz.* m_w = ⟨a₀, a₀w⟩, so m_w² ≤ ∫|a₀|²/(ℓ + h_c) · ∫(ℓ + h_c)|a₀w|² = (J_ℓ/ℓ)(ℓ m_{w²} + m_{g²}‖𝒞v‖²). Hence b ≤ B := ‖𝒞v‖² ≤ 1.
- *Angles.* f ↦ (𝒞f, 𝒟^{1/2}f) is an isometry, so √p = ⟨a₀, v⟩ ≤ √(sB) + √((1−s)(1−B)) with s = S/Y. With angles in [0, π/2] whose cosines are √s, √B, √p, √b: θ_s ≤ θ_B + θ_p ≤ θ_b + θ_p, so √s ≥ cos(θ_b + θ_p) when that sum is below π/2, and ℱ = 0 otherwise.
- *Kernel, mine.* `CheckS2.angleFull` proves the angle step for rational surrogates of the eight square roots: from √p ≤ √(sB) + √((1−s)(1−B)) and b ≤ B it derives √(pb) − √((1−p)(1−b)) ≤ √s. The proof uses monotonicity on the quarter circle and the addition formulas, with a case split on √s ≥ √B. The author's `angleSlack` is one polynomial identity for the margin form only. `CheckS2.s11` squares the result; `CheckS2.marginFloor` proves that p + b ≥ 1 + ζ gives √(pb) − √((1−p)(1−b)) ≥ ζ, the remark at SRC:248.
- *(S12).* |Tr(ρ_A f) − Tr(σf)| ≤ e for 0 ≤ f ≤ 1, and g, g², w, w² lie in [0, 1]. The replacements lower p and b, and ℱ is nondecreasing in both. The formulas hold before every limit. No quotient is taken of limits; a degenerate denominator gets the bound 0. CHECKED.
- *Special case* (SRC:250). If u/c → 1 in the no-mark spectral probability, the four moments tend to 1 and p → 1. If also γ{h_c ≥ h} ≥ f > 0, then J_ℓ ≤ 1 − fh/(ℓ + h) and b ≥ ℓfh/(ℓ + h − fh), which increases to fh as ℓ → ∞. CHECKED. The source presents this as an example under added hypotheses and does not claim them.

Guides. G2: b ≤ B, B ≤ 1 and ℱ ≤ S/Y in 2400 evaluations each, and 17636 checks of (S12). G5 (lossy chains, S/Y from 0.024 to 1): 2880 more evaluations of each. In double precision the check b ≤ B exceeded my tolerance of 10⁻⁹ in twelve evaluations (three in G2, six in a debug grid, three in G5), all with ℓ/m_{g²} between 10⁶ and 10¹³, where the subtraction m_w²/J_ℓ − m_{w²} is amplified. Recomputed at 80 digits (G2) or 60 digits (G5), all twelve satisfy b < B and ℱ < S/Y. Details are in section 9.

### 3.13 The operator prices (S13), (S14), the bound (S15), the unresolved part (SRC:253–279). HOLD; (S15) conditional on N

PROVED (source); CHECKED (this checker).

- *(S13).* J_ℓ = ⟨a₀, Ra₀⟩ = ⟨a₀, (R − N_R)a₀⟩ + Tr(ρ_A N). The second term is at most Tr(σN) + e. Since −I ≤ R − N_R ≤ I, the first is at most ⟨Πa₀, (R − N_R)Πa₀⟩ + 2θ ≤ d_N + 2θ. Also J_ℓ ≤ 1. So J_ℓ ≤ J̄_ℓ = min{1, Tr(σN) + d_N + 2θ + e}, which is positive because J_ℓ > 0.
- *(S14).* S/Y = ⟨a₀, 𝒯a₀⟩ = Tr(ρ_A N) − ⟨a₀, (N_R − 𝒯)a₀⟩, and the same two estimates give the display.
- *(S15).* Let P′ approximate (M₀ − |P_tr|²)^{1/2} uniformly and let V′ be its kernel with empty centre. The combination V*V + V′*V′ − M₀D₀*D₀ has reading |P_tr|² + |P′|² − M₀, which is uniformly small. By (S6) its trace norm over Z is small in upper limit. For a positive contraction E, Tr(V′*V′E) ≥ 0, so Tr(V*VE)/Z − M₀Tr(ωE) is at most that trace norm. Correct, and uniform in E. The restriction "for each fixed selector, before localization" is necessary: M₀ = sup|P_tr|² has no bound along the localizing sequence, as SRC:277 says.
- *The unresolved part* (SRC:279, ARGUED). The first two terms of (S13) are not shown small. No positive margin is shown in (S14), or in (S7). The source claims no strict weakening and states that its only unconditional number is zero. This is an accurate account of the text above it.

Guides. G2 and G5: (S13) in 334 cases, (S14) in 334, no violation. (The counter "S14 tests 306" in `g2_bounds.log` is two tests per case: 153 of the display (S14) and 153 of 𝒯 ≤ I.) G3: the supremum over positive contractions E of the left side of (S15) is below 10⁻¹⁶ in the three-phase model.

### 3.14 The spin control (S16) (SRC:284–313). HOLD, outside the Wilson class

Claims. N = P² independent spins, each with symmetric stochastic transfer of eigenvalues 1 and e^{−2εs}, ε = P⁻⁴, period P with the mesh limit first. The mark replaces one transfer step by the same step followed by a flip of all spins. Then: Y = 1; the far-row density equals that of the empty preparation exactly; the entries join equal energies; every eigenvalue of the n-step transfer is at least e^{−2εvN} → 1; every one-row prediction is the scalar m; S = s₁^N with s₁ as in (S16); P(1 − s₁) → 4T; the centred retention (s₁^N − m²)/(1 − m²) → 0; J_ℓ → 1.

PROVED (source, two ways); CHECKED (this checker: algebra by hand, exact enumeration in the kernel, exact fractions and 60-digit limits).

- *Structure.* F commutes with the transfer and F² = 1. So A = 𝕌_l F, A*A = 𝕌_l², Y = Tr 𝕌_l²/Tr 𝕌_{2l} = 1, and A is diagonal in the joint eigenbasis.
- *One row.* Closing the path at a row gives the ratio of the diagonals of 𝕌_P F and 𝕌_P, which is (q_P/p_P)^N = m.
- *(S16), by hand.* With p± , q± the entries of the transfers of lengths l ± v, the first form is s₁ = [q₊²p₋/p₊ + p₊²q₋/q₊]/(p₊p₋ + q₊q₋). Then (p₊p₋ + q₊q₋)p₊q₊ − (q₋p₊³ + p₋q₊³) = (p₊ − q₊)(p₊ + q₊)(p₋q₊ − q₋p₊) = b·(a′ − b)/2, and (p₊p₋ + q₊q₋)p₊q₊ = (1 + a′b)(1 − b²)/8. The quotient is 4b(a′ − b)/((1 − b²)(1 + a′b)). This factoring is mine (`CheckS2.flipFactor`, `flipGap`); the author expands in a′ and b (`Bounds.flipLoss`).
- *Limits.* a′ − b ≈ 4εT, 1 − b² ≈ 4ε(l + T), a′, b → 1, so 1 − s₁ ≈ 2T/(l + T) and P(1 − s₁) → 4T. Then s₁^N ≤ exp(−N(1 − s₁)) = exp(−4TP(1 + o(1))) → 0, and m = tanh(εP)^N → 0.
- *Centring.* E[Q − m | row] = 0; the diameter norm becomes 1 − m² and the retained norm s₁^N − m². The change of the far-row density is at most 2m + m² in trace norm before normalization.
- *The bad set.* Under dγ each coordinate is "opposite" with probability p_l²/(p_l² + q_l²); the chance of any exception is at most N q_l²/(p_l² + q_l²) ≈ P²·P⁻⁶/4. On all-opposite pairs h₁ = (q₋/q₊)^N ≈ (1 − 2T/(l + T))^{P²} → 0. So J_ℓ → 1.
- *Tensoring* (SRC:313). For two independent chains and the product of their marks, conditional expectations given the rows of both factor, so Y and S multiply. With the centred flip and the wave mark of P:396–427: Y → the Laplace sum of that control (no atom at zero energy), S/Y → 0·1, every one-row prediction is 0.

Kernel, mine (`CheckS1`). One spin, 8 steps, step weights 3 : 1, n = 1, by enumeration of all 256 closed paths: Z = 4⁸ + 2⁸ = 65792 (the trace of the eighth power of the step matrix with entries 3, 1, 1, 3), Y = 1, S = 86613/87637, each of the rows −1, 0, L−n, L predicts m = 255/257 at both values, and the centred ratio is 84/341. The closed form (S16) at a′ = 1/8, b = 1/32 gives 1 − s₁ = 1024/87637, the same number. Two spins, 6 steps, weights 7 : 1, all 4096 paths: Y = 1 and S = (28706689/40650625)², the square of the one-spin closed form at a′ = 9/16, b = 81/256.

Guide G4. Exact fractions for six parameter sets (up to three spins; two of them are the kernel instances) agree with (S16), with m and with the centred ratio. At 60 digits: P(1 − s₁) = 3.636, 3.922, 3.992, 3.9992, 3.99992 for T = 1 and P = 20, …, 10⁵; the centred retention at T = 1, P = 100 is 1.8·10⁻¹⁷⁴; J₁ is above 0.999999997 in all fifteen rows of the table; the smallest eigenvalue of the n-step transfer is 0.9998 at T = 1, P = 100. The product of the flip chain with a second chain factorizes exactly.

Class. The model is a periodic nearest-neighbour path measure whose transfer operator is symmetric, entrywise positive and positive semidefinite. So the finite statements (S1)–(S3), (S5), (S7), (S11)–(S14) apply to it, and guide G5 confirms them on perturbed versions. It is not in the class of S: the number of spins and the coupling change with the period, the mark is a global flip with no uniform bound and no fixed stencil, and there is no train or selected character. The source says this (SRC:286, 313).

What it rejects. In the class of periodic path measures with such transfer operators, the following do not imply a positive lower bound for S/Y: equality of the far-row density with the no-mark density (the conclusion of (S4)), support of a₀ on the strip (the conclusion of (S8), here with d_ij = 1 exactly), vanishing of every one-row prediction, and n-step transfer eigenvalues uniformly close to 1. This is the inference the source says it tests (SRC:286).

### 3.15 Wave, phase, slab (SRC:315–319). HOLD at the stated scope

- *Wave*, CITED. Check 0:198–210 and 465 do record Sₙ/Yₙ →* 1 and K = 0 for the Gaussian control (23), and that V fails there when arbitrarily light modes are occupied. "A radiative signal need not fail S" is a correct reading. The source imports nothing about an interacting Coulomb phase.
- *Phase*, PROVED conditional on N (source), CHECKED with guide G3. The reference ρ_V keeps the weight of a phase label shared by both ends, and (S6) bounds the difference by the L¹ norm of (g − c) against the squared selector. "It is invalid to argue from the smallness of a test on an unselected mixture": in G3 the unselected difference is 0.564 while the selected one is 0. P:84–90 is (6), which bounds the first moment predicted by the far row.
- *Slab*, ARGUED. A mode absent from the diameter predictor does not contribute to Y; whether an added sector matters is a question about the detector premises P:24–35. I agree with the statements. They are scope statements, not results.

### 3.16 The shortfall test (S17), the consumer (S18), one duration (SRC:322–343). HOLD; (S17) itself is not proved

- *(S17) is the test of 3.12.* Divide (S17) by J_ℓ m_{g²} > 0: it reads 1 + ζ ≤ p + b′ with b′ = (ℓ/m_{g²})(m_w²/J_ℓ − m_{w²}). If b′ ≥ 0 this is p + b ≥ 1 + ζ. If b′ < 0 then b = 0, and both tests fail because p ≤ 1 < 1 + ζ. So for ζ > 0 the two are equivalent. PROVED (source and this checker); kernel `CheckS2.s17_iff` (both directions) and `s17_pospart`. Guide G5 tested the equivalence on 2880 random evaluations.
- *With no-mark moments.* The corrected test (moments of σ, with +e and −e as in SRC:329, and J̄_ℓ ≥ J_ℓ) implies p_lo + b_lo ≥ 1 + ζ for the lower bounds of (S12), hence Sₙ/Yₙ ≥ ζ² at that stage by `marginFloor` and `s11`. If it holds with one ζ > 0 on the nested tails, 𝓛(Sₙ/Yₙ) ≥ ζ². CHECKED.
- *Status.* Neither (S17) nor a positive margin in (S14) is proved. The source says so, and says that a failure of either sufficient test would not refute S (SRC:329). Correct.
- *(S18).* By P's shielding (9), S_j is nonincreasing, so F ≥ Sₙ/S₀ ≥ s_f Yₙ/S₀ for a certificate s_f ≤ Sₙ/Yₙ. B = (Σr_j/ΣS_j)·F gives the second display. In (5) the bracket (a + 1/ρ)B + K is nonnegative and 1 − Sₙ/S₀ ≤ 1 − s_f Yₙ/S₀, which gives the third (`CheckS2.s18_third`). PROVED conditional on P (5) and (9).
- *Zero edge.* Yₙ/S₀ →* C(t+2T)/C(t) → e^{−2T m_W}; with m_W = 0, a positive tail fraction and V on the same tuple give 𝓛B > 0, and (5) with B ≤ 1 and na → T forces liminf(K/T) ≥ (liminf B)² − 1/(ρT), against K. This is P's (8) (P:102–107; Check 0 §6.2) with the source's certificate in place of S. Correct. A proof of the tail fraction under m_W = 0 alone would suffice for this use and would leave S at a positive edge undecided, as SRC:337 says.
- *One duration.* The condition "s* > x*" of SRC:343 is the condition 𝒫(s*) > 0 of P (24)–(25): for the positive root x of 𝒫, x·𝒫(s) = (s − x)·[(v² + v/(ρT))·s·x + k] with a positive bracket (`CheckS2.rootTest`). The bound m_phys ≥ (4T)⁻¹ log(s*/x*) is P (25). "No such triple is supplied here" is right.

### 3.17 Decision paragraph, work record, RESULT (SRC:345–410). HOLD

- *Decision paragraph* (SRC:345). One ordinary S session spent; inputs to a controlled loss; the comparison open; the control rejects nothing in the Wilson class; no repair request, no strict weakening, no band move, no gap claim; V and K not used as premises. Each statement is true of the text. Section 11 adds what the rules give now that K has its check.
- *Work record* (SRC:350–408). CHECKED against the files: the three Lean sources and their hashes; the commands; the free-memory figures of preflights 02–06 (67, 68, 68, 68, 68); the first preflight, which could not list processes and started no job; the two failed builds (`lean-03.log`, `lean-05.log`), whose `sorryAx` lines belong to the failed builds only; the verbatim outputs at SRC:23–27, 364–373, 377–380. My rerun of the three sources reproduces `lean-02.log`, `lean-04.log` and `lean-06.log` byte for byte (section 8).
- *The scope the author gives the kernel checks* (SRC:360): "The rational checks do not certify the real-variable extensions, compact operator theory, Wilson integration, train limits, reconstruction, asymptotics, or a physical estimate." Accurate.
- *RESULT line* (SRC:410). Accurate. In particular "FAILED to prove or refute S on matched SU(2)" and "The first unproved step here is a positive tail margin in (S17) … or a compatible direct lower bound".

## 4 · The points text C names for S

### 4.1 The two cuts

- The cut (x, z) = (−n, L−n) is diametric. Only there do the mirror and the factorization turn the squared prediction into a reflected two-point reading, Yₙ →* C(t+2T).
- The cut (x, r) = (−n, L) is not diametric for n ≥ 1. The source treats Sₙ only as the norm of a projection of the first predictor, Sₙ = ‖𝒞A‖₂²/Z, with a weight B₋/B₊ that compares the empty kernels of the two unequal arcs. It never equates Sₙ with a reflected two-point function. Its reflected test (S3) has the price R₋, which is not Yₙ.
- The spin control shows that Sₙ < Yₙ can be strict by any factor (exact instance: Sₙ/Yₙ = 86613/87637 for one spin, tending to 0 for P² spins).

### 4.2 The train

- A and V carry the very same train. So do the three readings in (S9), and the reflected partners in every Gram.
- The composite word of 3.8 is the only new use of `trains`. I checked that it is one finite family of clusters at integer multiples of the spacing, that the two halves have disjoint station lists (m above the largest station index), that offsets by T sit inside clusters, and that all clusters are read at one character.
- The auxiliary polynomials P₊, P₋, P′ occur only inside proofs of bounds on the original kernels. The experiment and its selector are not changed.
- Translation invariance of each phase reading is used wherever one side of a mirror is shifted (S4, S9). It is an import (D:240–249; Check 0 §2.3 item 6).

### 4.3 Joint information

- (S4) controls everything that can be tested on the far row alone, including off-diagonal matrix entries of the far-row density. It says nothing about functions of the pair (x, z).
- The loss in (S2) depends on the pair: 𝒟 is a direct integral over x of operators D_x on the far row. The supremum in (S7) ranges over every way of attaching far-row vectors to near rows, which is why it yields no number.
- The sign model and the spin control are marks that are visible only jointly. In the spin control every single row predicts the same scalar m → 0, the far-row density equals the no-mark density exactly, and the whole fraction is lost.
- (S10)–(S14) are the only statements of the return that test the joint law: J_ℓ is an average over pairs under the predicted square γ.

### 4.4 Every use of a limit of a quotient

| Quotient | Where | How it is handled | Verdict |
|---|---|---|---|
| Sₙ/Yₙ | the target, (S7), (S11), (S14) | Each bound is on the quotient at a finite stage with Yₙ > 0, which holds eventually since Yₙ →* C(t+2T) > 0. No quotient of limits. | safe |
| A/D₀, (Ak)/B₊, J/B₋, B₋/B₊ | (S1)–(S3), (S10) | Pointwise ratios of continuous kernels with strictly positive denominators at a fixed cutoff. No limit is taken of them. | safe |
| ρ_A, a₀ (division by ZY) | (S4), (S7)–(S14) | Finite stage, Y > 0. In the proof of (S4) the division is by y with limit c > 0 (3.9). | safe |
| ρ_V (division by ‖V‖²) | (S4) | ‖V‖²/Z → ∫|P_tr|² dμ = 1. | safe |
| ‖A′ − bA‖²/(ZY) | (S9) | Numerator and denominator converge; the denominator tends to C(t+2T) > 0. | safe |
| d_ij = u_i/u_j | (S8), (S9) | Only on the positive spectral support, and only through A′ = d∘A, which needs no inverse on general data. | safe |
| p = m_g²/m_{g²}, b = (ℓ/m_{g²})[…]₊ | (S11), (S12), (S17) | Lower bounds are substituted before any limit; a degenerate denominator gets the bound 0; (S17) is written with denominators cleared. | safe |
| e-errors against small probabilities | (S12), (S15) | (S4) is never divided by a vanishing probability (SRC:248). (S15) is stated per fixed selector because M₀ is unbounded. | safe |
| Yₙ/S₀ | (S18) | →* C(t+2T)/C(t), positive denominator, then → e^{−2T m_W}. A certificate on the limiting fraction is used through eventual lower bounds with slack. | safe |
| The tilted law e^{−tE}dν/C(t) | (S9), (S18) | C > 0; concentration at the edge proved with explicit bounds. | safe |
| (s₁^N − m²)/(1 − m²), p/q ratios | (S16) | Finite, exact; 1 − m² → 1. | safe |

I found no place where a limit of a quotient is replaced by a quotient of limits with a denominator that may vanish.

### 4.5 Common witness

All statements about the Wilson law refer to one construction and MatchedRun, one period sequence with its refinement, one hierarchy, its selected character, one train and one set of differences (SRC:32). (S4), (S8) and (S15) use nothing from another witness, phase or period. The controls are other models and are labelled so. V and K are not used as premises; in (S18) they must hold on the same tuple, and the source says so (SRC:337, 343).

### 4.6 Physical scale

T is a fixed physical duration and n = ⌊T/a⌋ grows as the mesh shrinks. The strip is centred at τ = e^{−T m_W}, a physical number. The moments m_g, m_w are spectral functions of k = Uⁿ, the transfer over the physical time T, normalized by a free positive c. Nothing is held fixed in lattice units. The floor b·Tr(k²ρ_A) of SRC:165 is the one statement tied to a cutoff, and the source does not carry it through a limit. In the spin control the loss occurs at every fixed T > 0, with P(1 − s₁) → 4T.

### 4.7 Order of limits

- Star: mesh at fixed period, periods, train spacing, localization, spatial differences. Then t → ∞. Then T → ∞. This is the order of P:47 and (7).
- (S4) holds at each fixed t and T, after the full star. (S6) and (S15) hold after the first three limits, for a fixed selector; the source marks (S15) as "before localization".
- (S8) takes star, then t, at fixed T. The joint restriction uses the same order. No statement chooses a mesh together with a diverging T (SRC:270).
- (S5) is applied at a finite stage, before any limit, so the half-period arrangement in its middle term never needs a clustering estimate.
- In the spin control the mesh limit comes first and then P → ∞, with N and ε tied to P. This is a different family of models for each P, which is one reason it is outside the class.

## 5 · Attempts to break an inference where it should fail

| # | Inference tested | Control | Outcome | Is the control in the claimed class? |
|---|---|---|---|---|
| 1 | Small far-row term and small one-row predictions give a positive retained fraction | Three independent signs, mark XZ (SRC §1; `CheckS1.signModel`) | Fails, as it should: Y-analogue 1, S-analogue 0 | No. An abstract three-variable law. It tests an inference only. |
| 2 | The conclusions of (S4) and (S8), zero one-row predictions and near-unit transfer give a positive fraction | Spin control (SRC §5.1; `CheckS1`, G4) | Fails, as it should: centred retention → 0 | In the class of periodic chains with symmetric, positive, positive-semidefinite transfer, where the finite lemmas hold. Not in the class of S (3.14). |
| 3 | (S4) without selection: the marked far-row density equals the no-mark one on a mixture | Three-phase chain (G3) | Fails, as it should: 0.564 unselected, 0.027 nearly selected, 0 selected | No. A block-diagonal toy. It shows that the selection is needed, as SRC:318 says. |
| 4 | Sₙ = Yₙ by reflection | Spin control | Fails, as it should: 86613/87637 < 1 at one spin | As in line 2. |
| 5 | The finite inequalities (S3), (S7), (S11)–(S14) when most of the signal is lost | Perturbed spin chains with flip-type marks (G5), Sₙ/Yₙ from 0.024 to 1 | I could not break them: no violation after high-precision recomputation of flagged cases | These chains satisfy the hypotheses of the finite lemmas. |
| 6 | The constant 1 in the first inequality of (S5) could be lowered | U = 1, X = 1 (`CheckS2.s5_equality`); G2 | Equality is attained | Finite matrices; in the hypotheses of (S5). |
| 7 | (S7), or its strip-restricted form, could give a positive number from the far-row density alone | Spin control with the uncentred flip | It cannot: there ρ_A = σ exactly, so H = a₀ is admissible and δ(σ) ≥ 1 − S/Y → 1; a₀ lies exactly on the strip, so the restricted supremum also tends to 1 | As in line 2. |

Line 7 is a direct consequence of the definitions and of (S16). It shows that any proof of a positive margin has to use a property of the Wilson preparation that the spin control lacks. The source says the same in other words (SRC:178, 286).

No counterexample here, the source's or mine, is in the class of S. S is not refuted on any witness.

## 6 · Strict weakening, equivalent reformulations, adverse uses

**Strict weakening.** None is claimed (SRC:279, 345) and I found none. So the three-part test of text C and P:234 (forward implication, separation in the same class with the background fixed, restored consumer; strict weakening in the sense of r8:50) has nothing to apply to.

**Equivalent reformulations**, named as such:
- (S1)–(S2): Sₙ/Yₙ = ‖𝒞a₀‖₂² exactly. S of (7) is the statement 𝓛‖𝒞a₀‖₂² > 0. This rewrites the unknown with the transfer operator. It is not an estimate.
- (S17) and "p + b ≥ 1 + ζ" are the same test for ζ > 0 (`CheckS2.s17_iff`).
- The identity half of (S9) is exact.

**Sufficient conditions**, named as such: a margin ζ > 0 in (S17); a positive margin in (S14); limsup δ < 1 in (S7) with the restrictions of SRC:205. Each implies S (the consumer side is proved). None is shown to follow from S. A sufficient condition for S is equivalent to S or strictly stronger; it cannot be a strict weakening of S. For (S7) the direction is explicit: the list H = Ŵ√σ of the source's own proof lies in the class of the supremum and ‖𝒟^{1/2}H‖ ≥ ‖𝒟^{1/2}a₀‖ − √e, so δ(σ) ≥ (√(1 − S/Y) − √e)₊². A bound δ < 1 therefore asks for at least as much as S. What (S17) changes is the form of the unknown: a bounded average J_ℓ of an explicit ratio of empty kernels under the measure γ, instead of the norm of a conditional expectation. The source claims no more than that.

**Adverse uses**, each at its pinned scope (source revision `e62715d625d1e971`):

| # | Location | What it rejects | What it does not reject |
|---|---|---|---|
| A1 | SRC:15–27 | The inference of line 1 of section 5 | S, P's (6), any Wilson statement. Check 0 §7.3 already had this. |
| A2 | SRC:284–313 | The inference of line 2 of section 5, on periodic chains | S on the matched preparation; a gap; any other team's estimate |
| A3 | SRC:70 | Using (S3) by bounding R₋ with E|Q|² | (S3) itself; other uses of the reflected test |
| A4 | SRC:277, 318 | Multiplying a late small probability by a bound on M₀; arguing from an unselected mixture | (S15) and (S4) as stated |

None of A1–A4 authorizes a dispatch or a rejection. There is nothing to enter in `test-registry.md`. The source draws the same line (SRC:345: "It supplies no rejection of S, a Wilson branch, or another team's work").

## 7 · The strongest usable result, with all premises

**I. Finite stage, no continuum import.** On the periodic SU(2) Wilson law with weight P:39, for every β ≥ 0, every even L, every n ≥ 1 and every Q inserted strictly between rows 0 and L−n (for I.2 and I.5: before row L−2n):

1. (S1)–(S2): ZY = ‖A‖₂², ZS = ‖𝒞A‖₂², 0 ≤ 𝒞*𝒞 ≤ I.
2. (S3): Y² ≤ S·R₋.
3. (S5): ‖W‖₁²/Z² ≤ Tr(XU^qXU^q)/Z ≤ Tr(X²U^{2q})/Z, for 2d < L, real coefficients, and kernels whose insertions lie in the first d steps.
4. (S7) for every trace-one positive σ: √(1 − S/Y) ≤ √δ(σ) + √‖ρ_A − σ‖₁; the floor; the selective form for every far-row projection.
5. (S9), identity half; and the strip compression with error 2θ for every test of norm at most 1.
6. (S11)–(S12): Sₙ/Yₙ ≥ ℱ(p, b) for every c > 0, ℓ > 0 and spectral cap g with 0 ≤ g ≤ 1, 0 ≤ kg/c ≤ 1; the same with lower bounds for p and b.
7. (S13)–(S14) for every positive contraction N on the row and every strip Π.
8. (S17) ⇔ p + b ≥ 1 + ζ, and either gives Sₙ/Yₙ ≥ ζ².

**II. Conditional** on: `fixedPeriod` (N/FiniteVolume:37–42), `pointwise` (N/Existence:24–26), `trains` (N/Phases:45–48), `translate` and `reflection` (N/LatticeFields:55–66), the compact character space with a full-support probability measure and continuous readings (N/CorrelationHierarchy:34–38, 124–132), `periodFour` (N/CutoffTrajectory:35), translation invariance of phase readings (D:240–249), and a nonzero reading C > 0 (P:31–35):

1. lim₀ Tr(X²U^{2L−4d})/Z = ∫h² dμ, and (S6): limsup₀ ‖W‖₁/Z ≤ ∫|h| dμ.
2. (S4): limsup* ‖ρ_A − ρ_V‖₁ = 0 at each fixed t, T.
3. (S8) with the limit half of (S9): limsup_t limsup* ‖(1 − Π_{T,η})a₀‖₂² = 0 for every T > 0, η > 0. This also uses the spectral form C(t) = ∫e^{−tE}dν and the edge m_W (P:26–35).
4. The joint restriction of SRC:205.
5. (S15), for each fixed selector, before localization.

**III. Conditional on P** ((5), (9), (24)–(25)) **and the detector:** (S18) and its two uses (zero edge with V and K; one duration).

**IV. Controls, outside the Wilson class:** the three signs; the spin control (S16) with its limits.

Consumer: S of (7), and through (S18) the inequality (5) with (8) or (24)–(25). Direction: lower bounds for Sₙ/Yₙ. Errors: e and θ, which tend to 0 in the order star, then t. Scale: fixed physical T.

What it amounts to. On the selected witness every test of the far row, and everything off the strip, costs nothing in the limit. The whole unpaid loss is then in the dependence of the far-row test on the near row, measured by J_ℓ or by the operators of (S13)–(S14). **The lower bound for 𝓛(Sₙ/Yₙ) that these results give is 0.** They are inputs to an interface, not a gain at a physical scale.

## 8 · Lean 4.36.0 kernel: commands, scope, axioms

**Command and guard.** Every job was started by `check-2552/runlean.sh`, which runs

~~~sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 <file>
~~~

Before each job the script logs the date, the free-memory percentage from `memory_pressure`, a positive control of `pgrep` (it must list `zsh`) and the result of `pgrep -x lean`. It starts the job only with at least 40 percent free and no `lean` process. The six preflight logs of the builds reported below show 68, 68, 68, 68, 65 and 65 percent free and no `lean` process each time. No job had to wait. Jobs ran one at a time.

At the end of the session I built both of my files once more from the sources on disk (the SHA-256 prefixes given below), with preflights at 67 and 63 percent free and no `lean` process. Both exit 0, and the outputs (`lean-CheckS1-confirm.log`, `lean-CheckS2-confirm.log`) are byte-identical to `lean-CheckS1.log` and `lean-CheckS2.log`. This is a rerun and adds no independence; it shows that the logs quoted below belong to the files as they stand.

### 8.1 Rerun of the author's three files (a rerun, not an independent check)

Byte copies of `Joint.lean`, `Bounds.lean`, `Margin.lean` in `check-2552/author-rerun/`. Each exits 0. The outputs are byte-identical to the author's `lean-02.log`, `lean-04.log`, `lean-06.log` (compared with `cmp`):

~~~text
'Joint.separate' does not depend on any axioms
'Joint.erased' does not depend on any axioms
'Joint.jointSquare' does not depend on any axioms
'Bounds.pairSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.paired' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.sumTest' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.price' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.angleSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.flipLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.spinProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.zeroMean' depends on axioms: [propext, Classical.choice, Quot.sound]
'Margin.fromPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Margin.toFraction' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

I read the three sources. They use plain `decide`, `grind`, proof terms and `decide +kernel` at two list base cases. They contain no `sorry` and no `native_decide`. Each theorem states what SRC:360 and 375 say it states.

### 8.2 `check-2552/lean/CheckS1.lean` (mine; 150 lines; SHA-256 `8b909cc2c209f45a…`)

Written from the text of the source. Plain `decide` for four theorems, `decide +kernel` for six. Exit 0. Output verbatim (`lean-CheckS1.log`):

~~~text
'CheckS1.signModel' does not depend on any axioms
'CheckS1.oneSpin_Z' depends on axioms: [propext]
'CheckS1.oneSpin_Y' depends on axioms: [propext]
'CheckS1.oneSpin_S' depends on axioms: [propext]
'CheckS1.oneSpin_closedForm' does not depend on any axioms
'CheckS1.oneSpin_oneRow' depends on axioms: [propext]
'CheckS1.oneSpin_centred' does not depend on any axioms
'CheckS1.twoSpin_Y' depends on axioms: [propext]
'CheckS1.twoSpin_S' depends on axioms: [propext]
'CheckS1.twoSpin_closedForm' does not depend on any axioms
~~~

| Theorem | What it states |
|---|---|
| `signModel` | Under the uniform law on three signs with mark XZ: Σ over (x, z) of the squared conditional sums is 16 (Y-analogue 1); the same over (x, r) is 0; every conditional sum given (x, r), x, z or r is 0. |
| `oneSpin_Z` | One spin, circle of 8 steps, step weights 3 : 1: the sum over all 256 closed paths is 4⁸ + 2⁸. |
| `oneSpin_Y` | With the flip mark on step (0, 1) and rows x = −1, z = 3: Σ M²/W over the four row pairs equals Z, that is, Y = 1. |
| `oneSpin_S` | With rows x = −1, r = 4: 87637·Σ M²/W = 86613·Z, that is, S = 86613/87637. |
| `oneSpin_closedForm` | The closed form (S16) at a′ = 1/8, b = 1/32 gives the same value: (1 − s₁)(1 − b²)(1 + a′b) = 4b(a′ − b) with 1 − s₁ = 1024/87637, denominators cleared. |
| `oneSpin_oneRow` | Each of the rows −1, 3, 4, 0, at each of its two values, predicts 255/257. |
| `oneSpin_centred` | (S − m²)/(1 − m²) = 84/341 for these values. |
| `twoSpin_Y`, `twoSpin_S` | Two spins, 6 steps, weights 7 : 1, all 4096 closed paths, both spins flipped on step (0, 1): Y = 1 and S = (28706689/40650625)². |
| `twoSpin_closedForm` | (S16) at a′ = 9/16, b = 81/256 gives 1 − s₁ = (40650625 − 28706689)/40650625. |

M and W are the sums of the marked and unmarked path weights with the two rows fixed, so Σ M²/W divided by Z is the squared norm of the conditional expectation, taken from its definition.

### 8.3 `check-2552/lean/CheckS2.lean` (mine; 239 lines; SHA-256 `8adcf8aba5e24301…`)

`grind` with explicit product hints, proof terms, one plain `decide`, one `decide +kernel`. Exit 0. Output verbatim (`lean-CheckS2.log`):

~~~text
'CheckS2.sq_nonneg'' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.sq_le_sq'' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.le_of_sq_le_sq'' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.sin_antitone' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.angleFull' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.s11' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.marginFloor' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.s17_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.s17_pospart' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.s18_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.rootTest' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.amgmSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.s5_grid' does not depend on any axioms
'CheckS2.s5_equality' does not depend on any axioms
'CheckS2.flipFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckS2.flipGap' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

| Theorem | What it states (all variables rational) |
|---|---|
| `sq_nonneg'`, `sq_le_sq'`, `le_of_sq_le_sq'`, `sin_antitone` | Order lemmas: squares are nonnegative; squaring is monotone on nonnegatives, and conversely; on the unit quarter circle the second coordinate decreases when the first increases. |
| `angleFull` | For nonnegative (r, z), (c, d), (pc, ps), (bc, bs) on the unit circle with pc ≤ rc + zd and bc ≤ c: pc·bc − ps·bs ≤ r. This is the angle step of (S11) with r = √s, c = √B, pc = √p, bc = √b. |
| `s11` | Under the same hypotheses and pc·bc − ps·bs ≥ 0: (pc·bc − ps·bs)² ≤ r². |
| `marginFloor` | If 1 + ζ ≤ pc² + bc² and ζ ≥ 0, then ζ ≤ pc·bc − ps·bs. |
| `s17_iff` | With J > 0, m_{g²} > 0, m_g² = p·m_{g²} and b′·m_{g²}·J = ℓ(m_w² − J·m_{w²}): (S17) holds if and only if 1 + ζ ≤ p + b′. |
| `s17_pospart` | If b′ < 0, p ≤ 1 and ζ > 0, then neither 1 + ζ ≤ p nor 1 + ζ ≤ p + b′. |
| `s18_third` | If lhs ≤ (1 − x)·br, br ≥ 0 and y ≤ x, then lhs ≤ (1 − y)·br. |
| `rootTest` | For a positive root x of v²x² − (1 − x)(k + vxw), with v, w, s > 0 and k ≥ 0: the polynomial is positive at s if and only if x < s. |
| `amgmSum` | For a finite list of triples (x, y, a) with a ≥ 0: Σ 2xy·a ≤ Σ (x² + y²)·a. |
| `s5_grid` | (S5) for U = diag(u₁, u₂) with u₁, u₂ in {1, 2, 3, 5}, X symmetric with entries in {−3, …, 3}, L = 4, d = 1: all 5488 integer instances satisfy both inequalities. The squared trace norm of a real symmetric 2×2 matrix is tr² if det ≥ 0 and tr² − 4·det otherwise. |
| `s5_equality` | U = 1, X = 1 (2×2) gives equality in the first inequality of (S5). |
| `flipFactor`, `flipGap` | The numerator of 1 − s₁ factors as (p₊ − q₊)(p₊ + q₊)(p₋q₊ − q₋p₊), and 2(p₋q₊ − q₋p₊) = (p₋ − q₋) − (p₊ − q₊) when p± + q± = 1. |

**A failed first build**, kept as `lean-CheckS2-failed1.log`. In `s17_iff` two calls of `grind` failed (lines 127 and 131 of that version): `grind` did not multiply the hypothesis m_g² = p·m_{g²} by J. The axiom line for `s17_iff` in that failed build contains `sorryAx` and is unusable. The fix rewrites m_g² first and states the cleared form of the hypothesis on b′ as a separate step. I also renamed one unused hypothesis that the linter reported. The statement of `s17_iff` was not changed.

### 8.4 Scope

- **Axioms.** `propext`, `Classical.choice` and `Quot.sound` are the three standard axioms of Lean. No final output contains `sorryAx`, and none contains `Lean.ofReduceBool`, which `native_decide` would add. Neither of my files contains `sorry` or `native_decide` outside a comment that says so.
- **What the kernel checked.** The exact finite content: the sign model; Y, S and the one-row predictions of two small spin chains from the definitions; the closed form (S16) at those parameters and its numerator in general; the angle step, the margin and the squared bound of (S11) as polynomial inequalities over the rationals; the equivalence (S17); the algebra of (S18) and of the one-duration test; the eigenvalue step of (S5) for finite lists; 5488 instances of (S5).
- **What it did not check.** The statements about square roots are proved for rational values of the roots. The proofs use only the axioms of an ordered field, so the same steps hold for real numbers, but that sentence is my reading and not a kernel statement. The kernel did not check (S1)–(S5) as statements about operators on the row space, any limit, the train statements, the Wilson integration, the asymptotics of (S16), or anything in N. The grid `s5_grid` is a set of examples, not a proof of (S5).

## 9 · Numerical and exact guides (none is a proof step)

All runs used `nice`, one BLAS thread (`OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`), `/usr/local/bin/python3 -I`, and matrices no larger than 1024 × 1024. Scripts and logs are in `check-2552/num/`. Each script fixes its failure criterion in its header and prints whether it was met.

| Guide | What it does | Result |
|---|---|---|
| G1 `g1_compress.py` | Enumerates all paths of small periodic chains (2–4 states, 2L = 8 to 16, real and complex marks, up to 3 components) and compares Z, Y, S, R₋, the two pair densities, both predictors, Y = E[QΘQ], S ≤ Y and Y² ≤ S·R₋ with the kernel formulas (S1)–(S3). | 8 cases. Worst residual 7.99·10⁻¹³. No inequality violated. Criterion not met. |
| G2 `g2_bounds.py` | 400 random chains (3–6 states, slow and fast mixing, random complex marks). Tests (S5) (both inequalities), Powers–Størmer, (S7) with H = Ŵ√σ, the floor, the selective form, the identity (S9), (S11) in three sub-checks, (S12), (S13), (S14), the strip compression. | No violation after 80-digit recomputation of flagged cases. Sₙ/Yₙ between 0.7626 and 1.0000 (median 0.9998), so this guide does not reach the lossy regime. Final criterion not met. |
| G3 `g3_phases.py` | A chain with three blocks of top eigenvalue 1 (a mixture of three phases), L up to 256. Tests (S5) → (S6) → (S4) and (S15). | ‖W‖₁/Z → 0.37272507 = L¹ norm of h (difference 1.3·10⁻¹⁴); the (S5) bound → 0.38475862 = L² norm. Far-row difference: 0.000000 selected, 0.027323 nearly selected, 0.564000 unselected, each equal to its predicted limit. (S15): positive part below 10⁻¹⁶. Criterion not met. |
| G4 `g4_spin.py` | Spin control. A: exact fractions by path enumeration against (S16), m and the centred ratio (six parameter sets, up to three spins). B: 60-digit limits for T = 0.25, 1, 4 and P = 20 to 10⁵. C: exact factorization for a product of two chains. | A: all match. B: P(1 − s₁) → 4T (at T = 1: 3.636, 3.922, 3.992, 3.9992, 3.99992); centred retention → 0 (1.8·10⁻¹⁷⁴ at T = 1, P = 100); J₁ → 1. C: exact match. Criterion not met. |
| G5 `g5_lossy.py` | Perturbed spin chains (2 to 32 states) with a permutation mark, built so that the transfer is symmetric, entrywise positive and positive semidefinite. Block 1: 160 cases, broad. Block 2: 80 cases, slow chains with 3–5 spins. Tests (S2), (S3), (S7), the floor, (S11), (S12), (S13), (S14) and the equivalence (S17). | Sₙ/Yₙ from 0.024 to 1.000 (block 1) and from 0.031 to 0.776 (block 2); 23 cases below 0.3. No violation after 60-digit recomputation of flagged cases. Final criterion not met in either block. |

**Events in my own runs**, all kept on disk:

1. G1, first run: the script stopped on an assertion of mine. One entry of my case list put the mark outside the range that leaves blank steps before row L−2n. Log `g1_compress-failed1.log`. I corrected the list. This was an error of mine and says nothing about the source.
2. G2, first two runs: **the preset failure criterion was met.** The sub-check b ≤ ‖𝒞v‖² of (S11) exceeded the tolerance 10⁻⁹, by up to 2.44·10⁻³ in double precision (logs `g2_bounds-flag1.log`, `g2_bounds-flag2.log`). All three flagged evaluations are in one chain, with m_{g²} between 4·10⁻¹² and 2.5·10⁻¹⁰, where the factor ℓ/m_{g²} amplifies the rounding of m_w²/J_ℓ − m_{w²} by up to 4·10¹². Recomputed with 80 digits, b − ‖𝒞v‖² is −6.9·10⁻¹², −6.3·10⁻⁸ and −3.3·10⁻⁸, and ℱ − Sₙ/Yₙ is −1.1·10⁻³. So the inequality holds in all three. A separate scan (`g2_debug.py`, `g2_debug.log`) printed six more double-precision excesses between 1.1·10⁻⁹ and 4.6·10⁻⁸; `g2_debug_hp.py` recomputes them at 80 digits and all six are negative (from −3.0·10⁻¹¹ to −2.7·10⁻²³).
3. G5, first run: **the preset failure criterion was met**, with an excess of 2.0·10⁻⁸ in the same sub-check (log `g5_lossy-flag1.log`). My script recomputed flagged cases only for matrices of at most 8 states, and this case has 16. After I extended the recomputation to all sizes, with the same random stream, the three flagged evaluations give b − ‖𝒞v‖² = −2.9·10⁻¹⁰, −9.7·10⁻¹¹ and −3.1·10⁻¹¹ at 60 digits (`g5_lossy.log`). In these recomputations the transfer matrix is rebuilt exactly as a product M·Mᵀ (or symmetrized exactly), so the hypotheses hold exactly.

One observation from G5, a guide only: over 12 random choices of (c, ℓ) per case, the scalar bound ℱ of (S11) reached more than 99.9 percent of Sₙ/Yₙ in some cases of every range of Sₙ/Yₙ, including the lossy ones. In these models the test (S11) loses little when c and ℓ suit the chain. This says nothing about the Wilson law.

## 10 · First failure, first outstanding step

**First failure.** None. I found no false statement, no wrong step, no wrong citation and no claim beyond its proof.

**First outstanding step**, with its quantifiers. There must be a number ζ > 0 and, at each finite stage, choices of c > 0, ℓ > 0 and a spectral cap g (0 ≤ g ≤ 1, 0 ≤ kg/c ≤ 1) such that, for all large T, then all large t depending on T, and then on the nested tails of the star limits,

 J_ℓ·(ℓ·m_{w²} + (1 + ζ)·m_{g²} − m_g²) ≤ ℓ·m_w², with m_{g²} > 0. (S17)

Here J_ℓ = ∫ ℓ/(ℓ + c²B₋/B₊) dγ and dγ = |a₀(x, z)|² dx dz. The four moments may be taken in the no-mark state σ with the corrections ±e of SRC:329, and J_ℓ may be replaced by the upper bound (S13). Then Sₙ/Yₙ ≥ ζ² on those tails and S holds with 𝓛(Sₙ/Yₙ) ≥ ζ².

In words: under the predicted square of the diameter predictor, the empty kernel of the longer arc, U^{L+n}(x, z), must not be much larger than c² times the empty kernel of the shorter arc, U^{L−n}(x, z), on a set of row pairs whose γ-probability stays bounded below, for a scale c that matches the n-step transfer on the no-mark state. This wording is the special case of SRC:250, where the four moments tend to 1. In general the price J_ℓ and the four moments are weighed together, as (S17) states.

Alternatives named by the source: a positive lower margin in (S14), or limsup δ < 1 in (S7) with the restrictions of SRC:205. For the gap consumer alone the zero-edge case suffices, with the strip centred at 1 (SRC:270, 337).

Nothing in the return, in this check, or in the cleared packet bounds J_ℓ away from 1 on the Wilson law. The spin control shows that the inputs proved so far cannot do it by themselves.

## 11 · The exact change to the decision under PLAN §3 (P:229–239)

This is the one check of row 2551. The source was written before the return of run K; the rules below are applied with the verdicts of rows 2548 (V) and 2550 (K) as they stand in their check files.

1. **Rule 1, release.** Not engaged. SRC may be used at the scope of section 7. Briefs already cleared stay cleared.
2. **Rule 2, progress.** Record section 7 as proved inputs at their exact scope, with consumer S of (7) and, through (S18), the inequality (5): group I unconditional at every finite stage; group II conditional on the November statements listed there; group III conditional on P; group IV as controls outside the Wilson class. They are inputs to an interface. There is no dynamical gain at a physical scale, no strict weakening, no change of gap status and no endpoint moved. (S1)–(S2) and (S17) are reformulations and earn nothing as reductions. (S17) is recorded as the named residual.
3. **Rule 3, count.** Line S, "the survival fraction for displaced far data", has used its one ordinary session of this allocation (one main attack, one narrower attempt, as the brief allows). The session leaves checked usable lemmas, so it does not count towards the ceiling of two attempts without one. The falsifier required by the rule was run inside the session and is checked here. Another S session needs a new decision.
4. **Rule 4, after the check.** The sentence that applies is: "A checked partial bound with a named residual changes the input list, not the target." Input list: add section 7. Target: S, unchanged and OPEN. No job is settled, so none is dropped. No exact-scope counterexample removes a required premise: the two controls are outside the class of S. Of the five triggers for immediate reconsideration, four are plainly not met: no paid direct gap, no checked path around an unpaid estimate, no changed adverse test, no competing dynamical estimate that changes the ranking. The fifth, "a genuinely new top-model crux return", is the lead's to read. In my reading (ARGUED) it is not met either: the return restates the unpaid estimate of S as (S17) and (S14) and names no new route through the crux. Rule 7 below calls for a fresh decision in either case.
5. **Rule 5, kills and repairs.**
   - No K1: S is not refuted on any witness.
   - No K2: I found no wrong proof step.
   - No K3 that meets the rule. The spin control is a fact of K3 type: in the class of periodic chains where it is proved, it rules out paying (S10) from the far-row density, the strip and the one-row predictions alone (SRC:286). But the return never uses that inference. It tests it, rejects it and stops at an unpaid price. Its own method is not ruled out: (S17) could still be paid by a property of the Wilson preparation that the control lacks.
   - Rule 5 asks for three things. Two are present: a proved surviving estimate (section 7), and a precise proof obligation that would restore the consumer, namely (S17). The first is absent: there is no checked K2 or K3 with one identified defective implication in the assignment or in the return. The V check took the same position on its own control (V check §11, rule 5).
   - What (S17) asks for is the unpaid estimate of line S in another form. It is not the repair of a defect. A session aimed at (S17) would be a second ordinary attempt on line S under rule 3, which needs a new decision. It would not be R.
   - K4 accounting is the lead's.
   - "A simple open result warrants no repair." **R is not earned by this return.**
   - As far as the three checks bear on it: Check 0 §14 found R "not earned now" for P; the V check (§11, rule 5) and the K check (§18, item 5) found no K2 or K3. With this verdict no run of the packet has produced a K2, or a K3 with an identified defective implication, as rule 5 requires, "including such a last failure at exhaustion". So on these four checks R is not earned anywhere in the packet. The award itself is the lead's act.
6. **Rule 6, adverse use.** A1–A4 of section 6 may be cited at their pinned scope. None supports a rejection, so nothing is entered in `test-registry.md`. Section 13 of this file is quarantined until it has its own check.
7. **Rule 7, exhaustion.** **Reached.** V, K and S have their verdicts and no repair is earned, so the rule calls for a fresh decision by the lead. (7) is not established on any tuple: V, K and S are each OPEN. So nothing is recorded under (8), and the rule asks to "name the exact unpaid input and what was actually bought":

   | Line | Unpaid input | Bought (checked) |
   |---|---|---|
   | V | (V23): a positive relative displacement of the prepared signal under bounded-budget spatial contrasts on the ordered tails, or enough norm loss in (V19) (CITED: V check §8 and its RESULT line) | V check §7 |
   | K | Sublinear cost in T of the slow projection in (K18), with the intermediate band on exceptional links, on the same nested subsequences as V and S; or a finite bound at one duration that passes (24) (CITED: K check §17) | K check §16 |
   | S | A margin ζ > 0 in (S17) on the nested tails; or a positive margin in (S14) or in the restricted (S7) (section 10 above) | Section 7 above |

   I did not re-verify the V and K entries; they are quoted at the scope their checks state. The three inputs would have to hold on one common tuple, and bounds obtained on different phases or train approximations do not assemble (rule 4). The rule adds: "No automatic second round of equivalent experiments, unused-slot filler or return to bare-coupling increments." The one-duration option (24)–(25) is not met either: no triple (s*, v*, k*) has been supplied by any of the three runs.

Three remarks for that decision, each ARGUED and none a verdict on a gate:

- (S17) is sufficient only. A later negative result on (S17) would be a K3 on this route and never a K1 on S.
- For the gap consumer the zero-edge case of S suffices (SRC:270, 337). A brief could ask for that case alone.
- (S17) concerns a ratio of empty transfer kernels of two lengths, weighted by the predicted square. It is one-sided and is not a statement of uniform mixing. But a proof of it through uniform mixing or independence of the boundary law would use a mechanism that G2 of the S brief sets aside. Whether a brief aimed at (S17) passes G1′ and G2 is the lead's decision.

P (22) and (24)–(25) are not met by anything proved so far. No band endpoint moves. No mass gap is proved.

## 12 · Claim register

"Cond. N" means conditional on the November statements listed in section 7, group II. The last column points to the section of this file with the check.

| # | SRC lines | Claim | Label in SRC | Verdict | Check |
|---|---|---|---|---|---|
| 1 | 9 | S remains OPEN; the only certified tail bound is zero | answer | HOLD as a statement of status; **S itself OPEN** | 0, 10 |
| 2 | 11 | Audit of the goal and of what a result would serve | ARGUED | HOLD | 3.1 |
| 3 | 13, 32 | Setup, imports, citations | CITED | HOLD | 3.1 |
| 4 | 17–19 | Three-sign falsifier: the inference fails | PROVED | HOLD, outside the Wilson class | 3.2, 8.2 |
| 5 | 21–27 | Kernel output for `Joint.lean` | CHECKED (author) | HOLD; rerun identical | 8.1 |
| 6 | 34–40 | Y as a reflected sum; S ≤ Y; bounded insertions at finite cutoff | PROVED | HOLD | 3.3 |
| 7 | 42 | Order of the star; Y →* C(t+2T), S₀ = Y₀ →* C(t) | PROVED under imports | HOLD, cond. N and D (cleared in Check 0 §2.3) | 3.3 |
| 8 | 46–50 | U real, symmetric, positive kernel, nonnegative operator, compact; Z = Tr U^{2L} | PROVED | HOLD | 3.4 |
| 9 | 52–62 | (S1), (S2): compression and contraction | PROVED | HOLD | 3.5, G1, 8.2 |
| 10 | 64–70 | (S3): Y² ≤ S·R₋; R₋ is not Y and has no useful bound | PROVED | HOLD | 3.6 |
| 11 | 75–84 | (S4): limsup* ‖ρ_A − ρ_V‖₁ = 0, uniform over far-row contractions | PROVED under imports | HOLD, cond. N | 3.9, G3 |
| 12 | 88–107 | (S5), two proofs | PROVED | HOLD | 3.7, 8.3, G2 |
| 13 | 111–123 | lim₀ Tr(X²U^{2L−4d})/Z = ∫h² dμ; same character for both pairs | PROVED under imports | HOLD, cond. N | 3.8 |
| 14 | 127–133 | (S6): the L¹ bound | PROVED under imports | HOLD, cond. N | 3.9, G3 |
| 15 | 135–141 | (S6) applied; no fourth-moment condition; no uniformity in t | PROVED under imports | HOLD, cond. N | 3.9 |
| 16 | 146–163 | (S7), with the square-root inequality | PROVED | HOLD | 3.10, G2, G5 |
| 17 | 165–170 | Floor at a fixed cutoff | PROVED | HOLD (finite stage only, as stated) | 3.10 |
| 18 | 172–176 | Selective use of (S4) | PROVED | HOLD | 3.10 |
| 19 | 178, 183 | Where the main attack stalls; aim of the narrower attempt | ARGUED | HOLD as description | 3.10 |
| 20 | 187–203 | (S8) and (S9) | PROVED under imports | HOLD; identity unconditional, limits cond. N | 3.11, G2 |
| 21 | 205 | Joint restriction of the supremum; compression to the strip | PROVED | HOLD (limit part cond. N) | 3.11 |
| 22 | 209–240 | (S10), (S11) | PROVED | HOLD | 3.12, 8.3, G2, G5 |
| 23 | 242–248 | (S12): use without a quotient limit; margin gives ζ² | PROVED | HOLD | 3.12, 8.3 |
| 24 | 250 | Special case u/c → 1 | PROVED, with added hypotheses | HOLD as a conditional example | 3.12 |
| 25 | 255–270 | (S13), (S14) | PROVED | HOLD | 3.13, G2, G5 |
| 26 | 272–277 | (S15), per fixed selector | PROVED | HOLD, cond. N | 3.13, G3 |
| 27 | 279 | The unresolved part; no strict weakening; the only number is zero | ARGUED | HOLD as an account of what is missing | 3.13, 10 |
| 28 | 286–309 | Spin control: (S16), limits, centring | PROVED, outside Wilson | HOLD, outside the Wilson class | 3.14, 8.2, G4 |
| 29 | 311 | Independent path check; the bad set; J_ℓ → 1 | PROVED | HOLD | 3.14, G4 |
| 30 | 313 | Tensoring with the wave mark; scope of the control | PROVED / scope | HOLD | 3.14, G4 part C |
| 31 | 317–319 | Wave, phase, slab | CITED / PROVED under imports / ARGUED | HOLD at the stated scope | 3.15, G3 |
| 32 | 324–329 | (S17) is the test p + b ≥ 1 + ζ; corrected form; not proved | PROVED (the equivalence) | HOLD for the equivalence; **(S17) itself OPEN** | 3.16, 8.3, G5 |
| 33 | 331–337 | (S18) and the zero-edge use | PROVED conditional on P | HOLD, conditional on P (5), (9) | 3.16, 8.3 |
| 34 | 339–343 | One-duration use; no triple supplied | PROVED conditional on P | HOLD, conditional on P (24)–(25) and the detector | 3.16, 8.3 |
| 35 | 345 | Decision paragraph | ARGUED | HOLD; completed in section 11 | 11 |
| 36 | 350–408 | Kernel and work record, including two failed builds | CHECKED (author) | HOLD; files and logs agree with the text | 3.17, 8.1 |
| 37 | 410 | RESULT line | — | HOLD | 3.17 |

No row is FAIL. The two OPEN entries are the target S and the sufficient bound (S17).

## 13 · My own arguments — UNCHECKED, quarantined

No verdict above rests on any of these. The verdicts rest on the source's own proofs, which I checked line by line; U1–U4 and U6 are alternative derivations of steps the source proves in another way.

- **U1** (3.5). T_x ≤ I at each fixed x, by a conditional expectation under the law of (z, r) given x. PROVED in writing by me; unchecked.
- **U2** (3.7). The first inequality of (S5) from Hölder's inequality for Schatten norms. PROVED in writing by me; unchecked.
- **U3** (3.9). ‖ρ_A − ρ_V‖₁ ≤ 2‖W₁ − cW₂‖₁/y, the normalization step of (S4) written out. PROVED in writing by me; unchecked.
- **U4** (3.8). The reading of the empty word is 1 at every character, from `trains` with two empty clusters, continuity and full support. ARGUED; it assumes that the finite-cutoff expectation of the empty word is 1.
- **U5** (sections 5 and 6). δ(σ) ≥ (√(1 − S/Y) − √e)₊². So a bound δ < 1 asks for at least as much as S, and in the spin control both the unrestricted and the strip-restricted supremum of (S7) tend to 1. PROVED in one line from the source's own construction; unchecked.
- **U6** (3.14). The factoring of the numerator of 1 − s₁. Kernel-checked for rationals (`flipFactor`, `flipGap`); the reading as (S16) is mine.
- **U7**. GUESSED: without a restriction that ties the far-row vector to the near row, δ(σ) is close to 1 on slow chains in general, not only in the spin control. I have no proof and used it for nothing.
- **U8**. A guide observation (G5): the bound ℱ of (S11) reached more than 99.9 percent of Sₙ/Yₙ on some lossy near-product chains. Floating point, small models; not a statement about the Wilson law.

## 14 · Process notes

- I worked alone, with no subagent and no ssh. I wrote only `./check.md` and files under `./check-2552/`. I edited no repository and made no commit, push or post.
- Lean: version 4.36.0 through `elan`, one job at a time, each behind the preflight of section 8; no `native_decide`, no `sorry`.
- Numerics: light, as described in section 9. No host name is printed anywhere. A scan of my files for a home folder path, for the host name and for the login name finds none. One of my logs (`g1_compress-failed1.log`) contains a Python traceback with the path of my own script on the external volume; it has no home path and no host name.
- Things that went wrong in my own work, all reported above: one script stopped on a wrong case list of mine (G1); a preset failure criterion was met in G2 and in G5 and was traced to rounding by recomputation at 80 and 60 digits; one theorem of `CheckS2.lean` failed in its first build.
- Two context compactions happened. After the first I read the source again in full, re-read the cited statements of N, P, D and the three earlier checks where I rely on them, and took all numbers from the logs. After the second I read the source in full a third time and checked every source-line citation of this file against it; checked every number of sections 3, 8 and 9 against the logs on disk; and re-read `./BRIEF.txt`, P:74–115, 229–239, 255–274 and 430–455, the cited sections of the V and K checks, the cited ranges of the November files, `GOAL.md`:8–26, r8:36–104 and H:322–366. That pass changed wording in sections 0, 2, 3.13, 3.17, 6, 8, 10, 11 and 14, added the confirmation builds of section 8, and found no error of substance.
- Not done: no replay of the base construction; no check of N, of D's translation invariance, of the detector or of P's (5) beyond reading them as cleared dependencies; no search of LANE for earlier attempts on S outside the packet; no formalization of the operator statements or of the limits.

RESULT: PROVED by the author and CHECKED here line by line, with independent derivations, two kernel files of my own (26 theorems, Lean 4.36.0, no sorry, no native_decide) and five guides: on the finite periodic SU(2) Wilson law the compression (S1)–(S2), the reflected test (S3), the trace-norm inequality (S5), the loss bound (S7) with floor and selective form, the identity in (S9), the scalar test (S11)–(S12), the operator prices (S13)–(S14), the equivalence (S17) ⇔ p + b ≥ 1 + ζ and the consumer algebra (S18); conditional on the November statements and on P's normalization, the far-row comparison (S4), the L¹ bound (S6), the strip (S8)–(S9) and (S15); outside the Wilson class, the three-sign falsifier and the spin control (S16). FAILED: no claim of the return fails; the return and this check fail to prove or refute S, the lower bound they give for the iterated fraction is zero, no strict weakening is claimed or found, and in my own work one script crashed on my case list, one Lean theorem failed in its first build and a preset failure criterion was met in two guides and traced to rounding. First unproved step: a margin ζ > 0 in (S17) on the nested tails, in substance a bound far enough below 1, weighed against the four spectral moments of the test, for the joint empty-arc price J_ℓ on the pairs carrying the predicted square; or a positive margin in (S14) or in the restricted (S7); each is sufficient only. Decision under PLAN §3: the input list gains section 7 and the target S stays OPEN; no K1, no K2 and no K3 that meets rule 5, so no repair R is earned by this return nor, on the four checks, anywhere in the packet; rule 7 (exhaustion) is reached with unpaid inputs (V23), the slow projection of (K18) and (S17), and calls for a fresh decision by the lead with no automatic second round; no endpoint moves; no mass gap proved.
