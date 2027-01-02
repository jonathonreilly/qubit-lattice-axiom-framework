# Phase U report (Claude Opus synthesizer): what Alpöge does differently, and what we should copy

## 0. Provenance

- **Author.** Claude Opus 5.5, the Anthropic synthesizer of Phase U, 2026-12-08. One author. No other model checked this report. I did not read the codex-U output.
- **Labels.** CITED (file and line, or row), CHECKED (by whom), ARGUED (my argument), GUESSED (my estimate). "Grep" means a source-text search. A grep is not a build.
- **New work read (primary):**
  - `exotic/repo/README.md` in full.
  - `exotic/outline.txt`: pages 1-6 and 26-34 in full (status, main ideas, logical structure, the computation, and §7 "Why this gauge group").
  - `exotic/full.txt`: lines 700-895 (the step table with its "Uses" and "Mark" columns, §1.6 "What is standard and what is proved here", §1.7).
  - `exotic/repo` Lean: `BubblingCompactness/HoleFillingDecay.lean` lines 1-80 and 137, `BubblingCompactness/EllipticRegularityStatements.lean` lines 1-40 and 69, and whole-repository greps (counts in §2).
  - `abc/x/statements_only`: greps of all 41 files.
  - The Sussman-Alpöge (SA) release README, local copy `~/ym4d-lead/sa/README.md`, in full; `~/ym4d-lead/sa-new/overview.txt` lines 1-60.
- **Our record read:**
  - FINISH rows 2214, 2080, 2206, 2245, 2325 (row text), 2330-2341 (row text), 778-799 (first 700 characters of each).
  - `library/cmteq-owner-decisions-neon.md` (row 2337) and `library/cmtes-owner-decisions-neon.md` (row 2340) in full.
  - `library/cmte-pressure-opus.md` lines 60-125 (row 2214, P1-P7 and Reduction R-E).
  - `lean/gapchain`: `lakefile.toml`, `RECEIPT-final.md`, the RECEIPT lines on where it was built, `Wilson.lean` lines 96-300, `PurIo.lean` lines 15-35, `Purity.lean` lines 1-40, `Offset.lean` lines 690-740, the `sorry` lines of `Stage0.lean`.
  - `ym4d-term/GapChain/CubicDefect.lean` lines 50-60, `CubicSeed.lean` lines 160-237, `ym4d-term/RECEIPT-CubicSeed.md`.
  - `committee/S-opus/brief-crux.txt` (the held crux text) in full; `committee/T-opus/report.md` in full; `committee/codex-T/report.md` in full; `committee/process-appendix.txt`; `committee/committee.log` lines 118-127 and the tail.
  - `~/ym4d-lead/sa-watch/state.json` (state of our issues on the SA repository, last check 2026-12-06).
- **Measured by me (scripts and greps, not checks by another model):** sizes of the exotic repository and of our lane (§2, §3).
- **Not read:** about 12,000 of the 12,971 lines of `full.txt`; the codex-U output; the 2,071 library notes beyond those listed.
- **Not run:** no build of the exotic repository; no `#print axioms` on it; no build of gapchain; no numerics.

## 1. Answer to the owner's question

**Short answer.** On our problem Alpöge is not ahead of us. He is stuck at the same place, or he has not tried it. What he does better is mostly two things we cannot copy: he has an internal model, and he is a mathematician who picks problems with a known route. One part of his method we can copy and have not tried on the crux: **one long, continuous attack, written in Lean from the start, where the Lean kernel checks every step**. Our attacks on the crux are short single sessions of prose that another model must check. I recommend that we run one such long, kernel-checked attack on the seed. That needs an owner change to rows 2337 and 2340 (§5). It is not a promise of a proof (§5.4).

