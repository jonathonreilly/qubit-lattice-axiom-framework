## 1. Lines worth reopening, best first

**Answer: none of the lines in rows 1924 to 2440 is worth a long run for the gap.**

I looked for a line with a next step that is precise and untried, that acts at the calibrated couplings (beta_K goes to
infinity) and at the physical length scale, and that is not the seed under another name. I found none. The nearest
are three open inequalities (1.2); two of them live at lengths far below the physical scale, and the third has no
known method. Every line in this part that got near the crux ends in one of four places:

1. **The seed itself**, or its neutral or electric half: rows 2203, 2211, 2214, 2252, 2259, 2262, 2271, 2281, 2288,
   2319, 2330, 2417, 2431, 2437 and others in the table. Several of these are good theorems about the seed
   (weaker constants, fewer boxes, nonzero momenta removed). None names a way to prove it.
2. **An ultraviolet estimate.** The checked anchor (rows 2299 and 2306) already bounds Phi_2 at every fixed
   physical size, so more ultraviolet work does not move the crux. Lines that were waiting for the anchor
   (2262, 2282, 2283, 2300) got it, and what they need next is the seed. One ultraviolet statement would still
   help: the two-cutoff comparison (10) of row 2079 would let the infrared input hold at a side that grows with
   the cutoff. It has no use until somebody has such an input, and six rounds did not prove it.
3. **A statement at one fixed bare coupling** near 1. The calibrated couplings leave every bounded interval.
4. **An explicit but astronomically weak coupling** (rows 2189, 2423, 2425).

The record reaches the same conclusion twice on its own. A sweep for repairs on 3 December (rows 2123A to 2125R)
found nothing in rows 1924 to 2091, and the two repairs it launched elsewhere failed (2124, 2126). A committee member on
12 December wrote "no route on file makes gap progress likely" (log row 2436).

Some stops were wrong in form: a budget stop, a two-round stop, a pause, a plan change, a wrong constant, a
scope stated too widely. They are listed in 1.4. In each case the blocked step was done by a later
row, or fails a test in section 2, or is one of the small items below.

### 1.1 Two small steps that could be started today (not routes to the gap)

**S1. Choose the parameter table again so that condition (P) holds.** Rows 2346, 2347, 2349, 2351. Days, not weeks.

- *Proved.* Decay of the interaction between two inserted Haar links for the restricted sum, and the
  implication from (P) to the full bound (14) (`cmteu-check-cut-hulls.md` L160).
- *Why it stopped.* Two clauses of the construction, chain_tail and log_powers, are not exported for the table that
  was fixed in row 2338 (`cmteu-check-cut-hulls.md` L98–101). Then the committee was paused.
- *Next step.* Repeat the selections of rows 2338 and 2346 with one more requirement,
  Q_F(T, y): for all x >= y, FloorConditions(2^40 L + 4 n_0 + 2^17, 1, x). The check lists this rerun as not done (L102,
  L155).
- *Why the stop does not kill it.* The gap concerns one table that was already fixed. The new requirement only asks for y
  large, with a bound that depends on T alone, so it can be added to the other "y large enough" conditions
  without a circle. I checked this on the text (L102), not in Lean.
