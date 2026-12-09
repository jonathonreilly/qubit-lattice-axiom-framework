# Phase K report (Claude Opus synthesizer)

## 0. Provenance
- **Record read:** clone `89ee850f2` (2026-12-06 13:47 -0500). LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
- **Rows read in full:** FINISH rows 2280-2296; the check notes added this wave to rows 2261, 2262, 2271, 2272 and 2279; rules 12 and 13; the yardstick line. RESULT lines only: rows 778, 789, 796, 797, 799 (vortex and Tomboulis work), 1332, 2032, 2079, 2080 (weak-side carry).
- **Notes read in full:** 2281 (neutralprop), 2282 and 2283 (the two crux-ledger runs), 2288 (replica response).
- **Notes read in part:** 2280 (decision table and §§2.1-4), 2289 (the identification passages and RESULT), 2284 (the B5/(14) passages and RESULT), 2291 (first part), 2296 (first part), 2214 §§5-8.
- **Notes read by row text only:** 2285, 2286, 2287, 2290, 2292, 2293, 2294, 2295.
- **Committee files:** my Phase J report, index and crux brief; codex-J `report.md` and `index.md`; Carbon C §4; `dispatch-queue.md`; `committee.log`. I did not read codex-K, which runs at the same time.
- **Authors this wave:**
  - Codex gpt-6.2-astra max wrote 2280, 2282, 2284, 2287, 2289, 2291, 2293 and 2296.
  - Claude Opus 5.5 wrote 2281, 2285, 2288, 2290, 2292, 2294 and 2295.
  - Claude Fable 5.2 wrote 2283. Codex gpt-6-luna wrote 2286.
- **Cross-provider checks this wave:**
  - 2280 and 2289 check 2279 (two Codex checks, on two different briefs).
  - 2284 checks 2262 and 2271. 2285 checks 2261 and 2272.
  - 2290 re-derives 2273 by the same method (another provider, not another method).
  - 2292 reads 2264 and 2277 as a check (it does not re-derive threshold (10)).
- **Not checked by any other model:** 2281, 2282, 2283, 2286, 2287, 2288, 2291, 2293, 2294, 2295, 2296. The lead has run no check of 2281.
- **This synthesis is one reader.** I re-derived no proof this phase. Each claim keeps its author's label unless I say otherwise.

## 1. Result in short
- **No endpoint moved.** Strong endpoint: 0.816009490. Weak endpoint: existential, y_F > 2^2800.
- **The consumer side is finished, for three targets.** The October full-torus consumer is checked (2245; 2260, 2274). The one-neutral-phase consumer is checked twice by Codex and holds with correction (2279; 2280, 2289). A one-cube neutral seed N(r) gives that consumer's premises on every target torus (2281, Opus, unchecked).
- **The neutral seed is the weakest target statement, but not an easier problem.** By row 1161 S12 (checked), N(r) forces the electric-flux seed or the all-magnetic seed on the same cube. So for Wilson SU(2), any proof of N(r) also proves the electric-flux bound, unless the Wilson family is in the magnetic branch (2281 §8). Two guides put the binding ledger at the flux sectors (2283 §4; 2286: 81 percent).
- **Every single-scale supplier ended in one of two places.** Either it worked only far inside the proved strong region (beta <= 1/(96 D^4), 1/240, 1/18, 0.2286), or its open step was the gap at physical size. Both crux runs, one per provider and run blind, proved no lemma on the collective term.
- **Both crux runs found the same next step.** It is the low-energy sector at a fixed physical side: the ultraviolet anchor (2283) and a bounded count of slow levels (2282 (11)). This is the first step that is new and short of the entrance. It is where the gap route meets the existence route.
- **My Phase J test T6 was too strong.** An SU(2)-specific property is needed only by proofs that visit a fixed intermediate bare coupling. A proof that moves in scale from the calibrated coupling needs the one-loop sign and the exact Wilson form (2283 §3, ARGUED; 2282 T6, PROVED for pressure-slope jumps).
- **Proposal:** one check (row 2281), one repair round of the crux in the scale-moving style, the ultraviolet anchor in parallel, and two optional slack items. Section 6 and `index.md` give the order.

