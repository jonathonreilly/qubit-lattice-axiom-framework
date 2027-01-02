# Phase T report (Claude Opus synthesizer): the Alpoge releases of 2026-12-07

## 0. Provenance

- **Author.** Claude Opus 5.5, Anthropic synthesizer of Phase T, 2026-12-07/08. One author. No other model checked this report. I did not read the codex-T output.
- **Labels.** CITED (file and line or row), CHECKED (by whom), ARGUED (my argument), GUESSED. "Grep" means a source-text search. A grep is not a build and not a kernel check.
- **Primary sources read:**
  - `exotic/outline.txt` (the 35-page outline): pages 1-14 in full; pages 15-35 read through, with sections 3, 5, 6 and 7 read closely.
  - `exotic/full.txt` (the 259-page write-up): table of contents; lines 470-512 (overview of the count); lines 857-890 (sections 1.6-1.7, "what is standard and what is proved here"); lines 4976-4986 (Haar measures); keyword greps of the whole text (§2.1).
  - `exotic/repo`: README, `lean-toolchain`, `lakefile.toml`, `ExoticFourSphere.lean`, `MonopoleEquations/ExoticFourSphere/ThinTubeGaugeDegree.lean`, `GaugeRepresentations/CoupledMomentMapBound.lean`, the heads of `ExponentialDecay/SpinorSpectralGap.lean` and `WeightedAnalysis/CircleSpectralGap.lean`, and greps of all 6,421 `.lean` files. Local copy at commit 5845c7a, which is the newest commit on github.com/manolesc/ExoticFourSphere (GitHub API, 2026-12-08).
  - `abc/x/statements_only/`: `ExtendedRiemannHypothesis.lean` in full, and greps of all 41 files.
- **Record read:**
  - FINISH rows 1481, 1482, 1486, 1487, 2222, 2337 and 2340 (row text), and row 1449 (grep for its gap clause);
  - `library/prior/alpoge-2026-12-07-luna.md` in full;
  - `library/gap-rh-tools-transfer-check-opus.md` and `gap-rh-tools-transfer-fable.md` (the R7 lines);
  - `library/cmteq-owner-decisions-neon.md` (Q5) and `library/cmtes-owner-decisions-neon.md` in full;
  - `library/cmte-target-opus.md` lines 30-110;
  - the gapchain `lakefile`, `lean-toolchain` and the `sorry` lines of `Stage0.lean`;
  - the S-opus report, index, held `brief-crux.txt` and Grok screen; the process appendix; the tail of `committee.log`.
- **Not read:**
  - `full.txt` outside the ranges above. That is about 12,000 of 12,971 lines.
  - Rows 2336, 2338 and 2339 themselves. I use them through the S-opus report and the held crux text. They do not bear on the transfer verdict.
- **Not run:** no Lean build and no `#print axioms` of the exotic repository; no numerics.

## 1. Answer

**Do not rebuild the attack around this work: not wholly and not in part.** This holds for its mathematics, its Lean infrastructure and its way of working.

1. **Mathematics.** Every theorem in the exotic-sphere argument is about the solution set of an elliptic gauge equation on a closed 4-manifold, or about a signed count of that set. Our open input E(r) bounds an integral over all fields of the SU(2) Wilson measure at order-one coupling. The only standard bridge from solution sets to such integrals is semiclassical. It works only in weakly coupled small boxes, and there the record expects E(r) to fail. So a transfer would land on the wrong side (§3). The abc release has statements and no proofs. It fires no trigger (§3.4).
2. **Lean.** The development is very large and greps clean (§2.1). It uses exactly our gapchain toolchain and Mathlib commit. But nothing in it defines or bounds a lattice gauge measure, a transfer operator or a partition function, and our crux is not blocked by formalization (§4).
3. **Way of working.**
   - The same author, with Claude and Codex as authors of the text and on the same Lean and Mathlib environment, built the Sussman-Alpoge YM4 release. That release constructs a continuum limit and proves no mass gap (row 1449: "no mass gap, no uniqueness").
   - The repository is unchanged since 3932084a9b82 (2026-11-21; GitHub API, 2026-12-08).
   - So this way of working, applied to our problem by the person who uses it, stopped where our record stops. The crux is a missing estimate, not missing verification capacity (§5).
