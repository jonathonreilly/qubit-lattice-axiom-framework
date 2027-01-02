## Repo search

CHECKED (Codex, row 2348). The checkout is pinned to `d8446d5cb649b2e10fe48e3f16a52c241c8debbe`. The target-specific prior digest is absent. FINISH.md assigns the implementation to row 2344 and its statement check to row 2348. This is research text and grants no status.

CITED / CHECKED (Codex). The lead's November 8 digest, lines 13–49 and 380–399, concerns older routes. On PR 10114 I read `MASS_GAP_LOCAL_BLOCK_ASTRA.md` lines 106–154. Its one-step centred Wilson-loop correlation bound has the same blob on PR 10133. On main (`8b11ae2bb`), `research/ym4d/library/ph1.md` lines 278–311 bounds inverse-power decay above a plateau, and `cl1.md` lines 268–277 proves density of separated tensors. None gives the pressure entrance or its Lean consumer. A filename check of main and the four named PR refs returned no row-2344 modules or row-2348 report. The open registry lists other seed attacks but no owner of this statement check. The direct sources are Claude Fable’s row 2344, Claude Opus’s row 2214 (§2), the row 2080 contraction checked at 2206, and the committed Wilson, CubicSeed and Offset modules. I used those sources. Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, supply the finite model and the fixed-observable release.

## Definitions

| Definition | Verdict | Comparison checked by Codex |
|---|---|---|
| Wilson group, links and measure | FAITHFUL | `Wilson.lean` 35, 54–67, 97–110. The fibres are complex two-by-two special unitary matrices. Each positive link has one independent variable with Haar measure normalized on the whole group. `Measure.pi` takes their product. `finRotate` steps each periodic coordinate and a reverse link contributes the inverse. |
| Plaquette action, density and partition function | FAITHFUL | `Wilson.lean` 112–161. Swapping the two directions inverts the boundary word and preserves its real half-trace. The equivalence at 132–142 pairs the two orders. Thus `action_eq_geometric` counts exactly the six planes per site. Exponentiating the sum gives one factor exp[−β(1 − Re tr Uₚ/2)] per face. The integral has no twist, insertion or division by Z. The Haar measure itself has mass one. The outline at 240–278 and 6844–6850 gives this same distinction between Z and the Gibbs probability. |
| `Phi2` | FAITHFUL | `SeedStatement.lean` 24–28 uses the same β for both cubes, doubles all four periods and multiplies only the first logarithm by 16. Thus Φ₂ = 16 d₂ and the threshold corresponds to d₂ ≤ 1/1600 (row 2214 lines 10–12, 54–57). `CubicSeed.lean` 143–151 identifies the old defect at q = 2. `Wilson.partition_pos` at 284–285 and integrability at 172–174 apply even off the physical parameter range. |
| `betaAt` and the side | FAITHFUL | `Stage0.lean` 150–151 and release `Formulation/ReferenceCoupling.lean` 15, 80–82, 162–163 define the inverse square of the infimum of the positive bare couplings attaining the fixed bump response. The release proves it is a least positive root on a tail. Here g₀ sets the physical target, while the bare root determines β. Both test volumes use that one calibration. With mesh L⁻ᵏ, physical side r has exactly D = r Lᵏ links per coordinate (`PeriodicLattices.lean` 6–7, outline 32521–32538). M indexes the calibration torus of physical side 2 Lᴹ. R-E tests general integer-sided Wilson cubes and does not impose the separate P4 account-volume restriction. |
| `entranceSet` | FAITHFUL | `SeedStatement.lean` 30–33, row 2214 lines 117–120. The closed inequality has real right side 1/100 and cutoff index k in ℕ. Both partition functions see the same `betaAt L M k g₀`. At a cutoff without a positive root the total definition still returns a value. For example, an empty root set gives infimum zero, inverse zero, Z = 1 and defect zero. This is a conditional edge case, not a finding that an admitted cutoff has an empty root set. |
| `SeedSA` | FAITHFUL | `SeedStatement.lean` 35–37 uses infinitude of the preceding set for fixed L,M,g₀,r. On ℕ this means that for every lower bound there is a passing index above it. A finite prefix cannot establish it. r ≥ 1 is imposed by the consumer. A proof for one fixed admissible r would suffice. |

