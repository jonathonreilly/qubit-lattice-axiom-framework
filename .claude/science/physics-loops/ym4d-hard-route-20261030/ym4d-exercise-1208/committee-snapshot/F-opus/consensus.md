# Phase F: where the two Phase D plans agree, where they disagree, and the probe that settles each disagreement

Date: 2026-12-05. Author: the Opus synthesizer (author of `D-opus.md`).

## 0. Provenance and labels

- Read in full in this phase: `committee/D-opus.md` (my plan), `committee/codex-D/D-codex.md`
  (the other plan), `committee/process-appendix.txt`. Also read: `charter.txt`, `prompt-F-opus.txt`,
  `prompt-F-codex.txt`, `committee.log`, and `phaseC-key.txt`.
- Disclosure. `phaseC-key.txt` maps the blind answers to providers: P is the Codex answer, Q is the
  Fable answer, R is the Opus answer. I read it in this phase, in my second command (one `cat` of
  several committee files). My Phase D plan was written blind. I use the key in two places only: the
  independence note in section 4, and the provider reason for brief 4 in `index.md`.
- Record. Working clone `~/ym4d-lead/clone` at `8cb2f025c`. This equals the remote head of
  `claude/ym4d-hard-route` (checked with `git ls-remote` in this phase). It is one commit after the
  Phase D revision `6f31175a5`; that commit adds only row 2196 (committee bookkeeping). At the end of
  this phase I checked again: the remote head and the clone are at `f6167a150`. That commit adds only
  rows 2198-2203, the launch records of six probes from the Codex synthesizer's Phase F briefs. No
  result row and no `library/cmte-*` output is on file yet. `index.md` lists the overlaps. "LANE" is
  `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`. "Row N" is row N of
  `LANE/FINISH.md`.
- Labels. CHECKED: I opened the source in this phase and it says what is claimed. CITED: a plan or a
  row says it and I did not open the source. ARGUED: my reasoning, checked by nobody. RECALLED: from
  memory, not re-read.
- Independence. I wrote one of the two plans. My reading of where they agree is not neutral. The
  Codex synthesizer's own consensus file (`committee/codex-F/`) is the independent counterpart. I did
  not open it.
- I edited no repository. I committed, pushed and posted nothing. I wrote only in `committee/F-opus/`.

## 1. Result

The two plans agree on the shape, the difficulty, the primary form of the band input, the fallback,
the two core calculations, the 2D template work, the first step on the wide target, the falsifier
logic, the deferrals and the stop list (section 2). They differ in detail on how to run the core
calculations; I merged those details into the briefs (section 3). Five disagreements remain. Each has a
probe, or is settled by a probe that runs anyway (section 4). Four items are owner decisions that no
probe settles (section 5). Ten briefs follow; `index.md` gives the order.

## 2. Where the plans agree

"Opus" cites sections of `D-opus.md`. "Codex" cites headings of `D-codex.md`.