## 2. What the results settle

### 2.1 One neutral phase: rows 2279, 2280, 2289
- **2280 (Codex), HOLDS WITH CORRECTION.**
  - The unqualified signed cyclic comparison fails. So does the single-shift proof at an arbitrary fixed period.
  - A positive Gram comparison and a two-half test bound repair the argument. No K2 remains.
  - The positive Wilson kernel gives N1. The first unproved input is N2 (the neutral gap on the growing target tori), then N3 (the neutral thermal tail).
  - No charged estimate enters.
- **2289 (Codex, other brief), PROVED conditionally.**
  - One neutral limit is a phase atom of weight at least 1/8. It has a nonzero centred-trace excitation and spectrum {0} U [m, infinity) for its own time translations.
  - **Scope:** the premises do not identify the atom x* with the public selected actor. A gap for the selected actor needs an extra identification or estimate.
- **Not settled here:** whether the actor of x* carries the whole T0 package (OS, O(4), growth, clustering). 2280 and 2289 address the vacuum, the spectrum and the excitation only.
- The two checks are by one provider. They are cross-provider with respect to the author (Opus). They are not independent of each other.

### 2.2 The neutral seed and its propagation: row 2281 (Opus, unchecked)
- **The seed N(r).** On the periodic cube of side n = r/a (4 | n, n >= 2^70), the excited neutral thermal sum at period floor(n/512) is at most 1/2. One cube, one period, the neutral projection only.
- **(i) PROVED (composition).** The full criterion Phi_2 <= 1/100 at side r_0 gives N(2^15 r_0). It uses row 2214 P1, which no other model has checked.
- **(ii) PROVED, given S12 (row 1161, checked by 1162) and Theorem S-w (row 731, checked by 732).** N(r) gives the Pfaffian seed on the same cube. That seed gives N1-N3 on every target torus of side P >= r, at the same coupling, uniformly in the mesh, with neutral gap m >= 2 log 52 / r.
- **A second derivation of the propagation step.** The Pfaffian ensemble is a unit positive trace in every frame (Lean, propext only). So row 2206's contraction and row 2245 §1 apply to it. The neutral ensemble has coefficients 1/4 in crossed frames and does not contract.
- **Strictness.** In the class, N is strictly weaker than the full criterion: deconfined Z_2 passes N and fails the full criterion (T4, partly ARGUED).
- **The catch (CITED, checked).** N(r) forces the periodic seed or the all-magnetic seed. For Wilson, the magnetic branch is excluded iff the elementary twist cost is sublinear (row 1161 (13), open). "The charged half leaves the statement of the target. It does not leave its difficulty."
- **Scope against earlier statements.** 2279 and the codex-J report said a neutral seed on one cube does not give N1-N3. They meant a cube at aspect one. 2281 uses aspect 512 and the Pfaffian ensemble, so the two are consistent. Codex-J's two-state sewing example refutes the neutral trace alone; it does not touch the Pfaffian route. The check brief asks for this reconciliation explicitly.
- **Consequence for row 2291.** If 2281 holds, one spatial doubling of the neutral trace at aspect one (2291) is not needed. The aspect-two neutral form (EV-STEP) stays open, with neither proof nor model.

### 2.3 The two crux runs: rows 2282 (Codex), 2283 (Fable)
- **No entrance on either family. No lemma bears on the collective term.**
- **2282, PROVED:**
  - A finite-rank, one-seam approximation of the Wilson transfer by polynomial truncation, with rank (q+1)^{4m} ((4)-(6)).
  - On the SA family at r = 8: the high-index thermal tail in vacuum units across all flux sectors ((7)); the truncation errors of the signed exterior covariance ((8)) and of the flowed-bin table ((8a)).
  - A sufficient finite spectral test (9) on a finite matrix at the family's own coupling. Its size is astronomically large.
  - Conditional T6: an entrance at beta* makes the pressure differentiable near beta*, in the log-affine class with the contraction.
  - A smooth positive transfer, and a Wilson box at r = 8, that defeat row 2271's collision-weighted (CS). Equation (1) repairs the sampling law.
