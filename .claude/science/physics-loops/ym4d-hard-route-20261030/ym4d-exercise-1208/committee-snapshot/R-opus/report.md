# Phase R report (Claude Opus synthesizer)

## 0. Provenance

- **Author.** Claude Opus 5.5, Anthropic synthesizer of Phase R, 2026-12-07. One author. No other model checked this report.
- **Read in full:**
  - FINISH rows 2336 and 2337 (row text);
  - `library/cmteq-low-energy-complement.md` (row 2336) and `library/cmteq-owner-decisions-neon.md` (row 2337);
  - my Phase Q report, index and `brief-crux.txt`;
  - the codex-Q report, index and `brief-low-energy-complement.txt`;
  - Carbon's Phase B plan `carbon2/B-carbon.md`;
  - the process appendix, `committee.log` (tail) and `dispatch-queue.md` (tail).
- **Read in part:**
  - Carbon's blind plan `carbon2/A-carbon.md` (§§1-4.1);
  - `library/cmte-pressure-opus.md` (row 2214), lines 125-170;
  - `library/cmtek-checkuvanchor-astra62.md` (row 2306), C2-C5;
  - FINISH rules 12 and 13 and the yardstick line;
  - RESULT lines of rows 1006-1012, 1418-1428, 2189-2197, 2206, 2241, 2245, 2252, 2254 and 2263;
  - the row index for Neon (1456, 1614), Argon (1293) and Grok (826, 854).
- **Not read:** the codex-R output (blind by instruction).
- **Labels.** CHECKED means checked by the named row, run by a model of another provider. PROVED (unchecked) means one author's written proof. ARGUED, GUIDE and GUESS are mine unless a row is named.

## 1. Result in short

1. No endpoint moved in Phase Q.
   - The strong endpoint is still 0.816009490 (bare).
   - The weak endpoint is still existential (y_F > 2^2800).
   - No lemma is proved inside the band.
2. Row 2336 proved no Wilson bound.
   - Its twist identities are row 2214 §3's "charged change as twists", now with a written proof and a time-D, four-shape form.
   - The lead's rule-3 label ("a new expression for the same unknown") is right.
3. Row 2336's ARGUED s = 2 obstruction does not need an independent check now.
   - Nothing acts on it: the owner's Q4 decision leaves r and s free, which closes no side.
   - Rule 12 (a) gives a check only to an obstruction we act on.
   - The trigger for a check is in §3.
4. Row 2336 sharpens the shape (ARGUED).
   - On SA the seed can hold only at a side past the confinement crossover.
   - At such a side the checked charges of rows 2330/2334 remove only ultraviolet states.
   - So the "low block" is the whole physical spectrum of the box.
   - E(r) is box-scale confinement plus a neutral gap, at order-one coupling.
5. Carbon's Phase B plan agrees with the record on the shape and on what not to do. Each of its three routes does one of the following (§5):
   - fails the owner's gate G2;
   - restates the target (row 2252, checked by 2263);
   - sits on a line the owner parked (Q2).
6. Next probes: one.
   - It is the crux, rewritten as a short "solve it" text (`brief-crux.txt`), for a top model that has not run the crux.
   - No such model is online, so it is held.
   - I propose no current-model proof brief and no check (§7).

## 2. What the new results settle

### 2.1 Row 2336 (Claude Opus 5.5, codex-Q brief; unchecked)

PROVED (unchecked; integer steps in Lean, replayed by the lead, exit 0):
- **Lemma 3.1.** Z^v = Tr(T^D V_v) is the periodic Wilson integral with one sheet of temporal plaquettes sign-flipped, and 0 < Z^v <= Z.
- **Lemma 3.2 and (3.1).** The charged weight is (Z - Z_0)/lambda_0^D, with Z_0 = (Z/8) sum_v z_v.
- **Corollary 3.3.** E(r) implies sum_(v != 0) (1 - z_v) <= 1/100 on the cube D^4.
- **Proposition 3.4.** A lower bound on R_j by the seven twist ratios.