1. **"All those proofs" is not established.**
   - The 41 abc files contain no proofs. Each has exactly one theorem, `theorem statement : Statement := sorry` (my grep: 41 files, 41 `sorry`).
   - The exotic four-sphere is a claimed proof. Its outline says it is not a complete proof and not an independent verification (outline §1.2, p. 1). The topologists who posted it say they do not yet understand it (README). Nobody on our side has built it or printed its axioms. Its source has no `sorry`, `admit`, `native_decide` or `axiom` (my grep; T-opus and codex-T found the same).
2. **On our problem, his way of working stopped where ours stops.** The SA YM4 release is his Yang-Mills work, with Sussman, with Claude writing the text "under the guidance of" Alpöge (SA README, line 1). It constructs a continuum limit. It leaves the mass gap and vacuum uniqueness open (CITED: `lean/gapchain/RECEIPT-final.md`, which quotes complete account I, lines 3212-3222; row 1449). Its YM4 manuscript is unfinished (SA README, line 9). Our kernel-checked theorems use its release and turn its continuum limit into a gap only from an extra input. That input is our seed E(r).
3. **What differs, and what we can copy** (details in §3 and §4):

   | Difference | Can we copy it? |
   |---|---|
   | D1. An internal model, stronger than public ones (GUESSED from the results) | No. Row 2340 trigger 1 already reserves the crux for a new top model. |
   | D2. An expert who chooses problems with a known route and steers the model | No. Our crux has no published route (row 2325). None of our 15 issues on the SA repository shows an event by anyone else. |
   | D3. One continuous, accumulating development, not many short sessions | **Yes.** Not tried on the crux. |
   | D4. The kernel checks the analysis itself, so no model needs to check each step | **Yes.** We do this only for the consumer chain, not for crux attacks. |
   | D5. Statements first: the whole proof is laid out as named Lean statements, then proved one by one | **Yes.** Our seed E(r) is still prose; its link to our Lean consumer is a hand composition (row 2214 P7). |
   | D6. Design from requirements: list what the construction must do, and build it to do that | **In part.** Our object is fixed, but the proof's architecture is free. We use our requirement list only to reject proposals, not to build one. |
   | D7. He releases unchecked work | We should not copy this. |

4. **What we should do differently** (§5):
   - Put the seed and its consumer into the Lean kernel now (brief 1), and have the other provider check that the Lean statement says what the record says (brief 2). This needs no owner change.
   - Then run **one** long, kernel-first campaign on the seed by a current model. It works in stages: design from requirements, then statements, then proofs. It has stop rules fixed in advance (brief 3), and its architecture gets a cross-provider check (brief 4). This needs an owner change (§5.2).
5. **What I do not recommend:** rebuilding around the exotic mathematics; building or checking the exotic repository; generating more prose volume; dropping cross-provider checks; changing the target.

## 2. What the new work shows about how it was made

### 2.1 The exotic four-sphere (manolesc/ExoticFourSphere at 5845c7a)

- **Who and what.** The README says Alpöge produced the Lean code at Anthropic with an internal version of Claude. Both documents were produced with Claude. The README does not say how long it took, how much Alpöge steered, or what the model's settings were. So I treat these as unknown.
- **Size** (my greps):
  - 6,421 `.lean` files and 722,721 lines. The median file has 101 lines; 90 percent have at most 179.
  - 53,012 `theorem` or `lemma` declarations.
  - 1,631 named statements, that is, definitions of the form `def X ... : Prop`.
  - 2,597 `Fact` instances.