- **2282, first unproved step (11):** a bounded number of excited levels with rescaled energy at most one, on the cube at one physical side. It alone gives neither the entrance nor a covariance bound.
- **2283:**
  - The candidate property (P), log-concavity of the Haar density of Re tr U / N, is a K3. It holds for SU(4)-SU(6) in the guide and for 5D SU(2).
  - ARGUED: T6 binds only proofs that visit fixed intermediate bare couplings. A scale-moving proof needs no SU(2)-specific property.
  - GUIDE: the entrance is expected near r sqrt(sigma) = 2.9, with the flux ledger binding.
  - First unproved step of the surviving style: the ultraviolet anchor, Phi_2 <= S_max at one small physical side for all late cutoffs.
- **My reading (ARGUED):** (11) and the anchor are one family of statements. Both bound the thermal multiplicity at a fixed physical side, uniformly in the cutoff. Both are O(1) statements, not 1 percent statements.
  - A bounded Phi_2 bounds the purity of each axis from below. That bounds the number of near-degenerate low levels.
  - In 4D U(1) along beta -> infinity, the rotor zero modes violate both.
  - In 5D SU(2), the zero-mode rotor violates (11) (2282 T3).
  - In 4D SU(2), both need the zero-mode coupling to run to a bounded value at the physical side (2214 §5; 2032).

### 2.4 Direct one-box probes
- **Replica response, 2288 (Opus).**
  - PROVED for every D >= 3 and beta >= 0: the interpolated seam operator is positive for s <= 1/2. Hence the diagonal corner integrals are exact Cauchy-Schwarz defects, -log cos^2 theta_a >= 0.
  - PROVED: at (0,0) the covariance is 2 beta^2 times a nonnegative zero-momentum transfer correlator.
  - FAILED: no D-uniform bound on the region Q. The exact spin control shows Q rises with D above the whole square.
  - ARGUED: on Q the seam is a locking defect. A bound needs per-site O(D^-3) decay at physical separation 2, which is the gap input.
- **Neutral resolution, 2287 (Codex).**
  - PROVED: the marginal-bin sampling law; the first Wilson increment is strictly positive at every even D >= 46.
  - The whole-loss estimate tends to one on the October meshes. That is a factor 32*7689 above its allowance.
  - The true fine loss tends to zero only at fixed 0 < beta < 1/18.
- **Odd susceptibility, 2295 (Opus).** Row 2261's identity holds, and a weaker small-ball condition (S1) suffices for sign crossing. No estimate at the calibrated couplings. (S1) needs a weak-coupling multiscale decorrelation input.
- **Column tools, 2285 (Opus check of 2261 and 2272).**
  - A1, A2, A4 and B1-B4 hold.
  - A3 (T4 of 2261) holds with a narrower scope: it refutes only restricted local-fluctuation crossing tests, not the neutral infimum (9).
  - First unproved step: the signed bound on R_l in (10).
- **Ledgers, 2284 (Codex check of 2262 and 2271).**
  - Lemma E and E1-E3 hold. A3 holds with correction.
  - B5 holds for the Gaussian analogue, but its identification with row 2247 (14) FAILS. So (14) for Wilson is open.
  - **This corrects my Phase J report**, which recorded (14) as K1 in the Gaussian model. Dropping (14) as a Gaussian-supported base case is still justified.
  - B6 fails; cell resampling proves the corrected (CS).