My reading:
- **The decomposition is already on file.**
  - Row 2214 §3 (`cmte-pressure-opus.md` lines 135-160) writes log Z(n^3 x t) = t log lambda_0 + X_n(t) + log(1 + rho_n(t)).
  - By Fourier inversion it writes 1 + rho = 8Z / sum_k Z_k.
  - It labels the twist step ARGUED. It also says "Z_0 is not cubic symmetric, so the neutral-only defect has no counterpart" of the propagation.
- **What row 2336 adds:** a written proof of the positivity and of the sheet form, the time-D statement on the four shapes, and the R_j lower bound.
- **An exact factorization** follows in two lines from Lemma 3.2 (PROVED here; unchecked):
  - 1 + theta_j(t) = (8 / sum_v z_v^(j)(t)) (1 + theta^neu_j(t)).
  - With the checked fold bounds, E(r) holds if sum_j w_j [-log avg_v z_v^(j)(D) + log(1 + theta^neu_j(D))] <= 1/200.
  - E(r) implies the same sum is at most 1/100.
  - So E(r) is, up to a factor of two, the 't Hooft twist free energy on the four boxes plus the neutral excited trace.
- **This is a restatement, not an estimate.** It names the two physical halves of the unknown. Neither half has a Wilson bound. The crux brief states it as information.

ARGUED in row 2336. The inputs are one-loop running, the SA floor (CITED from checked rows 2306/2330) and the published small-volume spectrum, read through a fetch summary.
- On SA the inverse coupling at the unit scale is at least 2^1600 at every late cutoff (CHECKED, row 2306 C3-C4).
- A box of side r = 2^s r_0 with s log 2 + log r_0 much less than 2.69 y is a weak-coupling small box.
  - There the neutral zero-mode tower and seven electric-flux levels sit near the vacuum.
  - So Phi_2 >= 8 log 8, and E(r) fails there, including at s = 2.
- The seed can hold only past the crossover, at about s >= 3.88 W' + O(1).
  - W' is finite and not explicit, so such a fixed s exists in principle.
  - That side is fixed and independent of the cutoff.

Consequence for the Phase P "progress" (ARGUED; my arithmetic on checked constants):
- Rows 2330/2334 pay all weight above c_j = (Sigma_j + 14 log 2)/(1 - 2^-s), with Sigma_j = 2^(j-3) S_0 r_0 r^3.
- Row 2336 §2.1 cites r_0 >= 2^52. With that, c_j exceeds S_0 2^200 already at s = 2. Past the crossover it is larger by a further factor of about 2^(3(s-2)).
- A physical state at a side of a few correlation lengths has box energy of order one to ten (GUIDE).
- So the "low window" contains every physical state, and its rank bound 26 exp(4 Sigma_j/3) carries no information.
- The checked charges are correct. They are cutoff-uniform ultraviolet control at a fixed side, not progress on the gap.
- codex-Q's report already noted that the rank-times-weight threshold "grows as r^3".

### 2.2 Row 2337 (owner decisions through Neon; unchecked)

These decisions bind my briefs. What they fix:
- **Q1:** the target is "E(r) or N(r) on one family", with E(r) primary. The held neutral-seed brief does not run.
- **Q2, Q3:** no repair of the October anchor, local stress or unrestricted (C). Row 2331 is recorded as a collar (BI) run.
- **Q4:** r is free, and so is SA's s. No calibration study.
- **Q5:** every current-model proof brief carries a gate header:
  - G1': an untried mechanism, with falsifiers stated in the brief;
  - G2: the blocklist;
  - G3: no hardcoded side.

  Checks and new-model crux runs are exempt. At most one gated brief runs per wave when the other synthesizer proposes none.

Two remarks for the lead (logistics, not science):
- **G2 coverage.** Q5's G2 lists "(3.7)/L_low, (BI)/(BI-chi), H4/cylinder tail" and "known restatements of the low block". By §2.1 the twist-ratio half and the neutral-fold half are known restatements (row 2214 §3, row 2336 §3). In my reading they already fall under G2.
- **Crux eligibility.** Neon's note says Claude Opus 5.5 "has now effectively spent its crux-equivalent run in row 2336".
  - Every current top model has run the crux: Neon (rows 1456, 1614), Argon (1293), Carbon (2330), Codex gpt-6.2-astra, Claude Fable 5.2 (rows 2243-2298) and Opus 5.5.
  - Grok 4.7 has run reading rows only (826, 854).
  - Row 826 ran Grok "headless, web search only", so it may not be able to read the local record.

