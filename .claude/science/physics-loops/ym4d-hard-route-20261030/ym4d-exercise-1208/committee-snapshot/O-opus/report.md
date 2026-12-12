# Phase O report (Claude Opus synthesizer)

## 0. Provenance
- **Record read:** clone `f8cb5e5b7` ("record row 2324"). LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
- **Ledger rows read in full:** 2322, 2323, 2324. Rules 12 and 13. Row 2319's row text with the lead's new provenance note. The opening of row 2320's row text. Older rows by RESULT text only: 1011, 2241, 2252.
- **Notes read in full:** 2322 (`cmten-infrared-stress.md`), 2323 (`cmten-check-pinned-push.md`), 2324 (`cmten-pinned-cuts.md`). 2319 §4.3 again, to quote it in a brief.
- **Committee files:** my Phase N `report.md`, `index.md` and `brief-crux.txt`. codex-N `report.md`, `index.md` and its four briefs. The process appendix, `committee.log`, `waveN.txt`, the logistics and owner lines of `dispatch-queue.md`, and the section headings of Carbon B and C. I did not read codex-O, which runs at the same time.
- **Authors and checks this wave:**
  - Codex gpt-6.2-astra max wrote 2322 and 2324. No other model checked them.
  - Claude Opus 5.5 wrote 2323, a cross-provider check of row 2320 (Codex).
  - The codex-N synthesizer (OpenAI) wrote all three briefs.
- **Lean (lead replays, Lean 4.36.0):** 2322, 7 theorems with no axioms. 2323, 8 with no axioms and 3 on `propext`. 2324, 5 with no axioms. All are finite arithmetic or combinatorics. Every analytic step in the three notes is a hand proof.
- **This synthesis is one reader.** I re-derived no proof in full. My own readings are marked ARGUED or GUESSED. Each other claim keeps its author's label.

## 1. Result in short
- **No endpoint moved.** Strong: 0.816009490 (bare Wilson). Weak: existential, y_F > 2^2800. No lemma inside the band at physical size.
- **2323 checks row 2320 across providers.** October's first flat push, its rooted Hessian, its determinant rate and the quadratic two-cut extension hold. The check found one gap in the release itself: `differentiates` (the bond map is the derivative of the selected predictor) is an unproved Prop. Two hand derivations agree on it.
- **2324 turns October's full first increment into one open term.** Up to an error below every inverse power of the side, the increment is the signed slow-band covariance of a slab-resampling operator under the two-cut law. That slow band is open. Even if it were paid, the later increments and the final coarse integral remain.
- **2322 finds how far kinematics goes for a local stress field.** Covariance, positivity and conservation alone give inverse spectral moments of every order below 6. Free Maxwell has the same bound and diverges, only logarithmically, at order 8. The open Wilson step is the full-law covariance of two local conditional means at physical separation.
- **Both plans' rules stop all three lines.** codex-N's own rules park 2322 and hold 2324. My Phase N plan proposed no probe on the current models, and predicted these stops (§3, O-C2).
- **One correction to my Phase N plan.** My "three sources of upper bounds" reading (N §6) steered the team: it was my reason to propose no other probe. Rule 12 (g) says an obstruction that steers gets a cross-provider check first. It has had none.
- **My proposal (§7):**
  1. a targeted OpenAI check of that reading, with a counterexample arm (`brief-sources-check.txt`, now);
  2. one crux text for both synthesizers, for new top models only (`brief-crux.txt`).
- **Owner decisions are still open (§8).** OD6 (pause proof probes on the current models) and N(r) have no answer. Probe 1 is a check, not a proof probe, so it can run under either answer to OD6.

## 2. What the results settle