### 2.5 Comparison and charged probes
- **Neutral volume, 2291 (Codex).** One isotropic spatial increase costs at most 33/13, for beta <= 1/(96 D^4). The face bound fails at beta = 1 and at beta_{N,P}.
- **Flux average, 2292 (Opus).**
  - Its reading confirms the 4^4 reversal of 2264.
  - PROVED: an exact centre-sum pairing that cannot give a unit comparison, and Z_2 pointwise domination at all beta.
  - The charged budget now holds for beta <= 1/240.
  - At beta = 1 it found neither a proof nor a refutation.

### 2.6 Weak-side and integration probes
- **Signed stiffness, 2294 (Opus).** Exact reduction of the two-height subtraction to a Wilson soft-current variance, sigma_h -> 0. The single-chart route fails at width e^{sqrt beta}. First unproved: a sub-Gaussian tail for the wall-field distance under the Wilson slab law.
- **Compact block, 2293 (Codex).** Exact two-colour integration works. The generated Haar multiplier fails its L^16 budget, and the plaquette effective-action budget fails. First unproved: a cutoff-uniform estimate on a genuinely coarser boundary law. That is a renormalization-group step.
- **Loop transfer, 2290 (Opus).** The finest-shell obstruction of 2273 transfers to the homogeneous Wilson law, Lean-certified for log beta >= 2^19. This is a re-derivation by another provider with the same method. Form L stays closed.

### 2.7 Field side: row 2296 (Codex, unchecked)
- PROVED: arity-uniform OS growth for every mixed word in the centred trace and X = J_11 - J_22, on diagonal-flat joint Schwartz tests.
- Single-direction polarization fails. The gap-only deduction fails.
- First open: (7), for the actual contact extension.

### 2.8 Guide: row 2286 (luna)
- In a GUESSED dilute glueball and torelon model, the first crossing of W <= 1/200 is at r sqrt(sigma) about 3.18 (range 3.0-3.5). Flux gives 81 percent of the sum.
- Lattice side D is about 10-50 at beta 2.30-2.85.
- 2283 §4 reaches about 2.9 by a different recalled estimate. Both are guides.

### 2.9 Record errors and corrections found this wave
- **My Phase J report, §2.5 and §5:** "(14) is K1 in the Gaussian model" is wrong. The Gaussian B5 is not row 2247's observable (2284).
- **My Phase J report, C4 and test T6:** too strong. See §2.3 and §3 K-C5.
- **Row 2271 (CS) and (8.1):** the collision-weighted sampling is wrong. Three derivations by one provider show it: the codex-J hand example, 2282 §1 and 2284 B6. Corrected forms: 2282 (1), 2287 and 2284.
- **Row 2279:** the signed cyclic comparison and the single-shift proof fail as written. The repair is in 2280.
- **Row 2261 T4:** narrower scope (2285).
- **Row 2286 logistics:** the runner pushed three paper PDFs. The lead removed them.

## 3. Consensus now
I compare with codex-J's Phase J report and index, Carbon's C §4, and this wave's results. I have not seen codex-K.

- **K-C1. The consumer side is done.** The checked consumers are 2245 (full seed, October) and 2279 (one neutral phase, October). The SA consumer (2214 R-E) has no check by another model. No plan proposes more consumer work for the gap.
- **K-C2. The supplier is one finite statement at one physical side, at the family's own coupling.**
  - Its weakest form is N(r) (2281, check pending). Its centre-free form is the full seed, which Carbon prefers so the proof extends to groups without centre.
  - The charged sectors leave the statement but not the difficulty (2281 §8). The guides agree that flux binds at threshold.
- **K-C3. No single-scale estimate reaches it.** All of codex-J's Phase J probes ran, and so did both runs of my crux brief. Each ended in one of two places:
  - inside the proved strong region: 2291, 2292, 2287, 2278;
  - at the gap itself at physical size: 2288, 2272/2285 (10), 2282 (9)/(11), 2287 first increment, 2295 (S1).
