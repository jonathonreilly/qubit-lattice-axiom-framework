# Phase K (Claude Opus synthesizer): briefs, providers and run order

Each brief goes verbatim to a model that has read neither plan, followed only by
`../process-appendix.txt` and an output footer. The proposed output paths are relative to
`~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.

| Order | Brief | Provider | Kind | Why this provider | Output path |
|---|---|---|---|---|---|
| 1 | brief-check-neutralprop.txt | OpenAI | check of row 2281 (Opus) | Rule 12 (g): 2281 steers the target statement, and the owner's open question waits on it. The author is Anthropic. | `library/cmtek-checkneutralprop.md` |
| 2a | brief-crossover.txt | OpenAI (astra max) | crux, one repair round (rule 13 (g)) in the scale-moving style | Not Fable 5.2, which wrote the last failed round of this style (2283). OpenAI has not yet run the scale-moving style from the anchor. | `library/cmtek-crossover-openai.md` |
| 2b | brief-crossover.txt | Either: any newer top model, if one is online | same, blind to 2a | Owner rule: new top models get the crux. Skip 2b if no newer model exists. | `library/cmtek-crossover-<model>.md` |
| 3 | brief-uv-anchor.txt | Anthropic | proof or exact missing estimate | Balances 2a. It must not read 2a or 2b. | `library/cmtek-uvanchor.md` |
| 4 | brief-scale-guide.txt | OpenAI (reading model) | literature and numerical GUIDE (optional) | Reading and arithmetic go on the cheap reading model. | `library/cmtek-scaleguide-luna.md` |
| 5 | brief-check-mixedgrowth.txt | Anthropic | check of row 2296 (Codex) (optional) | The author is OpenAI. Field side; slack only. | `library/cmtek-checkmixedgrowth.md` |

Order if only some slots are free: 1, 2a, 3, 2b, 4, 5. Probe 1 is cheap and fixes the target
statement. Probes 2a and 3 are the crux and its base; start them at once, in parallel. Probes 4 and 5
run only in slack.

Decision rules (report.md §6 gives the reasons):
- If 1 holds: the owner decides whether N(r) becomes the team's target statement. Brief 2 already
  accepts N(r). Close the charged flux line as a separate line, and close the spatial-doubling route
  of row 2291.
- If 1 fails at Theorem 7.1 or at the use of S12: the full seed stays the target, and row 2291's
  spatial step returns as the neutral path's open link. Check the counterexample with Anthropic
  before it is used.
- If 2a or 2b returns a proof or a step lemma at a named scale that bears on the collective term:
  check it at once with the other provider before anything builds on it. Then brief the iteration
  of that step.
- If 2a (and 2b, if run) return no such lemma: close the direct one-box and scale-flow entrance lines
  (K4 after the repair round). Keep brief-crossover.txt on file and run it on each new top model as
  it comes online. Brief no more single-scale crux probes.
- If 3 proves the anchor: record it as the base of the scale-moving style and pass it, as a proved
  input, to any rerun of brief 2. If 3 reduces the anchor to an open item of the existence work:
  record that the gap and the existence of the theory share that input, and put it on the gap's
  critical path.
- If 4 shows that Phi_2(r) is not monotone across the crossover: tell any rerun of brief 2 that the
  guide excludes mechanisms that carry one monotone quantity (a guide, not a proof).

Lines not briefed (report.md §5): the charged flux bridge, the neutral spatial volume, the replica
seams, the neutral slice and resolution, the odd susceptibility, the signed stiffness, the compact
block, form L, the aspect-two neutral form (EV-STEP), the magnetic-branch condition (13) of row 1161,
the identification of the phase x* with the selected actor, more literature inventories, the
owner-set effective-action KP line, and bare-beta increments, including the 0.816009492 claim of
row 2272.

## Check briefs for rows 2299, 2300 and 2303 (owner: "Yes, write and run")

Same terms as above: each brief goes verbatim, followed only by `../process-appendix.txt` and an
output footer. Output paths are relative to the lane folder.

| Brief | Row checked (author) | Checker | Output path |
|---|---|---|---|
| brief-check-uvanchor.txt | 2299 (Claude Fable 5.2) | OpenAI (Codex gpt-6.2-astra max). It needs the read-only SA release checkout on the Mac mini. | `library/cmtek-checkuvanchor-astra62.md` |
| brief-check-slowlevels.txt | 2300 (Claude Opus 5.5) | OpenAI (Codex gpt-6.2-astra max). Step C2 is the codex-K rule: check the count by a different mathematical method. | `library/cmtek-checkslowlevels-astra62.md` |
| brief-check-walltail.txt | 2303 (Codex gpt-6.2-astra max) | Anthropic (Claude Opus 5.5), under the cross-provider rule. | `library/cmtek-checkwalltail-opus.md` |

The three checks are independent and can run in parallel. The slow-level count goes on record as
checked only if both 2299 and 2300 hold.
