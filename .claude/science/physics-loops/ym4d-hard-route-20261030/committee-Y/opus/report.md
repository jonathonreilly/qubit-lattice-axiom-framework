# Phase Y, committee member Y-opus: report

Member: Claude Opus 5.5, max effort, fresh laptop agent (FINISH row 2477). Written 2026-12-17.
My work for this report is reading only. I ran no proof check, no Lean job and no numerics.
Labels: PROVED, CHECKED (by whom), ARGUED (my own argument, checked by no other model), GUESSED,
CITED (file and line). Status: complete. Sections 0-3 were written first and sections 4-10 after the
briefs.

## 0. Sources I rely on

Record: clone `~/ym4d-lead/clone` at commit d59c581cd53f71916ffffc664a3fd26bc78d6c43
(2026-12-16 22:58 -0500, "ym4d: convene committee Phase Y (rows 2477-2478) with the Astra thread as
input"). LANE = `.claude/science/physics-loops/ym4d-hard-route-20261030` in that clone.

- LANE/FINISH.md: rules 0, 12, 13, 14 (lines 60-71); the yardstick (line 73); "Current order"
  (line 84); rows 1007-1016, 1464, 1467, 1847, 2189-2194, 2197, 2299, 2306, 2337, 2340, 2363,
  2403-2409, 2431-2437, 2440-2450, 2451-2478.
- LANE/library/cmtev-skeleton-r1.md, all 238 lines.
- LANE/GOAL.md, section "Target contract", header lines only: the contract is section 0 of
  LANE/library/cmtev-contract-r8.md (SHA-256 4a527a76...). I did not read contract r8 itself.
- LANE/library/check-cube-test-reduction-carbon.md (row 2468), lines 1-152 and the lines that
  grep finds for (2567); not lines 153-252.
- LANE/library/cmteq-owner-decisions-neon.md lines 60-83 (row 2337: gates G1', G2, G3).
- LANE/library/cmteh-litneutral-luna.md line 55 (the Borgs-Seiler reference).
- LANE/ym4d-fresh-attack-astra63/build.md lines 39816-39832 (Theorem 1204, (2566), (2567)) and the
  last section of its CHECKPOINT.md (row 2453 at its stop).
- LANE/ym4d-cube-attack-astra63/CHECKPOINT.md, last section (row 2470 at its stop).
- Committee folder: charter.txt, process-appendix.txt, prompt-Y-opus.txt, prompt-F-opus.txt,
  F-opus/index.md, X-opus/report.md, X-opus/index.md, X-opus/brief-crux-x.txt,
  X-opus/brief-crux-x-check.txt.

The Astra max thread: branch codex/ym4d-gap-20261215 at commit
8e6059353ffaaeb06949ca680be50b8c7961bcbe (2026-12-16 22:51 -0500, "Pin Wilson collision, planar
rare-transition and critical matching tests"). I read the copy at ~/ym4d-lead/carbon-Y/_astra-thread,
whose COMMIT.txt names this commit. The commit is also present in ~/ym4d-lead/clone and in
~/Projects/Physics, so the briefs cite it through `git show`.

- research/mass-gap/ym4d-20261215/README.md, all 547 lines (round summaries R24-R42).
- research/mass-gap/ym4d-20261215/followup/sources42.md (all), activation30.md (GA30, all),
  rare42.md (section 1, the start of section 2, section 4).
- .claude/science/physics-loops/ym4d-gap-20261215/GOAL.md (all); parts/gap.md lines 1-60
  (state of attack), 522-600 (first part of Obligations) and 872-947 (Requests).
- Not read: about 410 other notes in followup/, parts/gap.md lines 61-521 and 601-871, and all
  diagnostics and logs. My account of the thread rests on its own summaries and on these notes.

Not read, as the prompt requires: ~/ym4d-lead/carbon-Y/_committee.

## 1. Answers in brief

**(1) The most likely route.** Every line on file stops at one estimate. It is an upper bound, at
the physical scale and uniform in the cutoff, on an excited trace (or a pressure, a heat or a link
covariance) of the actual SU(2) measure, on a construction whose coupling follows asymptotic
freedom. This estimate is the weak-to-strong crossover. The lane's direct runs stop there (rows
2431-2437). The December notebook line stops there (rows 2453-2476). The Astra thread stops there by
its own account. No side route makes the estimate smaller. So the most likely route to progress is to
attack it directly, on one released family, with the strongest long-run capacity, under a brief that
says plainly that criteria, equivalent forms and controlled-regime results are already abundant. I
judge the chance that one run proves it as low. Every alternative I see is lower or is off the
critical path (section 5).

**(2) The skeleton.** I take the current skeleton to be LANE/library/cmtev-skeleton-r1.md (FINISH
"Current order"; row 2363), with its section 0 replaced by section 0 of
LANE/library/cmtev-contract-r8.md (GOAL.md "Target contract"; rows 2403-2409). The route is S1. It
needs no structural change. I propose one bookkeeping amendment in skeleton.md: a conditional form
S1g for the November cube test, with the state of each premise, and a state note that lists the
forms on file. It adds no test and rejects nothing.

**(3) Briefs.** Two: brief-crux-y.txt, a rewritten crux text, and brief-crux-y-check.txt, its
cross-provider check. index.md gives the order and the providers. Section 7 says why there are no
others.

## 2. What the Astra max thread has obtained

### 2.1 Size and standing

- 19 rounds in the README (R24-R42). About 415 notes in followup/. The round-42 handoff names 16
  workers, all GPT-6.3 Astra max (sources42.md).
- Its own labels: same-lineage working proofs, no independent review, no formal standing (for example
  activation30.md line 3; the Requests section of parts/gap.md).
- parts/gap.md lines 872-947 hold about 37 requests for independent review of named results. The
  thread says that it sent none outside.

### 2.2 What it contains (my classification, ARGUED)

(a) **Sufficient criteria.** They turn an upper bound on the normalized heat Z_j = Tr R^j at a
logarithmic physical period into a spectral edge, on a "total matched" construction.
- GA30 (activation30.md): along a matched sequence with 2au ~ C* log L and
  log Z_{2u} <= L^(delta+o(1)), delta < 1, the tested vectors have no limiting spectral weight below
  3(1-delta)/C* after spatial differences. Uniqueness of the vacuum does not follow.
- TR42 and AX42 (README line 21): log heat at period C log L of order L^(delta+o(1)) gives the edge
  (3-delta)/C on a total matched bounded family.
- RF42 and QB42 (README lines 7 and 9; rare42.md section 4): a polynomial bound on Z_{2u} at period
  C log L, together with decay of every centred return at L/2 (or Z_{n/2} -> 1), would give a simple
  vacuum and an edge of at least 3/C.
- Others of the same type: LF42/OM42, ET41/TH41, MP29.

(b) **Heat upper bounds at large beta that are extensive**, so compatible with a massless spectrum.
Example: CP34 (README line 153), log Tr R^u <~ (n/min(n, u, beta^(21/80)))^3 up to logarithms, for
beta >= 2, on stated inputs.

(c) **Comparisons with a massless (Maxwell) reference in polynomial windows** of beta against the box
length m in lattice units (lambda = sqrt(beta)): HT42/PM42 for m^(1+delta) <= sqrt(beta) <= m^9
(README line 15); CR40, SP40, SF40, CW40 (README lines 47-71). Bounds on a calibrated "first
unsmoothed crossing": c m <= beta_m = o(m^(2+gamma)) (README line 15).

(d) **Adverse results.** Its calibrated crossings are massless controls. The DS39/XC39/PA39
obligation in parts/gap.md says the original PA37 crossing has positive spectrum down to zero even
for the calibrated reading, and sets the next task: "Pursue a different coupling and observable
family with a demonstrated nonzero matched limit before seeking uniform heat and kernel bounds
there."

(e) **Controls.** The free massless Bose gas, two-level sectors, Markov bits and static bits, used to
defeat proposed tests.

### 2.3 What the thread says it has not obtained

- README line 5 (round-42 handoff): both estimates and the interacting construction remain open.
- README line 43 (round-40 handoff): no interacting construction, independent review or solution.
- sources42.md, "What remains hard": bounding the two pressures at the actual matching. The free
  massless gas gives log heat of order at least (L/log L)^3. The Maxwell comparison is not decisive
  at the crossing.

### 2.4 How this bears on the crux (ARGUED)

1. **The criteria in (a) are gap-strength.** GA30's own discrimination paragraph shows that the free
   massless Bose gas violates its hypothesis GA30.5. A massive free field satisfies it. The lane found
   the same for (2567) and (65): free massive fields pass, free massless fields and Maxwell fail
   (rows 2468, 2475). For the seed, a massive free field passes (rows 2326, 2328, 2329), and the
   photon's one-particle states on the cube have box energy below pi (row 2334). I found no thread
   input that is shown strictly weaker than the seed, and the thread claims none. Under rule 13 (d)
   these criteria are not progress on the crux. They are alternative consumers. They would matter
   after the crux, on a construction with the thread's "total matched" properties.
2. **They are not an easier target than the seed.** The seed is one inequality at one physical side,
   with a proved propagation to all larger sides (row 2080, checked by row 2206; in the Lean kernel,
   rows 2344/2348). The heat criteria need a bound at every large L.
3. **The estimates in (b) and (c) live at ultraviolet scales of the families.** On the October and
   Sussman-Alpoge families beta/log(1/a) -> 11/(3 pi^2) (skeleton S13; row 2313), so one physical
   length holds about exp(3 pi^2 beta/11) lattice spacings. The thread's bound beta_m >= c m says
   that at coupling beta its crossing box has at most beta/c spacings. On a family that is
   O(log(1/a)) spacings, a physical size O(a log(1/a)) that tends to zero. The Maxwell windows need
   boxes of at most about sqrt(beta) spacings, which are smaller still. So none of these statements
   reaches the physical scale of a family.
4. **The adverse results in (d) agree with asymptotic freedom.** When the coupling grows like a power
   of the box length, the limit is free and massless. These results do not bear on the families, and
   they are not obstructions to any lane route.
5. **The thread has no nontrivial matched construction of its own.** The lane has three released
   constructions (October, Sussman-Alpoge, November). Their existence claims are only partly replayed
   (skeleton S15; rows 2468-2472).

**Net, on my reading.** The thread reached the lane's wall from another direction: heat and
information bounds instead of free-energy doubling. That two lineages and several models stop at one
estimate is useful information. The thread's criteria and controls are worth offering to solvers,
and brief-crux-y does so. Nothing in it moves an endpoint or proves a lemma inside the band.

**Rule 14 note.** The paragraph above is my assessment. It is not a test verdict. It defers the
adoption of the thread's criteria as lane targets and rejects nothing. If the lane wants to record
"the thread did not move the crux" as a verdict that denies credit, two other providers must first
check that text at their highest effort (rule 14 (b)).

## 3. The shape of the problem (the charter questions)

**3.1 Three parts.** (i) Existence: a continuum limit with the OS axioms and O(4). The lane takes it
from the released constructions and tracks what is replayed (skeleton S15; contract r8). (ii)
Short-distance agreement with asymptotic freedom (contract clause (S)). (iii) The gap. The lane has
consumers that turn a gap-type estimate at one physical side into a gap on a family (S9, S10, S11;
rows 2245, 2281, 2344).

**3.2 Where the essential difficulty lies.** The gap needs control of the actual measure at the
physical scale. There the effective coupling is of order one and there is no small parameter. In
bare couplings this is the band from 0.816009490 (bare Kotecky-Preiss) to the existential weak
control (y_F > 2^2800; rows 1464, 1467). In renormalization-group terms it is the flow from weak to
strong coupling. On a family it sits at one physical side, uniformly in the cutoff. The seed route
needs one estimate there. It does not need either endpoint to move: the seed may depend on
non-explicit witnesses (skeleton S1, "one physical side fixed before the cutoffs"; S1a, "it may
depend on the construction data, including the non-explicit level-0 target").

**3.3 Why criteria keep coming back equivalent.** A sufficient condition for a gap that a massive
free field satisfies and a massless free field violates is gap-strength (my term: it separates the
two free fields exactly as the gap does). The lane holds more than
ten such forms (the seed, OneFold, the two numbers, N(r), (2567), (65), Theorem T's inputs, and the
outside forms of rows 2443-2445). The thread adds about ten more. A new criterion will be one more,
unless its input is an estimate that the massless field also satisfies (a non-selective input)
together with a selective step that is proved.

**3.4 What a proof must use** (ARGUED, from the controls on file). It must fail for weak 4D compact
U(1) and Maxwell (a massless photon), for weak 5D SU(2) (deconfined), for the coexistence twins of
rows 1948/1953 (row 2241 Theorem K, checked by row 2254) and for a decoupled spectator. It cannot rest
on a bound that is uniform over arbitrary coupling profiles or geometries. One simple instance: set
the couplings to zero outside a thin temporal slab. The slab is a weakly coupled theory at high
temperature, which is expected to deconfine. (A rigorous high-temperature result is attributed to
C. Borgs and E. Seiler, Commun. Math. Phys. 91 (1983) 329-380, as recorded in
LANE/library/cmteh-litneutral-luna.md line 55; I did not read the paper.) This is one reason why the
two-dimensional O(N >= 3) proofs (OpenAI 2026; Ding, Huang and Yang, arXiv:2611.04908) do not carry
over as they stand. They are the only proofs on file of dynamical mass generation in an
asymptotically free model without a small parameter at the physical scale. The record found that the
pinned-cell class over all strengths fails for gauge fields (rows 1011, 1014; row 2241), that the
global non-abelian symmetry is missing (row 1016), and that the gauge splits tried give no
exchangeable copy (rows 1553, 1556). The typical-field form is open.

**3.5 The true shape, in one line.** One selective, nonperturbative estimate at the physical scale on
one construction. On the critical path, everything else is consumer and bookkeeping.

## 4. First concrete steps, early warnings, and what not to spend effort on

**First steps** (index.md has the table).
1. Hold committee/X-opus/brief-crux-x.txt. It predates rows 2437-2476 and the thread.
   brief-crux-y.txt replaces it.
2. At the laptop Codex reset (2026-12-21), run brief-crux-y.txt on gpt-6.3-astra in persistent mode
   (owner 2026-12-15: use all Astra bandwidth).
3. On its return, run brief-crux-y-check.txt on Claude Opus 5.5 or Claude Fable 5.2 at the highest
   effort (rule 12 (d); rule 14 (b)).
4. Optional, each on a decision that the committee cannot make: a crux-y run on Google Neon when the
   Google session is free after row 2478 (is Neon eligible under G2?); a crux-y run on Claude Fable
   5.2 before the reset (owner 2026-11-29 asks for Fable on crux rows; G2 defers it).
5. Apply skeleton.md after a faithfulness check of its S1g text. Nothing waits on it.

**Early signs that a run is on a wrong route.**
- Its first proved results are new sufficient criteria or equivalences that a massive free field
  passes and a massless one fails.
- Its proved estimates hold only for beta <= 0.816, at short times, on boxes of a power of beta lattice
  spacings, or on thin geometries.
- No step uses the non-abelian bracket (b0 > 0). The argument would run unchanged for compact U(1) or
  for 5D SU(2).
- It chooses its own "matched" sequence with beta growing like a power of the inverse spacing. Such
  sequences are massless (the thread's own reading).
- It assumes a bound uniform over arbitrary coupling profiles or geometries (row 2241; section 3.4).

**What not to spend effort on.**
- New consumers or new equivalent forms of the crux, from the lane, the notebook or the thread.
- A review of the thread as a whole (its 37 requests) or of build.md as a whole. Check only a text that
  a crux run builds on (rules 12 (a), 12 (d)).
- The November premises (the H2 replay, the graph-evaluator identification) before a crux form is proved
  on that family (rule 12 (b)).
- Weak-side explicitness, or a smaller per-cell decay in the effective-action class. Neither is on the
  seed's critical path (section 5).
- Bare-beta increments (owner 2026-12-05).
- Crux briefs written by the lead (row 2476 note).

## 5. Routes compared

My estimates are GUESSED unless a row is cited.

| Route | What it would give | Where it stops (evidence) | On the critical path? | My estimate |
|---|---|---|---|---|
| R1. The crossover itself, on one released family, by the strongest long-run capacity, under a rewritten crux text | S1 in any form, then MS1 or MS2 through the proved consumers (S9, S10, S11) | Unknown. Every earlier attempt stopped at this estimate (rows 2431-2437, 2473, 2476; the thread) | Yes: it is S1 | Low chance per run; the highest of these options |
| R2. The thread's heat criteria as the target (GA30, TR42, RF42) | A gap through the thread's consumers, if they hold on a construction | Needs Z_{2u} <= L^K, or log heat o(L), at period C log L for every large L, on an interacting matching. Gap-strength. The thread has no matching (README line 5) | Only as a consumer | No better than R1, and less ready: no propagation lemma, no family |
| R3. The November cube test as the target | A Wightman SU(2) theory with a gap, once H1-H5 and the graph-evaluator identification hold (row 2468) | The crossover (rows 2473, 2476) | It is an S1 form | The same estimate as R1 in another form; offered inside R1 |
| R4. Weak side down (explicit or lower y_F) | A yardstick move | No explicit or lower weak control after many rows (1842, 1847, 2189-2193; row 2192 K3 for Y <= 100) | No: the seed may use non-explicit witnesses | Low, and off the path |
| R5. Strong landing pad (effective-action KP with a realistic per-cell decay) | A realistic handover target | Entry of a blocked action contains the whole crossover (row 2197) | No for the seed route: the seed with its proved propagation is its own landing | A better class is plausible; it would not change the crux |
| R6. A gauge form of the 2D O(N) mechanisms | The crossover, if such a form exists | The class over all strengths fails; no global non-abelian symmetry; no exchangeable copy (rows 1011, 1014, 1016, 1553, 1556, 2241). The typical-field form is open | As a mechanism inside R1 | Open; given in the brief as information, not as a method |
| R7. The owner's thread pointed at a released family | The thread's capacity on R1 | Owner's decision (section 8) | Yes, if it targets S1 | As R1 |

## 6. Answer (1) in full

**The route.** R1. It is the only route on the critical path. R2, R3 and R6 are R1 in another form or
a possible mechanism for it. R4 and R5 move the yardstick but do not touch the seed: the seed may
depend on non-explicit witnesses (S1, S1a), and its propagation to all larger sides is proved
(rows 2080/2206, 2344/2348).

**Why a rewritten text.** The evidence of rows 2453-2476 and of the thread is that strong models,
left to choose, spend long runs on criteria and on controlled regimes. Row 2453 ended on a "low
pressure" criterion (its CHECKPOINT, last section). Row 2470 ended on criteria under "matched
inputs" (its CHECKPOINT, last section). The thread spent much of its nineteen rounds on criteria and
on polynomial windows (README). brief-crux-y.txt says this at the top, states the scale problem, adds the November
forms and the thread's criteria as resources (the Phase X text has neither), and asks each run to
state the largest side that each proved estimate reaches. It stays a "solve it" brief: it prescribes
no method (owner 2026-11-18).

**Why the strongest long-run capacity first.** The crux has never had a completed persistent run on
a committee text (index.md, "Provider reasons"). The owner asked on 2026-12-15 to use all Astra
bandwidth.

**Honest odds.** Low. I cannot name a route that makes progress likely. If progress comes, I expect it
to come as a new mechanism that no committee can prescribe in advance. This plan raises the chance per
unit of capacity and stops spending on items already known to be off the critical path.

## 7. Answer (3): the briefs, and why there are only two

- brief-crux-y.txt: the rewritten crux text, for order 1 and the optional orders 1b and 1c.
- brief-crux-y-check.txt: its targeted cross-provider check, at the highest effort.

Why no other brief:
- **No certified untried mechanism.** G1' needs a mechanism not already K3 on file. The exercise of rows
  2353-2357 found no certified untried mechanism. The mechanism families I know from the literature
  each appear in many lane files (grep counts over FINISH.md and library/*.md: Polchinski 56,
  Bauerschmidt 54, "gradient flow" 38, OSSS 14, random-cluster 30, Cao-Park-Sheffield 48,
  Unsal/adiabatic continuity 37, Luscher/step scaling 199, Tomboulis 162). I did not read those files,
  so I do not claim that each family was tried to the end. I can name no mechanism that I could certify
  as untried and that passes the controls of section 3.4.
- **No review brief for the thread.** Rule 12 asks for a check of what the lane builds on next. The
  lane builds on none of the thread's results now. If a crux run uses one, brief-crux-y-check.txt checks
  it as a new consumer (its item 7).
- **No weak-side or strong-side brief.** Both are off the seed's critical path (section 5).
- **No consumer-premise brief.** Rule 12 (b) lets reductions in the middle of a chain run ahead; one
  consolidated check comes before any endpoint moves.

## 8. Advice on the thread (the owner's decision)

The thread is the owner's. My suggestions, ARGUED:
1. If it continues after the Codex reset, point it at the crossover on one released family, at that
   family's own couplings. Its own DS39/XC39/PA39 obligation asks for "a different coupling and
   observable family with a demonstrated nonzero matched limit". The released families are the
   candidates on file.
2. Its comparisons in polynomial windows and its adverse results concern massless controls, by its own
   reading. More of them will not bear on the families.
3. The lane should review only those of its texts that a crux run builds on.
4. The owner may also give the thread brief-crux-y.txt verbatim. That would put order 1's text on the
   thread's capacity, under the thread's own process.

## 9. Kill rule and the next decision

If order 1 (and 1b or 1c, if they run) brings back no proved statement that its check confirms at the
physical scale of a family or strictly inside the band, then no further run of brief-crux-y.txt goes to
current models. The text is held for the next newly eligible top model (owner 2026-12-02). Committee
phases pause until a row 2340 trigger. Returns that hold only criteria, equivalent forms or
controlled-regime results count as "no proved statement" here. If a return brings a checked statement
at the physical scale, or strictly inside the band, that tells SU(2) apart from a listed control, the
committee reconvenes to make it the next crux input.

## 10. What I did not do, and the limits of this report

- No proof check, no Lean job, no numerics. Nothing here is PROVED or CHECKED by me.
- I read the thread only in part (section 0). My classification in section 2.2 rests on its own
  summaries and on four notes. A claim in an unread note could change it. The thread's own handoff
  (README line 5) agrees with my classification of its open items.
- I did not read contract r8 itself, lines 153-252 of row 2468's check, or the full notes of rows 2473
  and 2476 (LANE/library/cube-attack-2567-carbon.md, LANE/library/link-cov-65-carbon.md). For those I
  relied on the RESULT text in FINISH.md.
- Section 2.4 (3) uses the coupling law beta/log(1/a) -> 11/(3 pi^2) of the October and Sussman-Alpoge
  families (skeleton S13; row 2313). I do not know the November family's law from a primary source.
- The thin-slab remark of section 3.4 is ARGUED; I did not read Borgs and Seiler.
- Under rule 14 my assessment of the thread defers adoption; it rejects nothing.

RESULT: Route: the weak-to-strong crossover at the physical scale on one released family (skeleton
S1), attacked directly by the strongest long-run capacity under a rewritten "solve it" crux text; the
chance per run is low, and every alternative is lower or off the critical path. The Astra max thread,
on my reading (ARGUED; a reading of its summaries and four notes; not a rule 14 verdict), reached the
same wall: its results are gap-strength criteria, ultraviolet-scale comparisons in polynomial windows,
and massless controls, all same-lineage and unreviewed; it moves no endpoint and proves no lemma inside
the band. Skeleton: LANE/library/cmtev-skeleton-r1.md with section 0 from cmtev-contract-r8.md; no
structural change; a bookkeeping amendment (conditional row S1g for the November cube test) in
skeleton.md. Briefs: brief-crux-y.txt (order 1: gpt-6.3-astra persistent at the 2026-12-21 reset;
optional Neon and Fable runs need decisions on G2) and brief-crux-y-check.txt (Claude, highest effort).
Nothing proved or checked here.
