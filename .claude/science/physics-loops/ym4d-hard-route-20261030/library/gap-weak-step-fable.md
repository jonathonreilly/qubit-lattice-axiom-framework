lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T01:25Z

# Weak side, estimate (a): the block step on the shorter range (row 1847)

Status: done 2026-11-29T13:55Z (date -u). Started 2026-11-29T13:25Z (date -u). Pinned commit 97d13a91d. Author only (Claude Fable 5.2, high, Mac mini worker). Not checked by another model. One compute job was run under the numeric lock: Lean elaboration of 53 scratch files (one unedited timing test, 26 under (W1), 26 under (W2); memory free 72 percent at the start; lock released). No file of the release or of this repository was changed except this note.

Credit. The renormalization step, the constants and the Lean release are from the Sussman-Alpoge account (Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text), on Balaban's method; public text revisions 31a47c543775 and 2bc0658f91d2, and their YM4 Lean release at revision 3932084a9b82, which is what this row reads. Rows 1839, 1842 and 1846 of this folder are the direct inputs; rows 1464 and 1470 are reused.

## Summary

- **Verdict on (a): no step of the release's form exists on the shorter range.** At R(x) <= 2^28 two estimates on the step's own proof chain fail: density locality and density forgetting. The admission field is not the obstruction (Theorem N, Step 3).
- **Floor.** The clauses that the release's proofs read force log_2 y_F > 8089 for every admissible assignment (Lemma N2a). With every literal constant chosen again but the same locality estimate and range function, the floor stays above 2^2881 (Lemma N2b). So 2^2800 is excluded in both readings.
- **Admission.** The field 2^40 L <= R can be replaced by 64 L + 2^16 <= R and 2^23 <= R at every use found: 26 proof files re-elaborate in Lean with no error; a weaker control fails at exactly three predicted lines (Proposition A, Step 1). This lowers nothing, because locality needs about 2^41 L.
- **Ledger correction.** Six of the sixteen floor clauses are read by no proof (Proposition B, Step 2). The bounds 2^9100 (row 1464) and 2^1279085 (row 1754) come from those clauses.

## Plan (written before reading)

1. Read `library/gap-band-ledger-opus.md` (row 1839), `library/gap-weak-floor-astra62.md` (row 1842) and `library/gap-weak-cumulant-astra62.md` (row 1846) in full.
2. Find in row 1842 the exact form of estimate (a): which range of couplings is "the shorter range", and which hypothesis of step admission it must supply.
3. Find the release's step statement and its admission hypothesis in `lean/gapchain/` and `library/sa-index/`. Quote them.
4. Prove (a) on the shorter range with explicit constants, or prove that no step of that form exists there.
5. Report the floor log_2 y_F that (a) allows together with (b).
6. Final section 'Ladder update'. One RESULT line.

Labels: PROVED, CITED, ARGUED, GUESSED.

## Repo search

Done 2026-11-29T13:29Z (date -u). Grep of `library/open-core.md`, `FINISH.md` and `library/*.md` for `range_ge_side`, `IsWellPosed`, `step admission`, `shorter range`, `shorter available`, `side_mul_le_range`, `L_ge`.

- `library/open-core.md`: no match for any of them.
- FINISH rows: 1538 (unrelated use of the words), 1842, 1847 (this row).
- **Row 1464, `library/lean-step-side-read-opus.md` (Claude Opus, author only; check row 1467 by Astra covers the radius bound).** This is the closest prior work. Its Step 5 lists the uses of three hypotheses in `ClusterExpansionOfAStep`: (S16) side >= 2^16, (S40) side >= 2^40, (R40) `range_ge_side : 2^40 * side <= range`. Its item (c) lists the files that read (R40) and says: "the consumers listed need range >= about 64 side + 2^16". It read only "the explicit ones". Its item (b1) isolates the largest need on the side as 2^33 (a rate conversion). I reuse this census and do not repeat it. What it leaves open is the exact need at every (R40) site.
- Row 1470, `library/gap-k2-floor-sizing-opus.md` L31: names (R40) among sixteen conditions. Row 1754 (`gap-floor-fl1-astra62.md`): the weight bound 2^1279085. Row 1842: the return threshold H, step admission as an obstruction, the sharp cutoff Q.
- Main and the other PR branches: rows 1842 and 1846 searched them today for the release's floor, window and pair-tie identifiers and found no match (their Repo search sections). I did not repeat that search.

## What (a) is (read from row 1842, lines 63-71 and 113)

Notation of row 1842. x is the stage inverse coupling (bare Wilson beta at stage 0). R(x) = clusterRange x = ceil(x^(1/100)). L = T.side is the block side.

The release's step is admitted through `StepSetup.IsWellPosed` (`FactorsOfAStep.lean` 115-129, read in full). Its numeric fields are:

- `range_le : range <= nextRange + 1`, `nextRange_le : nextRange <= range + 1`;
- `nextRange_ge : 2^16 <= nextRange`;
- `range_ge_side : 2^40 * side <= range` (R40);
- `range_ge_base : 4 n_0 + 2^16 <= range`.

Row 1842 proved: with (R40) as printed and L odd, L >= 2^40, a step is admitted only at x > (2^40 L - 1)^100 > 2^8000. At x = 2^2800 the range is 2^28. "The shorter range" is this range: R(x) <= 2^28 for x <= 2^2800, where the release asks for at least 2^80.