| # | Topic | Agreement | Opus | Codex |
|---|---|---|---|---|
| 1 | First case | Pure SU(2) on $\mathbb R^4$ first. State results so that they make sense for every compact simple group. | 5.1 | opening paragraph; "From the scalar milestone" |
| 2 | Uniqueness of the limit | Not required. Codex: "One appropriately identified subsequential theory suffices for existence." | 5.1, 9.1 (b) | "What has to exist" |
| 3 | What exists | The release (SU(2), tr $F^2$, volume limit first) and OpenAI's construction (every group, mesh limit at fixed volume first, phase mixture). Neither has a gap. The team's consumers turn one finite-volume input into a gap and a unique vacuum. | 3.1 | "What has to exist" |
| 4 | A scalar gap is not the Clay gap | The spectator product: an independent massless factor leaves every scalar moment unchanged. | 3.2 | "What has to exist", last paragraph |
| 5 | The missing input | A signed estimate for the interacting Wilson measure through the band of order-one coupling, uniform as $a\to0$. Constants do not cross it; a mechanism is missing. | 4.1 | "The strong-coupling expansion reaches ..." paragraph |
| 6 | Two halves, equal rank | Slab stiffness bounds only the nonsinglet (charged) wall part. The neutral thermal sum needs its own estimate. Codex: "A successful slab calculation has a use only if the neutral estimate can be proved." | 4.4, 5.6 | opening paragraph; section "2." |
| 7 | Consumers and quantifiers | The cubic consumer fixes its witnesses first; the purity consumer picks them inside the passing set; $\ell=4L^{i+j}$ with odd $L$ fails $1024\mid\ell$; purity also counts neutral multiplicities. | 3.3; 10, P.2 | finite-volume table and the paragraph after it |
| 8 | Primary form | The lossy form (Codex: the reference-cutoff route): size loss $\lambda<3/2$, net gain above $\tfrac23g_1$ per unit log-scale, from Theorem T and Theorem 5.2 of row 2078. | 5.2 | "Why start with one reference cutoff" |
| 9 | Fallback | The exact carry, on unnormalized measures, with the constant kernel $k\equiv1$ as the control. | 3.3, 5.2 | "If the reference-cutoff argument stalls" |
| 10 | Direct crossing | No separate lane now. A strong enough two-box estimate would go straight to the cubic theorem. | 5.2 | section "2." |
| 11 | Engine, first calculation | The finite-slab Gaussian response: discrete momenta, both heights, zero modes, spatial aspect, the orbital-spin cross term kept in one square. | 5.3 E1 | section "1.", "First calculation" |
| 12 | The long step LS | The first theorem of the engine. Alone it is a method test. Codex: "A successful first step with no law or estimate for the next cut remains a method test." Closure, the second step on the actual cut law, is the crux. | 4.3, 5.3 E0 (c), E3 | "First theorem worth a longer effort"; decisions table |
| 13 | The one-wall line | Alive, with a changed trial family. Row 2090 failed one family at $\beta=2$ on $4^3$. Codex: "That failure justifies changing the trial field and range." | 5.3 E0 (a) | section "1." |
| 14 | Neutral, first calculation | A signed two-box comparison through the plaquette-mean identity for $\Phi_q$ and cut interpolation; one cut, then two. | 5.3 N1 | section "2." |
| 15 | 2D template | Check the 2D long step and the O(3) passage across cutoffs; redo the long step with Gibbs-distributed boundary data; positivity of the conditional covariance at the sampled boundary; the reweighted cut law; the O(2) control. | 5.3 T1, T2 | "The two-dimensional spin results ..." paragraph |
| 16 | Wide target, first step | $T_{11}-T_{22}$ from oriented electric and magnetic plaquettes; mixed words with the scalar; reflection rule; nonzero limiting reflected norm. | 5.3 W1 | "From the scalar milestone to Yang–Mills" |
| 17 | Limit order | A transfer between the two constructions needs equal mixed moments in common units and in one phase, or uniform estimates. | 3.2, W2 | "What has to exist", paragraph 3 |
| 18 | Every group | A centre-dependent SU(2) step is allowed if its centre-free replacement is named; for $G_2$ the neutral half is the whole gap. | 3.2, A8 | "For the Clay statement" |
| 19 | Falsifier logic | A proved twin rejects exactly the complete implication it violates. Twins: 4D U(1), the spectator, the proved coexistence weights, 2D O(2), 3D U(1) by scale; 5D and finite temperature are guides; frustrated cubes for the centre embedding. | 7 | "Use comparisons against a complete implication"; neutral-exit paragraph |
| 20 | Two derivations | A load-bearing finite step gets two derivations by different representations. A rerun of the same method by another provider is not independent. | 5.5 | decisions table, last row |
| 21 | Deferred | Ultraviolet history work (quiet mergers) until a crossover estimate needs it; the two-link test until a blocked density is proposed; 3D small, and useful by the scale of its exit. | 5.4, 5.3 | "Use P's two-link test ..."; neutral-exit paragraph |
| 22 | Stops | Bare-coupling endpoint decimals; worst-case pin estimates; fixed-radius loop certificates; individual surface-map moduli; wrappers around the same open input; Lean receipts of exponent arithmetic; more replays of the scalar chain; large N, compactification, Higgs or fixed spacing without a passage back; an area law read as a gap. | 8 | stop paragraph; decisions table |

