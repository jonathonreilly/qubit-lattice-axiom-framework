# Phase Y, Y-opus: briefs and run order

Member: Claude Opus 5.5 (FINISH row 2477), 2026-12-17. Reasons are in report.md, sections 5-9.

Each brief goes verbatim to a model that has read neither plan, followed only by the fixed process
appendix (~/ym4d-lead/committee/process-appendix.txt) and a footer with its output path. The check
brief's footer also names INPUT (the return to check) and BRIEF (the brief that run received; default
~/ym4d-lead/committee/Y-opus/brief-crux-y.txt).

## Run order

| Order | Brief | Kind | Settles or advances | Provider | Start |
|---|---|---|---|---|---|
| 1 | brief-crux-y.txt | research (crux, "solve it") | S1 on one family, in any form with its consumer: the weak-to-strong crossover at the physical scale | OpenAI: gpt-6.3-astra, persistent mode, laptop | At the laptop Codex reset (Codex said retry on 2026-12-21) |
| 2 | brief-crux-y-check.txt | check, cross-provider, highest effort | Correctness, scope and scale of order 1's return; whether any new input is progress (proved, or strictly weaker) | Anthropic: Claude Opus 5.5 max, or Claude Fable 5.2 max | On order 1's return |
| 1b (optional) | brief-crux-y.txt | research (crux) | as order 1, by another provider | Google: gemini-4-neon-xhigh (agy, one session) | When the single Google session is free after row 2478, and only if the owner or the lead decides that Neon is eligible under G2 (see "Gates") |
| 2b | brief-crux-y-check.txt | check, cross-provider, highest effort | as order 2, for 1b's return | OpenAI: gpt-6.3-astra (Mac mini slot after its reset, 2026-12-22 15:37Z); Anthropic if earlier | On 1b's return |
| 1c (optional) | brief-crux-y.txt | research (crux) | as order 1 | Anthropic: Claude Fable 5.2 max, laptop | Before the Codex reset, only on the owner's word (see "Gates") |
| 2c | brief-crux-y-check.txt | check, cross-provider, highest effort | as order 2, for 1c's return | OpenAI after the reset, or Google Carbon or Neon | On 1c's return |

## Provider reasons

- Order 1. The crossover needs the most capacity the team has. gpt-6.3-astra in persistent mode is the
  strongest long-run capacity on file (row 2453 ran for four days). The owner asked on 2026-12-15 to
  use all Astra bandwidth. Its persistent attacks on the crux (rows 2470, 2474) stopped at the usage
  limit without a RESULT, on briefs that no committee wrote (the row 2476 note). The Phase W crux text
  ran on gpt-6.3-astra max for 54 minutes only (row 2437). No persistent run has had a committee crux
  text.
- Order 2. Rule 12 (d): Astra-written proofs get Claude checks. Rule 14 (b): a verdict that would
  reject work needs the highest effort and two providers other than the author; the brief says so.
- Order 1b. Neon has not run a committee crux text (rows 2431, 2432 and 2437 ran on Fable 5.2, Carbon
  and gpt-6.3-astra). Row 2047 gave Neon a crux sketch on 2026-12-01, before the gates. Whether that
  counts as its crux run is a decision for the owner or the lead. If 1b runs, its check goes to OpenAI
  (rule 12 (d): agy-written notes get Codex checks). Only one Google session runs at a time, and row
  2478 (Carbon) holds it now.
- Order 1c. The owner asked on 2026-11-29 to use the laptop Fable allocation on crux rows when there
  is room. G2 defers a second crux run on Fable (row 2431 was its run). Only the owner can settle that.

The Mac mini persistent slot (reset 2026-12-22 15:37Z): use it for order 2b if 1b ran. Otherwise, if
the owner wants every persistent slot used (owner 2026-12-15), it may run brief-crux-y.txt as a second
attempt. Two runs of one brief on one model are two attempts, not a check of each other.

## Gates (row 2337 Q5; the lead checks them mechanically)

- G3 (no hardcoded physical side): both briefs leave the side free. Pass.
- G2: brief-crux-y.txt is a direct attack on the seed and its equivalents. G2 lets such attacks run
  only as one crux run per newly eligible top model. Order 1 rests on the owner's 2026-12-15
  instruction; order 1b on an eligibility decision; order 1c on the owner's word. G2 is Neon's
  recommendation applied by the lead (row 2337). It has not had the rule 14 (b) checks, so it can
  defer a run but not reject one. The check brief is exempt: checks are exempt.
- G1': the crux brief names no mechanism, because crux briefs say "solve it" (owner 2026-11-18). Its
  falsifier requirement is the first item of its DELIVERABLE, and its controls are Maxwell, weak 4D
  U(1), weak 5D SU(2), the coexistence twins, a spectator and a thin slab.

## Footer suggestions (the lead decides)

- Crux runs: output LANE/library/cmtey-crux-<model>.md, with scripts and Lean in LANE/ym4d-cmtey-crux-<model>/.
- Checks: output LANE/library/cmtey-crux-<model>-check.md; INPUT the run's output; BRIEF
  ~/ym4d-lead/committee/Y-opus/brief-crux-y.txt.

## Kill rule for this plan

If order 1 (and 1b or 1c, if they run) brings back no proved statement that its check confirms at the
physical scale of a family or strictly inside the band, then: no further run of brief-crux-y.txt on
current models; the text is held for the next newly eligible top model (owner 2026-12-02: new top
models get the crux promptly); committee phases pause until a row 2340 trigger. Returns that hold only
criteria, equivalent forms or controlled-regime results count as "no proved statement" for this rule.
If a return brings a checked statement at the physical scale, or strictly inside the band, that tells
SU(2) apart from a listed control, the committee reconvenes to make it the next crux input.

## Superseded

- committee/X-opus/brief-crux-x.txt (the held crux text) and brief-crux-x-check.txt. They predate rows
  2437-2476 and the outside thread. brief-crux-y.txt and brief-crux-y-check.txt replace them.

## Not briefed, and why (report.md section 7)

- New consumers or equivalent forms of the crux, from the lane, the notebook or the thread.
- A review of the outside thread as a whole (its 37 requests) or of build.md as a whole. Check only a
  text that a crux run builds on (rules 12 (a), 12 (d)).
- The November premises (the H2 Lean replay of row 2471, the graph-evaluator identification of row
  2472) before a crux form is proved on that family (rule 12 (b)).
- Weak-side explicitness and a smaller per-cell decay in the effective-action class: neither is on the
  seed's critical path, because the seed may use non-explicit witnesses and propagation is proved.
- Bare-beta increments (owner 2026-12-05).
- Crux briefs written by the lead (the row 2476 note).

## Skeleton

skeleton.md proposes a bookkeeping amendment to LANE/library/cmtev-skeleton-r1.md (a conditional row
S1g for the November cube test and a state note). It adds no test. The briefs do not depend on it.