- **K-C4. The missing input is multiscale.** It is control that moves up in scale from the calibrated coupling.
  - Both crux runs name its first step: the anchor, or (11).
  - Four other probes name a multiscale input: 2268 (two-loop drift), 2293 (coarser boundary law), 2294 (wall-field tail) and 2295 (multiscale decorrelation).
  - Carbon's architecture ("lossy crossover plus weak UV carry") has this shape. Codex-J's fallback rule ("if the direct calculations stop at an equivalent restatement, test compact integration and signed stiffness") was run, and both of those ended at multiscale inputs.
- **K-C5. T6, revised.**
  - A proof that visits a fixed intermediate bare coupling must use a quantitative SU(2) fact near beta = 2. A one-plaquette shape property is not such a fact (2283 GUIDE: K3).
  - A proof that moves in scale from the calibrated coupling meets no bulk-transition wall. SU(N >= 5) on its own calibrated family is expected to satisfy the entrance (2283 §3, ARGUED).
  - An entrance at a bare coupling beta* forces a differentiable pressure near beta* (2282 T6, PROVED in the log-affine contracting class).
  - This also says that bare-beta increments of the strong end visit fixed couplings, which is one more reason for the owner's stop on them.
- **K-C6. Selectivity tests that every supplier must meet:**
  - fail on 4D compact U(1), 5D SU(2), the twins (rows 1948, 1953) and massless Gaussian Maxwell;
  - name the dynamical input that the spectator model of 2214 §4 lacks (transfer structure and the defect value alone give no crossing);
  - carry no additive O(1) error across exponentially many scales (2268).
- **K-C7. Closed or exhausted:**
  - one-plaquette shape properties ((P), 2283);
  - collision-weighted bin tests (2271 (CS), corrected);
  - restricted local-fluctuation crossings (2261 T4, narrowed by 2285);
  - product and register references (form L; 2290 re-derives 2273 on Wilson);
  - pointwise flux orderings (2264, 2292);
  - single-chart stiffness at superpolynomial width (2294);
  - bare-beta increments;
  - the 0.816009492 claim of 2272 (not counted).

## 4. Disagreement that remains
- **KD1. Should N(r) become the team's target statement?**
  - The lead relayed the J-opus rule to the owner. The owner has not answered.
  - My view: yes as the statement, after the OpenAI check of 2281 holds. Tell the owner plainly that for Wilson it is not an easier problem. Keep the full seed as the centre-free form for the all-groups extension (Carbon).
  - If the check fails at Theorem 7.1, the full seed stays the target and row 2291's spatial step returns as the neutral path's open link.
- **KD2. Does the crux get another round?**
  - By rule 13 (c), the direct one-box entrance has had two rounds without a lemma on the collective term (2261/2262; 2282/2283). The scale-flow style also has three attempts without a step (2214 §5, 2262 (Sigma), 2283 (b)).
  - The last failures include K3s ((P); the cutoff-only inference of 2282). By rule 13 (g) one repair round by a different model is allowed.
  - My view: run that one repair, in the scale-moving style, with the anchor as an allowed hypothesis. If it gives no lemma on the collective term, close the line. Keep the brief on file and give it to each new top model as it comes online (owner rule).
  - Codex-J put single-box calculations first. Those ran and ended at the gap input. I expect codex-K to weigh this itself.
- **KD3. Is the anchor base work or crux work?**
  - The owner's "hardest first" rule favours the crossover.
  - The anchor is the only new, non-restated step that two blind runs found. It decides whether "proofs that move in scale" have a proved start. It is also where the gap route meets the T0 existence route (Balaban, the SA and October releases).
  - My view: run it in parallel with the crossover, with a narrow brief and a stop rule.
- **KD4. Field work.**
  - Carbon's Track I and codex-J's probe 10 asked for one field slot. 2296 used it.
  - My view: an Anthropic check of 2296 in slack only. The contact extension (7) waits until a gap supplier moves.
- **KD5. Effective-action KP (owner retarget, row 2194).**
  - Row 2197 and Carbon say an effective action cannot land in KP at the strong end (a 1e-137 Wilson-purity margin).
  - An RG of effective actions from the calibrated coupling is one admissible form of the scale-moving style. The crossover brief allows it without naming it.
  - Any change to the owner's retarget is the owner's decision. I do not brief it separately.