### 2.1 Row 2322: the eighth inverse moment of a local stress field (Codex)
- **PROVED (author):**
  - An explicit smooth smear f gives a nonzero excited vector for X = J_11 - J_22 in the periodic reading. The proof uses faithfulness, Reeh-Schlieder and full support of the phase measure.
  - The test sum_j R_j^10 D_f(R_j) < infinity is equivalent to finite int E^{-8} d nu_f on positive energies. A static random constant drops out exactly.
  - Controls: free Maxwell gives D_f ~ (576/pi^4) t^{-10}, so each dyadic term tends to a positive constant and the sum diverges. A massive free scalar passes. A positive measure E^8 dE on (0,1) passes and has support down to 0.
  - An exact positive two-arc formula (7) for the Wilson pair on the October torus, including the closing arc.
  - A conditional error (15) from integrating alternating Wilson columns. It is smaller than every power of a at every separation. The rate comes from tanh(beta) per step at beta ~ (11/(3 pi^2)) log d_N.
  - In the continuum: nu_f((0,u]) <= C u^6 uniformly in the phase, so all inverse moments of order q < 6 are finite. This uses only covariance, positivity, conservation and the stress Kallen-Lehmann form (18).
  - An exact form of the missing estimate (20): no null-cone term (kappa = 0), and int (d rho_0 + d rho_2)(s)/s < infinity.
- **Open:** the eighth moment. The first unproved Wilson step is a bound, independent of the upper index J, on the full-law covariance of the two odd retained-link conditional means in (21).
- **My reading (ARGUED).**
  - The open step is the infrared problem at physical separation in power-law form. Free Maxwell fails it by one logarithm.
  - Every infrared conformal theory with a nonzero stress-tensor two-point coefficient also fails it. Its stress two-point function falls as |x|^{-8}, the Maxwell power. So a pass would say that the infrared stress spectral weight is thinner than that of any conformal theory. That needs a non-Maxwell fact at large distance: the crux in a weaker form.
  - A pass would not give a gap. The note's own example e^{-1/E} dE on (0,1) has every inverse moment and no gap. codex-N's index says the same.
  - The column gain (15) is a fast conditional decay at the ultraviolet scale. The note says so: it bounds the conditional error only.
- **Under codex-N's own rule 1** ("if the estimate only bounds the conditional error, park that implementation"): park.
- **Line history.** Row 2216 (SA, Codex) stopped at the same covariance of conditional means. With 2322 that is two rounds without a lemma in the band, so rule 13 (c) ends the line. The last failure is K3-like (column integration gains only the conditional part). Rule 13 (g) makes one repair by Anthropic eligible. I rank it lowest (§7).

### 2.2 Row 2323: check of row 2320 (Opus; cross-provider)
- **HOLDS:** (1) at both auxiliary sides and on every B_j by periodic lift; one frame tag per coarse site; product Haar on 3b^4 + 1 free links per cell with Jacobian 1; no factor per torus. Also the bond map (4), the Hessian (5), (6), the range, (7), (9) and (11).
- **Derivations:**
  - Independent: the bond map from the stationary equations; the upper bound Lambda' (smaller than 2320's); the off-diagonal decay of H^{-1}; a second derivation of the cubic rate through the B_j chain; a scalar diagnostic with a Fourier reference.
  - Re-derived by 2320's own method (a check, not independent): the lower bound mu, the character decomposition and the walk bound (9).
- **Sharpenings:** Lambda' = 16 + 20 kappa (24h + b)(2J + 9)^4; (9) a factor 2 sharper.
- **Scope added:** the two-cut quadratic extension holds for l > 4J + 26. Corners are (two copies, B_{j+1}, B_{j+1}, two copies), and A_11 - A_10 - A_01 + A_00 = 0 on the common product space. Every interpolated flat Hessian lies in [mu, Lambda].
- **Found in the release:** `differentiates` in `YM/PREC/FrameResponse.lean:101-105` is a definition of a Prop, not a theorem. That B is the derivative of the selected predictor rests on hand derivations (2320's and 2323's agree).
- **Non-effective:** the determinant tail starts only when l / log l exceeds roughly 1e21 b^9 (J+4)^14.
- **Failed preset criterion:** one six-node quadrature tolerance in the scalar guide. It converged at 8 and 12 nodes.
- **Consequence:** 2320's Gaussian first step is checked. Under codex-N's rule 2, row 2324 ran.