4. **Briefs.** No new probe, so no brief. The held crux text (`S-opus/brief-crux.txt`) stays as it is. Owner decisions in rows 2337 and 2340 stand. I do not ask for a change.
5. **One logistics recommendation (§7).** Watch the GitHub and alpo.ge release channels, not only arXiv. Neither release of 2026-12-07 was on arXiv, and the daily scan would have missed both.

## 2. What the new work is: the facts I rely on

### 2.1 "An exotic four-sphere from monopole equations" (manolesc/ExoticFourSphere @ 5845c7a)

**Claim** (outline p.1, Main Theorem; CITED). There is a closed smooth 4-manifold X that is homotopy equivalent to S^4 but not diffeomorphic to it.

**Construction** (outline §2; CITED).
- Two copies of a truncated complement of four curves in C^2 are glued along eight ends and capped with T^2 x D^2. This gives Y.
- Y is divided by an involution with a fixed torus.
- A multiplicity-three torus surgery on that torus gives X.

**Equations** (outline §3; CITED).
- They are generalized Seiberg-Witten equations D_A Phi = 0, F_A^+ = t ⊙ mu(Phi).
- The gauge group is G = Sp(1) x Sp(1) x U(1) x U(1). The spinor lives in a 32-dimensional quaternionic representation, in two versions rho_1 and rho_2.
- Three algebraic facts carry the analysis:
  - an explicit sum-of-squares identity, |mu(v)|_t^2 >= |v|^4/3 (Prop. 3.3);
  - an energy identity (Prop. 4.1);
  - index zero on the "diagonal" bundle of a homotopy sphere (§7.2).

**Proof structure** (outline §§4-6; CITED).
- Uhlenbeck-type compactness with bubbling (Thms 4.10, 4.11).
- A degree defined up to sign (Thm 5.3, proofs omitted in the outline).
- Vanishing on any manifold diffeomorphic to S^4 along a "comparison path" (Thm 6.2, via a larger theory containing both doublets).
- Non-vanishing near an explicit seed spinor when the metric has a thin tube end (Thm 6.4: twice an odd number).
- A reduction (Thm 6.5).
- Remark 6.6: both computations assume X ≅ S^4 and derive a contradiction. No invariant of X is defined.

**Status as the authors give it.**
- Outline §1.2: "not a complete proof and not an independent verification". Omitted proofs are marked in red.
- README: the topologists who posted it "do not claim to understand these documents yet".
- Full write-up §1.7: the proof "uses no index theorem, determinant line, compactified moduli space, Sard–Smale theorem ... and no analytic gluing theorem". A cut-off configuration is made exact "by changing the perturbation".

**Lean** (my greps and file reads; not a build).
- Toolchain `leanprover/lean4:v4.33.1`; Mathlib rev `0df444a360eaa60ab8c11dca51a86af692955474`. This is identical to our `lean/gapchain` lakefile and toolchain, and to the environment row 1455 replayed for the SA release (cmte-target-opus.md P5).
- Size: 6,421 files and 722,721 lines. MonopoleEquations alone has 5,884 files and 619,367 lines. There are 52,969 theorem or lemma declarations, 10,161 defs and 2,597 `Fact` instances. Our gapchain has 16,020 lines.
- Greps found zero occurrences of `sorry`, `admit`, `native_decide`, `implemented_by`/`@[extern]` and top-level `opaque`, and no `axiom` declaration.
- The top theorem `existsExoticFourSphere` is `Fact.out` of an instance. That instance is built in `ThinTubeGaugeDegree.lean` from four `Fact` hypotheses (SphereEquationDegreeEqZero, ReductionToGeometryAndDegree, ThinTubeGeometricFamilyExists, ThinTubeGaugeDegreeNonzero). It is closed by `inferInstance` at `NeckAndEndConditionInstances.lean:2931`. So the proof is a DAG of named Props joined by instance search.
- **Whether it builds and what `#print axioms` reports is unknown on our side.** I recommend not finding out (§4).

