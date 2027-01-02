## 1. Lines worth reopening, best first

**Answer: none of the lines in rows 1924 to 2440 is worth a long run for the gap.**

I looked for a line with a next step that is precise and untried, that acts at the calibrated couplings (beta_K goes to
infinity) and at the physical length scale, and that is not the seed under another name. I found none. Every line in
this part that got near the crux ends in one of four places:

1. **The seed itself**, or its neutral or electric half: rows 2203, 2211, 2214, 2252, 2259, 2262, 2271, 2281, 2288,
   2319, 2330, 2417, 2431, 2437 and others in the table. Several of these are good theorems about the seed
   (weaker constants, fewer boxes, nonzero momenta removed). None names a way to prove it.
2. **An ultraviolet estimate.** The checked anchor (rows 2299 and 2306) already bounds Phi_2 at every fixed
   physical size, so more ultraviolet work does not move the crux. Lines that were waiting for the anchor
   (2262, 2282, 2283, 2300) got it, and what they need next is the seed.
3. **A statement at one fixed bare coupling** near 1. The calibrated couplings leave every bounded interval.
4. **An explicit but astronomically weak coupling** (rows 2189, 2423, 2425).

The record reaches the same conclusion twice on its own. A sweep for repairs on 3 December (rows 2123A to 2125R)
found nothing in rows 1924 to 2091, and the two repairs it launched elsewhere failed (2124, 2126). A committee member on
12 December wrote "no route on file makes gap progress likely" (log row 2436).

**A warning about the log.** Two steps that look open in my rows and in `library/` were in fact done later, in the
large run folders of rows 2453 and 2456, and no log row says so. I had both on my list until I read those folders. Section
1.2 lists every such case I found. Anyone who reopens a line of this part should search those two folders first.

What is left is one small calculation and two open inequalities. They are in 1.1, best first. I do not recommend a long
run on any of them. The one thing here I would pay for is a check, not a reopening: a result of row 2456 that nobody has looked at. It would
turn the seed into a question about a single function and close several lines of this part (end of 1.2).

### 1.1 What is still open and precise

**Item 1. The flux inequality (FU-B): torus twist against a slab with flat walls.** Rows 2241, 2254, 2257, 2264, 2277, 2292.

- *Statement.* On the torus of side P, the ratio Z(one electric twist)/Z(no twist) is at least the same ratio
  on the slab of height P/m with flat walls, for some divisor m of P (`cmteh-fluxbridge-opus.md` L195–200). It would turn a
  small wall stiffness at one physical size into the electric half of the seed.
- *Proved.* For Z_2 and U(1) at every coupling and size (row 2257, Theorem A). For SU(2) only at very small and
  very large beta at fixed P (row 2292, table 6.3). The termwise version and the pointwise version are false
  (rows 2264 and 2277).
