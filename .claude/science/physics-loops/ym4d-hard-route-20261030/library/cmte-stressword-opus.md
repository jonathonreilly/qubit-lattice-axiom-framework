# Row 2221: the traceless stress component T₁₁ − T₂₂ as a second field in the gap chain

Committee bake-off probe. Written by Claude Opus 5.5 (high), laptop subagent, 2026-12-05. Checked by no one else.
Record read at `~/ym4d-lead/clone` commit `7eaa6890076d`; gap-chain sources at their last change `7302ba874107` (SHA-256 of all 17 files match the copies used on the Mac mini, see §7).
Credit: the YM4 Lean release is by Ethan Sussman and Levent Alpoge (with Claude and Codex). The gap chain (Stage 0, 2, 3, 3b) is the team's committed `lean/gapchain`. Row 2201 (Codex gpt-6.2-astra max, unchecked) treated the same field; I read its output (`library/cmte-stress-astra62.md`) after forming the plan below and say where we agree or differ.

Paths: LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`. Lean files of this row: `…/scratchpad/cmte-stressword-opus/R2221/StressWord.lean`, `R2221/Bridge.lean`, `R2221/Check.lean` (chain files, Lean 4.33.1) and `…/scratchpad/cmte-stressword-opus/R2221Signs.lean` (core Lean 4.36.0); Mac mini copies in `~/lean-replay/r2221/` (SHA-256 identical, §7).

## 0. Conventions

Lean indices 0, 1, 2 are the spatial axes 1, 2, 3; index 3 is `TimeAxis.timeIdx` (physical direction 4). CITED: release `YangMills/Construction/Continuum/TimeAxisAndTheReflectionOfTime.lean` L10 (`def timeIdx : Fin 4 := 3`).

The release's scalar field at spacing a is the bare plaquette sum
Φ_a(f)(U) = Σ_p E_p(U) f(x_p), E_p = 1 − ½ Re tr U_p, x_p the barycentre of p.
CITED: release `YangMills/Construction/InfiniteLattice/GaugeFieldsAndStates.lean` L44-63 and L87-89 (`ElementaryPlaquette`, `center`, `faceEnergy`, `smearedEnergy`); `Challenge.lean` L84-103 (`energy`, `smear`). There is no β factor and no a⁴ factor.

## 1. Definitions

**Plane coefficients.** With L = diag(1, −1, 0, 0), T₁₁ − T₂₂ = tr(L T) = Σ_{μ<ν} d_{μν} F_{μν}² with d_{μν} = L_{μμ} + L_{νν}. So d₁₃ = d₁₄ = +1, d₂₃ = d₂₄ = −1, d₁₂ = d₃₄ = 0. PROVED (one line: in T_μμ = Σ_λ F_μλ² − ¼F², the F² terms cancel in the difference, F₁₂² occurs in both). Kernel-checked table and symmetries: §7, `planeSign_*`.

**The lattice field.** For a real test h with compact support,
D_a(h)(U) = Σ_p d_p E_p(U) h(x_p),
the sum over unoriented elementary plaquettes p of the spacing-a lattice, d_p the coefficient of the plane of p. This is the release's own smearing with the plane weight d_p inserted. Lean: `GapChain.R2221.labelledEnergy true h`; `labelledEnergy false f` is the release's `smearedEnergy f` (lemma `labelledEnergy_false`). The temporal (electric) plaquettes E₁₄, E₂₄ enter through the planes (0,3), (1,3), which carry the same signs as the spatial planes (0,2), (1,2) (`planeSign_temporal_eq_spatial`).

This differs from row 2201's choice in one point: 2201 averages the four plaquettes of a clover around a site (corner average f̄_p). I keep the release's barycentre sampling, so that D_a and Φ_a share one sampling rule and the bridge of §4 is exact.

**Mixed positive-time words.** A labelled list is a finite family (b_j, f_j, c_j)_{j∈J}, with b_j ∈ {scalar, stress}, f_j a compactly supported test and c_j a real centring constant. Its word is
W = Π_j ( F_{b_j}(f_j) − c_j ),  F_scalar = Φ, F_stress = Z·D,
with Z a normalization (§6). The centring constants of the chain are the ν-means. A mixed positive-time word with the scalar has at least one factor of each label, with all supports at positive time and pairwise disjoint.

**WordFamily data (unit lattice).** PROVED in Lean (`translated_labelledEnergy_layerMarks`, `translated_labelledProduct_layerExpansion`, `labelled_word_family`), following Stage 3's scalar construction line by line:
- each plaquette p is read by the same centre-blind layer mark as in the scalar case (`faceEnergy_translated_layerMark`, LANE/lean/gapchain/GapChain/Stage3.lean L3893-3910): a spatial plaquette by `spatialFaceMark`, a temporal plaquette by `temporalFaceMark` (Stage3.lean L3729-3766). Only the coefficient changes, from f(x_p) to d_p f(x_p).
- the labels of the word family are the choices, per factor j, of either the centring term or one plaquette with barycentre in supp f_j; the coefficient of a label is the product of the chosen coefficients; the mark at a time layer is the product of the chosen plaquette marks at that layer (Stage 3's `combineTests`).
- the label set, coefficients, time anchor o, width w and the norm budget K = (Σ_labels |coefficient|)·2^{|J|} are chosen before the cube; for every cube Γ there is a `Stage3b.WordFamily` F with `F.cost x ≤ K` once w ≤ side, and the word in the joint chart, displaced by d time steps, equals `F.value x (o + d)`.

## 2. The time-reflection rule, including the temporal plaquettes

PROVED (my derivation; it agrees with row 2201's link computation). Lattice units a = 1 for brevity. Let r(x⃗, t) = (x⃗, −1 − t), the reflection in the link mirror t = −½. Its pullback on links is (r*U)_i(x) = U_i(rx) for spatial i, and (r*U)_4(x) = U_4(rx − e₄)⁻¹ (the link from x to x+e₄ goes to the link from rx to rx − e₄).

*Temporal plaquette.* Let p be the plaquette at y in plane (i,4), P(y;U) = U_i(y) U_4(y+e_i) U_i(y+e₄)⁻¹ U_4(y)⁻¹. Put w = r(y+e₄) = ry − e₄. Then
P(y; r*U) = U_i(ry) U_4(ry+e_i−e₄)⁻¹ U_i(ry−e₄)⁻¹ U_4(ry−e₄)
= U_i(w+e₄) U_4(w+e_i)⁻¹ U_i(w)⁻¹ U_4(w)
= U_4(w)⁻¹ P(w;U)⁻¹ U_4(w).
So tr P(y; r*U) = tr P(w;U)⁻¹ = conj tr P(w;U), and the real parts agree: E_p(r*U) = E_{p'}(U), where p' is the (i,4) plaquette at w. Its time span [−2−t, −1−t] is the reflection of [t, t+1]; its barycentre (w⃗ + ½e_i, −t − 3/2) = r(barycentre of p). The plane is unchanged.

*Spatial plaquette.* A plaquette at time t in plane (i,j) goes to the plaquette of the same plane and orientation at time −1−t; the holonomy is the same product of the same links, so the energy is equal; barycentres correspond under r.

Hence (r*) D_a(h) = D_a(h∘r) exactly: r permutes plaquettes, preserves each plane and so each d_p, and carries barycentres to barycentres. The same holds for the continuum reflection Θ(x⃗,t) = (x⃗,−t) combined with the one-step shift that the chain uses (Stage2.lean L171-200, `negativeMirror`, `translate_negativeMirror`). The field is reflection-even, as T₁₁ − T₂₂ should be (F_{i4} → −F_{i4} leaves F_{i4}² unchanged).

In the chain this rule is not a separate hypothesis. The chain reflects test functions, not plaquettes (`windowCovariance` uses `pushList TimeAxis.timeReflection`, Stage3.lean L6502-6506), and the release's covariance of smeared energies under lattice symmetries carries the plaquette map (used in Stage2.lean L317-329, `translated_pair`). §4 shows that the stress word is a scalar word at each cutoff, and that the bridge commutes with the reflection; so the release's reflection machinery applies verbatim.

*Exchange of axes 1 and 2.* The exchange maps a plaquette of plane (1,ρ) to one of plane (2,ρ) and fixes the planes 12 and 34; so D_a(h)∘s = −D_a(h∘s) exactly (kernel check of d_{s(μ)s(ν)} = −d_{μν}: `planeSign_swap`). In a state invariant under s (each ν_j is invariant under the hyperoctahedral group; CITED, row 1449, `library/prior/sa-ym4-lean-inputs-opus.md` L65), ⟨D_a(h)⟩ = 0 for s-symmetric h and ⟨D_a(h) Φ_a(f)⟩ = 0 for s-symmetric f and h. PROVED. Also Σ d_p over the six planes is 0 (`planeSign_sum`), so a constant shift of all plaquette energies does not enter D. The field does not mix with the identity in a symmetric scheme.

## 3. The word cost as the spatial volume grows, and as the spacing shrinks

**Volume.** PROVED (Lean statement `labelled_word_family`, §7). For a labelled list with compactly supported tests at a fixed spacing, the budget is
K = Π_j ( |c_j| + Σ_{p : x_p ∈ supp f_j} |w_j(p) f_j(x_p)| ) · 2^{|J|},  w_j(p) = 1 (scalar) or d_p (stress), |d_p| ≤ 1,
and K, the label set, the anchor and the width are all chosen before the cube. For every periodic cube of side at least the width, the family's cost is at most K. So the cost does not grow with the spatial volume. The two-window theorem for mixed words (`labelled_two_window`) then has exactly the shape of Stage 3b's `separated_periodic_covariance`: K·M·2e^{−rg} plus covarianceError(K,M,u,w,g,r)·√(1/side + thermal(side/2)), with K, M fixed before the cube.

Counter-check (ARGUED, not used): a zero-momentum field Σ_{x∈cube} D(x) would have about side³ labels, a budget of order side³, and an error term of order side³·side^{−1/2}, which diverges. Only local smearings fit the chain. All words of this row are local.

**Spacing.** At physical spacing a the unit-lattice test is f(a·), so the per-factor budget is about 2·(6 or 4)·a^{−4}‖f‖₁ (6 scalar planes, 4 nonzero stress planes), times the normalization Z of §6 for stress factors (Z ≈ 2β ∝ log(1/a)). The budget therefore grows like a^{−4}·log(1/a) per stress factor. This growth is harmless for the gap: the chain removes the prefactor at each cutoff before any limit (Stage2.lean L393-433, `oddGrid_ratio`, `cutoff_ratio`: log-convexity from reflection positivity turns C·e^{−mt} into the ratio bound with no C). §5 makes this uniform over vectors chosen after the cutoff (`uniform_prefactor_free_ratio`).

## 4. Bridge: at each fixed spacing a stress word is a scalar word

PROVED (Lean `stress_is_scalar_at_spacing`, §7; paper proof here). Let a > 0 and h be compactly supported.

(i) Distinct plaquettes have barycentres at sup-distance ≥ a/2. Write x_p = a(n + ½(e_l + e_h)), n ∈ ℤ⁴, l < h. If p, q share the axis pair, x_p − x_q = a(n − m) ≠ 0, so some coordinate differs by at least a. Otherwise some axis i lies in exactly one pair, and coordinate i differs by a(k ± ½), k ∈ ℤ, which is at least a/2 in absolute value.

(ii) Let ψ_c be a smooth bump equal to 1 at c and zero outside the closed sup-ball of radius a/4 about c. Put g = Σ_{p : x_p ∈ supp h} d_p h(x_p) ψ_{x_p}, a finite sum. By (i), g(x_q) = d_q h(x_q) for every plaquette q (for q outside the sum both sides vanish). Hence Φ_a(g) = Σ_q E_q g(x_q) = D_a(h). g is smooth, compactly supported, and supported within a/4 of supp h.

Consequences.
- *Translation.* Translating h by an integer number of time steps translates the barycentre set onto itself and keeps each d_p, so the translated g serves for the translated h.
- *Reflection.* The continuum time reflection Θ maps barycentres to barycentres (spatial plaquettes have x₄ ∈ aℤ, temporal ones x₄ ∈ a(ℤ+½)) and fixes each plane; so g∘Θ serves for h∘Θ. With §2 this is the reflection rule in the chain's own terms.
- *Words.* A positive-time mixed word Π(Φ(f_i) − c_i)·Π(Z D(h_k) − c_k) at spacing a equals the scalar word Π(Φ(f_i) − c_i)·Π(Φ(Z g_k) − c_k). If all tests have pairwise distances > a/2 and time supports at least 2δ + a/4 above the mirror, the bridged tuple is a release `SepTuple` (C¹, compact, pairwise disjoint supports) and the vector is in `PositiveSpan` with `SupportedAbove δ`. (Paper; the Lean bridge proves the test identity, the C¹ and compact-support properties and the a/4 support bound; the assembly into a `PositiveSpan` element is not formalized.)

So, at each cutoff, the finite-volume input and every lattice step of the consumer already cover all mixed scalar–stress words. The gap chain needs no new lattice estimate for this field. What the field needs is in the continuum (§6). Row 2201 did not use this bridge; it built separate word families. Its families agree with §1 in substance (2201's `separated` family is Stage 3b's).

## 5. The consumer at the good cutoffs, for vectors chosen after the cutoff

The committed `ExpClusters` (Stage0.lean L226-231, definition at L228) has the order ∀Z ∃ᶠj ∃C. A bridged stress vector depends on the cutoff, so that order is not enough. The proof of `expClusters_of_seeded_pairWindows` (Stage3.lean L7567-7581) in fact fixes the good cutoffs first (those where the Pfaffian seed holds) and then treats every Z. PROVED in Lean (`uniform_prefactor_free_ratio`, §7):

> on the good calibrated cutoffs j (frequently), for every Z ∈ PositiveSpan and δ > 0 with SupportedAbove δ Z and mesh_j ≤ δ, and all s, d,
> U_j(Z, t_{s+d}) ≤ exp(−gapRate(ℓ)·(t_{s+d} − t_s)) · U_j(Z, t_s),  t_n = (2n+1)·mesh_j,
> where U_j is the reflected truncated autocorrelation `latticeU (ν j)`.

The constant of Stage 3b's window estimate, which grows with the word cost, does not appear. Then (`moving_vector_grid_bound`, `moving_vector_bound`): for any sequence Z_j of positive-time vectors with a common margin δ, if U_j(Z_j, t) → u(t) for every t ≥ 0, then u(t_k,n) ≤ e^{−m(t_k,n − a_k)}u(a_k) on every coarse odd grid, and, if u is continuous, u(t) ≤ e^{−m t}u(0) for all t ≥ 0, m = gapRate(ℓ). The convergence hypothesis is exactly the missing continuum input (C1 in §6) for the bridged, normalized mixed vectors.

What the consumer still needs after this: an OS reconstruction for the scalar-plus-stress family in which u(t) = ⟨v, e^{−tH}v⟩ − |⟨Ω,v⟩|² for the vector v of the word, with such vectors dense in the enlarged physical space. Given that, Stage 2's completion argument (Stage2.lean L563-613) gives HasMassGap on the enlarged space word for word. The release's reconstruction is typed on scalar `SepTuple` functionals (`TupleFunctional`), so this needs a labelled version (Lean infrastructure, and continuum input C6).

## 6. Normalization, the limiting reflected norm, and the continuum inputs

### 6a. The release's normalization gives zero limiting reflected norm (item 4)

ARGUED (perturbative, leading order; not a proof). Wilson SU(2) has β = 4/g². For smooth links U_p = exp(i a² g F_p + …) with canonical F = F^c σ^c/2, so E_p = 1 − ½ tr U_p = (a⁴g²/8) Σ_c (F^c_p)² + O(a⁵). Summing with the barycentre weights,
D_a(h) = (g²/8) ∫ h (T₁₁ − T₂₂) + (lattice corrections),
with T the canonical stress tensor, whose normalization is fixed (it is conserved; no anomalous dimension). The release's export gives β_j/(K_j log L) → 11/(3π²) (CITED, Stage0.lean L309, the β-slope clause of `FixedObservableWitnesses`), so g_j² = 4/β_j → 0. If the continuum stress two-point function exists, the reflected norm of the bare field behaves like (g_j⁴/64)·Q_T(h) → 0. **So in the release's own (bare) normalization the field has zero limiting reflected norm: its words give only the zero vector of the OS space.** This is the item-4 outcome for the bare field.

The field to use is T^R_j(h) = Z_j D_{a_j}(h) with Z_j = 2β_j·(1 + O(g_j²)), the O(g²) factor fixed by the translation Ward identity. Leading-order check: 2β·(g²/8) = 1. This agrees with row 2201's bare trial z_D = 2βZ₃. The Lean work is not affected by the normalization: Z_j multiplies the test (Z_j h is again a test), and the ratio bound of §5 has no prefactor. So the Lean work did not stop; item 4 for the Ward-normalized field is open (6c, C4).

Consistency check of the scalar (ARGUED): the same expansion gives Φ_a(f) = (g²/8)∫f F² + …, and the trace anomaly is θ = (β(g)/2g)F² = −(b₀g²/2)F² at leading order, so the bare scalar is proportional to θ, which needs no renormalization at leading order. This is consistent with the release's S₂(X₂) > 0 (CITED, Stage0.lean L318). The scalar and the stress field thus need different normalizations: none for Φ, a logarithmically divergent Z for D.

### 6b. Finite-cutoff reflected norm

ARGUED. At each cutoff, reflection positivity of ν_j (CITED: row 1449, `library/prior/sa-ym4-lean-inputs-opus.md` L65, reflection positivity across every axial half-integer plane) gives ⟨Θ(W)W⟩_{ν_j} ≥ 0 for every positive-time word, including bridged stress words (by §4 they are release scalar words). Strict positivity at a fixed cutoff for a nonconstant centred D(h) should follow from injectivity of the Wilson transfer operator (its character coefficients are positive for β > 0); I did not write this out. Row 2201 shows (its §"sign of the finite norm") that reflection positivity alone gives no strict lower bound and that at β = 0 the norm reduces to the squared mean. Strict positivity at fixed cutoff would not decide the limit anyway.

### 6c. Continuum inputs the extension needs

The consumer for the enlarged family needs the following, for the calibrated states ν_j of the release witness (L, M, g₀, K, ν, S), along the release's subsequence K_j or a further subsequence of it (the scalar limits survive passing to a subsequence).

| # | Input | Release (row 1449) | OpenAI construction (row 2062) |
|---|---|---|---|
| C1 | Joint limits: for every finite separated positive-time list of scalar tests f_i and stress tests h_k, the centred mixed moments of (Φ_{a_j}(f_i), Z_j D_{a_j}(h_k)) in ν_j converge. In particular U_j(Z_j, t) → u(t) for the bridged vectors of §5. | **Missing.** Only the bare scalar smeared energy is exported; Wilson loops and other observables are not asserted (`sa-ym4-lean-inputs-opus.md` L38, L46). | **Missing for this sequence.** OpenAI's field labels include gauge-invariant curvature polynomials graded by degree (`gap-e2-read-luna.md` §(iii)), so degree-4 stress components exist as labels there. But its limits take the mesh first at fixed volume, with its own couplings and subsequences, and the infinite-volume limit is a phase mixture (§(ii)). Nothing ties them to the release's ν_j or K_j. Row 2208 lists the ports needed (P1, P2, P4). |
| C2 | Uniform bounds on the normalized mixed moments on separated tests, uniform in j, with test-seminorm control (gives C1 by a diagonal argument on a further subsequence, and continuity in t). | **Missing.** | Not established by our reading (internal to OpenAI's construction; not read). |
| C3 | Continuity of the limit u in t (for `moving_vector_bound`). | Missing (follows from C2). | Not established by our reading. |
| C4 | A nonzero limiting reflected norm: some positive-time h with lim Q_j(h) > 0 for the Ward-normalized field. | **Missing.** | **Missing as read.** Row 2062 records a nonzero two-point function only for the centred stress *trace* (§(iii)); nothing is recorded for the traceless components. |
| C5 | Normalization Z_j fixed by the translation Ward identity (the integrated stress flux generates translations of scalar probes). | **Missing** (no stress tensor in the release). | **Not established by our reading.** Row 2062 does not record a Ward identity; its OPE coefficients are not matched to perturbation theory (§(iv)). Row 2208 reports that Jaffe-Witten ask for short-distance agreement with a stress tensor. |
| C6 | Reflection positivity of the joint limit, and a reconstruction for the labelled family. | RP: **supplied given C1** (lattice RP of ν_j, row 1449 L65; bridged words are scalar words). Reconstruction: the release's is for scalar tuple functionals only; a labelled version is **missing** (Lean infrastructure). | Component Wightman theories exist per phase (§(ii)); not on this sequence. |
| C7 | Hypercubic-to-O(4) restoration: the (1,2) rotation by 45° carries T₁₁ − T₂₂ to ±2T₁₂. | Missing. | O(4)/Poincaré covariance per component (§(ii)); not on this sequence. Later work per the brief. |

No item of C1-C5 is supplied by either construction for the release's sequence. The first one that the extension needs is C1 (with C2 as the natural route to it).

## 7. Lean

### 7a. Files, toolchains, build

| File | Toolchain | SHA-256 |
|---|---|---|
| `R2221/StressWord.lean` (imports `GapChain.Stage2`, `GapChain.Stage3b`) | Lean 4.33.1, Mathlib 0df444a3, release fixture | `e8478c405c3d6bd383f3bcf233cbe96c9184d0d90420d770a4a2313902677ef3` |
| `R2221/Bridge.lean` (imports `R2221.StressWord`) | same | `ce7bf0cb3b4db3ec1d85336eb22919428fd6b3a6145454a66f1a7131710dcc30` |
| `R2221/Check.lean` (imports `R2221.Bridge`; `#check` and `#print axioms` only) | same | `67c48316adb6bf627de26b1d657bf4274118359fe24eb6d497fcf2869b55abc9` |
| `R2221Signs.lean` (core only) | Lean 4.36.0, commit 611c117bfaf7 | `6db10dd637f4a6a4b2af59f6f5c0d185a30e19611024035f048d24dccbfcb663` |