**Keywords in `full.txt`** (grep counts).
- Zero hits: "Wilson", "Osterwalder", "path integral", "partition function", "mass gap", "Hamiltonian", "Gibbs", "cluster expansion".
- "lattice": 47 hits. They mean the screw lattice of the thin-tube quotient, for example lines 480, 505 and 6033 ("the three-prong model divided by a lattice, as fine as we please"). It is not a field cutoff.
- In Lean, "spectral gap" means classical linear cross-section estimates for decay along necks. Example: `CircleSpectralGap` is a Wirtinger inequality on a half-circle.
- Haar measures appear as `addHaar` (Lebesgue measure) and as Haar probability measures on G and Sp(1). The latter are used to average "probes" in the thickening and bubble-tree constructions (full.txt lines 4976-4986; `BubbleTreeModels/PositiveScaleParameterMeasure.lean`). None is a measure on gauge fields.

### 2.2 The statements-only release (alpo.ge statements_only.tar.gz)

- 41 Lean files, 7,424 lines, 41 `sorry` (grep). For example, `ExtendedRiemannHypothesis.statement : Statement := sorry`.
- The files state conjectures and give no proofs. No file contains the word "shtuka".

### 2.3 The Sussman-Alpoge YM4 release

- It is unchanged since 3932084a9b82 (2026-11-21; the last 8 commits read with the GitHub API on 2026-12-08). So Alpoge's work of 2026-12-07 does not touch our family's own source.

## 3. Does the mathematics help? No

### 3.1 The structural reason (ARGUED)

The crux, as the held text states it:
- **E(r):** Phi_2(D; beta) = 16 log Z(D^4) - log Z((2D)^4) <= 1/100, at one physical side fixed independently of the cutoff, on one family, at that family's coupling.
- Up to a factor of two, this is box-scale 't Hooft confinement: twist ratios z_v near one, plus a small neutral excited trace (row 2336 §3, as the held text quotes it).
- The side must lie past the confinement crossover (rows 2336 and 2338, ARGUED there). The effective coupling there is of order one, and the integral is dominated by typical, rough fields, not by classical solutions.

The exotic argument controls sets of exact solutions:
- a priori bounds through the maximum principle on |Phi|;
- energy identities;
- epsilon-regularity and bubbling;
- a signed count.

A statement about solutions reaches a Wilson integral only through a semiclassical expansion, that is, through the action barrier dominating entropy. That needs weak coupling in a box small compared with the confinement length. That is exactly the regime where:
- the record expects E(r) to fail;
- lower bounds on Phi_2 are expected and are not counterexamples (row 2339; the held crux text, "Where the side must be").

So even an ideal transfer would give a small-box lower bound. That is the wrong side and the wrong regime.

### 3.2 Each candidate analogy, tested against the G1' comparators (ARGUED)

G1' (row 2337, Q5) asks which step fails on Maxwell, weak 4D U(1), the coexistence twins and a hidden spectator.

