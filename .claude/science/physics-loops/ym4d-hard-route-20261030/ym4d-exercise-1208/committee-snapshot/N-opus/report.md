# Phase N report (Claude Opus synthesizer)

## 0. Provenance
- **Record read:** clone `d1eea3e01` (2026-12-06 17:55 -0500). LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
- **Ledger rows read in full:** 2318-2321, rules 12 and 13, the yardstick line. Also the 2318 annotations on rows 2212 and 2312. Older rows by RESULT text only: 2214, 2245, 2306.
- **Notes read in full:** 2319 (`cmtem-spatial-trace.md`), 2320 (`cmtem-october-vacuum.md`), 2321 (`cmtem-twisted-pair.md`).
- **Notes read in part:** 2318 (`cmtem-slab-logarithm.md`): §0, §1, §§4-6 and RESULT. 2306: C4, C5, C7, C8.
- **Committee files:** my Phase M `report.md`, `index.md` and `brief-crux.txt`; codex-M `report.md`, `index.md` and its four briefs; the process appendix; `committee.log`; `waveM.txt`; the section headings and §4 of Carbon B. I did not read codex-N, which runs at the same time.
- **Authors and checks this wave:**
  - Claude Opus 5.5 wrote 2318 (a cross-provider check of row 2212 (7), OpenAI) and 2319.
  - Codex gpt-6.2-astra max wrote 2320 and 2321. 2321 also re-derives the one-bit reduction of row 2315 (Anthropic).
  - All four briefs were written by the codex-M synthesizer (OpenAI).
- **This synthesis is one reader.** I re-derived no proof in full. While reading 2319 I re-derived its Lemma 4 (the harmonic step). I am the same provider as its author, so that is not an independent check. Each claim keeps its author's label unless I say otherwise. My own readings are marked ARGUED or GUESSED.

## 1. Result in short
- **No endpoint moved.** Strong: 0.816009490 (bare Wilson). Weak: existential, y_F > 2^2800. No lemma inside the band at physical size.
- **2318 completes the check of the weak-side wall decrement.** Row 2212 (7) now has a cross-provider check by an independent derivation. With row 2317's check of 2312 (2), the decrement g_1 log(r/p) + O(1) from p = beta^{1/30} to r = (beta/log^4(2+beta))^{1/15} is checked. The carry still has no exit.
- **2319 proves a new finite-volume fact, and then stops at the trace.**
  - Theorem N: on an odd cube of side d = 1 mod J!, every level with nonzero spatial momentum has (lambda_i/lambda)^d <= 1 - delta_*, uniformly in the cutoff, in all electric sectors.
  - codex-M proposed this with a hand derivation. 2319 checked it by its own derivation. I read that as a cross-provider check in substance (§2.2).
  - The zero-momentum excess is equivalent to a cutoff-uniform zero-momentum gap on the same cube (2319 §4.1). It is open. Its open term can hold the translation-invariant label in full.
- **2320 pays the Gaussian part of October's first vacuum increment. The interacting part is open at the October coupling.** All later steps and the final coarse integral are also open.
- **2321 checks row 2315's one-bit reduction across providers.** Its fusion constant K = 1/256 holds only at beta <= 2^{-20}, deep inside the strong endpoint. It fails at the October couplings.
- **Consensus is now wider than in Phase M.** codex-M wrote a decision rule for each of its four probes. Applied to the four outcomes, each rule stops its line. My Phase M rules give the same stops (§3, N-C2).
- **A structural reading (ARGUED, §6).** The record has only three sources of upper bounds on the excited trace: convergent expansions (at the two ends), variational gluing that pays a seam, and the anchor's extensive trace. Reflection positivity, chessboard and Cauchy-Schwarz give lower bounds only (2319 §4.3). This explains why every probe sees one end.
- **My proposal for the next probes:** one brief, `brief-crux.txt`, updated for this wave. It goes to each top model that has not yet run the crux. I propose no other proof probe on the current models (§7).
- **Owner decisions are still open** (§8). The main ones are N(r) as target and another crux round on the current models.

## 2. What the results settle

