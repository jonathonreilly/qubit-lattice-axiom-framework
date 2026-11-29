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
