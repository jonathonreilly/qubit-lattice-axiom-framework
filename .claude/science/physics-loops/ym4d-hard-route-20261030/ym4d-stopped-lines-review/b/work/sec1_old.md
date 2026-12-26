## 1. Lines worth reopening, best first

**Answer: none of the lines in rows 1924 to 2440 is worth a long run for the gap.**

I looked for a line with a next step that is precise, untried, still meaningful at the calibrated couplings
(beta_K goes to infinity) and not the seed under another name. I found none. Every line in this part that
got near the crux ends in one of four places:

1. **The seed itself**, or its neutral or electric half: rows 2203, 2211, 2214, 2252, 2259, 2271, 2281, 2288,
   2319, 2330, 2417, 2431, 2437 and others in the table. Several of these are good theorems about the seed
   (weaker constants, fewer boxes, nonzero momenta removed). None names a way to prove it.
2. **An ultraviolet estimate.** The checked anchor (rows 2299 and 2306) already bounds Phi_2 at every fixed
   physical size, so more ultraviolet work does not move the crux.
3. **A statement at one fixed bare coupling** near 1. The calibrated couplings leave every bounded interval.
4. **An explicit but astronomically weak coupling** (rows 2189, 2423, 2425).

The record reaches the same conclusion twice on its own. A sweep for repairs on 3 December (rows 2123A to 2125R)
found nothing in rows 1924 to 2091, and the two repairs it launched elsewhere failed (2124, 2126). A committee member on
12 December wrote "no route on file makes gap progress likely" (log row 2436).

Some stops were wrong in form: a budget stop, a two-round stop, a pause, a plan change, a wrong constant, a
scope stated too widely. They are listed in 1.3. In each case the blocked step was either done by a later
row, or killed by a test in section 2, or is one of the small items below.

### 1.1 Small bounded items (not routes to the gap)

These five have a precise next step that nobody tried. I list them because the brief asks for such steps, in
the order I would take them. I would not put a long run on any of them for the sake of the gap.

**S1. Torus twist against flat-wall slab, inequality (FU-B).** Rows 2241, 2254, 2257, 2264, 2277, 2292.

- *Statement.* On the torus of side P, the ratio Z(one electric twist)/Z(no twist) is at least the same ratio
  on the slab of height P/m with flat walls (`cmteh-fluxbridge-opus.md` L195–200). It would turn a small wall
  stiffness at one physical size into the electric half of the seed.
- *Proved.* For Z_2 and U(1) at every coupling and size (row 2257, Theorem A). For SU(2) only at very small and
  very large beta at fixed P (row 2292, table 6.3). The termwise version and the pointwise version are false
  (rows 2264 and 2277).
- *Why it stopped.* No Ginibre inequality for SU(2) (`cmteh-fluxbridge-opus.md` L182–186); the duplication lemma
  behind it is proved false on 4^4 (`cmtej-flux-average.md` L209). Then the committee moved to the one-side seed
  E(r). The integrated inequality was neither proved nor refuted, and no numerical test was run
  (`cmtej-flux-average.md` L203: "No counterexample was found or built").
- *Next step.* A falsifier on small lattices. I ran it: test T2 in section 2. TTT2
- *After that.* I know no proof step for SU(2), and the record names none that is precise
  (`cmtej-flux-average.md` L253). So it stays parked. It should be reopened only by somebody who has a
  replacement for the duplication lemma.
- *What success would give.* Smallness of the electric half, given that the wall stiffness H of one homogeneous
  cube falls below a small constant at one physical size on infinitely many cutoffs. Still missing then: that
  fall of H (as hard as confinement), and the whole neutral half.

**S2. Wall running past every power of beta.** Rows 2312, 2317.

- *Proved.* The wall stiffness falls by g_1 log(r/p) + O(1) from height p = beta^(1/30) to about
  r = beta^(1/15) for the interacting Wilson measure (`cmtel-wallrunning.md`, RESULT line; checked in
  `cmtel-checkwallrunning-opus.md`, conditional on the one-wall coefficient of row 2212, which row 2318 then checked, `cmtem-slab-logarithm.md` L382 and L409).
- *Why it stopped.* The committee phases were paused (`cmtes-owner-decisions-neon.md` L7–16 and L50). No row after 2317
  took it up.