| Item in the exotic argument | Closest reading for E(r) | Why it fails |
|---|---|---|
| Annular hole-filling, epsilon-regularity, exponential decay on necks (full §8.2, Prop. 8.6; Luna's closest item) | Decay of a covariance at physical separation | Classical, about solutions. Its linear core (cross-section spectral gap) holds as well for Maxwell-type operators, so no step fails on Maxwell or U(1). Already screened at the method-class level (row 2222; Luna note §1(c)). |
| Energy identity and "emptiness" (outline Prop. 4.1; full §19, "Witten identity") | An action lower bound forbids configurations | A lower bound on action becomes a lower bound on twist or interface free energy. E(r) needs the opposite: z_v near one, that is, an upper bound on magnetic-flux cost. This is the same direction error the S-opus screen found in Grok's plan B, §2(a). |
| "Phase-transition energy" along sign-reversing lines (outline §6.4, (CP2); Thm 2.12(b)) | Interface tension along a twist sheet | It is a lower bound on cost again, for classical solutions. Wrong direction, wrong object. |
| Degree invariance along a comparison path (Thm 6.3) | Continuation in beta from strong coupling, where the gap is known (yardstick 0.816), to the families' couplings | The continuation is valid because compactness (uniform a priori bounds) holds along the whole path. The analog in beta is a cutoff-uniform bound across the crossover. That is E(r) itself, so it is a restatement under rule 13(d). |
| Embedding rho_1 and rho_2 in a larger theory rho-hat (outline §6.2 (1)) | Embed SU(2) Wilson in a larger lattice theory (fundamental Higgs, vortex fugacity), prove the gap there, then decouple | On file and rated low: `gap-brainstorm-max.md` ideas 33-34 ("NOCRIT in kappa"); twist and vortex rows 778-799 and 1025-1029. The decoupling limit is the crossover. |
| Proper moment map by a sum-of-squares identity (Prop. 3.3) | Algebraic coercivity of a potential | The Wilson weight lives on a compact group. Coercivity costs nothing there and separates nothing: U(1) has it too. |
| Requirement-driven design of (G, V), with smaller theories failing named requirements (outline §7.3) | Design an auxiliary model or regularization that makes E(r) easy | Phi_2 at a fixed physical side tends, as the cutoff goes to zero, to a value fixed by continuum physics in the universality class. A designed lattice action changes only the cutoff corrections, not the crossover. The design pattern itself is the format G1' already demands. |

None of these names a step that fails on Maxwell, U(1), the twins or a spectator. So none passes G1'. I found no other candidate in the parts I read.

### 3.3 Luna's reading (row in `library/prior/alpoge-2026-12-07-luna.md`)

- Luna (OpenAI gpt-6-luna) read outline pp. 2-3 and 19-23 and full write-up pp. 61-67. It concludes "MECHANISM no; LEAN-REUSE no" for both sources.
- My reading used other pages and other questions, from a different provider, and reaches the same conclusion. One correction to Luna §1(b): Luna says `norm_num` appears for local constants. The development also proves its polynomial identities with `ring` (6,787 uses) and `linear_combination` (852 uses). This changes nothing for us.
- This is agreement of two readings. Neither is a kernel check, and neither covers the whole 259-page text.

### 3.4 The statements-only release

- Statements with `sorry` carry no method (agreeing with Luna §2).
- Trigger R7 (rows 1481 and 1487; check-opus line 201) needs "a statement that places the sixteen masses ... into a number field with a stated integral structure". Nothing in the 41 statements does that. R7 is not fired.

## 4. Does the Lean infrastructure help? No

1. **No object we need.**
   - The development has no Wilson measure, transfer operator, partition function, reflection positivity or cluster expansion (§2.1).
   - Its analysis is chart-by-chart classical PDE: jets, Uhlenbeck radial gauges on convex charts, weighted decay on necks, bubble trees.
2. **Our open Lean items are not of that kind.** The gapchain `Stage0.lean` stubs (lines 130, 148, 255, 278) are:
   - the neutral trace and the seed (Stage 4);
   - public reconstruction, moments and completion (Stage 2);
   - twisted propagation, slab estimates and the volume limit (Stage 3).

   None uses differential topology or elliptic PDE. The seed is the crux. The others sit downstream of it (owner rule: hardest first).
3. **Shared environment.** The toolchain and Mathlib commit are the same as gapchain and SA. If a future consumer ever needs one of its lemmas, it imports without a migration. I record this as a fact, not as a reason to act.
4. **Do not build or verify it.**
   - At 722,721 lines, a build on the Mini (6 GB cap) would take a long time at heavy memory use.
   - Nothing of ours depends on the exotic theorem. A `#print axioms` result would change no decision.

## 5. Does the way of working help? As evidence, yes. As a reason to rebuild, no

**What the release shows** (CITED §2.1, ARGUED reading):
- A Lean-complete development about 45 times the size of our gapchain is feasible for this author with an internal Claude.
- A formalization-economical proof design: avoid heavy imported theorems; replace an analytic gluing theorem by a choice of perturbation that makes the cut-off configuration exact.
- A typecheckable obligation DAG: 2,597 `Fact` instances. Open nodes show up as instance failures, not as prose.
- A requirements list (R1-R7) with smaller theories that fail named requirements (outline §7.3).

**Why that does not justify a rebuild:**
- **The decisive evidence is SA.** The same author built the Sussman-Alpoge YM4 release in this way, on the same Mathlib commit, with Claude and Codex as authors of the text. Our readings (row 1449, cross-provider row 1450) record that it proves "no mass gap, no uniqueness". Our consumers turn its continuum limit into a gap only from E(r) or purity. The way of working, applied to this problem, delivered the construction side and stopped at the same input.
- **Our record's bottleneck is a missing estimate, not checking.** Since Phase P, every wave has ended at the same first unproved step (the S-opus report, S-C2, quotes rows 2338 and 2339). The cross-provider checks have returned and the gate found no untried mechanism. Lean-first proof writing would make a proof cheaper to trust. It would not supply the upper bound at order-one coupling.
- **The requirement-list pattern is already our gate.** G1' asks for a mechanism and the named step that fails on each comparator. That is the §7.3 shape.

**What I would carry over, at no slot cost.** Suppose a new top model's crux run returns a claimed proof of E(r) or N(r). The check brief written under the S-opus decision rules should list the load-bearing steps as named Props, in the exotic repo's `Fact` style, in the gapchain environment where the objects exist. That is a way to write the check, not a new rule. The lead and the synthesizer of that phase can use it or not.

**What I would not do:**
- recast the team as Lean-first;
- drop cross-provider checks;
- treat "a model that writes 700k lines of Lean" as a reason to run current models on the crux again. Row 2337 Q5 and row 2340 Q1 stand.

## 6. The whole problem (charter questions; what this phase changes)

1. **True shape** (from the record, as the held crux text states it).
   - Through checked consumers, the SU(2) gap on a selected continuum theory reduces to one finite-volume inequality, E(r).
   - It must hold at one physical side past the confinement crossover, uniformly in the cutoff, on one family.
   - The new work does not change this shape.
2. **Essential difficulty.**
   - A cutoff-uniform upper bound on the excited time-D weight (twist deficits plus neutral trace) at order-one effective coupling.
   - A valid proof must use a quantitative fact that is specific to 4D non-abelian SU(2) and fails for Maxwell, weak U(1), weak 5D SU(2) and the coexistence twins.
   - The new work, being classical and about solution sets, uses no such fact (§3).
3. **Routes.** Unchanged: the held crux text for each new top model, with the S-opus decision rules for its return. The new work opens no route.
4. **First concrete steps.** None to dispatch now. The next action is the held crux run when an eligible new top model is online. If the model behind this release is ever offered to us, it is such a model under row 2340 trigger 1.
5. **Early signs that a route built on this work is wrong.** Any of these:
   - The route's estimate is about solutions or critical points of the action, not about the measure.
   - Its strongest output is a lower bound on an action or a free energy.
   - Its key step holds unchanged for U(1) or Maxwell.

   Every candidate in §3.2 shows at least one of these signs.
6. **Do not spend effort on:**
   - building or kernel-checking the exotic repository;
   - a full read of the 259-page write-up for YM purposes;
   - a further model reading of either release;
   - the 41 abc statements;
   - monopole, instanton or classical-solution routes to E(r) (record: row 2222; this report §3);
   - porting its Lean analysis into gapchain.

## 7. Next probes, decisions and one logistics recommendation

- **Briefs: none.**
  - No new current-model proof brief: no mechanism passes G1'.
  - No check: nothing of ours builds on the new work, and Luna's verdict is now matched by a reading from another provider (§3.3).
  - No change to the held crux text: a note on these releases would only invite a new model to read them.
  - `index.md` records this.
- **Owner decisions: none needed.** Rows 2337 (Q5 gate) and 2340 (pause until a trigger) stand. The owner's "We might rebuild around the new work if needed": in my judgement it is not needed.
- **Logistics recommendation (for the lead; not a brief and not an owner decision).**
  - Add three watch targets to the daily method scan:
    1. new commits to `ethanwsussman/Yang--Mills-LLM-experiment` after 3932084a9b82;
    2. new releases at alpo.ge;
    3. new repositories or releases by the same groups on GitHub.
  - Both 2026-12-07 releases came outside arXiv, and only the owner's message caught them.
  - A hit fires a Luna reading row, and then the row 2340 trigger-2 screen, as now. One `gh api` call per target per day is enough.

## 8. Limits

- About 92 percent of `full.txt` is unread by me. My verdict rests on:
  - the outline, which the authors call a complete description of sections 2-4;
  - the write-up's own overview and its list of standard inputs;
  - greps for every measure-theoretic and QFT term I could name.

  A buried section that defines a measure on gauge fields cannot be ruled out by this reading. The greps make it unlikely (GUESSED).
- The Lean facts are greps of source text at 5845c7a. I did not build, elaborate or print axioms.
- My readings of rows 2336-2339 come through the S-opus report and the held crux text, not through those rows' notes.
- "The way of working stopped where our record stops" (§5) rests on rows 1449 and 1450 and on cmte-target-opus.md C-SA, all read today, and on the SA commit list. It does not claim that SA's authors tried for a gap and failed. It claims only that their release proves none.