So (a) is: a proof of the release's step whose admission is satisfiable at R(x) <= 2^28. The consumers of the admission are the hypotheses `hS`, `hyD`, `hyP` of the return proof (`ExpansionReturnsAtDrawnParametersProof.lean` 73-77, read in full) and every lemma they call with `IsWellPosed`.

**Scope decision (mine).** A proof of the whole step from nothing is not possible in one session: the release is 12,591 Lean files and its analytic constants are existential. What one session can prove is of two kinds:

1. Sufficient: the exact inequality that each release proof reads from (R40), site by site, and so the weakest admission field under which the release's own step proofs hold. This turns row 1464's "about 64 side + 2^16" into a checked list.
2. Necessary: a lower bound on x for any step that keeps the release's block map and range function, from the fields that are not bookkeeping. This answers "no step of that form exists there" at x = 2^2800, for a stated meaning of "form".

Then the floor is arithmetic.

## Step 1. The admission field (R40): what the release's proofs read from it

Release copy: `~/ym4d-papers/sa-ym4-lean-full`, revision 3932084a9b82 (confirmed by `git rev-parse`; the revision row 1842 used). Paths are relative to `YangMills/Construction/`. Notation: r = R.range, r' = R.nextRange, L = R.params.side, frameReach = r / 2^11 (natural division).

**Where the field is.** Two structures carry it: `StepSetup.IsWellPosed` (`ClusterExpansionOfAStep/FactorsOfAStep.lean` 115-129) and `StepSetup.ReadsCaseTests` (`ClusterExpansionOfAStep/AdmissionAtAStepForm.lean` 7-12). A grep of `range_ge_side` and of the one lemma that restates it (`side_mul_le_range`, `HullStatesAreGroundsProof.lean` 102) over all 149 folders finds:

- 26 proof files that read it (15 in `ClusterExpansionOfAStep`, 3 in `LawByMomentsOfTheFlow`, 8 in `ResponseInTheExpansion`), at 36 lines by name and at 2 more through the restating lemma;
- 9 files that produce it from the floor: `ExpansionReturnsAtDrawnParametersProof.lean` 59-66, `RegularityOfTheImageProof.lean` 58, `FactorsOfAFamilyProof.lean` 677, `MarkedIntegralsAreTheGasAtAStepProof.lean` 441, `MarkedIntegralsAreTheGasProof.lean` 533, `ResponseInTheExpansion/MassAlongTheLevelsProof.lean` 138-169 (the shared helper `p3707`), `MajorantsOverAStepOfAnArrayProof.lean` 185, `PartsOfTheGasAreColdMeansProof.lean` 1606, `HullsInEveryVolume/ExponentialMomentOfTheSizesProof.lean` 186;
- 2 lines that pass it from one structure to the other (`AdmissionIsAProductProof.lean` 50, 66). These two are among the 36.

A producer may also build the structure with an anonymous constructor, which the field-name grep does not find; `ResponseInTheExpansion/CaseMeanIsAMeanOfTheGasProof.lean` 527 is one. Producers do not matter for Proposition A. A reader could in principle take the field apart without naming it. A script searched the 130 files that name either structure for a destructuring or a numbered projection of a term bound with one of these types: no hit. That search goes by binder names, so it is a strong check and not a proof of completeness.

**Proposition A (reduced admission).** Put

(W1)  64 L + 2^16 <= r  and  2^23 <= r.

In each of the 26 proof files, every use of (R40) can be replaced by (W1), and the file still elaborates in Lean with no error. With the weaker pair

(W2)  L <= r  and  2^20 <= r

exactly three uses fail, and 24 files still elaborate.

*Label.* **PROVED as a Lean elaboration result** on scratch copies (method and receipt below). The step "so the release's step holds with the field (R40) replaced by (W1)" is **ARGUED**: it also needs the field's two definitions and the producers to be edited and the release rebuilt, which I did not do. The producers only get easier: they prove the field from `range_ge` of the floor at C = 2^40 L + 4 n_0 + 2^17, and (W1) follows from the same clause at C = 64 L + 4 n_0 + 2^23.

*Method.* A script copies each of the 26 files into a scratch folder. It adds one helper lemma at the top, `wk : R.IsWellPosed -> (W1)` (and `wk'` for `ReadsCaseTests`), proved from the real field. It replaces each `X.range_ge_side` by the two conjuncts of `wk X`. Nineteen places whose text depends on the literal 2^40 or 2^56 are patched by hand to state the weaker fact (list at the end of this step). No statement of any theorem changes, except the restating lemma `side_mul_le_range`, which now states (W1). Then `lake env lean <file>` runs in the release folder, so every import is the release's own compiled module. Toolchain `leanprover/lean4:v4.33.1`. The strong field stays reachable only through the structure term, which `omega`, `linarith` and `nlinarith` do not open.

*Receipt.* (W1): 26 of 26 files exit with code 0, 0 errors, no `sorry` in any log, 149 s in total. (W2), the control: 24 files pass and 2 fail, with 3 errors, each at a site whose need was predicted by reading:

| Failing site under (W2) | What it needs | Kind |
|---|---|---|
| `DensitiesOfTheImageProof.lean` 268-283, `frame_bounds_of_range`: from r'/64 <= m prove 2^17 <= m | r' >= 2^23 - 63 | absolute literal |
| `ZetaOfAGroundIsBorelProof.lean` 903-905: `coupling_le_of_clusterRange` asks 2000000 <= r | r >= 2,000,000 | absolute literal |
| `ZetaOfAGroundIsBorelProof.lean` 976-978: fills `ChainContext.large_range`, that is `IsLargeRange.range_large : 64 L + 2^16 <= r` (`GeometryOfFreeBonds.lean` 22-23) | 64 L + 2^16 <= r | interface of another structure |

So the control shows that the edited lines are really elaborated, and it locates the three binding uses. Scratch tools (not committed; SHA-256 prefixes): `weaken.py` 645dc924, `patch.py` 4b7a17e6, `patch2.py` 26760bd0, `run.sh` 2b5dff7f. Trusted base: the release's `.olean` files as built on this machine, and Lean's elaborator and kernel on the 26 edited files. This is not a rebuild of the release and not a committed artifact.

**What the other uses need (read by hand before the run; the run confirms they close under (W2)).**

| Site | Goal the field serves | Need |
|---|---|---|
| `AdmissionAtAStepProof.lean` 45-47, `AdmissionIsAProductProof.lean` 38-40, `ImageStateKeepsTheGaugeProof.lean` 574-576, `ResponseOfAStepKeepsTheGaugeProof.lean` 296, 398, `FreeCoresAreRareGivenAStateProof.lean` 180, `FreeCoresOfAStepAreRareProof.lean` 453 | L <= 6 r | L <= 6 r |
| `FactorsAtACaseProof.lean` 242-261, `FactorsOfACaseAtAStepProof.lean` 107-126 | dist(t,u) <= 4 r + 3 L + 4 <= 10 r | 3 L + 4 <= 6 r |
| `FactorOfAClassIsOneRuleProof.lean` 233-236 | 4 L <= 10 r + 2^17 | the same |
| `OneStepIsTheLawOfTheMirrorProof.lean` 339-349 | L n_0 <= r^2 through L <= r and n_0 <= r | L <= r |
| `HullStatesAreGroundsProof.lean` 961-964 | dist <= 3 L, to be under a multiple of r | L <= r is enough |
| `AdmissionAtAStepProof.lean` 217-220 | 2^17 <= r | absolute |
| `ImageStateKeepsTheGaugeProof.lean` 246-249, `ImageStateKeepsTranslationsProof.lean` 900-906, `ResponseOfAStepKeepsTheGaugeProof.lean` 64-67, `ResponseOfAStepKeepsTranslationsProof.lean` 762-768, `AStateForgetsAFieldTurnedOnABoxProof.lean` 494-497, `HullStatesAreGroundsProof.lean` 386-388, the four Borel proofs (`GasDensityOfAGround`, `ImageFactor`, `ImageState`, `ZetaOfAGround`), `CaseMassWithAFunctionIsBorelProof.lean` 278, `MeansOfTheCasesAreBorelProof.lean` 277, `ResponseOfAStepIsBorelProof.lean` 401 | 16 <= r / 2^11 | r >= 2^15 |
| `AdmissionReadsVOnItsHullProof.lean` 384-394, 436-463 | frameReach + (10 r / L + 1) <= r'/2; 0 < frameReach | r >= 2^11, with L >= 2^16 |
| `AdmissionEqualInBoxes.lean` 67-76 | 10 r + 2^17 + L <= L (r'/2) | none: follows from L >= 2^16, r <= r' + 1, r' >= 2^16 |
| `GoodStateForgetsProof.lean` 445-449, `OneStepIsTheLawOfTheMirrorProof.lean` 458-463, 483-486, `AStateForgetsAFieldTurnedOnABoxProof.lean` 633-697, `TheCasesOffABoxAreTheMirrorProof.lean` 366-431 | 1 <= r, 0 < frameReach, and linear goals in m, k, n, r | r >= 2^11 |

**Reading (ARGUED).** The admission field is a round overestimate. Its uses need "the block side is at most about the range" (L <= r), two absolute literals (r >= 2^23, r >= 2,000,000), and one interface constant, 64 L + 2^16 <= r. Row 1464 guessed "about 64 side + 2^16" from the lines it read. Proposition A confirms that number at every use, and shows that 64 enters at one line only.

**Admission alone.** With (W1) in place of (R40), admission needs x > (64 L + 2^16 - 1)^100. At L >= 2^40 that is x > 2^4600, against row 1842's 2^8000. This gain is not available: Step 3 shows that another clause on the same proof chain needs more than 2^8000.

**The nineteen hand edits (for a re-run).** `X` is the well-posedness term at the site; `_b` names the second conjunct.

- `ImageStateIsBorelProof.lean` 488, `CaseMassWithAFunctionIsBorelProof.lean` 278, `MeansOfTheCasesAreBorelProof.lean` 277, `ResponseOfAStepIsBorelProof.lean` 401: `hr40 : 2 ^ 40 ≤ R.range := le_trans .. X.range_ge_side` becomes `hr40 : 2 ^ 23 ≤ R.range := (wk X).2`.
- `GasDensityOfAGroundIsBorelProof.lean` 1623, `ImageFactorIsBorelProof.lean` 341, `ZetaOfAGroundIsBorelProof.lean` 900: `2 ^ 40 ≤ R.range := le_trans .. hrb` becomes `2 ^ 23 ≤ R.range := hrb_b`.
- `ZetaOfAGroundIsBorelProof.lean` 977: `have : 64 * side + 2 ^ 16 ≤ 2 ^ 40 * side := by nlinarith` becomes `have := hrb`.
- `DensitiesOfTheImageProof.lean` 279: `h8 : 2 ^ 40 ≤ R.range := by nlinarith` becomes `h8 : 2 ^ 23 ≤ R.range := h4_b`.
- `AdmissionReadsVOnItsHullProof.lean` 390, 439: the stated literal 2^56 becomes 2^23.
- `HullStatesAreGroundsProof.lean` 102: the lemma states (W1); 387: `2 ^ 40 ≤ R.range := by nlinarith` becomes `2 ^ 23 ≤ R.range := hr.2`; 961: `side_mul_le_range H` becomes its first conjunct.
- `AStateForgetsAFieldTurnedOnABoxProof.lean` 638, `TheCasesOffABoxAreTheMirrorProof.lean` 371: `hrL : 2 ^ 40 ≤ R.range` becomes `hrL : 2 ^ 23 ≤ R.range`.
- `OneStepIsTheLawOfTheMirrorProof.lean` 339-341: `side ≤ 2 ^ 40 * side` becomes `side ≤ 64 * side + 2 ^ 16`.
- `ImageStateKeepsTranslationsProof.lean` 905, `ResponseOfAStepKeepsTranslationsProof.lean` 767: `calc 16 * 2 ^ 11 ≤ 2 ^ 40 * side` becomes `calc 16 * 2 ^ 11 ≤ 2 ^ 23`, closed by the second conjunct.

For (W2) the same edits are made with 2^20 for 2^23 and `side ≤ range` for the first conjunct.

## Step 2. Which floor clauses the release's proofs read

`FloorConditions (C c x)` has sixteen fields (`ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean` 127-154, read in full). Every proof gets it from `EventuallyFloorConditions` as `obtain ⟨y, hy⟩ := hFl T hT C c ..`, and then reads single fields by name.

**Method.** (i) A grep of every `.field` projection, for the fourteen field names that are unique to this structure, over all files `YangMills/Construction/*/*.lean`. (ii) The same names have no occurrence in the one nested folder (`GrowingTori/LimitsAlongGrowingVolumes`), in `Construction/*.lean`, in `YangMills/ContinuumLimit`, or in the 165 files of `Formulation` and `Reconstruction`. (iii) In the 67 files that name `FloorConditions` or one of its fields, a script listed every `obtain`, `rcases`, `cases`, `match` and `have ⟨` whose right side names a floor hypothesis. All 79 hits destructure the existential `⟨y, hy⟩` or another object. None destructures the sixteen-field structure. The one numbered projection found (`hF.2.2`, `DensitiesOfTheImageProof.lean` 183) is on another object (`C.flat_top`).

**Proposition B (six clauses are never read). PROVED by this census; not Lean-checked.**

| Field | Projection lines | Where |
|---|---|---|
| `sqrt_bounds` | **0** | never read |
| `radius_ge` | **0** | never read (all 24 hits of `.radius_ge` are on another structure, `t` and `tl` in `ColdChainAtEveryLevel`) |
| `rate_tail`, `square_tail`, `root_tail` | **0** | never read |
| `weight_tail` | **0** | never read |
| `chain_tail` | 1 | `DensitiesOfTheImageProof.lean` 492 |
| `drift_le` | 1 | `ConvexityOfASettingProof.lean` 278 |
| `error_sum` | 1 | `TheImageHasItsNumberProof.lean` 199 |
| `cold_tail` | 2 | `ColdSettingIsColdProof.lean` 245, `HullStatesAreGroundsProof.lean` 1058 |
| `log_powers` | 4 | `ParametersAgreeWithTheSumProof.lean` 47, 56; `SettingWithAClassProofForm.lean` 656, 658 |
| `gas_powers` | 6 | `GasDensitiesForgetProof.lean` 98, `TheHotHalfProof.lean` 1044, four in `ResponseInTheExpansion` |
| `stretched_tail` | 8 | seven in the step folder, one in `ResponseInTheExpansion`; every one reads the first half `.1` |
| `stable_nearby` | 23 | every one reads the second half `.2`; the first half (200 B <= x) is dropped at each `obtain` |
| `range_ge` | about 30 on floor hypotheses | listed below |
| `coupling_le` | not examined (the name is shared with other structures) | it only says 2/a <= x |

What "never read" means: deleting the six fields from the structure changes no proof except the proof of `EventuallyFloorConditions`, which gets shorter. I did not rebuild the release to confirm this.

**Consequence for the ledger (ARGUED from Proposition B).** Three lower bounds on file come from fields that no proof reads:

- row 1464's x > (2^51 L)^100, that is 2^9100 at L = 2^40, comes from `radius_ge`;
- row 1754's x > 2^1279085 comes from `weight_tail` with `sqrt_bounds`;
- row 1470's item 3, x > 16 B^2, comes from `sqrt_bounds`.

Each is true of the release's own witness, because the release takes one witness for all sixteen fields. None is needed by a proof. Row 1842 proved this at the outer return only (its threshold H). Proposition B gives it at every call.

**The range demands that are read.** `range_ge` says C <= R(x). These are the calls with an explicit C that contains the side (all read at the lines given):

| C | Read at | On the step's return chain? |
|---|---|---|
| 2^40 L + 4 n_0 + 2^17 | `ExpansionReturnsAtDrawnParametersProof.lean` 57; `MassAlongTheLevelsProof.lean` 147; `FreeEnergiesOfTheFlow/TheFlowLiesInATowerOfImagesProof.lean` 51; `ResponseInTheExpansion/TheFlowHasATowerProof.lean` 52; `GasPartHasItsBoundsProof.lean` 210; `TheResponseReturnsProof.lean` 238 | yes (first entry); it feeds the admission field |
| 2^40 L + 4 n_0 + 2^16 + 2 | `RegularityOfTheImageProof.lean` 34; `MajorantsOverAStepOfAnArrayProof.lean` 162 | yes |
| C_0 = K_f + 2^21 L + 4 n_0 + 2^17 + 2, with **K_f = K_0 + 4 C_psi + 2 L^4 + L^4 (4 E + 2)** | `LocalityOfTheDensitiesProof.lean` 263-267, 313; `DeepDensitiesAgainstTheCutProof.lean` 532, 565 | yes (Step 3) |
| 2^21 L + 4 n_0 + 2^17 + 2 + 2^7 L (2 + 2 C_c)/rt | `ResponseInTheExpansion/ResponseInTwoSettingsProof.lean` 604, 629 | response part |
| 2^21 L + 4 n_0 + 2^17 + 2 + 2^22 C_n/rt | `ResponseInTheExpansion/HatsOfAgreeingGroundsProof.lean` 59, 74 | response part |
| 2^20 (L + 1) | `AllowedStatesReadTheirBoxProof.lean` 2062-2074; `SettingsOfASharedGasProof.lean` 649-661 | step folder |
| 2^18 + 32 L + 32 N_0 D | `CostAtTheFramesIsTheShareProof.lean` 622, 644 | step folder |
| 2^11 (L_c + 9); 8 L + 1; L + 2^17; L + 1 | `TwoGroundsAtOscillationsProof.lean` 416; `TwoTiltsOfFarObservablesProof.lean` 554; `FieldOfASettingAtItsFramesProof.lean` 118; `SizeOfAClassProof.lean` 754 | mixed |

Other structures in the step folder carry their own "c L <= r" fields: `side_le_range : 64 L <= r` (three structures), `far : 64 L <= r`, `IsLargeRange.range_large : 64 L + 2^16 <= r`, `KeptPartData.range_ge : 8 L <= r`, `zone_le : L (D + 8) <= r`, `Hypotheses.range_large : 2^20 (L + n_0 + 1) <= r` (`DensitiesAlongMoves.lean` 36), and the lemma hypothesis `L 2^14 + 2^11 (m_1 + 2^5) + 2^20 <= r` (`EnergyNearAClassProof.lean` 4371). Row 1464 matched the literal 2^40 and did not list these. I did not take a census of their uses.

## Step 3. No step of the release's form exists on the shorter range

Two estimates on the proof chain of the step's return fail at R(x) <= 2^28. Neither involves the admission field.

**The chain (CITED, read at the lines given).** `expansion_returns_admissible` (`TheStatementsProvedTogether/FromZetaOfAGroundIsBorelProof.lean` 87-88) takes `image_hull_expansion`. That is `imageHasHullExpansion_holds` (`FromTwoSumsOnABoxProof.lean` 189-190), which takes `densities_are_local` and the floor. `densities_are_local` is `densityLocality_holds` (`FromDoubleRatioOverHeldBondsProof.lean` 132-133), which takes the floor again. In each proof the floor's witness enters the maximum that the theorem returns (`DensitiesOfTheImageProof.lean` 473-478; `LocalityOfTheDensitiesProof.lean` 283-290), and the clause is used at every stage coupling x = R.coupling above that maximum (lines 478 and 312). So both clauses below hold at every coupling at which the release's step is run.

**Rates (CITED).** `Admissible` gives rt <= delta_c / 2^14 and delta_c <= delta_1 / 2^6 (`ParametersOfARenormalizationStep.lean` 104-106). `ColdChainConstants` gives 0 < delta_1 <= 1/8 (`ConstantsOfTheColdChain.lean` 9-10). So

(M)  0 < rt <= 2^-23.

Also B >= 1 (`B_ge`), so E = 4 B >= 4, and L >= 2^40 (`L_ge`).

### 3.1 Lemma N1 (density forgetting). PROVED by hand. First derived in row 1470 (author only); re-derived here with exact integers.

*Clause.* `chain_tail` (lines 151-154): for every natural m with r - 1 <= 64 m,

4 e^{-(15/16) rt m / 32} + 3 e^{-gasRate x - rt m / 2^8} + 2 x N_0 e^{-delta_1 m / 2} <= e^{-rt m / 2^12}.

*Where it is read.* `DensitiesOfTheImageProof.lean` 492 stores it as `tail_bound`. Line 349 uses it in `groundDensity_forget` (288-295): two ground densities that agree to coarse distance m >= r'/64 differ by at most e^{-decayRate m}, with decayRate = rt / 2^12.

*Statement.* For every admissible assignment and every x > 0, the clause implies r > 2^34.57, and so **x > 2^3457**.

*Proof.* The second and third terms are positive (x > 0, N_0 > 0). So 4 e^{-15 rt m/512} < e^{-rt m/4096}, that is rt m > 4096 ln 4 / 119, for every admitted m. Since ln 2 > 0.6931, the right side exceeds 47.7132. Take m_0, the least natural number with r - 1 <= 64 m_0. By (M), m_0 > 47.7132 x 2^23, so m_0 >= 400,247,642. Minimality gives r - 1 > 64 (m_0 - 1), so r >= 25,615,849,026. Since r = ceil(x^{1/100}) < x^{1/100} + 1, x > 25,615,849,025^100 > 2^3457. The last comparison is an exact integer computation (`python3 -I`, guide; by hand: 2^34.57 < 25,615,849,025). QED.

At x = 2^2800 the range is 2^28, m_0 = 2^22, and rt m_0 <= 1/2. The clause needs more than 47.7.

### 3.2 Lemma N2 (density locality). PROVED by hand; exact integers as a guide. New: no match for `densityLocality`, `density_locality` or these bounds in `library/open-core.md` or the FINISH rows (row 1464 Step 5 (b6) reads the same proof only for its use of the side).

*The estimate.* `density_locality_arith` (`LocalityOfTheDensitiesProof.lean` 135-144) concludes

x K_0 e^{-delta W} + 2 C_psi e^{-4 rt k} + 2 C_psi x e^{-rt m/8} + 2 L^4 e^{-f W_2} + L^4 (4 E + 2) e^{-rt m/8} <= e^{-rt m/32}.

It is the bound behind `DensityLocality`: block activities of two settings that agree to coarse distance m differ by at most e^{-rt m/32}, for every natural m >= r/(4 L) (lines 335-336). Its hypotheses include L >= 2^15, rt <= delta, K_0, C_psi, E >= 0, x >= 1, r <= 4 L m, c = 3 rt/(128 L), and the floor clause

(S)  C_0 x^{C_0} e^{-c r} <= e^{-x^{1/200}},  with  K_0 + 4 C_psi + 2 L^4 + L^4 (4 E + 2) <= C_0.

The release supplies (S) from `stretched_tail.1` at (C_0, c_0), c_0 = 3 rt/(128 L) (lines 281-283, 654).

*Statement N2a (the release's constants).* For every admissible assignment and every x >= 1, clause (S) implies

r >= (128 L / (3 rt)) ln(K_f x),  K_f >= 20 L^4,

and so **x > 2^8089** (by hand: x > 2^8000).

*Proof.* From (S), C_0 x^{C_0} <= e^{c_0 r}, because e^{-x^{1/200}} <= 1. Since x >= 1 and C_0 >= 1, x <= x^{C_0}. Since C_0 >= K_f, K_f x <= e^{c_0 r}. (These are the release's own steps, lines 207-219.) So c_0 r >= ln(K_f x). With E >= 4, K_f >= 2 L^4 + 18 L^4. With (M) and L >= 2^40, 1/c_0 = 128 L/(3 rt) >= 2^70/3, and K_f >= 20 x 2^160 > 2^164.
Step 1: ln(K_f x) >= 164 ln 2 > 113.6, so r > 2^70 x 37.8 > 2^75.2, so x > (2^75.2 - 1)^100 > 2^7500.
Step 2: now ln(K_f x) > 113.6 + 7500 x 0.6931 > 5311, so r > 2^70 x 1770 > 2^80.78, so x > 2^8070.
The exact iteration (integers and the rational bound ln 2 > 0.6931) settles at r >= 2^80.897 and x > 2^8089. QED.

*Statement N2b (any rate margins).* Keep only the estimate's own hypotheses L >= 2^15 and rt <= delta, the cap delta <= 1/8, and E >= 0. Let m_0 be the least natural number with r <= 4 L m_0. If the displayed bound holds at m_0, then

(3/32) rt m_0 >= ln(L^4 (4 E + 2)),

hence m_0 >= 3608, r > 2^17 x 3607 = 472,776,704 > 2^28, and **x > 2^2881**.

*Proof.* All five terms on the left are non-negative, so the fifth alone is at most the right side: L^4 (4 E + 2) <= e^{rt m/8 - rt m/32} = e^{3 rt m/32}. With E >= 0 and L >= 2^15, L^4 (4 E + 2) >= 2^61. With rt <= 1/8, m_0 >= (32 x 8/3) x 61 ln 2 > 85.33 x 42.27 > 3607, so m_0 >= 3608. Minimality gives r > 4 L (m_0 - 1) >= 2^17 x 3607. Then x > (r - 1)^100 >= 472,776,704^100 > 2^2881. QED.

The same computation with more of the release's clauses kept (exact integers; each line PROVED by the argument of N2b):

| Kept | m_0 >= | r > | x > |
|---|---|---|---|
| rt <= 1/8, L >= 2^15, E >= 0 (the estimate's own hypotheses and the cap on delta) | 3608 | 2^28.8 | **2^2881** |
| rt <= 1/8, L >= 2^16 (lump grid), E >= 4 | 4022 | 2^29.97 | 2^2997 |
| rt <= 1/8, L >= 2^24 (implied by the base-depth clause L > 45056 x 625), E >= 4 | 5915 | 2^38.5 | 2^3852 |
| rt <= 2^-23 (the release's margins), L >= 2^16 | 4.2 x 10^9 | 2^49.97 | 2^4997 |
| rt <= 2^-23, L >= 2^33 (row 1464's largest isolated need on the side) | 8.4 x 10^9 | 2^67.97 | 2^6797 |
| rt <= 2^-23, L >= 2^40, E >= 4 (every admissible assignment) | 1.0 x 10^10 | 2^75.2 | 2^7524 |

### 3.3 Theorem N. PROVED from N1 and N2.

1. For every admissible assignment of the release, the step's own proofs read two floor clauses that fail at every x <= 2^8089 (N2a) and, at any side, at every x <= 2^3457 (N1). So the release has no step at R(x) <= 2^28, and the admission field is not the reason.
2. The exclusion of x <= 2^2800 does not depend on the rate margins 2^14 and 2^6, on the literal 2^40 for the side, or on how the floor clause is worded. It follows from the locality estimate with its own hypotheses and the cap delta_1 <= 1/8 (N2b): the estimate needs R > 2^28.8.
3. So estimate (a) of row 1842, "the release's step on the shorter range, in the form step admission consumes", is **false for that form**: the form includes `DensityLocality` at every m >= r/(4 L), and that statement's proof estimate fails there.

*What "form" means here, and what this does not show.* N1 and N2a are statements about the clauses the release's proofs read. N2b is a statement about one inequality, the five-term bound that the release uses to prove locality. A proof of locality by a different estimate is not excluded. A step with another range function, or with locality asked only at larger m, is not excluded either. See Step 5.

*What must be large (ARGUED).* The quantity is rt R / L: the decay rate times the range counted in blocks. Locality at m = R/(4 L) needs (3/32) rt R/(4 L) >= ln(K_f x), where K_f x is the size of the terms that the decay must beat (a block volume L^4, the expansion constant E, the coupling x). With the release's margins, 128/(3 rt) >= 2^28.4, and ln(K_f x) is about 2^12.5 near the floor. So the locality proof needs R of about 2^41 L. The literal 2^40 L of the admission field is this demand, rounded. That is why lowering the admission field gains nothing.

## Step 4. The floor

y_F is the release's floor on the last-scale inverse coupling, in the ledger's units (bare Wilson beta). It is existential: a maximum of witnesses. The numbers below are lower bounds on it. No upper bound exists on file, and this row gives none.

**4.1 The release as it stands (PROVED lower bound from clauses that are read).** Every admissible g has g^-2 >= y, and y is at least the return threshold (row 1464 Step 6, check 1467). The return threshold is a maximum that contains the density threshold y_D (`ExpansionReturnsAtDrawnParametersProof.lean` 32), which contains the locality threshold (`DensitiesOfTheImageProof.lean` 474), which contains the witness of clause (S) (`LocalityOfTheDensitiesProof.lean` 284). By N2a,

**log_2 y_F > 8089 for every admissible assignment.**

This replaces 2800 (row 1464) and 3457 (row 1470) as the lower bound that the proofs need. The larger bounds on file, 9100 and 1,279,085, remain true of the release's own witness, but they come from clauses that no proof reads (Proposition B).

**4.2 What (a) allows.**

| Reading of (a) | Floor it allows: log_2 y_F > | Label |
|---|---|---|
| The admission field lowered as far as its uses allow (Proposition A), all else as released | **8089** (N2a). Admission by itself would give 4600 at L = 2^40; locality on the same chain does not allow it | PROVED (N2a); Proposition A is a Lean elaboration result |
| Every literal constant chosen again (rate margins, the side's 2^40, the wording of the floor), with the release's locality estimate and R = ceil(x^{1/100}) kept | **2881**; 2997 with the lump grid's L >= 2^16; 3852 with the base-depth clause | PROVED (N2b) |
| The same, with the release's rate margins kept and only the side lowered | 4997 at L >= 2^16; 6797 at L >= 2^33 | PROVED (N2b) |
| A step at R(x) <= 2^28, that is log_2 y_F <= 2800 | none in this form | PROVED (Theorem N) |

So (a), in the form that step admission consumes, allows no floor below 2^8089 with the release's constants and none below 2^2881 with any constants. The requested endpoint 2^2800 is excluded in both readings.

**4.3 Together with (b).** Row 1842 proved that the published window theorem with the prescribed separation d = P^{1/95} needs G > 2^98788. That is the binding number while (b) is the published one. If row 1846 proves (b) at the actual separation, the binding number becomes that of (a): 8089 with the release's constants.

**4.4 Explicit constants.** None of this makes the weak end explicit. K_0, C_psi and the thresholds y_1, y_2, y_3 of the locality proof are existential, as are delta_1, kappa and the cold-chain constants (rows 1464, 1470). The band's proved weak endpoint stays "existential y_F"; what moved is the lower bound that its proofs need.

## Step 5. What a step on the shorter range would have to change (ARGUED; the sizes are GUESSED from floats)

Theorem N names the first two estimates that fail. A new step has to change their statements, not the constants around them.

1. **Locality.** The release proves |activity - activity'| <= e^{-rt m/32} for every m >= R/(4 L). The five-term bound then forces e^{(3/32) rt m} >= K_f x at m = R/(4 L). Two ways out: keep the prefactor in the statement (|..| <= K_f x e^{-rt m/8}), or ask for the clean bound only at m >= m_*(x) = (32/(3 rt)) ln(K_f x), with m_* not tied to R. Each changes what `groundDensity_forget` and the hull expansion read (the one consumer I read, `DensitiesOfTheImageProof.lean` 306-308, uses locality at m >= r'/64, which is far above r/(4 L); so the second way may cost little there. I did not list the other consumers).
2. **Density forgetting.** The same for `chain_tail`: the bound e^{-rt m/2^12} at m >= R/64 needs rt R >= 64 x 47.7.
3. **The range.** With 1 and 2 changed, R needs R >= 64 L + 2^16 for admission (Proposition A), and it is bounded above by the clauses `log_powers` (C R^12 log x <= x^{1/6}) and `gas_powers`. GUESSED: if only the range function is freed and the rate margins stay, the pair "R >= (128 L/(3 rt)) ln(K_f x)" and "C R^12 log x <= x^{1/6}" still gives x above about 2^6000 at L = 2^40. So a real gain needs the rate margins (rt <= delta_1 / 2^20) cut as well. That is a re-proof of the cold-chain consumers, not a change of numbers.

I did not attack this new step. It is not the release's step, and its statements have to be fixed against their consumers first.

## Ladder update

**PROVED in this row (author only; hand proofs unless stated).**

- Theorem N: the release has no step at R(x) <= 2^28. Lemma N1 (density forgetting, `chain_tail`): x > 2^3457 at every side. Lemma N2a (density locality, clause (S) with C_0 >= K_f >= 20 L^4 and c_0 = 3 rt/(128 L)): x > 2^8089 for every admissible assignment. Lemma N2b: the five-term locality bound with its own hypotheses and delta_1 <= 1/8 needs R > 2^28.8, so x > 2^2881, whatever the margins.
- Proposition A (Lean elaboration of 26 edited proof files, scratch only): every use of the admission field closes from 64 L + 2^16 <= R and 2^23 <= R. Under L <= R and 2^20 <= R exactly three uses fail.
- Proposition B (census, not Lean-checked): `sqrt_bounds`, `radius_ge`, `rate_tail`, `square_tail`, `root_tail` and `weight_tail` of `FloorConditions` are read by no proof.

**CITED.** The step, its clauses and all Lean text: Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, on Tadeusz Balaban's method; Lean release 3932084a9b82, read and re-elaborated, never edited. Row 1842 (Astra): step admission and terminal separation as obstructions, the thresholds H and Q. Row 1464 (Opus): the inventory of the side hypotheses and the trace of the floor into y. Row 1470 (Opus): the first derivation of 2^3457. Row 1839 (Opus): the band ledger and its units.

**ARGUED.** That the release's step holds with the admission field replaced by (W1) (the definitions and the producers were not edited and the release was not rebuilt). That the literal 2^40 L of the admission field is the locality demand, rounded. The design remarks of Step 5.

**GUESSED.** The size 2^6000 in Step 5, item 3.

**Changes to the band ledger (row 1839), for the lead.**

| Entry | Now on file | After this row |
|---|---|---|
| W3, weak endpoint | existential; y_F > 2^2800 (row 1464, check 1467) | existential; the proofs need y_F > 2^8089 at every admissible assignment (N2a, unchecked). 2^2800 and 2^3457 stay true and are weaker |
| W3a | y_F > 2^3457 (`chain_tail`); x > 2^1279085 (Lean fields) | 2^3457 re-derived, and its one reading site is `DensitiesOfTheImageProof.lean` 492. 2^1279085 and row 1464's 2^9100 are properties of the release's witness only: their clauses are read by no proof |
| 5.2, what moves the weak endpoint | (W-par), a parametric weak step | unchanged. Add: the release's step cannot be moved below 2^2881 by choosing constants again; a lower floor needs new statements of density locality and density forgetting (Step 5) |
| Row 1842's pair (a), (b) | both open | (a) is settled in the negative for the release's form. (b) is row 1846 |

**Measured move of the weak side.** None downward. The lower bound that the release's proofs need moves up, from 2^2800 to 2^8089. The weak endpoint itself stays existential.

**Open.**

1. A step on the shorter range needs a new form: locality and density forgetting stated so that the decay over R/(4 L) blocks does not have to beat K_f x (Step 5). Not attacked here.
2. The other "c L <= R" interfaces of the step (64 L in four structures, 2^20 (L + n_0 + 1), L 2^14 + ..) have no census of their uses.
3. Proposition B and the "hence" of Proposition A want a rebuild of the release with the six fields deleted and the field weakened. That is a build of 12,591 files.
4. A check by another model: re-run the receipt of Proposition A, and re-read N2a, N2b against `LocalityOfTheDensitiesProof.lean` 135-144, 263-283, 312-336, 650-654.

RESULT: log_2 y_F > 8089 is the floor that (a) allows with the release's constants, and log_2 y_F > 2881 with any constants: (a) is refuted for the form step admission consumes. PROVED (hand, author only): no step of the release's form exists at R(x) <= 2^28, because density locality needs (3/32) rt R/(4 L) >= ln(K_f x) with K_f >= 20 L^4 (x > 2^8089 at every admissible assignment; x > 2^2881 even with all margins removed) and density forgetting needs rt R >= 64 x 47.7 (x > 2^3457 at every side). PROVED by Lean elaboration of 26 scratch-edited files: the admission field 2^40 L <= R is needed only as 64 L + 2^16 <= R and 2^23 <= R, which gains nothing because locality asks about 2^41 L. PROVED by census: six of the sixteen floor clauses are read by no proof, and the bounds 2^9100 and 2^1279085 on file come from them. With (b) as published the pair needs 2^98788 (row 1842); with (b) at the actual separation the pair needs 2^8089. Open: a step with new locality and forgetting statements, the uses of the other range interfaces, a rebuild, and a check by another model. The weak endpoint stays existential.