### 2.3 Carbon's committee exercise (gemini-4-carbon-high; not checked)

**Blind plan (A).** A standard three-regime plan:
- a computer-assisted crossover bridge at bare couplings 1.4-4.5;
- a heat-kernel bare action;
- outward-forest Dobrushin-Shlosman contraction.

Carbon's own Phase B ledger withdraws the action switch, the interval-RG crossover and the worst-pin contraction, against the record (rows 1842-2197, 2016-2112).

**Phase B plan, three routes (45/45/10):**
- **Route I:**
  - push Phi_2 to SA's coarse torus (MassOfTheFlow, ValuesAtFlatOnTwoTori);
  - then bound (3.7) or H4 with a smeared block-holonomy filtration and annealed block-disagreement percolation at non-kink couplings.
- **Route II:**
  - extend the checked wall running (rows 2312, 2317, 2318) from polynomial to exponential widths, by multiscale downward coupling integration;
  - add a ramped twist and an exit paired with bare log-affinity;
  - run a Monte Carlo GUIDE on the sign of e_2D - e_D.
- **Route III:**
  - audit October's drift schedule for the cross-scheme offset (TC) of row 2313;
  - port the seed to all groups through simply connected covers.

What I take from it:
- Its shape (§2), its five comparator theories (§3.2) and its list of what not to do (§7) match the record and both Phase Q plans.
- Its admissibility rule, "every bound annealed, never a supremum over adversarial pins" (§3.3 item 4), is a fair one-line summary of rows 2016-2028 and 2328-2333.

## 3. Does row 2336's s = 2 obstruction merit an independent check?

No, not now. Reasons:
- **It is not a Wilson lower bound.** It rests on one-loop running beyond SA's stated flow and on a literature spectrum read through a fetch summary. codex-Q's rule 3 gives a check to "a Wilson lower bound on the true low trace or on the pressure that would change routing".
- **It changes no routing.**
  - Q4 leaves r and s free, and a solver may still choose s = 2.
  - No line closes, and no must-avoid item is written from it.
- **The rule.** FINISH rule 12 (a): "every obstruction we act on" gets a cross-provider check; "an obstruction we do not act on gets none."
- **It agrees with the prior consensus:**
  - Q-C3 of my Phase Q report;
  - Carbon B §3.1;
  - codex-Q: "The mass gap, the pressure entrance E(r) and the crossover remain open."

  Its one quantitative claim, the side lying past the crossover, has the same scale as the older GUIDES (rows 2283, 2286, 2302).

**Trigger for a check** (OpenAI or Carbon, rule 12 (a)):
- **When:** any brief, synthesis or lead label that records a small SA side as K1 or as a must-avoid item, or fixes a side on the obstruction's basis.
- **What the check then covers (row 2336 §2.1-2.3):**
  - the cited floor;
  - the box-energy conversion E = r times the physical energy;
  - the C7 lower bound Phi_2 >= 8 log(1 + theta_0(D)) (CHECKED, row 2306);
  - the proviso on r_0;
  - whether any step can be made rigorous with what is on file.
- **Row 2336 §3 (Lemmas 3.1, 3.2):** checked when a proof builds on them, for example a crux return that uses the factorization of §2.1.

## 4. Consensus

The sources are Q-opus, codex-Q, Carbon B, Neon's decisions and row 2336. All four plans now agree on the following.

**R-C1. Target.**
- SU(2) first.
- E(r) as the primary target: one fixed physical side, independent of the cutoff, on one family (SA or October).
- N(r) on October as an alternative (Neon Q1).
- The consumers are proved. The October consumers and the propagation are also checked (rows 2206, 2245/2260/2274, 2281/2297).

**R-C2. One estimate is left, and it is the crossover.**
- E(r) is a finite-volume statement at a side of a few correlation lengths, uniform in the cutoff.
- By §2.1 it is box-scale 't Hooft confinement (the seven twist ratios near one on each shape) plus a small neutral excited trace, at order-one effective coupling.
- No tool on file reaches order-one coupling in 4D at a fixed physical size:
  - row 2325 for the census (CHECKED);
  - rows 2194/2197 for the effective-action class;
  - rows 1847 and 2189-2193 for the weak side.