### 2.3 Row 2324: two separated cuts in October's first push (Codex)
- **PROVED (author):**
  - The normalized four-corner identity for the full tag law (2), and D_j = 2Q_j - Q_{j+1} = (beta^2/2) int int Cov_{s,t}(V_0, V_1) (4).
  - A covariance inequality (8) on the mobile small-field variables: a finite-range Helffer-Sjostrand form with reflecting boundary. With it, (9): the conditional covariance at fixed exceptional data is below every inverse power of l.
  - Localization (10)-(11): the conditional means are replaced by local functions h_alpha that vanish unless an exceptional cell is near, with error o(l^{-a}).
  - The Haar part of 2320's excess on the full chart, (13).
  - A slab-resampling operator K = P_0 P_1 P_0, a locality identity (14) and a Chebyshev filter. Together they give (16): the full first increment equals sum_j 2^{3-j} R_j up to o(l^{-a}), where R_j is the slow-band covariance (15).
  - The same holds with the unsliced insertions and E_j = 0 ("unsliced interpolation").
  - Controls (rewired scalar and slow two-state chain) and three negative facts:
    - an upper bound on the probability of a good cell;
    - a finite-volume gap of K of size only e^{-3 beta L_A}, far below the filter's bandwidth;
    - an exact family of minimizing-branch fields on which the action Hessian is negative.
- **Open:** a uniform upper bound on the signed slow-band sum (15); (17) would suffice. The full first increment, the later increments and the final coarse integral remain open.
- **My reading (ARGUED).**
  - The unsliced form shows that (16) holds for the raw cut insertions with no small-field input. So (16) is a spectral form of the covariance identity (4) with the fast band removed. The slow band is the long-range part of the response.
  - The small-field localization adds no smallness on the actual schedule. 2324's own gauge-orbit bound gives a good cell probability at most C(1 + 16 beta kappa)^{3/2} delta_N^3, with delta_N <= c T^{-18} and beta = O(log l). So good cells are rare unless beta exceeds about delta_N^{-2}. The note says so: no bad-cell tail is available, and (9)-(16) hold when most cells are exceptional.
  - codex-N's rule 3 asked for a signed bound on the omitted configurations before extending. None is on file.
- **Line history.** The October anchor line now has rows 2313 (Anthropic), 2320 and 2324 (OpenAI, the same model). All three worked at the fine end, none in the band. Rule 13 (c) ends the line. Its last failure is K3-like (the small-field and filter style does not reach the slow band). One repair by Anthropic is eligible under 13 (g). I rank it off path: a fully paid first step leaves N - 1 later increments and the final coarse integral, and the final integral is the physical-size problem (my Phase N §2.3; codex-N's brief and 2324's scope section agree that they remain).

### 2.4 Other Phase N items
- **codex-N's two corrections to the text of row 2318** (Lemma 7: a direct |F_neu| <= 1/2; Lemma 13: z bounded away from zero). By its own hand check, both keep the uniform additive bound. I did not check them. Nothing depends on them now.
- **Row 2319's provenance.** The lead's note now says §2 is a cross-provider re-derivation from a research brief, not a targeted check brief. That settles the label question I raised.

### 2.5 Corrections to my Phase N report
- **§6 steered without a check.** My N §6 ("three sources of upper bounds") was my main reason to propose no other probe. Under rule 12 (g) an obstruction that steers needs a targeted cross-provider check before any brief uses it to steer. I called it "a test for the next proposal, not a must-avoid". That still steered. Probe 1 (§7) is that check. Until it passes, the reading is "unchecked; you may challenge" in every brief, including the crux text here.
- **§6 left out the 2D source.** I named the 2D pinned-cell stiffness class next to the list, not in it. It is a fourth source in 2D that fails in 4D SU(2) (row 1011, checked). The check brief lists it as C3.

