## 2. First cheap tests

All numbers here are GUIDE (floating point, one process, code written for this review). Code and raw output
are in `work/t1/`, `work/t2/`, `work/t4/`, `work/t5/`, `work/t7/`, `work/t8/` (remark N4), `work/t9/` (T8), `work/t10/` (T9), `work/t11/` and `work/pass2/R03/` (T10), `work/t12/` (T2, second pass), `work/pass2/calc/` (T11), `work/agentH/`, and for T6 in `work/agentB/`.

### T1. Spectral coherence with the corrected threshold (rows 2143, 2145, 2155): dropped

*The error in the record.* The line asked that the top eigenvalue lambda of the reflection double of a tile be
below 5, except with small probability. It stopped because typical fields give 5.02 to 5.14
(`gap-o4-repair-fable.md` L98). But the walk test that uses the event needs only lambda < 1/r + 5r with
r = I_2(beta)/I_1(beta), which is 5.364 at beta = 1. The note says so itself (`gap-o4-repair-fable.md`, "Remarks
on scope", (c)), yet the row was closed as killed. So the recorded reason does not kill the line at the right
threshold.

*The test.* The proof on file prices the bad event by the flat field: it works only if every field with lambda
above the threshold costs more relative entropy than 1296 (f_0 - f_W) + 5.4, where f_0 and f_W are the pressures
with flat and with free complementary links. I computed the price on 8^4 and the cost of coherent corners.

| beta | 0.80 | 0.85 | 0.90 | 0.95 | 1.00 |
|---|---|---|---|---|---|
| price 1296 (f_0 - f_W) | 18.7 | 27.7 | 50.2 | 91.6 | 147.3 |

A corner of side 2 (29 free chords) reaches lambda = 5.368 at cost 73.1. That is above the threshold at beta = 1
and far below the needed 152.7. So the flat price fails at beta = 1 at the right threshold too.

*Checks on the code.* Plaquette 0.2432 at beta = 1; top eigenvalue exactly 6 on the flat field; 5.03 to 5.11 on
Haar fields.

*Outcome.* Below about 0.95 the flat price would do, but a proof needs rigorous flat-exterior pressure bounds
that are not on file. At beta = 1 only a local price (pin the coherent corner, not the whole field) could work,
and nobody has tried one. Either way the result would be a gap at one fixed bare coupling. **Dropped for the
gap; listed in 1.3.**

### T2. The integrated flux inequality (FU-B) for SU(2) (rows 2257, 2264, 2277, 2292)

*The question.* Is Z(one electric twist)/Z(no twist) on the torus P^4 ever smaller than on the slab with flat
walls, height P and cross-section P^3? One clear case would kill Item 1 for cubes in its strongest form. The record has a two-dimensional guide and
the limits beta -> 0 and beta -> infinity, and no four-dimensional number in between.

*Method.* The twist is switched on one plaquette at a time. Each ratio is measured forwards and backwards, and
the two must agree. The code reproduces exact two-dimensional values (`work/t2/exact2d.py`), for example at
P = 2, beta = 4: torus -0.3752 exact, -0.373 and -0.377 measured; slab -1.6364 exact, -1.622 and -1.638 measured.

| P | beta | log R torus | log R slab | difference | R torus / R slab |
|---|---|---|---|---|---|
| 3 | 1.00 | 0.003 +- 0.002 | 0.001 +- 0.002 | 0.002 +- 0.002 | 1.00 |
| 3 | 1.50 | -0.006 +- 0.010 | -0.047 +- 0.007 | 0.041 +- 0.013 | 1.04 |
| 3 | 2.00 | -0.197 +- 0.011 | -1.906 +- 0.012 | 1.710 +- 0.016 | 5.53 |
| 3 | 2.50 | -2.108 +- 0.014 | -4.583 +- 0.011 | 2.476 +- 0.018 | 11.9 |
| 3 | 3.00 | -3.114 +- 0.020 | -7.014 +- 0.017 | 3.899 +- 0.026 | 49.4 |
| 3 | 4.00 | -4.087 +- 0.082 | -11.730 +- 0.030 | 7.643 +- 0.087 | 2100 |
| 3 | 6.00 | -5.126 +- 0.296 | -21.093 +- 0.116 | 15.968 +- 0.318 | 9 x 10^6 |
| 4 | 1.50 | 0.004 +- 0.007 | -0.003 +- 0.008 | 0.007 +- 0.010 | 1.01 |
| 4 | 2.00 | -0.015 +- 0.014 | -0.539 +- 0.015 | 0.524 +- 0.020 | 1.69 |
| 4 | 2.25 | -0.539 +- 0.020 | -2.298 +- 0.046 | 1.758 +- 0.050 | 5.8 |
| 4 | 2.50 | -1.809 +- 0.025 | -3.666 +- 0.026 | 1.857 +- 0.036 | 6.4 |
| 4 | 3.00 | -2.846 +- 0.040 | -6.268 +- 0.076 | 3.421 +- 0.086 | 30.6 |
| 4 | 4.00 | -3.914 +- 0.095 | -11.083 +- 0.069 | 7.169 +- 0.117 | 1300 |
| 4 | 6.00 | -4.768 +- 0.351 | -20.520 +- 0.186 | 15.752 +- 0.397 | 7 x 10^6 |
| 5 | 2.00 | -0.011 +- 0.024 | -0.025 +- 0.026 | 0.014 +- 0.036 | 1.01 |
| 5 | 2.25 | -0.093 +- 0.033 | -1.504 +- 0.032 | 1.411 +- 0.046 | 4.1 |
| 5 | 2.50 | -1.426 +- 0.045 | -3.042 +- 0.038 | 1.616 +- 0.059 | 5.03 |
| 5 | 3.00 | -2.617 +- 0.067 | -5.614 +- 0.052 | 2.998 +- 0.084 | 20 |
| 6 | 2.25 | 0.003 +- 0.047 | -0.721 +- 0.043 | 0.724 +- 0.064 | 2.06 |
| 6 | 2.50 | -1.273 +- 0.092 | -2.569 +- 0.052 | 1.295 +- 0.106 | 3.65 |

The error is the larger of the statistical error and half the difference between the forward and the backward run.

*Outcome.* No failure in twenty pairs. In three of them both ratios are 1 within the errors, and the test says nothing there. In the other seventeen the torus ratio
is the larger one, by at least three standard errors and usually by far more. At fixed beta the excess shrinks as P grows (at beta = 2.5 the quotient is 11.9, 6.4, 5.0 and 3.7
for P = 3 to 6), as it must where both ratios tend to 1.

*Second pass: other shapes.* A fresh helper attacked the inequality with its own code and a different method (`work/pass2/attack/item1/`). On the cubes 4^4 and 6^4 it found no failure, for m = 1 and m = 2. On boxes n^3 x 2
with a short time side the inequality fails. I repeated two of these points with the code of the table above (`work/t12/`):

| box | beta | log R torus, helper | mine | log R slab of height 2, helper | mine |
|---|---|---|---|---|---|
| 6^3 x 2 | 2.2 | -13.93 +- 0.04 | -13.86 +- 0.16 | -12.84 +- 0.03 | -12.77 +- 0.12 |
| 6^3 x 2 | 2.4 | -21.46 +- 0.04 | -21.49 +- 0.19 | -15.96 +- 0.04 | -16.04 +- 0.14 |
| 8^3 x 2 | 2.4 | -39.01 +- 0.09 | | -21.45 +- 0.08 | |

The torus cost grows like the area n^2 of a domain wall, the slab cost like n. Row 2264 had argued this (`cmtei-su2fluxorder-astra62.md` L174–181). For U(1) the inequality is a theorem on every shape, so for SU(2) a proof has to use
the cubic shape. On the box 4^3 x 2, the shape (2D)^3 x D of the seed, there is no failure up to beta = 3.5.

*Limits.* Small boxes, one twist direction. The test says nothing about how to prove the inequality on cubes. It says nothing against the weaker form of Item 1 either: at the points of failure both deficits, 1 - R, are 1 up to
3 x 10^-6. Rows 2335 and 2336 asked for measured twist ratios (`cmtep-periodic-return-tail.md` L77, `cmteq-low-energy-complement.md` L143); they need far larger boxes than these.

### T3. The held repair of the weak-coupling construction (row 2192, held in row 2196): dropped

*The step on hold.* Row 2192 needs input (S0): beta E|v_p|^2 = 3/2 up to kappa/beta, uniformly in the torus, where v_p is
the vector part of a plaquette. Its consumer uses exactly that rate, a relative error 1/beta
(`gap-weak-construct-fable.md` L36). The named repair is a second integration by parts on the cubic remainder, with
the lattice Green function cut at a radius R and the common-frame bound of Theorem TG as the tool (same note, section 6;
`gap-gdt-fable.md` L531–553).

*The count (ARGUED).* In four dimensions, cutting the lattice Green function at radius R leaves a tail. With a smooth cut its square norm is about
c R^-4, with c between 0.10 and 0.35 depending on the shape (computed on 32^4 for R = 4 to 14); a sharp cut gives only R^-1, or R^-3 if one cuts its first difference. With the common-frame bound of Theorem TG, Cauchy–Schwarz prices the tail at beta^-1 R^-2. If the identity
is applied to the second plaquette factor as well, only two tail terms of size beta^-1 R^-4 remain. In my model of the expansion, after n extra integrations by parts the remainder
that is kept costs beta^-1 (beta^-1/2 R)^(n+1) when bounded by absolute values. With the best radius R the relative error is a power of 1/beta:

| extra integrations n | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| identity used once: (n+1)/(n+3) | 1/3 | 1/2 | 3/5 | 2/3 | 5/7 |
| identity used on both factors: 2(n+1)/(n+5) | 2/5 | 2/3 | 6/7 | 1 | 10/9 |

The target needs power 1. The repair on hold has n = 1, so it misses the rate in both versions. My first version of this test had only the first line and
concluded that no number of integrations could work. That was wrong; a helper that checked it found the second line.

*What a longer version would need.* Three extra integrations with the identity on both factors reach power 1, on two conditions that are not on file.
The common-frame bound must hold for plaquettes of every orientation; Theorem TG covers the time-like ones, in the ground state
(`gap-gdt-fable.md` L154–191). And the explicit second-order coefficient must stay bounded as R grows.

*Later work by another route.* Row 2585 bounds the mean plaquette cost on cubes of side at least 4 beta^(9/32) + 8 by 9/(2 beta) per site, up to C (1 + log beta)^8 beta^(-49/32)
(`plan-2583-R-astra63.md` L1035, (Y2); checked in row 2586, `plan-2583-R-astra63-check.md` L115). For (S0) that is a relative error of beta^(-17/32) up to logarithms: more than the repair on hold gives
when the identity is used once, and still short of power 1.

*Outcome.* **Dropped.** The repair as written fails its own rate. The longer version might prove (S0). But (S0) is one ultraviolet number, it holds for
U(1) as well (`gap-weak-construct-fable.md` L114–116), and it is one instance of the bookkeeping the weak end needs, not a step towards the gap.

### T4. Domain monotonicity where several faces meet along a seam (rows 2127 and 2140, input (DM)): passes, fixed coupling only

*The question.* The even-site gas of row 2127 needs its densities to grow with the domain. The proof on file covers two cubes. It uses that three labels
can join along a seam in at most one way, and it stops where four or more faces meet (`gap-ineq-search-astra62.md` L93).
The smallest such cell in four dimensions is one face with all four of its cubes.

*The test.* The weight of this cell is a sum over five labels, one for the face (area a = 1) and one for each cap of five faces (a = 5): the product of
d_n r_n^a times N^2, where N counts the ways in which the labels join to a singlet. I compared the density of each disk before and after adding each other disk,
for every subdomain, at beta = 0.7, 1, 1.85, 2.5, 3, 4 and 6. The density never falls. The smallest gain is 2.3 x 10^-6 at beta = 1 and 3.4 x 10^-4 at
beta = 1.85, where the note needs the density. That is 0.3% and 1.8% of the density itself, and far above the rounding error. The code (`work/t4/`) reproduces the single cube and the three-disk formula of the note.

*Outcome.* No counterexample. The item stays open for arbitrary subdomains. There it is a second Griffiths inequality for unit vectors in R^4, and the
usual tool for such inequalities fails on some graphs (`prior/gap-lit-assoc.md` L201–216). It concerns beta = 1 only, so nothing changes in section 1.1.

### T5. The first step named for input (F) (row 2055): it cannot see a gap

*The question.* (F) is Item 4 of section 1.1. The note names one step to begin with, the response of single plaquettes (16): moving one link of an end slice may
change the mean of a plaquette in the middle slice by at most 1/(4 b^3), with row and column sums at most 1/4 (`gap-driftcal-astra62.md` L219–227). Would that say
anything about a gap?

*The test.* The free photon slab is exactly solvable and has no gap. There the mean curvature of the middle slice is the curvature of the end slices times
1/(2 cosh(omega b)) in Fourier space, for every pair of end slices. So the derivative of that map bounds everything in (16). A direct
minimisation of the action on 4^3, with the gauge freedom kept, gives the same matrix up to rounding.

| thickness b in lattice steps | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 12 | 16 |
|---|---|---|---|---|---|---|---|---|---|
| row and column sum (limit 0.25) | 1.155 | 0.582 | 0.363 | 0.262 | 0.206 | 0.170 | 0.126 | 0.083 | 0.062 |
| largest entry times 4 b^3 (limit 1) | 0.48 | 0.53 | 0.28 | 0.16 | 0.11 | 0.08 | 0.06 | 0.04 | 0.03 |

*Outcome.* Free photons satisfy the bound of (16) on single entries at every thickness, and all three bounds from b = 5 on, with a margin that grows like b. They violate (F) at every b: waves longer than
2.3 b on an end slice reach the middle with a factor up to 1/2, and (F) allows 1/16. So (16) only counts powers of the lattice spacing. At a fixed physical thickness
the number of lattice steps goes to infinity, so (16) should hold for SU(2) too, at every thickness, with or without a gap (ARGUED). **The step is dropped.** For typical end slices (F) would separate the two theories, through long waves only.
There SU(2) should behave like free photons as long as the coupling at scale b is weak (ARGUED), so the bound could hold only past the crossover. For every end slice, which is what (F)
asks, it should fail in both theories (test T7).

### T6. The sign of the finite-size shift (leaf M3-C1 of row 2048): not refuted, and not a route to the gap

*The question.* Is the mean plaquette on the torus (2n)^4 never larger than on n^4, at late cutoffs? With the anchor of row 2299 this sign would bound Phi_2 at all
larger sides, uniformly in the cutoff. The plan allowed only a cheap numerical attempt to refute it (`gap-crux-skeleton-combined.md` L434 and L784). Row 2532 has such numbers for n = 2, 3, 4: "Phi2 increases
with beta at every tested coupling and side" (`opus56-attempt.md` L84). It calls the statement by its older name, (MONO-Delta) of row 720 (L129).

*The tests.* First pass: heat bath with over-relaxation, n = 4, 6 and 8 against 2n, sixteen pairs with beta from 2.0 to 2.7. The sign is right in all sixteen, by 3.2 to 63 standard
errors. Doubling one direction at a time, from 4^4 to 8^4 at five couplings, also shows no wrong sign; 4 of these 20 steps are below 2.5 standard errors. Second pass: a fresh helper with its own code (`work/pass2/attack/item4/`) finds
the right sign for n = 6 against 12 at four couplings from 2.3 to 2.7, by 7 to 26 standard errors, and no significant wrong sign at n = 4 between beta = 1.8 and 2.0.

*Where the sign is known.* It is a theorem for SU(2) in two dimensions (row 2481, `cmtey-crux-neon.md` L248–250; checked, `cmtey-crux-neon-check.md` L251–258). It is false for the gauge group Z_2 in four dimensions above its transition (measured by the helper, -99.2 +- 0.4 at n = 2,
beta = 0.45; proved in a related form in row 1832, `gap-band-tool-fable.md` L135) and for the ordered Ising model (`gap-phys-seed.md` L375). Both have the Griffiths inequalities and reflection positivity, so neither tool can prove it. The Griffiths argument fails for another reason too: identifying
sites multiplies the coupling (`gap-phys-seed.md` L377). Row 2473 records the one failed attempt at a proof, for the free energy with its bulk part removed: the sign fails in models with several ground states (`cube-attack-2567-carbon.md` L27, L252).
For beta going to zero in a fixed box, and for doubling in time only, a neutral form of it is proved (row 1885, `gap-band-carbon.md` L87–93).

*What it would give.* Only a bound on Phi_2, the same at all sides. Free photons keep the sign. So should SU(2) with so many massless quarks that it is scale invariant at long distances; it is asymptotically free too, and has no gap (ARGUED by the helper). With only a few massless quarks the sign fails, since each Goldstone boson adds a growing logarithm to Phi_2. By Corollary ENT of row 1031 (`gap-afield-a-max.md` L754–757; checked) the sign leaves exactly the scale-invariant
limits, and to exclude them is the gap problem. Two corrections to the leaf: it is not known to follow from the seed (`gap-phys-seed.md` L388), so "strictly weaker" (`gap-crux-skeleton-combined.md` L782) is not established; and it uses beta_K <= beta_(K+1), which is not on file, only the ratio beta_K/K is (`gap-skeleton-combined-check-astra62.md` L132).

*Outcome.* Not refuted for SU(2), probably true, and dropped. It would become interesting again only with a formula that bounds the difference below by a constant times n^-4 while Phi_2 is above 1/100, and that fails with massless quarks. Nobody has one.

### T7. The bound (F) at late cutoffs (rows 2005 to 2056): one bad end slice should break it

*The question.* (F) wants one bound on the response at every pair of end slices, at a fixed physical thickness, while beta_k goes to infinity
(`gap-driftcal-astra62.md` L21 and L102). For thin slabs the record names the supremum over the end slices as the defect (`gap-direction-1201-fable.md` L52). Rows 2005, 2019 and 2055 rely on a
physical thickness to cure it. Does it?

*A bad end slice.* Take a smooth end slice and multiply a 2 x 2 patch of parallel links by -1. I relaxed the SU(2) slab with this end slice (8^3, six layers). The filling of least action does
not jump back to the vacuum. It unwinds along some colour direction u: the first hop has angle 1.67, not pi. If the rest of the slice is close to the vacuum, all directions cost nearly the same. So the slab must
choose u, and the end slice steers the choice: turning one link of the patch by delta changes the action by 0.99 beta delta times a component of u. From far away the patch looks like an ordinary change of
a few links in the direction u. So at any distance the response should be about beta times the ordinary one (ARGUED). (The rest of the slice must not be exactly central, since the response vanishes there; L199 of the note.)

*In the gauge model.* Monte Carlo on a 6^3 slab, without the centre projection. Listed is the summed change of the middle slice when one end link is turned (for ordinary end slices the
exact value at beta = infinity is 1/2).

| beta | 2.5 | 4 | 6 | 9 |
|---|---|---|---|---|
| ordinary end slice, b = 2 | 0.144 +- 0.002 | 0.274 +- 0.003 | 0.355 +- 0.003 | 0.401 +- 0.004 |
| with the patch, b = 2 | 0.65 +- 0.02 | 2.51 +- 0.03 | 5.14 +- 0.05 | 9.02 +- 0.08 |
| quotient, b = 2 | 4.5 | 9.2 | 14.5 | 22.5 |
| quotient, b = 3 | 4.7 | 9.2 | 15.1 | 23.3 |

The quotient settles near 2.5 beta and does not fall with the thickness. The test function here is a sum of single loops that wind round the box, which the centre projection in (F) would remove. With products of two such loops,
which it keeps, the quotient is the same: 9.1 at beta = 4 and 22.5 at beta = 9.

A second code, written by a helper that tried to break this test, agrees (2.53 +- 0.03 at beta = 4, b = 2) and finds quotients of 14.7, 15.5 and 15.9 for b = 2, 4 and 7 at beta = 6.

*At a physical distance, in a model with a gap.* The box above is too small to say anything about a physical thickness. The two-dimensional O(4) model is asymptotically free, has a gap, and has the
same structure, with four reversed spins of the end row in place of the patch. Here b is close to 2.04 correlation lengths at every beta.

| beta | 1.6 | 1.9 | 2.2 | 2.5 |
|---|---|---|---|---|
| thickness b | 6 | 12 | 29 | 70 |
| ordinary end row (half the mean spin of the middle row) | 0.097 | 0.086 | 0.071 | 0.064 |
| with four reversed spins | 0.154 +- 0.001 | 0.202 +- 0.004 | 0.237 +- 0.006 | 0.310 +- 0.018 |
| quotient | 1.6 | 2.3 | 3.3 | 4.8 |

These are the helper's runs (`work/agentH/fixedphys_o4.out`). My own code gives 0.195 +- 0.002 at beta = 1.9, b = 12 and 0.248 +- 0.012 at beta = 2.2, b = 28. My first table had kept the ordinary response fixed in
place of the thickness, which is not the same thing; the helper caught it. An end row of alternating spins is worse still: the response grows from 0.19 to 0.87.

*Outcome.* At a fixed physical thickness the ordinary response falls slowly as the cutoff is removed. For SU(2) a count of powers suggests beta^(-1/2): the squared gradient of a state of energy E is 2 beta E, while
the response to a smooth end slice is a finite electric field. The bad end slice multiplies it by a factor of order beta. The product should still grow, like beta^(1/2). So **(F) should fail at all late cutoffs, for every
fixed thickness** (ARGUED; no run at a physical thickness exists for SU(2) itself). A gap does not help. At a fixed thickness it only multiplies the ordinary response by a fixed small factor. The same goes for
condition (4) of the note and for its finite form with a net of end slices, (17).

*Other lines with the same supremum.* The thick-slab form of G-BN (Corollary G-BN-N of row 2005, `gap-crux-after-bn-fable.md` L113), which row 2019 recommended (`gap-approach-eval-neon.md` L171), uses a squared
norm. One patch is too small to break that. On a small box (12^3, b = 4, beta = 9) the helper finds at least 4.2 with a layer of nine patches, where 1/2 is allowed. At a physical thickness this is not decided.

*What this does not touch.* Means over the end slices, since bad slices are rare: inside a box a patch costs an action of about 31 beta (16 beta in the slice, 14.7 beta around it), against 8.1 beta for the number of its positions. The proof in row 2055 counts the
states with a bound at every pair (L33 and L61 there). The theorem does not need that: remark N4 gives it in the mean.

*On row 2055 itself.* I re-derived "(F) gives neutral purity", that is (2)–(5) and (10)–(13), and found no error. The theorem is right. Its hypothesis should be false where it is needed.

### T8. Wall running at great height, inequality (9) of row 2312 (Item 3): passes, for an ultraviolet reason

*The question.* H_b(s) is the stiffness of a cube of side s with flat walls at bare coupling b, and I_s(b) is its derivative in b minus 1 (`cmtel-wallrunning.md` L140–172).
(9) says that I_s(b) never falls below -C(1 + log s)^2/b^2, for s = exp(sqrt(beta)) and every b from beta to s^16. Could it be false?

*A count (ARGUED).* Two-loop running gives I_s(b) = g_2 log s/(b(b - g_1 log s)) + O(1/b^2), with g_1 = 11/(3 pi^2) and g_2 = 17/(3 pi^4) = 0.058. This is positive, and (9) only forbids large
negative values. The check of row 2312 has the same size, without the sign (`cmtel-checkwallrunning-opus.md` L298).

*Monte Carlo* (`work/t9/`, 10^6 configurations per entry). Let F(s) be the Gaussian part of row 2212. If H_b(s) = b + F(s) + c/b, then I_s(b) is about -c/b^2. The table gives c = b(H - b - F).

| b | 4 | 6 | 8 | 12 | 24 |
|---|---|---|---|---|---|
| s = 2 | -0.910 +- 0.005 | -0.964 +- 0.005 | -1.004 +- 0.008 | -1.045 +- 0.014 | -1.10 +- 0.04 |
| s = 3 | -0.888 +- 0.017 | -0.919 +- 0.024 | -0.932 +- 0.038 | -0.92 +- 0.05 | -1.08 +- 0.11 |
| s = 4 | -0.893 +- 0.036 | -0.83 +- 0.06 | -0.80 +- 0.08 | -0.90 +- 0.11 | -0.8 +- 0.3 |

*Second pass* (a helper, `work/pass2/attack/item3/calc/`). The limit of b^2 I_s(b) for large b, computed as an exact two-loop sum:

| s | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|---|
| SU(2) | 1.140 | 0.904 | 0.751 | 0.680 | 0.647 | 0.626 | 0.622 | 0.623 |
| U(1) | 0.035 | 0.042 | 0.045 | | 0.047 | 0.048 | 0.049 | |

This agrees with my Monte Carlo values above at b = 24, and at s = 2 with a second Monte Carlo run to about 1%. There is no growth like a power of s; the slow rise expected from two loops, 0.058 log s, cannot be seen yet.
At strong coupling the sign is the other one: at s = 4 the stiffness is about zero up to b = 1.5, so I_s(b) is about -1 there. (9) allows that.

*Outcome.* At weak coupling I_s(b) is positive and (9) holds with room. The sides are small, so this only shows that nothing goes wrong at the start. I expect (9) to be true.
But the reason is short-distance perturbation theory, and to leading order (9) also holds for U(1), which has no gap. It says nothing about the crossover, and Item 3 stays an ultraviolet project.

### T9. How far the remainder method of row 2389 reaches (Item 2): a second step yes, a sequence of steps no

*The question.* Step (a) of Item 2 asks for a bound on everything beyond one loop after the second block step. The only method on file is that of row 2389, at y = 2^(2^41). Does it reach that far, and
does it repeat?

*A count (ARGUED, `work/t10/`).* The method treats the field before and after blocking as one law of finite range. Its cost is exponential in the number of coordinates that one label sees, and each further step treated in this
way multiplies that number by about 81. The table gives the double logarithm (base 2) of the inverse coupling it needs; 41 is available.

| steps treated together | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| needed | 27.2 | 33.6 to 34.2 | 39.9 to 41.0 | 46.3 to 47.7 |

*Outcome.* The second step is within reach, with room. The third is borderline and the fourth is out of reach. At the one-loop rate, g_1 log 3 = 0.408 per step, about 10^(6.6 x 10^11) steps separate this coupling from
order one. So (a) can probably be done, and it does not begin a sequence that leads anywhere. That would take a bound that repeats without loss, which this method cannot give.

### T10. The cut inequality (C) with inequivalent pins (rows 2325 to 2329): no growth with the lattice, still no route to the gap

*The question.* (C) bounds the ratio K(x,y) K(x',y') / (K(x,y') K(x',y)) of the slab kernel K over all choices of the four end slices. It fails for a free field because the ratio grows like the square of the lattice side.
The decision that closed the line would reopen it only for a mechanism that survives a cheap test on inequivalent, non-commuting end slices (`cmteq-owner-decisions-neon.md` L41). Nobody had run that test.

*The test.* Let S(x,y) be the least Wilson action of a slab L^3 x L/2 with end slices x and y. At large beta and fixed L the logarithm of the ratio with x' = y' = 1 and y = x is beta times Delta(x) = 2 S(x,1) - S(x,x) - S(1,1).

| end slice x | L = 8 | 12 | 16 | 20 | 24 |
|---|---|---|---|---|---|
| one abelian cosine, links kept in U(1) (control) | 20.7 | 42.5 | 73.0 | 112.1 | 160.0 |
| the same slice, SU(2) links | 16.5 | 3.5 | 13.6 | 4.1 | 9.9 |
| three non-commuting cosines, SU(2) links | 52.2 | 44.3 | 23.8 | 5.6 | 15.3 |
| holonomy -1 in all three directions | 59.17 | 59.21 | 59.21 | 59.22 | |

A search over x by gradient ascent (up to L = 16) found nothing above 59.2 = 6 pi^2. A helper wrote and ran the code (`work/pass2/R03/`). I ran it again at L = 8, 12 and 16 with other random starts (`work/t11/`): the values agree, up to
a scatter of about 1 at L = 12 and 16. All values are the lowest of several local minima. In another row more starts lowered one entry from 36.0 to 21.9, so single entries can be off by that much.

*Outcome.* For SU(2) the classical ratio does not grow with the lattice, so the mechanism that kills (C) for free fields is absent. Nothing is said about fluctuations at the running coupling. This does not reopen the line. A bound on
the ratio by some finite constant gives a gap in one box of fixed size only, and should hold in gapless SU(2) theories with matter as well. The constant 1/64 that the gap needs makes (C) stronger than the seed.

### T11. A power rate for the limiting curve (row 2456, (483)): free photons have it too

*The question.* Does a power rate at a fixed physical size say anything about a small Phi_2? The control is compact U(1) at weak coupling, taken as free photons with electric and magnetic fluxes and without monopoles.

*The formula.* On the periodic D^4 lattice, with V = D^4 and the action (b/2) sum of F^2,
log Z(D) = -(3/2)(V - 1) log(2 pi b) + 2 log D - (sum of log lambda_p over all momenta p other than 0) + 6 log theta(b), where lambda_p is the lattice Laplacian and theta(b) the sum of exp(-2 pi^2 b m^2) over all integers m.
Hence Phi_2(D; b) = 15 [(3/2) log(2 pi b) + 6 log theta(b)] + 25.518 + c(D)/D^2.

| D | 3 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|
| c(D) | 87.0 | 83.2 | 56.1 | 50.6 | 49.6 |

The limit of Phi_2 is 51.3, 66.9 and 118.7 at b = 1/2, 1 and 10, and at least 33.0 for every b (the minimum is at the self-dual point b = 1/(2 pi)). A helper and I derived and computed the values separately, and they agree; the minimum is my own scan.

*Outcome.* Free photons have a power rate, D^(-2), at every coupling, and their Phi_2 never comes near 1/100. So a rate is an ultraviolet statement and no step towards the seed. For SU(2) perturbation theory expects a rate too, a^2 times a power of the running coupling
([Husung, Marquard, Sommer 2019](https://arxiv.org/abs/1912.08498)), so the step is probably true. **No candidate.**

### N1. A remark on the Fisher-zero route (rows 2142, 2152, 2154): ARGUED

The proposal was to continue a strong-coupling bound along a zero-free neighbourhood of the real axis. On the
calibrated family the side is D = r exp(kappa beta) with kappa = 1/g_1 = 3 pi^2/11 = 2.692. In a zero-free strip
of half-width w the two-constants bound loses a factor exp(-pi beta/(2w)) in the exponent, while the
strong-coupling exponent is of order D. So one needs w >= pi/(2 kappa) = 11/(6 pi) = 0.584 at every large real
part. A wider strip is impossible, because it would send Phi_2 to zero at every fixed physical size, small ones
included. So for the seed itself the route needs exactly the largest strip that can exist, with no room to spare. That is a sharp
form of the gap, not a step towards it.

A helper of the last pass pointed out that the slack of section 1 changes this count. If boxes up to nearly the power 3/2 of the true scale are allowed, kappa grows by that factor, and a half-width above
11/(9 pi) = 0.39 is enough. Then there is room, but only for boxes with free walls (next paragraph). The price is the open comparison of two cutoffs, and also a comparison of these boxes with periodic ones. No method
on file excludes zeros at large beta, so the verdict stays.

On a periodic torus, which is what row 2142 uses, even that strip should not exist. Sheets that span two directions of the torus have weights that turn twice as fast with the
imaginary part of beta, so zeros are expected at half the height, 11/(12 pi) = 0.29 (ARGUED, `gap-skeleton-max-b.md` L448–456); on 4^4 they are reported at 0.18 to 0.22 (`gap-skeleton-final.md` L133). For this reason
the older record moved the same idea, its Route Z, to boxes with free walls (rows 670 to 681; the width 11/(6 pi) is derived at `gap-skeleton-max-b.md` L313). What is left there is (ZF_B): no zeros up to the full width, for every such box
(L467). It is open, and it is at least as strong as a gap. Row 2142 did not find this work (`panel-fable-2142.md` L186–187), and my first pass did not either. Row 2075 has a proved statement with the same number: the whole difference of Phi between two
cutoffs, up to O(m^4 h^-32), sits in the zeros of a strip of any half-width above 11/(6 pi) (`gap-adjoint-astra62.md` L480–492, with (I) at L470).

### N2. Searches of the record for attempts already made

I searched in three steps: the log and `library/` for each idea; then every text file outside `library/` for each citation of
the 503 notes named in my rows (`work/citeall.py`, output in `work/citeall.out`); then the large run folders by topic, because a run can settle a question without
citing the note that asked it. The last two steps removed two of my own candidates.

| Idea that looked new | Found in the record |
|---|---|
| A new choice of the table so that the floor clauses of rows 2349/2351 hold | Done in row 2456, T56 L4695–4930. My first search missed it, because it covered only the log and `library/` |
| The variance of the wall current on very wide slabs, (15) of row 2314 | Done in rows 2453 and 2456 (section 1.2). Missed by the first search for the same reason |
| Item 1, the inequality (FU-B) | Not tried after row 2292. One later passage cites a note of it, on abelian cones and centre parity only (T56 L9956). Row 2456 bounds the cost of a twist by an area (T56 L13849–13856), which is a different statement |
| Item 2, the second induced law | Not tried. No later row or run cites the two notes, except the committee report that advised against it (section 1.1) |
| Item 3, wall running beyond a power of beta | Not tried at that height. The range up to a power of beta was sharpened in row 2453. The committee looked at the step and declined it (`record/ym4d-exercise-1208/committee-snapshot/M-opus/report.md` L119–123), which my first pass had missed (section 1.1) |
| Continue the seed in the coupling and choose the branch by continuity | `gap-solve9-astra62.md` L335–339; `gap-mini-branch-fable.md` L568 |
| Bound the twist ratio Z_12/Z from below to get the electric half of (31) in row 2437 | Looked at in row 2482, argued only (`cmtey-crux-fable.md` L616–635): a floor of 2^-45 should hold on weakly coupled cubes, where the neutral half fails. Row 2456 claims a positive floor at every fixed physical size, constant not explicit (section 1.2) |
| The bound (16) on single plaquettes as a first step to (F) of row 2055 | Only the guide of row 2056. Test T5 shows that it carries no information on a gap, and test T7 that (F) itself should fail |
| Row 2080, lemma (9): follow the seed from two strong plaquette planes to the isotropic action | Not tried after row 2080; four later files name it. It is at least as strong as the seed (`gap-phi-engine-astra62.md` L209, L226). Row 2106 tried a related argument at larger mixed couplings. What fails there is a count of chains of marks, not (9) (`gap-shen-aniso-astra62.md` L146). Row 2481 tried a relative, raising the spatial coupling from 0 to the temporal one: the integrand has the wrong sign on part of the path (`cmtey-crux-neon.md` L246, Monte Carlo), and the check refuted the statement at the solvable end (`cmtey-crux-neon-check.md` L454) |
| Test fields for the one-wall stiffness (row 2085 planned three runs, `gap-next-neon.md` L55–61) | The first was made in row 2090, with three local fields; it fails at beta = 2. The second, a field over many scales, was not run in that form; rows 2312 and 2453 answer it up to heights beta^theta. The third had two branches: whether the same bound controls the neutral pinning excess of row 2083 was never tried, and a test of the vortex route was made in other forms (rows 2163 to 2417) |
| A weighted metric with averaged end slices in place of the sup over ends (row 2033) | Row 2039 works it out with a weight on every link (checked in 2053), row 2038 is a guide, row 2050 proves it at beta = 1/4. At the calibrated coupling only the form with unit weights and every pair of end slices was stated (row 2055). The weighted form was never stated there, and the Fisher metric that row 2033 names (`gap-direction-1201-fable.md` L146, L202) was never tried. Both have the same content, "a neutral gap of order 1/n in lattice units, which is the crux" (`gap-drift-check-opus.md` L300–301) |
| Coupling of sibling conditional laws in the first spatial refinement (`cmtej-neutral-resolution.md`, "alternative") | Not tried. It bounds only the fine (ultraviolet) loss; the coarse table that remains is the seed (`cmtei-neutralslice-opus.md`, RESULT line). Row 2456 claims a related comparison with a law a fixed number of steps before the end (T56 L3945–3951, (183)), author only |
| Exact decimation of stars at fixed coupling (row 1978) | Run in the same note; the scheme stops at beta = 0.3203 (`gap-crux-exercise-agy.md` L637, L729) |
| Texts for new runs that the model committees wrote and nobody ran | In the second pass I compared all 162 brief files of the committee folder with the log (`work/pass2/R30/briefs.py`). Every one was sent out and has a finished row, with three exceptions: later versions of the text of the main question, which were kept for new top models; a second check of row 2281, which row 2297 had already done; and the text for the neutral seed, held back by the decision in row 2337 (section 1.4). That folder ends with phase U. Of the briefs of the later phases V to Y that the log names, only these were never run: briefs 3 to 6 of row 2358 (section 1.4) and one more version of the text of the main question (log row 2436) |
| Averaged paths of bad blocks through the crossover (Carbon's first route, `record/ym4d-exercise-1208/committee-snapshot/carbon2/B-carbon.md` L172–176) | Not run. The two reports of the next phase declined it (`record/ym4d-exercise-1208/committee-snapshot/R-opus/report.md` L217–230, `record/ym4d-exercise-1208/committee-snapshot/codex-R/report.md` L83). It is a plan and not a step. It needs a small density of bad blocks at a coupling of order one, that density is the unknown, and nobody says how to bound it. The reading note of row 2131 found no theorem for disorder that belongs to the measure itself (`gap-random-env-lit-luna.md` L61). A small probability per block would not be enough either: a sheet placed at random once in M layers has density 1/M and still crosses every torus |
| Audit of the drift of the October couplings (`record/ym4d-exercise-1208/committee-snapshot/carbon2/B-carbon.md` L209–210) | Declined (`record/ym4d-exercise-1208/committee-snapshot/R-opus/report.md` L243–247). The answer was on file before: on the real calendar the allowance of every step is at least 1 (`cmteg-periodcal-astra62.md` L53, row 2227), so the allowances do not add up to a bounded number. Success would have given only the pressure anchor for that family (section 1.2) |
| A centre twist spread over a thick layer, in place of a thin sheet | On file in several forms: rows 1013, 1171, 1177 and 1244 (table in `gap-mech-direction-fable.md` L84). Row 2482 proves that no map which multiplies each link by constants gets the first-order bound below half the cost of the thin sheet (`cmtey-crux-fable.md` L224–228). One version was planned and never run: spread the wall twist of row 2235 over a collar, so that the stiffness no longer grows with the height (`record/ym4d-exercise-1208/committee-snapshot/carbon2/B-carbon.md` L258–263). It was declined, and the reason holds: it would see charged states only (`record/ym4d-exercise-1208/committee-snapshot/codex-R/report.md` L84, `record/ym4d-exercise-1208/committee-snapshot/R-opus/report.md` L232–235) |
| Small stiffness in all six orientations of one homogeneous Wilson theory forces the neutral states to mix (`record/ym4d-exercise-1208/committee-snapshot/carbon/B-carbon.md` L166, L199–203) | Open. Row 2241 refutes the form with a free choice of couplings on each plaquette, and its check leaves the homogeneous form open (`cmteh-checkmixture-astra62.md` L5). No method is on file, and what it would have to deliver is a mixing bound that already gives the whole seed (same report, L167) |
| An integrated curvature criterion on invariant functions, since pointwise curvature fails above beta = 1/8 (`record/ym4d-exercise-1208/committee-snapshot/D-opus.md` L927–931) | Named as open, not funded, not tried. The integrated criterion is the same as a spectral gap of the Langevin dynamics on these functions, uniform in the volume. At a given coupling that is at least as strong as the missing estimate, and no way to prove it is given |
| Mixing for all plaquette couplings between 0 and b at once, which would give the seed at b (`record/ym4d-exercise-1208/committee-snapshot/carbon/C-carbon.md` L187–190) | Cannot hold much above b = 1. Switch off everything except one layer between flat walls, and the links that remain form a three-dimensional O(4) model, which orders at a coupling near 0.94 (`record/ym4d-exercise-1208/committee-snapshot/carbon/B-carbon.md` L112) |
| Three dimensions first; or add a fundamental Higgs field and continue from its strong phase (`gap-brainstorm-max.md` L555–556, `record/ym4d-exercise-1208/committee-snapshot/S-opus/report.md` L113) | Never run. The first is a test bed and says nothing on four dimensions. In the second one must exclude a critical point on the way, which is the open question again |
| Carry over the pinned-cell proof of the gap in the two-dimensional O(3) and O(4) models (OpenAI 2026) | Tried in row 1011. The bound that starts the iteration fails for SU(2) when the supremum runs over all pins (`gap-pinned-cell-gauge-max.md` L622). What would be left is a version for typical fields with a colour frame, (N1) to (N3) (L488–500); by the author's own reading such a frame exists only above the band, so the repair does not cross it. Row 1229 went through the inputs of the two-dimensional proof one by one and found a four-dimensional counterpart for none (`gap-mini-solve-t-opus.md` L175–182). In my part row 1947 shows that a twist of the whole torus by a symmetry gives no response; its check leaves pinned cells, background deformations and discrete changes of sector open (`gap-select-fable-check-astra62.md` L42), and the later rows on wall and flux response (section 3) are of these kinds |
| General Ginibre inequality for the SU(2) cone | Fails for three-sphere spins on some graphs (Sylvester 1980, read in `prior/gap-lit-assoc.md` L201–216) and on the 4^4 torus (`cmtej-flux-average.md` L209) |

### N3. Every open leaf of the merged skeleton (row 2048) against the later rows

The merged skeleton (`gap-crux-skeleton-combined.md` L551–876) lists the open sub-statements of five independent plans. I used its parts on the ultraviolet leg, the band and the engine (L715–876) as a
completeness check. Of the parts before them (existence and consumers, L551–714) the consumer M1f still waits for a check (its limit arguments are the author's own, `gap-skeleton-combined-check-astra62.md` L133). E3 and most of O3 were settled by the reading of the release in row 2062, which the project
did not replay. Of N2, rows 2520 and 2521 took up only the three-point coefficient in formal perturbation theory; it is still open. None of them bears on the seed.

| Leaf | Later rows | State |
|---|---|---|
| M2a, scale lock | 2061 | Proved for the release's own running coupling and for a coupling measured with two smearing functions, on both boxes (`gap-scalelock-astra62.md` L246). Open for the coupling that rows 2032 to 2054 use, that is (8) (L178–181, L200, L254); (483) of row 2456 does not give (8). The anchor makes the lock unnecessary for the seed |
| M2b, two-cutoff rate | 2065, 2070, 2075, 2079, 2081, 2193, 2220, 2233 | Open at (J) or (10). Row 2456 claims the limit at each fixed side, (483), without a rate. Before the skeleton, row 1586 had stopped a long line on this rate, a decision that the skeleton does not cite (L380–384); its three triggers for a restart are in `gap-univk-skeleton.md` L312–315 |
| M2d, weak signed step | 2035, 2049, 2054, 2191; check 2057 | Each input is strictly stronger than what it implies |
| M3-A, one lossy infrared estimate | none proves a part of it | Needs an engine that keeps more than two thirds of the one-loop rate through the crossover (more than one half, if the variance bound of row 2573 holds; section 1). The Gaussian screen passes (2060, 2064), but every class of this kind passes it (`cmte-screens-opus.md` L93). The interacting gain is proved only near the ultraviolet end (2312) |
| M3-B, crossing in a bounded number of steps | 2080, 2350 | The crux without a cutoff. Under (483) it is the seed at another box size |
| M3-C1, sign of the coupling derivative of Phi on the calibrated window | Older than the skeleton: (MONO-Delta) in row 720, route RB in row 998 (`gap-crux-exercise3-max.md` L646), row 1128 (`gap-council-rg-fable.md` L419–421: "ALREADY TRIED"), M11 of row 2350; one paragraph in 2431 (`cmtew-crux-fable-5-2.md`, 5.2 (c)): "GUESSED true; not pursued". Row 2481 proves the sign in two dimensions. Row 2482 looked at the size of the same difference and found no tool that compares two tori (`cmtey-crux-fable.md` L470–492) | Open, probably true for SU(2), false for the group Z_2. It would bound Phi at all larger sides and no more; what is then left is the whole target (test T6). Under (483) it says that the limiting function Psi does not increase with the box size |
| M3-C2, no critical element | none in this part. Attacked before the skeleton in rows 1017 and 1028, checked in 1019 and 1030 | Row 1017: "The rigidity half FAILS in every soft form". The check in the same log row strikes one of its reasons, that the limit objects forget the ultraviolet data. Row 1028 took that up and ended at an open statement, (PLATEAU): far above the unit and far below the first seed size, Phi stays at one value (`gap-uv-rigidity-max.md` L354–356). No mechanism is known, and the author sees "no reason to expect it for SU(2)" (L368). Given the sign, M3-C2 is a restatement of the target (skeleton L786–790) |
| M2c, one class of coarse laws for all cutoffs | **none** | A tool for a band statement uniform over a class, which nobody has (L741–747). Ultraviolet |
| M3-L1, one-cell factorization | 2066, 2069, 2073, 2244 to 2293 | See the table |
| M3-L2, M3-L3, enclosure and size of the finite matrix at the physical scale | **none**; "never reached" (`cmteh-windowtool-opus.md` L307) | L3 is a stronger form of the seed; L2 is ultraviolet |
| SLAB-PER, passing from slabs to the periodic box (L149–150) | **none** | A consumer step whose content does not depend on the group. Unproved (`gap-crux-skeleton-combined.md` L91–96). It has no input without a slab contraction at the physical length |
| M3-F1, slab flux (F) | 2055, 2056 | Should be false at late cutoffs (test T7). The form in the mean (N4) is not hit |
| M3-F0, the mode in which (F) fails for U(1), and what differs for SU(2) | **none** | The U(1) half is test T5: long waves. For SU(2) no tool is named |
| M3-F2, doubling step for slab flux bounds | **none** | "Not yet stated exactly" (L822–824). The bounds it would double are hit by test T7, unless they are averaged over the end slices |
| M4, exit from a stiffness | 2072, 2076, 2083, 2091, 2241, 2252, 2254 | Open. The electric half is Item 1; for the neutral half see row 2252 in section 3 |
| M5-P, dressed stiffness engine | 2060, 2064, 2067, 2068/2074, 2071, 2077, 2078/2082, 2198 to 2317 | See Item 3. Two parts of the design were never written down (`gap-crux-sketch-opus.md` L201–202): a class of boundary data for the cells of a tiling that is closed under conditioning (for one-wall slabs there is one, `cmteg-shortstep-fable.md` L50–51), and a curl energy that adds up over cells |
| M5-Sigma, stiffness of block holonomies | **none** | The one-loop decrement down to a fixed coupling, for every law in a class. Fixed classes of this kind meet the counterexamples of rows 1953 and 1963. For the Wilson law alone it goes further than Item 3, which stops while the box is still cold. The observable was never fixed (`gap-crux-sketch-carbon.md` L311, L439), and its own kill test, U(1) in four and SU(2) in five dimensions, was never run |
| M5-SF, Schroedinger-functional stiffness | 2067 to 2091, 2198 to 2317 | The slab form of it is Item 3 |

Eight of these leaves had no row after the skeleton: M3-C2, which was attacked before it, and M2c, M3-L2, M3-L3, SLAB-PER, M3-F0, M3-F2 and M5-Sigma. (Classes of coarse laws, the subject of M2c, were studied before it, in rows 1948 to 1966. M3-A has no attempt of its own, but it is what the stiffness engine M5
is built to supply: `gap-p4-slab-carbon.md` L52, `gap-uvfix-astra62.md` L90.) None of the eight comes with a proof step that could reach the seed.

### N4. Row 2055 without the supremum: the state count in the mean

If anyone returns to the drift chain, this should replace (F). It is a remark, not a candidate. I did not find it in the record. A helper checked it and added the second form. Two relatives without a supremum are on file. Lemma HS of row 1600: near-independence of two slices at typical
ends is equivalent to the seed up to constants (`gap-wmix-solve-fable.md` L28–41). Theorem 583 of row 2453: the full gap follows from a gradient inequality under the law of two actual cuts, which may fail on rare events (B53 L19665–19684, author only).

*Statement.* Take the neutral box of spatial side n and time extent t. Let P be the transfer over time t/2, normalised by its vacuum function as in row 2055. Let W(x,y) be any field that represents its response:
for every smooth invariant f, the derivative of Pf at x is the mean of <df(y), W(x,y)> over the slice y at time t/2, given x. Then the neutral excited trace s(t) obeys

s(t) <= (1 + s(t)) E |W|^2,

where |W|^2 is the sum of squares over all pairs of links and all directions, and E is the mean over two opposite slices x, y of the periodic neutral box itself.

*Proof.* As in row 2055 (`gap-driftcal-astra62.md` L55–66), s(t) is at most the squared Hilbert–Schmidt norm of the map df -> d(Pf) on the span of the excited gradients. Write p(x,y) for the density of P relative
to its stationary law nu. For a fixed start x and direction, evaluation of d(Pf) has squared norm at most the integral of p(x,y)^2 |W|^2 nu(dy), by Cauchy–Schwarz. Sum over directions and integrate over x. Finally
p(x,y)^2 nu(dx) nu(dy)/(1 + s(t)) is the law of two opposite slices of the periodic neutral box.

*Second form, with the slabs of row 2055 kept.* Let V represent in the same way the response over one slab of thickness b, and let t = 128 b = n/512. Then W may be the conditional mean of the product of the 64 fields V along
half the period, and by Jensen E |W|^2 is at most the mean square of that product in the periodic box.

*Use.* If either mean square is at most 1/7 at t = n/512, on infinitely many calibrated cutoffs, then s <= 1/6 and the purity is at least 36/49 > 457/625, which is what (PUR-io) asks for. There is no supremum over
end slices, no sum over paths and no separate late-time step. Toy tests with one and with two coupled angles (`work/t8/`) show no violation, and equality for translation invariant kernels.

*What it is worth.* The new condition is at least as strong as neutral purity, the neutral half of the seed. For free fields the two agree to first order in s. In the toy kernels with two angles the right side was typically five
times larger than s, with the best choice of W. So this gives a better form of the input, and no way to prove it.