Oleans: StressWord `97a9c4b5f7f63b6afd9b94eeffc5060f5b50b051a5a36e75c32a8cb8353bfe3c`, Bridge `c51b7505ccd37a2ed7702ced2fb0af500ad339d3bc8571069f8288fef27f9998`, Check `202cbb12ba32f16f4e76f4cc8097b8c66cfd34ff054eff392f6d25096041658c`.

Build recipe (row 1691's, as plain `lean` calls): the 4.33.1 toolchain binary, `-j1 -M 12000 -o <olean> -i <ilean>`, LEAN_PATH = this row's build directory + the release fixture's `.lake/build/lib/lean` + the Mathlib package directories. Every gap-chain module (SequenceLemma, Stage0, Stage2, Stage3, Stage3b and their imports) was rebuilt from sources whose SHA-256 match the clone; then the three R2221 modules. Every module exited 0; error lines: 0. One linter warning (StressWord.lean L191, unused simp argument `Finset.sum_coe_sort`) and `push_neg` deprecation warnings in Bridge.lean. No `sorry`, no `native_decide`, no new axioms.

Measurements (real s / max RSS / peak footprint): SequenceLemma 28.6 / 2.97 GB / 0.48 GB; Stage0 154 / 5.54 / 1.25; Stage2 155 / 5.67 / 1.28; Stage3 226 / 6.14 / 3.95; Stage3b 123 / 6.42 / 1.33; StressWord 125 / 6.28 / 1.25; Bridge 120 / 6.17 / 1.25; Check 112 / 6.19 / 1.23. Free memory stayed between 50% and 68% (watchdog log, kills: 0). Rebuilt Stage 3b axioms match RECEIPT-3b (`pairWindowEstimate`, `expClusters_of_kappaSeed`, `separated_periodic_covariance`: [propext, Classical.choice, Quot.sound]).

Deviations, reported plainly:
- The first Stage 3b compile under `-M 6000` aborted (rc 134, `lean::memory_exception … at 'interpreter'`) with max RSS 6.42 GB, mostly mapped oleans (footprint 1.03 GB). I raised the cap to `-M 12000` for chain modules and ran a watchdog that kills Lean below 25% free memory. The appendix's `-M 4000` applies to the plain 4.36.0 job, which used it.
- I ran the small 4.36.0 sign-table job (0.17 s user) once while the chain build was running. The chain-build rule says no other Lean job should run. It was rerun alone at the end (output below is from that rerun, with 59% free memory and no other Lean process).

### 7b. Verbatim `#print axioms`

Core Lean 4.36.0 (`R2221Signs.lean`, the sign table d_{μν} over `Fin 4` by `decide`):
```
'table' depends on axioms: [propext]
'swap_odd' depends on axioms: [propext]
'symm' depends on axioms: [propext]
'sum_zero' depends on axioms: [propext]
'fix01' depends on axioms: [propext]
```

Chain, Lean 4.33.1 (`StressWord.lean`, `Bridge.lean`):
```
'GapChain.R2221.planeSign_table' depends on axioms: [propext]
'GapChain.R2221.planeSign_swap' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.planeSign_comm' depends on axioms: [propext]
'GapChain.R2221.planeSign_sum' depends on axioms: [propext]
'GapChain.R2221.planeSign_temporal_eq_spatial' depends on axioms: [propext]
'GapChain.R2221.planeSign_bound' depends on axioms: [propext]
'GapChain.R2221.abs_planeWeight_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.labelledEnergy_false' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.smearedEnergy_eq_stress_of_interpolates' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.translated_labelledEnergy_layerMarks' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.translated_labelledProduct_layerExpansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.labelled_word_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.labelled_two_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.uniform_prefactor_free_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.moving_vector_grid_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.moving_vector_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.axisCount_bound' does not depend on any axioms
'GapChain.R2221.axes_of_axisCount' does not depend on any axioms
'GapChain.R2221.center_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.center_sep' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.dist_center_ge' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.stress_is_scalar_at_spacing' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`Check.lean` (a control and the main statements re-checked in a downstream module):
```
'GapChain.massGap_of_mNeutral' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'GapChain.Stage3b.expClusters_of_kappaSeed' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.stress_is_scalar_at_spacing' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.uniform_prefactor_free_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.labelled_two_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.R2221.moving_vector_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```
The first line is a control: `massGap_of_mNeutral` is a committed theorem known to carry `sorryAx` (an older route, not used here). Its appearance shows that `#print axioms` in this build does report `sorryAx` when present. No R2221 theorem uses it.

### 7c. The statements the kernel checked (from `#check`, verbatim up to line breaks)

**Mixed word family, budget fixed before the cube.**
```
labelled_word_family : ∀ {J : Type} [Fintype J] (b : J → Bool) (f : J → RealValued),
  (∀ i, HasCompactSupport (f i)) → ∀ (center : J → ℝ),
  ∃ I x x_1 o w K, 0 ≤ K ∧ ∀ (Γ : CubicPeriodSublattice), ∃ F,
    (w ≤ Γ.side → F.cost x_1 ≤ K) ∧
    ∀ (E : Fin Γ.side ≃ ZMod Γ.side), (∀ t, E (finRotate Γ.side t) = E t + 1) → (∀ t, E t = ↑↑t) →
      ∀ (d : ℕ) (z : Stage3.JointSlice (fun _ => Γ.side) (Fin Γ.side)),
        ↑(labelledMonomial Γ E b f center ↑d z) = F.value x_1 (↑o + ↑d) z
```
Here `b j = true` marks a stress factor, `false` a scalar factor; `F` is a `Stage3b.WordFamily`.

**Mixed two-window bound (extension of Stage 3b's `separated_periodic_covariance`).**
```
labelled_two_window : ∀ {JX JY} [Fintype JX] [Fintype JY] (bX fX) (_ : ∀ j, HasCompactSupport (fX j)) (cX)
  (bY fY) (_ : ∀ j, HasCompactSupport (fY j)) (cY),
  ∃ oX oY u w K M, 0 ≤ K ∧ 0 ≤ M ∧
    ∀ {β} (hβ : 0 < β) Γ E, (∀ t, E (finRotate Γ.side t) = E t + 1) → (∀ t, E t = ↑↑t) →
    ∀ d g, oY + ↑d = oX + ↑(u + g) → ∀ {r}, 0 < r → ↑r ≤ (Stage3b.spectrum hβ Γ).gap →
      4 * (u + g + w + 1) + 6 ≤ Γ.side → (Stage3b.spectrum hβ Γ).thermal (Γ.side / 2) ≤ 1 →
      ‖periodicMean Γ β (X·Y_d) − periodicMean Γ β X · periodicMean Γ β Y_d‖
        ≤ K * M * (2 * exp (−r * g)) + covarianceError K M u w g r * √(1 / side + thermal (side / 2))
```
with X = `labelledMonomial Γ E bX fX cX 0`, Y_d = `labelledMonomial Γ E bY fY cY ↑d` (the full verbatim form is in `logs/R2221.Check.out` on the Mini and in the `#check` output reproduced in the session transcript).

**Bridge.**
```
stress_is_scalar_at_spacing : ∀ {a : ℝ}, 0 < a → ∀ (h : RealValued), HasCompactSupport h →
  ∃ g, IsC1c g ∧ (∀ x ∈ tsupport g, ∃ y ∈ tsupport h, dist x y ≤ a / 4) ∧
    ∀ (U : GaugeField a), smearedEnergy g U = labelledEnergy true h U
```

**Consumer at the good cutoffs, uniform over vectors.**
```
uniform_prefactor_free_ratio : IsAdmissibleBlockingFactor L → Inputs L M g₀ K ν S →
  ∀ {ℓ}, KappaSeedAlong L M g₀ ℓ K →
  ∃ᶠ j in atTop, ∀ (Z : PositiveSpan) (δ : ℝ), 0 < δ → SupportedAbove δ ↑Z → mesh L K j ≤ δ →
    ∀ s d, latticeU (ν j) Z (oddTime (mesh L K j) (s + d))
      ≤ exp (−gapRate ℓ * (oddTime (mesh L K j) (s + d) − oddTime (mesh L K j) s))
        * latticeU (ν j) Z (oddTime (mesh L K j) s)
```
```
moving_vector_bound : IsAdmissibleBlockingFactor L → Inputs L M g₀ K ν S →
  ∀ {ℓ}, KappaSeedAlong L M g₀ ℓ K →
  ∀ (Zs : ℕ → PositiveSpan) {δ}, 0 < δ → (∀ j, SupportedAbove δ ↑(Zs j)) →
  ∀ (u : ℝ → ℝ), (∀ t, 0 ≤ t → Tendsto (fun j => latticeU (ν j) (Zs j) t) atTop (𝓝 (u t))) →
    Continuous u → ∀ {t}, 0 ≤ t → u t ≤ exp (−gapRate ℓ * t) * u 0
```
`Inputs` and `KappaSeedAlong` are the committed Stage 0 hypotheses (the release export and the open finite-volume seed); this row adds no hypothesis.

### 7d. What the Lean work does not do

- It does not conclude `HasMassGap` for an enlarged scalar-plus-stress family. That needs C1 (as the convergence hypothesis of `moving_vector_bound`) and a labelled OS reconstruction (C6). Neither exists in the release.
- The assembly of bridged stress words into a release `PositiveSpan` element with `SupportedAbove δ` (§4, "Words") is on paper only. The Lean bridge gives the per-factor test identity, C¹ and compact support, and the a/4 support bound.
- The reflection rule of §2 is a paper proof. The Lean bridge makes it unnecessary inside the chain, because bridged words are scalar words and the chain reflects tests.

## 8. What remains open

In order of need for the enlarged gap theorem:
1. **C1, joint convergence** of the Ward-normalized mixed moments along the release's calibrated subsequence (or a further subsequence), for separated positive-time scalar and stress tests. The natural route is C2 (uniform-in-j bounds on separated tests, with test-seminorm control), then a diagonal argument. First unproved step. Neither the release nor OpenAI's construction supplies it for this sequence.
2. **C4, a nonzero limiting reflected norm** for the Ward-normalized field. In the bare normalization the norm tends to 0 (ARGUED, §6a), so the bare field gives only the zero vector.
3. **C5, the Ward normalization** Z_j = 2β_j(1 + O(g_j²)) (leading order ARGUED in §6a; agrees with row 2201's z_D = 2βZ₃). Not proved.
4. **C6, a labelled OS reconstruction** in Lean, so that Stage 2's completion argument (Stage2.lean L563-613) gives `HasMassGap` on the enlarged space.
5. Lean assembly of bridged words into `PositiveSpan` (paper only, §4).
6. Strict positivity of the finite-cutoff reflected norm (ARGUED only, §6b; it would not decide the limit).
7. C7, the 45° test for O(4): T₁₁ − T₂₂ must go to ±2T₁₂. Later work per the brief.

Item 4 of the brief: the field passes the reflection rule (PROVED, §2). Its bare normalization has zero limiting reflected norm (ARGUED, §6a). The Ward-normalized field's limiting norm is unknown (C4). The Lean work did not depend on the normalization, so it was not stopped.

RESULT: PROVED in the Lean 4.33.1 kernel against the committed gap chain and the release (axioms propext, Classical.choice, Quot.sound; no sorryAx): the stress field T₁₁ − T₂₂ (lattice E₁₃ + E₁₄ − E₂₃ − E₂₄ at barycentres) and its mixed words with the scalar are Stage 3b WordFamily data with a norm budget fixed before the cube, so the cost does not grow with the spatial volume (`labelled_word_family`); the two-window periodic covariance bound holds for mixed words with the same shape as Stage 3b's (`labelled_two_window`); at each spacing the stress field equals a release scalar smeared energy with a C¹_c test (`stress_is_scalar_at_spacing`), so the existing finite-volume input covers all mixed words; on the good cutoffs the prefactor-free ratio holds uniformly over vectors chosen after the cutoff, and any limit u of such ratios, if continuous, satisfies u(t) ≤ e^{−m t}u(0) (`uniform_prefactor_free_ratio`, `moving_vector_bound`). The plane-sign table is also checked in core Lean 4.36.0 by decide (axioms: propext). PROVED on paper: the time-reflection rule for temporal and spatial plaquettes; the field is reflection-even and odd under exchange of axes 1 and 2. ARGUED: in the release's bare normalization the field has zero limiting reflected norm (about g_j⁴ → 0), and the Ward normalization is Z_j ≈ 2β_j. FAILED or not done: no HasMassGap for the enlarged family; neither the release nor OpenAI's construction supplies C1-C5 for the release's sequence. FIRST UNPROVED STEP: C1, joint convergence of the Ward-normalized mixed scalar-stress moments along the release's calibrated subsequence (via uniform bounds C2), then C4 (a nonzero limiting reflected norm) and a labelled OS reconstruction.
