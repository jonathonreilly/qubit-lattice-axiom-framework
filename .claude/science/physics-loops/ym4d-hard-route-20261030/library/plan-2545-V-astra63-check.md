# Check 1c of the row 2545 plan (FINISH row 2548): the run V return of row 2547

Checker: Claude Fable 5.2, maximum effort, fresh session, not the author.
Source under check: `LANE/library/plan-2545-V-astra63.md` (row 2547, gpt-6.3-astra), 435 lines, SHA-256 `d30c526f…`.
Status of this file: COMPLETE (created with the first write; sections were added as the work went).

Labels: PROVED (complete written proof in this file or at the cited place), CHECKED (by whom and how),
ARGUED, GUESSED, CITED (file and line). A finite example or a floating-point run is a guide, never a proof step.
"Source n" means line n of the source. LANE, PLAN, Check 0 and N are as in the brief; Y is the sibling `lean/YM` of N.

## 0. Log of what was read

- Read in full: BRIEF.txt (text C and footer); LANE/committee-Y/BRIEF-2547.txt (the brief the author received);
  the source; PLAN LANE/library/next-plan-2545-astra63.md; Check 0 LANE/library/next-plan-2545-astra63-check.md
  (its section 15 is absent from my copy and was not used); LANE/ym4d-plan-2545/V-2547/ (Cut.lean, guard.zsh,
  checkpoint.md, all logs).
- Hashes (SHA-256, first 8 hex): source d30c526f; PLAN c8f36d4e (equals the manifest and the author's
  checkpoint); BRIEF-2547 e8908148 (equals the author's checkpoint); Check 0 1c843c25 (equals the author's
  checkpoint); Cut.lean 609a03fb.
- November declarations opened as hypotheses only (nothing in that construction was verified or replayed):
  N/Geometry, N/WilsonLattice, N/LatticeFields, N/CutoffTrajectory, N/PerturbativeMatching, N/MaxwellReference,
  N/PerturbativeMatching/NativeLattice, Y/Gauge/Colors, and the files the source cites for the size of the
  insertions (Y/Work/D01:92-94, Y/Lattice/Scale:92-108, Y/Source/Insertion:73-89, Y/Source/Local:85-108,
  Y/RG/History:65-76,88-99, Y/Labels/Reference:58-64, Y/Extraction/LatticeFamily:20-30).
- Earlier lane notes opened only where the source cites them: plan-2514-R-astra63.md:290-305 and its check
  :128-136 (C15), plan-2524-D-astra63.md:226-250 and :296-304, plan-2533-H-astra63.md:327-340,
  gap-lsivac-max.md:350-357, 392-403 and gap-lsivac-check-astra.md:148-150. Also the gate text
  cmteq-owner-decisions-neon.md:60-74, test-registry.md:15-60 and FINISH rows 2545-2549, for section 11.
- No new argument of an earlier checker is used as an input anywhere below.

## 1. Verdict

**No material claim of the source fails. V stays OPEN: it is neither proved nor refuted, and the source says so.**
What the source proves are finite-stage inequalities on the actual Wilson cut that bound the occupied fraction
Σr_j/ΣS_j from below by contrast quantities of the same prepared signal. None of them is a positive number.
The source claims no strict weakening and no equivalence, and none was found.