### 2.1 Row 2318: the Gaussian slab logarithm (Opus; a check of row 2212 (7), OpenAI)
- **Verdict (2318 §4):** every step HOLDS.
  - The physical momentum block, the ghost, the mixed row at every h >= 2, and the p = 0 term (17).
  - The zero-mode count: exactly the three common wall coordinates leave, besides interior gauge.
  - The both-ends remainder (11), sharpened to O(K^{-1} + 1/(hK^4)).
  - The finite-grid derivative (10), cost O(h/n + h^3/n^3).
  - The cube coefficient: |F_h(n) + g_1 log h| <= C_W for all n >= h >= 2. C_W is not computed.
- **Independence.** 2318 used a different route (direct plaquette expansion and a proved Faddeev-Popov identity) and its own brute-force SU(2) code. No code is shared with rows 2212, 2312 or 2317. Its numerics are GUIDES and agree to 5e-11.
- **Consequence (lead's row text, and 2318 §4).** The decrement (3) of row 2312 is checked:
  H_beta(p) - H_beta(r) = (11/(90 pi^2)) log beta - (44/(45 pi^2)) log log(2+beta) + O(1), with |O(1)| <= 2 C_W + o(1).
- **What it does not change (ARGUED).**
  - The widths are at most beta^{1/15} at inverse coupling beta. The physical scale on that trajectory is exponential in beta. No band endpoint moves.
  - The exit question has its answer from checked rows (my Phase M §2.2): no stiffness bound alone exits. The homogeneous exit needs the neutral gap at physical size.
  - codex-M's own rule 1 says the same: "A superpolynomial carry or its iteration requires a cost for that observable and a rule for propagating it."
  - The line holds at its checked step. It is not K4: it has a checked lemma.

### 2.2 Row 2319: the spatially invariant trace (Opus; codex-M brief)
- **PROVED (author, by hand), the side choice:**
  - Lemma 1: log Z per site is non-increasing in each side separately.
  - Lemma 2: Phi_2(d) <= 16 Phi_2(D) + Phi_2(2D) for D <= d <= 2D. With the anchor this gives Tr[(T_d/lambda_d)^d] <= M = exp(4 S_0 r^4).
  - Lemma 3 (Lean, arithmetic): if d = 1 mod J!, every nontrivial translation character of (Z/d)^3 has order > J.
- **PROVED (author), Theorem N.** For every k >= k_1 and every nonzero-momentum level of T_{d_k}: (lambda_i/lambda_d)^d <= 1 - delta_*, delta_* = (J + 1 - M)/sum_{j<=J} j^2. So Tr[(1 - Pi_tr)(T_d/lambda_d)^{md}] <= (M - 1)(1 - delta_*)^{m-1}. This is <= 1/16 at one fixed even m on the explicit set {k >= k_1}.
  - The proof uses phase harmonics |u| e^{ij arg u}, their j-Lipschitz bound, the Dirichlet form of the reversible kernel, and Ky Fan on the positive operator P. 2319 §2.4 gives a second form of the trace step by block min-max, and a compactness form.
  - **Provenance.** codex-M's report wrote this deduction by hand and asked for a check. 2319's brief told it to check that derivation first by one of its own. 2319 §2 reports "HOLDS (with two small sharpenings)". The lead's row says "Not checked by another model". I read 2319 §2 as a cross-provider check in substance of the OpenAI derivation. The harmonic idea itself is the same in both (its record origin is `gap-solve10-astra62.md` (15)). The lead decides the label.
  - **Four shapes.** On (2d)^j d^{3-j}, exactly the 2^j - 1 order-two characters survive. Harmonic counting says nothing for them.
- **Scope of Theorem N (ARGUED; this corrects my Phase M report).**
  - The anchor holds at every multiple n >= n_* of L, with the extensive bound S_0 n^4 (2306 C5). So Theorem N holds at any fixed physical side r on the SA family. That includes sides in the confining regime of the SA continuum theory.
  - Its constant is delta_* ~ 4/(9 M^2) with M = exp(4 S_0 r^4). So it is a qualitative, cutoff-uniform finite-volume statement.
  - The free massless field passes it: nonzero momentum on a box of side r costs energy of order 1/r. So it pays no part of the seed's budget (T5).
- **FAILED (author): the zero-momentum excess.**
  - 2319 §4.1 (PROVED): z_0(md) - 1 <= 1/8 at one fixed m is equivalent to a cutoff-uniform zero-momentum gap on the fixed cube.
  - Strongest smaller bound (§4.4): z_0(md) - 1 <= rho_k^2 + (M - 1) e^{-(m-1)E_0} + H^{0,<=E_0}_{m,k}. The first term is an unreviewed port of row 2309 (3).
  - First unproved step: H^{0,<=1}_{m,k} <= 1/16, the weight of low zero-momentum levels outside the bare grid algebra. It can hold the label in full.
- **Controls (PROVED in the models, executed).**
  - A translation-invariant two-state label costs a factor 1 + e^{-m/d} -> 2 in the shift average and (1+x)^2/(1+x^2) -> 2 in the projected fold.
  - It cancels exactly in the ratio of a shifted to an unshifted cylinder of the same length. So such a ratio cannot measure the excess.
  - An order-two mode defeats harmonic counting on even sides. The odd side removes it on the cube.
- **Structural observation (2319 §4.3, ARGUED by the author).**
  - Every reflection, chessboard or Cauchy-Schwarz inequality on these integrals gives a lower bound on the excess.
  - Gluing two shifted cylinders in a common cover is an identity. It passes the label test but restates s_m.
  - Centre Fourier: the nonzero-electric part of s_m needs a lower bound on temporally twisted integrals. Jensen gives only Z_c/Z >= e^{-2 beta_k d^2}.
- **My reading (ARGUED).**
  - The line ends at a restatement of the trace at zero momentum (rule 13 (d)).
  - codex-M rule 2 has a branch for this outcome: "If only the rounded-side reduction holds, record the restriction on the momentum of any collapsing excitation and require a new estimate on the remaining invariant sector before another attempt." No such estimate is on file.
  - What the record gains: on an odd cube, any level that approaches the vacuum has zero spatial momentum. The crux brief lists this as found.
  - The temporally twisted lower bound in §4.3 is the 't Hooft vortex free energy (GUESSED name; row 1161 (13) is the record's form). It is the charged half of the crux, not a new handle.