## 5. Line accounting
The kill kinds are my proposals. The lead labels them.

| Line | Rows | State | Proposed label / next |
|---|---|---|---|
| Consumer, October full torus | 2245, 2260, 2274 | Holds | Done |
| Consumer, one neutral phase | 2279, 2280, 2289 | Holds with correction; x* not identified with the selected actor | Done for the gap of x*. T0 package of x* open (not briefed) |
| Neutral seed and propagation | 2281 | PROVED by composition; unchecked | check-neutralprop |
| Direct one-box entrance (crux) | 2243, 2261, 2262, 2282, 2283 | Two rounds, no lemma on the collective term | K4 after K3s; one repair: crossover |
| Scale flow from the weak box | 2214 §5, 2262 (Sigma), 2283 (b) | No step | Joins the repair: crossover |
| Ultraviolet anchor (Sigma-1) / (11) | 2262, 2282, 2283, 2284 | GUESSED; first new step of both crux runs | uv-anchor |
| Replica seams | 2249, 2272, 2285, 2288 | Paid terms checked; Q is a locking defect (ARGUED) | K4. 2288's positivity identity kept as an unchecked tool |
| Neutral slice / resolution | 2247, 2265, 2271, 2284, 2287 | (14) open for Wilson (not K1); (8.1) open | K4 |
| Neutral spatial volume | 2265, 2291 | Fails at beta = 1 | Superseded if 2281 holds; else parked |
| Charged flux bridge | 2257, 2264, 2277, 2292 | Budget to beta <= 1/240; open at beta = 1 | K4. Closed as a separate line; for Wilson it is implied by any proof of N (2281 §8, pending check) |
| Odd susceptibility | 2261 (7), 2295 (S1) | No estimate at beta_K | K4 |
| Weak reach / signed stiffness | 2246, 2268, 2275, 2294 | Polynomial reach; reduced to sigma_h | K4 |
| Compact block / open cells | 2276, 2293 | Ends at an RG step | K4; the open step joins crossover and uv-anchor |
| Form L | 2244, 2256, 2266, 2270, 2273, 2276, 2290 | Closed; Wilson K3 re-derived | Closed |
| Field growth | 2274, 2296 | Diagonal-flat growth PROVED (unchecked); (7) open | check-mixedgrowth (slack) |

## 6. Next probes
`index.md` gives the order, the providers and the output paths. There are five briefs. One of them may run on two models.

1. **check-neutralprop (OpenAI).** Row 2281 steers the target. Rule 12 (g) requires a cross-provider check before it steers. The owner's open question waits on it. It is cheap.
2. **crossover (OpenAI astra max; also any newer top model of either provider, run blind).**
   - This is the one repair round of the crux under rule 13 (g).
   - Changed style: the proof must move in scale from the calibrated coupling.
   - Target: the entrance, or N(r). The anchor is an allowed hypothesis.
   - It lists everything paid and every checked obstruction.
   - It must not run on Fable 5.2, which wrote the last failed round of the scale-flow style (2283).
3. **uv-anchor (Anthropic).**
   - Prove Phi_2 <= S at one small physical side for all late cutoffs, or name the exact missing estimate.
   - Check the published and ported UV-stability theorems first (rules 9 and 10). The likely open part is the flat-connection sector on the torus.
   - Stop if the anchor reduces to an open item of the existence hard core, and name that item.
4. **scale-guide (OpenAI reading model, optional).** A numerical guide of Phi_2(r) and of the N(r) quantity across scales: perturbation theory at small r and published lattice data at large r. Is Phi_2 monotone in r? Where does each ledger fall? Guidance only.
5. **check-mixedgrowth (Anthropic, optional).** A check of 2296, in slack only.

Why this order:
- Probe 1 fixes the target statement, and the owner question waits on it.
- Probes 2 and 3 are the crux and its base. They should start at once and must not read each other.
- Probes 4 and 5 run only in slack.