## 3. Differences of detail (merged into the briefs, no probe needed)

1. **Neutral calculation.** Codex adds the two-cut formula
   $\delta_s(1,1)=s^2\int_0^1\!\int_0^1[\operatorname{cum}_{N}(p_x,B_1,B_2)-\operatorname{cum}_{qN}(p_x,B_1,B_2)]\,du\,dv$,
   a trial budget on the last unit coupling interval at a late depth, a character-expansion and
   quaternion cross-check, and the circularity test ("If control depends on assuming decay for the
   entire cylinder, the hypothesis already contains the intended conclusion."). I re-derived the
   two-cut formula by hand: a closed cut decouples an interior that is identical in both tori, so
   $\delta$ vanishes when $u=0$ or $v=0$, and two derivatives give the third cumulant (ARGUED; the brief
   asks the probe to check it). My plan adds the threshold of row 2080's terminal contraction and the
   positivity screen. Merged into `brief-neutral-twobox.txt`, `brief-contraction-check.txt` and
   `brief-positivity-screen.txt`.
2. **Where the neutral bound must hold.** Codex puts the first trial at the late end of the coupling
   integral, at weak bare coupling on a box of fixed physical size. I adopt it. A bound near the
   strong-coupling endpoint would be a bare-coupling increment, which both plans stop (ARGUED).
3. **Slab calculation.** Codex adds two representations of the quadratic form (a discrete mode sum
   and direct inversion) and states the needed advance as a remainder estimate uniform as the slab
   grows. Merged into `brief-slab-kernel.txt`.
4. **2D work.** Codex adds the O(3) passage across cutoffs and the even-sector comparison to the
   reading; my plan adds a check by a provider that wrote none of the reading rows, and the 2D
   analogue of row 2067's identity (4). Merged into `brief-2d-check.txt` and `brief-2d-average.txt`.
5. **The Gaussian screens.** Both plans are right about different rows (CHECKED). Codex cites row
   2060 (design I keeps $2/11$, design II $8/11$, a projected variance the lead called
   test-dependent). I cite row 2064 (net fraction in $(35/44,1)$ with pinned outer walls; the
   change-of-variables-invariant net response). Neither row is checked by a second provider. The
   slab calculation uses row 2064 as its benchmark, so `brief-screen-check.txt` runs.
6. **External statements.** Codex cites the working group's assessment and a KITP statement of 25
   November with links. My plan said no committee member had checked them. Row 2062's reader cites
   the assessment (CHECKED that the row says so). `brief-target-transfer.txt` reads them.
7. **LS against check 1831.** My plan's E0 (c) asked whether LS escapes check 1831's verdict on
   STEP-1-U. Both plans now treat LS alone as a method test (item 12 of section 2). No probe needed.
8. **Kill kind of the one-wall line.** Rule 13 (g) makes this the lead's label (CHECKED, line 70).
   Row 2090 ended the line under rule 13 (c) after one trial family failed at $\beta=2$; "the named
   inequality on n >= 4 is neither proved nor refuted" (CHECKED). Both plans read this as a failed
   style, not a refuted target. That reading makes the line eligible for one repair round by a model
   other than its author. No probe needed.

## 4. Disagreements and the probe that settles each

Independence note. The Codex plan keeps more of P's items (the two-box pressure route, the cell
junction, the commutator diagnostic); P is the Codex answer. My plan keeps more of Q's and R's items;
R is the Opus answer. So neither synthesis is an independent judge of its own provider's answer. The
probes below are the independent test.

### D1. Is the full local field algebra a requirement now?

- Codex: "The field identification and the infrared estimate must therefore meet on a generating
  algebra." And: "The full local-algebra goal fixes the required endpoint."
- Opus: "The narrow or wide reading of "exists" is the owner's decision O0 (section 9.1). Until the
  owner decides, the plan carries the wide target at small cost (lane W)."
