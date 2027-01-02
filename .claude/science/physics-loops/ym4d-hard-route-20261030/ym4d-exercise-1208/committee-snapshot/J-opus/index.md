# Phase J (Claude Opus synthesizer): briefs, providers and run order

Each brief goes verbatim to a model that has read neither plan, followed only by
`../process-appendix.txt` and an output footer. The proposed output paths are relative to
`~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.

| Order | Brief | Provider | Kind | Why this provider | Output path |
|---|---|---|---|---|---|
| 1 | brief-check-oneneutralphase.txt | OpenAI | check of row 2279 (Opus) | Rule 12 (g): the result steers the charged half off the path, so another provider checks it first. | `library/cmtej-checkoneneutralphase.md` |
| 2 | brief-neutral-propagation.txt | Anthropic | proof or model (structural) | It runs at the same time as 1 and must not read it. Anthropic keeps the providers balanced while three OpenAI rows run. | `library/cmtej-neutralprop.md` |
| 3a | brief-crux-ledger.txt | OpenAI | crux attack | Run 3a and 3b at the same time on the newest strongest model of each provider. They must not read each other. | `library/cmtej-cruxledger-openai.md` |
| 3b | brief-crux-ledger.txt | Anthropic | crux attack | As 3a. | `library/cmtej-cruxledger-anthropic.md` |
| 4 | brief-check-ledgers.txt | OpenAI | check of rows 2262 (Fable) and 2271 (Opus) | Rule 12: both notes are by Anthropic models. Brief 3 builds on them, and the team drops (14) because of them. | `library/cmtej-checkledgers.md` |
| 5 | brief-check-columntools.txt | Anthropic | check of rows 2261 and 2272 (both Codex) | Rule 12: brief 3 cites them as paid terms, and 2261 T4 steers away from event-crossing tests. | `library/cmtej-checkcolumntools.md` |
| 6 | brief-ledger-guide.txt | OpenAI (reading model) | literature GUIDE (optional) | Reading and arithmetic go on the cheap reading model. | `library/cmtej-ledgerguide-luna.md` |

Order if only some slots are free: 1, 2, 3a, 3b, 4, 5, 6. Items 1 and 2 are cheap, and their answer
changes the target of every later brief. Item 3 is the crux and should not wait for them.
Items 4 and 5 may run alongside 3. Item 6 runs only in slack.

Decision rules (report.md §6 gives the reasons):
- If 1 holds and 2 proves propagation: the neutral seed becomes the team's target. It is strictly
  weaker than the full seed (rule 13 (d)). The charged flux line closes as off-path. Re-brief the
  crux with the neutral ledgers only, and check 2 with OpenAI at once.
- If 1 fails at the atom or OPE step, or 2 gives a model in its class: the charged half stays on the
  path. Check that model with OpenAI first. Then the charged line gets its one repair round
  (row 2277, the signed physical mass (13) at beta = 1) by a model of a different provider from
  2277's author.
- If 3a or 3b returns a proof: check it at once with the other provider before anything builds on
  it.
- If 3a and 3b both end with the collective term restated: under rule 13 (c) the direct single-box
  entrance has then had two rounds (rows 2261/2262 and 3a/3b) without a proved lemma in the band. Do
  not run a third round of the same brief. Reconvene the committee on the charter's open question:
  is the full-torus finite criterion the right target, or should the team aim at a weaker one (the
  neutral seed; an infinite-volume clustering statement with its own consumer)? That change of target
  is an owner decision.
- If 4 finds that A3 or B5 fails: tell 3a and 3b (if still running) that the corresponding item moves
  from the "unchecked" list to "refuted". If A1 fails, the crux brief's ledger form is withdrawn and
  the plain Phi_2 form stands.
- If 5 finds that A1 or B3 fails: tell 3a and 3b that the column and localization terms are not
  paid.

Lines not briefed (report.md §5):
- the charged flux bridge (rows 2257, 2264, 2277): K4, parked pending 1 and 2;
- the weak reach (rows 2246, 2268, 2275): K4;
- the stiffness window step (rows 2253, 2269, 2278): K4, closed;
- form L (rows 2244, 2256, 2266, 2270, 2273, 2276): closed under rule 13 (g);
- the 0.816009492 claim of row 2272: a bare-beta increment, not checked, not counted;
- field work and another literature inventory.