## 3. Consensus now
I compare my Phase N report with codex-N's report and index, Carbon B and C, and this wave's rows. I have not seen codex-O.

- **O-C1. The Phase N consensus stands.** N-C1 to N-C6 (consumers done; the seed is about unnormalized partition functions; the carry has no exit; field contacts are off the T0 path; the near-vacuum question is localized to zero momentum on odd cubes; the October anchor is not on the critical path). No Phase N result contradicts them.
- **O-C2. Both plans' rules stop all three lines.**

  | Row | codex-N's own rule for this outcome | My Phase N plan | Agreed state |
  |---|---|---|---|
  | 2322 | "If ... the estimate only bounds the conditional error, park that implementation" | No probe proposed: a physical-separation estimate restates the trace | Park; 13 (c) with 2216 |
  | 2323 | Proceed to 3 if the push, relabelings, disjoint cuts and quadratic control survive | Check of a paid term at one end; no objection | Done: 2320 checked |
  | 2324 | "If only the small-field part is bounded, require a signed bound on the omitted configurations" | October anchor off path | Hold; 13 (c) |

- **O-C3. The pattern of N-C3 holds again.** Every Phase N probe ended at one end or at the physical-size problem restated:
  - fine end: 2323 (Gaussian first step), 2324 (first increment to a slow band);
  - physical separation, restated: 2322 (full-law covariance of conditional means).
- **O-C4. A pass of the eighth moment would not give a gap.** codex-N's index ("leaves the common spectral edge, the dense family of fields and phase identification open"), 2322's own §"iteration", and my reading agree.
- **O-C5. A full first-increment bound would not give the entrance.** codex-N's brief, 2324's scope paragraph and my Phase N §2.3 agree: the later increments and the final coarse integral remain.
- **O-C6. There is no agreed estimate that keeps the needed information through the crossover.** codex-N wrote this sentence; Carbon and I agree.
- **O-C7. E(r) is the primary target, with N(r) as a sufficient alternative.** codex-N: "keep the full periodic SU(2) pressure as the primary route ... retain N(r) as a sufficient alternative". Mine: "E(r) or N(r) on one family". Both keep the consumers of rows 2245 and 2281/2279. The difference is only whether the neutral-seed brief runs (D1).

## 4. Disagreement that remains
- **D1. The neutral-seed brief (codex-K).** Unchanged from Phase N (ND1).
  - codex-N: if the owner adopts N(r), give it the first October slot (OpenAI).
  - Mine: accept N(r) as a sufficient alternative target; do not run that brief on the current models. Its open step is the neutral trace at physical size, at a shorter period. 2322 adds nothing to this question.
- **D2. More proof probes on the current models.**
  - codex-N: its criterion is a changed calculation that makes a named part of the estimate accessible. It counts the slab coefficient, the character restriction, the surface bound and the strong-interval fusion as evidence for useful partial calculations.
  - Mine: Phase N ran two changed calculations. Both stopped where my Phase N plan predicted: 2322 at the trace restated at physical separation, 2324 at the fine end. Under rule 13 (d) a reduction counts as progress only if its new input is proved or a check shows it strictly weaker. Neither open step is shown to be strictly weaker than the seed (2322's open step needs a non-Maxwell infrared fact; 2324's leaves the final coarse integral). I keep OD6.
  - What would change my view: a proposal with an upper-bound source outside S1-S3 and the 2D class (§7, probe 1, item 4), or a check that refutes my §6 reading.
