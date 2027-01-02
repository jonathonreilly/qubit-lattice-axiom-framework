## Repo search

Terms: `PurIo`, `y_F`, `2^2800`, `weak floor`, `no-escape height`, and the release constants `B`, `lambda`, `c_r`, `W(g_0)`, `K_0`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`.

The exact `2^2800` and `existential y_F` queries returned no hits. Broad terms also found unrelated substring matches; those were excluded. The closest substantive hit is PR `#10114`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md:106–149`: it states `C_F(a) ≥ eta_C(beta,N) > 0` for every `beta > 0`, independent of total spatial volume, by a one-step Wilson-loop transfer inequality. It then explicitly says the resulting finite-volume energy upper bound grows like `1/a` and is not a continuum finite-energy witness. This is a finite-lattice nontriviality result, not a coupling-flow/floor estimate; it cannot supply an explicit `y_F`. The other PR `ym4d-proof` hits concern that separate soft-kernel route, not the release's Lean floor path. `origin/main`'s `research/mass-gap/library/prior/gap-crux-prior-repo.md` and `gap-crux-repo-hits.md` are broad prior-survey inventories; no direct Lean release-floor statement was found there. No matching release declaration was found in the prescribed refs. The repo-search output was textual and the broad queries were substring-noisy; this is not an absence theorem.

The outline index (`library/sa-index/README.md`, `chunk-01.md`, `chunk-29.md`, `chunk-30.md`, `obligations.md`) places polynomial clustering without a gap at lines 588–599, a scalar block gap at 778–779, flat constrained-field decay at 9568–9573, and says a physical mass-gap estimate remains separate at 32486–32490. I read those bounded source ranges in `YM4_sketch_500.tex`; none is a weak-floor witness in `lean/gapchain`. [Outline source at 31a47c543775](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L588-L599).

# Weak-end release witness inventory

lead: OpenAI/gpt-6-luna/high laptop Codex (FINISH row 2094)
lease_until: 2026-12-03T00:34Z

## Scope and source map

This inventory concerns only the numerical weak floor of the release used in `lean/gapchain`; it does not move a band endpoint or confer proof status. The lane states the release floor as existential `y_F > 2^2800` (FINISH rows 1464/1467; band ledger §§3.4, 5.2). The release's root theorem, admission chain, and quantitative witness values are read through the blob-pinned source-read notes at revision `3932084a9b82` and the checked-in `PurIo.lean` snapshot/receipts. Computation is a proof step only if exact and Lean-kernel checked; no new computation is used here. The release receipts report kernel-checked theorem elaboration; the trusted base is Lean's kernel plus the explicitly declared axioms and imported compiled sources in the receipts, not external floating-point computation.

## Witnesses

### 1. The floor witness and its explicit lower bound

**Lean declarations (release, ClusterExpansionOfAStep).** The step defines
`clusterRange x := ⌈x^(1/100)⌉₊` and `boxRadius x := clusterRange x / 2^11` (natural-number division). The relevant fields of the record are literally `radius_ge : 16 ≤ boxRadius x ∧ C ≤ boxRadius x` and `range_ge : C ≤ clusterRange x`; the source lists the other fourteen lower-floor conditions too. The quantifier-bearing floor declaration is:

```lean
EventuallyFloorConditions T :=
  ∀ C c, 0 < c → ∃ y, ∀ x, y ≤ x → FloorConditions T C c x
```

This is the pertinent type excerpt, with implicit typeclass/parameter binders suppressed. Its proof, `eventuallyFloorConditions_holds`, combines sixteen `eventually_*` results by `filter_upwards` and turns the resulting `Filter.Eventually` into a threshold with `eventually_atTop.1`. **Classification:** `y_F` is an existential real threshold from eventuality, not a computable constant supplied by the theorem. The supplying hypotheses are a fixed admissible parameter assignment `T`, `C > 0`, and `c > 0`. In the cell-of-the-flow application the exact substitution recorded by the source read is `C = 2^40 * T.side + 4 * T.n₀ + 2^17`, `c = 1`; the flow proof chooses
`max (max y_D y_G) (max y_F (max T.floorMin 1))`, where `y_D` and `y_G` are further existential thresholds from the stage-state-density and hot-hull lemmas. The expansion-return theorem additionally takes the maximum with `y_C`, `y_R`, `y_P`, and `T.floorMin`. Thus the actual returned threshold is a max containing more than `y_F`.

