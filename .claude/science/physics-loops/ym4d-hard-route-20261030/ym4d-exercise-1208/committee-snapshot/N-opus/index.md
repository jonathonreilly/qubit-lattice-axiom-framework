# Phase N (Claude Opus synthesizer): briefs, providers and run order

Each brief goes verbatim to a model that has read neither plan, followed only by
`../process-appendix.txt` and an output footer. Output paths are relative to
`~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.

| Order | Brief | Provider | Kind | Why this provider | Output path |
|---|---|---|---|---|---|
| 1 | brief-crux.txt | Either: only a top model that has not yet run this crux | the crux, any style | Owner rule: new top models get the crux promptly. Rule 13 (g): the current top models ran the crux and its box form about three times per provider (Anthropic 2259, 2262, 2283; OpenAI 2243, 2261, 2282, 2298), and the repair round (2298, checked by 2310 and 2311) failed. Run blind to other runs. | `library/cmten-crux-<model>.md` |

Run order: run 1 on each new top model as it comes online, one run per model, blind to the others.
A top model of a third provider that has not run this crux also qualifies; the committee's Carbon
could run it when its quota allows. Its output then gets a check by another provider. Claude Opus 5.5
has written committee probes but no crux row; whether it counts as a top model here is the lead's and
the owner's call.

This brief replaces `../M-opus/brief-crux.txt`, `../L-opus/brief-crux.txt` and arm 2b of
`../K-opus/brief-crossover.txt`. Do not run the old texts. The new text adds: the wall decrement as
checked (2318 with 2317); 2319 (Theorem N and the zero-momentum restatement), 2320 and 2321 as found;
two "unchecked; you may challenge" entries from 2319; the translation-invariant label in T7; three
more exclusions in task 3; the consumer for each family; and a request to state the source of each
upper bound. It corrects the Phase M sentence that put the SA cylinder side at a deep-ultraviolet
scale.

No other probe is proposed for the current models. report.md §7 gives the reasons: every candidate
either restates the trace at physical size, carries without an exit, or pays a term at one end; none
names a new source of upper bounds on the excited trace (report.md §6).

Decision rules (report.md §7):
- If 1 returns a proof of E(r) or N(r): a targeted check by another provider at once, naming the
  load-bearing steps. Nothing builds on it before the check passes.
- If 1 returns a lemma at a named scale or coupling inside the band, uniform in the cutoff, bearing
  on the zero-momentum or collective term and not on a term already paid: check it with the other
  provider; then brief its iteration with T1-T8 kept.
- If 1 names a new source of upper bounds on the excited trace without a full lemma: brief that
  source once on a model of the other provider, with the label and Maxwell controls first.
- If 1 returns an obstruction to a style: list it as "unchecked; you may challenge" in the next crux
  text. Check it only if a brief would steer by it (rule 12 (g)).
- If 1 returns no such result: keep the brief for the next new model. Do not re-brief it on the
  same model.
- If the owner reopens the crux on the current models (report.md §8, OD3): run brief 1 once per
  provider, blind to each other. The rules above apply.

Closures to record (report.md §5; the lead labels kill kinds):
- Weak-side wall carry: decrement to beta^{1/15} now checked (2212 (7) by 2318; 2312 (2) by 2317).
  Hold at this step; no exit.
- Spatial trace on odd cubes (2319): Theorem N proved (cross-provider in substance, report.md §2.2);
  the zero-momentum excess restates the gap (13 (d)). Park.
- October pressure anchor (2313, 2320): two rounds without a band lemma (13 (c)); last failure
  K3-like; off path.
- Aspect shortening (2301, 2315, 2321): the repair round by a different provider failed at the
  October couplings (13 (g)). Closed.
- Row 2319's row text says "Not checked by another model"; report.md §2.2 reads its §2 as a
  cross-provider check of codex-M's hand derivation. The lead decides the label.

Not briefed (report.md §7): codex-K `brief-neutral-seed.txt`; any further zero-momentum, cylinder,
FUS or October-increment estimate; repairs of the October anchor and aspect lines; the (9) attack
and C_W; checks of 2309, 2313, 2314, 2316, 2320, 2321's new results and of Theorem N (nothing builds
on them next); more literature inventories; the effective-action KP line and bare-beta increments
(owner-set).

Owner decisions waiting (report.md §8):
- OD1, N(r) as the target: recommend yes, "E(r) or N(r) on one family", re-aiming no lane.
- OD2, the neutral-seed brief: recommend no on the current models.
- OD3, another crux round on the current models: recommend no.
- OD4, weak-side work in parallel: hold the carry at its checked polynomial step.
- OD5, the effective-action KP line: unchanged.
- OD6, whether the bake-off continues on the current models: recommend pausing proof probes until
  a new top model returns the crux or a proposal names a new upper-bound source.