- **Statements first, proofs separately** (CITED). Example: `EllipticRegularityStatements.lean` line 69 defines `MonotoneHoleFillingDecay : Prop`. `HoleFillingDecay.lean` line 50 proves it. Line 137 exports the proof as `instance : Fact MonotoneHoleFillingDecay`. Consumers get it by instance search. The top theorem is `Fact.out` of an instance built from four such named statements (T-opus §2.1 and codex-T both read this). So the proof is a typed graph of named statements. Progress is the number of statements that have a kernel proof. An open statement is a missing instance, not a sentence in a note.
- **The analysis is in the kernel.** The analytic estimates are Lean theorems over Mathlib's real analysis: mean-value inequality, epsilon-regularity and hole-filling decay (`EllipticRegularityStatements.lean` lines 1-40). They are not hand proofs with a few integer checks.
- **A step table with weights** (full.txt lines 700-850). Each of 25 steps lists where it is proved, which steps it uses, and a mark: "routine", "delicate" or "main step".
- **Formalization-aware design** (full.txt §1.6-1.7, lines 857-888). The proof avoids the index theorem, determinant lines, compactified moduli spaces, Sard-Smale and analytic gluing. A cut-off configuration becomes an exact solution by a change of perturbation. Standard results are proved again inside the work when they are needed in a more general form (§1.6).
- **Design from requirements** (outline §7, pp. 29-34). The text lists seven things the theory must do (R1-R7). It then shows which smaller theories fail which requirement (§7.3). Each block of the final group and representation repairs a named failure (§7.4). The theory is matched so that the seed spinor exactly uses up an energy budget (§7.5). The outline calls §7 a reading of the choices, not the argument's own motivation (p. 29).

### 2.2 The 41 statements-only files

- These are statements without proofs. They show the order of work: the targets are fixed in Lean first, and the proofs come later. They carry no method we can use (T-opus §3.4; codex-T).

### 2.3 The SA YM4 release (the same author's work on our problem)

- **Method** (SA README lines 14 and 27): extend Balaban's published programme; let Claude generate "slop" in large volume; let Codex cut it down to a manuscript; referee and freeze parts.
- **Scale** (SA README line 9): YM4 has about 61,000 pages generated, about 30,000 refereed and frozen, and the manuscript is unfinished.
- **Result on our problem:** a continuum limit; no gap, no vacuum uniqueness (§1 point 2).

## 3. How this compares with how our team works

### 3.1 Volume is not the difference

- Our lane has 2,341 FINISH rows, 2,071 library notes and about 13.4 million words of notes (my `wc`). At about 500 words a page that is roughly 27,000 pages (GUESSED conversion). That is the same order as SA's 30,000 frozen pages.
- Our lane has about 184,000 lines of Lean (my `wc`, outside build folders). That is a quarter of the exotic repository.
- So more volume is not what we lack.

### 3.2 The organisation of the work is the difference (D3)

- **Our crux attacks are short and separate.**
  - Measured from the log and rows: row 2336 ran about 12 minutes (committee.log lines 118-119). Row 2339 ran 30 minutes in 40 turns. Row 2330 ran 53 minutes. Some earlier lane runs had up to 6 hours (row 2080).
  - The held crux text counts about eleven direct runs on the seed, by four providers, on eight formulations. Each stopped at the same unknown (S-opus `brief-crux.txt`, "Earlier attempts").
  - Each run starts from the record, not from a living development. Its output is a note. The next run reads notes.
- **Our rules now keep it that way.** Row 2337 (Q5, G2) allows a direct attack on the seed only as one crux run per new top model. Row 2340 pauses committee phases until a trigger. So no current model may attack the seed again, and no attack can be longer than one session.
- **Committee overhead.** Since 2026-12-05 the committee has run about 20 phases (A to U), each with two synthesizers. In the same time the seed got about eleven direct runs (ARGUED from the log and the held text). More model time went to deciding what to run than to the crux.
- Earlier the lane did run chains. Rows 778-799 (2026-11-12) were a ten-step chain on the vortex free energy, each step chosen by the previous result and checked by another provider. But each step was still a fresh session that wrote prose.

### 3.3 The kernel is the difference that makes long runs possible (D4)

