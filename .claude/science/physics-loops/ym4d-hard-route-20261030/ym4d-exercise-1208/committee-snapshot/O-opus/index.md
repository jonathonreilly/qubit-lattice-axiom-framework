# Phase O (Claude Opus synthesizer): briefs, providers and run order

Each brief goes verbatim to a model that has read neither plan, followed only by
`../process-appendix.txt` and an output footer. Output paths are relative to
`~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.

| Order | Brief | Provider | Kind | Why this provider | Output path |
|---|---|---|---|---|---|
| 1 · now | brief-sources-check.txt | OpenAI | Targeted cross-provider check of an obstruction that already steered, with a counterexample arm | Rule 12 (d) and (g): the claim was written by Anthropic (Phase N Opus report §6; row 2319 §4.3, Claude Opus 5.5) and it steered the Phase N plan. A check, not a proof probe, so OD6 does not hold it. Rule 12 (c): a check, xhigh. | `library/cmteo-check-sources.md` |
| 2 · held for model availability | brief-crux.txt | Either: only a top model that has not yet run the crux | The crux, any style | Owner rule: new top models get the crux promptly. On the current models the line is closed (rule 13 (g); repair round 2298, checked by 2310 and 2311). Run blind to other runs. | `library/cmteo-crux-<model>.md` |

Run order: run 1 once, now. Run 2 on each new top model as it comes online, one run per model, blind to
the others. A top model of a third provider that has not run the crux also qualifies; Carbon could run
it when its quota allows. If 1 returns before any new top model is online, the next synthesis refreshes
2's "unchecked" and "must avoid" lists; otherwise run 2 as it is.

Brief 2 replaces `../N-opus/brief-crux.txt`, `../codex-N/brief-crux.txt`, `../M-opus/brief-crux.txt`,
`../L-opus/brief-crux.txt` and arm 2b of `../K-opus/brief-crossover.txt`. Do not run the old texts. It
merges the two Phase N crux texts and adds: 2322 (kinematic moments below order 6; the open full-law
covariance), 2323 (the check of 2320 and the unproved `differentiates`), 2324 (the first increment as a
slow-band covariance); codex-N's "a different sufficient estimate with its own consumer"; the full
October and SA quantifiers; "distinguish a contradiction to the estimate from a failure of one upper
bound"; and the three-source reading as "unchecked; you may challenge".

Decision rules (report.md §7):
- If 1 returns HOLDS for C1-C3 with a stated scope: record it as a checked obstruction; the next crux
  text lists it under "must avoid" with that scope.
- If 1 narrows a claim: record the narrowed scope; only that form may steer.
- If 1 finds a source of upper bounds outside S1-S3 and the 2D pinned-cell class that passes its
  falsifiers: brief that source once on an Anthropic model, as one named inequality at a named coupling,
  falsifier first, with a kill rule. That brief is exempt from the OD6 pause.
- If 1 finds a candidate that fails a falsifier: record a K3 for that style; no brief.
- If 2 returns a proof of E(r) or N(r): a targeted check by the other provider at once, naming the
  load-bearing steps. Nothing builds on it before the check passes.
- If 2 returns a cutoff-uniform lemma in the band on the zero-momentum or collective term, not on a paid
  term: check it with the other provider; then brief its iteration with T1-T8 kept.
- If 2 returns no such result: keep the text for the next new model; do not re-run it on the same model.

Closures to record (report.md §5; the lead labels kill kinds):
- October pressure anchor (2313, 2320, 2324; check 2323): Gaussian first step checked; first increment
  reduced to a slow-band covariance; ended by 13 (c), last failure K3-like; one repair by Anthropic
  eligible; off path.
- Local stress at large separation (2216, 2322): kinematic moments below order 6 proved; ended by 13 (c),
  last failure K3-like; one repair by Anthropic eligible; lowest promise.
- Row 2320 now checked by row 2323 (cross-provider). Release note: `differentiates`
  (YM/PREC/FrameResponse.lean:101-105) is an unproved Prop; two hand derivations agree.

Not briefed (report.md §7): the two eligible repairs (OD7); codex-K `brief-neutral-seed.txt` (owner);
checks of 2322, 2324 and of codex-N's corrections to 2318 (nothing builds on them next); more literature
inventories beyond probe 1's targeted classification; the effective-action KP line and bare-beta
increments (owner-set).

Owner decisions waiting (report.md §8):
- OD1, N(r) as the target: recommend yes, "E(r) or N(r) on one family", E(r) primary.
- OD2, the neutral-seed brief: recommend no on the current models.
- OD3, another crux round on the current models: recommend no.
- OD4, weak side in parallel: hold the carry at its checked polynomial step.
- OD5, the effective-action KP line: unchanged.
- OD6, pause proof probes on the current models: recommend yes; probe 1 runs either way.
- OD7 (new), the two eligible repair rounds: recommend not to run them; if the owner wants free slots
  used, the October repair first, aimed at row 2324's slow-band sum (15) or (17).

## Update after row 2325 (Phase O, Opus)

Row 2325 (Codex gpt-6.2-astra xhigh; check of the three-source reading) returned:
- C1 FAILS: rows 667 (kernel minorization) and 1843 (conditional-law comparison), 2D exact convolution and Ding-Huang-Yang connectivity are outside S1-S3. None is shown to reach order-one coupling in 4D at fixed physical size.
- C2 and C3 HOLD WITH NARROWER SCOPE. Only the narrowed forms may steer. They now stand in `brief-crux.txt` under "must avoid", with 2325's scope.
- 2325 proposes (C), a complete-cut kernel cross-ratio bound with a proved consumer. In 2325's falsifier table (C) detects Maxwell, weak 4D U(1), weak 5D SU(2) (fixed side; large box GUESSED) and the two-state label, and it detects the per-torus constant only together with the sewing identity.

Rule applied: "a source outside the list that passes its falsifiers: brief it once on Anthropic". Note: (C) is a target inequality whose source is not yet named. My reading (ARGUED) is that (C) probably fails on the running trajectory at fixed physical size, because of coherent large-amplitude pins at physical wavelength. 2325 notes a massive Gaussian can already fail an all-pin test. So the brief leads with that falsifier.

| Order | Brief | Provider | Kind | Why this provider | Output path |
|---|---|---|---|---|---|
| 3 · now (exempt from OD6) | brief-complete-cuts.txt | Anthropic | Falsifier first on (C) at the family's running coupling at one fixed physical side; then (C), or its weakest surviving variant with a proved consumer | Index rule for a new source found by probe 1; 2325's author is OpenAI | `library/cmteo-complete-cuts.md` |

Decision rules for 3:
- (C) fails in a gapped theory or on the running trajectory (K1 for (C) as stated): this closes or steers a line, so an OpenAI targeted check of the counterexample starts when it is recorded (rule 12 (g)). The route continues only through a variant from step 3.
- A variant survives the falsifiers, its consumer is proved, and its first unproved step is not the excited trace, the gap or a physical-separation covariance restated: one further run on OpenAI aimed at that step (named inequality, falsifier first, kill rule). The variant's consumer gets a targeted OpenAI check first if that run builds on it.
- The first unproved step of every variant is such a restatement: the line ends (13 (d)); record K3 for the complete-cut style.
- A proof of (C) or of a variant at the named scale: an OpenAI targeted check at once, naming the load-bearing steps. Nothing builds on it before the check passes.

Change to brief 2 (crux): its "unchecked" entry on sources and its "must avoid" list are updated in place in `brief-crux.txt` with 2325's verdicts. Run the updated text.

Change to OD6: its stated basis was the three-source claim, and C1 failed. My recommendation to pause proof probes on the current models now rests only on the empirical pattern: every probe since Phase M ended at one end or at the physical-size problem restated (report O-C3). 2325 argues that crossing the band need not require a new source. The owner should weigh OD6 on that weaker basis. Brief 3 is exempt either way.

## Update after row 2328 (Phase O, Opus)

Row 2328 (Claude Opus 5.5; brief 3, `brief-complete-cuts.txt`) returned:
- (C) fails in a gapped comparator. In a massive free lattice scalar with pins of size 1/4, log CR >= (r/a)^2/400 at time r/2 for m r = 12 (PROVED, Lean-checked integer core for r/a = 8..128).
- In that comparator theta(2k) <= 1/4096 holds. It is PROVED at m r = 30; at m r = 12 it is a GUIDE only.
- On the SU(2) trajectory, (C) is UNDECIDED. The abelian growth mechanism is blocked by a Nielsen-Olesen instability (ARGUED). The flux-sector consequence of (C) (Lemma F, PROVED) fails near r sqrt(sigma) = 3.0-3.2 but holds above about 3.4 (GUESSED).
- The weakest variant V_G has a PROVED consumer and passes the falsifiers. Its first unproved step (H1) is a uniform pinned covariance at physical separation r/2 (identity (I)).
- The lead recorded K1 for (C) as stated, the end of the line (13 (d)), and K3 for the complete-cut style.

A check runs, under rule 12 (g): the result closes a line and steers. It must also rule on the kill kind. 2328 shows that (C) is not implied by a gap and is stronger than the target in a comparator. It does not show (C) false for SU(2) on the trajectory. If that is the whole of it, K3 (a sufficient condition for this style is too strong) fits better than K1. The lead labels.

| Order | Brief | Provider | Kind | Why this provider | Output path |
|---|---|---|---|---|---|
| 4 · now | brief-check-complete-cuts.txt | OpenAI | Targeted cross-provider check of row 2328: Lemma G and its bound, the comparator target at one common m r, the kill kind and scope of (C), identity (I), Theorem V, the end-of-line step (H1), Lemma F | Rule 12 (d), (g): Anthropic wrote the note; the result closes a line and steers. Rule 12 (c): a check, xhigh | `library/cmteo-check-complete-cuts.md` |

Decision rules for 4:
- L1-L3 hold, and L4 finds (C) excluded only as a target stronger than the gap:
  - (C) goes to "must avoid" in the next crux text, worded as "not implied by a gap; stronger than the target in a massive free comparator; not shown false for SU(2)".
  - I recommend the lead relabel K1 to K3 for (C).
  - That makes the line eligible for one repair under 13 (g). I recommend no repair: on SU(2) at a fixed r, (C) is a uniform pinned covariance at physical separation (identity (I)), the open problem in a stronger form.
- L4 finds (C) false on the SU(2) trajectory (for example through Lemma F at a stated r): K1 stands, with that r as its scope. The note's own §6 used r sqrt(sigma) = 4, so a K1 at r sqrt(sigma) about 3 leaves (C) at larger r untouched. Record the scope.
- L1, L2 or L3 fails (no gapped counterexample survives): (C) stays a live target. The next synthesis decides whether to brief (C) at r sqrt(sigma) >= 3.4 on one family. The line is not closed.
- L5 or L7 finds that (H1) is strictly different from a restatement, with a named tool that could reach it: one run on that step, by an Anthropic model (a different provider from the checker). Use one named inequality at a named scale, a falsifier first and a kill rule. Otherwise the line's end (13 (d)) and the style K3 stand, with the checked scope.
- L6 fails: record that V_G has no consumer. The line still ends, since (C) is closed and no other variant is on file.
- L8 fails: remove Lemma F from the record's steering. It does not change the closure.

Nothing else changes in this index. OD6 and N(r) still wait on the owner.
