# Phase I (Claude Opus synthesizer): briefs, providers and run order

Each brief goes verbatim to a model that has read neither plan, followed only by
`../process-appendix.txt` and an output footer. Proposed output paths are relative to
`~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.

| Order | Brief | Provider | Kind | Why this provider | Output path |
|---|---|---|---|---|---|
| 1 | brief-check-thermalport.txt | Anthropic | check of row 2245 (Codex) | Rule 12: the other provider checks. Every attack depends on this consumer. | `library/cmtei-checkthermalport.md` |
| 2a | brief-box-gap.txt | OpenAI | crux attack | Run 2a and 2b at the same time, on the newest strongest model of each provider. They must not read each other. Two providers give two derivations. | `library/cmtei-boxgap-openai.md` |
| 2b | brief-box-gap.txt | Anthropic | crux attack | As 2a. | `library/cmtei-boxgap-anthropic.md` |
| 3 | brief-check-crossing.txt | Anthropic | check of row 2252 (Codex) | Rule 12. The box-gap brief cites its equivalence. | `library/cmtei-checkcrossing.md` |
| 4 | brief-su2-flux-order.txt | OpenAI | proof or counterexample | The open step comes from a Claude note (row 2257). | `library/cmtei-su2fluxorder.md` |
| 5 | brief-check-blocktest.txt | Anthropic | check of row 2247 (Codex) | Rule 12. The box-gap brief cites its propagation theorem. | `library/cmtei-checkblocktest.md` |
| 6 | brief-check-formL.txt | OpenAI | check of rows 2244 and 2256 (both Opus) | Rule 12. Both rows are by one provider. | `library/cmtei-checkformL.md` |
| 7 | brief-lit-tools.txt | OpenAI (reading model) | reading | Reading goes on the cheap reading model. | `library/cmtei-littools-luna.md` |
| 8 | brief-scale-reach.txt | OpenAI | proof or exact obstruction | The window result it extends (row 2246) is a Claude note. | `library/cmtei-scalereach.md` |
| 9 | brief-window-covariance.txt | Anthropic | proof or counterexample (last round of the line) | The open steps (M) and (13) come from Codex notes (rows 2253, 2248). | `library/cmtei-windowcov.md` |
| 10 | brief-formL-noise.txt | OpenAI | repair round, rule 13 (g) | The kill it repairs is by Claude (rows 2244, 2256); a different provider repairs. Start only after 6 holds the kill, or in parallel if 6 is late. | `library/cmtei-formLnoise.md` |

Short-slot order (if only some slots are free): 1, 2a, 2b, 3, 4, 5, 6, 7, 8, 9, 10.

Decision rules (report.md section 6 gives the reasons):
- If 1 finds a failing step in the consumer, stop 2-10 and reconvene with the corrected consumer.
- If 3 finds the equivalence (9) <=> (10)-(11) false, tell 2a and 2b (if still running) that the
  entrance itself, not (9), is the target.
- If 4 finds a counterexample (K1 for slab-to-torus bridges), stop 9.
- If 6 overturns the order-g^0 obstruction, cancel 10 and re-brief form L.
- If 2a or 2b returns a proof, check it at once with the other provider before anything builds on it.

Lines not briefed (see report.md section 5): signed caps (row 2249, K3 proposed, eligible for one
repair, lowest promise); cross-period response (row 2250, parked, off the critical path); Ward
normalization (row 2251, K3 proposed, parked with field work); open crux GEN (row 2259, replaced by
box-gap); direct full-pressure masks (row 2243, folded into box-gap).
