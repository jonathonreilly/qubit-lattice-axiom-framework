# Phase J report (Claude Opus synthesizer)

## 0. Provenance
- **Record read:** clone `4b0a97b8b` (2026-12-06 12:03 -0500). LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`. The probes read the record at `d6286d100`.
- **Rows read:** FINISH rows 2260-2279 in full, the check notes added to rows 2244, 2245, 2247, 2252 and 2256, FINISH rules 12 and 13, rows 2194, 2195, 2197 and 1007-1010 (RESULT lines only), and `dispatch-queue.md`.
- **Notes read:**
  - In full: rows 2261, 2262 and 2260.
  - In large part: rows 2271 (§§1, 7-11), 2272 (the identity, localization and mesh sections), 2268 (GUIDE, "repeated scale changes", tests, gate) and 2279 (§§1, 9-11).
  - Heads and RESULT only: rows 2263-2267, 2269, 2270 and 2273-2278.
- **Committee files:** my Phase I report and index, codex-I `report.md` and `index.md`, and Carbon's C §4. I did not read codex-J, which runs at the same time.
- **Authors this wave:**
  - Codex gpt-6.2-astra max wrote 2261, 2264, 2266, 2268, 2270, 2272, 2273, 2275 and 2277.
  - Claude Opus 5.5 wrote 2260, 2263, 2265, 2269, 2271, 2274, 2276, 2278 and 2279.
  - Claude Fable 5.2 wrote 2262. Codex gpt-6-luna wrote 2267.
- **Cross-provider checks this wave:** 2260 and 2274 (of 2245), 2263 (of 2252), 2265 (of 2247), 2266 and 2273 (of 2244 and 2256). The lead notes that 2274 saw 2260's summary, so it is not independent of 2260.
- **This synthesis is one reader.** I re-derived Lemma E of row 2262 (§2.2 below) and no other proof. Each claim keeps its author's label unless I say otherwise.

## 1. Result in short
- **No endpoint moved.** Strong endpoint: 0.816009490. Weak floor: existential, above 2^2800.
- **The consumer holds, with a correction.** Two Opus checks find row 2245's theorem sound. Its hypothesis is the October-family seed at the October couplings beta_{N,P}, one entrance per period. The Sussman-Alpoge entrance A_r does not feed it. A_r feeds the SA chain (row 2214, R-E). My Phase I report and briefs had this wrong.
- **My Phase I "neutral half" was the wrong target.** (9) with a free h and r' does not carry the gap. The entrance needs neutral purity near 1 at the same side (row 2262 Lemma E and §5; row 2263 item 8). Partial crossing results for (9) are now proved (row 2261), but the twins also pass them.
- **Every route ends at one object.** Local and conditional responses are now paid at the calibrated couplings, faster than any power of D (rows 2261 (1) and 2272 (9); unchecked). What remains on every route is a signed, zero-momentum covariance of conditional means under the true exterior law, at physical size.
- **The charged half may be off the critical path (row 2279, unchecked).** Neutral premises on the target tori give one gapped, nontrivial October phase, with no electric-flux assumption. Whether a neutral seed on one box gives those premises is open.
- **Line endings:** form L and the stiffness window step end. The slab-to-torus flux bridge reaches its rule-13 (c) limit and is parked. The weak-reach line stops at a range polynomial in beta.

## 2. What the results settle

### 2.1 Consumer: rows 2245, 2260, 2274
- **CHECKED (Opus, 2260; again 2274, not independent of 2260):** row 2245's conditional theorem holds as written. The constants are Lean-checked (R2260, R2274; no axioms).
- **Correction (2260):** the hypothesis is P1, the per-period October seed. For cofinally many periods P of the refined order, at arbitrarily fine N, some D in [3, r d_N] has Phi_2(D) <= 1/100 at beta_{N,P}. No cited declaration links P1 to A_r.
- **Two consumers, two families.**
  - The October seed feeds the October selected theory (2245).
  - A_r feeds the SA scalar sector through Offset (2214 R-E).
  - Neither seed implies the other without a calibration bridge. A proof that holds for every coupling family with the correct asymptotic freedom would feed both.
- **Scope (2274):** the gap holds for the selected registered fields. The following are not supplied: contact terms, overlapping-support limits, arity-uniform full-Schwartz growth, and extended O(4) for mixed fields.
- **Shortcuts that fail (2274), each with a counterexample:** dropping multiplicities, a neutral trace, a single diagonal, and chosen contact extensions.

### 2.2 The entrance as a thermal ledger: row 2262 (Fable)
- **Lemma E (PROVED; I re-derived it, same provider).** When Phi_2 <= 1/100: (9801/5000) W <= Phi_2 <= 2W, where W = 8 theta_0 + 4 theta_1 + 2 theta_2 + theta_3. The proof uses only positivity of the transfer weights.
- **Necessary conditions at D, given cited rows:**
  - theta_0 <= 1/1568 on the cube;
  - the summed temporal-twist deficit is at most 1/196;
  - the vacuum (Casimir) ledger V is at most 21/2000;
  - the neutral crossing constant is at least 1567/1568.
- **GUIDE:** free photons keep V near 25.1 and theta_0 near 0.0266 at every size. So a Coulomb theory fails at two named ledgers.
- **Finding (ARGUED):** (9) with free h and r' is blind to scale. The Gaussian abelian model passes it, and small SU(2) boxes are expected to pass it. With row 2263 item 8 (checked: (9) is not sufficient), this ends (9) as a target.
- **(Sigma), "Phi_2 as a running coupling":** its step (Sigma-2) is the entrance restated (rule 13 (d)).

### 2.3 Neutral events: row 2261 (Codex; same brief as 2262, run in parallel)
- **PROVED, at the calibrated couplings on all four boxes:**
  - the odd six-link sum G has conditional variance at least c/(1+beta)^2;
  - all interval events of width at most delta_*/(1+beta) pass (9) with h = 1/2;
  - balanced alternating events have crossing ratio tending to 1.
- **PROVED controls:**
  - compact U(1) pins defeat the quaternion pair bound;
  - both coexistence twins pass the same narrow-event crossings (T4), yet they fail the entrance.
  - So event-crossing tests are not selective.
- **Open:** (7), a signed equal-time, zero-momentum susceptibility of the local curvature H_a. Its analogue holds for massless Gaussian Maxwell (PROVED there), so (7) alone is not selective either.
- **Reusable tool:** the column bound (1), epsilon_C = 4 beta |C| (tanh beta)^(t-1). At t = D it decays faster than any power of D, because 2 g_1 < 1.

### 2.4 Direct pressure in replica form: row 2272 (Codex)
- **PROVED:**
  - the two-cut covariance identity for 2A_i;
  - the cubic allowance fails when beta >= 10^3 D^3;
  - on both families at r = 4, the diagonal conditional responses and the localization error E_l are smaller than every inverse power of D.
- **Open:** a signed bound on (10), the whole-cut covariance of localized conditional means. The allowance is 1/750 - E_l. (10) is the entrance in replica coordinates.
- **The claim at beta = 0.816009492:** this is a bare-beta increment of 2e-9, taken from slack in the certificate. It is unchecked and not counted. I recommend no check, because of the owner's retarget (row 2194).

### 2.5 Neutral slice and the UV/IR split: row 2271 (Opus, on a codex-I brief)
- **PROVED:**
  - The purity test is exact both ways: 1 - t <= V <= 1 - t^2.
  - For any finite observation B: sqrt(V_pi) <= sqrt(V) <= sqrt(V_pi) + 2 sqrt2 sqrt(W(B)). Here W(B) is the within-cell term, and V_pi is the Hellinger term of the joint bin matrix.
  - An observation invariant under a symmetry keeps all non-invariant neutral weight in W.
- **PROVED, in the Gaussian model:**
  - In free lattice Maxwell, observing |n|_inf <= 11 gives W < 1/(32*7689) at every cutoff. So the massless failure sits entirely in V_pi.
  - Row 2247's (14) grows like 1/a even in a massive free field with uniformly small V.
- **What this means for (14):** (14) is false in Gaussian form at fixed physical mass and side. Row 2265 reaches the same conclusion by an argued zero-mode heuristic, a different derivation. Both are by Opus.
- **(8.1), a second-order within-cell inequality, replaces (14).** It is open.
- **ARGUED:** the coexistence twin puts all of its failure into V_pi. So the twins and Coulomb fail in the coarse matrix and pass the fine term.

### 2.6 Block test: row 2265 (Opus check of 2247)
- The propagation theorem HOLDS. Items 1 and 5-9 also hold.
- (14) is open and probably false at fixed r (see 2.5).
- Spatial doubling of the test is open at (H_C).

### 2.7 Crossing equivalence: row 2263 (Opus check of 2252)
- All nine items hold.
- (9) <=> neutral box gap holds both ways, but only qualitatively: the constants change on the round trip.
- (9) is necessary only on the entrance's own indices, and it is not sufficient.

### 2.8 Charged half: rows 2264 and 2277 (Codex), row 2279 (Opus)
- **2264, PROVED:**
  - (G-SU2) fails pointwise on the 4^4 torus for the straight transverse adjoint line, at every beta >= (100*4^4)^(32*100*4^4).
  - Strict (FU-B) holds there.
  - An all-beta quadratic fixed-period deficit bound holds.
  - Open: the integrated sign (11) at intermediate coupling.
- **2277, PROVED:**
  - a strict averaged SU(2) comparison in a size-dependent large-beta window and at small beta;
  - pointwise dominance fails on pins of positive probability;
  - the Abelian repair holds for all beta;
  - the charged budget holds for beta <= 1/6400.
  - Open: the signed physical mass (13) at beta = 1.
- **2279, PROVED on paper, unchecked:**
  - Assumptions: the neutral target-torus premises N1-N3 (simple neutral top, neutral gap e^{-ma}, neutral excited weight -> 0 with the mesh limit first). No flux assumption.
  - Then Z_0 >= Z/8, and the Gram and cyclic forms are dominated.
  - A common neutral subsequence exists, and the gap passes to the limit.
  - The limit is one October phase x*, an atom of weight at least 1/8.
  - By the state-uniform OPE, x* has a normalized nonzero excitation.
  - This gives the October actor L.actors x*, not necessarily the selected theory.
  - First unproved step: N1-N3 at the actual couplings on the target tori. A neutral defect on a single cube does not give them.

### 2.9 Weak reach: rows 2268, 2275 (Codex)
- **2268, PROVED:**
  - the two-sided comparison, with error tending to 0 when r^4 n^3 log(2+beta) = o(beta^(1/3));
  - the global-chart premise fails.
- **2268, PROVED conditionally:** if a two-loop flow with c > 0 holds, an additive O(1) tolerance fails over an exponential range. The drift is (c/2g_1) log beta.
  - So my Phase I scale-reach target (B = 100, additive) had the wrong form.
  - Any iteration must track the running coupling, not a fixed additive error.
- **2275, PROVED:** a two-sided 1/50 comparison at fixed heights, for n^3 <= c beta. Open: the signed zero-momentum variance difference (17).
- **Net:** the reach is still polynomial in beta. Physical size is exp(beta/g_1) lattice units.

### 2.10 Stiffness window step: rows 2269, 2278 (Opus)
- **2269:**
  - PROVED: the two-seam identity, and (W_m) => (S) on windows [eps_0, h_1].
  - No lemma at any beta in [1, 11/10], and no counterexample.
  - GUIDE: the height-2 slab orders between beta = 1.6 and 1.8.
- **2278:**
  - PROVED: the pinned bound (V) for beta < 0.2286, hence (M) there. Pins are unnecessary.
  - PROVED: odd-only two-wall data give the opposite step sign.
  - It failed at beta = 1, with 80 units unpaid.
- **Under rule 13 (c) the line ends.** 2253 and 2269 are two rounds without a lemma at a named coupling in the band. 2278 is a third round, in a changed style, with the same outcome.

### 2.11 Form L: rows 2266, 2273, 2270, 2276
- **The K3 on product references is now checked cross-provider.** 2266 checks it in the Gaussian comparison. 2273 extends it to homogeneous Wilson at the finest shell, for all large cutoffs.
- **The repair (2270, Codex) failed.**
  - The axial-gauge Gaussian lift fails for every product reference. The lead records this as K1 for its class.
  - The test is not selective: U(1), 5D and strong SU(2) fail at the same leaf.
  - Lean: one GUIDE theorem fails its replay with sorryAx. The note says it is not a proof step.
- **The noise-register variables (2276, Opus) also fail.**
  - Noise registers sew the free covariance exactly.
  - The order-g vertex is extensive. A shift cancels it, and order g^2 is extensive again.
  - First unproved step: an exact non-perturbative transport per shell. That is the Balaban effective-action problem.
  - Row 2197 already shows that entry into the KP class needs a blocked action that is pure Wilson to about 1e-137.
- **Under rule 13 (g) the line closes:** a K3 was followed by a failed repair by another provider.

### 2.12 Reading: row 2267 (luna)
- No source gives (9), the signed covariance of row 2246, or (G-SU2).

### 2.13 Record errors found this wave
- **Rows 2245/FINISH and the I-opus briefs:** they say "A_r implies the October gap". Correct it to P1, the October seed (2260).
- **I-opus box-gap brief:** it says a proof of the neutral half leaves only the charged half. That is wrong (2262 §5; 2263 item 8).
- **I-opus scale-reach brief:** the additive B = 100 target cannot survive two-loop drift (2268).
- **2256:** the replacement-law symmetry and the rectangular-torus P1 fail. The corrected estimates still prove its ball bound (2266, 2273).
- **2257:** step 4 of the multiple-slice pinning has a gap (codex-I, "Three details"). The Abelian repair is proved in 2277.
- **2259 §6:** the soft-step inequality G'^2 <= 2CG is false as written. G' <= sqrt(2CG) holds and is enough (codex-I).
- **2270:** guide_gram_entries fails its Lean replay (sorryAx). It is GUIDE only.

## 3. Consensus now
I compare with codex-I's Phase I report, Carbon's C §4 and this wave's results. I have not seen codex-J.

- **C1. One crux, in thermal form.**
  - Every line ends at the full entrance at physical size on a calibrated family.
  - By Lemma E, the entrance is W <= 1/200: four full thermal ledgers (neutral, flux, vacuum, multiplicities) on one physical cube.
  - Restating it as pressure, crossing, seams or a running Phi_2 is not progress (2262, 2272, 2263; rule 13 (d)).
  - This settles my Phase I D1: (a) and (b) are one problem, and (c) is closed.
- **C2. The residual term.**
  - Local and conditional responses are cheap at the calibrated couplings, because 1D columns decorrelate when 2 g_1 < 1.
  - What remains on every route is a signed, zero-momentum covariance of conditional means under the true exterior law. Its forms:
    - (7) in 2261;
    - (10) in 2272;
    - (17) in 2275;
    - (8) in 2268;
    - (13) in 2277;
    - the height step in 2278;
    - V_pi in 2271.
- **C3. What does not select.**
  - The twins, Coulomb or massless Gaussian Maxwell pass local or static bounds, event-crossing tests and fine-scale terms (2261 T2 and T4; 2271 §§6 and 9).
  - A proof must act on the coarse, collective term.
- **C4. Log-affinity is necessary but not enough.**
  - Log-affinity separates the two twins (2252, checked in 2263).
  - Compact U(1) Wilson also has it, and it has a bulk first-order transition near beta = 1.01 (recalled).
  - SU(N >= 5) Wilson also has it, and it has a bulk first-order transition (recalled; the record lists this case).
  - So a selective mechanism must also use a non-Abelian property specific to SU(2), or to small N.
- **C5. Closed or exhausted:**
  - product and dressed references, and the axial Gaussian lift (form L);
  - pinned and class-supremum stiffness (Theorem K, checked);
  - the fixed-window stiffness step;
  - pointwise slice dominance;
  - additive-error weak iteration;
  - event-crossing tests;
  - (14);
  - bare-beta KP increments.
- **C6. The 2D port is blocked at a known point.**
  - In 2D O(N), the band is crossed by a pinned-cell stiffness iteration that is uniform over all pins and strengths (rows 1009, 1010).
  - The 4D analogue is the class-supremum stiffness route that Theorem K refutes.
  - Stiffness also sees only the charged sector.
- **C7. The field consumer is downstream and sound.** Row 2245 is checked. The OS gaps that remain (contacts, all-field growth) are October's own claims and are separate from the gap.

## 4. Disagreement that remains
- **D1. Is the charged half on the critical path?**
  - Codex-I keeps the flux comparison as the charged input.
  - Row 2279 says neutral premises on the target tori suffice for one gapped October phase.
  - My view: park the charged line until the check of 2279 and the neutral-propagation probe report. This can be decided now.
- **D2. Which coordinate for the crux?**
  - Codex-I ranks direct pressure (seams) first. I ranked the box gap. Fable now uses the thermal ledger.
  - Lemma E makes these equivalent up to a factor of 1.02.
  - My view: give the crux to both providers in ledger form, name the residual term, and let them choose coordinates.
- **D3. Weak side.**
  - The owner's retarget (row 2194) aims the weak side at an effective action that enters KP.
  - Row 2197 puts entry at a Wilson purity of 1e-137.
  - Row 2268 shows that additive iteration fails under two-loop drift.
  - My view: no weak-side proof row this wave. Any future weak row must state a running-coupling target, not an additive one.
- **D4. Is the finite full-torus seed too strong a target?**
  - The flux, multiplicity and Casimir ledgers are costs of the full-torus criterion, not of the gap itself.
  - Row 2279 removes the flux ledger, at the price of target-torus premises.
  - An infinite-volume clustering target would remove more. It would also give up the finite, Lean-shaped seed.
  - My view: the neutral-propagation probe tests the first step. A wider change of target is an owner decision (the charter allows the committee to argue for a different target).
- **D5. Field work timing (Carbon Track I).** It stays deferred. Row 2245 is checked, and the OS items that remain do not touch the gap.

## 5. Line accounting
The kill kinds are my proposals. The lead labels them.

| Line | Rows | State | Proposed label / next |
|---|---|---|---|
| Consumer (October) | 2245, 2260, 2274 | Holds. Hypothesis = October seed P1. | Done. Fix the wording in briefs. |
| Consumer (SA) | 2214 R-E | Unchanged. Fed by A_r. | Done. |
| Entrance (crux) | 2261, 2262, 2272, 2243 | No step. Residual = signed collective covariance. | crux-ledger, both providers |
| Neutral-only path | 2279 | Conditional, unchecked | check-oneneutralphase, neutral-propagation |
| Free-h neutral crossing (9) | 2252, 2261, 2263 | Not sufficient (checked). Blind to scale (argued). | Closed as a target (K3 style). |
| Block test (2247) | 2247, 2265, 2271 | Propagation holds. (14) false in Gaussian form. | (14): K1 in the Gaussian model, pending check-ledgers. (8.1) replaces it. |
| Weak reach | 2246, 2268, 2275 | Polynomial reach. Additive target fails under two-loop drift. | K4 (rule 13 (c)). No repair: the last failure is open, not K2/K3. |
| Stiffness window step | 2253, 2269, 2278 | No lemma at beta in [1, 1.1] | K4. Closed. |
| Charged flux bridge | 2257, 2264, 2277 | Pointwise (G-SU2) K1 at huge beta. Averaged form open at beta = 1. | K4. Parked pending D1. Reopen only if 2279 or neutral-propagation fails. |
| Form L | 2244, 2256, 2266, 2270, 2273, 2276 | K3 checked. Repair failed. | Closed (rule 13 (g)). |
| Signed caps, Ward, period response, GEN | 2249, 2251, 2250, 2259 | As in Phase I | Closed or parked. |

## 6. Next probes
The order and providers are in `index.md`. There are six briefs, and one of them runs twice.

1. **check-oneneutralphase (OpenAI).** Row 2279 decides D1, and we would act on it. Rule 12 (g) requires a check before a result steers.
2. **neutral-propagation (Anthropic).** This is the open link of the neutral-only path: does a neutral seed at one physical side give N1-N3 on the target tori?
   - A proof makes the needed seed strictly weaker than the full seed. That counts as progress under rule 13 (d).
   - A counterexample puts the charged half back on the critical path.
3. **crux-ledger, twice (OpenAI and Anthropic, in parallel, not reading each other).** This is the entrance with a corrected target:
   - stated in Lemma E form;
   - on either the October or the SA family;
   - requiring neutral purity near 1, not a free h;
   - naming the local terms already paid and the residual collective term;
   - with a "must avoid" list of the checked obstructions;
   - with controls: U(1), 5D, the twins, massless Maxwell, and log-affine theories with bulk transitions.
4. **check-ledgers (OpenAI).**
   - Row 2262: Lemma E, E1-E3 and §5.
   - Row 2271: the exact test, the bin pricing, the symmetry price, the Gaussian results, and the 1/a growth of (14).
   - The crux brief and the closing of (14) build on these.
5. **check-columntools (Anthropic).**
   - Row 2261: (1)-(5) and T4.
   - Row 2272: (8)-(10) with the calibrated choice of l.
   - The crux brief cites these as paid terms, and T4 steers away from event-crossing tests.
6. **ledger-guide (OpenAI reading model, optional).** A literature-numerical GUIDE: estimate the four ledgers of Lemma E as functions of r sqrt(sigma) from published SU(2) lattice data. It names the dominant ledger and the lattice side D at the start of scaling. It is guidance only, never a proof step.

Why this order:
- Probes 1 and 2 decide the shape of the target. They are cheap compared with the crux, and their answer bears on every later brief.
- Probe 3 is the crux. The owner's rules give it to the strongest models at once.
- Probes 4 and 5 are rule-12 checks of results that probe 3 cites as unchecked. They may run alongside 3.
- Probe 6 runs only in slack.

What I do not brief:
- the charged flux line, the weak reach, the stiffness step and form L (§5);
- the bare-beta claim of row 2272;
- field work;
- a second literature inventory. Row 2267 found nothing, and codex-I also advises against one.

## 7. Charter answers (updated)
- **Shape.**
  - UV control exists at weak coupling, and strong coupling is controlled up to 0.816.
  - A consumer from a finite-size criterion to the gap exists for two families: October (checked) and SA (through Offset).
  - The problem is one finite criterion: W <= 1/200 on one cube of physical side r, at the calibrated couplings.
  - In physical terms, the thermal pressure of the lattice theory at temperature 1/r, on a box of side r, must be below about 7e-4 T^4, and all four ledgers must be paid.
- **Essential difficulty.**
  - All local and conditional terms are paid.
  - What remains is a signed collective covariance at physical size in the homogeneous law, across beta from 0.816 to exponential scale.
  - The proof must use a property specific to non-Abelian SU(2). Log-affinity alone is shared by U(1) Wilson and SU(N >= 5) Wilson, which have bulk transitions.
- **Routes:**
  - the direct ledger crux on both providers;
  - the neutral-only path (2279 plus neutral propagation), as a strictly weaker target if it holds.
- **First steps:** the six briefs.
- **Early signs that a route is wrong:**
  - it passes Coulomb, 5D, a twin or massless Maxwell;
  - its open step is the collective covariance restated;
  - its reach in scale is polynomial in beta;
  - it carries an additive error across exponentially many scales;
  - its open step is (9) with a free h.
- **What not to spend effort on:** the lines in C5, more readings, field work, and bare-beta increments.

## 8. Not checked in this synthesis
- I re-derived only Lemma E, and I am the same provider as its author.
- I read rows 2263-2267, 2269, 2270 and 2273-2278 by head and RESULT only.
- The U(1) and SU(N >= 5) transitions in C4 are recalled from the literature and not re-read here (Arnold, Lippert, Neuhaus and Schilling; Lucini, Teper and Wenger).
- The kill kinds are my proposals.
- I did not read codex-J.