- **Crux attacks: analysis in prose, kernel for integers.** For every run in rows 2330-2339 the lead's Lean replay covers only integers, constants or budget arithmetic. Every analytic step is a hand proof. CITED: row 2330 ("every analytic step is a hand proof"), 2331, 2332, 2335 ("cover constants only"), 2336 ("integer steps only"), 2338 ("integer arithmetic only"), 2339 ("6 integer theorems").
- **Checks are needed, and they find failures.** So every analytic claim needs a check by another provider (FINISH rule 12 (d)). The checks find real errors. Row 2333 found that F5 and the maximality claim of row 2332 FAIL. Row 2334 found that three items of row 2330 FAIL.
- **So short runs are the rational response to prose.** An unchecked long prose run piles up unchecked steps. That is why our process cuts attacks into short pieces with checks between them (ARGUED).
- **With the kernel, the check moves.** It moves from every step to the statements only. Then a long run can go on alone. A model has to check only that the Lean statements say what we mean. This is what lets a development of 53,000 theorems be built without 53,000 checks (ARGUED).
- **We already have the base.**
  - The gapchain project defines the SU(2) Wilson measure on periodic tori over Mathlib's Haar measure. Its `GapChain.Wilson.Z` is the same untwisted, unnormalised Z as the held crux text (`Wilson.lean` lines 125-161 and 290).
  - It proves positive transfer-trace representations (`Trace.lean`, `Periodic.lean`).
  - It proves, with only standard axioms, an SU(2) mass gap and unique vacuum from a purity test (`Offset.lean` line 701) or from a cubic-torus test (`ym4d-term/GapChain/CubicSeed.lean` line 222; RECEIPT-CubicSeed.md).
  - Our consumer side is therefore already in Alpöge's style. Our crux side is not.

### 3.4 The seed is not a Lean statement (D5)

- Row 2214's Reduction R-E takes "A_r infinite" to the Offset theorem. A_r is the set of SA cutoffs where Phi_2(r L^k) <= 1/100. Its own label is "PROVED (composition; the end-to-end statement is not formalized)" (`cmte-pressure-opus.md` line 111).
- Its pieces are:
  - row 2080's contraction (1), checked by row 2206;
  - P1, a Hölder step to Q = 512;
  - P5, from the pressure defect to purity, by hand from Lean lemmas.
- So the target that every crux run attacks is a prose definition. The step from it to our kernel theorem is a hand proof that no one has checked end to end.

### 3.5 Requirements as a tool to build, not only to reject (D6)

- Our record has a requirement list. These are the "theories a valid proof must tell apart" in the held crux text: weak U(1) and Maxwell, weak 5D SU(2), the coexistence twins, a spectator, SU(N >= 5). Row 2337's G1' uses that list to reject briefs.
- Alpöge's §7 uses its list the other way round. It builds the theory to meet every requirement and shows where each smaller choice fails.
- Our object, the Wilson SU(2) measure, is fixed. A different lattice action changes only cutoff effects (T-opus §3.2; codex-T). But the proof's architecture is free: block maps, auxiliary fields, the finite-volume criterion and the intermediate statements. Nobody has designed that architecture from the requirement list, as a kernel-checked statement graph, in one continuous effort (ARGUED from the record I read; the grep of the lane finds no Lean file that states a crux architecture).

### 3.6 What we cannot copy (D1, D2)

- **D1, the model.** The README says an internal version of Claude produced the code. I GUESS that a model able to produce 722,721 lines of analysis that compile is stronger than the models we have. If so, it is the largest single factor, and nothing in our process can replace it. Row 2340 trigger 1 already gives a new top model the held crux text first.
- **D2, the expert and the problem choice.**
  - Both of Alpöge's large outputs extend a published route. SA extends Balaban's programme. The exotic proof adapts Seiberg-Witten, Uhlenbeck, Taubes and Feehan-Leness methods, and its §1.7 lists the sources step by step.
  - Our seed has no published route to it. Row 2325 (checked) is a census of upper-bound sources outside convergent expansions. It finds none shown to reach order-one coupling in 4D at a fixed physical size.
  - We also have no domain expert in the loop. None of our 15 issues on the SA repository, filed 2026-11-04 to 11-10, showed an event by anyone else at the last check (`sa-watch/state.json`, 2026-12-06).
- **D7, the release standard.** Alpöge's group releases work they have not verified. We hold claims until another provider checks them. Keep ours.

## 4. Summary: reproducible or not

