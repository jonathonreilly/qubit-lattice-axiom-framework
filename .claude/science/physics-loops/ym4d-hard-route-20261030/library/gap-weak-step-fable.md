lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T01:25Z

# Weak side, estimate (a): the block step on the shorter range (row 1847)

Status: in progress. Started 2026-11-29T13:25Z (date -u). Pinned commit 97d13a91d. Not checked by another model.

Credit. The renormalization step, the constants and the Lean release are from the Sussman-Alpoge account (Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text), on Balaban's method; public revisions 31a47c543775 and 2bc0658f91d2. Rows 1839, 1842 and 1846 of this folder are the direct inputs.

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

## Step 1. Census of the (R40) sites (in progress)

Release copy: `~/ym4d-papers/sa-ym4-lean-full`, revision 3932084a9b82 (the one row 1842 used). Paths are relative to `YangMills/Construction/`. Folder count of files that name `range_ge_side` or `IsWellPosed`: `ClusterExpansionOfAStep` 52, `ResponseInTheExpansion` 57, `LawByMomentsOfTheFlow` 15, `FreeEnergiesOfTheFlow` 7, `CellOfTheFlow` 2, `FormsOnATorus` 1, `HullsInEveryVolume` 1, `SixteenPointsOnASmallTorus` 1. The field itself is read at 28 lines in the step folder and 19 lines outside it. There are two structures with the field: `StepSetup.IsWellPosed` (`FactorsOfAStep.lean` 115) and `StepSetup.ReadsCaseTests` (`AdmissionAtAStepForm.lean` 7-12).

Notation: r = R.range, r' = R.nextRange, L = R.params.side, frameReach = r / 2^11 (natural division). In context at every site: `range_le` (r <= r' + 1), `nextRange_ge` (2^16 <= r'), and `StepParameters.Admissible.L_ge` (2^16 <= L; row 1464's (S16)).

Sites read so far (first batch, written 13:31Z by date -u). "Need" is the weakest arithmetic fact that closes the goal the line serves.