- *Next step.* The check names a cheaper one than the note does: prove inequality (9), I_s(b) >= -C_s/b^2, with
  an explicit polynomial C_s, on the range s^15 (log b)^3/b -> 0, by the same even-density method
  (`cmtel-checkwallrunning-opus.md` L306–308). The full (9), at s = exp(sqrt(beta))
  with C(1 + log s)^2 (`cmtel-wallrunning.md` L183), needs a multiscale argument.
- *Why the stop does not kill it.* A pause is not an obstruction; the one failed method (total variation against
  one Gaussian, equation (11)) is not the method proposed.
- *What success would give.* Asymptotic freedom of one wall response, for the bare Wilson measure, up to log
  height sqrt(beta). The physical scale is at log height about beta/g_1. Still missing: everything from there to
  the crossover, the crossover, the exit (S1) and the neutral half.

**S3. The second induced law at y = 2^(2^41).** Rows 2189, 2389, 2404, 2423, 2425, 2427, 2428.

- *Proved.* The first block step lowers the long-wavelength stiffness by at least 344716/10^6, volume-uniformly
  (`cmtew-block-sign.md` L7131; `cmtew-block-sign-check-fable.md` L461, conditional on row 2389).
- *Why it stopped.* No later row was given to it; it was not refuted.
- *Next step.* The same stiffness estimate for the law after one block step (`cmtew-block-sign-check-fable.md`
  L461). A guide gives about -0.503 +- 0.012 for its order-one part (`cmtew-block-guide.md` L741, L814).
- *What success would give.* One more step at an explicit weak coupling. A usable weak endpoint needs all
  steps with a uniform bound, which is a small-field and large-field construction with explicit constants.
  Even a full weak endpoint leaves the crossover untouched.

**S4. Reselect the parameter table so that condition (P) holds.** Rows 2346, 2347, 2349, 2351.

- *Proved.* Decay of the interaction between two inserted Haar links for the restricted sum, and the
  implication (P) => (14) for the full one (`cmteu-check-cut-hulls.md` L160).
- *Why it stopped.* The two floor clauses chain_tail and log_powers are not exported for the table that was
  fixed in row 2338. That is a bookkeeping fact about one table, not an obstruction.
- *Next step.* Rerun the selections of rows 2338 and 2346 with the added requirement
  Q_F(T, y): for all x >= y, FloorConditions(2^40 L + 4 n_0 + 2^17, 1, x). The check argues that this is
  admissible by `eventually_floor_conditions` (`cmteu-check-cut-hulls.md` L160). The rerun was not done.
- *What success would give.* The sparse-grid pressure limit (13) at high cutoffs. The note itself says that
  this tests only the sparse grid (`cmteu-cut-hulls.md`, "Scope of the sparse observable"). It does not reach
  the seed.

**S5. Sharp plaquette stiffness at an explicit weak coupling.** Row 2192; held in row 2196.

- *Proved (by the author only).* An exact identity for E|v_p|^2, the mean square of the plaquette's vector part, and
  0.8786 <= beta E|v_p|^2 <= 3.364 for beta >= 2^20 on every even torus (`gap-weak-construct-fable.md`, Identity CL and
  Lemma L1). The free value is 3/2.