| | Reproducible with our resources | Evidence it matters |
|---|---|---|
| D1 model | No | GUESSED: the largest factor |
| D2 expert, known route | No (expert); no route exists for the seed | Row 2325 |
| D3 continuous development | Yes: one agent with a persistent file and Lean folder, over days | Exotic size and DAG; our 12-53 minute crux runs |
| D4 kernel checks analysis | Yes: gapchain already has the objects; Mac mini builds them (RECEIPT-1d, RECEIPT-CubicSeed) | Our checks find real errors (rows 2333, 2334) |
| D5 statements first | Yes: state the seed in Lean; formalize R-E | Row 2214 P7 not formalized |
| D6 design from requirements | In part: the architecture, not the measure | Outline §7 |

Resource limits that bind:
- The Mini has 16 GB of memory and a 6 GB cap for our work. A gapchain module build peaked at 4.86 GB (RECEIPT-final).
- The laptop Codex weekly allowance was at 77 percent on 2026-12-08, with a reset on 2026-12-10 (committee.log).
- The Anthropic allocation is set by the lead.

## 5. What we should do differently

### 5.1 Now, no owner change needed: put the seed into the kernel

- **Brief 1 (`brief-kernel-seed.txt`).**
  - Define Phi_2 and the SA entrance set A_r in Lean from `GapChain.Wilson.Z`.
  - Prove in the kernel that "A_r infinite" gives the conclusion of the existing Offset gap theorem. This formalizes row 2214's Reduction R-E: the contraction of rows 2080/2206, P1, P5, P6 and P7.
  - It is a current-model proof brief of interface type. It carries the Q5 header and is my one gated brief.
- **Brief 2 (`brief-kernel-seed-check.txt`).** The other provider rebuilds brief 1's module, prints its axioms, and checks that each Lean statement says what the record says. Traps to look for: real logarithm and division conventions, natural-number truncation, quantifier order, vacuous premises. Kind: check (exempt).
- **What this changes.**
  - The conditional theorem "the seed on SA implies an SU(2) gap for the selected scalar hierarchy" becomes one kernel-checked statement with one named open hypothesis. Today it is Lean plus a hand composition.
  - Any future claim of the seed, from a new top model or from brief 3, can then be checked by the kernel against a fixed statement. Only its faithfulness needs a model.
  - It does not move the seed itself. It is the tool the next step needs (owner rule of 11-22, "build the missing tool").

### 5.2 Owner decision requested: one long, kernel-first campaign on the seed

**Recommendation to the owner.** Amend row 2337 (Q5) and row 2340 as follows. The committee pause stays.
- **(a)** Allow **one** sustained campaign on the seed by a current model, outside the "one crux run per new top model" clause of G2. Conditions:
  - The campaign states its target as the Lean statement of brief 1.
  - Before any proof work, it states its architecture as named Lean statements with a kernel proof that they imply the target.
  - At that first checkpoint, at least one of its nodes must be shown false on weak U(1) or Maxwell, or on another listed comparator. That node carries the SU(2) input. This is G1' moved from the brief into the run, because no synthesizer can name an untried mechanism in advance (rows 2340 and 2341; S-opus and both T reports found none).
- **(b)** Count only kernel-checked statements as progress. Prose is for planning.
- **(c)** Keep cross-provider checks at two points: the architecture's statements at checkpoint 1, and any final claim (brief 4). Do not check individual steps the kernel has accepted.
- **(d)** Fix stop rules and a budget in advance (in the brief; the budget goes in the footer). Suggested: at most about 12 hours to checkpoint 1, at most 3 days of wall time in all, at most three redesigns.
- **(e)** G2's list of restatements still applies. A node that equals the seed or a listed restatement is not progress.
- **(f)** G3 stands: no fixed physical side.

**Briefs that depend on this change:** brief 3 (`brief-campaign.txt`) and brief 4 (`brief-campaign-check.txt`). Briefs 1 and 2 do not depend on it.