### 2.3 Row 2320: October's first vacuum increment (Codex)
- **PROVED (author):**
  - an any-side October first push at the same target bare coupling, by a new size proof for `RG.StepData`;
  - the flat-point identity (1), the rooted Haar orbit, all bulk multiplicities (2), and no factor per torus from global conjugation;
  - the exact split (11): Delta Q = D + I, with D the Gaussian part and I = 16 log W_l - log W_{2l};
  - the Hessian bounds (7) and the winding bound (9). Eventually |D| <= exp(-l^{1-eps}) for every 0 < eps < 1, uniformly in the period;
  - the boundary-layer bound (13) on the full increment: |Delta Q| <= 32 beta [12 D^3 + 4 kappa min(l^4, 8(J+6) l^3)]. This is o(D^4) but grows with refinement;
  - a cluster bound (14) that holds only for beta below a tiny z_*.
- **CHECKED by the author: (14) does not reach beta_{N,P}.** On the fine tail beta_{N,P}/log d_N tends to a positive slope.
- **Open:** a uniform bound on I at beta_{N,P}. All steps j < N-1 and the final coarse integral in (15) are also open.
- **2320 also confirms the scope of 2313's split.** The determinant/excess decomposition holds on the auxiliary boxes by direct proof for the Wilson base.
- **My reading (ARGUED).**
  - The open term sits at the fine end, at beta of order log D. It is a weak-coupling estimate on the release's kernel, of Balaban type.
  - A paid first step leaves N - 1 later steps and the final coarse integral. If all of them were paid, October would get a bounded defect. SA already has one (2306). Making it small is the band.
  - The October anchor line has had two rounds (2313, 2320) without a band lemma, so rule 13 (c) ends it. The last failure is K3-like (the cluster disk misses the coupling). One repair is allowed. I rank it off path.
  - codex-M rule 3 has a branch for this outcome: "If only the Gaussian part is paid, record the remaining signed excess with its actual normalization." That records and stops.
  - codex-M's report found a bounded rounding error in 2313 §5.3. I did not check it.