- Common ground: both start the $T_{11}-T_{22}$ words now, and both accept the spectator example.
- Probe: `brief-target-transfer.txt`, part A (the Jaffe-Witten text, read and quoted).
- Settles it this way. If the official text asks for local operators for the gauge-invariant local
  polynomials in the curvature, with short-distance agreement (stress tensor, operator product
  expansion), the wide content is part of the problem. Decision O0 then concerns scope and timing
  only. If the text does not ask for it, the narrow reading stays open for the owner. RECALLED, not
  re-read: I expect the first outcome.

### D2. On which existence family should the band input and the gap be stated?

- Codex: "A cleaner alternative is to prove the infrared estimate directly for the full-field
  construction's own family."
- Opus: "W2. One reading row: the limit order of the two existence constructions, and what would
  license a transfer between them (equal limiting moments in consistent units, or uniform
  estimates)." The consumers are built on the release.
- Record (CHECKED): row 2062 reads OpenAI's construction as component Wightman theories with OS for
  the centred stress-trace family, an operator product expansion and a non-free clause, a phase
  mixture and no gap; the kernel replay was deferred. The skeleton's M0-G ("Port M0 to each G̃, for
  the witnesses of E2 or E3, on the same trajectory as the band input") is OPEN. Row 2061 proves a
  scheme-drift counterexample: the same bare input can drift by $\alpha\log K$ between schemes.
- Probe: `brief-target-transfer.txt`, parts B to D.
- Settles it this way. If a port of the consumer to OpenAI's family is short, and that family
  carries the fields the problem asks for, the wide target's first work is that port. If not, the
  wide target is built on the release (`brief-stress-word.txt`). ARGUED: the band estimate is a
  statement about Wilson measures on boxes, so a version at all sufficiently fine cutoffs serves both
  families. Codex says the same for the witness issue: "An estimate on all sufficiently fine cutoffs
  avoids the issue for either theorem." So D2 is a question about consumers and fields, not about the
  crux.

### D3. Does the 2D template decide the engine's budget before the long step starts?

- Opus: "Lane T: the 2D template. It gates the engine's budget." The long step waits for the averaged
  2D step (E2 after E0, E1 and T2).
- Codex: "The two-dimensional spin results suggest which part to examine first." The long step
  follows the slab kernel and the interacting variational calculation, with no 2D condition.
- Both plans accept the same consequence: if the averaged step fails, the engine changes its class.
- Probes: `brief-2d-check.txt` and `brief-2d-average.txt`.
- Settles it this way. An averaged 2D step that holds for O(4), fails for O(2) and reproduces itself
  under the next cut law gives the engine's closure a template; the long step then starts with its
  second step stated. A structural failure means averaged classes of that kind are the wrong object;
  the long step then waits for a new class. A check that finds an unrepairable error in the 2D long
  step or the O(3) carry removes the template, and the committee re-ranks the band forms. The cost of
  waiting is small: both plans run the slab kernel first.

### D4. Should the cell-junction mechanism be tested now?

- Codex funds it inside the neutral calculation: "Try integrating recoupled SU(2) singlet amplitudes
  inside two adjacent cells before taking absolute values." It adds the three-face junction and a
  commutator diagnostic.
- Opus left it to the free slot: "Test: a signed one-junction inequality, written out. No member wrote
  one. It is open to the free slot." My plan relayed Q's objection that an expansion between cells can
  pass a disorder bound on but cannot create one (ARGUED by Q; checked by nobody).
- The test also bears on the owner's 12-05 strong-side target. Check 2197 says entry into row 2194's
  effective-action class "contains the whole weak-to-strong crossover" (CHECKED). A cell expansion
  with decaying connected amplitudes is the only entry mechanism either plan names.
- Probe: `brief-junction.txt`.
- Settles it this way. A non-abelian signed gain at one junction that makes the sum over paths and
  junctions decrease, and that 4D U(1) does not share, is the first evidence for the cell route; fund
  it. No gain, or a gain U(1) shares, means this expansion does not create the disorder input; the
  route and the effective-action entry need another source of disorder.

### D5. Should a local-correlator route stand as a fallback?

- Codex: "If the periodic trace is dominated by state multiplicity or winding flux, use the
  infinite-volume Wilson states at each cutoff." It argues that a cutoff-dependent prefactor is
  affordable because the reflected autocorrelation has a positive spectral measure.