CHECKED (Codex). The outline’s index points to chunks 01, 06 and 30 for these conventions. CA-I 3208–3222 leaves the gap and vacuum uniqueness open. CA-I 56632–56639 expressly limits its first-passage assertion. The pinned release’s fixed-observable root theorem, not that passage, supplies the calibration used here. Both assigned TeX files were fetched once at `31a47c543775`.

## Theorems and the consumer

**CHECKED (Codex) — FAITHFUL for the requested seed-to-gap theorem.** Compare `SeedConsumer.lean` 133–164 with `Offset.lean` 701–716, 748–773 and the release’s `Formulation/FixedObservableContinuum.lean` 58–64. There exists a threshold L₀. For each odd L ≥ L₀ the construction chooses M ∈ ℕ⁺ and δ > 0 with reference side ≥ 8. On a common tail all 0 < g₀ < δ have their least positive roots. For each such g₀ and each fixed integer r ≥ 1, infinitude of Aᵣ gives six witnesses K,v,ν,S,X₂,X₄. The choices of M and δ precede r. The six witnesses may depend on r and on its passing cutoffs. This quantifies over the construction’s supplied M and interval. Side ≥ 8 and a root in isolation do not license an arbitrary externally chosen M. Offset already selects L₀ ≥ 13 in its proof, so taking its maximum with 3 costs no blocking factors.

**CHECKED (Codex) — FAITHFUL for the conclusion.** K takes values in the positive naturals and is strictly increasing. Every K j is in the *original* Aᵣ. The very same S in `FixedObservableWitnesses` appears in both final conjuncts. Their positive-semidefiniteness witnesses prove the same proposition and agree by proof irrelevance. `Stage0.lean` 296–333 identifies the full witness predicate with the release export by definitional equality, including the two coupling limits, correlation and moment limits, nonzero tests, growth, symmetries, OS positivity and component clauses. On the OS completion of positive-time separated action-density tensors, every ψ orthogonal to the vacuum satisfies ‖T(t)ψ‖ ≤ exp(−mt)‖ψ‖ for all t ≥ 0. Every vector fixed by all T(t) is a scalar multiple of that vacuum. The fixed purity-test side is ℓ = 32768 r. The separate torus sequence indexed by v grows to infinity. The rate is m = (2/ℓ) log(2¹⁸/5041) > 0. These are exactly Offset’s predicates and rate (`Stage0.lean` 176–185, 243–246). The result has the observable-sector scope of Offset.

**CHECKED (Codex) — FAITHFUL WITH NARROWER SCOPE for the inclusion in literal R-E.** Row 2214 line 119 also concludes Aᵣ ⊆ passingCutoffs(ℓ). At a single cutoff, `passing_of_entrance` requires βₖ > 0 and r Lᵏ ≥ 3. For example k = 0, r = 1 violates the size premise. This does not prove that the purity test fails there. The corrected statement is that there exists N with Aᵣ ∩ [N,∞) ⊆ passingCutoffs(ℓ). Take N = max(k₀,1), with k₀ the common late-root threshold. At k ≥ N the root is positive and r Lᵏ ≥ L ≥ 3. Removing the finitely many smaller indices preserves infinitude. Offset can select its own cutoffs from this smaller infinite set. The truth of the stronger inclusion at the excluded indices is **not decided** by this proof.

