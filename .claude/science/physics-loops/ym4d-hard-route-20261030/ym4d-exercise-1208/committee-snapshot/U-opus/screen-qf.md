# Screen: does row 2351's Q_F re-selection pass G1' (row 2337, Q5)?

Author: Claude Opus 5.5, Phase U Opus synthesizer, 2026-12-08. One author; no other model checked this
screen. Labels: CITED, ARGUED.

## Sources checked

- FINISH rows 2342-2351, row text in full (clone at 681f7dea6).
- `library/cmteq-owner-decisions-neon.md`, Q5 (the G1' text, lines 65-69).
- `library/cmteu-check-cut-hulls.md` (row 2351), lines 80-160: the section "Floor clauses ⇒ m > 0",
  "Applicability on the row 2338 table", the premise table, "Corrections", "Not checked" and RESULT.
- `committee/codex-U/index.md`, section "Update after row 2351".
- A grep of `cmteu-cut-hulls.md` (row 2349) and `cmteu-check-cut-hulls.md` for Maxwell, U(1), twin,
  spectator and comparator. There are no hits.

## The G1' test (row 2337 Q5, CITED)

A current-model proof brief must name a concrete mechanism or source that is not already K3 on file,
and state which step should fail on Maxwell, weak 4D U(1), the coexistence twins and a hidden
spectator. Bare-graph projections, resampling filters, bare-scale character KP and single-chart
TV/Gaussian comparisons are excluded. An interface brief may instead name the exact format or handover
gap it closes.

## What Q_F is (CITED, row 2351 lines 96-104)

- Q_F(T, y) := ∀ x ≥ y, T.FloorConditions(2^40 L + 4 n₀ + 2^17, 1, x).
- It is an extra condition in the fresh simultaneous choice of the SA parameter table (T, y, M, δ, g₀).
- It is admissible by the release's own `eventually_floor_conditions`.
- On such a table the two floor clauses hold at every x_k of the tail. Then m > 0 in (O), and the
  already-checked chain (O) ⇒ (P) ⇒ (Q) ⇒ (14) applies. Via row 2347 3b, (14) ⇒ (13) follows.
- Its cost: rerun the row 2338 and 2346 selections on the new table. The row-2351 checker labels the
  step ARGUED and did not carry it out.

## Verdict and reasons

1. **It is not a mechanism.** Q_F adds no estimate and no new source. It moves a quantifier: a
   condition that the release proves eventually true becomes part of the table selection. Then
   estimates already proved on paper (rows 2349 and 2351) apply on the whole tail. "Untried" and
   "concrete" hold. "Mechanism or source" does not.
2. **No comparator failure is stated.**
   - Neither row 2349 nor row 2351 names a step that fails on Maxwell, weak 4D U(1), the twins or a
     spectator (grep: no hits).
   - The margin it would supply, m ≥ (255/256)·y·σ²·min(κ, κ₁) with y ≥ 2^1600 (row 2351), comes
     from the size of the inverse coupling at the floor. That is a convergent-expansion margin on the
     weak-coupling side.
   - Nothing in the proposal shows that this step uses a fact specific to non-abelian SU(2) (ARGUED).
3. **The interface branch does not rescue it.**
   - Q_F names an exact gap: the floor clauses are not exported for the row 2338 table (row 2351,
     "Applicability"). So the naming part of the interface branch is met.
   - But the gap is internal to the sparse-grid line. Closing it would pay at most the sparse-mark
     fold I_A, through (14) and (13).
   - Rows 2346, 2347 and 2351 all state that the complementary fold δ log B_A keeps its 8/1000
     obligation. That is the physical part of the seed.
   - So the seed's first unproved step after a successful Q_F rerun would be the same as before. The
     brief would hand over nothing to the crux. Row 2337 uses the interface branch for gaps whose
     closure reaches the crux, for example OD5's weak-to-strong handover.
4. **Kind of work.**
   - If the lead wants Q_F done, it is a re-selection and bookkeeping task inside the Codex
     synthesizer's sparse-grid line. It could be done in Lean against the release.
   - It cannot carry an honest G1' header in mechanism form.
   - The Codex synthesizer, which owns that line, proposes no brief and states its own reopening
     condition (codex-U/index.md, "Update after row 2351"). I reached my verdict from the rows above,
     not from its reasons.

No brief is written and `index.md` is unchanged, because the screen fails.

SCREEN: FAIL