- The plans say the same thing in their own words:
  - Carbon: "The entire difficulty concentrates in proving one ... scale-crossing estimate across the Order-One Band".
  - codex-Q: "the weight carried across positive physical time by all collective states".
  - Row 2336: "a confinement statement at order-one coupling".

**R-C3. The uncontrolled range has two parts.**
- **Weak control stops early:**
  - at SA's floor: inverse coupling at least 2^1600 at the unit scale; the release form cannot go below 2^2881 (row 1847);
  - or at the explicit lanes' 2^(2^41) (row 2189).
- **Strong control stops** at bare 0.816, or at an effective head of 7/10 with single-cell remainders near 1e-137 (row 2197).
- **In between** lie a long perturbative shelf and the order-one band. Carbon names the same two parts: its "weak-coupling shelf" and "order-one band".

**R-C4. The comparator theories.** All plans use these:
- weak U(1) and Maxwell;
- weak 5D SU(2);
- the coexistence twins;
- the neutral spectator and per-torus normalization;
- a massive free field (as a strength test).

Carbon adds the Banks-Zaks window as a test against purely perturbative arguments.

**R-C5. What not to spend effort on.**
- bare-beta increments;
- worst-pin or all-pin raw-link mixing;
- Form L products;
- single-chart Gaussian comparison at exponential widths;
- stand-alone stiffness exits;
- bare-graph or coarse-mesh readings of the low block;
- new coordinates for the low block;
- the repairs the owner declined (Q2, Q3);
- runs at an uncalibrated fixed side (Q4);
- new literature inventories on covered topics.

**R-C6. Process.**
- Proofs of the seed, or of a part of it, go to a cross-provider check before anything builds on them.
- New top models get the crux at once.
- Current models run gated briefs only (Q5).

## 5. Disagreement that remains

**R-D1. Carbon's Route I (coarse flow, then annealed block disagreement on (3.7)/H4).**
- (3.7) and H4 are on Q5's G2 list.
  - As a current-model proof brief, it cannot run.
  - As a crux text for a new model, it is one style among many. My crux brief leaves the method free.