### 2.4 Row 2321: fusion of a twisted pair (Codex)
- **CHECKED, cross-provider (2321 re-derives 2315, Anthropic):** the one-bit crossing (1), the domination 3 a_1 <= A <= 7 a_1, and the strict budget implication for K < 2647/35287. 2321 used direct-sum seam operators and a separate conditioning of the seam bits. This came from a research brief, not a targeted check brief (the lead's row says so).
- **PROVED (author):**
  - Wilson trial states: a pair map with surviving neutral norm and an absolute one-step Rayleigh bound. This gives the lower bound (3): theta_2^0 >= (e^{-26 beta} r_f^4)^D, and a binomial multiplicity form.
  - A winding-cycle upper bound (4)-(5) on every odd short sector.
  - a_1 <= theta_2^0/256 for 0 <= beta <= 2^{-20}, at every allowed D, for the whole odd spectrum.
  - The same for fixed beta <= B_0 with 80(1 - e^{-2 B_0}) < 1 (B_0 about 0.006), once D is large.
  - Control: the two-state square loses all its norm after vacuum removal.
- **Failed:** at the October couplings p_beta -> 1, the bound (5) becomes 1, and L_beta(D) -> 0. The first unproved step is the heavy odd weights against theta_2^0.
- **My reading (ARGUED).**
  - 2321 is the one repair round of the aspect-shortening line (rows 2265, 2291, 2301, 2315), by a different provider from 2315's author. It ended in the strong endpoint region, far inside 0.816. Under rule 13 (g) the line closes.
  - codex-M rule 4 says: if fusion does not pay the constant for the physical Wilson family, keep the scope and stop.
  - (3) is a lower bound on the neutral excited trace. It can serve as a floor in a falsifier. It is not a seed input.

### 2.5 Corrections to my Phase M report and brief
- **"Deep-ultraviolet" scale (M report §§2.3, 6; M brief, the cylinder line).** I wrote that a pass of the cylinder fold on SA sits at the anchor's deep-ultraviolet scale. That is imprecise. The anchor holds at every side above its threshold (2306 C5). What makes a fixed-side statement on SA non-quantitative is the constant exp(S_0 r^4), not the side. The conclusion stands: no seed follows. The new brief corrects the line.
- **"Tunnelling splitting"** in my Phase M §2.3 stays GUESSED. Nothing depends on it.
- **Row 2319's label.** The row says "Not checked by another model". See §2.2 for my reading. The lead decides.

## 3. Consensus now
I compare my Phase M report with codex-M's report and index, Carbon B and C, and this wave's rows. I have not seen codex-N.

- **N-C1. Phase M consensus stands.** M-C1 (consumers done for both seeds), M-C2 (row 2298 earned a check and no iteration), M-C3 (the seed is about unnormalized partition functions), M-C5 (the carry has no exit), M-C6 (field contacts are off the T0 path) and M-C7 (new top models get the crux, blind). This wave contradicts none of them.
- **N-C2. Both Phase M plans stop all four lines.**

  | Row | codex-M's own rule for this outcome | My Phase M rule | Agreed state |
  |---|---|---|---|
  | 2318 | Record the decrement; no iteration without a cost for the periodic neutral observable | Hold the carry at its checked step | Hold |
  | 2319 | Record the momentum restriction; a new estimate on the invariant sector before another attempt | Physical-box restatements: stop | Park |
  | 2320 | Gaussian part only: record the excess and its normalization | October anchor off path | Park; 13 (c) |
  | 2321 | Constant not paid for the physical family: keep scope, stop | Aspect line: repair lowest promise | Closed; 13 (g) |

  For 2321 the codex-M rule has two branches and neither fits word for word. The table gives my reading (ARGUED).
- **N-C3. The pattern of M-C4 extends to this wave.** Every probe ended in a proved endpoint region or at the trace at physical size:
  - weak end: 2318 (widths <= beta^{1/15}), 2320 (first fine step, beta ~ log D);
  - strong end: 2321 (beta <= 2^{-20});
  - the trace restated: 2319 (zero-momentum gap on the cube).
- **N-C4. The near-vacuum question is now localized (2319, cross-provider in substance).** On an odd cube only zero-momentum levels can approach the vacuum, uniformly in the cutoff. Both syntheses' briefs led there. Neither finds it bounds the seed.
- **N-C5. The October anchor is not on the critical path.** codex-M said a paid anchor "would still need to be made small". I said it is the weak endpoint in pressure form. 2320 found the first unpaid term at the fine end.
- **N-C6. Reopening conditions for the carry agree.** codex-M: "when a proposed inequality distinguishes the neutral label, bounds the scalar on the moving scale, and survives one further blocking step". My Phase M: hold until the crux moves. These are compatible. Neither is met.

## 4. Disagreement that remains
- **ND1. N(r) and the codex-K neutral-seed brief.**
  - codex-M: if the owner adopts N(r), dispatch the brief to the first October slot (OpenAI).
  - My view: accept "E(r) or N(r) on one family" as the target statement. Do not run that brief on the current models.
  - This wave adds a reason (ARGUED). 2319 §4.1 shows that the long-time zero-momentum excess on a fixed cube is equivalent to the zero-momentum gap. N(r) asks for the neutral excess at the shorter period n/512, which the GUIDE in row 2302 puts above the deconfinement temperature unless r sqrt(sigma) is several hundred. Its open step is the neutral trace at physical size, at a harder time.
  - What would change my view: a mechanism for the neutral excess that uses an upper-bound source other than the three in §6.
- **ND2. Further physical-box calculations on the current models.**
  - codex-M's criterion: a different observable that makes a named part of the estimate accessible.
  - My criterion now (ARGUED): the observable must come with an upper-bound source other than the three in §6; it must keep the label (not cancel it, not be an identity); and its constants must not be of size exp(S_0 r^4).
  - No candidate on file meets either criterion after this wave. So in practice we agree on this wave. The criteria differ for the next proposal.
- **ND3. Another crux round on the current models.** codex-M reserves the crux for "a genuinely newer top model". I agree. The owner's rule "free slots go to the crux" pulls the other way. This is OD3.
- **ND4. Whether the next crux text should prefer a family.** The October family has the checked consumer (row 2245, checked by rows 2260 and 2274). On SA, row 2214 states a consumer (its Offset theorem); its row records no check by another model. The SA family has the anchor, the count and Theorem N. I keep both families open in the brief and say which consumer each would use. I record this as a minor open point, not a dispute.

## 5. Line accounting
The kill kinds are my proposals. The lead labels them.

| Line | Rows | State after this wave | Proposed label / next |
|---|---|---|---|
| Consumers (full and neutral seed) | 2245, 2260, 2274; 2279-2281, 2289, 2297 | Hold | Done |
| Direct one-box entrance (crux) | 2243, 2259, 2261, 2262, 2282, 2283, 2298 | Repair round failed and checked (2310, 2311) | Closed (13 (g)). Crux on file for new top models |
| Weak-side wall carry | 2246, 2268, 2275, 2294, 2303, 2308, 2312, 2317, 2318, 2314 | Decrement to beta^{1/15} checked (2212 (7) by 2318; 2312 (2) by 2317); (9) open | Hold. No exit |
| Spatial trace on odd cubes | 2319 (with codex-M's derivation) | Theorem N proved; zero-momentum excess = zero-momentum gap | Park (13 (d) for the open step). Reopen only on ND2's criterion |
| Cylinder fold on SA | 2309 | Open step = excited trace + o(1) | Park (unchanged) |
| October pressure anchor | 2313, 2320 | Gaussian first step paid; interacting excess, later steps and final integral open | Closed by 13 (c) unless a repair is chosen; last failure K3-like; off path |
| Aspect shortening | 2265, 2291, 2301, 2315, 2321 | One-bit reduction checked (2321); fusion only at beta <= 2^{-20} | Closed (13 (g): failed repair round) |
| Ultraviolet anchor; slow-level count | 2299, 2306; 2300, 2307 | Proved and checked | Done. Holds at every side; constant exp(S_0 r^4) |
| Exit from stiffness | 2072, 2240, 2241, 2252, 2254, 2263 | Theorem K checked; homogeneous exit = neutral gap | Ended |
| Field contacts | 2296, 2304, 2305, 2316 | Off the T0 path | Park |
| Height-two current | 2314 | Variance bounded, not shown to vanish | Park with the carry |

## 6. The shape of the problem, as this wave leaves it
- **Existence and reconstruction** are in hand on the OS domain, modulo the releases' own audits. The consumers turn a seed at one physical size into a gapped theory.
- **The seed** is one inequality on unnormalized Wilson partition functions at a fixed physical side, uniformly in the cutoff. Its two parts (my Phase M §6):
  - (a) no level approaches the vacuum on the r-cube. After 2319, on an odd cube only zero-momentum levels remain in question.
  - (b) the levels are high enough, with multiplicities controlled. This is the gap. Maxwell has (a) and fails (b).
- **Where the record's upper bounds come from (ARGUED, my synthesis of 2319 §4.3, 2320 (13) and 2306 C7).** The seed is an upper bound on the excited trace, equivalently a lower bound on Z((2D)^4) against Z(D^4)^16. The record has three sources of such bounds:
  1. convergent expansions: Kotecky-Preiss at the strong end; the release RG, the wall carry and the first October step at the weak end;
  2. variational gluing (Jensen or interpolation between cut and joined geometries). It pays the seam: 2320 (13) is of order D^3 log^2 D;
  3. the anchor's trace bound, which is extensive (S_0 r^4).
  Reflection positivity, chessboard estimates and Cauchy-Schwarz bound the excess from below (2319 §4.3). Identities restate it. So every method sees one end or restates the trace. A route through the band must name a fourth source of upper bounds, and it must work at order-one coupling. This is a reading, not a theorem. It is a test for the next proposal, not a must-avoid.
- **The two halves of the open step at physical size** are, in the record's terms:
  - charged: a lower bound on twisted partition functions (row 1161 (13), the sublinear elementary twist cost; 2319 §4.3);
  - neutral: the neutral gap on the physical boxes (row 2252 (9), checked by 2263).
- **The 2D analogue** crossed its band with a worst-case pinned-cell stiffness class. In 4D SU(2) that class fails (row 1011, B and B'). Typical-field forms meet Theorem K. This is unchanged.

## 7. Next probes
`index.md` gives the order, the provider and the output path. There is one brief.

1. **crux (Either; only on a top model that has not run it).**
  - The crux, updated for this wave: prove E(r) or N(r) on one family, in any style, or give the first unproved step.
  - It replaces `../M-opus/brief-crux.txt`, `../L-opus/brief-crux.txt` and arm 2b of `../K-opus/brief-crossover.txt`. Do not run the old texts.
  - Changes from the Phase M text:
    - the wall decrement is now checked (2318);
    - 2319, 2320 and 2321 enter as found results;
    - Theorem N enters as a found result, with its provenance;
    - two entries under "unchecked; you may challenge": the shifted/unshifted ratio cancels a translation-invariant label (2319 R-A), and RP-type inequalities bound the excess from below only (2319 §4.3);
    - the deep-ultraviolet sentence is corrected (§2.5);
    - task 3 now excludes a lemma only at nonzero spatial momentum, a lemma only at beta below a fixed small constant, and an identity;
    - test T7 adds the translation-invariant label;
    - the consumer for each family is named;
    - the deliverable asks where each upper bound comes from.
  - **Which models qualify.** The current top models of both providers have run the crux or its box form about three times each (Anthropic: 2259, 2262, 2283; OpenAI: 2243, 2261, 2282, 2298). A top model of a third provider qualifies; Carbon could run it when its quota allows. Claude Opus 5.5 has written many committee probes but no crux row. Whether it counts as a top model for this rule is the lead's and the owner's call.

**Why no other probe on the current models (ARGUED).**
- Each candidate I could write fails the worth-doing test. It would do one of these:
  - restate the trace at physical size: a zero-momentum estimate on the cube, the neutral-seed brief, the cylinder's (4), FUS;
  - carry without an exit: the (9) attack, the height-two variance;
  - pay a term at one end: the October interacting excess I, the 2212 constant C_W, a check of 2309 (3).
- None names a fourth source of upper bounds (§6).
- Both Phase M plans' own decision rules now stop every line that ran (N-C2).

**Not briefed:**
- codex-K `brief-neutral-seed.txt` (ND1).
- A further spatial-trace attempt on the zero-momentum excess (codex-M rule 2).
- The October interacting excess, later steps and final integral (2320).
- A repair of the October anchor line or of aspect shortening.
- The (9) attack, C_W, and checks of 2309, 2313, 2314, 2316, 2320 and 2321's own new results. Nothing builds on them next, so rule 12 (a) asks for none.
- A check of Theorem N. Nothing builds on it next. If a crux output uses it, the check of that output covers it.
- More literature inventories (the daily arXiv scan covers new papers); the effective-action KP line and bare-beta increments (owner-set).

**Decision rules:**
- **If the crux returns a proof of E(r) or N(r):** run a targeted check by another provider at once, naming the load-bearing steps. Nothing builds on it before the check passes.
- **If it returns a lemma at a named coupling or scale in the band, uniform in the cutoff, that bears on the zero-momentum or collective term and is not already paid:** check it with the other provider; then brief its iteration with T1-T8 kept.
- **If it names a new source of upper bounds on the excited trace (§6) without a full lemma:** brief that source once on a model of the other provider, with the label and Maxwell controls first.
- **If it returns an obstruction to a style:** list it as "unchecked; you may challenge" in the next crux text. Check it only if a brief would steer by it (rule 12 (g)).
- **If it returns no such result:** keep the brief for the next new model. Do not re-brief it on the same model.
- **If the owner reopens the crux on the current models (OD3):** run this brief once per provider, blind to each other. The rules above apply.

## 8. Owner decisions (not probes)
- **OD1. N(r) as the team's target statement.** Unchanged: accept "E(r) or N(r) on one family". For Wilson SU(2) the two are one problem up to a side factor 2^15 and the open condition (13) (row 2297). No lane should be re-aimed by the choice.
- **OD2. codex-K's neutral-seed brief.** Do not run it on the current models (ND1).
- **OD3. Another crux round on the current models.** Rule 13 (g) says no. My recommendation: no. If the owner wants the free slots used anyway, run `brief-crux.txt` once per provider, blind. I do not expect a different outcome.
- **OD4. Weak-side work in parallel (2026-12-05).** The carry now has its checked polynomial step. Hold it there (N-C6).
- **OD5. The effective-action KP retarget.** Unchanged from Phases L and M: the committee's evidence (row 2197, Carbon) is that entry contains the whole crossover.
- **OD6 (new). Whether the bake-off continues on the current models.** Both Phase M plans' own rules have stopped every line they ran. A further phase on the current models will choose among restatements unless someone names a fourth upper-bound source (§6). I recommend pausing proof probes on the current models until a new top model returns the crux, or until a proposal meets the ND2 criterion.

## 9. Charter answers (updated)
- **Shape.** SU(2) existence on the OS domain is in hand from the releases. A seed at one physical size, an inequality on unnormalized Wilson partition functions, gives the gap through checked consumers. The band is the whole problem.
- **Essential difficulty.** At physical size the coupling is of order one. The quantity to bound is an excited trace that normalized observables cannot see. The available upper-bound tools work only where an expansion converges, or pay a seam (§6).
- **Routes.** One route: a cutoff-uniform upper bound on the zero-momentum, all-sector trace at physical size, from a source that reads a 4D SU(2) Wilson fact. U(1), twins, Maxwell, spectators and labels must lack that fact. The weak carry and the strong expansion are its two ends.
- **First steps.** Record the closures of §5. Hold the updated crux brief for new top models. Settle OD1-OD6.
- **Early signs that a route is wrong:**
  - it passes U(1), 5D SU(2), a twin, Maxwell, the spectator or a label;
  - it bounds a normalized or observed quantity, or a ratio that cancels the label;
  - it bounds only nonzero spatial momentum;
  - it works only below beta about 0.8, only above inverse coupling 2^1600, at widths below a power of beta, or on boxes of vanishing physical size;
  - its upper bound comes from reflection positivity, chessboard or Cauchy-Schwarz;
  - its open step is the trace at physical size, restated.
- **What not to spend effort on:** the closed and parked lines of §5; physical-box restatements on SA or October; the carry without an exit; scheme matching and the October anchor; field contacts beyond the OS domain; bare-beta increments; more readings.

## 10. Not checked in this synthesis
- I re-derived no proof in full. I read 2319, 2320 and 2321 in full, and 2318 in part (§0).
- I re-derived 2319's Lemma 4 while reading. I am the same provider as its author.
- §6's "three sources" is my reading of the record. It is ARGUED, not proved. A source I have missed would void it.
- My reading of 2319 §2 as a cross-provider check of codex-M's derivation is ARGUED. The lead labels checks.
- The kill kinds are my proposals.
- I did not read codex-N.