- *Why it stopped.* All new crux work was put on hold while the committees were set up (log row 2196: "row 2192's
  repair is held"). It was never released, and no later note uses it.
- *Next step.* (S0): |beta E|v_p|^2 - 3/2| <= kappa/beta for all beta >= Y with explicit Y and kappa, on all even tori.
  The proposed way is a second integration by parts on the cubic remainder, whose mean is of order beta^(-2), and
  a lattice Green function cut off at radius R (`gap-weak-construct-fable.md` L118).
- *Main risk.* The bound that should pay the cut-off tail (Theorem TG of row 1955) is proved for one time
  direction in its ground state and only as a limit superior on tori (`gap-gdt-fable.md` L531, L542, L553), while (S0) needs all
  plaquette directions on every torus. Settle that on paper first.
- *What success would give.* One sharp number at the first scale, weak end only. It holds for U(1) too, so it
  cannot distinguish a gap.

### 1.2 Fixed bare coupling only

A better strong-coupling number has no consumer on the calibrated family, because beta_K leaves every bounded
interval. If such a number is wanted for itself, these lines have a live step:

| Rows | Next step | Where |
|---|---|---|
| 2186–2188 | Push the character-polymer endpoint 0.816009490: bring the E-85 remainder below 19/10^6, finish the finite prices for K <= 15000, and find a base price that is not of the chain form. Stopped by the change of target, not by a failure | `gap-walk85d-astra62.md` L9 |
| 2127, 2140 | Domain monotonicity of the even-site gas, input (DM). Proved for two face-sharing cubes. Next: one cell in which four faces meet along a seam, where the two-cube proof no longer applies. A yes there, and then in general, would supply the missing density bound at beta = 1 | `gap-crux-fable-2127.md` L112; `gap-ineq-search-astra62.md` L72–93 and L283 |
| 2435, 2438, 2439, 2446–2450 | Slice estimate (T) at 17/20: the cumulant bound (E-b), M_E <= 0.01096 | `cmtex-slice.md` L1068; `cmtex-slice-check.md` L366 |
| 2015, 2040 | G-BN at 51/50: the finite certificate (7)–(8), sizes 405 x 405 and 15 x 1125, was never completed | `gap-gbntool-astra62.md` L220–223 |
| 2143, 2145, 2155 | Spectral coherence at beta = 1 with the right threshold 5.364 and a price for the coherent corner alone. The flat-field price on file fails there (test T1) | `gap-o4-repair-fable.md` L98 and "Remarks on scope" (c) |

### 1.3 Stops that were wrong in form, with nothing left to reopen

| Rows | Reason recorded | What is wrong with it | Why there is nothing to reopen |
|---|---|---|---|
| 2105, 2109, 2111 | "ENDS (two rounds, no lemma)" | The two-round rule | Repaired the same day by 2116/2117; led to 0.816 |
| 2121 | Account limit | Budget | Its own criterion already fails in the part that was written |
| 2143, 2145, 2155 | Threshold 5 is not reachable | Wrong constant: the walk test needs only 5.364 at beta = 1 | Test T1: the price on file still fails at beta = 1. What is left is at fixed coupling (1.2) |
| 2241 | "No stiffness hypothesis can give the exit" | Scope too wide; the check 2254 limited it to profile-wide bounds | The homogeneous exit is S1 |
| 2048 | Neutral purity "retired as a target" | Check 2059 called this unjustified | Later neutral rows (2203 to 2437) did use it, and it is the seed |
| 2055, 2056 | Calibrated drift chain left when the target was retired | Plan change | Its input (F) is asked for every pair of end slices and already fails in the guide for slab length 1; the form for typical ends is the crux (row 2033) |
| 2216, 2322 | Local stress parked "for current models" (`cmteq-owner-decisions-neon.md`, Q2) | Decided by a consultation under the repair-round rule, now retired. The reasons it gives hold: the covariance of the retained links is unpaid, and inverse moments of one field allow spectrum down to zero | Taken up again in rows 2498 to 2582 (part a) |
| 2281, 2297 | The brief on the one-cube neutral seed N(r) was held as out of date (same note, Q1) | No updated brief was ever written | N(r) follows from the seed at a smaller side and gives it back, or else an unphysical magnetic branch (`cmtej-neutralprop.md`, section 12). The attack in the held brief meets the low-energy complement of rows 2309 and 2336 |
| 2313, 2320, 2323, 2324 | October pressure anchor: repair declined (same note, Q2) | The repair-round rule | The open estimate pays only the finest step, and the other family already has its anchor (2299, 2306) |
| 2325–2329 | Cut inequality (C) closed "by owner decision" (same note, Q3) | For the Wilson weight (C) is undecided, not refuted | The open part is stronger than the seed |
| 2358, briefs 3 to 6 | A Lean proof that the October seed gives a gap, and the step from seed to gap for every compact simple group: "hardening waits until the whole proof exists" (`cmtev-owner-decisions-neon.md`, Q2) | Nothing | They would complete a proof, not bring one nearer. The all-group step is proved on paper but unchecked (`gap-phi-engine-astra62.md` L48; `cmte-contraction-opus.md` L27) |
| 2411 | 122 owed reviews cut to 0 | Read log lines only | The items in my rows (K28 to K89) are judged one by one in section 3. What they leave open is at fixed coupling, at the weak end, or the seed itself |