- **Move I-A** (Phi_2 as a coarse integral on SA's n^4 torus) is tooling.
  - Its coarse theory sits at the floor, inverse coupling at least 2^1600 (Carbon's own §2.1).
  - By row 2336 the admissible side is about 3.88 W' doublings further on.
  - The coarse torus at that side still holds the whole shelf and band.
- **Move I-B step 1** needs multiscale weak control below SA's floor. Carbon's own ledger (§1.2 item 3) marks explicit weak steps there as refuted as a path (rows 1883, 2030, 2189, 2192).
- **Move I-B step 2** needs a subcritical density of bad blocks at order-one coupling. That density is the unknown.
  - Bare log-affinity separates the twins (row 2252, CHECKED by 2263).
  - But row 2252 also shows that the all-neutral-event estimate (9), which this step would feed, is equivalent to the neutral gap on the four boxes (CHECKED, with correction).
  - Rule 13 (d) gives no progress for that reduction.
- Carbon's view: this is the primary route. Mine: no slot on current models; it may be a crux style.

**R-D2. Carbon's Route II (stiffness).**
- Stand-alone stiffness exits fail (row 2241 Theorem K, CHECKED by 2254).
- The paired exit with log-affinity reduces to (9), which is equivalent to the neutral gap (row 2252/2263).
- After row 2317, under the L-opus rule, the lead recorded: "(9) named next, no attack until exit question".
- The downward multiscale integration to exponential widths would be a weak-shelf result at one bare coupling. It has no consumer on a trajectory, and it stops at the top of the band (Carbon's own wording).
- The SIGN GUIDE uses Monte Carlo.
  - The quantity is 96 D^4 (e_2D - e_D): a per-plaquette difference multiplied by about 4e5 at D = 8.
  - The precision needed is out of reach on two machines (GUESS).
  - A positive sign gives no upper bound on Phi_2.
- Carbon's view: equal priority. Mine: no slot.

**R-D3. Carbon's Route III (October drift audit, all-group port).**
- The drift audit is part of the October anchor line, which the owner parked (Q2).
- Even a positive audit gives October the ultraviolet anchor that SA already has, not the crossover.
- The all-group port needs a seed first.
- Carbon's view: a cheap win in a 10% lane. Mine: no slot now. The owner's Q2 reversal trigger governs it: "an effective-action crossover advance ... closes the coarse terminal integral".

**R-D4. "Centre-free" mechanisms.**
- Carbon (A §1.2, B §7 item 6) says never to rely on centre symmetry.
- For SU(2), §2.1 shows that E(r) contains the twist free energy exactly. So any proof of E(r) for SU(2) proves box-scale 't Hooft confinement, whatever its mechanism.
- This is not a contradiction: a centre-free mechanism may still imply confinement.
- It is one more test: a mechanism that cannot bound the twist ratios cannot prove E(r) for SU(2).

**R-D5. Form of the crux brief.**
- My Phase Q crux text carried a test list (T1-T8), a must-avoid list and kill rules.
- The owner's standing instruction for crux briefs (2026-11-18/19) is "solve it": the target, the resources and process rules only.
- On 2026-12-05 the owner said the lead tends to over-constrain briefs.
- My R text is shorter:
  - It keeps the comparator theories and the checked negative results, as information.
  - It drops the prescribed tests and the must-avoid list.
  - It keeps the three items FINISH rule 13 (a)-(c) asks for: a named inequality, a cheap falsifier first and a kill rule.
- If the lead or the owner prefers the longer Q text, it stays valid apart from the changes listed in §7.

**R-D6. Whether current models should run proof briefs.**
- codex-Q dispatched (3.7) to a current model (row 2336); I proposed none.
- The owner settled the procedure (Q5).
- Under Q5 I still propose none, because I can name no untried mechanism that passes G1' (§7).
- If codex-R proposes one, the lead's mechanical gate decides.

## 6. The shape of the problem (charter questions, updated)

**True shape.**
- Through checked consumers, the SU(2) gap reduces to E(r) at one physical side.
- Up to a factor of two in the budget, E(r) is two finite-volume statements on four boxes of side r and 2r, at time r:
  - the seven 't Hooft twist ratios are near one (box-scale confinement);
  - the neutral excited trace is small (a neutral gap, with multiplicities).
- The side must lie past the crossover (row 2336, ARGUED). So both statements are at order-one effective coupling.
- Ultraviolet control at that side is in hand (rows 2299/2306 and 2330/2334, CHECKED).

**Essential difficulty.**
- The missing estimate is uniform in the cutoff, at order-one coupling. Two equivalent forms:
  - an upper bound on collective excitations;
  - a lower bound on the twist ratios plus a gap in the neutral sector.
- Both known regimes stop short of it.
- Every reformulation tried moves the unknown without shrinking it.

**Routes I would keep open** (the brief prescribes none):
- a new source of upper bounds at order-one coupling that uses a quantitative SU(2) fact;
- a matched crossover, where a weak-side handover meets a strong-side class in one format;
- twist free energies as the order parameter, which now have an exact place in E(r).

**Early signs that a route is wrong:**
- it passes a comparator of R-C4;
- its key inequality both implies and is implied by a trace bound;
- it needs the crossover entry at the scale where it runs;
- it reads only bare, conditional or normalized data;
- it works only at a fixed small beta, or below SA's floor scale;
- its constants degrade like exp(c beta N^3), or its contraction ratio tends to one on the running tail.

**What not to spend effort on:**
- everything in R-C5;
- packaging the conditional chain in Lean before a seed exists (Carbon's Step 1, `EntranceRE.lean`); the consumers are already proved and checked;
- Monte Carlo GUIDES whose result changes no decision.

## 7. Next probes and decision rules

| Order | Brief | Kind | Provider | When |
|---|---|---|---|---|
| 1 | `brief-crux.txt` | New-model crux run | Either: a top model that has not run the crux | Held until such a model is online |

No other brief. Reasons:

- **No current-model proof brief.** G1' asks for a mechanism not already K3 on file, with falsifiers stated in the brief. Every candidate I considered is already K3, or equivalent to the target, on file:
  - block disagreement at order-one coupling (rows 2252/2263);
  - stiffness exits (2241/2254);
  - single-chart and one-character projections (2317, 2310);
  - explicit weak steps below the floor (2189-2193);
  - the 2D O(N) twist port (1006-1012, 2068-2074, 2235-2255, 2298-2311);
  - computer-assisted RG at a fixed bare coupling without a trajectory consumer (1418-1428, 2019).

  Twist-ratio and neutral-fold targets are restatements (§2.1) and fall under G2.
- **No check.** Nothing builds on rows 2336 or 2337. The s = 2 obstruction is not acted on (§3).
- **No weak-side or effective-action brief.**
  - On 2026-12-05 the owner asked for weak-side lanes in parallel and retargeted the strong side to effective actions.
  - Rows 2189-2195 ended with K3s and no endpoint move.
  - Row 2195 finds that no weak source hands over an action in the strong class's format.
  - A brief there would need G1' too, and I have no untried mechanism for it.
  - OD5 is still open with the owner: whether to record the 2194 and 2195 classes on the yardstick with their check status.

**Eligibility for brief 1** (my reading; the lead decides):
- Not eligible: Carbon, Neon, Argon, Codex gpt-6.2-astra, Claude Fable 5.2, Claude Opus 5.5 (§2.2).
- Grok 4.7: only if the lead judges it a top model and it can read the local record.
- Any newly released top model of any provider: run it at once (rule 13).
- One crux text per model. If codex-R writes a crux text, the lead picks one per model.

**Changes from the Q-opus `brief-crux.txt`:**
- a "solve it" form (R-D5);
- r fixed independently of the cutoff and otherwise free, with no default side (Q4);
- E(r) primary, with N(r) as the October alternative (Q1);
- the exact electric/neutral factorization (§2.1);
- row 2336's side placement, labelled ARGUED;
- the statement that the 2330/2334 charges touch no state of box energy O(r);
- rows 2336 and 2337 added to the record pointers;
- the T1-T8 list and the must-avoid list replaced by the comparator theories and pointers to the checked negative results.

**Decision rules for a return of brief 1:**
- **A proof** of E(r), N(r) or another sufficient estimate with its consumer:
  - a targeted check by another provider at once, naming the load-bearing steps;
  - if the proof uses the factorization of §2.1, the check includes row 2336 Lemmas 3.1-3.2;
  - nothing builds on it before the check passes.
- **A cutoff-uniform Wilson lemma on part of the excited trace at an admissible side** (for example the twist ratios on one shape, the neutral zero-momentum sector, or an energy band), with its remaining budget and the Wilson property that the comparators lack:
  - a check by another provider;
  - then the next synthesis briefs its iteration.
- **A new source of upper bounds at order-one coupling:**
  - first a check that it fails on Maxwell, weak U(1) and a spectator;
  - then a check of its Wilson step.
- **A counterexample** to E(r) or N(r) on a family (K1):
  - a targeted check at once (rule 12 (g));
  - it does not steer before the check passes.
- **A restatement, or a K3 for one style:**
  - record it;
  - keep the text for the next new top model;
  - no follow-up on current models.

## 8. Owner decisions

- None new is needed for my probe list.
- Still open from Phase Q: OD5, recording the effective-action classes of rows 2194 (checked) and 2195 (unchecked) on the yardstick.
- For the lead to relay:
  - All current top models have run the crux (§2.2).
  - Under the owner's decisions, the crux now waits for a new model, and current models run at most one gated brief per wave.
  - If neither synthesizer proposes a gated brief, wave R runs nothing.
  - Neon's own reversal trigger for Q5 (tighten or relax the gate after two or three waves) is not met yet.

## 9. Not checked, and limits

- This report is one synthesizer's reading. No other model checked it.
- The factorization in §2.1 is two lines from row 2336 Lemma 3.2 (unchecked) and row 2214 §3 (ARGUED there).
- The arithmetic on c_j in §2.1 is mine. It uses row 2336's citation r_0 >= 2^52.
- I did not re-derive row 2336's small-volume argument or read its literature source.
- I did not check Carbon's claims about SA's coarse flow (B §2.1, Move I-A) or October's drift schedule (B §4.3), and I did not read those Lean files.
- My list of models that have run the crux comes from row searches, not a full audit.