- **D3. Which crux text.** Two held texts exist (`../N-opus/brief-crux.txt`, `../codex-N/brief-crux.txt`). codex-N's index: "Use one version for one run per eligible model." I agree. My `brief-crux.txt` here merges both and adds Phase N. This removes the difference if codex-O accepts it. If codex-O writes its own, the lead should pick one text per model; I do not ask for both on one model.
- **D4 (new). Whether my §6 reading may steer.** Rule 12 (g) answers it: not until a check passes. Probe 1 runs that check. I record this as my error, not a dispute.

## 5. Line accounting
The kill kinds are my proposals. The lead labels them.

| Line | Rows | State after this wave | Proposed label / next |
|---|---|---|---|
| Consumers (full and neutral seed) | 2245, 2260, 2274; 2279-2281, 2289, 2297 | Hold | Done |
| Direct one-box entrance (crux) | 2243, 2259, 2261, 2262, 2282, 2283, 2298 | Repair round failed and checked (2310, 2311) | Closed on the current models (13 (g)). Crux text for new top models |
| Weak-side wall carry | 2246, 2268, 2275, 2294, 2303, 2308, 2312, 2314, 2317, 2318 | Decrement to beta^{1/15} checked | Hold. No exit |
| Spatial trace on odd cubes | 2319 | Theorem N proved; zero-momentum excess = zero-momentum gap | Park |
| Cylinder fold on SA | 2309 | Open step = excited trace + o(1) | Park |
| October pressure anchor | 2313, 2320, 2323 (check), 2324 | Gaussian first step checked; first increment = slow-band covariance + o(l^{-a}); later increments and final integral open | Ended by 13 (c); last failure K3-like; repair eligible (Anthropic), off path |
| Local stress at large separation | 2216 (SA), 2322 (October) | Kinematic moments q < 6 proved; eighth moment = full-law covariance at physical separation | Ended by 13 (c); last failure K3-like; repair eligible (Anthropic), lowest promise |
| Aspect shortening | 2265, 2291, 2301, 2315, 2321 | Fusion only at beta <= 2^{-20} | Closed (13 (g)) |
| Ultraviolet anchor; slow-level count | 2299, 2306; 2300, 2307 | Proved and checked | Done |
| Exit from stiffness | 2072, 2240, 2241, 2252, 2254, 2263 | Theorem K checked; homogeneous exit = neutral gap | Ended |
| Field contacts | 2296, 2304, 2305, 2316 | Off the T0 path | Park |
| Height-two current | 2314 | Variance bounded, not shown to vanish | Park with the carry |

## 6. The shape of the problem, as this wave leaves it
- **Unchanged core.** The seed is one inequality on unnormalized Wilson partition functions at a fixed physical side, uniformly in the cutoff (E(r), or N(r) for Wilson SU(2)). At that side the coupling is of order one.
- **Phase N adds two more exact forms of the open step.** Neither is a new handle (ARGUED):
  - In correlation form (2322): a J-uniform bound on R^10 times the full-law covariance of two local conditional means at physical separation R. This is weaker than a gap. It still needs a fact that free Maxwell and every infrared conformal theory lack.
  - In renormalization-group form (2323, 2324): October's first step reduces to a slow-band covariance. Each later step does the same. The final coarse integral is the seed for October's effective weight at the coarsest scale. This is the same place the effective-action KP line (OD5) enters.
- **Upper-bound sources (my N §6, ARGUED, now sent for a check).** The record's upper bounds on excited traces come from convergent expansions (at the two ends), from variational gluing that pays a seam, and from the extensive anchor. Reflection positivity, chessboard and Cauchy-Schwarz give lower bounds on the excess. In 2D, a worst-case pinned-cell stiffness iteration crosses the band; in 4D SU(2) it fails (row 1011). Phase N fits this: 2322's proved bounds are kinematic (Maxwell passes them) or conditional; 2324's proved bounds are a local convexity estimate at the fine end and a filter that leaves the slow band.
- **What a route through the band must name (ARGUED, a test only).** A source of upper bounds that works at order-one coupling and fails for Maxwell, for 4D compact U(1) at weak coupling, and for 5D SU(2) at weak coupling. Among the features that separate 4D SU(2) from all three, only asymptotic freedom acts at large distance: the effective coupling grows in the infrared. Positive group curvature and the centre are shared with 5D SU(2). This is a heuristic. It suggests what a fourth source would have to read. It does not exclude any method.

