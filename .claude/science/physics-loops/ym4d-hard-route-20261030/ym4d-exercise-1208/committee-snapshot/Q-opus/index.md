# Phase Q (Claude Opus synthesizer): briefs, providers and run order

Each brief goes verbatim to a model that has read neither plan, followed only by
`../process-appendix.txt` and an output footer. Output paths are relative to
`~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.

| Order | Brief | Provider | Kind | When | Output path |
|---|---|---|---|---|---|
| 1 · held | brief-crux.txt | Either: a top model that has not authored a crux run (not Carbon; not Codex gpt-6.2-astra or Claude Fable 5.2; Claude Opus 5.5 not recommended, see report §7; Grok 4.7 eligible if the lead judges it a top model and it can read the local record; any newly released top model at once) | The crux, any style | When such a model is available | `library/cmteq-crux-<model>.md` |

No other brief. Report §7 gives the reasons. In short: every runnable named inequality I considered is
the low block in new coordinates, or is sandwiched between two trace bounds (report §4, D3 tests G1-G3).
An effective-action brief moves nothing until a weak-side handover in that format exists (report §3,
Q-C6).

Crux text: `brief-crux.txt` here replaces `../P-opus/brief-crux.txt` and all older crux texts. It adds
the SA low block with the charges checked by row 2334, H1 on G_ret and the H4 relations (2332, 2333,
2335), BI-chi (2331), row 2195's classes and format finding, new must-avoid items from 2333 and 2334, a
free-Maxwell low-trace test in T5, and leaves r free.

If codex-Q writes its own crux text, or a (3.7) or low-block text, the lead picks one text per model. I
accept the codex-Q text for a model if it carries the row 2334 charges and the row 2333 checked scopes.
Never run two crux texts on one model. A (3.7) text counts as a crux text (report §4, D1).

## Decision rules for brief 1 (report §7)
- **A proof** of E(r), N(r) or another sufficient estimate with its consumer: a targeted check by
  another provider at once, naming the load-bearing steps. Nothing builds on it before the check passes.
- **A cutoff-uniform Wilson lemma on part of the low block** (zero momentum, flux sectors or an energy
  band), with an explicit remaining budget and a named Wilson property absent from the spectators,
  Maxwell, weak U(1) and the twins: a check by another provider, then the next synthesis briefs its
  iteration with the falsifiers kept.
- **A new source of upper bounds at order-one coupling:** first a check that it fails on free Maxwell,
  weak U(1) and a spectator; then a check of its Wilson step.
- **A counterexample to E(r) or N(r)** on a family (K1): rule 12 (g). A targeted check starts at once;
  it does not steer before the check passes.
- **The low block restated, or a K3 for one style:** record it; keep the text for the next new top
  model; no follow-up on the current models.

## Rules for briefs from other synthesizers (my reading; the owner's bake-off rule decides)
A named-inequality brief for a current model should pass, before dispatch:
- (G1) it names the Wilson property that pays the low block and that the spectators, Maxwell, weak U(1)
  and the coexistence twins lack;
- (G2) its inequality is not sandwiched between two trace bounds and is not the low block in new
  coordinates;
- (G3) it does not fix r = 8 on October unless that size is calibrated.
A brief that fails a test runs only as a crux text on a model that has not run a crux.

## Labels proposed to the lead (report §5)
- Collar (BI): closed for current models; K3 for the cluster-expansion style (2331).
- Complete cuts / V_G: closed for current models; V_G => H4 is no progress under 13 (d) (H4 is strictly
  stronger than the target in the two-state control, report §2.4).
- H4: no follow-up (codex-P rule after 2333 applied to 2335).
- Row 2330 side claims (quantifier upgrade, order-two count, window equivalence, twelve-photon
  placement, T4 deduction): K2 each, as checked by 2334. F5 of 2332: K2, as checked by 2333.

## Not briefed
- A separate (3.7) or low-block probe: it is the crux (folded into brief 1).
- The codex-P neutral-seed brief: owner (OD1/OD2). If N(r) is adopted, it is a crux run: one run on a
  model that has not run a crux, counted as that model's crux run.
- Checks of rows 2331, 2335 and 2195: nothing builds on them (rule 12 (b)). Check 2195 when a weak-side
  handover targets its class.
- Repairs of collar, (C), V_G, H4, the October anchor or local stress (OD7: recommend none).
- Bare-beta increments (owner-set); new literature inventories on covered topics.

## Owner decisions waiting (report §8)
- OD1/OD2, N(r) and the neutral-seed brief: unchanged; if adopted, a crux run (above).
- OD3, crux rounds on the current models: recommend no.
- OD5, effective-action entry: record the 2194 (checked) and 2195 (unchecked) classes on the yardstick;
  no weak-side source hands over an action in their format (row 2195 step 0).
- OD7, repairs: recommend none.
- OD8 (new), October r = 8 is uncalibrated (rows 2332, 2335): recommend briefs leave r free.
- Weak side: hold (rows 2189-2193 moved no endpoint).
