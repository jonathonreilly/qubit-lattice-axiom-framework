# Phase F briefs from the Opus plan: order and provider

Each brief is self-contained. It goes to a model that has read neither plan. The lead appends only
`committee/process-appendix.txt` and a footer with the output path. `consensus.md` says why each brief
exists; the codes D1-D7 and "agreement N" refer to its sections 4 and 2.

## Run order

| Order | Brief | Kind | Settles or advances | Provider | Start |
|---|---|---|---|---|---|
| 1 | `brief-neutral-twobox.txt` | research | the neutral half, first handle (agreement 14); the trigger of D5 | OpenAI | now |
| 2 | `brief-slab-kernel.txt` | research | the engine, first calculation (agreement 11) | Anthropic | now |
| 3 | `brief-2d-average.txt` | research | D3: is there a closure template? | OpenAI | now |
| 4 | `brief-junction.txt` | research | D4; the entry mechanism for the 12-05 strong-side target | Anthropic | now |
| 5 | `brief-2d-check.txt` | check | D3: is the 2D template sound? D5: the 2D precedent | OpenAI | now |
| 6 | `brief-contraction-check.txt` | check | the target threshold of brief 1 | Anthropic | now |
| 7 | `brief-screen-check.txt` | check | the benchmark of brief 2 | Anthropic | now |
| 8 | `brief-target-transfer.txt` | reading | D1 and D2 | either | now |
| 9 | `brief-positivity-screen.txt` | screen | which tools the neutral lane may use | either | now |
| 10 | `brief-stress-word.txt` | hand proof and Lean | the wide target, first step (agreement 16) | either | when brief 8 returns |

If every slot is free, start briefs 1 to 9 together and brief 10 when brief 8 returns. If slots are
short, start them in the listed order. The research probes come first: they take longest and they
decide direction. The checks are short. Their results are needed when the committee reads briefs 1
and 2 in Phase G, not while those briefs run. Brief 10 waits for brief 8 because the reading may move
the wide target's first work to a port onto OpenAI's family (D2).

## Probes already launched (rows 2198-2203)

While I wrote these briefs, six probes from the Codex synthesizer's Phase F briefs were launched
(record commit `f6167a150`). No result is on file yet. I judged the overlaps from the row text only. I
did not open the briefs in `committee/codex-F/`.

| Row | Probe, in the row's words | Provider (from the row) | Nearest brief here | Overlap |
|---|---|---|---|---|
| 2198 | finite Wilson slab: response kernel, retained fraction vs 2/3 of the one-loop decrement | Anthropic | 2, slab-kernel | the same question |
| 2199 | two-collar signed pressure transmission (neutral half) | OpenAI | 1, neutral-twobox | the same half. Brief 1 asks for a first piece with one collar and says how it extends to a second; two collars were in my wave 2 |
| 2200 | independent check of the 2D spin-model template (pinned long step, reference-box carry) | OpenAI | 5, 2d-check | nearly the same check, on the provider that rule 12 (d) asks for |
| 2201 | mixed scalar-stress word (T11-T22) and its reflected norm | OpenAI | 10, stress-word | brief 10's steps 1 and 4 (the word, its reflected norm); not step 2 (the continuum inputs) or step 3 (the Lean extension) |
| 2202 | compare the Sussman-Alpoge and OpenAI continuum limits on one mixed moment | Anthropic | 8, target-transfer | part of question D; not A-C (the problem text, the public assessments, the two constructions) |
| 2203 | open purity problem, no suggested mechanism | OpenAI | none | the free slot (below) |

Effect on the run order. The lead decides.
- No launched row covers briefs 3, 4, 6, 7 and 9. If slots are short, start these five first.
- Briefs 2 and 5 ask nearly the same questions as rows 2198 and 2200. A run of either now gives a
  second derivation from a different brief, not a new question. Run them as a bake-off of the two
  briefs, or when the row's result is unclear.
- Brief 1: start it now unless slots are short. If row 2199 proves the one-collar piece on its way,
  brief 1 becomes a second derivation of it.
- Brief 8: start it now. From its text, row 2202 does not read the problem statement or the
  constructions.
- Brief 10 now waits for brief 8 and for row 2201. If row 2201 finds a zero reflected norm or a failed
  reflection rule, brief 10 would stop at its step 4: do not start it.
- Wave 2 below: the second neutral round (two collars) is now row 2199's subject.

## Provider reasons

- Brief 5 on OpenAI: rows 1007, 1009 and 1010 were written by a Claude model. Rule 12 (d) sends checks
  of Claude-written notes to Codex.
- Briefs 6 and 7 on Anthropic: rows 2060, 2064 and 2080 were written by an OpenAI model. Rule 12 (d)
  sends checks of those proofs to Claude.
- Brief 2 on Anthropic: the screens (rows 2060, 2064) and the failed interacting trial (row 2090) are
  by an OpenAI model. A different provider gives a design that is not anchored on them. The repair
  round that follows must in any case run on a model other than row 2090's author (rule 13 (g)).
- Brief 4 on Anthropic: the cell-junction proposal came from the Codex Phase B answer (P, by
  `phaseC-key.txt`). A different provider gives a less anchored first test.
- Briefs 1 and 3 on OpenAI: no independence constraint; this balances the four research probes two
  and two across providers.
- Briefs 8, 9 and 10: either.
- Any positive research result gets a cross-provider check before anything builds on it (rule 12 (a)).

## Machines

- Exact finite computations go to the Lean 4.36.0 kernel on the Mac mini at 40 percent free memory or
  more, as the appendix says.
- Brief 10's chain build needs the Mac mini alone. In row 1691 the build's process tree peaked at about
  7.0 GB resident memory. The chain is pinned to Lean 4.33.1 (row 1691's note gives the recipe).
- Numerics: under 2 GB each, one BLAS thread, as the appendix says.

## Items from my plan's first steps that need no brief

- E0 (a), the kill kind of the one-wall line (rows 2078, 2083, 2090). Rule 13 (g) makes this the
  lead's label. Both plans read the end as one failed trial family at $\beta=2$; row 2090 says "the
  named inequality on n >= 4 is neither proved nor refuted". If the lead labels it K4 with a K3 last
  failure, the line gets one repair round (wave 2 below).
- E0 (c), whether the long step escapes check 1831's verdict: settled by agreement (consensus,
  section 3, item 7).
- Item 8 of my plan, the owner's decisions: consensus, section 5.
- The free slot: the owner's standing solve-it brief for each new top model (row 1143). It is not a
  probe.

## Wave 2 (briefs written after wave 1 reports, because they depend on its results)

- The repair round on the one-wall line: the long step at weak coupling, with the move that brief 2
  selects, the U(1) and 5D falsifiers first, on a model other than row 2090's author. After briefs 2, 3
  and 7.
- Closure, the second step on the actual cut law, as a solve-it brief with the target and the
  requirements only. After brief 3.
- The second neutral round: two nested collars and earlier coupling intervals, at the threshold that
  brief 6 fixes. After briefs 1 and 6.
- The cell-expansion lane, if brief 4 finds a non-abelian signed gain that U(1) does not share.
- The centre-projected (purity) form or the local-correlator form, if brief 1 reports that wrapping
  sectors or neutral multiplicity take its budget (D5).
- 3D SU(2), small, testing the scale of the exit (order $\beta$ for SU(2) against $e^{c\beta}$ for 3D
  U(1)). After brief 3.

Then Phase G: the committee meets on the results.