| Site | Goal the field serves | Need |
|---|---|---|
| `AdmissionAtAStepProof.lean` 45-47, `AdmissionIsAProductProof.lean` 38-40 | `side_le_six_mul_range : L <= 6 r` | L <= 6 r |
| `AdmissionAtAStepProof.lean` 217-220 | `2^17 <= r` | r >= 2^17 |
| `AdmissionEqualInBoxes.lean` 67-76 | `localityRadius + L <= L (r'/2)`, localityRadius = 10 r + 2^17 | none: follows from L >= 2^16, r <= r' + 1, r' >= 2^16 (10 r + 2^17 <= 2^16 u for u = r'/2 - 1 >= 3) |
| `AdmissionReadsVOnItsHullProof.lean` 384-394 | `frameReach + (10 r / L + 1) <= r'/2` | r >= 8 with L >= 2^16 |
| same file 436-463 | 0 < frameReach; `4 frameReach + 5 < n` by contradiction | r >= 2^11 (rest to read) |
| `DensitiesOfTheImageProof.lean` 268-287 | from r'/64 <= m: 16 frameReach <= m, **2^17 <= m**, r - 1 <= 64 m | **r' >= 2^23 - 63**, so r >= 2^23 suffices with care; the other two need nothing |
| `FactorOfAClassIsOneRuleProof.lean` 233-236 | `4 L <= localityRadius` = 10 r + 2^17 | 4 L <= 10 r + 2^17 |
| same file 255-265, 544-576 | 1 <= r'/2; frameReach <= r'/2 | none beyond r' >= 2^16 |
| `FactorsAtACaseProof.lean` 242-261, `FactorsOfACaseAtAStepProof.lean` 107-126 | dist(t,u) <= 4 r + 3 L + 4 <= 10 r; dist(v,u) <= 3 L + 4 <= 10 r | **3 L + 4 <= 6 r** |
| `HullStatesAreGroundsProof.lean` 374-388 | 16 <= r / 2^11 | r >= 2^15 |

So far no site needs r >= c L with c > 1/2. The needs are of two kinds: an absolute literal (r >= 2^23 at most) and "L at most about 2 r".

### Checkpoint (13:35Z, date -u): what the first batch changes

1. **The admission field is not what the proofs need.** At the sites read, (R40) serves facts like L <= 6 r, 3 L + 4 <= 6 r, 4 L <= 10 r + 2^17, r >= 2^17, r >= 2^23. No site read so far needs r >= c L with c > 1/2.
2. **Other hypotheses carry the real range-against-side needs.** A grep for structure fields of the form "c * side <= range" in the step folder finds, besides (R40): `side_le_range : 64 L <= r` (three structures: `AllowedStatesReadTheirBoxProof.lean` 831, `ConfigurationsOfTheGasAreSettingsProof.lean` 129, `NearAFreeBond.lean` 25), `far : 64 L <= r` (`EvaluationsOfAFamily.lean` 98), `IsLargeRange.range_large : 64 L + 2^16 <= r` (`GeometryOfFreeBonds.lean` 23), `KeptPartData.range_ge : 8 L <= r` (`GeometryOfAKeptPart.lean` 46), `zone_le : L (D + 8) <= r` (`EnergyNearAClassProof.lean` 692), `Hypotheses.range_large : 2^20 (L + n_0 + 1) <= r` (`DensitiesAlongMoves.lean` 36), and the lemma hypothesis `L 2^14 + 2^11 (m_1 + 2^5) + 2^20 <= r` (`EnergyNearAClassProof.lean` 4371). Row 1464 matched only the literal 2^40 and did not list these.
3. **A consumed clause already excludes x <= 2^2800 at every side.** Row 1470 (author only) derived x > 2^3457 from the floor field `chain_tail` and the rate margins. A grep of every projection of a `FloorConditions` field shows that `chain_tail` is consumed once, at `DensitiesOfTheImageProof.lean` 492 (`tail_bound := fl.chain_tail`), in the density proof of the step. So this bound is on the step's own chain, and it does not depend on the admission field or on the side. I re-derive it exactly in Step 3.

So the plan changes. Step 2 finishes the (R40) census. Step 3 treats the consumed floor clauses, because they, not admission, decide whether a step of the release's form exists at R(x) <= 2^28.

## Step 2. Which floor clauses the release's proofs read (census, written 13:38Z by date -u)

`FloorConditions (C c x)` has sixteen fields (`ParametersOfARenormalizationStep.lean` 127-154, read in full). Every proof gets it from `EventuallyFloorConditions` as `obtain ⟨y, hy⟩ := hFl T hT C c ..`, and then reads single fields by name.

**Method.** (i) grep of every `.field` projection for the fourteen field names that are unique to this structure, over all files `YangMills/Construction/*/*.lean` (the only nested folder, `GrowingTori/LimitsAlongGrowingVolumes`, and `YangMills/ContinuumLimit` are checked in Step 2b). (ii) In the 67 files that name `FloorConditions` or one of its fields, a script listed every `obtain`, `rcases`, `cases`, `match` and `have ⟨` whose right side names a floor hypothesis: all 79 hits destructure the existential `⟨y, hy⟩` or another object. None destructures the sixteen-field structure. One numbered projection `hF.2.2` (`DensitiesOfTheImageProof.lean` 183) is checked in Step 2b.

**Result (PROVED by this census, subject to Step 2b).** Number of projection sites per field:

| Field | Sites | Where |
|---|---|---|
| `sqrt_bounds` | **0** | never read |
| `radius_ge` | **0** | never read (the 24 hits of `.radius_ge` are on another structure, `t` and `tl` in `ColdChainAtEveryLevel`) |
| `rate_tail`, `square_tail`, `root_tail` | **0** | never read |
| `weight_tail` | **0** | never read |
| `chain_tail` | 1 | `DensitiesOfTheImageProof.lean` 492 |
| `drift_le` | 1 | `ConvexityOfASettingProof.lean` 278 |
| `error_sum` | 1 | `TheImageHasItsNumberProof.lean` 199 |
| `cold_tail` | 2 | `ColdSettingIsColdProof.lean` 245, `HullStatesAreGroundsProof.lean` 1058 |
| `log_powers` | 4 | `ParametersAgreeWithTheSumProof.lean` 47, 56; `SettingWithAClassProofForm.lean` 656, 658 |
| `gas_powers` | 6 | `GasDensitiesForgetProof.lean` 98, `TheHotHalfProof.lean` 1044, four in `ResponseInTheExpansion` |
| `stretched_tail` | 8 | seven in the step folder, one in `ResponseInTheExpansion`; all read the first half `.1` |
| `stable_nearby` | about 30 | all read the second half `.2` (the first half 200 B <= x is discarded with `_` at each `obtain`) |
| `range_ge`, `coupling_le` | name collisions | read in Step 2b |

**Consequence for the ledger (ARGUED from the table).** Three lower bounds on file come from fields that no proof reads:

- row 1464's x > (2^51 L)^100 (2^9100 at L = 2^40) is `radius_ge`;
- row 1754's x > 2^1279085 is `weight_tail` with `sqrt_bounds`;
- row 1470's item 3 (x > 16 B^2) is `sqrt_bounds`.

They are true of the release's witness, because the release takes one witness for all sixteen fields. They are not needed by any proof. A witness for the ten fields that are read supports every proof of the release unchanged, apart from the proof of `EventuallyFloorConditions` itself, which gets shorter. Row 1842 proved this at the outer return only (its H). This census gives it at every call.

The bound of row 1470 that survives is the one from `chain_tail` (x > 2^3457 at every side). It is read. Step 3 re-derives it.
