# Phase P report (Claude Opus synthesizer)

## 0. Provenance
- **Record read:** clone `bef26a0d6` ("record rows 2327 and 2329; revise row 2328 labels"). LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
- **Rows read:** 2325-2329 in full, with the lead note on row 2328. Rules 12 and 13. Row text of 2194, 2197, 2309 and 2320-2324. The first lines of rows 2083, 2086, 2092 and 2110 (Carbon's earlier runs).
- **Notes read in full:** `cmteo-check-sources.md` (2325), `cmteo-collar-check.md` (2326), `cmteo-collar-wilson.md` (2327), `cmteo-complete-cuts.md` (2328), `cmteo-check-complete-cuts.md` (2329). The head of `library/prior/arxiv-scan-2026-12-07-luna.md` (nothing relevant to the band).
- **Committee files:** O-opus `report.md`, `index.md` and its four briefs. codex-O `report.md`, `index.md` and its four briefs. Carbon B (headings) and C §4. The process appendix, `committee.log`, `waveO.txt`, and the logistics and owner lines of `dispatch-queue.md`. I did not read codex-P, which runs at the same time.
- **Authors and checks this wave:**
  - 2325: Codex gpt-6.2-astra xhigh. A cross-provider check of my Phase N claim. Its new census and its proposal (C) have no check by another provider. 2328 re-derived its implication (C) ⇒ θ(2k) ≤ 1/4096, and 2329 accepted that step.
  - 2326: Claude Opus 5.5. A cross-provider check of the codex-O synthesizer's hand derivation, done by its own calculation.
  - 2327: Codex gpt-6.2-astra max. No other model checked it.
  - 2328: Claude Opus 5.5, from my brief. Checked by 2329.
  - 2329: Codex gpt-6.2-astra xhigh. A targeted check of 2328.
- **Lean:** the lead replayed every file (Lean 4.36.0, no sorry, no native_decide). All kernel statements are finite arithmetic. Every analytic step in the five notes is a hand proof.
- **This synthesis is one reader.** I re-derived no proof in full. My own readings are marked ARGUED or GUESSED. Other claims keep their author's or checker's label.

## 1. Result in short
- **No endpoint moved.** Strong: 0.816009490 (bare Wilson). Weak: existential, y_F > 2^2800. No lemma inside the band at physical size.
- **2325 refutes my three-source claim (C1 FAILS).** Rows 667 and 1843, 2D exact convolution and Ding-Huang-Yang connectivity are upper-bound sources outside my list. None reaches order-one coupling at a fixed physical size in 4D. C2 and C3 hold only in narrower forms (checked). OD6 has lost its stated basis. I withdraw OD6 (§8).
- **The collar line (codex-O) passes its Gaussian test and stops on Wilson tori.**
  - 2326 proves the collar budget Φ ≤ U for a massive Gaussian. U < 1/100 for every mr ≥ 110 (proved). The exact threshold is mr ≈ 25.5 (GUIDE).
  - 2327 proves the Wilson corner and collar identities. It pays the part visible on a bare boundary graph and the fast part of a trial. It stops at the joint boundary covariance (17).
- **The complete-cut line (mine) is narrowed, not closed.**
  - 2329 checked that unrestricted (C) is stronger than a gap in a gapped comparator, at mr = 30.
  - Wilson (C) is undecided at every radius.
  - Theorem V (a consumer for the restricted variant V_G), identity (I) and Lemma F hold (checked).
  - V_G stops at H1 with its present inputs only.
- **A consensus finding (ARGUED).** Four formulations by two providers stop at the same kind of estimate: rows 2322 and 2324 (Phase N), 2327 and 2328 (this wave). I call it the boundary-influence estimate (§6). Each run paid the fast, conditional or bare-visible part. Each stopped at a covariance at positive physical separation.
- **The two rule conditions left to this phase:**
  - codex-O rule 2 (a next collar run): my reading is NOT met (§4, D1).
  - The O-opus L7 rule (one Anthropic run on H1): met in the letter of 2329. I merge it with the 13 (g) repair of the complete-cut line into one run on the boundary-influence estimate (probe 2).
- **Carbon is eligible for the crux.** It has never run any version of the physical-size seed crux. It gets this phase's crux text (probe 1).

## 2. What the results settle

### 2.1 Row 2325: sources of upper bounds (Codex; a check of my claim)
- **C1 FAILS (checked).** In the record:
  - row 667: positive-kernel minorization of the full trace at every box and bare coupling. It degenerates like exp(12 β N^3).
  - row 1843: Dobrushin comparison of heat-bath laws, an all-sector fold for β ≤ 88/201.
- Outside the record (CITED, unchecked by a second provider):
  - 2D pure Wilson: exact convolution gives the full-trace bound (B) at every coupling.
  - Ding-Huang-Yang loop-soup connectivity, for 2D O(N).
  - Göpfert-Mack (dual S1 plus monotonicity), finite-group Peierls (needs a strict cost gap Δ_G > 0, which SU(2) lacks) and Shen-Zhu-Zhu (needs β_W < 1/12).
- **C2 HOLDS WITH NARROWER SCOPE (checked).** It covers unmarked same-transfer folds, their telescoping and projections that keep the vacuum. It does not cover reflected insertions, disseminated events, twists or independently priced endpoints. FILS chessboard and Tomboulis-Yaffe give upper bounds with other numerators.
- **C3 HOLDS WITH NARROWER SCOPE (checked).** It excludes only the all-pin Hessian bound by ordinary scalar curl energy, and row 1016's homogeneous free-pin average.
- **Steering (2325's own words, ARGUED there):** "Neither a census of successful proofs nor the failed curl inequality proves that crossing the band requires a new mathematical source."
- **New (PROVED there, unchecked):**
  - The fold identity (A): log z ≤ L_j ≤ 2 log z, so θ ≤ 1/4096 on all four shapes gives Φ_2 ≤ 1/100. 2328 and 2329 re-derived and used it.
  - The proposal (C) and its falsifier table.

### 2.2 Row 2326: collar budget, massive Gaussian (Opus; a check of the codex-O synthesizer)
- **PROVED:**
  - corner logs 2F_j, F_{j+1}, F_{j+1}, 2F_j;
  - zero conditional covariance across the two collars, so Φ ≤ U;
  - the envelope with factor 2√2 in place of 4;
  - U(D) < 1/100 for mr ≥ 110 and D ≥ max(75, mr). The pass at mr = 768 is valid.
- **PROVED lower bound:** U ≥ Φ ≥ 15 log coth(mr/2). So U > 1/100 for mr ≤ 7.9.
- **Two-state control:** U ≥ fold, and U/fold → 1 as x → 1. The budget cannot hide a slow state.
- **GUIDE:**
  - exact U crosses 1/100 near mr ≈ 25.5, and the signed Φ near 9.6;
  - U/Φ grows like e^{mr/2}. The collar uses only half of each arc.
- **Consequence:** the codex-O synthesizer's hand derivation is checked, with corrected constants. codex-O rule 1 passed, and 2327 ran.

### 2.3 Row 2327: Wilson collar (Codex; unchecked)
- **PROVED (author):**
  - the Wilson four-corner identity (2);
  - the collar factorization Cov(J_0, J_1) = ⟨m_0, m_1⟩ (3);
  - the local-update residual identities (4);
  - the one-link conditional mean (5);
  - the bare-graph price (11): the projection of the cut means onto all bare segment transports and winding loops on the four boundary slices costs o(D^{-m}) for every m;
  - the fast-band filter and the combined signed bound (14), with error below 1/10000 eventually at r = 8;
  - the exact boundary density (16);
  - Maxwell, two-state, torus-factor and coexistence controls.
- **Negative facts (PROVED there):**
  - The direct boundary-influence bound fails on the running tail. Its per-step log-ratio diameter is 2βM_j, and Δ/(2βM_j) → 1.
  - A neutral exterior energy has strictly nonzero overlap at the straight corner. So the residual is not zero. This gives no cutoff-uniform lower bound.
- **Open:** a uniform upper bound on the weighted integral of the joint boundary covariance (17), or its slow part in (14).
- **My reading (ARGUED).**
  - The graph price (11) comes from the noise of bare transports along segments of (log D)^3 lattice steps. The note says so: it "uses the local noise of bare Wilson transports and does not give a rate for propagation". This is 2309's "bare coarse-grid holonomies see o(D^{-N})" on a new geometry.
  - The fast filter prices a resampling spectrum, as in 2324.
  - All of the collective response is in (17).

### 2.4 Row 2328: complete cuts (Opus) and row 2329: its check (Codex)
- **Holds (2329: L1, L2, L5, L6, L8):**
  - Lemma G (the exact Gaussian cross ratio) and its (r/a)^2 growth at mr = 12;
  - identity (I): log CR is an integrated pinned bridge covariance between the first and last layers;
  - Theorem V: (H1)-(H4) ⇒ θ(2k) ≤ 1/4096, every eigenvalue counted;
  - Lemma F, completed by 2329 for joint flux sectors: (C) ⇒ Tr(T^k P_e) ≤ ρ_* Tr(T^k P_0), with ρ_* ≈ 1/258.
- **Narrowed (L3).** The same-theory separation holds at mr = 30, uniformly in L ≥ 12, on all four shapes. At mr = 12 the all-shape trace claim of 2328 is false (fully doubled shape, L = 12; kernel-checked lower sum 297595619/10^12 > 1/4096).
- **Corrected (L4).** K1 covers only the generic assertion that every gapped field satisfies (C). K3 covers deriving unrestricted (C) from a gap or a small trace alone. Wilson (C) is undecided at every named radius. A literal transplant of opposite-sign Cartan pins is gauge-equivalent in the SU(2) quotient (CR = 1).
- **Narrowed (L7).** R6 stops only the present variant V_G with its present inputs. "Only the integrated pinned response is restated." No class-wide K3. H1 is not equivalent to the trace. A two-state example shows H4 carries information that H1 misses. ARGUED tool: a connected-cluster expansion of the pinned slab's log K, in which one-face terms cancel.
- **The lead's revised labels** follow 2329.

### 2.5 What the wave does not settle
- No result bears on the neutral seed N(r), the weak carry or the effective-action KP line.
- The Lemma F flux table (r√σ ≈ 3.0-3.4) stays GUESSED. 2329: "no table entry establishes a violation or a pass of Wilson (C)".

## 3. Consensus now
I compare my Phase O report, codex-O's report and index, Carbon B and C, and this wave's rows. I have not seen codex-P.

- **P-C1. The Phase O consensus stands** (O-C1 to O-C7). Nothing in rows 2325-2329 contradicts it.
- **P-C2. No new source of upper bounds that reaches the band is known.** Rows 2325 (census) and 2329 (check) agree, and so do codex-O ("a judgment about the search record, open to a new construction") and my corrected reading. The disagreement about OD6 is gone, because I withdraw OD6.
- **P-C3. Uniform-over-all-pins forms are too strong.** A gapped free field violates unrestricted (C) while it meets the trace target (2329, checked). The L² collar form passes the same gapped comparator with a proved margin (2326). Any target of this family must be L² or restricted to a good set with its tail paid.
- **P-C4. Four formulations stop at the same kind of estimate (ARGUED, my reading of their first unproved steps).**

  | Row (provider) | Its first unproved step, in its words | Separation |
  |---|---|---|
  | 2322 (OpenAI) | "a bound independent of J on the signed odd retained-link covariance sum" (full-law covariance of two conditional means) | physical R |
  | 2324 (OpenAI) | "a uniform upper bound on the signed slow covariance (15)" | the two cuts, ℓ/2 |
  | 2327 (OpenAI) | "the remaining joint boundary covariance (17)" | collar r/8; cuts r/2 |
  | 2328 (Anthropic) | H1: "a uniform pinned-slab covariance between the boundary layers" | r/2 |

  Each run proved its fast, conditional, bare-visible or kinematic part. Each stopped at a covariance at positive physical separation of two local responses, uniformly in the cutoff. codex-O's report says the same of 2322 and 2324 ("the variables left after integration can still carry the entire long-distance signal").
- **P-C5. A reduction with an unproved input is not progress (13 (d)).** Φ ≤ U and Theorem V are proved consumers. Their inputs are open. Neither is shown strictly weaker than E(r). Both sides agree to record them as tools.
- **P-C6. Carbon gets the crux before any repeat on current models.** Both Phase O indexes say this.

## 4. Disagreement that remains

- **D1. codex-O rule 2 for row 2327 (the lead left this condition to this phase).** The rule: "A partial estimate merits a next run only if it quantitatively reduces the outstanding collective response on the physical cutoffs and names the remaining budget. If only conditional noise is bounded or the whole required variance is assumed, stop this trial."
  - My reading (ARGUED): **not met.** 2327 names the remaining budget (1/100 - ε_D). But it does not reduce the collective response:
    - (11) prices the projection onto bare transports over segments of (log D)^3 lattice steps. That is bare-link noise, which the note itself says gives no propagation rate.
    - (14) prices a resampling band, not a physical one.
    - The direct bound fails (Δ/(2βM_j) → 1).
    - The whole physical response is in (17).
  - The opposite reading has one argument: (11) is a new signed, uniform price on the ordinary unpinned torus, and it includes winding loops. I accept that it is new. It still prices only what bare observations see.
  - Effect: I do not brief a further collar-only run. The collar form survives as the named inequality of probe 2. So the route keeps a run either way. If codex-P reads rule 2 as met, the lead should merge, not double: one run.
- **D2. The neutral-seed brief (codex-K).** Narrowed. I still expect it to stop at the neutral trace at physical size, at a shorter period. Since I withdraw OD6, I no longer oppose one run if the owner adopts N(r). I rank it below probes 1 and 2.
- **D3. Which crux text.** Two Phase O texts exist (O-opus, codex-O). Neither has rows 2326-2329. My `brief-crux.txt` here adds them, the checked scope of (C) and the census of 2325. It replaces both Phase O texts. If codex-P writes its own, the lead picks one text per model. I accept codex-P's text for Carbon if its "must avoid" list carries 2329's checked scope. Never run both texts on one model.
- **D4. Merging the L7 run with the (C) repair, and the choice of its inequality.** This is my proposal; codex-P may differ. The L7 rule named H1. I name the collar residual budget instead, as the single inequality of probe 2. Reasons:
  - It alone gives E(r) through proved identities: (2)-(4) of 2327 for Wilson, unchecked; the same structure in the Gaussian, checked by 2326. H1 needs H2-H4 as well.
  - It passes a gapped comparator with a proved margin (2326). H1 on a good set does so only by argument (2328 §5, ARGUED).
  - The tool that 2329 argued (a connected-cluster expansion in which terms that do not span the slab cancel) applies to both forms.
  - The brief accepts a proof of V_G's H1-H4 as an equal success.

## 5. Line accounting
The kill kinds are my proposals. The lead labels them.

| Line | Rows | State after this wave | Proposed label / next |
|---|---|---|---|
| Upper-bound sources (census) | 2325 | C1 fails; C2, C3 narrowed and checked | Done. The narrowed C2, C3 go under "must avoid" |
| Complete cuts | 2325 (proposal), 2328, 2329 (check) | Generic gapped assertion: K1 (checked). Unrestricted (C) from a gap alone: K3 (checked). Wilson (C) undecided. V_G stops at H1 with present inputs | 13 (g) repair eligible. With the L7 rule: probe 2. No separate (C) repair |
| Collar | 2326 (Gaussian; checks codex-O's derivation), 2327 | Gaussian budget proved. Wilson stops at (17) | codex-O rule 2 not met (D1). Continues only through probe 2. I count probe 2 as this line's second round and as its repair (a different model from 2327's author, a changed style) |
| October pressure anchor | 2313, 2320, 2323, 2324 | Unchanged | Ended 13 (c). Repair eligible. Recommend none (OD7) |
| Local stress | 2216, 2322 | Unchanged | Ended 13 (c). Repair eligible. Recommend none (OD7) |
| Direct one-box entrance (crux) | 2243, 2259, 2261, 2262, 2282, 2283, 2298 | Closed on the current models (13 (g)) | Carbon runs the crux (probe 1) |
| Others in O-opus §5 | — | Unchanged | Unchanged |

## 6. The shape of the problem, as this wave leaves it
- **Unchanged core.** One inequality on unnormalized Wilson partition functions at a fixed physical side, uniformly in the cutoff: E(r), or N(r) for Wilson SU(2). The coupling there is of order one.
- **The common open estimate (ARGUED).** Call it boundary influence at physical distance, BI(ℓ). For slabs of fixed physical thickness ℓ on the running coupling, the response of a slab's conditional means (or of its log kernel) to the data on its two boundary slices is small, uniformly in the cutoff, in a norm that a proved consumer accepts:
  - L² in the joint two-replica law, ℓ = r/8 (collar; consumer Φ ≤ U, 2326/2327);
  - uniform over a good set G with the tail of G paid, ℓ = r/2 (V_G; consumer Theorem V, 2328/2329).
- **Comparators.**
  - Massive Gaussian: passes the L² form (proved for mr ≥ 110; GUIDE ≈ 25.5). Fails the all-pin form.
  - Maxwell, weak 4D U(1), weak 5D SU(2), the two-state label: fail every form (2326, 2327, 2328 controls).
  - So BI(ℓ) is not stronger than a gap, and it sees what a gap must see.
- **Why it is still the crux (GUESSED; my expectation, not a check).** BI(ℓ) at physical ℓ is a finite-size mixing condition of Dobrushin-Shlosman type. The upper-bound sources that 2325 lists reach such a condition only:
  - by exact solvability (2D convolution);
  - by a positive representation with a percolation or monotonicity argument (DHY, Göpfert-Mack monotonicity);
  - by a convergent expansion at the scale where the condition is posed.

  For 4D SU(2), the record has no instance of the first two. The third at scale r needs an effective action at the crossover in a convergent class. That is the owner's effective-action KP target (row 2194). Row 2197 (checked) shows that the class needs a per-cell decay of about 278 at β_0 = 7/10. Its checker assesses (not proved) that entry contains the whole crossover. My last census claim (C1) failed under check. This one is weaker evidence, and it does not steer: probe 2 runs regardless.
- **Where the owner's strong-side target meets the committee's line (ARGUED).** The tool that 2329 argued for H1 is a convergent cluster expansion of a pinned slab at physical thickness. On the running coupling, such an expansion must converge at the crossover scale, which is the entry problem of row 2194. So probe 2 also tests the effective-action route on the smallest object that would pay the seed.

## 7. Next probes
`index.md` gives the order, the provider and the output path.

1. **crux (Carbon, now).** `brief-crux.txt`. It merges O-opus and codex-O Phase O texts and adds rows 2325-2329:
   - the census of 2325;
   - the collar identities and the Gaussian budget;
   - the checked scope of (C) under "must avoid";
   - Theorem V, identity (I) and Lemma F as available consumers;
   - P-C4 as a result, not a limit on method.
   - *Eligibility:* Carbon has not run any physical-size seed crux. Rows 2243-2298 ran on Codex and Claude Fable. Carbon's earlier rows (2083, 2086, 2092, 2110, 2121) targeted other inequalities at fixed bare coupling. Owner rule 13: "New top models get the crux promptly."
   - *Worth-doing:* it is the only run that tests a new mechanism on the crux. A proof moves the seed; a K3 with a precise step informs the next new model.
2. **boundary-influence (Anthropic, a model other than row 2328's author; now, in parallel with 1).** `brief-boundary-influence.txt`. One named inequality: the collar residual budget on the October family at a fixed r of the run's choice. Falsifier first: Maxwell, weak U(1) and weak 5D must fail; the massive Gaussian must pass; the two-state label and the torus constant must be charged. If the method is an expansion, it must state its convergence condition at the named scale and compare it with rows 2194 and 2197.
   - *Rules served:* the O-opus L7 rule (met in the letter of 2329); the 13 (g) repair of the complete-cut line; the second round and repair of the collar line (D1).
   - *Why Anthropic and not Opus 5.5:* L7 asks for a provider other than the checker (Codex). 13 (g) asks for a model other than the author (2328: Claude Opus 5.5; 2327: Codex).
   - *Worth-doing:* it closes three eligible line ends with one run, or it gives the first cutoff-uniform estimate at positive physical distance. It is also the committee's first probe on the owner's effective-action target.

**Decision rules.**
- **1 or 2 returns a proof of E(r), N(r), the named inequality or V_G's H1-H4:** a targeted check by OpenAI at once (rule 12 (d): agy and Claude notes are checked on Codex). The check names the load-bearing steps, including any identity of 2327 used. Nothing builds on it before the check passes.
- **1 or 2 returns a cutoff-uniform lemma at positive physical distance** that pays part of (17) or of the collective term. The lemma must not be bare-visible, conditional only or fast band only, and the remaining budget must be explicit. Then: OpenAI check. Then the next synthesis briefs its iteration, keeping the falsifiers.
- **2 ends with the collar response, H1 or the bridge covariance restated, with no Wilson-specific estimate at positive physical distance proved:**
  - the complete-cut line closes (a failed repair, 13 (g));
  - the collar line closes (its second round and its repair);
  - no further run on this object on the current models.
- **2's method passes Maxwell, weak U(1), weak 5D or a coexistence twin:** K3 for that style. The same closures apply.
- **2's method is an expansion whose convergence needs the 2194/2197 entry condition at the named scale:** K3 for that style; the same closures apply. Record the exact smallness it needs. That number belongs to OD5.
- **2 finds a counterexample to Wilson (C) or to the named inequality on the running trajectory:** rule 12 (g). An OpenAI targeted check of its scope starts when it is recorded. Until the check passes, it does not steer.
- **1 returns no such result:** keep the text for the next new top model. Do not re-run it on Carbon.

**Not briefed:**
- A collar-only continuation of 2327 (D1). It is folded into probe 2.
- A separate (C) repair. It is folded into probe 2.
- Repairs of the October anchor and local-stress lines (OD7: recommend none). Their open steps are the same object in a less convenient measure (ARGUED). This ranks them; it does not close them.
- codex-K `brief-neutral-seed.txt` (owner; D2).
- A check of 2327 now. Rule 12 (b) lets the chain run ahead. If probe 2 builds a result on 2327, the check of that result covers it.
- Checks of 2325's outside-record census. Nothing builds on it next; the crux text lists it as unchecked.
- More literature inventories. Bare-beta increments (owner-set).

## 8. Owner decisions (not probes)
- **OD1. N(r) as the target statement.** Unchanged. Recommend "E(r) or N(r) on one family", with E(r) primary.
- **OD2. codex-K's neutral-seed brief.** Changed. If the owner adopts N(r), I no longer oppose one run. Rank it below probes 1 and 2.
- **OD3. Another crux round on the current models.** Recommend no. Carbon first.
- **OD4. Weak side in parallel.** Hold the carry at its checked polynomial step.
- **OD5. The effective-action KP target.** Unchanged. Probe 2 is where it meets the committee's line (§6). Record any convergence condition that probe 2 states.
- **OD6. Pause of proof probes on the current models.** **Withdrawn.** Its basis (C1) failed under check (2325). The owner asked to probe all directions. The kill rules in each brief carry the remaining caution.
- **OD7. Eligible repairs.**
  - (C): served by probe 2. No separate repair.
  - October anchor and local stress: recommend not to run them.

## 9. Charter answers (updated)
- **Shape.** SU(2) existence on the OS domain is in hand from the releases, modulo their audits. A seed at one physical size gives the gap through checked consumers. The record now has four sufficient forms of the seed: E(r), N(r), Φ ≤ U and V_G. Each needs the same input: boundary influence at physical distance (§6).
- **Essential difficulty.** At physical size the effective coupling is of order one. No upper-bound source in the record or in 2325's census gives decay of boundary influence there. Kinematic, conditional, bare-visible and fast parts are paid, and the long-distance part remains in every form.
- **Routes.** One route with two entries:
  - the unrestricted crux on each new top model;
  - the boundary-influence estimate in the L² collar form. That form is benchmarked on a gapped field, and it needs a Wilson-specific premise.

  The owner's effective-action KP target is the strong-side form of the second entry.
- **First steps.** Run probes 1 and 2. Record the closures of §5. Settle OD1, OD2, OD7.
- **Early signs that a route is wrong:**
  - it passes Maxwell, weak 4D U(1), weak 5D SU(2), a coexistence twin, the spectator, the two-state label or a torus constant;
  - it uses a bound uniform over all pins (a gapped free field fails it);
  - it pays only the bare-visible, conditional or fast-band part;
  - it uses a per-step pointwise contraction at fine mesh (its ratio tends to one);
  - its expansion needs the 2197 entry condition;
  - it bounds a normalized quantity, or only nonzero momentum;
  - it works only below β ≈ 0.8, only at the fine end, or on boxes of vanishing physical size;
  - its upper bound is an unmarked fold, chessboard or Schwarz bound in the checked scope of C2;
  - its open step is a covariance at physical separation, restated.
- **What not to spend effort on:** ended and parked lines (§5 and O-opus §5); collar-only or pinned-first-push refinements; restatements at physical size; bare-beta increments; readings and inventories.

## 10. Corrections to my Phase O work
- **My brief-complete-cuts.txt defined the wrong K1.** Its kill rule said: "If (C) fails in a gapped comparison theory ... record K1 for (C) as stated." Rule 13 (g) defines K1 as a counterexample to the target. A gapped comparator only shows that (C) is stronger than a gap. My brief caused the scope inflation that 2329 corrected. My index update after row 2328 flagged that K3 fitted better, but the brief itself was wrong. In this phase's briefs the kill kinds follow 13 (g).
- **Row 2328 (written by Claude Opus from my brief) had four errors. 2329 found them.**
  - The all-shape trace claim at mr = 12 is false (fully doubled shape, L = 12).
  - "Any π-average of the cross-ratio defect is θ restated" is false as worded.
  - A rounded constant did not justify 0.749.
  - Lemma F needed an extra pairing for joint sectors.

  None changes the scalar counterexample at mr = 30.
- **My Phase O guess that (C) "probably fails on the running trajectory because of coherent large-amplitude pins" is not supported.** 2328 found the abelian mechanism blocked (ARGUED). 2329 showed that opposite-sign Cartan pins are gauge-equivalent (CR = 1).
- **OD6 rested on a claim that failed.** codex-O called my reading "a judgment about the search record, open to a new construction". That was right.

## 11. Not checked in this synthesis
- I re-derived no proof in full. I read the five notes in full.
- P-C4, §6 and D1 are my readings (ARGUED). The expectation in §6 is GUESSED.
- My counting of probe 2 as the collar line's second round and repair is a proposal; the lead labels.
- I did not read codex-P.