- *What success would give.* The limit (13) for the sparse grid of inserted links at high cutoffs. The note proves that
  this observable does not see a multiplier on a winding loop (`cmteu-cut-hulls.md`, "Scope of the sparse
  observable"), so it does not reach the seed. Still missing: the seed.

**S2. The second induced law at y = 2^(2^41).** Rows 2189, 2389, 2404, 2423, 2425, 2427, 2428. Weeks of computation.

- *Proved.* The first block step lowers the long-wavelength stiffness by at least 344716/10^6, uniformly in the volume
  (`cmtew-block-sign.md` L7131; `cmtew-block-sign-check-fable.md` L461, conditional on row 2389).
- *Why it stopped.* It was not refuted; no later row was given to it.
- *Next step, in this order.* (a) Bound the remainder beyond one loop for the law after one step, as row 2389 did for
  the first step; no such bound exists (`cmtew-block-guide.md` L760, L818). (b) Certify that the one-loop part is negative. The guide
  value is -0.503 +- 0.012 (`cmtew-block-guide.md` L741). The first step alone took 168,007 kernel receipts
  (`cmtew-block-sign.md` L1012).
- *What success would give.* One more step at an explicit weak coupling. A usable weak endpoint needs all
  steps with one uniform bound, that is, a small-field and large-field construction with explicit constants. Still
  missing after that: the whole crossover, and the seed.

### 1.2 Three open inequalities (keep parked)

These are precise and nobody has settled them. For P1 and P2 neither I nor the record can name a first proof step. For P3 the
record names a kind of proof that nobody tried, but the result would sit at the ultraviolet end. I do not recommend a
long run on any of them.

**P1. Torus twist against flat-wall slab, inequality (FU-B).** Rows 2241, 2254, 2257, 2264, 2277, 2292.

- *Statement.* On the torus of side P, the ratio Z(one electric twist)/Z(no twist) is at least the same ratio
  on the slab of height P/m with flat walls, for some divisor m of P (`cmteh-fluxbridge-opus.md` L195–200). It would turn a
  small wall stiffness at one physical size into the electric half of the seed.
- *Proved.* For Z_2 and U(1) at every coupling and size (row 2257, Theorem A). For SU(2) only at very small and
  very large beta at fixed P (row 2292, table 6.3). The termwise version and the pointwise version are false
  (rows 2264 and 2277).
- *Why it stopped.* No Ginibre inequality for SU(2) (`cmteh-fluxbridge-opus.md` L182–186); the duplication lemma
  behind it is proved false on 4^4 (`cmtej-flux-average.md` L209). Then the committee moved to the one-side seed
  E(r). The integrated inequality was neither proved nor refuted (`cmtej-flux-average.md` L203: "No counterexample
  was found or built").
- *Test.* TTT2
- *What a proof would give.* Smallness of the electric half, once the wall stiffness H of one homogeneous
  cube falls below a small constant at one physical size on infinitely many cutoffs. Still missing then: that
  fall of H, which is as hard as confinement, and the whole neutral half. By row 2281 a neutral seed at a short
  period would give a gap without the electric half.

**P2. Wall running past every power of beta, inequality (9) of row 2312.** Rows 2298, 2312, 2317.

- *Proved.* The wall stiffness falls by g_1 log(r/p) + O(1) from height p = beta^(1/30) to about
  r = beta^(1/15) for the interacting Wilson measure (`cmtel-wallrunning.md` L258; checked in
  `cmtel-checkwallrunning-opus.md` L311, conditional on the one-wall coefficient of row 2212, which row 2318 then checked,
  `cmtem-slab-logarithm.md` L382 and L409).
- *Why it stopped.* The committee phases were paused (`cmtes-owner-decisions-neon.md` L7–16 and L50). No row after 2317
  took it up. A pause is not an obstruction.
- *The open step.* (9), a lower bound -C(1 + log s)^2/b^2 on the mixed response at s = exp(sqrt(beta))
  (`cmtel-wallrunning.md` L183). The one method on file fails there (equation (11)). The check says a proof needs multiscale
  control of the covariance, that is, a construction of Balaban's kind with walls added. That is a large ultraviolet project,
  not a next step. The "cheaper intermediate test" that the check names (`cmtel-checkwallrunning-opus.md`
  L306–308) covers only s^15 (log b)^3/b -> 0. That is the range where the running is already proved, so it
  adds no new height. I would not spend a run on it.
- *What a proof would give.* Asymptotic freedom of one wall response up to log height sqrt(beta). The physical scale
  is at log height about beta/g_1. For another observable, a covariance of two plaquette smears, the running is already on
  file down to a small fixed physical scale (row 2061, citing the published construction; `gap-scalelock-astra62.md` L246). So (9)
  would add an observable, not a new range. Still missing: the crossover, the exit (P1) and the neutral half.

**P3. One-loop drop of the stiffness on very wide slabs, the wall variance in (15) of row 2314.** Rows 2275, 2294, 2303,
2308, 2314.

- *Statement.* On the slab of height 2 and width n = ceil(exp(sqrt(beta))), the variance per site of the remaining wall
  current, (2/V) Var R_m, tends to zero (`cmtel-wall-current.md` L292). With the same at height 128 it gives
  H_2 - H_128 = F_2 - F_128 up to 1/50, where F_h is the explicit Gaussian correction (`cmtej-signed-stiffness.md` L15, L202).
- *Proved.* The comparison for widths with n^3 at most a constant times beta (row 2275). At width exp(sqrt(beta)): the
  sub-Gaussian tail of the wall field at height 2 (row 2303, checked in 2308), and a bound on the variance by a constant of about 354
  where 1/50 is needed (`cmtel-wall-current.md` L231, L286).
- *Why it stopped.* No obstruction is recorded. No row after 2314 took it up, and the log gives no reason.
- *The step nobody tried.* At fixed height the wall field behaves like a three-dimensional O(4) field at low temperature,
  coupled to gapped interior links. Its coupling grows with the length scale, so the errors of a blocking argument
  should shrink geometrically (`cmtej-signed-stiffness.md` L126, argued there, not proved). The first task is to decide whether
  the published low-temperature analyses of the three-dimensional N-vector model (Balaban; Giuliani and Ott) can bound
  the sum of the current covariances. The note says this was not examined. The record's one remark on it is a warning: the Giuliani-Ott
  remainder is uniform in position and does not control a spatial sum (`cmtei-widestiffness-astra62.md` L413).
- *Test by scaling (ARGUED).* The correction from scale L is of order h/(beta L), which sums to order h/beta. So the statement
  is expected to be true. Its U(1) analogue is already proved at this width (`cmtej-signed-stiffness.md` L134), so it
  does not separate SU(2) from a gapless theory.
- *What a proof would give.* One step of the one-loop running, between two fixed heights, on slabs that are very wide but far smaller
  than the physical scale. It does not iterate to growing heights by itself. Still missing: all that is missing in P2.

### 1.3 Fixed bare coupling only

A better strong-coupling number has no consumer on the calibrated family, because beta_K leaves every bounded
interval. If such a number is wanted for itself, these lines have a live step:

| Rows | Next step | Where |
|---|---|---|
| 2186–2188 | Push the character-polymer endpoint 0.816009490: bring the E-85 remainder below 19/10^6, finish the finite prices for K <= 15000, and find a base price that is not of the chain form. Stopped by the change of target, not by a failure. Another direction is named and untried: turn the four-link contraction test of row 2110, which passes below 0.8610, into a convergent expansion (the test is necessary, not sufficient) | `gap-walk85d-astra62.md` L9; `gap-walk85b-fable.md` L176 |
| 2127, 2140 | Domain monotonicity of the even-site gas, input (DM). Proved for two face-sharing cubes. Next: one cell in which four faces meet along a seam, where the two-cube proof no longer applies. A yes there, and then in general, would supply the missing density bound at beta = 1 | `gap-crux-fable-2127.md` L112; `gap-ineq-search-astra62.md` L72–93 and L283 |
| 2435, 2438, 2439, 2446–2450 | Slice estimate (T) at 17/20: the cumulant bound (E-b), M_E <= 0.01096 | `cmtex-slice.md` L1068; `cmtex-slice-check.md` L366 |
| 2015, 2040 | G-BN at 51/50: the finite certificate (7)–(8), sizes 405 x 405 and 15 x 1125, was never completed | `gap-gbntool-astra62.md` L220–223 |
| 2143, 2145, 2155 | Spectral coherence at beta = 1 with the right threshold 5.364 and a price for the coherent corner alone. The flat-field price on file fails there (test T1) | `gap-o4-repair-fable.md` L98 and "Remarks on scope" (c) |

### 1.4 Stops that were wrong in form, with nothing left to reopen

| Rows | Reason recorded | What is wrong with it | Why there is nothing to reopen |
|---|---|---|---|
| 2105, 2109, 2111 | "ENDS (two rounds, no lemma)" | The two-round rule | Repaired the same day by 2116/2117; led to 0.816 |
| 2121 | Account limit | Budget | Its own criterion already fails in the part that was written |
| 2143, 2145, 2155 | Threshold 5 is not reachable | Wrong constant: the walk test needs only 5.364 at beta = 1 | Test T1: the price on file still fails at beta = 1. What is left is at fixed coupling (1.3) |
| 2192, 2196 | "row 2192's repair is held" while the committees were set up | Change of plan; never released | Test T3: the held repair cannot reach the rate it aims at |
| 2241 | "No stiffness hypothesis can give the exit" | Scope too wide; the check 2254 limited it to profile-wide bounds | The homogeneous exit is P1 |
| 2048 | Neutral purity "retired as a target" | Check 2059 called this unjustified | Later neutral rows (2203 to 2437) did use it, and it is the seed |
| 2055, 2056 | Calibrated drift chain left when the target was retired | Plan change | Its input (F) is asked for every pair of end slices and already fails in the guide for slab length 1; the form for typical ends is the crux (row 2033) |
| 2216, 2322 | Local stress parked "for current models" (`cmteq-owner-decisions-neon.md`, Q2) | Decided by a consultation under the repair-round rule, now retired. The reasons it gives hold: the covariance of the retained links is unpaid, and inverse moments of one field allow spectrum down to zero | Taken up again in rows 2498 to 2582 (part a) |
| 2281, 2297 | The brief on the one-cube neutral seed N(r) was held as out of date (same note, Q1) | No updated brief was ever written | N(r) follows from the seed at a smaller side and gives it back, or else an unphysical magnetic branch (`cmtej-neutralprop.md`, section 12). The attack in the held brief meets the low-energy complement of rows 2309 and 2336 |
| 2313, 2320, 2323, 2324 | October pressure anchor: repair declined (same note, Q2) | The repair-round rule | The open estimate pays only the finest step, and the other family already has its anchor (2299, 2306) |
| 2325–2329 | Cut inequality (C) closed "by owner decision" (same note, Q3) | For the Wilson weight (C) is undecided, not refuted | The open part is stronger than the seed |
| 2358, briefs 3 to 6 | A Lean proof that the October seed gives a gap, and the step from seed to gap for every compact simple group: "hardening waits until the whole proof exists" (`cmtev-owner-decisions-neon.md`, Q2) | Nothing | They would complete a proof, not bring one nearer. The all-group step is proved on paper but unchecked (`gap-phi-engine-astra62.md` L48; `cmte-contraction-opus.md` L27) |
| 2411 | 122 owed reviews cut to 0 | Read log lines only | The items in my rows (K28 to K89) are judged one by one in section 3. What they leave open is at fixed coupling, at the weak end, or the seed itself |