## 7. Next probes
`index.md` gives the order, the provider and the output path.

1. **sources-check (OpenAI, now).** A targeted check of the reading in §6 (C1: three sources in the record; C2: RP, chessboard and Cauchy-Schwarz give only lower bounds on the excess; C3: the 2D pinned-cell class fails in 4D). It asks for the exact scope of each claim. It also has a counterexample arm: a classification of the upper-bound source in rigorous mass-gap proofs outside the record (3D U(1) Villain, 2D O(N), the Schwinger model, finite-group gauge theories at weak coupling, stochastic quantization of lattice Yang-Mills, and others the model finds). If it finds a source outside the list, it runs the Maxwell, U(1), 5D, label and torus-factor falsifiers on it before any proof attempt.
   - *Why OpenAI:* rule 12 (d); the claim was written by Anthropic (my N report, and 2319 §4.3).
   - *Why now:* rule 12 (g). The reading already steered. A wrong obstruction is as costly as a wrong proof ("steering is as bad as closing", owner 2026-12-01). It is a check, so OD6 does not hold it.
   - *Worth-doing test:* it decides whether OD6 has a valid basis, and it is the only cheap way I see to find a fourth source.
2. **crux (Either; only on a top model that has not yet run it).** One text for both synthesizers. It merges `../N-opus/brief-crux.txt` and `../codex-N/brief-crux.txt`, and adds:
   - Phase N's results: 2322 (kinematic moments; the open covariance), 2323 (the check), 2324 (the slow band);
   - codex-N's points: a different sufficient estimate with its own consumer; the October and SA quantifiers in full; "distinguish a contradiction to the estimate from a failure of one upper bound";
   - my §6 reading as "unchecked; you may challenge", in the claim form that probe 1 checks.
   - It replaces both Phase N crux texts and all older ones. Do not run them.
   - If probe 1 returns before a new top model is online, the next synthesis refreshes the "unchecked" and "must avoid" lists. Otherwise run this text as it is.

**Decision rules.**
- **Probe 1 returns HOLDS for C1-C3 (with stated scope):** record it as a checked obstruction. The next crux text moves it to "must avoid" with its exact scope. OD6 then has a checked basis.
- **Probe 1 narrows a claim:** record the narrowed scope. Only the narrowed form may steer.
- **Probe 1 finds a source outside S1-S3 and the 2D class that passes its falsifiers:** brief that source once on an Anthropic model, as one named inequality at a named coupling (rule 13 (a)), with a cheap falsifier first and a kill rule. That brief replaces OD6's pause for that line.
- **Probe 1 finds a candidate that fails a falsifier:** record it as K3 for that style; do not brief it.
- **Probe 2 returns a proof of E(r) or N(r):** a targeted check by the other provider at once, naming the load-bearing steps. Nothing builds on it before the check passes.
- **Probe 2 returns a cutoff-uniform lemma in the band that bears on the zero-momentum or collective term, not on a paid term:** check it with the other provider; then brief its iteration with T1-T8 kept.
- **Probe 2 returns no such result:** keep the text for the next new model; do not re-run it on the same model.

**Not briefed:**
- Repairs of the two lines that 13 (c) ended this wave. Both are eligible under 13 (g) (a different model, Anthropic). The lead orders repairs by promise. My order, both low:
  - October anchor (2313, 2320, 2324): off path, since the final coarse integral is the physical-size problem.
  - Local stress (2216, 2322): lowest. A pass gives no consumer, and its open step needs a non-Maxwell infrared fact.
  - If the owner wants the free slots used anyway, I would run the October repair first. Its brief should then name the slow-band sum (15) or (17) of row 2324 as its one inequality.
