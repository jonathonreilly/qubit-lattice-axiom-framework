# Row 2088, Claude Opus 5.5, strategy consult

Date 2026-12-02. Brief: briefs/items/gap-next-steps.brief.txt. One independent answer; no other library/gap-next-*.md file was read.

Sources read: the brief; library/gap-band-ledger-opus.md (sections 1-5 in full); library/gap-crux-skeleton-combined.md sections 0, 0a, 0b, 8; FINISH.md RESULT texts of rows 2000-2004, 2016, 2017, 2060, 2062, 2064-2067, 2069-2071, 2073-2083; library/gap-crux-carbon3.md section 6 headings and Lemma 6.1 range. I did not re-derive any proof. Verdicts below are the check rows' verdicts.

Labels: PROVED (on file and checked, row named), CITED (read in a named source), ARGUED (my inference), GUESSED (my judgment or recall, no weight).

## 1. Continue, change course, scale down or stop?

**Recommendation: scale down the crux attack sharply and change course. Do not stop the lane.**

**Where the record stands.**
- The band in the bare coupling is [0.492, y_F]. y_F is existential, with y_F > 2^2800 (CITED: ledger 3.4; row 1464, check 1467). In one-loop doublings the band is more than about 2^2801 scales wide (ARGUED in ledger 4.1).
- The "order-one core", from 0.5 to about 2.5, is a GUIDE picture. It is not the proved band (ledger 4.1). The lane talks about a finite number of order-one scales. The proved problem also contains an astronomically long weak stretch that nobody controls with explicit constants. The only explicit weak step is one bare step at y >= 2^(2^41), and it does not iterate (CITED: rows 1770, 1791; FL3 no-gos).
- Inside the band no lemma has been proved. The combined skeleton itself says the crux is "at the design-screen stage, not at the lemma stage" (CITED: skeleton section 8).
- This week's crux rows (2060, 2064, 2067, 2071, 2077, 2078) gave real tools, but always with the same trade-off. Sharp classes gain, but they start far above the bare coupling (row 2077 (7): start of order b N^2/12). Check 2076 bars any exit that uses only stiffness (S2) (CITED).
- The ultraviolet leg (rows 2065, 2070, 2075, 2079) and form L (rows 2066, 2069, 2073) were each "reduced to one input". Each input still needs control that the lane does not have: the fixed-side two-cutoff rate, (J), or (10); a physical loop estimate. These are restatements at a new place. They are not progress by the yardstick (ARGUED).

**Can this approach reach the target?** No, not on any planning horizon (GUESSED, high confidence). The Jaffe-Witten statement needs every compact simple G, the axioms, and a gap. Even the SU(2) gap needs two things that no group in fifty years has done:
- (a) a non-perturbative estimate at order-one coupling that is exact, uniform in the cutoff, and false for the gapless twins (skeleton section 8 lists six forced properties);
- (b) explicit weak-coupling control from y_F > 2^2800 down to order one, that is, Balaban's program with usable constants.

The lane has neither. It has no candidate first lemma for (a), and (b) is barely discussed. My probability that this lane proves the SU(2) gap at its current rate within a year is well under 1% (GUESSED). For the full Clay statement it is lower.

**Realistic best outcome (ARGUED).** Three things are within reach:
- a certified, publishable strong-coupling theorem (section 4, item A);
- a clean, formally checked conditional reduction, "one finite-volume estimate on the trajectory implies the SU(2) gap and a unique vacuum", built on the Sussman-Alpoge release (section 4, item B);
- a small set of checked no-go results about classes of monotones (section 4, item D).

None of these solves the problem. All three are honest and reusable.

**Rate.** At about 60 rows a day with zero band lemmas, the marginal row has close to zero expected yardstick value (ARGUED from the row count, 2088 rows since 2026-10-30). For a week the lead reported narrowing without a yardstick move. That is the signal to change course.

## 2. The single direction most likely to move an endpoint within about 20 runs

**Direction: push the strong endpoint with the exact finite-square certificate method of row 2016 (Theorem 6.2), and in parallel package it.** I choose this one for three reasons.

