# Phase L (Claude Opus synthesizer): briefs, providers and run order

Each brief goes verbatim to a model that has read neither plan, followed only by
`../process-appendix.txt` and an output footer. Output paths are relative to
`~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.

| Order | Brief | Provider | Kind | Why this provider | Output path |
|---|---|---|---|---|---|
| 1 | brief-check-crossover.txt | Anthropic (Claude Opus) | targeted check of row 2298 (Codex) | Rule 12 (d) and (g): 2298 is an OpenAI proof whose K3 would steer later briefs and whose failure ends two lines; another provider must check it first. | `library/cmtel-checkcrossover-opus.md` |
| 2 | brief-wall-running.txt | Either; OpenAI preferred | weak-side carry step: prove (14) or give the first failed estimate | OpenAI keeps the second machine busy while 1 runs on Anthropic. Any proof then gets an Anthropic check (rule 12 (a), (d)). | `library/cmtel-wallrunning.md` |
| 3 | brief-crux.txt | Either: only a top model newer than those already used | the crux, any style | Owner rule: new top models get the crux promptly. Rule 13 (g): the current models had the line's two rounds and its repair (rows 2282, 2283, 2298). Run blind to other runs. | `library/cmtel-crux-<model>.md` |

Run order: 1 and 2 now, in parallel. 2 starts with its own GUIDE on the Gaussian rate of (14), so it
need not wait for 1; if 1 finds (14) mis-posed, stop 2. Run 3 on each new top model as it comes
online. 3 replaces the second arm (2b) of the Phase K brief `K-opus/brief-crossover.txt`.

Decision rules (report.md §7 gives the reasons):
- If 1 holds, with or without correction: the direct one-box entrance and the scale-flow lines are
  closed by the failed repair round (rule 13 (g)); 2298's width-projection K3 becomes a checked
  must-avoid in the scope 1 states.
- If 1 finds a step of 2298 FAILS: keep only what 1 certifies. Brief 3 already tells its reader to
  use the check row if it exists.
- If 1 finds (14) mis-posed (wrong normalization, Gaussian rate below (g_1 + kappa)/2, or equivalent
  to a seed): stop 2 and record why.
- If 2 proves (14): check it with Anthropic at once. Then put one question to the committee before
  any further carry run: is there an exit for the homogeneous Wilson wall? Without one the carry
  stays at one step.
- If 2 ends without a decrement beyond width beta^{1/400}: the carry line has had two rounds without
  a lemma on this range (row 2294 and probe 2). The lead labels it K4 with the last failure's kind.
- If 3 returns a step lemma at a named scale in the band that bears on the collective term: check it
  at once with the other provider; then brief its iteration.
- If 3 returns no such lemma: keep brief 3 on file for the next new model.

Not briefed (report.md §7): codex-K `brief-neutral-seed.txt` (I recommend not running it: report.md
§4 LD1); any further one-box or single-scale estimate of the collective term on the current models;
the exit from stiffness (ended: rows 2241/2254, 2252); aspect shortening (row 2301 (8)); the charged
flux bridge as a separate line; field contacts (7) unless the T0 domain needs non-flat tests; checks
of rows 2301 and 2305 (nothing acts on them now); more literature inventories; the effective-action
KP line and bare-beta increments (owner-set).

Owner decisions waiting (report.md §8): whether "E(r) or N(r) on one family" becomes the target
statement (I recommend yes, with the note that for Wilson SU(2) the two are one problem up to a side
factor 2^15 and the open condition (13)); whether codex-K's neutral-seed brief runs; whether the
current models get another crux round (rule 13 (g) says no); whether the effective-action KP line
stays parked.

## Check brief for row 2312 (owner: "Yes, write and run")

Same terms as above: the brief goes verbatim, followed only by `../process-appendix.txt` and an
output footer. The output path is relative to the lane folder.

| Brief | Row checked (author) | Checker | Output path |
|---|---|---|---|
| brief-check-wallrunning.txt | 2312 (Codex gpt-6.2-astra max) | Anthropic (Claude Opus 5.5), under the cross-provider rule | `library/cmtel-checkwallrunning-opus.md` |

Decision rules for its outcome:
- If C2 (the Gaussian coefficient, cited from row 2212) cannot be settled or fails: (3) does not
  stand. Record the decrement as conditional on row 2212, and treat a check of row 2212 (7) as the
  next item before anything builds on (3).
- If C2-C4 hold: record that the weak-side decrement now reaches widths (beta/log^4(2+beta))^{1/15},
  which is still polynomial. No band endpoint moves. The K4 rule for brief 2 above does not apply,
  because the checked decrement goes beyond width beta^{1/400}.
- If C5 and C6 hold: (9) becomes the named next inequality of the carry. Do not brief an attack on
  (9) until the committee has answered the exit question in the rule for brief 2 above (is there
  an exit for the homogeneous Wilson wall?). Theorem K (row 2241, checked by row 2254) and row 2252 leave the carry
  without an exit.
- If C5 or C6 fails: (9) is not a valid reduction of (14). Record the first failing step. The
  superpolynomial carry then has no named next inequality.
- If C7 holds: the single-chart total-variation comparison at s = q goes on the must-avoid list in
  the scope the check states.