- *Why it stopped.* No Ginibre inequality for SU(2) (`cmteh-fluxbridge-opus.md` L182–186); the duplication lemma
  behind it is proved false on 4^4 (`cmtej-flux-average.md` L209). Then the committee moved to the one-side seed
  E(r). The integrated inequality was neither proved nor refuted (`cmtej-flux-average.md` L203: "No counterexample
  was found or built"). Nobody took it up later, in the log, in `library/` or in the run folders.
- *Test.* TTT2
- *Next step.* None that is new. The last note names what is missing: a bound on the difference of two centre-projected sums that keeps its sign and
  uses the disorder of the SO(3) part of the true law (`cmtej-flux-average.md` L252). It gives no way to get one, and I did not find one. The notes show why
  an argument slice by slice or term by term fails. A new web search found no published inequality of this kind for SU(2). The nearest result treats a simplified model at zero
  coupling ([Abdesselam 2022](https://arxiv.org/abs/2207.07603)).
- *What a proof would give.* Smallness of the electric half, once the wall stiffness H of one homogeneous
  cube falls below a small constant at one physical size on infinitely many cutoffs. Still missing then: that
  fall of H, which is as hard as confinement, and the whole neutral half. By row 2281 a neutral seed at a short
  period would give a gap without the electric half.

**Item 2. The second induced law at y = 2^(2^41).** Rows 2189, 2389, 2404, 2423, 2425, 2427, 2428. Weeks of computation. It
could be started today, but it is not a route to the gap.

- *Proved.* The first block step lowers the long-wavelength stiffness by at least 344716/10^6, uniformly in the volume
  (`cmtew-block-sign.md` L7131; `cmtew-block-sign-check-fable.md` L461, conditional on row 2389).
- *Why it stopped.* It was not refuted; no later row was given to it. The next committee report advised against "a long sequence
  of perturbative sign checks without an exit estimate" (`../ym4d-cmtex-slab-check/codex-X-report.md` L193 and L215). I agree.
- *Next step, in this order.* (a) Bound the remainder beyond one loop for the law after one step, as row 2389 did for
  the first step; no such bound exists (`cmtew-block-guide.md` L760, L818). (b) Certify that the one-loop part is negative. The guide
  value is -0.503 +- 0.012 (`cmtew-block-guide.md` L741). The first step alone took 168,007 kernel receipts
  (`cmtew-block-sign.md` L1012).
- *What success would give.* One more step at an explicit weak coupling. A usable weak endpoint needs all
  steps with one uniform bound, that is, a small-field and large-field construction with explicit constants. Still
  missing after that: the whole crossover, and the seed.

**Item 3. Wall running past every power of beta, inequality (9) of row 2312.** Rows 2298, 2312, 2317.

- *Proved.* The wall stiffness falls by g_1 log(r/p) + O(1) from height p = beta^(1/30) to about
  r = beta^(1/15) for the interacting Wilson measure (`cmtel-wallrunning.md` L258; checked in
  `cmtel-checkwallrunning-opus.md` L311, conditional on the one-wall coefficient of row 2212, which row 2318 then checked,
  `cmtem-slab-logarithm.md` L382 and L409). Row 2453 later claimed more, author only: the stiffness equals beta plus its
  Gaussian correction up to a power of 1/beta, for every width and every height up to beta^theta, with theta not computed
  (B53 L6504, Theorem 128).
- *Why it stopped.* The committee phases were paused (`cmtes-owner-decisions-neon.md` L7–16 and L50). A pause is not an obstruction.
- *The open step.* (9), a lower bound -C(1 + log s)^2/b^2 on the mixed response at s = exp(sqrt(beta))
  (`cmtel-wallrunning.md` L183). The one method on file fails there (equation (11)). The check says a proof needs multiscale
  control of the covariance, that is, a construction of Balaban's kind with walls added. Row 2456 adds that at this height a
  wall column has left the small-field range, so one would need the response of the blocked law and then have to show what
  that measures (T56 L5864). That is a large ultraviolet project, not a next step.
- *What a proof would give.* Asymptotic freedom of one wall response up to log height sqrt(beta). The physical scale
  is at log height about beta/g_1. For another observable, a covariance of two plaquette smears, the running is already on
  file down to a small fixed physical scale (row 2061, citing the published construction; `gap-scalelock-astra62.md` L246). So (9)
  would add an observable, not a new range. Still missing: the crossover, the exit (Item 1) and the neutral half.

### 1.2 Steps left open in this part and done later

Most of these are in run folders outside `library/`. Unless the last column says otherwise, they are the author's own claims, from
one model, with no check by another. I read the statements and their stated inputs, not the full proofs.

| My rows | What was left open | Where it was done | Status and effect |
|---|---|---|---|
| 2346, 2347, 2349, 2351 | The floor clauses for the sparse grid of inserted links, condition (P), then bound (14) and limit (13). A new choice of the table would repair it (`cmteu-check-cut-hulls.md` L98–102, L155) | T56 L4695–4930: the new choice is made there; (229) is (14), (230) gives (13) | Author only. The note adds that a multiplier on a winding loop can be invisible to this observable (L4926), so the limit does not reach the seed. Nothing left to do here |
| 2275, 2294, 2303, 2308, 2314 | One-loop drop of the stiffness between heights 2 and 128 at width exp(sqrt(beta)); the variance of the wall current in (15) of row 2314 | B53 L5746–6417 (Theorems 110 and 120, Corollaries 121 and 125), every width; again by another method in T56 L5208–5877 | Author only: the same model in two separate runs. Fixed heights, so ultraviolet |
| 2212, 2226 | The same drop on cubes and at bounded aspect; a height that starts at one | B53 L6874 and L8021 (Theorems 134 and 171): all 1 <= d, 64 d <= H <= beta^theta, width at least H | Author only. "It gives no rule yet for restarting the comparison at a reduced coupling" (L6905) |
| 2061, 2065, 2070, 2075, 2079, 2081, 2193, 2220, 2233; leaves M2a and M2b of row 2048 | Whether the pressure at a fixed physical side has a limit as the cutoff is removed, and its link to a Wilson length | T56 L9031–9141, equation (483): one limiting curve U for the subtracted log partition function, along all large couplings, one change of units apart | Author only. It has no rate, so it gives neither (J) of row 2075 nor (10) of row 2079, where the side may grow like a power of the inverse mesh. No line can use (10) today: it needs an exit at a growing side |
| 2202, 2227, 2242, 2250, 2313, 2320, 2323, 2324 | Tuning and pressure anchor of the October family, and whether a seed on one family gives it on the other | For the November release with its witness chosen again: B53 L8990 and L9025 (Theorems 210 and 212). For the October family: T56 L8433–8520. Seed on one family against seed on the other: T56 L9142–9238 | The first was re-derived by a second model (row 2469, `check-witness-reselection-carbon.md` L145–148); its edited Lean files were never compiled (row 2471). The other two are author only. (494) says that the seed on either family, and the seed at all large couplings, are the same statement: Psi(r) <= 1/100 for some r, with Psi(r) = 16 U(r) - U(2r) |
| 2261, 2295, 2300, 2319 | A first gap on a fixed physical box that does not close as the cutoff is removed | B53 L16541 (Theorem 475), simply connected groups, all boxes with sides in a bounded range; T56 L8468 and L9963 | Author only. The gap is positive but not large, and it may shrink as the box grows, so this is not the seed |
| 2279, 2280, 2281, 2297 | What a neutral seed gives | T63 L6265, L6380, L7905; also `_astra-thread/research/mass-gap/ym4d-20261215/followup/joint9.md`, at one fixed coupling: a neutral excited trace of at most 1/4 at a sufficiently short time passes to all larger cubes | Author only. A neutral seed gives a gap in every phase, also with an explicit tolerance. Better consumers; the seed stays open |
| 2350 | Node B, a crossover of bounded width in the coupling | (483) above | If (483) is right, lowering the coupling on a fixed lattice is the same as enlarging the box, so node B is the seed at another size |
| 2186, 2187, 2188 | The strong endpoint 0.816009490 | Row 2486, checked in row 2496: 0.8165 for even periods from 10^9 on. T56 L24345–24530: 0.8245 for even periods from 26 on | The first is checked, the second author only. Fixed bare coupling |
| 2194, 2195, 2197 | A larger class of effective actions at the strong end | T56 L24540 and L25041 | Author only. General extra terms may have total size 10^-11 per site; one adjoint coupling up to 1/64 is allowed (L24546–24550, L25055–25058). Still no way to enter the class from weak coupling |

**One cheap thing that is not a reopening.** The record has no check of (483) or (494), and no log row mentions them. If they hold,
several lines of this part close for good, and the seed question becomes one question about one function: is
Psi(r) <= 1/100 for some r?

I read the argument for this review (T56 L7416–7458, L8619–9296). Given its stated inputs, I found no gap in the step to (483), or in the step from
(483), (491) and (439) to (494). The method: stop two runs a fixed number of steps before the end, compare both with the same cold law there, and use two
block sides whose logarithms have an irrational ratio to exclude a periodic dependence on the mesh. I did not check the estimate that carries
it, (463) with (474): a change of the action with zero curvature form moves the later couplings by at most C B^(-1/2), where B is the coupling at which
the change is made. That estimate uses the one-step statements of the Sussman–Alpoge release for starting densities other than Wilson's. The record
quotes the main one with the generality needed (`prior/sa-ym4-lean-a1-opus.md` L74), but the release itself is not in this folder. A check by
another model should start at (463)–(474). It would not bring the gap nearer.

### 1.3 Fixed bare coupling only

A better strong-coupling number has no consumer on the calibrated family, because beta_K leaves every bounded
interval. If such a number is wanted for itself, these lines have a live step:

| Rows | Next step | Where |
|---|---|---|
| 2186–2188 | First have the claim 0.8245 checked (T56 L24345–24530). The three pieces named when the line stopped aimed at less: the E-85 remainder, the finite prices for K <= 15000, and a base price that is not of the chain form. Another direction is named and untried: turn the four-link contraction test of row 2110, which passes below 0.8610, into a convergent expansion (the test is necessary, not sufficient) | `gap-walk85d-astra62.md` L9; `gap-walk85b-fable.md` L176 |
| 2127, 2140 | Domain monotonicity of the even-site gas, input (DM). Proved for two face-sharing cubes. The first cell where that proof stops, a face with all four of its cubes, passes too (test T4). Next: a proof for arbitrary subdomains, or the smallest cell with two such seams as the next place to look for a failure. A finite box that dominates every subdomain is missing as well. With both, the question at beta = 1 comes down to one finite computation near beta = 37/20 | `gap-crux-fable-2127.md` L112; `gap-ineq-search-astra62.md` L72–93 and L283 |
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
| 2241 | "No stiffness hypothesis can give the exit" | Scope too wide; the check 2254 limited it to profile-wide bounds | The homogeneous exit is Item 1 |
| 2048 | Neutral purity "retired as a target" | Check 2059 called this unjustified | Later neutral rows (2203 to 2437) did use it, and it is the seed |
| 2055, 2056 | Calibrated drift chain left when the target was retired | Plan change | Its input (F) is asked for every pair of end slices and already fails in the guide for slab length 1; the form for typical ends is the crux (row 2033) |
| 2216, 2322 | Local stress parked "for current models" (`cmteq-owner-decisions-neon.md`, Q2) | Decided by a consultation under the repair-round rule, now retired. The reasons it gives hold: the covariance of the retained links is unpaid, and inverse moments of one field allow spectrum down to zero | Taken up again in rows 2498 to 2582 (part a) |
| 2281, 2297 | The brief on the one-cube neutral seed N(r) was held as out of date (same note, Q1) | No updated brief was ever written | N(r) follows from the seed at a smaller side and gives it back, or else an unphysical magnetic branch (`cmtej-neutralprop.md`, section 12). The attack in the held brief meets the low-energy complement of rows 2309 and 2336 |
| 2313, 2320, 2323, 2324 | October pressure anchor: repair declined (same note, Q2) | The repair-round rule | Done later (1.2): for the November release with its witness chosen again, re-derived by a second model (row 2469); for the October family by another method, author only. The SA family had its anchor already (2299, 2306) |
| 2325–2329 | Cut inequality (C) closed "by owner decision" (same note, Q3) | For the Wilson weight (C) is undecided, not refuted | The open part is stronger than the seed |
| 2358, briefs 3 to 6 | A Lean proof that the October seed gives a gap, and the step from seed to gap for every compact simple group: "hardening waits until the whole proof exists" (`cmtev-owner-decisions-neon.md`, Q2) | Nothing | They would complete a proof, not bring one nearer. The all-group step is proved on paper but unchecked (`gap-phi-engine-astra62.md` L48; `cmte-contraction-opus.md` L27) |
| 2411 | 122 owed reviews cut to 0 | Read log lines only | The items in my rows (K28 to K89) are judged one by one in section 3. What they leave open is at fixed coupling, at the weak end, or the seed itself |

*Weaker models.* Three stops began with runs by Gemini models: 2105, 2110 and 2121, all at fixed coupling. The first two were
followed up by another model and the third is killed by a finite number. Three rows record decisions taken from one consultation of a Gemini
model: 2337, 2340 and 2358. Each line they stopped is judged above. No stop at the crux rests only on a weaker model.