| # | Material claim | Source | Verdict | Scope and premises | Where checked |
|---|---|---|---|---|---|
| 1 | Scope, imports, notation, order of limits | 13, 54-63 | HOLD | Citations exist and say what is claimed; November statements are hypotheses | 3.1 |
| 2 | Control: a gapped jump with zero V | 18-35 | HOLD at model scope | One round S³ per row, reversible kernel; **outside the Wilson class**, as stated | 3.2, 5 |
| 3 | Two-wave test | 39-43 | HOLD at model scope | Gaussian modes of PLAN:398-418 and their two-particle continuum | 3.3 |
| 4 | Radiative content of the control | 45 | HOLD at model scope | Free Maxwell; vector algebra CHECKED, free normalization ARGUED (standard, not rederived) | 3.3 |
| 5 | Logical tests for abelian and five-dimensional Coulomb models | 47 | HOLD as stated | Contrapositive of PLAN (8), conditional on the same imports; the location "at V" stays GUESSED | 3.3 |
| 6 | Selection and coverage tests | 49 | HOLD as stated | Elementary; none is a Wilson counterexample, as stated | 3.3 |
| 7 | (V1), (V2) variational formula | 65-74 | HOLD | Every finite stage; no premise beyond PLAN (3), (14) | 3.4 |
| 8 | (V3) few-link conditional price, with (V4)-(V6) | 81-140 | HOLD | Every finite stage, every exterior; PLAN (10)-(11); links of I pairwise not in a common spatial plaquette | 3.5 |
| 9 | (V7) cτ₀ → 0, and the five-link remark | 145-155 | HOLD, conditional | `running` (N/LatticeFields:53-54) and the normalization of N; κ = 11/(3π²) | 3.6 |
| 10 | (V8), (V9) simultaneous contrasts | 157-175 | HOLD | Every finite stage | 3.7 |
| 11 | (V10), (V11) single-link consequence | 177-186 | HOLD | Every finite stage; the limit statement in (V11) needs (V7) | 3.8 |
| 12 | (V12) cap contrast, C_M = 128M²e^{26M²} | 195-225 | HOLD | β ≥ 1 and 2M/√β < π/2; PLAN (10)-(11) | 3.9 |
| 13 | (V13) D_test bound and its fraction form | 227-239 | HOLD | As (V3) and (V12) | 3.10 |
| 14 | (V14) coverage under the prepared weight, with (V15)-(V18) and the passage | 244-301 | HOLD, conditional | Even side (N/CutoffTrajectory:35), `running`, the CITED size bound sup of Q at most a^{-D₀}, S₀ →⋆ C(t) > 0 (PLAN:47; ⋆ is PLAN's star limit) | 3.11 |
| 15 | (V19) list bound and budgets | 306-318 | HOLD | Every finite stage | 3.12 |
| 16 | Reverse recursion, coefficient 1/(4cW) | 320-329 | HOLD | Every finite stage | 3.12 |
| 17 | (V20), (V21) and the reduced denominator | 331-346 | HOLD | Every finite stage; "usually very poor" is accurate | 3.13 |
| 18 | (V22) displacement bound | 348-360 | HOLD | Every finite stage | 3.14 |
| 19 | Consumer and exact threshold | 364-371 | HOLD | Threshold is PLAN (24)-(25), conditional on the imports (Check 0:233-243) | 3.15 |
| 20 | (V23) named as the first missing bound | 373-379 | **OPEN** | (V23) ⇒ V is PROVED by (V22); (V23) itself is unproved; no converse is claimed | 3.15, 6, 8 |
| 21 | Why the coverage argument stops | 381-387 | HOLD | Exact identity; the negative statement is accurate | 3.15 |
| 22 | Simultaneous necessary conditions for escape | 389-395 | HOLD | Every finite stage | 3.15 |
| 23 | Possible exhaustion; "my unconditional lower bound is zero" | 397 | HOLD as a report | ARGUED scenario, not a claim of fact | 3.15 |
| 24 | PLAN §3 disposition | 399 | HOLD | Agrees with section 11 | 11 |
| 25 | Kernel scope and record | 404-433 | HOLD | Rerun reproduces the log; the scope description is accurate | 9 |
| 26 | RESULT line | 435 | HOLD | Accurate summary of the above | — |
| — | **V of PLAN (7) on the matched Wilson witness** | — | **OPEN** | Not proved, not refuted | 8 |

First failure: none. First outstanding step: (V23), section 8. Change to the decision under PLAN §3: section 11.

## 2. Method and limits

- **Line by line.** Every display and every sentence carrying an inference was derived again from PLAN's
  definitions and from the Wilson density. The derivations are written out in section 3. The verdicts rest on these
  re-derivations of the source's own proofs.
- **Different derivations and data paths**, used as tests that could have contradicted the source (none did):
  the concavity behind (V5) from the zeros of a Bessel function instead of moment ratios (12.4); the Casimir from
  explicit 2×2 matrices in the kernel instead of the cross-product identity (9); the price exponent of (V3)
  against exact spectra of one-link and two-link mixtures (10, G1 and G6); the cap constant against spectra in the
  flat limit and on S³ (G2); the masked chessboard inequality by exact enumeration and, separately, by the
  surface expansion (G4, G4b); the list bounds on random finite-dimensional instances and through a resolvent
  form of my own (G3, 12.1); the control by a direct spectral computation (G5).
- **Kernel.** The author's file was rerun (not independent). An independent file of 28 theorems restates the
  exact finite claims (section 9).
- **Not done, by instruction or by limit.** No verification or replay of the November construction; D01 and the
  other cited release statements are hypotheses. The truth of V, K, S on the Wilson phase is not decided. The
  analysis (measure theory, form closures, limits) is checked by hand only; none of it is kernel-checked.
  Every numerical run is a guide.
- **New arguments of mine** are collected in section 12, marked unchecked, and are not used for any verdict.

## 3. Line-by-line check

Notation. c = ρa. 𝓔(g) = Σ_i **E**|∇_i g|² in the metric D_i⁻¹, the closed form of A = ∇*_p D⁻¹ ∇ (PLAN (3), PLAN:308).
𝓢 = Σ_{j<n} S_j, 𝓡 = Σ_{j<n} r_j, f = (f_j) in the direct sum over rows. P_i = **E**[ · | the other links of the row, R].
"Finite stage" means one torus, one mesh, one Q. A unit quaternion link x and a unit staple s give
Re tr(x s)/2 = x·s̄, a linear function of x ∈ S³ ⊂ ℝ⁴ with a unit coefficient; this holds for the inverse
orientation too, because Re tr U⁻¹ = Re tr U in SU(2). Each row link lies in four spatial and two temporal plaquettes.

### 3.1 Scope, imports, notation (source 13, 54-63). HOLD — CHECKED (this checker, by reading the cited lines)

- PLAN:26-35 is the detector m_W/2 ≤ m_phys ≤ m_W with its premises; PLAN:39-72 are definitions (1)-(4); PLAN:84-115
  are (6), (7), (8) and the one-duration option. Check 0:10-29 is its verdict table (P HOLD at the scope quoted in
  the brief, V cleared as written), :212-243 is HOLD for (8) and (24)-(25) conditional on N, :463-469 is the
  dispatch verdict for V, which records that a gap is not known to imply V.
- The source's A, D_i, f_j, S_j, Y_j, r_j, c (source 56-63) are PLAN's. The order ⋆ (mesh at fixed period, refined
  period, train separation, localization, spatial difference limit; then t → ∞; then T → ∞) is PLAN:47 and PLAN:92.
- S₀ →⋆ C(t) > 0, Y_n →⋆ C(t+2T), S_j nonincreasing and S_n ≤ Y_n are PLAN:47, PLAN (9), PLAN:102 (HOLD in Check 0,
  conditional on N where limits are involved).
- The caution cited at source 15 (gap-lsivac-max.md:350-357, 392-403 with its check :148-150) concerns two wells
  "that one kinetic step can jump" for a different criterion and grid values; the source's description of it as a
  guide about a different form is accurate, and no grid value is used.

### 3.2 Control "a gapped jump with zero V" (source 18-35). HOLD at model scope — CHECKED (this checker)

Model: π = cosh²(bu) dx / Z on one round S³, u = x⁰, b = log(1/a), l = tanh(bu), h = l/√d, z = e^{-ma}.

1. d = ∫ l² dπ = (Z-1)/Z = 1 - 1/Z because cosh² - sinh² = 1. By u → -u: ∫ h dπ = ∫ h³ dπ = 0, and ∫ h² dπ = 1.
2. Z ≥ Haar{u > u₀}·cosh²(bu₀) ≥ c(u₀) a^{-2u₀}/4, so 1/Z = O(a^{2u₀}) = o(a) for u₀ > 1/2. Then
   z = 1 - ma + O(a²) < d = 1 - o(a) eventually. (Guide G5: z/d = 1.19 at a = 0.1 and below 1 from a = 0.01 on;
   "eventually" is needed, and the source says "eventually".)
3. k(x,y) = 1 + z h(x) h(y) ≥ 1 - z tanh²(b)/d > 0 once z < d. It is symmetric, ∫ k(x,y) π(dy) = 1, and in
   L²(π) it has eigenvalues 1 (constants), z (h) and 0. The k-step kernel is 1 + z^k h h; the trace over the
   circle is 1 + z^{2L}.
4. One-site conditional given both neighbours: proportional to Π_{i=1,2} (cosh(bu) + c_i sinh(bu)) with
   c_i = z l(neighbour)/d, so |c_i| ≤ z tanh(b)/d < 1. Since cosh(bu) + c sinh(bu) = √(1-c²) cosh(bu + artanh c),
   each log is convex in u with slope in (-b, b). On S³, Hess u = -u·I, so
   Hess(φ∘u) = φ''∇u⊗∇u - φ' u I ≽ -b I for each factor. Thus ∇² log q ≽ -2b, and
   D = (1+2b) I + ∇² log p ≽ I + M ≽ I by the identity of PLAN (10) (which is general). One link per row: K ≡ 0.
5. Predictor. Given x at -j and y at L, the mark (k steps from x, l' steps from y on the same arc) has density
   (1 + z^k h_x h_m)(1 + z^{l'} h_m h_y)/(1 + z^{k+l'} h_x h_y) relative to π. Integrating h_m with the moments
   0, 1, 0 gives (z^k h_x + z^{l'} h_y)/(1 + z^{k+l'} h_x h_y), the source's formula (kernel: `bridge`).
6. a(k+l') ≥ P/2 on both cuts, so the denominator is at least 1 - e^{-mP/2}/d > 0 for small a, and
   ∂f/∂h_x = (z^k - z^{k+2l'} h_y²)/(denominator)² is bounded.
7. r_j = ⟨f, A(A+c)⁻¹ f⟩ ≤ c⁻¹ 𝓔(f) ≤ c⁻¹ **E**|∇_x f|² because D ≽ I. The law of x is π, and
   |∇h|² ≤ b² sech⁴(bu)/d, so **E**|∇h|² ≤ (b²/d) Z⁻¹ ∫ sech²(bu) dx ≤ b²/(dZ). Hence
   r_j ≤ C(P,m) b²/(ρ a d Z) = O(log²(1/a) a^{2u₀-1}) → 0, uniformly in j. This is the source's display.
8. **E**_π(1 - l²) = 1/Z → 0, so h tends to a fair sign. After the mesh limit and P → ∞: f_j → z^k h(x),
   S_j and Y_j → e^{-m(t+2s)}. So C(t) = e^{-mt} (edge m > 0), S_n/Y_n → 1, K ≡ 0, and Σr_j/ΣS_j → 0 at fixed t, T.

So V fails in a model with a gap, with S and K. The inference "kinetic gap + smoothness + compactness + diagonal
allowance + shielding ⇒ V" is refuted **in this model class** (one compact coordinate per row, a reversible chain in
time). The model is no gauge theory and has no Wilson kinetic kernel; the source says so (35), and says the control
has no adverse force against Wilson (15). It also has none against a gap (compare Check 0:469).

Why the control does not contradict the source's own positive bound (V10): there the conclusion needs the one-link
price to be o(1/c). In the control the analogue of cτ₀ diverges (guide G5: ρa/Rayleigh(h) = 1.4, 7.3, 51, 4.0e2,
3.0e4, 2.4e6, 1.8e10 for a = 1e-1 … 1e-12), because the valley of cosh²(bu) is a^{-2} deep, while the Wilson
one-link barrier is at most e^{2β} = a^{-2κ+o(1)} with 2κ < 1. That is exactly what (V7) adds (source 76).

### 3.3 Two-wave test, radiation, logical and selection tests (source 39-49). HOLD at the stated scope

- **Two-wave test (39-43). CHECKED.** In PLAN's Gaussian control the modes are independent given the cut and D is
  diagonal, so A is a sum of operators on separate factors and a product of two centred conditional linear
  coordinates is an eigenfunction with eigenvalue λ₁ + λ₂. With λ_i/a → 2E_i/3 (PLAN:418) the multiplier tends to
  2E/(2E+3ρ) at E = E₁+E₂ (kernel: `wave_sum`). By independence the predictor of the product is the product of the
  predictors, and the far coefficient vanishes as P → ∞, so the weight is e^{-tE} ∫₀ᵀ e^{-2sE} ds dν(E). The tilt
  argument is the one of PLAN (8) (Check 0:224): the multiplier is increasing in E, the tilted mass above ε vanishes
  as t → ∞ when ν(0, ε/2] > 0, so the normalized average is at most the multiplier at ε plus o(1). A massive part of
  any fixed size and a positive rescaling of the soft part change nothing.
- **Radiation (45). Algebra CHECKED, normalization ARGUED.** For two waves with common polarization e ⟂ n₁, n₂:
  e×(n₂×e) + e×(n₁×e) = (n₁+n₂)(e·e) - e (e·(n₁+n₂)) = n₁+n₂, and
  (|p₁|n₁ + |p₂|n₂)×(n₁+n₂) = (|p₁| - |p₂|) n₁×n₂ ≠ 0 for unequal magnitudes and non-parallel directions
  (kernel: `two_wave`). With field strengths of order √|p_i| and a curl of at most the total energy, the squared
  amplitude is integrable against e^{-t(|p₁|+|p₂|)} d³p₁ d³p₂ and positive on open sets reaching E → 0. I did not
  rederive the free normalization; it is standard and only its order matters. So the Gaussian radiation model has
  weight at arbitrarily small E in this channel and loses V by the two-wave test, "as required": a positive V there
  would have contradicted the inference V ∧ K ∧ S ⇒ gap.
- **Logical tests (47). CHECKED.** Zero edge gives C(t+2T)/C(t) → 1; B = (Σr_j/ΣS_j)·F ≥ (Σr_j/ΣS_j) S_n/S₀
  because S_j is nonincreasing; then PLAN (8) bounds K/T from below. So a model with zero edge, S, K and the same
  budget cannot have V. This is the contrapositive of PLAN (8) and is conditional on the analogous hypotheses for
  those models, none of which is proved; the source says so and labels the location "at V" as GUESSED.
- **Selection and coverage tests (49). CHECKED as elementary statements.** A locally constant label has zero
  spatial gradient; a direct sum with a tiny gapless part is governed by that part at late t (two-wave split);
  T⊗I commutes with I⊗O; a slab subspace orthogonal to all field words violates cyclicity, and inside the cyclic
  space PLAN:26-35 applies. The source states that none is a matched Wilson counterexample. Agreed.

### 3.4 (V1), (V2) (source 65-74). HOLD — PROVED (source), CHECKED (this checker)

Let Φ(g) = ‖f-g‖² + c⁻¹𝓔(g) on the form domain. g₀ = c(A+c)⁻¹f lies in the domain of A and A g₀ = c(f-g₀), so
for every δ in the form domain ⟨g₀-f, δ⟩ + c⁻¹𝓔(g₀, δ) = 0 and Φ(g₀+δ) = Φ(g₀) + ‖δ‖² + c⁻¹𝓔(δ). Spectrally
f-g₀ = A(A+c)⁻¹f, so Φ(g₀) = ⟨f, [A² + cA](A+c)⁻² f⟩ = ⟨f, A(A+c)⁻¹ f⟩ = r_j. This is (V1) (kernel: `v1_scalar`).

For (V2): ‖f-g‖² ≥ 2⟨f-g, b⟩ - ‖b‖², and pointwise c⁻¹|∇g|²_{D⁻¹} + c|V|²_D ≥ 2⟨∇g, V⟩, whose expectation is
2⟨g, ∇*_p V⟩ = 2⟨g, b⟩. Adding, Φ(g) ≥ 2⟨f, b⟩ - ‖b‖² - c **E**|V|²_D for every g. At PLAN's field V = v = D⁻¹∇u
one has b = h and the right side is 2r_j - (‖h‖² + c**E** vᵀDv) = r_j by PLAN (14): equality. Both proofs are
Hilbert-space statements and hold verbatim on the direct sum over rows. Only f enters, never Q itself.

### 3.5 (V3) with (V4)-(V6) (source 81-140). HOLD — PROVED (source), CHECKED (this checker)

(a) *H_i is C_I-measurable.* The four spatial staples at i ∈ I consist of row links in a common spatial plaquette
with i, hence not in I.

(b) *Mixture (V4).* With everything except x_I frozen, the Wilson weight is Π_{i∈I} exp(t_i·x_i) times a factor
w₀ free of x_I: a spatial plaquette contains at most one link of I, a temporal one contains exactly one link of this
row. Here t_i = w_i + η_i with |w_i| = βH_i (spatial staples) and |η_i| ≤ 2β (two temporal staples). Writing Z for
all variables other than x_I and C_I, the density of (x_I, Z) given C_I is Π_i e^{t_i·x_i - F(t_i)} · [Π_i e^{F(t_i)} w₀]/N.
The bracket over N is the marginal density of Z given C_I. So p_I = ∫ μ_t dα(t), with α the law of t(Z) given C_I,
"including the tilt normalizations". No independence of the η_i is used or needed.

(c) *I ≼ D_i ≼ D_max.* PLAN (11) gives D_i ≽ I + M_ii ≽ I. For the upper bound, PLAN (10):
(∇² log p)_ii = **E**[(∇² log q)_ii | x,R] + M_ii, with (∇² log q)_ii = -β Σ_{p∋i}(x_i·s_p) I ≼ 6β I, and for a
unit tangent e, eᵀM_ii e = Var(e·η_i | x,R) ≤ **E**[(e·η_i)² | x,R] ≤ 4β². So D_i ≼ (1 + 12β + 4β²) I
(kernel: `dmax`). Second derivatives in x_i do not see the normalization of p_I at fixed C_I.

(d) *One well, C₁ = π².* For a tilt of length d ≥ 0: θ and ω ∈ S² are independent, ω uniform, θ has density
ρ ∝ sin²θ e^{d cos θ}. (log ρ)' has the sign of d c² + 2c - d at c = cos θ; this is negative for c < 0 and
increasing in c on c ≥ 0, so ρ is unimodal with mode θ*. For a radial g and θ > θ*:
(g(θ)-g(θ*))² ≤ π ∫_{θ*}^θ g'², and ρ(θ) ≤ ρ(s) for θ* ≤ s ≤ θ, so
∫_{θ*}^π ρ (g-g(θ*))² ≤ π·π ∫_{θ*}^π ρ g'²; the same below θ*. So Var ≤ π² ∫ ρ g'². For the angle: two
independent uniform points of S² and the short geodesic between them; the point at parameter s is uniform by
rotation invariance and the speed is at most π, so Var_ω(h) = ½**E**(h(ω)-h(ω'))² ≤ (π²/2) **E**|∇_{S²}h|², and
|∇_{S²}h|² ≤ sin⁻²θ |∇_ω h|², which is the angular part of |∇g|² on S³. Variance decomposition and Jensen for
the derivative of the angular mean give Var_{μ_t}(g) ≤ π² μ_t|∇g|². Products keep the constant (tensorization).
(Guide G1c: the true gap of one tilt is ≥ 3 for all d tried, far above 1/π².)

(e) *Defect 0 ≤ J ≤ βΦ_I.* J ≥ 0 by convexity of F. |∇F(v)| = |μ_v(x)| ≤ 1, so for one link
(1-u)F(t)+uF(s)-F(v) ≤ (1-u)|t-v| + u|s-v| = 2u(1-u)|t-s| ≤ 2β, using |t-s| = |η-η'| ≤ 4β (kernel: `chord_bound`).
Second bound: F(v) = Ψ(|v|²) with Ψ concave and increasing (below), so (1-u)F(t)+uF(s) ≤ Ψ((1-u)|t|²+u|s|²).
With t = w+η, s = w+η', v = w+η̄: (1-u)|t|²+u|s|² = 2w·v - W² + (1-u)|η|²+u|η'|² ≤ 2Wm - W² + 4β² =: y
(kernel: `expand_about_w`), y ≥ 0, and √y ≤ W + (y-W²)/(2W) = m + 2β²/W (kernel: `tangent_bound`). Since F is
1-Lipschitz and increasing in the length, the contribution is at most 2β²/W = 2β/H_i. Together: β min(2, 2/H_i).

*Concavity of Ψ.* Z(b) = ∫ e^{√b e·x} dx = Σ q_l b^l, q_l = m_{2l}/(2l)!, m_n = ∫ (e·x)ⁿ dx. On S³ the coordinate
u = e·x has Δu = -3u and |∇u|² = 1-u², so 0 = ∫Δ(uⁿ) = n(n-1)m_{n-2} - n(n+2)m_n, m_{2l+2}/m_{2l} = (2l+1)/(2l+4),
and (l+1)q_{l+1}/q_l = 1/(4(l+2)) (kernel: `ratio_general`, and `moments` for l < 24, where it also reproduces
m_{2l} = Catalan_l/4^l). Z'/Z is the mean of the decreasing numbers a_l = 1/(4(l+2)) under weights ∝ q_l b^l,
and its derivative in log b is Cov(a_l, l) = ½**E**[(a_l-a_{l'})(l-l')] ≤ 0. So Ψ = log Z is concave and increasing.
An independent derivation is in 12.4; guide G1a,b agrees (largest J/(β min(2,2/H)) found: 0.9996, never above 1).

(f) *(V5).* μ_v = e^{J} μ_t^{1-u} μ_s^{u} is an identity of densities, and the weighted geometric mean is at most
the arithmetic mean.

(g) *(V6) and (V3).* d/du μ_v(g) = Cov_{μ_v}(g, (s-t)·x); Var_{μ_v}((s-t)·x) ≤ |s-t|² by independence of the
factors and |x_i| = 1; Var_{μ_v}(g) ≤ C₁ μ_v(Σ|∇_i g|²) ≤ C₁ e^{J}((1-u)E_t + uE_s) by (d) and (f). So
|G(t)-G(s)|² ≤ C₁|s-t|² ∫₀¹ e^{J}((1-u)E_t+uE_s) du: the factor e^{J} enters once. With
Var_{p_I}(g) = ∫Var_{μ_t}(g) dα + ½∬|G(t)-G(s)|² dα dα and the symmetry J(u;t,s) = J(1-u;s,t) this is (V6).
Then |s-t|² ≤ 16kβ², ∫₀¹(1-u) du = ½, e^{J} ≤ e^{βΦ_I} and ∫E_t dα = **E**[Σ|∇_i g|² | C_I] ≤ D_max **E**[Σ|∇_i g|²_{D_i⁻¹} | C_I]
give (V3) with C₀ = 8C₁ = 8π² (kernel: `v6_to_v3`). The "more selective" form (140) is Fubini: ∫Π(t)E_t dα(t) =
**E**[Σ|∇_i g|² · **E**(Π | x) | C_I], with Π the parenthesis of (V6).

The exponent matters (ARGUED, mine): a plain bounded-perturbation (oscillation) comparison would give e^{4β} per link, and
c e^{4β} = a^{1-4κ+o(1)} diverges because 4κ ≈ 1.49. The source's 2 is what makes (V7) true; it is also the true order
for the class of mixtures (guides G1d and G6: the measured constant behaves like e^{2β} for one link at H = 0 and
heads above e^{2β} towards e^{4β} for two links with correlated tilts, always below the bound).

### 3.6 (V7) and the five-link remark (source 145-155). HOLD conditional on `running` — CHECKED (this checker)

- N/LatticeFields:13-18: wilsonOneLoop = 11·casimir/(48π²), casimir = ΣΣ -Re tr([E_i,E_j]²)/((n+1)·m), with E_i the
  images of an orthonormal basis of the colour space. Y/Gauge/Colors:70-75 (`trace_color`):
  -Re tr(colorMat c · colorMat d) = repDim·⟨c,d⟩; N/MaxwellReference:15-26, 79-81 uses exactly this form. For
  defining SU(2): repDim = n+1 = 2, m = 3, E_k a rotation of iσ_k. The double sum is 48 (kernel: `su2_basis`,
  `casimir_su2`, with explicit matrices; invariance under rotation of the basis is by bilinearity), casimir = 8,
  and 2·wilsonOneLoop = 11/(3π²) = κ ≈ 0.3715. This agrees with the textbook value β = 4/g², 1/g² ≈ (11/12π²) log(1/a).
- N/LatticeFields:53-54 (`running`): |β(N,p)/log(1/mesh N) - 2·wilsonOneLoop| < ε eventually in N, for all p. It is
  a field of a structure, hence a hypothesis; (V7) is conditional on it and on nothing else, and is uniform in the period.
- cτ₀ = ρa·8π²(1+12β+4β²)(1+β²)e^{2β} = a^{1-2κ+o(1)}, and 2κ < 1 ⇔ π² > 22/3, true already for π > 3 (kernel: `thresholds`).
- Five links: 5·(2/(15/4)) = 8/3 and (8/3)κ < 1 ⇔ π² > 88/9 ⇔ π > 3.1269…; the source's π > 3.14 suffices. Machin:
  tan 2α = 5/12, tan 4α = 120/119, tan(4α - arctan(1/239)) = 1, 0 < 4α - arctan(1/239) < 4/5 < π/2, and
  π > 16(1/5 - 1/375) - 4/239 > 3.14 (kernel: `machin`; the arctan inequalities and the branch are by hand).
- The remark claims no weight of f on the five-link event (155). Agreed: none follows.

### 3.7 (V8), (V9) (source 157-175). HOLD — PROVED (source), CHECKED (this checker)

For g in the form domain and one term l: **E**[b_l | C_{I_l}] = 0 gives ⟨b_l, g⟩ = ⟨b_l, g - **E**[g | C_{I_l}]⟩, so
|⟨b_l, g⟩| ≤ **E**[ (**E**[|b_l|² | C])^{1/2} (τ_{I_l} **E**[Σ_{i∈I_l}|∇_i g|²_{D⁻¹} | C])^{1/2} ] by conditional
Cauchy–Schwarz and (V3). τ_{I_l} and ω_l are C-measurable and b_l = 0 where ω_l = 0, so the integrand is
(τ|b_l|²/ω_l)^{1/2}(ω_l Σ_{i∈I_l}|∇_i g|²)^{1/2} in conditional mean, and Cauchy–Schwarz over the rest and over l gives
|⟨b, g⟩|² ≤ P·Σ_l **E**[ω_l Σ_{i∈I_l}|∇_i g|²_{D⁻¹}] ≤ P·𝓔(g), P = Σ_l **E** τ_{I_l}|b_l|²/ω_l, because
Σ_{l∋i} ω_l ≤ 1 pointwise. Then
Φ(g) ≥ 2⟨f,b⟩ - ‖b‖² - 2(P𝓔(g))^{1/2} + 𝓔(g)/c ≥ 2⟨f,b⟩ - ‖b‖² - cP = 𝓢 - ‖f-b‖² - cP, which is (V8) after (V1).
Replacing b by θb and optimizing θ gives (V9) (kernel: `v9_scalar`). The number of terms is free; rows are
handled by the direct sum; an indicator of a C_{I_l}-event keeps the zero conditional mean, so adaptive choices
"determined by the complement" are covered. The Hilbert-representation variant (170) is the same bound read as a
bounded functional of D^{-1/2}∇g. (Guide G3: 4000 random instances, no violation.)

### 3.8 (V10), (V11) (source 177-186). HOLD — CHECKED (this checker)

(V3) with I = {i}: ‖g - P_i g‖² ≤ τ₀ **E**|∇_i g|²_{D_i⁻¹}, since φ ≤ 2. Summing, B₀ ≤ τ₀𝓔 as forms, B₀ a bounded
sum of projections. Relaxing (V1) to all of L²: 𝓡 ≥ inf_g {‖f-g‖² + (cτ₀)⁻¹⟨g,B₀g⟩} = ⟨f, B₀(B₀+δ)⁻¹f⟩, δ = cτ₀.
For g in the spectral subspace A ≤ Λa: Σ_i‖g-P_i g‖² ≤ τ₀𝓔(g) ≤ Λaτ₀‖g‖², and aτ₀ → 0 by (V7). No commutation
of spectral projections is used.

### 3.9 (V12) (source 195-225). HOLD for β ≥ 1 and 2M/√β < π/2 — PROVED (source), CHECKED (this checker)

Take x, y ∈ G_i, the unit-speed short geodesic γ between them, length ℓ ≤ 2M/√β, and l = log of the one-link
density along γ. PLAN (10)-(11): l'' = Hess(log p)(γ',γ') ≥ -6β, because M ≽ 0. At the two ends |l'| ≤ M√β by the
score restriction in G_i. Propagating from each end, |l'| ≤ M√β + 6βℓ on the whole segment, hence
|l(s) - l(end)| ≤ ℓ(M√β + 6βℓ) ≤ 26M², and ∫₀^ℓ D_i(γ',γ') ds = (1+6β)ℓ + l'(ℓ) - l'(0) ≤ (1+6β)ℓ + 2M√β.
Cauchy–Schwarz in the metric D: |g(x)-g(y)|² ≤ [ℓ ∫₀^ℓ D] · ∫₀¹ |∇_i g|²_{D⁻¹}(γ(uℓ)) du, and
ℓ[(1+6β)ℓ + 2M√β] ≤ 4M²/β + 24M² + 4M² ≤ 32M² for β ≥ 1 (kernel: `cap_constants`).
∫|H_i^loc g|² dμ = (2μ(G_i))⁻¹ ∬_{G_i²} |g(x)-g(y)|² dμ dμ. For u ≤ ½ fix y and substitute z = γ(uℓ): in polar
coordinates about y the Jacobian is (1-u) sin²((1-u)ℓ)/sin²ℓ ≥ (1-u)³ ≥ 1/8 (sine is concave, ℓ < π), the map is
injective, and the density at x is at most e^{26M²} times the density at z. So the inner integral is at most
8e^{26M²}∫|∇_i g|²_{D⁻¹} dμ, the y-integral gives μ(G_i), which cancels, and u ∈ [0,½] contributes
32M²·½·8e^{26M²}/2 = 64M²e^{26M²}. The other half is symmetric. Total 128M²e^{26M²}.

Points checked: no reciprocal of μ(G_i) survives; G_i may be disconnected, because the energy is integrated over the
whole sphere and only the two end scores are used; D enters through its exact integral along the path, not through
its maximum; the constant does not depend on β, the torus or the other links. (Guide G2: bound respected; with the
score restriction dropped the constant is unbounded, see section 5.)

### 3.10 (V13) (source 227-239). HOLD — CHECKED (this checker)

Integrating (V12) over the other links and R: Σ_i H_i^loc ≤ C_M 𝓔; with 3.8, D_test ≤ 𝓔 as forms, D_test bounded.
(V1) relaxed to L² gives 𝓡 ≥ ⟨f, D_test(D_test+c)⁻¹f⟩. With the cap endpoint alone, on the spectral subspace
T := Σ_i H_i^loc ≥ ba the multiplier is at least (ba/C_M)/(ba/C_M + ρa) = b/(b+ρC_M): the source's qb/(b+ρC_M).
H_i^loc is an orthogonal projection (fibrewise projection onto functions on G_i with zero conditional integral);
the projections for different links need not commute, and the source does not use that they do.

### 3.11 (V14) with (V15)-(V18) and the passage (source 244-301). HOLD, conditional — CHECKED (this checker)

*(V15).* Lower bound: gauge-fix a spanning tree (V-1 bonds); the other 4V-(V-1) = 3V+1 bonds stay independent
Haar; put each within 1/√β of the identity (probability ≥ c₀β^{-3/2}); then each plaquette is within 4/√β and
βe_p ≤ 8; Z(β) ≥ e^{-CV}β^{-3(3V+1)/2}. Upper bound: keep the temporal plaquettes between successive rows except
the closing step; integrating rows from the last backwards, each of 3(N-1)N³ links appears in one remaining
plaquette with a unit coefficient and gives ∫e^{-(β/2)(1-x⁰)}dx ≤ Cβ^{-3/2}. The powers of β leave
β^{(3/2)(3N³+1)}, and (3/2)(3N³+1) log β ≤ CV when log β ≤ N (kernel: `pressure_count`).

*(V16).* **E** exp((β/2)Σ_{p∈J} e_p) = Z_J/Z(β) with the coupling halved on J. One-step inequality
Z(AB)² ≤ Z(AA^rev)Z(B^revB) for a direction in the plaquette plane: reflection in two site hyperplanes; the masked
plaquettes sit strictly between layers, the hyperplane action is split equally, and it is plain Cauchy–Schwarz in the
hyperplane links. For a perpendicular direction the masked plaquettes lie in integer layers, so the cut must bisect
bonds; the crossing plaquettes are unmasked; with x, y the two adjacent slices and g the crossing bonds,
Re tr(U_p)/2 = x_l·(g y)_l, so the kernel is K₀𝒫 with K₀ = exp(βΣ x_l·y_l) positive definite (power series of
tensor powers) and 𝒫 the gauge average, an orthogonal projection commuting with K₀; K₀𝒫 = 𝒫K₀𝒫 ≥ 0, and the two
cuts give K⊗K. Cauchy–Schwarz in this form gives the same inequality. Normalizing by the geometric mean of the
constant words keeps the inequality (letter counts double on the right). Longest-run argument: a maximizer AB
forces both doublings to be maximizers; a run shorter than half the circle can be lengthened, a contradiction; so
a constant word maximizes and the normalized maximum is 1. Even sides are needed and are supplied by
N/CutoffTrajectory:35 (4 divides the period). Four directions give Z_J ≤ Z_all^{|J|/V} Z(β)^{1-|J|/V}, and
Z_all ≤ Z(β/2) since e_p ≥ 0. With (V15): e^{C|J|}. (Guides G4, G4b: exact, no violation.)

*(V17), (V18).* Conditional Jensen; a plaquette is counted at most four times; Hölder over six planes with the
exponent β/2 of (V16): 4·6·2 = 48; at most six plaquettes per link. The row graph has degree at most 10, so there
are at most Cᵏ connected sets of size k through a link; Markov and a union bound give the event of probability at
most CN³e^{-m_a}, measurable in (x,R), off which Σ_{i∈I}R_i* ≤ C₃|I| for all connected I with |I| ≥ m_a at once.

*From R_i* to G_i.* The score is ∇_i log p = **E**[β Σ_{p∋i} P_tan s_p | x,R] (PLAN (10): **E**[s|x,R] = 0), and
|P_tan s_p|² = 1-(s_p·x_i)² ≤ 2e_p, so |∇_i log p|² ≤ 6β²·2·**E**[Σe_p | x,R] = 12βR_i* (no condition needed).
The four spatial plaquettes are functions of x: 4 - (w_i/β)·x_i ≤ R_i*/β, hence H_i ≥ 4 - R_i*/β and
1 - ŵ_i·x_i ≤ R_i*/(βH_i). If R_i* ≤ M²/12 and β ≥ M²/24: H_i ≥ 2, the score is at most M√β, and
dist² ≤ (π²/2)(1-cos) ≤ π²M²/(48β) < M²/β. So x_i ∈ G_i, and U_j ≤ 12C₃/M² off the exceptional event.

*Passage.* **E**[·|x,R] preserves a sup bound. So does c(A+c)⁻¹: test the form equation with (g-K)₊;
𝓔(g,(g-K)₊) = **E**[1_{g>K}|∇g|²_{D⁻¹}] ≥ 0, so ‖(g-K)₊‖² ≤ ⟨g-f,(g-K)₊⟩ ≤ 0 when f ≤ K. With |Q| ≤ a^{-D₀}
(CITED, below) the exceptional part of Σ_j**E**|f_j|²U_j is at most n·C·a^{-2D₀}N³e^{-m_a}, which tends to 0 in the
mesh limit at fixed period because e^{-m_a} ≤ a^{log(1/a)}. Division by 𝓢 ≥ S₀: S₀ →⋆ C(t) > 0 as a nested limit
gives nested tails on which the inner mesh liminf of S₀ exceeds C(t)/2, and a nested limsup only sees tails. So
limsup⋆ ≤ 12C₃/M². The same holds for the minimizer of (V1) (sup bound above, ‖g‖² ≤ 𝓢). The constant does not
depend on t or T.

*Size input.* CITED and conditional. Y/Work/D01:92-94 (`terminal_ball`: coordinates at most exp(ε·scale N) = a^{-ε},
uniformly in p), Y/Lattice/Scale:92-108 (a and scale), Y/Source/Insertion:73-89 (factor a^{-d} and the inverse
threshold), Y/Source/Local:85-108 (polynomial in matrix entries and conjugates), N/PerturbativeMatching:44-53 and
/NativeLattice:12-36 (admissible native family). These exist and say what the source says. The deduction is the
one checked as C15 at plan-2514-R-astra63-check.md:134 (HOLD as a deduction from cited statements; D01 not
re-verified). I use it at that status. It enters (V14) only.

### 3.12 (V19), budgets and the reverse recursion (source 306-329). HOLD — PROVED (source), CHECKED (this checker)

Each H_l is an orthogonal projection whose range has zero conditional mean given C_{I_l} (singleton I-P_i; cap
H_i^loc; block 1_E(I - **E**[·|C_I]) with E ∈ σ(C_I)), and ‖H_l g‖² ≤ q_l·(energy on the links of I_l), in
conditional form, by (V3) or (V12). Pythagoras: Σ‖b_l‖² = 𝓢 - ‖g_end‖² = L_f, and f - Σb_l = g_end. The proof of
(V8) with price q_l and constant weights ω_l = q_l/W (so Σ_{l∋i}ω_l ≤ 1) gives 𝓡 ≥ L_f - cW L_f (kernel: `pay_list`).
Budgets: W ≤ ξ/(2c) + ξ/(2c).

Reverse form. ⟨g_{l-1}, y_{l-1}⟩ = ⟨H_l g_{l-1}, z_l⟩ + ⟨(I-H_l)g_{l-1}, y_l⟩ gives ⟨f,y₀⟩ = Σ⟨b_l,z_l⟩.
‖y_{l-1}‖² = ‖z_l‖² + ‖y_l‖² - ‖H_l y_l‖² gives ‖y₀‖² = 1 - Σ‖H_l y_l‖² = 1 - p₀², and y₀ = Σ(z_l - H_l y_l).
Σ_l‖H_l g‖² ≤ W𝓔(g), so |⟨g,y₀⟩| ≤ (1+p₀)(W𝓔(g))^{1/2} and
|⟨f,y₀⟩|² ≤ [1-p₀²+d(1+p₀)²]·(‖f-g‖²+𝓔(g)/c), d = cW; at the minimizer the last factor is 𝓡. The bracket is
1+d+2dp-(1-d)p²: for d ≤ ½ its maximum over p is 1/(1-d) (at p = d/(1-d) ≤ 1); for d ≥ ½ it increases on [0,1] to
4d (kernel: `reverse_small`, `reverse_large`). The supremum over z of |⟨f,y₀⟩|² is Σ‖b_l‖² = L_f. So
𝓡 ≥ (1-d)L_f for d ≤ ½ and 𝓡 ≥ L_f/(4d) for d ≥ ½, and 4d(1-d) ≤ 1 (kernel: `coefficient_order`).
"Any finite budget works for a positive fraction" means: a positive fraction **of L_f/𝓢**; no bound on L_f/𝓢 is claimed.

### 3.13 (V20), (V21) (source 331-346). HOLD — CHECKED (this checker)

p(x)/p(x') ≤ e^{2βd_r} =: J_r by comparing integrands (0 ≤ e_p ≤ 2, d_r plaquettes meet the row). For fixed R:
Var_p(g) ≤ p_max Var_Haar(g) ≤ p_max Σ_i **E**_Haar Var_{Haar,i}(g) (Efron–Stein) ≤ p_max Σ_i **E**_Haar(g-P_i g)² ≤
J_r Σ_i **E**_p(g-P_i g)². So B₀ ≥ J_r⁻¹ off the functions of R, which are its kernel. For the synthesis:
b_i = (I-P_i)B₀⁻¹f̄ sums to f̄ with Σ‖b_i‖² = ⟨f̄,B₀⁻¹f̄⟩, and for a zero-sum correction e_i with P_i e_i = 0,
Σ⟨b_i,e_i⟩ = ⟨B₀⁻¹f̄, Σe_i⟩ = 0: minimal. (V21): the multiplier of (V10) is at least 1/(1+δJ_r) off the kernel,
and ‖f̄‖² = 𝓢 - n‖**E**[Q|R]‖². The reduced denominator uses the Haar Poincaré constant C₁ and D ≼ D_max.
The source's own judgement that this is "usually very poor" (J_r is exponential in β times the row volume) is right.

### 3.14 (V22) (source 348-360). HOLD — PROVED (source), CHECKED (this checker)

g_l - g = (I-H_l)(g_{l-1}-g) - H_l g, two orthogonal pieces, so ‖g_l-g‖² ≤ ‖g_{l-1}-g‖² + ‖H_l g‖². Summing,
‖g_end-g‖² ≤ ‖f-g‖² + W𝓔(g) ≤ max(1,cW)·𝓡 at the minimizer, and ‖f-g‖² ≤ 𝓡. The triangle inequality gives
‖f-g_end‖ ≤ (1+√max(1,cW))√𝓡 (kernel: `v22_scalar`). It holds for every prefix. I-H_l is a conditional average
on its event and the identity elsewhere, so it keeps the sup bound and contracts the norm, and the passage of
(V14) applies to every intermediate datum with the original denominator.

### 3.15 Section 5 of the source (364-399)

- **Consumer (364). HOLD.** Each bound holds at each finite stage for every list, with the same f, D, ρ, r. A
  supremum over lists at each stage therefore passes through the nested lower limits. Nothing permits a change of
  character, polynomial sequence, representative or run.
- **Threshold (366-371). HOLD as CITED.** It is PLAN (24)-(25) with v_* read from 𝓡/𝓢; B ≥ (𝓡/𝓢)S_n/S₀ as in 3.3;
  Check 0:233-243. Conditional on the imports. All three numbers on one tuple at one T (kernel: `consumer`, `consumer_root`).
- **(V23) (373-379). Sufficiency HOLD, truth OPEN.** By (V22) at each finite stage, (V23) implies V with the factor
  (1+√max(1,d₀))⁻². The source claims neither the converse nor a weakening. See sections 6 and 8.
- **Why coverage stops (381-387). HOLD.** ‖H_i^loc g‖² = **E**[1_{G_i}|g|²] - **E**[μ(G_i)|μ(g|G_i)|²] is the variance
  decomposition on the cap; for g independent of x_i both terms are equal. (V14) bounds the mass off the caps and
  says nothing about this difference. Correct, and it is the honest limit of the coverage estimate.
- **Necessary conditions (389-395). HOLD.** For g = c(A+c)⁻¹f: ‖f-g‖² + 𝓔(g)/c = 𝓡 = ε𝓢, so ‖f-g‖² ≤ ε𝓢 and
  𝓔(g) ≤ cε𝓢; (V3) and (V12) then give the two contrast bounds for the same g.
- **Exhaustion (397).** An ARGUED scenario with no claim of fact. Its last sentences are accurate: no positive
  constant is proved; the unconditional lower bound on the ordered limit is zero.
- **Disposition (399). HOLD.** See section 11.

## 4. The points text C names for V

**4.1 Spatial operator. HOLD.** Every bound is about PLAN's A = ∇*_p D⁻¹ ∇ in the law of (X_j, R), with
D_i = (1+6β)I + (∇² log p_j)_ii, with R integrated and never differentiated (source 63). The prices are stated in
the metric D_i⁻¹. (V3) passes from the round metric by D_i ≼ D_max; (V12) uses the exact integral of D_i along a
geodesic and never its maximum. The kernel of A (functions of R) cannot leak in: every contrast has zero
conditional mean given C_I, hence is orthogonal to functions of R; (V20)-(V21) subtract **E**[Q|R] explicitly and
keep the correction n‖**E**[Q|R]‖²/𝓢; PLAN (6) bounds it separately. The contrast operators (B₀, Σ H_i^loc, D_test)
are compared with A only in the one direction that is proved (they are dominated by a multiple of 𝓔).

**4.2 Occupied modes. HOLD.** All right sides are functionals of the actual f = (f_j): ‖f-b‖², the spectral weight
of f under B₀ or D_test, the norm loss or displacement of f itself along a list. No eigenfunction of A is
estimated and no fixed fraction of f is assumed in any family of tests (explicit at source 155, 239, 255, 379,
387, 397). In particular the coverage estimate (V14) weighs by |f_j|², and the source states that it locates
endpoints and does not compare variances (255).

**4.3 Normalization by the same signal. HOLD.** Every ratio has 𝓢 = Σ_{j<n} S_j in the denominator, for the same f
whose contrasts are in the numerator; not nS₀, not ‖Q‖². 𝓢 ≥ S₀ is used once, in (V14), to divide an additive
error that vanishes in the mesh limit. (V21) keeps its numerator correction and the source declines to drop it
without a lower bound on 𝓢/n (343). The raw norm of Q appears only through the CITED polynomial sup bound in (V14).

**4.4 Rate. HOLD, with a reading.** The coefficient is c = ρa in every bound.

| Contrast | Price q | c·q | Complete passes within cW ≤ d₀ |
|---|---|---|---|
| full one-link, I - P_i | τ₀ = 8π²(1+12β+4β²)(1+β²)e^{2β} | a^{1-2κ+o(1)} → 0, exponent 1-2κ ≈ 0.257 (`running`) | about d₀ a^{-(1-2κ)+o(1)} |
| cap, H_i^loc | C_M = 128M²e^{26M²} | ρaC_M | ⌊d₀/(ρaC_M)⌋, order 1/a |
| block of k plaquette-disjoint links on {Φ_I ≤ d} | 8π²D_max(1+kβ²)e^{βd} | a^{1-κd+o(1)}: → 0 if d < 1/κ ≈ 2.69, → ∞ if d > 1/κ | — |

Reading (ARGUED, mine): (V10) compares the one-link contrast with δ = cτ₀, which is larger than c by the factor
a^{-2κ+o(1)}. It therefore counts in full any part of f with one-link contrast of order one (the one-link version of
the jump control cannot occur on Wilson), but for a part whose contrast is of order a it gives a bound shrinking
like a^{2κ}, the kind of bound PLAN:100 calls useless. Only the cap price, which is free of β, meets the physical
rate: cC_M ∝ a. The source says this itself (191) and its RESULT line speaks of a "physical-rate test on
restricted links" only. No bound of the source hides a factor growing with the volume or the period.

**4.5 Soft tails. HOLD: none is discarded, none is controlled.**
- *Part predicted by R alone:* orthogonal to all contrasts; kept in (V21); bounded by PLAN (6).
- *Near-zero spectrum of A:* this is V itself. The source proves no lower bound on the weight of f above any
  level of A, B₀ or D_test.
- *t → ∞ and T → ∞:* every inequality is a finite-stage inequality. No estimate uniform in t is claimed, (V23)
  keeps PLAN's order of lower limits, and the source states that a large response at one early time cannot be used
  to discard a small massless remainder (397). The two-wave test (3.3) shows what such a remainder does.
- *Exceptional links and events:* (V14) keeps U_j ≤ 1 and an additive error; exceptional links are not frozen and
  still carry the full-link price (318).
- *Mixtures, spectators, slab modes:* named at source 49 with the hypothesis each one violates.

**4.6 Common witness. HOLD.** One construction, run, sequence of periods, refinement, hierarchy and character are
fixed at source 54 and never changed. All finite-stage inequalities concern the same f, D, ρ and r, so suprema over
lists at each stage are legitimate (364). M and d₀ are fixed before the limits in (V14) and (V23). The threshold
needs v_*, s_*, k_* at one T on one tuple (366-371), as PLAN:453 and Check 0:241 require. Nothing is assembled
from different witnesses, phases or trains.

**4.7 Physical scale. HOLD.** The only dimensional quantities are ρ (a unit), t and T. The budgets d₀ and ξ and
the cap multiplier M are dimensionless; m_a = ⌈log²(1/a)⌉ is a number of links, of physical size m_a·a → 0. No box
size, onset or mass is put in by hand (G3 of the brief). The constants are absolute but large (see 12.5).

**4.8 Order of limits. HOLD.** Inequalities are taken at a finite stage, then the nested lower limits ⋆, then
t → ∞, then T → ∞, with no joint or diagonal limit. (V7) is used inside the mesh limit and is uniform in the
period because `running` is. "β large depending on M" holds eventually in the mesh limit. The only limit of a
quotient with a vanishing-denominator risk is in (V14); it is handled by the nested positivity of S₀ (3.11).

## 5. Attempts to break the inferences on controls where they should fail

| Inference | Control where it should fail | Outcome |
|---|---|---|
| (V12): a price free of β on G_i | Same family with the score restriction dropped (whole cap) | Fails as it should: best constant 1.6, 8.6, 2.9e2, 1.3e4, 6.3e5, 1.7e9, 4.8e12 as the two centres move out (m = 0.5 … 8); with the restriction it stays below 4 (G2) |
| "A full-link price free of β" (not claimed; what (V3) would become without e^{βΦ}) | Two-well mixtures of tilts at H = 0 | False, as the source's exponent says: log(constant)/β = -0.59, 0.50, 0.96, 1.25, 1.43 at β = 1, 3, 6, 10, 15 for one link; 2.04 at β = 5 for two links with equal-sign tilts (G1d, G6). The bound is never exceeded |
| J ≤ β min(2, 2/H) | Adversarial search over tilts | sup of the ratio 0.099, 0.648, 0.921, 0.980, 0.996, 0.9996 at β = 0.1 … 1000: sharp, not violated (G1b) |
| (V10): a one-link jump cannot hide | The gapped-jump control, where the one-link price exceeds 1/c | V fails there and the premise fails there: ρa/Rayleigh(h) → ∞ (G5) |
| V ∧ K ∧ S ⇒ gap (PLAN (8)) | Radiation with an arbitrarily small coefficient | V fails there (3.3), so the inference is not contradicted |
| (V16) for arbitrary masks | Exact Z₂ gauge theory, both kinds of reflection, sides 2 and 4 | 0 violations in 1792 + 3310 chessboard tests and 5376 + 13240 one-step tests; the value of Z_J depends on the shape of J, so the test is not vacuous (G4, G4b) |
| (V8), (V9), (V19), 1/(4cW), (V22) | 4000 random finite-dimensional instances with cW on both sides of ½ and 1 | No violation; (V1) holds with equality to 1e-13 (G3) |

**Is a counterexample in the claimed class?** The only counterexample in the source is the gapped jump. Its
claimed class is "control outside Wilson": one compact coordinate per row, a reversible kernel 1 + z h h built by
hand, an analogue of D. It is in that class. It is **not** in the class of matched SU(2) Wilson witnesses of PLAN
§1: no gauge field, no plaquette action, one variable per row. It refutes an inference scheme (3.2), not V on any
Wilson witness, and it is no evidence against a gap. No counterexample to V on the Wilson class is offered by the
source, and my attempts above produced none against any proved inequality.

## 6. Strict weakening, equivalence, adverse uses

- **No strict weakening is claimed** (379, and PLAN:109 for (7)), so the three-part test of text C is not
  triggered. For the record: the forward implication V ⇒ (V23) is neither claimed nor proved; no separation is
  claimed; the consumer direction (V23) ⇒ V is PROVED by (V22).
- **(V23) is not shown to be an equivalent reformulation of V either.** It is a sufficient condition of unknown
  strength. The same holds for "enough norm loss in (V19)" and for a positive fraction in (V13). Under PLAN §3
  rule 2 a named residual of this kind earns nothing until it is proved.
- **Consequence.** A proof of (V23) pays V. A refutation of (V23) would close this route at its scope (a K3) and
  would say nothing about V (no K1), and nothing about a gap.
- The "simultaneous necessary conditions" (389-395) go in the other direction, from a small ε = 𝓡/𝓢 to
  properties of one vector g; the source states the direction correctly.

Adverse uses, each at its pinned scope:

| Use | Source | Pinned scope | Verdict |
|---|---|---|---|
| Reject the inference from a kinetic gap to V by smoothness, compactness, diagonal allowance and shielding alone | 15, 18-35 | The model of 3.2 (source revision d30c526f) | HOLD at that scope. No force against Wilson, against a gap, or against any method on file. Agrees with Check 0:25 and :469 |
| Require the gap inference to fail on radiation | 15, 39-45 | Gaussian two-wave model | Met. Nothing is rejected by it |
| Logical, selection and coverage tests | 47-49 | Conditional and model statements | No adverse force; the source says so |
| "No rejection of another method is supported" | 399 | — | Agreed. Nothing in this return may be used to stop K, S or any other line |

New arguments of this check (section 12) must not be used adversely or as inputs before their own check (PLAN §3 rule 6).

## 7. Strongest usable result, with all premises

**Setting.** The finite periodic SU(2) Wilson law of PLAN §1.2 on a torus where the plaquettes through a link have
distinct edges and the rows next to row -j are not R (eventual); any square-integrable vector Q; rows 0 ≤ j < n;
c = ρa > 0. Premises: the definitions of PLAN (1)-(3), PLAN (10)-(11) and (14) (HOLD in Check 0). Nothing else.

1. **Prices** (PROVED in the source, CHECKED here). For links I of one row, no two in a common spatial plaquette,
   and every exterior C_I: Var(g | C_I) ≤ τ_I **E**[Σ_{i∈I}|∇_i g|²_{D_i⁻¹} | C_I],
   τ_I = 8π²(1+12β+4β²)(1+|I|β²) exp(β Σ_{i∈I} min(2, 2/H_i)). For M ≥ 1, β ≥ 1, 2M/√β < π/2 and every link:
   ∫|H_i^loc g|² dμ ≤ 128M²e^{26M²} ∫|∇_i g|²_{D_i⁻¹} dμ.
2. **Consumers** (PROVED in the source, CHECKED here). For every finite list of the contrast projections above with
   maximal per-link charge W, with L_f the norm loss and g_end the final datum:
   - Σr_j/ΣS_j ≥ ⟨f, D_test(D_test+c)⁻¹ f⟩/𝓢, in particular q·b/(b+ρC_M) for a fraction q of ‖f‖² at Σ_i H_i^loc ≥ ba;
   - Σr_j/ΣS_j ≥ (1-cW)·L_f/𝓢, and ≥ L_f/(4cW𝓢) when cW ≥ ½;
   - Σr_j/ΣS_j ≥ ‖f-g_end‖²/((1+√max(1,cW))² 𝓢), for every prefix of the list.
   Direction: lower bounds on PLAN's occupied fraction. No error term. Uniform in volume, period, exterior, mark and train.
3. **Conditional on `running`** (N/LatticeFields:53-54): cτ₀ = a^{1-2κ+o(1)} → 0 with κ = 11/(3π²), uniformly in
   the period; so a fixed budget buys about a^{-(1-2κ)} full passes and order 1/a cap passes.
4. **Conditional on the November statements** (even side, `running`, the cited polynomial sup bound on Q,
   S₀ →⋆ C(t) > 0): limsup⋆ Σ_j **E**|f_j|²U_j/𝓢 ≤ C₂/M², uniformly in t and T, also for the minimizer of (V1) and
   for every intermediate datum of a list.

**Consumer.** V of PLAN (7), and through it (8), (22) or the threshold (24)-(25) together with K and S on the same
tuple. **What it is not:** a positive number for the occupied fraction on the tails. By PLAN §3 rule 2 these are
inputs to an interface, not a dynamical gain at a physical scale; they move no endpoint and change no gap status.

**Usable negative result.** The model control of 3.2, at its scope.

## 8. First failure, first outstanding step

**No step of the written argument fails.** The first outstanding step is the one the source names:

(V23): liminf_{T→∞} liminf_{t→∞} liminf⋆ sup_{lists, cW ≤ d₀} ‖f-g_end‖²/𝓢 > 0 for some fixed d₀ and M,

or enough norm loss L_f/𝓢 in (V19) on the same tails, or the same at one duration T meeting the threshold of
3.15. In words: under a bounded physical budget of local conditional averaging in its own row, the prepared signal
must change by a fixed fraction of its own norm, uniformly along the ordered limits. Nothing in the source bounds
this from below. Price (V12) and coverage (V14) do not combine into it, for the reason at source 381-387: the
variance that a cap contrast detects is a difference of two terms that (V14) does not separate.

## 9. Lean kernel

Toolchain and command, for every job: `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 <file>`
in ./check-2548/. Only `import Std`. Proofs by `decide`, `decide +kernel`, `grind` and explicit terms. No `sorry`
and no `native_decide`: the only occurrence of either word in my file is the header comment that says so, and no
`sorryAx` or `Lean.ofReduceBool` appears in any axiom list.

**9.1 Rerun of the author's file. CHECKED (this checker); a rerun is not an independent check.**
`Cut-author.lean` is a byte copy of V-2547/Cut.lean (SHA-256 609a03fb). Preflight: 67 percent memory free, no lean
process (`preflight-author-rerun.log`). Exit 0. The 18 axiom lines are identical to the author's `lean-01.log`
(`diff` empty; `lean-author-rerun.log`). The scope sentence of the source (410) describes the file accurately:
rational and natural identities for the bridge moments, the two-wave sum, the bracket norm, the slope, Machin's
steps, the five-link threshold, the moment ratio, the tilt identities, the price and volume counts, the two
variational squares, the list sum, the two factorizations of the reverse estimate and the consumer polynomial. It
proves nothing about measures, geometry, limits or V, and the source says so. The author's own preflight used
`lsof` because `pgrep` could not list processes in that sandbox (404); in my session `pgrep` does list processes
(positive control: it reports the running zsh processes), so my `pgrep -x lean` results are meaningful.

**9.2 Independent file `CheckV.lean` (SHA-256 39cb3463…), 28 theorems. CHECKED (Lean 4.36.0 kernel).**
The statements were written from the source's text, not from `Cut.lean`, and several take a different route
(explicit matrices for the Casimir; inequalities in cleared form instead of square identities; the moments from the
recurrence with the closed form checked for l < 24).

| Theorem | What the kernel checked | Supports |
|---|---|---|
| `su2_basis` | iσ₁, iσ₂, iσ₃ over the Gaussian integers are skew-Hermitian, traceless, and -Re tr(E_aE_b) = 2δ_ab | 3.6 |
| `casimir_su2` | ΣΣ -Re tr([E_a,E_b]²) = 48; 48/(2·3) = 8; 2·11·8/48 = 11/3 | 3.6 |
| `machin` | the three tangent steps; 4/5 < 3/2; 157/50 < 4(4(1/5 - 1/375) - 1/239) | 3.6 |
| `thresholds` | 22/3 < 9; 22/3 and 88/9 below (157/50)²; 5·(2/(15/4)) = 8/3; 2/(15/4) < 2 | 3.6 |
| `moments` | for l < 24: m_{2l}·4^l·l!(l+1)! = (2l)!; q_l > 0; (l+1)q_{l+1}/q_l = 1/(4(l+2)); strictly decreasing | 3.5(e) |
| `ratio_general` | the same ratio for every rational l, in cleared form | 3.5(e) |
| `sq_nonneg` | 0 ≤ x·x over the rationals (used below) | — |
| `expand_about_w`, `tangent_bound`, `chord_bound` | the three scalar steps of the defect bound | 3.5(e) |
| `v6_to_v3` | 1 + 16kβ²·E/2 ≤ 8(1+kβ²)E for E ≥ 1 | 3.5(g) |
| `cap_constants` | 26M², the bound 16M√β on the integrated metric for β ≥ 1, 32M², 32·8/2 = 128 | 3.9 |
| `counts`, `pressure_count`, `dmax` | 4·6·2 = 48 and the other counts; 3V+1 free bonds and the left-over 3N³+1; 1+12β+4β² | 3.5(c), 3.11 |
| `v1_scalar`, `v9_scalar` | scalar cores of (V1) and (V9) | 3.4, 3.7 |
| `reverse_small`, `reverse_large`, `coefficient_order` | (1-d)·bracket ≤ 1; bracket ≤ 4d for d ≥ ½, 0 ≤ p ≤ 1; 4d(1-d) ≤ 1 | 3.12 |
| `v22_scalar` | x ≤ r and y ≤ μr give (x+y)² ≤ (1+μ)²r² | 3.14 |
| `pay_list` | Σ price·loss ≤ W·Σ loss for a list with prices ≤ W and losses ≥ 0 | 3.12 |
| `consumer`, `consumer_root` | the expansion of PLAN (24) and its root 1/(1+ρTv) at k = 0 | 3.15 |
| `bridge`, `factor_slope` | the predictor from the moments 0, 1, 0; (cosh+c sinh)² - (sinh+c cosh)² = 1-c² | 3.2 |
| `two_wave`, `wave_sum` | e×(v×e) = v(e·e) - e(e·v); (pn₁+qn₂)×(n₁+n₂) = (p-q) n₁×n₂; energies add | 3.3 |

Runs. A first compile succeeded with linter warnings for five unused hypotheses (`scratch/try1.log`); I removed
them, which only makes the statements more general. Final file: two runs, 07:08Z and 07:37Z, each with at least
65 percent memory free and no other lean process (`lean-CheckV-preflight.log`, `lean-CheckV-preflight-2.log`),
both exit 0 with identical output and no warning. Before that I ran one scratch probe of the toolchain
(`scratch/probe1.lean`: `grind` does not prove 0 ≤ x·x; some lemma names do not exist). For the probe and the
first compile I kept no separate preflight log.

Verbatim output of the final run (`lean-CheckV-2.log`, identical to `lean-CheckV.log`):

~~~text
'CheckV.su2_basis' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.casimir_su2' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.machin' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.thresholds' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.moments' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.ratio_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.sq_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.expand_about_w' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.tangent_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.chord_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.v6_to_v3' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.cap_constants' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.counts' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.pressure_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.dmax' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.v1_scalar' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.v9_scalar' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.reverse_small' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.reverse_large' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.coefficient_order' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.v22_scalar' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.pay_list' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.consumer' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.consumer_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.bridge' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.factor_slope' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.two_wave' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckV.wave_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**9.3 Not kernel-checked.** That the integer and rational statements model the analysis: the moments of the
sphere, the arctangent inequalities and the branch in Machin's formula, invariance of the Casimir sum under a
change of orthonormal basis, every measure-theoretic identity, form closure, the geometry of geodesics and
Jacobians, reflection positivity, all limits, the November statements, and V.

## 10. Numerical and exact guides (none is a proof step)

All runs: `nice`, OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, Python 3.12 with numpy, scipy, mpmath, in ./check-2548/.
Peak memory, measured for G4, G4b, G6 and G3: 555, 103, 115 and 32 MB; the others use smaller arrays and were
not measured. Each guide had a stated claim that it could have contradicted.

| Guide | Script → log | What it tests | Result |
|---|---|---|---|
| G1a | tilt.py → tilt-ab.log | F(m) = log(2I₁(m)/m) against Σ_k log(1+m²/j²_{1,k}) (4000 zeros plus tail); concavity in m² | Agreement to 4.3e-6 (the tail); dF/d(m²) decreasing on [1e-6, 4000], equal to 1/8 at 0; F' ∈ [0.00025, 0.976] |
| G1b | tilt.py → tilt-ab.log | 0 ≤ J ≤ β min(2, 2/H), random and adversarial tilts | min J ≥ 0 up to rounding; largest ratio 0.9996 (β = 1000) |
| G1c | tilt.py → tilt-c.log | Poincaré constant of one tilt, d = 0 … 100 | gap 3.00 … 100.5, always ≥ 3 ≫ 1/π² |
| G1d | tilt.py → tilt-d.log | (V6) and (V3) in the round metric for 25 zonal one-link mixtures, β = 1 … 15 | C_true ≤ B6 ≤ B3 in every case; worst family grows like e^{cβ}, c rising to 1.43 at β = 15 |
| G6 | block.py → block.log | The same for two links with correlated tilts, 80 cases, β = 1 … 5 (one-sided: zonal functions only) | C_zonal ≤ B6 ≤ B3 in every case; largest C_zonal/B6 = 0.0063; equal-sign wells reach log C/β = 2.04 |
| G2 | cap.py → cap-flat.log, cap-sphere.log | Best constant in (V12): flat scaling limit (M = 1, 2, 3) and S³ at β = 16 … 4096 | 8.0, 1.1e6, 6.7e14 against C_M = 2.5e13, 7.5e47, 4.9e104; bounded in β on S³; unbounded without the score restriction |
| G3 | lists.py → lists.log | (V1), (V8), (V9), (V19), 1/(4cW), (V22) and the resolvent form of 12.1 on 4000 random instances | No violation; smallest slack -8.6e-14 (rounding, in the equality (V1)) |
| G4 | chess.py → chess.log | Masked chessboard and one-step reflections, Z₂ gauge theory on 2×2×2, all 2²⁴ configurations, exact integers, 7 couplings | 0/256 and 0/768 violations at each coupling |
| G4b | chess4.py → chess4.log | The same on 4×2×2 from the 262144 closed surfaces, exact rationals, 5 couplings, masks in a plane containing and in a plane perpendicular to the long direction | 0/331 and 0/1324 violations in each of the 10 runs |
| G5 | jump.py → jump.log | The gapped-jump control by a direct spectral computation, a = 1e-1 … 1e-12 | r/S = 0.39, 0.10, 1.5e-2, 1.8e-3, 2.3e-5, 2.7e-7, 3.4e-11, always below the source's bound |

Failures and deviations in my own runs: the first run of tilt.py part b crashed with a floating overflow in a
helper of mine (`tilt-ab-failed1.log`); fixed and rerun. cap.py (flat part) took 4.6 CPU-minutes, heavier than I
intended for "light", though small in memory. G6 and G4b test only a subclass (zonal functions; a sample of 331
masks per run), so they can expose a violation and cannot confirm a bound.

## 11. Exact change to the decision under PLAN §3 (PLAN:229-239)

- **Rule 1 (release).** Not engaged.
- **Rule 2 (progress).** Record the items of section 7 as proved inputs at their exact scope, with consumer V of
  PLAN (7): items 1-2 unconditional at every finite stage; item 3 conditional on `running`; item 4 conditional on
  the November statements listed there. They are inputs to an interface. There is no dynamical gain at a physical
  scale, no strict weakening, no change of gap status, no endpoint moved. (V23) is recorded as the named residual
  and earns nothing until proved.
- **Rule 3 (count).** The one ordinary session of line V in this allocation is spent (one main attack, one narrower
  attack, as the brief allows). It leaves checked usable lemmas. I did not search the lane for an earlier identical
  exhausted attempt beyond the notes the source cites; among those there is none.
- **Rule 4 (after each check).** The sentence that applies is: "A checked partial bound with a named residual
  changes the input list, not the target." Input list: add section 7. Target: V, unchanged and OPEN. No job is
  settled, so none is dropped. This is a plain open return for the other lines: K (row 2549) and S continue
  unchanged. No exact-scope counterexample removes a premise, and none of the triggers for immediate
  reconsideration is met.
- **Rule 5 (kills and repairs).** No K1: V is not refuted on any witness. No K2: no wrong proof step was found.
  No K3 against the method: the coverage argument stops for want of a bound, not by a proved obstruction. The
  ordinary attempt of line V is used (K4 accounting is the lead's). "A simple open result warrants no repair":
  **R is not earned by this return.** The model control is a K3-type fact about an inference that no brief
  proposed to use; it identifies no defective implication here.
- **Rule 6 (adverse use).** The control may be cited at its pinned scope (source revision d30c526f, the model of
  3.2); it supports no rejection. Section 12 of this file is quarantined until it has its own check.
- **Rule 7 (exhaustion).** When K and S have their verdicts: the unpaid input on line V is (V23), or V directly;
  what was bought is section 7. No automatic second round. One caution for that decision (ARGUED): the gate text
  (cmteq-owner-decisions-neon.md:68) lists "resampling filters" among mechanisms already on file. (V23) concerns one
  prepared vector at a bounded budget, not a uniform resampling gap. Whether a later brief aimed at (V23) passes
  G1′ and G2 is the lead's gate decision; I give no verdict on it.

This agrees with the source's own disposition (399). I add one point: (V23) is sufficient only, so a later
negative result on (V23) would be a K3 on this route and never a K1 on V.

## 12. New arguments of this checker — UNCHECKED, not used for any verdict above

**12.1 A resolvent form that dominates every list bound. PROVED here, unchecked by anyone else.**
For a list as in (V19) put T = Σ_l H_l (bounded, nonnegative). Source 325 gives ⟨g,Tg⟩ = Σ_l‖H_l g‖² ≤ W𝓔(g).
By (V1), 𝓡 ≥ 𝓡_T := inf_g {‖f-g‖² + (cW)⁻¹⟨g,Tg⟩} = ⟨f, T(T+cW)⁻¹ f⟩. The proofs of the reverse form of (V19)
and of (V22) use nothing about 𝓔 except that inequality, so they apply verbatim to the relaxed problem:
𝓡_T ≥ max(1-cW, 1/(4cW) for cW ≥ ½)·L_f and 𝓡_T ≥ ‖f-g_end‖²/(1+√max(1,cW))². Hence every list bound of the
source is at most 𝓡_T ≤ 𝓡. For N_p complete cap passes T/W = Σ_i H_i^loc/C_M, independent of N_p, and 𝓡_T is
(V13) at the cap endpoint; in general T/W = Σ_l ω_l H_l/q_l with Σ_{l∋i} ω_l ≤ 1. So (V23) implies a positive
fraction in a form of the type (V13), which implies V: the residual can be stated without lists, and that form is
the weaker demand. (Guide G3 agrees on 4000 instances.) Not used above; the first outstanding step is reported
as the source states it.

**12.2 Reading of the contrast forms as heat-bath dynamics. ARGUED.** B₀ = Σ_i(I-P_i) is minus the generator of
the single-link heat bath of the row law at fixed R; Σ_i H_i^loc is the same with each link resampled only inside
G_i. Since B(B+δ)⁻¹ = I - δ∫₀^∞ e^{-δs}e^{-sB} ds, (V10) and (V13) say: the occupied fraction is at least one minus
the autocorrelation of f under that dynamics, averaged over an exponential time of mean 1/(cτ₀), respectively
1/(cC_M) ∝ 1/a. So the residual reads: *the prepared signal must decorrelate by a fixed fraction within order 1/a
sweeps of restricted one-link heat bath of its own row law, uniformly on the tails.* Heuristic rates: for a
Gaussian field whose time-slice precision grows like |k| (a free massless field), single-site heat bath relaxes
mode k at rate ∝ |k|a per sweep, the same order as the eigenvalue of A; so 1/a sweeps is the physical time scale,
the cap form sees physical modes, and the full-link form with its mean time a^{-(1-2κ)} does not. This is a reading
and a heuristic, not a bound on the Wilson cut.

**12.3 The lemmas do not distinguish confinement from a Coulomb phase. ARGUED.** They use: linearity of a plaquette
in one link (mixtures of tilts), compactness, the Hessian bounds of PLAN (10)-(11), reflection positivity, and
logarithmic running for (V7). Analogues with other constants are to be expected for compact U(1), where V should
fail. So no combination of them alone can produce a positive constant in V; the physics is entirely in the
residual. I did not write out the abelian analogues.

**12.4 Concavity of F in the squared length from Bessel zeros. PROVED from classical facts, which I cite from
memory.** ∫_{S³} e^{m x⁰} dx = (2/π)∫₀^π e^{m cos θ} sin²θ dθ = 2I₁(m)/m. With the product
I₁(z) = (z/2)Π_{k≥1}(1+z²/j²_{1,k}) over the positive zeros of J₁ (Watson, Treatise on the Theory of Bessel
Functions, §15.41; zeros real, §15.25; not opened in this session), Ψ(b) = F(√b e) = Σ_k log(1+b/j²_{1,k}), a sum
of concave increasing functions of b. Its slope at 0 is Σ_k j_{1,k}⁻² = 1/8, equal to q₁/q₀ in the source's series.
Guide G1a confirms the product numerically. This is a second route to the lemma of 3.5(e); the verdict there
rests on the source's own proof.

**12.5 Size of the constants. ARGUED, with guide G2.** In the flat limit the best constant in (V12) grows like
e^{cM²} (8.0, 1.1e6, 6.7e14 for M = 1, 2, 3), so the dependence on M cannot be made polynomial. C_M is about
2.5·10¹³ already at M = 1, and (V14) excludes less than all links only when M² > C₂ = 12C₃, where C₃ must exceed
48 times the sum of the constant of (V17) and the logarithm of the counting constant. Any constant for V extracted through
(V13) is therefore positive and mesh-independent but numerically minute. That is harmless for the tail form
(7)-(8), which needs positivity only, and restrictive for the one-duration threshold (24)-(25) unless s_* is close
to 1 or k_* is correspondingly small.

**12.6 On the converse V ⇒ (V23). ARGUED.** It would need the opposite comparison: the energy of the occupied part
of f bounded by its contrasts. Where the one-link conditional law is Gaussian-like, D_i and the conditional
precision are both of order β, which makes the two comparable for linear statistics; nothing of the kind is proved
on the Wilson cut. So (V23) may be strictly stronger than V. I have no example either way.

## 13. Process notes

- Ran on the Mac mini itself: no ssh, no subagents. Wrote only ./check.md and files under ./check-2548/; no other
  file under the working folder is newer than my first scratch file (checked with `find -newer`). No repository
  edited, nothing committed, pushed or posted. My files contain no home path and no host name (grep count 0).
- Files in ./check-2548/: `Cut-author.lean`, `CheckV.lean`, their logs and preflight logs; `tilt.py`, `cap.py`,
  `lists.py`, `chess.py`, `chess4.py`, `jump.py`, `block.py` with their logs; `scratch/` (one toolchain probe and
  the first compile log); `SHA256SUMS` (hashes of all of these, written last).
- This check was written across a context compaction. After it I re-read the source, PLAN and my logs in full and
  re-derived every step of section 3 again from the source text before writing it; the two guides G4b and G6 and
  the last kernel run were added then.
- Not verified, stated once more: the November construction and the cited release statements (hypotheses); the
  polynomial sup bound on Q beyond the earlier check C15; the free-field normalization in source 45; whether an
  identical earlier attempt exists elsewhere in the lane; the truth of V, K, S.

RESULT: Checked line by line with independent derivations, an independent 28-theorem kernel file and seven guides: no material claim of the run V return (row 2547) fails and no proof step is wrong. HOLD at exact scope on the finite periodic SU(2) Wilson law at every finite stage: (V1)-(V6), (V8)-(V13), (V19) with the coefficient 1/(4cW), (V20)-(V22), the consumer and the simultaneous necessary conditions; HOLD conditional on `running`: (V7), κ = 11/(3π²), cτ₀ = a^{1-2κ+o(1)}; HOLD conditional on the cited November statements (even side, running, polynomial size of Q, S₀ → C(t) > 0): the coverage estimate (V14); HOLD at model scope and outside the Wilson class: the gapped-jump and radiation controls. What failed: nothing in the source; V itself is neither proved nor refuted, no positive late-time constant exists, no strict weakening or equivalence is claimed or found, and in my own work one script crashed once (fixed and rerun). The first unproved step is (V23), a positive relative displacement of the prepared signal under bounded-budget spatial contrasts on the ordered tails (or enough norm loss in (V19)); it is a sufficient condition only. Under PLAN §3 rule 4 the input list changes and the target does not: V stays OPEN, K and S continue, R is not earned, no endpoint moves.