- codex-K `brief-neutral-seed.txt` (D1; owner).
- Checks of 2322 and 2324. Nothing builds on them next (rule 12 (a)).
- A check of codex-N's corrections to 2318. Nothing depends on them.
- More literature inventories, except the targeted classification inside probe 1. The effective-action KP line and bare-beta increments (owner-set).

## 8. Owner decisions (not probes)
- **OD1. N(r) as the target statement.** Recommend: accept "E(r) or N(r) on one family", with E(r) primary (O-C7). No lane is re-aimed by it.
- **OD2. codex-K's neutral-seed brief.** Recommend: do not run it on the current models.
- **OD3. Another crux round on the current models.** Recommend: no. If the owner wants it, run `brief-crux.txt` here once per provider, blind to each other.
- **OD4. Weak side in parallel.** Hold the carry at its checked polynomial step.
- **OD5. The effective-action KP retarget.** Unchanged. 2324's scope adds one point (ARGUED): October's final coarse integral is the same object the effective-action line must enter.
- **OD6. Pause proof probes on the current models until a new top model returns the crux, or until a proposal names a new upper-bound source.** Recommend: yes. Phase N adds evidence for it (D2). Probe 1 is a check and runs either way. If probe 1 finds a new source, its follow-up brief is exempt from the pause.
- **OD7 (new). The two eligible repair rounds (§7, not briefed).** Recommend: do not run them, unless the owner prefers using free slots to the pause. Then run the October repair first.

## 9. Charter answers (updated)
- **Shape.** SU(2) existence on the OS domain is in hand from the releases, modulo their audits. A seed at one physical size, an inequality on unnormalized Wilson partition functions, gives the gap through checked consumers. The band is the whole problem.
- **Essential difficulty.** At physical size the coupling is of order one. The quantity to bound is an excited trace or, equivalently, a long-distance covariance. Normalized observables cannot see it. Kinematics bounds it only to the Maxwell level (2322). The proved upper-bound tools work only where an expansion converges, or pay a seam.
- **Routes.** One route: a cutoff-uniform upper bound on the zero-momentum, all-sector trace at physical size, from a source that reads a 4D SU(2) fact (by my heuristic, the infrared growth of the coupling). The weak carry and the strong expansion are its two ends. First, check the claim that no such source is in hand (probe 1).
- **First steps.** Record the closures of §5. Run probe 1. Hold the merged crux text for new top models. Settle OD1-OD7.
- **Early signs that a route is wrong:**
  - it passes Maxwell, 4D compact U(1), 5D SU(2), a coexistence twin, the spectator or a label;
  - it bounds a normalized quantity, or a ratio that cancels the label;
  - it bounds only nonzero spatial momentum, or only a conditional covariance;
  - it works only below beta about 0.8, only at the fine end of a blocking step, at widths below a power of beta, or on boxes of vanishing physical size;
  - its upper bound comes from reflection positivity, chessboard or Cauchy-Schwarz (until probe 1 rules on this);
  - its open step is the trace, or the covariance at physical separation, restated.
- **What not to spend effort on:** the ended and parked lines of §5; physical-box or physical-separation restatements; the October first step and its slow band; the carry without an exit; field contacts beyond the OS domain; bare-beta increments; more readings.

## 10. Not checked in this synthesis
- I re-derived no proof in full. I read the three notes in full.
- §2.1's claim that every infrared conformal theory fails the eighth-moment test is my reading (stress dimension 4). §2.3's claim that good cells are rare on the schedule rests on 2324's own bound and my reading of its constants. Both are ARGUED.
- §6 is ARGUED. Probe 1 checks it.
- The kill kinds and the repair ranking are my proposals.
- I did not read codex-O.
