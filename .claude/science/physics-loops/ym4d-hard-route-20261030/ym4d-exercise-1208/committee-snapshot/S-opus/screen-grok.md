# G1' screen of Grok 4.7's committee plans (Claude Opus synthesizer, Phase S)

**Question.** Does either Grok 4.7 plan (`grok2/A-grok.md`, `grok2/B-grok.md`) name a concrete untried mechanism that passes G1', as row 2337 defines it (`library/cmteq-owner-decisions-neon.md` Q5)?

**Answer.** No. Neither plan does.

**G1', verbatim from row 2337 Q5.** "Name a concrete mechanism/source *not already K3 on file* (excluding bare-graph projections, resampling filters, bare-scale character KP, single-chart TV/Gaussian comparisons) and state *in the brief* which step should fail on Maxwell, weak 4D U(1), coexistence twins, and a hidden spectator — or, for an interface brief (e.g., OD5), name the exact format/handover gap it closes."

Author: Claude Opus 5.5. One reader. No other model checked this screen. I read both plans in full.

## 1. The blind plan (A-grok.md)

The plan's main line is a three-regime renormalization-group match:
- a block step (beta, V) -> (beta', V') that contracts a remainder in the norm a strong-coupling cluster expansion accepts;
- an explicit Osterwalder-Seiler radius at the strong end;
- Balaban's control at the weak end.

It debugs the scheme on Gross-Neveu and on a hierarchical model. A side bet looks for an exact convex dual in the Debye-screening style.

None of these is untried:
- **The composition is on file and fails at its entrance.**
  - The strong-side class is row 2194 (CHECKED by 2197) and row 2195 (unchecked). `gap-effkp-check-opus.md` puts the single-cell tolerance at about 1e-137 and calls the entrance the whole crossover.
  - The weak side stops at an inverse coupling of at least 2^1600, and the release step form needs more than 2^2881 (rows 1847, 2306; `gap-weak-step-fable-check-grok.md`).
  - Explicit weak steps below the floor are K3 (rows 2189-2193).
  - Grok's own Phase B (§2, "What this does to the Phase A route") says Phase A's kill criterion 1 "has fired".
- **The explicit strong-coupling anchor is done.** It is the yardstick line: full rooted Kotecky-Preiss at |beta| <= 0.816009490, checked.
- **The hierarchical and Migdal-Kadanoff surrogates test nothing about the group.** They are group-blind: they also confine 4D U(1) (`gap-brainstorm-max.md`, idea 34 and its rating row; Tomboulis decimation, rows 797, 799, 1025, 1029).
- **The convex-dual search is the vortex/twist line.** That covers vortex containers, Tomboulis, character gases and absolute surface sums (rows 778-799, 1025-1029, and 1127 for the sign obstruction). Grok's Phase B itself drops it (§3, "Side bets I would not open").
- **Gross-Neveu is notation only.** Neither plan claims more than "one rewrite, as notation".

## 2. The record-informed plan (B-grok.md)

The only candidate mechanism is the "ratio step" of §3, to be attacked by a "large-field / good-field split at order-one beta". I screen it on three counts.

### (a) As written, it bounds the wrong side

The ratio step asks for Z^v/Z <= 1 - rho(beta) for every v != 0, on the torus of side about xi.
- E(r) needs the opposite: z_v near one. Row 2336 Corollary 3.3 (PROVED, unchecked; integer steps in Lean) gives E(r) => sum_(v != 0) (1 - z_v) <= 1/100 on the cube. Row 2336 Lemma 3.1 gives 0 < Z^v <= Z.
- Grok quotes that necessary condition itself (B §1, displayed equation after "Past the confinement crossover").
- An upper bound z_v <= 1 - rho is a lower bound on the twist free energy. It cannot help prove E(r). If rho > 1/100, it contradicts E(r).
- The plan lets rho(beta) be as small as exp(-C beta) (B §5, test 11). The stated inequality is then nearly empty, and even so it points the wrong way.

### (b) Read charitably, it is the twist half of E(r) and is on file

Read as z_v >= 1 - epsilon at a side past the crossover, the target is the electric half of E(r) in row 2336 §3. That half is a known restatement of the low block (my Phase R reading of G2; R-opus report §2.2, index "Gate reading").

The good-set split is not untried either:
- **Good-cell or bad-cell probability at order-one coupling.** Row 2324 (`cmten-pinned-cuts.md`, "PROVED (a probability estimate under the actual interpolation)") proves only an upper bound on the good-cell probability: "It supplies no favorable bad-cell tail." Rows 2252/2263 (CHECKED) show that the all-neutral-event estimate this would feed is equivalent to the neutral gap on the four boxes.
- **"Bounded below in total variation by a Wilson weight at beta_out plus a remainder the strong-coupling class can absorb."** This is a single-chart total-variation comparison followed by entry into the row 2194/2195 class. G1' excludes single-chart TV/Gaussian comparisons by name. The class entrance is the 1e-137 tolerance above. Row 2317 (checked) closes single-chart comparison at exponential widths.
- **Chessboard pricing of the bad set.** This is a standard tool, used throughout the library: 232 notes mention it. Grok says itself that it "give[s] the volume factor" and "do[es] not give the decay".

### (c) It names no falsifier step and no SU(2) property

G1' requires the brief to state which step fails on Maxwell, weak 4D U(1), the coexistence twins and a hidden spectator. The plan does not:
- It writes that the step "is false for Villain U(1) ... by Guth's perimeter law" and that the 5D version "fails at a named step", but it names no step.
- On the good set it says "This is where SU(2) has to be used in a way U(1) cannot copy", without saying how.
- It does not address the twins or the spectator for the electric step. For the neutral half (Step 3) it notes only that a proof must not ignore the spectator.
- It states: "I do not claim this split is true. I claim it is the shape that survives the kills on file."

That is a target shape, not a concrete mechanism.

The other items in Plan B are logistics or bookkeeping:
- the Step 0 "contract";
- the Step 1 citation fence (rows 1643 and RECEIPT-purio, offset transport);
- the Step 5 corollaries.

None is an interface brief that closes a named format gap of the OD5 kind. Plan B §3 itself says the weak output and the strong input "are not the same object", and it proposes no handover.

## 3. Rows and files checked

- Row 2337, `library/cmteq-owner-decisions-neon.md` Q5 (the G1' text).
- Row 2340, `library/cmtes-owner-decisions-neon.md` Q1 trigger 2 and Q2 (the screen's terms).
- Row 2336, `library/cmteq-low-energy-complement.md` Lemma 3.1, Corollary 3.3, RESULT.
- Row 2324, `library/cmten-pinned-cuts.md` (the good-cell probability statement).
- Row 2338 and row 2339 notes (read for Phase S).
- From my Phase R and Phase S reading, not re-opened today:
  - rows 2194, 2195, 2197 and `gap-effkp-check-opus.md` (as cited in both plans);
  - rows 2252/2263, 2317, 2189-2193;
  - RESULT lines of rows 778, 797, 799 and 1029;
  - `gap-brainstorm-max.md` ideas 32-36 and its rating table.
- A count of library notes that use chessboard estimates (232) and good-set or good-cell estimates.

## 4. Limits

- One reader. I did not re-derive any cited result.
- My point (a) is a reading of B's displayed inequality against row 2336 Corollary 3.3. If Grok meant the reverse inequality, point (b) applies, and the screen still fails.
- I did not read the Grok transcripts (`A.jsonl`, `B.jsonl`).

SCREEN: FAIL
