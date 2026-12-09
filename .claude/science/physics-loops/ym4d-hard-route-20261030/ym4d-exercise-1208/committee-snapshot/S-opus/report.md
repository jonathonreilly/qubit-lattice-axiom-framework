# Phase S report (Claude Opus synthesizer)

## 0. Provenance

- **Author.** Claude Opus 5.5, Anthropic synthesizer of Phase S, 2026-12-07. One author. No other model checked this report.
- **Read in full:**
  - FINISH row text of rows 2336, 2337, 2338 and 2339;
  - `library/cmter-check-flat-flow.md` (row 2338) and `library/cmter-crux-grok-4.7.md` (row 2339);
  - `library/cmteq-owner-decisions-neon.md` (row 2337);
  - my Phase R report, index and `brief-crux.txt`;
  - the codex-R report, index and `brief-flat-flow-check.txt`;
  - the process appendix, `prompt-S-opus.txt`, and the tails of `committee.log` and `dispatch-queue.md`.
- **Read in part:**
  - `library/gap-solve23-astra62.md` lines 280-320 ((16)-(19), the source of row 2339's corollary) and its check `gap-solve23-check-opus.md` lines 150-158 and 208-214;
  - `library/cmteq-low-energy-complement.md` (row 2336): section headings, Lemma 3.1, Corollary 3.3, RESULT;
  - FINISH rules 0-13 and the yardstick line;
  - RESULT lines of the Tomboulis and vortex rows (797, 799, 778, 1029) and of row 1002 (K-flow reading);
  - `library/gap-brainstorm-max.md` ideas 32-36 and its rating table, and `gap-brainstorm2-max.md` idea 22;
  - `grok-crux/prompt.txt` (footer); `Q-opus/brief-crux.txt` (grep only); `cmp` of the codex-R and Q-opus crux texts (identical).
- **Not read:** the codex-S output (blind by instruction); the Grok run transcript `grok-crux/run.jsonl`; the SA release files that row 2338 cites.
- **Labels.** CHECKED means checked by the named row, run by a model of another provider. PROVED (unchecked) means one author's written proof. ARGUED, GUIDE and GUESS are mine unless a row is named.

## 1. Result in short

1. No endpoint moved in wave R.
   - The strong endpoint is still 0.816009490 (bare).
   - The weak endpoint is still existential (y_F > 2^2800).
   - No lemma is proved inside the band. No Wilson estimate on the low block or the crossover interface was proved or checked.
2. Row 2338 closes Carbon's Move I-A as tooling.
   - The identity-field subtraction is valid and cutoff-uniform. It pays at most 1/1000 of the budget.
   - The rest of Phi_2 sits in the fold of the normalized coarse integrals. That fold carries the whole trace bound. So the reduction is a restatement under rule 13 (d).
3. Row 2339 spent Grok 4.7's crux slot on the lower-bound side, off both families.
   - Its corollary (Phi_2 -> infinity along beta >= n^32) is one line from a checked source that already states the divergence of the neutral trace there.
   - Its two K3s limit tools for a rigorous small-box obstruction, which nothing needs (owner Q4).
4. The two Phase R syntheses and Carbon's Phase B plan now agree on every routing question that has an action attached (§3). The bake-off has reached a fixed point:
   - every top model known to the lead has run the crux;
   - neither synthesizer can name an untried mechanism that passes G1';
   - the one check the syntheses asked for has returned.
5. Next probes: one held text, nothing to run now.
   - `brief-crux.txt` is the Phase R crux text with rows 2338 and 2339 added, for the next new top model.
   - I propose no current-model proof brief and no check (§6).
   - I propose one owner decision on committee cadence at the fixed point (§7).

## 2. What the new results settle

### 2.1 Row 2338 (Claude Opus 5.5, check of the codex-R derivation of Carbon's Move I-A)

Row 2338 is itself the cross-provider check: an Anthropic model checked an OpenAI derivation. No model has checked the check. The lead's replay covers integer arithmetic only.

What it settles (CHECKED, by row 2338, of the codex-R text):
- **Claim 1 (exact identity).** Phi_2(nL^t) = A(t,n) + 16 log I(t,n) - log I(t,2n). It holds for every admissible step, every real beta, every t and n >= 1. It rests on the normalization "integral of F = Z" in the release.
- **Claim 2 (subtraction bound).** |A(t,n)| <= 32 n^4 sum_{j<t} L^(4j) e^(-a_* L^j n) <= C_* n^4 e^(-a_* n). One step list serves both tori. The release's weaker bound replaces n by nS after the activity comparison; the check stops before that step.
- **Claim 3 (common table at t = k).** It holds, but only on a freshly chosen table that puts the activity predicate Q_A into the private continuum predicate. The table of row 2306 is not shown to carry Q_A. The side threshold depends on g0 through W'.
- **Claim 4 (stopping level t = k + h).** It holds per fixed g0, on a g0-dependent infinite set. Alignment needs L^(h*+1) | r0, so r0 depends on g0. This is allowed: r may depend on fixed construction data.

What it leaves (ARGUED in row 2338, and my reading agrees):
- With |A| <= 1/1000, the seed needs 16 log I(k,n) - log I(k,2n) <= 9/1000 on an infinite common cutoff set. The release bounds log I only extensively, by O((1 + log x_t) n^4).
- By row 2306 C7 (CHECKED), this I-target forces sum_(a>=1) (lambda_a/lambda_0)^D <= e^(1/800) - 1 on the cube. That is the full excited trace, with all sectors. So the I-target is E(r) with a scalar removed. Rule 13 (d) gives no progress for it.
- Row 2338 §4 argues that the I-target fails at every side below the confinement length of a coupling >= 2^1600. This agrees with row 2336 §2. Both are Claude Opus 5.5 runs that use the same physics input (the small-volume spectrum). They are not independent evidence.

Routing consequence. The codex-R decision rule 1 applied: "scalar allowance only", no follow-up. I agree. Carbon's Route I now has no part that is not either tooling (I-A) or the unknown itself (I-B; see my Phase R report R-D1).

### 2.2 Row 2339 (xAI Grok 4.7, new-model crux run on the R-opus text; unchecked)

What it settles:
- **The run.** Grok 4.7 chose a falsification direction: carry the cold-ray spectrum of the gap-solve23 note down to the one-loop ray. It fixed its falsifiers in advance and labelled every step. It proved nothing toward E(r). By rule 13 its crux slot is spent.
- **The corollary** (PROVED by Grok, unchecked). Phi_2(n; beta) -> infinity along every sequence with beta >= n^32. It is off both families: on SA and October, beta = O(log(1/a)), and the admissible lattice sides go up to r/a.
  - Its spectral input is (19) of `library/gap-solve23-astra62.md` (CHECKED HOLDS by `gap-solve23-check-opus.md`).
  - The same source, line 315 (checked), already states that "the periodic neutral excited trace at floor(sn) diverges throughout this joint range". The corollary adds only the cube fold Phi_2 >= 8 log(1 + theta_0(D)) (row 2306 C7, CHECKED).
  - So it is a restatement of checked content in fold form. It is consistent with the small-box picture of rows 2336 and 2338.
- **K3, the error (17) at beta = O(n^23).** The printed error of the Gaussian comparison near flat connections has fourth power n^23/beta times a constant. It does not vanish at beta = O(n^23), and it diverges on the one-loop ray. So that comparison cannot make the small-side obstruction rigorous at the families' couplings.
- **K3, a single exact-flat tube at beta = O(log n).** This repeats the checked equation (21) of the same source.
- **GUIDE V1.** c_m lies in (5.05, 5.21), so e^(-c_m) exceeds e^(1/800) - 1. Grok withdrew its own use of this: lambda_0^m is the top of the twisted kernel, not an untwisted eigenvalue.

My remark on V1 (ARGUED; not new to the record):
- On the cube shape B_0 x D = D^4, a hypercubic rotation moves a time-space twist sheet to a space-space sheet whenever v has one or two nonzero components. For those six v, z_v = Tr(T_m^D)/Tr(T^D), where T_m is the transfer on the box with a spatial ('t Hooft magnetic) twist.
- So the magnetic flux free energy does enter Phi_2, through the electric/neutral factorization of row 2336 §3: E(r) on the cube needs these z_v near one. This is 't Hooft's magnetic-disorder criterion at box scale.
- The record treats twist free energies at length (rows 778-799, 1025-1029, row 2214 §3). On the cold ray this route gives only theta_0 >= 7(1 - zeta)/(1 + 7 zeta), with zeta the largest z_v. That is weaker than Grok's Step B. Nothing changes.

Routing consequence. The R-opus rule for a restatement or K3 applied: record only, no follow-up. I agree. One lesson goes into the held text (§6): a lower bound on Phi_2 in a weakly coupled small box is expected and is not a counterexample to E(r).

### 2.3 What rows 2338 and 2339 do not settle

- E(r) and N(r) stay open on both families. The first unproved step is the same in both rows: an upper bound on the excited time-D weight (twist deficits plus neutral trace) at one fixed side past the crossover, uniform in the cutoff.
- The side placement past the crossover (rows 2336, 2338) is ARGUED twice by one model. No row acts on it, so no check is due (rule 12 (a); my Phase R report §3 gives the trigger).

## 3. Consensus

Sources: R-opus, codex-R, Carbon's Phase B plan, Neon's decisions (row 2337), and rows 2336-2339.

**S-C1. Target.** Unchanged from my Phase R report (R-C1).
- SU(2) first.
- E(r) primary, at one physical side fixed independently of the cutoff, on one family.
- N(r) on October as the alternative.
- Consumers proved; the October consumers and the propagation checked.

**S-C2. One estimate is left: the crossover** (R-C2). Rows 2338 and 2339 both end at it in their own words:
- row 2338: "The first unproved step is that I-target itself";
- row 2339: "First unproved step: the neutral time-D Boltzmann weight at beta = (11/(3 pi^2)) log(D/r) for one fixed physical r on one family".

**S-C3. On SA the side lies past the crossover from a unit-scale coupling >= 2^1600** (ARGUED; rows 2336, 2338). So a proof of E(r) on SA must cover the whole perturbative shelf and the order-one band. On October the same holds from its non-explicit level-0 coupling (row 2313). No tool on file covers either part (R-C3).

**S-C4. Carbon's Move I-A is tooling.** codex-R wrote the derivation and the rule "scalar allowance only". Row 2338 confirmed both the derivation and that the remainder is the whole problem. My Phase R report gave it no slot. All three now agree.

**S-C5. The crux slot goes to new top models only.**
- codex-R: "the next direct attempt belongs to a top model that has never run the crux."
- R-opus: the same (R-C6).
- Neon Q5: "Direct low-block or seed attacks run only as one crux run per newly eligible top model."
- Every top model the lead knows has now run it (§8 corrects my row numbers): Carbon, Neon, Argon, Codex gpt-6.2-astra, Claude Fable 5.2, Claude Opus 5.5 and Grok 4.7.

**S-C6. No current-model proof brief passes G1' now.**
- Both Phase R synthesizers proposed none.
- I searched the record's two brainstorm inventories for ideas never run. The candidates were 3D SU(2) first and continuation in a fundamental Higgs hopping. Both were rated low and recorded with their failing tests (`gap-brainstorm-max.md` table rows 33-34: "NOCRIT in kappa"; "3D open too").
- The remaining styles are K3 or equivalent to the target on file (R-opus §7 list; rows 2252/2263, 2241/2254, 2317, 2310, 2189-2193, 1006-1012 and 2068-2074, 1418-1428 and 2019, 778-799 and 1025-1029 for twist free energies).

**S-C7. What not to spend effort on.** R-C5, plus:
- the normalized coarse-integral fold on SA's torus (row 2338);
- lower bounds on Phi_2 in weakly coupled small boxes or on cold rays (row 2339);
- rigorous small-side obstructions (no consumer while r is free, owner Q4).

## 4. Disagreement that remains

**S-D1. Form of the held crux text.**
- R-opus wrote a short "solve it" text. codex-R kept a byte copy of the longer Q-opus text, with tests T1-T8 and a must-avoid list. The lead used the short text for Grok.
- Grok's run is one data point. It was careful and pre-registered, but it chose the lower-bound side. The longer text would not obviously have prevented that: neither text says that small-box lower bounds do not count.
- My S text keeps the short form and adds that one fact as information (§6). The lead picks one text per model.

**S-D2. Field content and other groups.**
- codex-R gives weight to the scalar-to-mixed extension, growth on mixed words and the step to all compact simple groups. It also sketches a direct correlator route on a dense span of mixed words.
- I agree these are obligations of the final construction (row 2334 limits the SA consumer to the scalar hierarchy). They are downstream of the seed.
- The direct correlator route is the local-stress line, parked by owner Q2.
- Neither synthesizer proposes a run on them now, so this is a difference of emphasis only.

**S-D3. Carbon's Routes I-B, II and III.**
- Carbon weights them 45/45/10. codex-R lists the "decisive next evidence" each would need before it earns proof time. My Phase R report gave them no slot (R-D1 to R-D3).
- Row 2338 removes I-A. Nothing in rows 2338-2339 supplies codex-R's evidence for the rest. So no slot follows under either reading.
- Carbon has not seen rows 2338-2339.

**S-D4. Whether the committee should keep cycling at the fixed point.** This is a process question for the owner (§7). Carbon's and Neon's texts do not address it. Neon's Q5 reversal trigger points to tightening after two or three empty waves.

## 5. The shape of the problem (charter questions, update only)

- **True shape.** Unchanged from my Phase R report §6. Through checked consumers, the SU(2) gap reduces to E(r) at one physical side. Up to a factor of two, E(r) is box-scale 't Hooft confinement (seven twist ratios near one on four boxes) plus a small neutral excited trace. On the cube, six of the seven twist ratios are magnetic-flux ratios (§2.2, ARGUED).
- **Essential difficulty.** One cutoff-uniform upper bound on the excited time-D weight at order-one effective coupling. On SA it also needs control across the shelf from coupling 2^1600 to order one. Rows 2338 and 2339 add two more formulations that end at the same step (identity-field subtraction; cold-ray inheritance).
- **Routes.** No route is ruled in by new evidence. The ones I keep open are those of my Phase R report §6: a new upper-bound source at order-one coupling that uses a quantitative SU(2) fact; a matched crossover in one format; twist free energies as the order parameter.
- **Early signs a route is wrong.** My Phase R list stands, plus one: the route's strongest output is a lower bound on Phi_2 (a small-box or cold-ray statement), not an upper bound at a side past the crossover.
- **Not to spend effort on.** S-C7.

## 6. Next probes and decision rules

| Order | Brief | Kind | Provider | When |
|---|---|---|---|---|
| 1 | `brief-crux.txt` | New-model crux run | Either: a top model that has not run the crux | Held until such a model is online |

Nothing runs now. Reasons:

- **No current-model proof brief.** S-C6: I can name no mechanism that passes G1'. Two Phase R syntheses found none either. If codex-S proposes one, the lead's mechanical Q5 check and the one-per-wave cap decide.
- **No check.**
  - Rule 12 (a) gives a check to a result we build on next, or to an obstruction we act on.
  - Row 2338 is already the check of the only new derivation, and nothing builds on its subtraction.
  - Row 2339's corollary is off both families and repeats checked content (§2.2). Nothing builds on it.
  - The side placement of rows 2336/2338 has no action attached (Q4).
- **No literature row.** No new path opened (rule 1 and the re-run rule fire only on a new path). The daily arXiv method scan already covers new methods.

**Changes from the R-opus `brief-crux.txt`** (the new text replaces it for this synthesizer):
- row 2338 added under "What is paid": the identity-field scalar is paid, and the remainder is the normalized coarse fold;
- row 2338 §4 added to "Where the side must be", labelled ARGUED, same model as row 2336;
- row 2339 added to the earlier attempts, with its corollary and its K3 on (17);
- one sentence on what a counterexample to E(r) must show: failure on one family at every admissible fixed side, at all late cutoffs. A lower bound in a small box or on a cold ray is not one;
- a pointer to the twist and vortex rows (778-799, 1025-1029);
- "three providers" becomes "four providers".

**Decision rules for a return of brief 1** (unchanged from Phase R, plus the last item):
- **A proof** of E(r), N(r) or another sufficient estimate with its consumer:
  - a targeted check by another provider at once, naming the load-bearing steps;
  - if it uses the electric/neutral factorization, the check includes row 2336 Lemmas 3.1-3.2;
  - if it uses the identity-field subtraction, the check includes the fresh-table condition of row 2338 Claim 3;
  - nothing builds on it before the check passes.
- **A cutoff-uniform Wilson lemma on part of the excited trace at an admissible side**, with its remaining budget and the Wilson property that the comparators lack:
  - a check by another provider;
  - then the next synthesis briefs its iteration.
- **A new source of upper bounds at order-one coupling:**
  - first a check that it fails on Maxwell, weak U(1) and a spectator;
  - then a check of its Wilson step.
- **A counterexample** to E(r) or N(r) on a family (K1), meeting the quantifiers in the brief: a targeted check at once (rule 12 (g)). It does not steer before the check passes.
- **A restatement, a K3 for one style, or a lower bound off the admissible sides:**
  - record it;
  - keep the text for the next new top model;
  - no follow-up on current models.

## 7. Owner decisions (for the lead to route through Neon, per the owner's standing instruction)

**OD-S1. Committee cadence at the fixed point.**
- Situation:
  - Waves Q and R produced no checked Wilson estimate on the low block or the crossover interface. If codex-S also proposes no gated brief, wave S runs nothing.
  - No eligible top model is online.
  - Each further phase costs two synthesizer runs and changes no dispatch.
- Options:
  - (a) Keep running a phase after every wave, as now.
  - (b) Pause the phases until a trigger:
    - a new top model comes online (run its crux, then one phase on the return);
    - the daily method scan or any row names a mechanism that a synthesizer judges passes G1' (then one phase writes its brief);
    - the owner changes the target or the gate.
  - (c) Relax Q5 now and allow current-model proof briefs without G1'.
- My recommendation: (b).
  - Neon's own Q5 trigger says to tighten, not relax, after two or three waves with no checked Wilson estimate.
  - (b) spends nothing until something new exists. Rows 2330-2339 show that new models and cross-provider checks were the only sources of checked content in these waves.
  - Reversal: any trigger in (b), or a codex-S brief that passes the gate.

**OD-S2 (optional). A committee exercise by Grok 4.7.**
- Carbon ran the blind and record-informed exercise at the owner's request (carbon2/A, B). Grok 4.7 has not.
- It costs no current-model proof slot and uses an allocation the owner called ample.
- Its plan would enter a phase only if it names a mechanism that passes G1'.
- My recommendation: yes, once, at low priority. Carbon's exercise found no route outside the record, so the expected yield is low.

**Still open from earlier phases:** OD5 (record the effective-action classes of rows 2194, checked, and 2195, unchecked, on the yardstick).

## 8. Corrections to my Phase R report

- §2.2 cited "Neon (rows 1456, 1614), Argon (1293)" and "Grok 4.7 has run reading rows only (826, 854)". Those numbers are line numbers of FINISH.md, not row numbers. The rows are:
  - Argon: 1205 and 1207;
  - Neon: 1368 and 1526, and many solve rows from 1528 to 1765;
  - Grok: 742 and 770.
- The lead's eligibility text uses the right Grok rows. The conclusion (Neon and Argon have run the crux) is unchanged.

## 9. Not checked, and limits

- This report is one synthesizer's reading. No other model checked it.
- §2.2's remark on cube rotations and magnetic twists is my argument. I did not write it out with the sheet conventions of row 2336 Lemma 3.1, and no model checked it. Nothing in §6 depends on it.
- I did not read the SA release files behind row 2338, or re-derive its Claims 1-4.
- I did not read the Grok transcript. I judged row 2339 from its note and the cited source lines.
- My search for untried mechanisms covered two brainstorm inventories, the Tomboulis/vortex rows, the K-flow reading and the R-opus list. It was not a full audit of 2339 rows.
- My list of models that have run the crux comes from row searches by model name, not a full audit.