| Declarations or prose step | Verdict and evidence checked by Codex |
|---|---|
| `BoxSpectrum.drop`, `TorusData.G`, `FourAxis` | FAITHFUL for log trace, one-axis drop and the four single-axis hypotheses. `SeedContraction.lean` 94–102, 188–214, 324–365. The physical trace comparison uses periods ≥ 3. `TorusData.fourAxis` supplies all eight fields, using time–space exchange to obtain the three spatial cases. |
| Step S and Step W | FAITHFUL. `purity_add`, `purity_finite`, `purity_step`, `drop_eq`, `drop_real`, `drop_nonneg` and `drop_contract` give the power-sum and logarithm bounds with threshold 1/12 and coefficient 11/20. `four_step_arith` and `FourAxis.nonneg/contract` give 0 ≤ A and A(2x) ≤ 70 A(x)² at A(x) ≤ 1/100, on rectangles with every period ≥ 3. The pure arithmetic helper bounds match what their callers use. `SeedContraction.lean` 33–182, 218–316. |
| Transfer to cubes and P1 | FAITHFUL for `G_swap_x/y/z`, `fourAxis`, `phi_eq_G`, `phi_nonneg`, `phi_double`, `phiQ_double` and `phiQ_dyadic`. `phi_iter` is FAITHFUL WITH NARROWER SCOPE relative to row 2214 line 47. It gives the uniform bound (7/10)^(2ᵏ)/70 after replacing the actual initial defect by its allowed maximum. FAITHFUL WITH NARROWER SCOPE for `phiQ512_of_phi` and `cubicDefect_of_Phi2` as P1. Six doublings give T = 64D and nine ratio doublings give Q = 512. The telescope gives [(16⁹−1)/15](7/10)⁶⁴/70 ≤ 511·3/20. General Q and arbitrary T ≥ 64D are outside the formal statement. The Wilson application uses one isotropic β > 0. Row 2214 also discusses orientation-dependent couplings, which would need separate four-axis input. `SeedContraction.lean` 327–438, `SeedConsumer.lean` 58–63. |
| `phi_eq_Phi2`, `Phi2_eq_cubicDefect`, `Phi2_nonneg` | FAITHFUL at the stated domains. The Wilson-to-spectral bridge and nonnegativity use β > 0 and D ≥ 3. Equality to the old Wilson defect is algebraic for all β,D. For D < 3 the local definition still sums over site and plane labels, outside the release’s valid-box identification. The abstract contraction uses the positive-coupling Wilson bridge here. `SeedConsumer.lean` 41–56, `Assembly.lean` 21–38, `CubicSeed.lean` 133–151. |
| P2–P4 | CHECKED, outside the consumer. Their CUB threshold with Q = 256, rounding for unaligned sides, and the account’s restricted volume ladder have no row-2344 theorem. R-E fixes D = r Lᵏ, T = 64D and Q = 512 directly (row 2214 lines 69–109, 117–125). |
| P5, P6, `exp_three_tenths`, `purity_of_cubicDefect` | FAITHFUL for the positive-coupling SU(2) cubes used in R-E. The inequality 511 log(1+θ) ≤ Φ₅₁₂ and the full-to-neutral bound control the short neutral moment by exp(3/20). The long moment is ≥ 1. The squared exponential is ≤ 625/457, so the *lower* purity bound is 457/625. The time is u = n on side 512n for every such Γ. Applying this with n = 64 r Lᵏ gives Γ.side = ℓ Lᵏ. 1024 divides ℓ with exact quotient 32r, and 4 divides Γ.side. `CubicDefect.lean` 52–58, `CubicSeed.lean` 106–129, `Purity.lean` 24–34, 41–70, `SeedConsumer.lean` 65–128, 162–164. |
| P7, `passing_of_entrance`, `su2_fixed_observable_gap_of_seed` | FAITHFUL WITH NARROWER SCOPE for the one-cutoff intermediate claim and FAITHFUL for the conditional witness conclusion, as above. Infinitude here concerns original k, before K is chosen. `PurIo.lean` 389–421 and `Offset.lean` 707–723, 772–773 select cutoffs in a supplied infinite set. No intersection of two merely infinite sets is assumed infinite. `SeedCheck.lean` only requests diagnostics. |

## Domain and open premises