**Why I recommend the change.**
- This format is the one reproducible difference between Alpöge's work and ours that we have never tried on the seed (§3.2-3.3).
- The current rules stop every current model from attacking the seed, and stop every attack after one session. Under those rules nothing will change until a new top model arrives (row 2340).
- The cost has a bound (d), and the stop rules make a failed campaign cheap to recognise.

**Why the owner might refuse.**
- The format did not give SA a gap (§1 point 2), with a stronger model and an expert.
- The record's diagnosis is that the seed needs a missing estimate, not more checking (T-opus §5).
- A long run on the same models may produce a longer restatement. Stop rule (a) and rule (e) are there to catch exactly that.

### 5.3 When a new top model arrives

- Run the held crux text first, as row 2340 says.
- If the owner adopts §5.2, also offer that model brief 3. A stronger model in the long format is the closest we can come to D1 plus D3 (ARGUED).

### 5.4 What to expect (GUESSED)

- I put a low probability on brief 3 proving the seed. Its most likely result is a kernel-checked architecture in which one named node carries the SU(2) input and stays open. That node will be more exact than any prose formulation on file.
- A smaller chance: the campaign finds that a node it expected to be true fails on a Wilson case. That would be a real negative result with a kernel certificate.
- Briefs 1 and 2 have high value per cost, whatever brief 3 does.

## 6. Probes

| Order | File | Kind | Provider |
|---|---|---|---|
| 1 | `brief-kernel-seed.txt` | Current-model proof brief, interface type (Q5 header) | Either. Prefer the Mac mini runner of the provider with room, where the built SA release is |
| 2 | `brief-kernel-seed-check.txt` | Check | The provider that did not write brief 1 |
| 3 | `brief-campaign.txt` | Sustained kernel-first campaign: a new kind that depends on the owner change in §5.2 | Anthropic |
| 4 | `brief-campaign-check.txt` | Check, at checkpoint 1 and at any final claim | OpenAI |

Details, dependencies and output paths are in `index.md`.

## 7. The charter questions, briefly

1. **True shape.** Unchanged from the record. Through checked consumers the SU(2) goal reduces to one finite-volume inequality, the seed E(r), on one family. It must hold at a fixed physical side past the crossover, uniformly in the cutoff.
2. **Essential difficulty.** An upper bound at order-one coupling on the collective low-energy weight at physical size, using a fact specific to 4D non-abelian SU(2). The new work does not change this.
3. **Route.** The same target, attacked in a new format (§5). There is no new mathematical route.
4. **First steps.** Briefs 1 and 2 now. Brief 3 after the owner decides.
5. **Early signs that the change is wrong.**
   - Brief 2 finds the Lean seed statement unfaithful, and a repair does not fix it.
   - Brief 3's first architecture has no node that fails on U(1) or Maxwell.
   - After three redesigns, every open node is the seed or a listed restatement.
   - Brief 3 counts prose steps as progress.
   - Any of these ends the format trial.
6. **Do not spend effort on:**
   - building or checking the exotic repository (others will; nothing of ours depends on it);
   - porting its PDE library;
   - the abc statements;
   - more prose volume ("slop") without a kernel;
   - monopole or classical-solution routes to the seed (T-opus §3; row 2222);
   - more committee phases while the campaign runs. Its checkpoints are checks, not phases.

## 8. Limits

- What I say about how Alpöge works rests on the artifacts and two READMEs. Neither README says how long the work took, how the model was driven, or how much the human chose. "Internal model" and "expert steering" are the two largest factors in my judgement (GUESSED). They cannot be measured from here.
- The run times of our crux attacks come from three rows and the committee log. I did not time all eleven.
- My claim that no crux architecture exists as Lean statements rests on greps of the lane (eight Mathlib-importing files outside gapchain, all certificates or small identities). A file elsewhere in the repositories could have been missed.
- I did not build gapchain or check that the Mac mini fixture still builds. Briefs 1-4 assume it does (RECEIPT-final and RECEIPT-CubicSeed say it did on 2026-11-30 and earlier).