1. It is the only lever that has moved. It went from 0.36092 (row 836) to 0.4838 and then to 123/250. The step to 1/2 on Q_{12x12} with planar periods at least 14 is checked (CITED: rows 2016/2017; ledger 2.5). Its proof steps are exact computations with Lean kernel certificates. So the check cost per row is low and the verdict is binary (PROVED by check 2017 and the lead's replay).
2. It has a visible, testable ceiling. Lemma 6.1's monotonicity is certified only for beta <= 53/100 (CITED: gap-crux-carbon3.md line 410). Proposition CEIL caps worst-case vertex blocks at 0.775 (CITED: ledger 5.1). So "how far can it go" is a question with a short answer. Each run can be killed on a number.
3. The alternatives need an idea that the record does not show. The Phi engine (row 2080) needs a scale-stepping inequality for the cubic defect at order-one coupling: that is exactly (a) above. The P4 one-wall engine (rows 2078/2083) still needs the neutral exit S2. The pressure input (row 2081) and (J) are ultraviolet inputs and move no endpoint. Form L needs a loop estimate. An explicit weak endpoint (section 4, item C) is a real move, but its cost is unknown. I rank it second, with an inventory run first.

**The honest limit (ARGUED).** A strong-endpoint move at fixed bare coupling does not meet the calibrated trajectory. With no weak-side handoff it brings the Clay target no closer. It counts by the owner's yardstick, and it is publishable. It is not the crux.

**First three runs.**

- **Run 1: ceiling and literature (Astra GUIDE plus a cheap reading model; exact arithmetic, no Monte Carlo as proof).**
  - Deliverable (a): the beta at which the Theorem 6.2 certificate first fails on Q_{NxN}, for N = 8, 12, 16, 20 at the current settings. Also the beta at which Lemma 6.1's monotonicity polynomial first fails. Both are exact rational tests, not floats.
  - Deliverable (b): a table, read from the primary papers, of the published rigorous ranges for a mass gap or exponential clustering of the 4D SU(2) Wilson measure, converted to card units. Candidates to read (GUESSED from recall, to be verified): Osterwalder-Seiler 1978; Seiler, Lecture Notes in Physics 159; Shen-Zhu-Zhu (CMP, about 2023); Cao-Nissim-Sheffield on expanded area-law regimes; Adhikari-Cao.
  - Kill: stop the push if the ceiling from (a) is below 0.53 on every N tried. Change the claim if (b) shows a published range at or above 0.492 for the same statement, with comparable families and normalization; then the result is a reproof, not a record.

- **Run 2: one pre-registered push (Carbon or Astra; the Lean certificates replayed on the Mac mini under the 6 GB cap).**
  - Deliverable: certificates at one target fixed before the run, either 13/25 = 0.52 or the ceiling from run 1 minus a margin. They come with a re-proof of Lemma 6.1 on the larger range if needed, and with the family conditions stated.
  - Kill: certificates fail at the target on two box sizes; or the Lean replay exceeds about 24 h or 6 GB; or the new range needs a hand step that is not covered by a kernel certificate.

- **Run 3: cross-provider check, and the consumer statement in one place.**
  - Deliverable: a check of run 2 (Astra if Carbon wrote it, otherwise Opus). Also one theorem, stated in full: for 4D SU(2) Wilson at every beta <= beta_new, on the stated torus families, there is a volume-uniform gap and a unique vacuum, via ExpClusters. It is written as a single statement with every premise listed.
  - Kill: the check FAILS in a way that cannot be repaired within the run. Then record the negative result and stop the line.

After run 3, stop the push when the ceiling is reached; do not grind it in 0.005 steps. Move to section 4, items A and C.

## 3. What the lane is doing wrong in method or process

1. **Reduction counted as progress (ARGUED).** "X reduced to one input Y" is reported as narrowing even when Y is as hard as X, or harder. Check 2057 already said the conditional weak chains need inputs strictly stronger than what they imply. Rule: a reduction counts only if Y is proved, or is checked to be strictly weaker than X.
2. **Obstructions for presentations are cheap and endless (ARGUED).** Rows 2001, 2002, 2066, 2069 and 2073 each rule out one presentation, class or reference ("steers nothing" by rule 12 (g)). Their supply is unbounded and they do not converge. Run a screen only when its pass would lead straight to a lemma attempt with a named statement.
3. **The weak end is ignored (ARGUED).** Crux effort goes to the order-one core. But the proved band reaches to y_F > 2^2800, and no row works on making it explicit. Even a full core solution would not connect to the release.
4. **Lean replay is weaker than it reads (CITED: check 2017).** Several Lean files cover only Nat/Bool predicates or arithmetic lemmas (CruxCarbon3.lean, Screen.lean, NetScreen.lean). Reports that say "replayed, axioms at most propext" read as if the hand proof is formally checked. Every RESULT should say which statement the kernel checked.
5. **Consensus is not independence (ARGUED; CLAUDE.md).** The five-model skeleton and this consult draw on the same briefs, the same ledger and the same coinages. Agreement among them is weak evidence. The lane has never had an outside reader. A short plain statement in standard terms (Wilson measure, beta range, theorem) is a prerequisite for any outside check. Contacting anyone needs owner approval.
6. **Private vocabulary (ARGUED).** PUR-io, CUB, M2b, form L, S2, (BN'), (M-1r), P4: the lane now thinks in its own coinages. That makes it hard to see when a target is a known open problem in other words, for example "a Schrodinger-functional coupling runs at a non-perturbative rate". It also makes literature checks miss.
7. **No stop rule for lines (ARGUED).** The engine line ran three rounds with the same trade-off before the next round was redirected. Every crux line should carry a pre-registered kill: for example, two rounds without a lemma stated at a named beta in [0.5, 2.5] ends the line.
8. **Rate over thought (GUESSED).** Running 6 h max-effort rows in parallel on related targets produces more text than the lead can absorb or check. Fewer rows, each with one named lemma and one kill, would cost less and lose nothing.

## 4. Better uses of these resources, with value

- **A. Certified strong-coupling mass gap for 4D SU(2), as a paper (value: moderate, publishable if run 1 (b) confirms a record; ARGUED).**
  - Statement: for every beta <= beta_s on the stated torus families, a volume-uniform gap, exponential clustering and a unique vacuum. The certificates are exact, kernel-checked and reproducible.
  - It is the lane's first result that an outside reader could check end to end.
  - Credit Balaban, Sussman-Alpoge and the release where the consumer uses them.

- **B. The conditional gap chain as a formal artifact (value: moderate for the formalization community; ARGUED).**
  - Content: the release's OS existence, plus ExpClusters, Theorem CUB and Offset.lean. Together they state in Lean: "this one finite-volume estimate on the calibrated trajectory gives the SU(2) gap and a unique vacuum".
  - A clean kernel-checked reduction with a precise hypothesis is useful whoever later proves the hypothesis.
  - It needs one consolidated statement and its premises written out, not new science.

- **C. An explicit weak endpoint (value: real by the yardstick; cost unknown; ARGUED).**
  - Ledger 5.2 says any explicit number for y_F counts as a move.
  - First run (a cheap reading model): list every existential witness on the release's floor path in its Lean source, with its kind (computable constant, `Classical.choice`, limit argument).
  - Kill: the floor depends on a non-constructive compactness or limit step. Then an explicit y_F needs a reproof of Balaban-scale work, and the line stops.
  - Even a number like 2^(2^50) is a first explicit constant in this setting. Whether it is new needs a literature check (GUESSED).

- **D. A short note of checked no-go results (value: small but positive; ARGUED).** Take S2 (stiffness-only exits fail, check 2076), the Box(m, kappa) and heat-bath obstructions (rows 2001-2003, GUIDE level only, so not citable as theorems) and the FL2/FL3 weak-step no-gos (checks 1769, 1795, 1798). Restated in standard terms, the checked ones tell others which routes do not work.

- **E. Not recommended:** a nearby open problem of the same depth, such as the 2D O(3) mass gap or 3D Yang-Mills. They are not easier in the sense that matters (GUESSED).

**Suggested split (GUESSED):**
- about 50% of capacity to A and the section 2 push;
- 20% to B;
- 15% to C, starting with the inventory;
- 15% to one crux slot. The slot runs only rows whose deliverable is a lemma stated at a named beta in [0.5, 2.5] with decay or seed content, under the two-round kill rule.

Let rows 2080-2083 finish and get their checks. Then apply the split.

RESULT: Scale the crux attack down to one kill-ruled slot, and put most capacity into pushing the certified strong endpoint to its ceiling and publishing it as a checked SU(2) strong-coupling gap theorem, with the Lean gap-chain reduction and an explicit weak endpoint as secondary goals, because the order-one engine has no candidate first lemma and the proved band runs to beyond 2^2800.