- **CHECKED (Codex).** Two sentences in row 2344 §5 need qualification. Line 180 includes L in a parity-free claim. The release's outer quantifier explicitly requires **odd L**. This is inherited by Offset and R-E. Every positive r is allowed, including odd r, and D has the parity imposed by r Lᵏ. Line 177 describes only numerical real divisors. The proof also divides by spectral quantities, the inverse squared coupling occurs in βₖ, and the conclusion divides by ℓ. All are controlled on the part of the family consumed.
- **CHECKED (Codex).** Both Z’s are positive. A spectral trace weight is positive because its top is positive and its thermal sum is nonnegative (`TheoremS.lean` 318–337, 359–360). In `drop_real`, S₁,S₂,S₄ ≥ 1 and 1−y > 0 (`SeedContraction.lean` 107–115, 149–158). In P5 the short neutral moment is ≥ 1 by the vacuum slot, and the transfer norm is positive. Thus neither its square nor the underlying complex trace denominator vanishes. At the selected cutoffs the bare coupling is positive, K j ≥ 1 and L ≥ 3, so the inverse square and the witness divisor (K j) log L are valid. Positivity of r gives ℓ > 0.
- **CHECKED (Codex).** ℕ multiplication and exponentiation produce exact sides. `Nat.mul_div_cancel_left` at `SeedConsumer.lean` 85–90 proves the exact quotient by 512. The telescope subtracts 1 from a **real** power of 16, and `thermal_le_phiQ` subtracts 1 after casting q to ℝ. The proof removes a finite *set* of indices. The physical input side is the integer r, so its natural-number representation covers every integer r ≥ 1. Its size estimate uses k ≠ 0, without natural subtraction. The integer mesh exponent and the casts of positive cutoffs agree with the release definitions.
- **PROVED (written nonvacuity checks).** For any threshold L₀, 2L₀+13 is an eligible odd L. The construction supplies a positive M and δ and a uniform late-root threshold before the seed premise. Then g₀ = δ/2 is eligible and r = 1 meets the side hypothesis. Arbitrarily late positive indices exist, and their roots make βₖ positive. These parameter ranges are nonempty. If one removed the r ≥ 1 guard, r = 0 would make both site sets empty at every k. The empty face sum would give Z = 1 and a trivial raw seed. The stated theorem excludes this case. For the abstract contraction, a single level of weight 1 with all other ratios zero has every relevant weight 1 and drop 0. It satisfies the spectrum assumptions, symmetry, log convexity and the lower bound with d = 0. Its moments S₁=S₂=S₄=1 satisfy the Step S premises, and zero drops satisfy every Step W bound. On actual Wilson data `Assembly.torusData` supplies the abstract structure for every β > 0.
- **PROVED (written finite-volume check).** At fixed D ≥ 3 let C be six times the number of sites of the doubled cube. Haar mean action equals C there. Jensen gives log Z(2D) ≥ −βC and log Z(D) ≤ 0 for β ≥ 0. Hence β = 1/[100(C+1)] is strictly positive and Φ₂(D) ≤ βC < 1/100. P1 gives the P5 premise at n = 64D on such actual examples. Every required side 512n ≥ 3 has a release cubic period sublattice (`Stage3.lean` 7477–7482). The universal cube test has instances. This β is chosen after D. It does not establish that a prescribed calibrated βₖ passes.
- **CHECKED (Codex), open.** `FourAxis` is a predicate on a given function and is proved for the Wilson trace data. No auxiliary named Prop remains as a hypothesis of the top theorem. `SeedSA L M g₀ r` is the named outside input, faithfully stated. Its truth for even one fixed positive r at the construction's parameters is **not decided** here. In particular, simultaneous satisfaction of *all* the physical premises including this one is unproved. Pointwise small-coupling examples or β = 0 at finitely many early cutoffs cannot supply it.

## Build record

