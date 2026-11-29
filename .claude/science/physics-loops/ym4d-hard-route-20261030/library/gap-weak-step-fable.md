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