Decision rules:
- **If 1 holds:** the owner decides whether N(r) becomes the target. Probe 2 already accepts N(r). Close the charged flux line as a separate line, and close the 2291 spatial-doubling route.
- **If 1 fails at Theorem 7.1 or at S12's application:** the full seed stays the target. Re-open 2291's spatial step as the neutral path's open link. Check the counterexample with Anthropic first.
- **If 2 returns a proved step lemma at a named scale that bears on the collective term:** check it at once with the other provider. Brief its iteration next.
- **If 2 returns no such lemma:** close the direct and scale-flow entrance lines (K4 after the repair). Keep brief-crossover on file for each new top model. Brief no more single-scale crux probes.
- **If 3 proves the anchor:** record it as the base of the scale-moving style and pass it to any rerun of 2. If 3 reduces to an open item of the existence hard core: record that the gap route and the existence route share that input. That item then becomes a critical-path item for the gap too.
- **If 4 shows Phi_2(r) is not monotone across the crossover:** tell any rerun of 2 that a mechanism with a monotone single quantity is excluded by the guide (a guide, not a proof).

What I do not brief:
- the charged flux line, the neutral volume, the replica seams, the neutral resolution, the odd susceptibility, the signed stiffness and the compact block (§5);
- (EV-STEP), the aspect-two neutral form: N(r) needs precision 1/2 at a larger side, which is a better trade for a proof;
- the magnetic-branch condition (13): it decides only whether N is strictly weaker for Wilson, and no gap step uses it;
- the identification of x* with the selected actor: the gap of x* is enough for the Clay target if x* carries the T0 package, which is a later field-side question;
- more literature inventories (the record has the Tomboulis, Kanazawa, Mack-Petkova, bootstrap and small-volume readings);
- the effective-action KP line (owner-set) and bare-beta increments.

## 7. Charter answers (updated)
- **Shape.**
  - UV control exists at weak coupling in finite physical volume (Balaban; ported in part in the record). Strong coupling is controlled up to 0.816.
  - Consumers from one finite seed to a gapped continuum theory exist and are checked.
  - The weakest seed is N(r): a neutral thermal sum at most 1/2 on one physical cube at aspect 512 (pending check). Its centre-free form is the full seed W <= 1/200 at r sqrt(sigma) about 3.
  - The problem is therefore a finite range of physical scales between the anchor and the seed: in physical units about five doublings, in lattice units exp(beta/g_1) sites per side.
- **Essential difficulty.**
  - Crossing that finite range with no small parameter, uniformly in the cutoff.
  - At the start the zero-mode coupling and the flux sectors carry Phi_2 of order 15[(3/2) log beta_eff + log 8]. At the end both must be gone to 1 percent (full seed) or the neutral sum to 1/2 at aspect 512 (N).
  - No estimate at one scale can do it: each one sees either strong coupling or the gap itself.
- **Routes.**
  - One route: a proof that moves in scale from the calibrated coupling. It needs no SU(2)-specific property beyond the one-loop sign and the exact Wilson form.
  - Its base is the anchor. Its step is the open crux.
- **First steps:** the five briefs.
- **Early signs that a route is wrong:**
  - it passes U(1), 5D SU(2), a twin, massless Maxwell or the spectator;
  - it visits a fixed intermediate bare coupling without a quantitative SU(2) fact there;
  - it carries an additive error across exponentially many scales;
  - it works only below beta about 1/4;
  - its open step is the gap at physical size restated.
- **What not to spend effort on:** the lines closed in §5 and K-C7, more single-box probes, more readings, bare-beta increments, field work beyond one slack check.

## 8. Not checked in this synthesis
- I re-derived no proof this phase.
- I read 2285-2287 and 2290-2295 by row text only, and 2280, 2284, 2289, 2291 and 2296 in part.
- My reading that (11) and the anchor are one family (§2.3) is ARGUED, not proved.
- The kill kinds are my proposals.
- I did not read codex-K.