CHECKED (Codex). Replay started on the Mac mini in the newly created `/Volumes/SANDISK SSD/lean-replay/r2348`. The inputs are 17 committed gapchain modules, two committed Cubic modules and the four committed row-2344 modules. Each source is byte-compared with its own scratch copy before compilation. The four new SHA-256 prefixes in source order are `f234ca0f53ad92e8` (SeedStatement), `349372f14d62a03e` (SeedContraction), `f4ced00c79165b19` (SeedConsumer) and `52cd9a7c0cf83dc7` (SeedCheck). Full source digests and per-module logs are in the scratch `logs/` directory.

CHECKED (Codex). The serial command is `bash ../ym4d-cmteu-kernel-seed-check/replay.sh` from this note’s directory. It uses `nice -n 15`, the built SA release’s `lake env`, the fresh output directory first on `LEAN_PATH`, and `lean -j1 -R` with explicit olean and ilean outputs. Each launch is gated on a fresh `memory_pressure -Q` reading of at least 40%. The companion `check-statements.sh` runs the separately written `StatementChecks.lean` against these outputs. The two receipts identify the SA release as `3932084a9b82fc79466b4a2faad9ec032b637445`. The release directory is a built fixture with no Git metadata. Its toolchain file specifies 4.33.1, and both its manifest and the local Mathlib checkout identify `0df444a360eaa60ab8c11dca51a86af692955474`. The replay trusts the pinned kernel and the existing imported SA/Mathlib objects. External dependencies were not recompiled or independently certified in this run.

CHECKED (Codex). A whole-word source scan of all four row-2344 files for `sorry|admit|native_decide|implemented_by|extern|opaque|axiom` produced no matches (rg exit 1). The plural `#print axioms` command is diagnostic. The inherited Stage0 build warns about four skeleton proofs at lines 127, 145, 252 and 275 and prints `sorryAx` for their dependents. The dependency lists below identify which axioms the actual consumers inherit.

CHECKED (Codex). The four rebuilt Seed module logs contain no warnings or errors. `SeedCheck.log`, including the elaborated seed, passing predicate, gap rate and both top theorem types, is byte-identical to row 2344’s committed diagnostic. Rebuilding on the same kernel tests reproducibility. The semantic comparison above uses the finite-volume definitions and the explicit quantifiers of the held record.

CHECKED (Codex). My first supplementary compile exited 1. A missing comma between the typed and untyped existential binders in `explicit_consumer` caused a parser error at line 32. Its recovery diagnostic included `sorryAx` and supplies no evidence. The failed source and full log are preserved as `logs/StatementChecks.attempt1.{lean,log}` on the SSD. I corrected the binder in the checker and reran it. This failure occurred after all four original modules had exited 0.

CHECKED (Codex). All 23 replayed row-2344 and prerequisite source files matched their Git blobs at the requested pin. The four row-2344 modules exited 0. The table gives UTC on December 8 and the actual system-wide free percentage immediately before launch.

| Module | Start UTC | Free | End UTC | Exit |
|---|---:|---:|---:|---:|
| SequenceLemma | 05:47:44 | 57% | 05:47:57 | 0 |
| LemmaM1 | 05:47:57 | 57% | 05:48:01 | 0 |
| TheoremS | 05:48:01 | 57% | 05:48:07 | 0 |
| Wilson | 05:48:07 | 57% | 05:48:13 | 0 |
| Transfer | 05:48:13 | 58% | 05:48:20 | 0 |
| Periodic | 05:48:20 | 58% | 05:48:23 | 0 |
| Trace | 05:48:23 | 58% | 05:48:28 | 0 |
| Assembly | 05:48:28 | 58% | 05:48:30 | 0 |
| Stage0 | 05:48:30 | 58% | 05:51:12 | 0 |
| Stage2 | 05:51:12 | 50% | 05:53:52 | 0 |
| Stage3 | 05:53:52 | 51% | 05:58:09 | 0 |
| Stage3b | 05:58:09 | 52% | 06:00:51 | 0 |
| Stage4 | 06:00:51 | 52% | 06:03:34 | 0 |
| Final | 06:03:34 | 51% | 06:06:02 | 0 |
| Purity | 06:06:02 | 51% | 06:08:29 | 0 |
| PurIo | 06:08:29 | 51% | 06:10:59 | 0 |
| Offset | 06:10:59 | 51% | 06:13:32 | 0 |
| CubicDefect | 06:13:32 | 51% | 06:13:42 | 0 |
| CubicSeed | 06:13:42 | 53% | 06:16:08 | 0 |
| SeedStatement | 06:16:08 | 52% | 06:18:28 | 0 |
| SeedContraction | 06:18:28 | 51% | 06:18:45 | 0 |
| SeedConsumer | 06:18:45 | 53% | 06:21:00 | 0 |
| SeedCheck | 06:21:00 | 51% | 06:23:17 | 0 |
| Toolchain | 06:23:17 | 51% | 06:23:20 | 0 |
| StatementChecks | 06:23:20 | 51% | 06:25:24 | 1 |
| Toolchain | 06:25:32 | 52% | 06:25:34 | 0 |
| StatementChecks | 06:25:34 | 52% | 06:27:54 | 0 |