- Opus: no such route.
- Record (CHECKED): the chain's formal end already has this form. `ExpClusters` (`Stage0.lean`
  L225-231) asks, for every positive-span word, frequently in $j$, for some $C$ with
  $\text{latticeU}(\nu_j)\,Z\,t\le C e^{-mt}$; its docstring says "The good cutoffs and prefactors may
  depend on Z." So the route targets the chain's end directly, without a finite-volume criterion.
- Codex's own rule decides when to use it: "Use pressure when common local terms cancel with a bounded
  winding remainder. If charged multiplicity dominates, price the projected trace. If thermal
  multiplicity still dominates, test the local spectral estimate."
- Probe: no separate brief. `brief-neutral-twobox.txt` must report which part consumes its budget:
  local terms, winding sectors, charged multiplicity or neutral multiplicity. That report triggers the
  purity form or the local route under Codex's rule, which I accept. The 2D precedent bears on it too:
  row 1010's reading (unchecked) says the O(3) proof carries a periodic doubling criterion across
  cutoffs; `brief-2d-check.txt` checks that reading.

### D6. Allocation

- Opus: shares (T 25, E 25, N 25, W and I 10, free slot 10, 3D 5 after T2).
- Codex: two machines on the slab and neutral calculations, a small mixed-field calculation, and
  shared analytic and Lean work. "My initial allocation favors the reference-cutoff route because its
  error budget is explicit."
- Both give the engine and the neutral half equal rank. The owner's instruction ("try all directions")
  settles the rest: every brief runs now, and the results set the next shares. No probe.

### D7. When to retire an attempt

- Opus proposes a wording for rule 13 (c) that judges a multi-rung line by its ladder (owner decides).
- Codex: "Stop the stated implication on an exact counterexample. Change an ansatz when its priced
  error loses the needed margin. Continue past a weak first step only when the next calculation tests
  closure, a neutral estimate, or a genuine transfer to the requested theory."
- These are compatible. Codex's three sentences could be the wording. Owner decision; no probe.

## 5. Owner decisions that no probe settles

1. O0, the narrow or wide reading of "exists", after `brief-target-transfer.txt` reports the text.
2. The 12-05 strong-side target (effective-action KP, row 2194). Both plans treat the class as a
   terminal lemma, not an entry class (check 2197). `brief-junction.txt` tests the only named entry
   mechanism.
3. The 12-05 weak-side lanes. Neither plan funds a stand-alone weak endpoint (rows 2189-2193 moved no
   endpoint, CHECKED).
4. The wording of rule 13 (c) (D7) and one yardstick line per lane.

## 6. What runs now

Ten briefs, listed with order and provider in `index.md`:

| Brief | Settles or advances |
|---|---|
| `brief-neutral-twobox.txt` | neutral half, first handle; D5 trigger |
| `brief-slab-kernel.txt` | engine, first calculation |
| `brief-2d-average.txt` | D3 (closure template) |
| `brief-2d-check.txt` | D3 (template soundness); D5 (2D precedent) |
| `brief-junction.txt` | D4; the 12-05 strong-side entry question |
| `brief-target-transfer.txt` | D1, D2 |
| `brief-screen-check.txt` | benchmark of the slab calculation |
| `brief-contraction-check.txt` | target threshold of the neutral calculation |
| `brief-positivity-screen.txt` | which tools the neutral lane may use |
| `brief-stress-word.txt` | wide target, first step (after the transfer reading) |

While I wrote this, six probes from the Codex synthesizer's briefs were launched (rows 2198-2203).
`index.md`, section "Probes already launched", says which of the ten briefs they overlap. I judged the
overlaps from the row text only; I did not open the briefs in `committee/codex-F/`.

## 7. Record checks I ran in this phase

All in `LANE` at `8cb2f025c`. Lines are lines of `FINISH.md` unless a file is named. Commit
`f6167a150` inserts its six rows after line 2280, so these line numbers still hold there.