For this assignment the numeric fields are `2^40 ≤ T.side`, `625 ≤ T.baseDepth`, `4096 ≤ T.n₀`, and `T.floorMin = max T.y_C 2^1600`. The existence theorem `step_parameters_exist` supplies an assignment only after a side floor `L₀` is selected. Its proof chooses `J₀ = max 625 (max J_{f1} J_{f2})` from hole-saving witnesses, then `L₀` as a maximum containing existential `L_K,L_A,L_{B1},L_{B2},L_C` (from `ChainCoercivity`, `ColdChainAtSmallCoordinates`, the hole-saving hypothesis, and the eventual property), as well as the explicit terms `2^40` and `11·2^12·J₀+1`. The order is side first, then later parameters and step floor. `floorMin` therefore gives the explicit bound `≥2^1600`, but the other `y_C` input is itself existential.

**Why `y_F > 2^2800` is nevertheless explicit as a lower bound.** The numerical radius condition forces `C ≤ ⌊⌈x^(1/100)⌉₊/2^11⌋`. With the release's `C` this yields the checked source inequality
`x > (2^51 T.side + 2^13 T.n₀ + 2^28 − 1)^100 > 2^2800`, using `T.n₀ ≥ 4096`. This is a lower bound on every eligible chosen threshold, not an upper bound on the existential threshold. The independent hand derivation is cross-provider checked (FINISH rows 1464/1467); it is not a new Lean arithmetic certificate here. The check records `y_F > (2^51 L)^100`, `floorMin ≥ 2^1600`, and `y_F > 2^2800` at every admissible side ([source-reading note](lean-step-side-read-check-astra62.md#L17)). The stronger side term is useful for seeing why the bound grows as `L^100`; even after dropping it, the `n₀` and radius terms force the stated weak floor.

**What blocks an explicit numerical `y_F`.** The values of `L₀`, the selected admissible `T`, and thresholds `y_C,y_D,y_G,y_R,y_P,y_F` are only returned existentially. To give one explicit number, one must fix an explicit admissible odd side and instantiate all of its parameters, then replace each of the sixteen eventual estimates by a numerical onset bound for that same `T,C,c`; likewise quantify the onset bounds behind the state-density, hot-hull, `P`, `R`, and eventual-property inputs, and take their displayed maximum. The floor inequality only provides a lower bound, so it cannot furnish that upper/onset value.

### 2. The least-root theorem and its numerical witnesses

The root is not a standalone explicit calibration. In `bare_root_with_window_data` (`ReferenceRoots.lean:9–23`) the relevant returned clauses, as quoted in the lane's source reading, are:

```lean
∀ H : ℝ, ∃ (M : ℕ+) (δ : ℝ), 8 ≤ torusSide L M ∧ 0 < δ ∧
  ∀ᶠ K : ℕ in atTop, ∀ g₀ ∈ Ioo (0 : ℝ) δ,
    IsLeast {t : ℝ | 0 < t ∧
      referenceResponse L M K (t^2)⁻¹ = fixedPhysicalLevel g₀}
      (renormalizedBareCoupling L M K g₀) ∧
    b ∈ runDomain T y K ∧ IsTunedAt T y P K b ∧ H ≤ P
```

This is the relevant result projection; omitted fields give the table, flow, calibration bounds, and one-loop data. **Classification:** `M`, `δ`, the table, floor `y`, run constants and the eventual cutoff `K₀` are existential witnesses. The theorem's `∀ᶠ K` gives some `K₀` for the root clauses, but no numerical modulus for it. `M` and `δ` come from the reference-root/trial comparison (fixed-response existence, continuity, the cold limit and monotonicity); the least root itself is an `IsLeast` witness, not an explicitly evaluated real. The hypotheses are the parameter-existence and trajectory hypotheses passed as `Q`, including the calibrated weak-coupling reference response and the run/flow table. Source reading: [root/no-escape trajectory map](prior/sa-ym4-lean-trajectory-opus.md#L40) and [selected witness application in PurIo](lean/gapchain/GapChain/PurIo.lean#L188).

The parameter theorem fixes a `RunTable T y Kr lam cr`, where `lam > 0` and `cr` are the lower-drift rate and additive loss, and a per-step bound `abs_flow_step_le` of size `2B`. The relevant Lean field statements, with flow and admissibility binders suppressed, are:

```lean
abs_flow_step_le : |x (t + 1) - x t| ≤ 2 * T.B
descent : lam * ((j : ℝ) - i) - cr ≤ x i - x j
lam_pos : 0 < lam
```

They apply only while the flow stays above the floor. `B` is carried by the chosen parameter assignment; `lam,cr` are returned in the `RunTable` from the cold-chain/step hypotheses. `B`, `lam`, and `cr` are **not numerical constants in the release declaration**: their existence is conditional on `AdmissibleParametersExist`, `ColdChainAtSmallCoordinates` and the other construction hypotheses. The positive flow speed used by `FlowPassage` is `3/4 * oneLoopShift side = (11/(3π²)) log(side)`, an explicit formula once the side is fixed; it is not the same witness as the quantitative lower drift `lam`. FINISH row 1453 corrects an earlier reading: the actual one-step lower estimate is `lam - cr`, possibly negative, not a guaranteed drop of `lam` on every step.

The cited Lean excerpt for the run domain is

```lean
{β | y + 2 * T.B < β ∧
  ∀ j < k, y + 2 * T.B < flowCouplings (T.stepParameters y) β j}
```

and `HasLinearDescent` says `lam * (j - i) - cr ≤ x_i - x_j` for `i ≤ j` while the flow remains above the floor.

`root H` is then used after setting `H = max X (B_s + γ⁻² + 1)` or `H = B_s + γ⁻² + 1`. `H` is a computable expression only after its inputs `X,B_s,γ` are known; `X` (a record-gap bound), `B_s`, and `γ` come from the existential parameter/flow table. The root proof does not report numerical values for them. In `PurIo.lean`, the new `Classical.choice`/`choose`-dependent objects include the parameter tuple and the calibration roots; the receipt lists the release's axiom dependencies as exactly `[propext, Classical.choice, Quot.sound]` for the checked theorems. **Axiom accounting:** the kernel-checked release uses `Classical.choice`; this is a trusted logical axiom in Lean's classical environment, not a floating-point or evaluator shortcut. It makes the present extraction noncomputable, but alone does not prove that explicit bounds are impossible: an explicit constructive bound would need to replace the existential selections and their hypotheses with quantitative witnesses.

### 3. No-escape and the finite window height `W(g₀)`

The release's no-escape input (`NoEscapingLevel`, `FixedReferenceLevelBound.lean:13–18`) has this essential Lean form; ellipses suppress the run-domain/tuning binders, not a quantitative bound:

```lean
∀ r > 0, ∀ k : ℕ → ℕ, StrictMono k → ∀ b,
  (∀ j, referenceResponse L M (k j) (b j) = r) →
  ¬ Tendsto (fun j => flowCouplings (T.stepParameters y) (b j) (k j))
      atTop atTop
```

The omitted hypotheses require each `b j` to be positive, in the same `runDomain`, and `IsTunedAt` at `k j`. It says no sequence of calibrated, increasingly fine cutoff roots at a fixed positive response can have its last-scale effective inverse coupling tend to infinity. It does **not** return a height. Its source `noEscapingLevel_of_stageDecay` is the stopped covariance-vanishing statement: if the level coupling escapes to infinity, the stopped covariance tends to zero, contradicting the fixed positive reference response. The leaf statement `StageDecayAt` itself is eventual in scale (`∀ ε>0, ∃ q₀, ∀ q≥q₀, ... covariance ≤ ε`), sourced by stopped Wilson covariance, score-moment bounds, terminal second moment, and torus-tail estimates. **Classification:** qualitative limit argument plus sequence contradiction; its thresholds and any numerical rate are existential.

The reference-window lemma `ReferenceCalibration.fixed_window_of_positive_reference` has the relevant conclusion, suppressing fixed parameters:

```lean
∃ W : ℝ, H ≤ W ∧ ∃ᶠ j : ℕ in atTop, P j ≤ W
```

It takes `NoEscapingLevel` and positive reference response; its proof uses no-escape on the identity sequence and Bolzano–Weierstrass. Thus `W(g₀)` is a compactness witness, not a computed constant. It is used to extract a fixed first-passage threshold. A later elementary contradiction gives the stronger **derived** statement `∃K₀ W' < ∞, ∀K≥K₀, H≤P_K≤W'` for the least roots (Lemma BND, `prior/sa-ym4-lean-trajectory-opus.md:64–79`); this is recorded as an argued corollary, not a Lean theorem in the release, and the check says the proof holds after correction (`sa-ym4-lean-trajectory-check-astra62.md:42–60`). Neither `W'` nor `K₀` has an explicit value. `W(g₀)` is for a subsequence/record extraction; `W'` and `K₀` in BND bound the full late-root sequence.

**What blocks numerical `W(g₀)` and `K₀`.** A numerical `W(g₀)` needs a quantitative escape bound from stopped covariance: an explicit modulus `q₀(ε)` and explicit choices/costs for the scored tower, stopping scale, torus-tail and covariance estimates, uniform for the fixed calibrated response. Qualitative “cannot tend to infinity” cannot bound the maximum height. Numerical `K₀` additionally needs an explicit onset for the root theorem's `∀ᶠ K`, plus quantitative uniformity in the chosen `g₀` if a whole interval is desired; for BND it also needs explicit bounds for `W'`, `H`, `lam`, and `cr` to turn its contradiction/linear-drift inequalities into an onset. This is not a blocker to the bare lower estimate `y_F >2^2800`; it blocks an explicit calibrated trajectory and any numerical passage window.

### 4. Classification ledger and what the floor does not say

| Witness | Lean/source statement and source | Type | Hypothesis/input | Numerical obstruction |
|---|---|---|---|---|
| Structural floor | `2^40 ≤ side`, `625 ≤ baseDepth`, `4096 ≤ n₀`; `floorMin = max y_C 2^1600` (`ParametersOfARenormalizationStep.lean:85–126`) | displayed computable numerals/formula, conditional on chosen assignment | parameter-assignment admissibility | Side is only chosen above existential `L₀`; `y_C` remains existential. These give lower bounds, not an upper threshold. |
| Side bound `L₀` | `∃ L₀, ∀ odd L≥L₀, ∃ T ...`; `J₀=max 625 (J_f1,J_f2)` (`ParametersCanBeChosenProof.lean:184–219`) | existential from parameter lemmas; 625 and `2^40` are explicit entries | `ChainCoercivity`, `holeSavingStatement`, `ColdChainAtSmallCoordinates`, `AdmissibleParametersExist`, `ExistsCutoff`, and eventual `P` | Need numerical versions of the input witnesses `J_f1,J_f2,L_K,L_A,L_B1,L_B2,L_C` and their onset; `2^40` is only one max entry. |
| Step floor `y_F` | `EventuallyFloorConditions`: `∀ C c>0, ∃y, ∀x≥y, FloorConditions ...` (`FloorsOfTheParameters.lean:7–9`, proof `FloorsOfTheParametersProof.lean:580–594`) | existential from 16 limit/eventual inequalities; selected with classical choice in assembled theorem | fixed admissible `T,C,c` | Need all sixteen explicit onset values and explicit `T,C`; existing `2^2800` is a strict lower bound only. |
| Other floor summands | `y_C,y_D,y_G,y_R,y_P` enter the corresponding max in the expansion/system assembly (`TheDrawsStandOnGroundsProof.lean:116–131`; `ExpansionReturnsAtDrawnParametersProof.lean:25–41`) | existential eventual thresholds | admissibility plus property-specific state-density, hot-hull, and return hypotheses | Need explicit onset for every summand before taking the max. |
| `B`, `lam`, `cr` | `RunTable`, `abs_flow_step_le`, `HasLinearDescent` (`RunAboveTheFloor.lean:16–44,108–153`; `RunningCouplingSlope.lean:8–12`) | existential table values; `3/4` one-loop speed has explicit formula | parameter construction and cold-chain/flow hypotheses | Quantitative versions with values and uniformity in side; these do not themselves set the `2^2800` bound. |
| `bare_root_with_window_data` | relevant projection quoted above (`ReferenceRoots.lean:9–23`) | existential `M,δ,T,y,table` plus filter-eventual root | root/trial comparison and the flow/no-escape premises | Need values of calibration parameters and an explicit eventual cutoff. |
| No-escape | `NoEscapingLevel`, essential form quoted above; `noEscapingLevel_of_stageDecay` (`FixedReferenceLevelBound.lean:13–79`) | qualitative limit/non-escape theorem; uses classical choice through the checked environment | `StageDecayAt`; stopped covariance/score/tail hypotheses | Needs an explicit covariance-decay modulus and all stopping/tail constants. |
| `W(g₀)` | fixed-window conclusion (`RecurrentWindow.lean:8–31`) | existential compactness/Bolzano–Weierstrass height | no-escape and positive response | Needs quantitative no-escape bound; no numeric height follows from compactness alone. |
| `K₀` | witness for `∀ᶠ K` in root output and BND eventual bracket | existential natural cutoff, not a numerical limit value | eventual root theorem; for full-tail BND, no-escape + root + drift | Need a modulus for root existence, and explicit `W',H,lam,cr` for the BND onset. |

### 5. Outcome and boundaries

1. The release proves the **existential** terminal floor; the lane's hand derivation, cross-provider checked at rows 1464/1467, gives `y_F > 2^2800`. The release supplies neither a numerical value for `y_F` nor a numerical upper bound for the floor. `floorMin ≥ 2^1600` is a separate explicit lower bound and does not replace `y_F`.
2. The root theorem is not the floor witness: it uses the floor in an existential parameter table, selects least roots at all sufficiently late cutoffs, and provides a one-sided lower bound `P_K ≥ H`. `NoEscapingLevel` plus compactness yields the finite height/window, but no numerical `W(g₀)`. The checked lane derivation of a full-tail bracket also leaves `K₀,W'` nonexplicit.
3. The noncomputable/classical status is visible in the source (`noncomputable section`) and release receipt. The release replay reports exactly `propext`, `Classical.choice`, `Quot.sound` for the headline theorems. This inventory does not claim that `Classical.choice` is the mathematical obstruction: the obstructions are the qualitative existential parameters, eventuality moduli, stopped-covariance decay rate, and compactness height. Replacing them with explicit certified bounds would make them numerical; the exact formal proof would then have to be checked by the Lean kernel with that trusted base stated.
4. The existing checked floor is already far beyond the weak endpoint target. Lowering it requires a different weak-coupling construction or a quantitative improvement of the relevant hypotheses, not a re-reading of the selected witnesses. The band ledger records one explicit bare Wilson step only at `y ≥ 2^(2^41)` and no checked return/iteration; that does not provide a finite endpoint in place of existential `y_F` (`library/gap-band-ledger-opus.md:134–138,187–193`).

**Credit and source limits.** Credit Ethan Sussman and Levent Alpoge for the YM4 Lean release and complete account, with Claude and Codex as authors of their text, and Balaban for the RG method and the statements quoted by the account. `library/lit-balaban.md` records that Balaban's papers were not available for direct reading; it uses the account's quotations, labels them unchecked against the original papers, and notes several statements printed without proof. Nothing here upgrades a Balaban citation or claims a new scientific result. The Lean source statements are cited by release-relative paths at revision `3932084a9b82`; local readings are [the floor derivation](lean-step-side-read-opus.md#L43), [its cross-provider check](lean-step-side-read-check-astra62.md#L17), [root/no-escape readings](prior/sa-ym4-lean-trajectory-opus.md#L40), [their check](sa-ym4-lean-trajectory-check-astra62.md#L42), and the checked-in lane port [PurIo.lean](lean/gapchain/GapChain/PurIo.lean#L188). No Lean build, numerical run, or new proof is claimed here. This research inventory grants no status.

RESULT: Explicit `y_F` is blocked by the existential eventual-floor witnesses `y_F,y_C,y_D,y_G,y_R,y_P` and existential admissible side/assignment `L₀,T`; explicit trajectory heights are separately blocked by `NoEscapingLevel`'s qualitative stopped-covariance limit, compactness height `W(g₀)`, and eventual root cutoff `K₀` (with `B, λ, c_r` lacking numerical values).