Pinned compiler, verbatim.

```text
Lean (version 4.33.1, arm64-apple-darwin24.6.0, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
```

**CHECKED by the Lean kernel.** The five checker declarations below expand the physical pressure inequality and witness order, state the eventual inclusion at the same calibration, construct a cube of the required side, and exhibit a finite positive-coupling entrance. Their proofs are in [StatementChecks.lean](../ym4d-cmteu-kernel-seed-check/StatementChecks.lean).

**Verbatim axiom output for all 29 row-2344 theorems.** The first 20 come from the two proof modules. The last nine are the additional print requests for helpers omitted by the original diagnostics. SeedStatement contains definitions and SeedCheck prints types.

```text
'GapChain.purity_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.purity_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.drop_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.drop_contract' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.four_step_arith' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.FourAxis.contract' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.fourAxis' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_double' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_iter' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phiQ_dyadic' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phiQ512_of_phi' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.phi_eq_Phi2' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.Phi2_eq_cubicDefect' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.Phi2_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.cubicDefect_of_Phi2' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.exp_three_tenths' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.purity_of_cubicDefect' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.passing_of_entrance' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.su2_fixed_observable_gap_of_seed' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.purity_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.drop_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.drop_real' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.FourAxis.nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.G_swap_x' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.G_swap_y' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.G_swap_z' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_eq_G' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phiQ_double' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Verbatim axiom output for the five checker theorems.**

```text
'Row2348.seed_iff_unbounded' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2348.explicit_consumer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2348.passing_on_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2348.exists_purity_cube' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2348.finite_entrance' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Verbatim axiom output for the rebuilt fixed-observable entry points.** The root-namespace Stage0 skeleton below is included to distinguish it from the Final proof and the Offset consumer.

```text
'GapChain.su2_fixed_observable_gap_of_mNeutral' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'GapChain.Final.su2_fixed_observable_gap_of_mNeutral' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangMills.su2_fixed_observable_continuum_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.PurIo.su2_fixed_observable_selection_on_records' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.PurIo.su2_fixed_observable_gap_of_passing_blocks' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.PurIo.su2_fixed_observable_cutoffs_at_fixed_offset' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Offset.su2_fixed_observable_gap_of_infinite_passing' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'GapChain.CubicSeed.su2_fixed_observable_gap_of_cubic' depends on axioms: [propext, Classical.choice, Quot.sound]
```

RESULT: FAITHFUL for the three seed definitions and the requested conditional SU(2) gap and unique vacuum at ℓ = 2¹⁵r. CHECKED by Codex against the sources and by the Lean 4.33.1 kernel on replay. All 29 row-2344 theorems report precisely [propext, Classical.choice, Quot.sound]. Whether the calibrated entrance holds infinitely often for one fixed positive r remains the first unproved mathematical input. First item missing from literal R-E is row 2214 line 119, the inclusion of the entire entrance set in passingCutoffs. The proved inclusion holds after removing a finite prefix, which suffices for the full witness conclusion.