| Source | What it says | Used in |
|---|---|---|
| Rows 1007, 1009, 1010 | readings of the 2D proofs by Claude Opus 5.5; "checked by no one"; paper URLs at `openai/math` commit `4eaee875`; row 1010: the O(3) paper carries a periodic doubling criterion across cutoffs | 3, D3, D5, briefs |
| `library/prior/gap-o4-pinned-cell-read-opus.md` L59, L102-110, L409-410 | "Restated, not checked."; equation anchors (3.16)-(3.21) | `brief-2d-*` |
| Rows 2060, 2064 | screen numbers as in section 3 item 5; "Not checked by a second provider"; load-bearing steps named | 3, `brief-screen-check` |
| Row 2067 note `library/gap-p4-slab-astra62.md` L65 | identity (4): the matched-pin gain averages to zero over the midpoint law | `brief-2d-average`, `brief-slab-kernel` |
| Rows 2078, 2082 | Theorems 2.2, 3.1, 3.2, 4.1, 5.2 and their check verdicts; sewing identity (3.6) at `library/gap-p4-band-carbon.md` L149 | `brief-slab-kernel` |
| Rows 2090, 2091 | one-wall line ended by rule 13 (c); measured decrement 0.444 (guide); check 2091 verdicts | 3, `brief-slab-kernel` |
| Row 1831 | STEP-1-U "strictly smaller than (PUR-io) and off its path at weak l" | 3 item 7 |
| Rows 2072, 2076, 2080 | nonsinglet fraction at most $2H$; spectator raises the defect at $H=0$; terminal contraction (1), author only | `brief-neutral-twobox`, `brief-contraction-check` |
| `library/gap-crux-solve-astra62-check-opus.md` §5e | the plaquette-mean identity for $\Phi_q$ HOLDS | `brief-neutral-twobox` |
| Rows 712, 1948, 1953 and `library/gap-wpar-astra62-check-opus.md` §1c-1d | the proved coexistence twins and their checks | briefs |
| Rows 2096, 2099, 2101, 2102, 2103 | small-box neutral tests at $\beta=4/5$ and $1$, with their scopes | `brief-junction` |
| Rows 2189, 2194, 2195, 2197 | weak-side and effective-action rows; check 2197's per-cell tolerances | D4, `brief-junction` |
| Rows 1449, 1450, 1453, 1455, 2061, 2062 | release reading and replay; scale lock and scheme drift; OpenAI reading | D2, `brief-target-transfer` |
| Skeleton `library/gap-crux-skeleton-combined.md` L600-680 | E2-E4, M0-G, the `ExpClusters` statement | D2, D5 |
| Lean: `ym4d-term/GapChain/CubicSeed.lean` L105-108, L169-172, L213-219; `lean/gapchain/GapChain/Offset.lean` L701-707; `Stage0.lean` L225-231; `Stage3b.lean` L24-30; `Stage3.lean` L3693, L3737, L3752, L4981 | consumer statements; Lemma BR uses "the full untwisted thermal sum"; `ExpClusters`; word families; face marks | D5, `brief-stress-word` |
| `lean/gapchain/lakefile*`, `RECEIPT-3b.md`, `library/lean-gap-chain-purio-repro-opus.md` | the chain needs Mathlib and the release; row 1691's build recipe on the release fixture | `brief-stress-word` |
| Rule 12 (line 69), rule 13 (line 70), yardstick (line 72), kill kinds (line 74) | check, kill and repair rules; endpoints; row 2114's Bakry-Émery label | 3, 5 |

Hand checks: the two-cut formula (section 3 item 1);
$T_{11}-T_{22}=F_{13}^2+F_{14}^2-F_{23}^2-F_{24}^2$ with direction 4 as time, which equals the
plan's form with direction 0 as time; the cube-sign invariant used in `brief-positivity-screen.txt`
(each cube link lies in two faces of the cube, so the product of the six face-trace signs does not
change under link sign flips).

## 8. What I did not check

- No proof in the record re-derived; no Lean run; no external page fetched (Jaffe-Witten, the
  working group's assessment, the KITP statement, the 2D papers, the repositories).
- The Codex plan's external claims are relayed, not verified.
- My agreement with rows written by Claude models is not independent evidence (section 0).
- The order and provider choices in `index.md` are my judgement, checked by no one.
