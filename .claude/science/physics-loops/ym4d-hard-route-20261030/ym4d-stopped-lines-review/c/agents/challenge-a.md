# Challenge A: the statement "no stopped line in rows 656 to 1923 is worth a long run" (six near misses L1 to L6)

Written by one agent without access to the reviewer's reasoning. Paths are relative to `record/`. "L1116" after a row number is the line in `FINISH.md`.
Marks: PROVED / CHECKED = as graded in the record. **MINE** = found or computed here, not in the record, checked by nobody else. GUIDE = numbers, no proof.

Words used everywhere:
- beta = 4/g^2, Wilson SU(2). One loop: beta falls by 11/(3 pi^2) = 0.3715 per unit of log(length), so physical length grows like exp(2.692 beta).
- Phi(D) = 16 log Z(D^4) - log Z((2D)^4), the pressure defect. Small Phi at one size = the seed.
- "Budget 4.04": Theorem T accepts a seed at size exp(kappa beta) if kappa < 2.692 (1 + p/4), where the ultraviolet error falls like (cutoff ratio)^(-p). For p = 2 this is 4.04.

**Verdicts at a glance**

| Line | The "no" | The statement |
|---|---|---|
| L1 solvable model | stands | four corrections |
| L2 one-wall stiffness | stands | three corrections, the most serious ones |
| L3 face model | stands | the number is right, three recorded reasons are missing |
| L4 seed moved in the coupling | stands for the stopped rows | one exception missing, row range wrong at both ends |
| L5 two cutoffs | stands | row list and one reason need correction |
| L6 twisted thin torus | stands | the gap named is not in the rows named first |
| Anything above the six? | not for a long run | one line is missing from the list: descent in the coupling (O1) |

## L1, comparison with a solvable model. Verdict: the "no" stands; the statement needs four corrections

**The no.** Nothing in rows up to 2590 supplies a method for the sign, and I found none. No row after 2538 took up either comparison (search for "MK-Phi" and "(SHEET)" in the log and library).

**Facts to correct.**
1. *"It fails for weak U(1)" is wrong for the second comparison (two-dimensional O(4) sheets).* For Migdal-Kadanoff it is right (`library/opus56-attempt.md:121`). For the sheets, U(1) fails only in a narrow window of the coupling, about 1.01 to 1.12, between the four-dimensional and the two-dimensional U(1) transition (`library/opus56-exercise-2537.md:101`, row 2537 L2645, check 2538 L2646). At weaker coupling the U(1) sheets are massless too and the inequality is not contradicted.
2. *The displayed inequality is too broad.* It needs D >= 2 (b = 2, D = 1 is violated at beta = 2.75 and 3.00, `library/opus56-attempt.md:96-97,113`; b = 3, D = 1 is expected to fail at large beta, `:114`). **MINE:** it is also false at strong coupling. For small beta the leading finite-size term of Phi(D) is 192 D^3 u^(4D), u = I_2(beta)/I_1(beta), for D >= 5 (check 2538, quoted at `library/opus56-exercise-2537.md:100`). One b-step replaces u(beta) by u(b^2 beta)^(b^2). So the right side carries u(9 beta)^(36 D) and the left side u(beta)^(12 D) for b = 3. Exact Bessel ratios put the sign change at beta = 0.169 for b = 3 (0.274 for b = 2, 0.118 for b = 4); below it the inequality fails for every large D. The string tension has the right sign there, the neutral mass has the wrong one. This does not kill the chain, which can stop as soon as the seed holds by hand (proved to beta = 0.816 for the Wilson weight, rows 2186, 2187). It does show that the sign changes inside SU(2) itself, so a proof has to read the size of the coupling. "SU(2) curvature", the note's own reading (`library/opus56-attempt.md:12,121`), is not enough.
3. *"Pass the tests made so far" is thin for the case that matters.* For b = 3 only D = 1 was simulated. b = 3 with D = 2 (sides 6 and 12) and every D >= 3 were never tested (`library/opus56-attempt.md:116`). The scale test that b = 3 passes uses thermal couplings and two stated approximations (`:85`). For the sheets the note itself calls the test weak evidence (`library/opus56-exercise-2537.md:104-105`).
4. *"It comes down to (11/pi^2) log b against 1 - 1/b^2"* holds for Migdal-Kadanoff at large D only. (b = 2: 0.773 against 0.750; b = 3: 1.224 against 0.889.) At fixed D and beta to infinity the logarithms cancel and a tree-level number F(D) - F(bD) decides (`library/opus56-attempt.md:71`). For the sheets the two numbers are 2.692 and pi, a different comparison.
5. "Budget 4.04" is a GUIDE figure (`library/gap-shrink-box-fable.md:181`), and the step from Phi to the seed quantity of Theorem T "is not written out" (`library/opus56-attempt.md:65`).

**Was the sign tried before? Yes, in rows the statement does not name.**
- Row 1390 (L1481), `library/gap-dim-carry-fable.md:119-168`: a true theorem that refining one direction lowers Z, with an explicit matrix example (Remark NOSIGN) that it gives no sign for a quotient. Check 1393 (L1484), `library/gap-dim-carry-check-astra62.md:49`: NOSIGN holds.
- `library/gap-constraints-max.md:265-267` (B6): trace inequalities lower the trace and the top eigenvalue together; dead for the ratio.
- Row 1025 (L1116), `library/gap-cr-tomboulis-max.md:680,758,793,876`: bond moving has no sign on the twist ratio for Z_2 (proved), and the exact second-order form gives a difference of variances without a sign; "Routes worth doing": none for this.
- The later note tried convexity, correlation inequalities and a finite-size expansion, and calls the large-D form "close to a renaming" of the scale-stepping statement (`library/opus56-attempt.md:127-129`).

**Attempt to overturn the no (MINE), and why I do not.** The budget lets the sheets sit at a *stronger* coupling: Phi_4(D; beta) <= 8 D^2 Delta(D; c beta) is still useful for c up to 4.037/pi = 1.285. For c above 1.12/1.011 = 1.11 the U(1) window closes, so weak U(1) no longer forbids a proof that works for all groups. This variant is not in the record. It still has two objections. (a) In five dimensions the same comparison must fail, because five-dimensional SU(2) has a massless phase and the two-dimensional O(4) model never does; so a proof must use d = 4, and nothing on file does. (b) No path joins the two theories with a sign: freezing the planes leaves flat holonomies (`library/opus56-exercise-2537.md:106-107`) and leads to the face model of L3, whose length is far too long. So it is a better *statement*, not a method. Worth a cheap numerical test at most.

## L3, anisotropic face model. Verdict: the "no" stands; its reason is right (I checked the number); the statement leaves out three older reasons

Model: one of the six plaquette orientations has infinite coupling (beta_L = infinity). The plaquettes that share one direction with it have coupling beta_M, the opposite orientation has beta_T. (MON-L) = the open comparison "the isotropic theory has at least the mass of this model".

**The number exp(11 beta) holds (MINE, GUIDE at one loop, own derivation).** With the plane frozen the model is a two-dimensional sigma model with one SU(2) field per transverse site, divided by a common rotation, with a left-invariant metric given by beta times the lattice Laplacian of the transverse plane. I integrated the one-loop flow of that metric until it collapses. ln(length)/beta = 11.13, 11.11, 11.09, 11.08 for transverse size 4x4, 8x8, 16x16, 32x32. Control: a single sheet gives the known exponent (pi per unit of stiffness). So the model's length is about exp(11.08 beta) for every fixed beta_T/beta > 0. It would fit Theorem T only with an ultraviolet error rate p >= 12.5. (At beta_T = 0 exactly the sheets decouple and the exponent is pi, inside the budget; that is the second half of L1.)

**The record does not contain this number.** It says "No file gives it a rate" (`library/gap-mech-k2-solve-fable.md:136-137`). Row 1115 (L1206) reads the same direction from stored data: the face is stiffer than the decoupled sheets.

**Reasons on file that the statement does not mention.**
- (MON-L) has no mechanism, and on small boxes it is false at large coupling: row 1085 (L1176), confirmed by independent code in rows 1087, 1088 (L1178, L1179): beta_T = 0, beta_M >= 8.5 to 9. At equal couplings the sign turns at about 3.97, 3.59, 3.47, 3.43, 3.42 for box sides 2 to 6 (rows 1089, 1090, L1180, L1181; GUIDE). All of these are above the window 2.3 to 2.6, so this limits the claim and does not refute it there.
- Even with (MON-L) the seed would not follow: a comparison of decay rates says nothing about multiplicities or flux sectors on a finite torus. Check 1550 (L1641), `library/gap-mech-k2-solve-fable-check-astra62.md:17`: FAILS as a replacement in the original way.
- The neighbouring region (small beta_T, large beta_M) holds no continuum limit: row 1066 (L1157), given its quantitative seed.

**Loose ends I looked at.** Check 1061 (L1152) reopened two vectors of row 1053 that the author had called renamings: V2 (seed near the decoupled sheets) and V4 (infrared measure first, then an asymptotically free refinement). V2 was then closed by row 1066. V4 is discussed under the open question below. The corner with only the mixed plaquettes switched on (rows 1103 to 1107) needs the open entropy bound (F4-KP), and comparing with it would bound the mass from the wrong side.

## L5, comparison of two cutoffs, (A1) / (UNIV-K). Verdict: the "no" stands; the row list and one reason need correction

(A1) = the log partition function on two fixed physical tori changes from cutoff K to K+1 by a volume term plus an error that falls geometrically in K. (A2) = a seed at every coupling above one window coupling, with a size that grows at most like exp(c beta).

**"Stopped partly for wrong reasons": correct.** Check 1596 (L1687), `library/gap-univk-skeleton-check-astra62.md`: three stop reasons of row 1586 fail: "27 necessary leaves" (`:55`), "volumes exponential in K are needed" (`:61`), "retire (A1) because of the drift model" (`:76`). The decision itself holds (`:13`) because (A1) alone gives no seed.

**"It was taken up by rows 2065-2081": only in part.**
- Those rows took up a different, weaker statement for another consumer (M2b, then (J), then (10)): `FINISH.md` L2150, L2155, L2160, L2164, L2166. They got the comparison on boxes that grow with the cutoff, at rate 1/beta^2, not a geometric rate, and nothing at a fixed physical side. They were called unchecked as late as row 2193 (L2525), which is a further attempt that the statement misses.
- The direct continuation of L5 is another set of rows inside 656 to 1923 that the statement misses: the "carry" ladder, rows 1711, 1718, 1737, 1738, 1756, 1758, 1760, 1762, 1772, 1775, 1778 (`library/ladders/CARRY.md:7-16`). Two of its steps were proved and then found empty (checks 1737, 1756). Its last step (CA2f, `:16`) is open and was never queued.
- The geometric rate itself was **never attempted**. Row 1414 (L1505) was "Not run: deferred by the owner". Its target, Lemma AGE (a remainder coefficient read long after its birth decays geometrically, `library/gap-univk-skeleton.md:259`), appears in no later row up to 2590.

**Why the no still stands.** Lemma AGE and (GEO) are specific and untried, and the killing tests do not apply (the statement is about short distances and should also hold for U(1)). But its only reader is Theorem T, which also needs (A2) at every coupling, not just "an infrared seed" (`library/gap-shrink-box-fable.md:156,177`). All candidates for (A2) in the record are open without a method (L1, L3, L4).

**One case in which "nothing without an infrared seed" is too strong (MINE, argued).** If (A1) came with explicit constants, one finite certified computation at one base cutoff would replace (A2): Lemma ONE-K only needs the seed for the couplings of one cutoff K_0 (`library/gap-shrink-box-fable.md:169-173`). The record is very far from this: the weak-coupling construction starts only at beta above 2^2800 (`library/ladders/FLOOR.md:3`). I come back to this under the open question.

## L6, twisted thin torus. Verdict: the "no" stands, for a stronger reason than the one given; one fact needs a date

**Fact to correct.** The rows named first (679 to 880) do not contain "a gap for a small torus with a twist". They have a gap at least 1/(12.4 n) only for observables even under the centre flip, only for even base sides M up to a finite M_1(n, beta), and only for beta above about n^54 log n, n = number of thin sites (row 862 L949, check 880 L967). The gap for every base side came later: row 2453 (`library/opus56-free-b.md:576-578` gives the place) and row 2570b, Theorems W and S (L2678, unchecked). Theorem W is in substance a published result (T. Misumi, arXiv:2612.00849, 1 December 2026, as read in `library/opus56-free-b.md:571-575`).

**"No step enlarges the torus": right, and the record says why. The statement does not.**
- `library/gap-ac-lat.md:51,85` (row 678): free fields with the twisted periods have every structural property used, and their gap falls like pi/n. So no argument from positivity and embedding alone can take n to 3n.
- `library/gap-ac-lat.md:167`: the three ways to cross (in n at fixed coupling, by a finite-box test, in the coupling at fixed n) each fail at the entrance, with a counter-model for each. The third way is L4 for a slab. So L6 is not a separate line; it needs L4 (or L1) in a slab.
- Doubling along a twisted direction does not give a trace of squares (`library/opus56-free-b.md:508-509`; row 1004 L1095, Lemma TW).
- A sharper test than U(1), with the same group, action and twist: if one thin side is longer than the other by about 2.7 sqrt(beta), SU(2) itself loses this gap (`library/opus56-free-b.md:815-873`, one loop and Monte Carlo, unchecked). So a step "(n1, n2) has a gap, hence (2 n1, n2) has one" with constants that ignore the shape is false.

**Attempt to overturn (MINE).** At a fixed number n of thin sites, a larger physical torus is just a smaller beta, and the interval between strong coupling (0.816) and beta_0(n) is compact. For n = 2 or 3 one could try to cover it by certified computations. That would prove a gap at every coupling for a slab two or three sites thick. It says nothing uniform in n, so it is not on a path to the seed. I do not propose it.

## L2, one-wall stiffness. Verdict: the "no" stands, but this is the statement with the most errors

H_1w(a) = response of a slab of thickness a when one wall is rotated. The wish: it drops by a fixed amount each time the slab doubles.

**Facts to correct.**
1. *"The inequality is open" leaves out what is known on both sides.*
   - **Proved and checked in a range of sizes** at weak coupling: from beta^(1/30) to about beta^(1/15) the stiffness falls at the full one-loop rate. Row 2312 (L2398, `library/cmtel-wallrunning.md:258`), checks 2317 (L2403) and 2318 (L2404). So the later work went further than rows 2060-2091, and the statement does not name it. (Related later rows: 2212, 2235, 2248, 2275, 2294.)
   - **False on the one-site torus** for large beta: the drop tends to -13/4 (hand proof, `library/gap-p4-1w-carbon-check-astra62.md:90-105`, check 2091 L2176; `library/gap-h1w-var-astra62.md:45`); numbers -0.023, -0.467, -1.017 at beta = 2, 4, 8 (`:28`, guide).
   - **False when the stiffness is already small**: at strong coupling doubling the height multiplies H by 2 (row 2235 L2321).
   - On a 4^3 torus the measured drop is positive at beta = 1, 2, 4, 8: 0.297, 0.444, 0.346, 0.324 (`library/gap-h1w-var-astra62.md:71-76`, guide).
2. *"Row 2090 ended it under a rule that is now gone" is only half the reason.* Row 2090 (L2175) reports that its own method (a trial field) fails at beta = 2 because the costs exceed the gain (`library/gap-h1w-var-astra62.md:84,169`). The rule (13(c)) then ended the line.
3. *"A full proof would give only the flux half" is not proved for the Wilson law.* Theorem K needs the stiffness bound for **every** pattern of couplings (beta >= 2^1024). Check 2254 (L2340) fails its extension: "The homogeneous-only exit remains open" (`library/cmteh-checkmixture-astra62.md:5,22,108`). Check 2076 (L2161) says the same of its item 2: "pure Wilson may still use action relations, a neutral-measuring monotone, or Phi itself" (`library/gap-exit-check-astra62.md:157-170`). Correct wording: nobody has an exit from a small stiffness to the neutral sector.
4. Rows 1183 and 1232 do support "the gap clause does not need a flux input": one neutral estimate suffices in either flux alternative (L1274, L1323).

**Is there an untried step? Yes, one, and it does not change the verdict.** Row 2312 names it: a one-sided bound on how the response changes with the bare coupling, I_s(b) >= -C (1 + log s)^2 / b^2 for beta <= b <= s^16 at s = exp(sqrt(beta)) (`library/cmtel-wallrunning.md`, its formula (9)). Check 2317 calls it the named next step and holds back any attack "until the committee answers whether there is an exit" (L2403). No later row attacked it. It is specific, it fails for U(1) for the right reason (no logarithm), and it would carry the one-loop drop from sizes beta^(1/15) to exp(sqrt(beta)).
Why I still say no: exp(sqrt(beta)) is far below the physical size exp(2.69 beta); the bound says nothing in the region of order-one coupling, where the difficulty is; and even at the physical size there is no exit to the neutral sector (point 3).

## L4, moving the seed in the coupling, (VIR-band). Verdict: the "no" stands for the stopped rows; the line itself is alive and is the record's present main line

Statement of the line: on one large cube the thermal part of the partition function changes with beta at most at a rate K, K independent of the size, with the integral of K below about log(size). Then a seed at strong coupling can be carried to larger beta (Theorem TR, `library/gap-mid-max.md:120`).

**Check of the facts.**
1. *"Every proved rate bound grows with the volume"*: right for the full Wilson action (`library/gap-mid-max.md:166`; `library/gap-vir-sc.md:155`; rows 2585, 2586, L2693, L2694). There is one exception the statement should name: without spatial plaquettes the rate is proved, sharp and the same for every box, for time-like coupling up to 2 (Proposition EL, `library/gap-vir-sc.md:82-85`, row 710 L797). So the growth comes from one place only, the spatial action of the vacuum (`:155`).
2. *"The same question is running now"*: right in substance. Line R of row 2583 (L2691) asks for the rate only for thermally occupied levels, which is weaker. After rows 2585 and 2586 it is open: every proved price still grows with the box, and nothing proved separates SU(2) from U(1) (`library/plan-2583-R-astra63-check.md:11,244`).
3. *"Rows 1924-1950"* is too wide. (VIR-band) is treated in rows 1924, 1927, 1928, 1929, 1931 and 1947. Rows 1930 to 1940 are mostly about other steps, and rows 1941 to 1946 are a different stopped line (staple comparison), closed in its simple form by a proved counter-model (Theorem SPIN, row 1944 L2029, check 1946 L2031).

**Reasons for the "no" that the statement does not give.**
- A checked kill test: the one-well SU(2) weights of Theorem TWIN violate the budgeted rate (`library/gap-middle-solve-fable.md:118,134`, check 1929 L2014). A proof must use a number of the Wilson weight.
- (VIR-band) as written stops at beta = 2.2 (`library/gap-band-mid-fable.md:153`). That is a lattice gap at fixed couplings. The seed needs the rate for all larger beta, at most about 4.04 per unit of beta, and also (A1).
- A size-free bound of this kind, without a good number, is equivalent to "a seed at every coupling" on compact ranges (row 2573 L2681, for the close variant (ACT)). Only the number has new content.

**Attempt to overturn.** I looked for a specific step from the old rows that the new line does not contain. The only one is a cheap test, not a long run: measure the thermal plaquette shift on cubes of side b and 2b at the same cold time, beta = 1.0, 1.5, 1.9, 2.2 (`library/gap-band-mid-fable.md:187`).


## Open question: is there a line in rows 656 to 1923 that I would put above the six?

**Short answer.** For a long run: no. But the list of six is not complete. One stopped line that it does not name ends nearer to the seed than L3 and L4 do: *descent in the coupling* (O1 below). It has no method at its hard step, so I do not recommend a run for it either.

### O1. Descent in the coupling (rows 720 part 3 and 1610 to 1649; later 2350 and 2352)

**Idea.** Keep one lattice. At the coupling beta_K of the continuum trajectory it is the box in which the seed is wanted. At a larger coupling beta_h the same lattice is a physically small box. Lower the coupling from beta_h to beta_K and show that the box gets cold fast enough. L4 is the mirror image: it goes up from strong coupling.

**What is on file.**
- Theorem TR-down: if the box is cold at a long time at beta_h (hypothesis HOT), and the cold thermal sum follows the coupling at a sufficient rate on the way down (hypothesis VIR-down), the seed follows. Row 1610 (L1701, `library/gap-direction7-fable.md:112-117,200-207`), check 1613 (L1704): holds.
- Three points in its favour. It ends at the seed itself, on the trajectory. It uses one lattice, so it needs no comparison of two cutoffs (L5) and never meets the lattice-only region near beta = 2.2 (`:120-122`). There is no loss per scale.
- The free photon fails it (one-line proof, `:136`). Weak U(1) and five dimensions fail it by argument (`:137-138`; check 1613 narrows both).
- It was stopped by "a judgement from the record, not a theorem" (row 1649 L1739; row 1641 L1732). Check 2026 later graded that stop, read as a universal one, as a gap: "Wilson-specific VIR-down remains open" (`library/gap-obscheck-medium-astra62.md:98-100,255`).
- On 8 December it was taken up again in a better form, for the pressure defect Phi (row 2350, L2441). The hot end is now a checked theorem: Phi is bounded at every late cutoff (rows 2299, 2306, L2385, L2392). The chain from the open steps to the gap is proved in the Lean kernel. The step that carries the difficulty (called B) reads: there is one width Delta such that, on every late lattice, "Phi at most S_1 at coupling b'" implies "Phi at most 1/100 at every coupling b with b_0 <= b <= b' - Delta" (`library/cmteu-campaign.md:203,502-508`).

**Strongest objection.** Nobody has a mechanism for B, and the record has looked twice.
- Row 2350 says so itself (`library/cmteu-campaign.md:25,533`). Check 2352 (L2443) refused the second stage: "There is no untried mechanism and no proved Wilson bound on that width" (`library/cmteu-campaign-check-1.md:162`). It also shows by an example that the full width statement is strictly stronger than the seed in the general class of models (`:125-137`), and it withdraws several of the claimed separations from U(1), five dimensions and the twin models (table after `:105`).
- In the older form the rate condition, integrated along the level curve, *is* the seed, as an identity (Proposition EQ-down, `library/gap-direction7-fable.md:128-131`).
- The rate has to be of order one, about 2.7 per unit of beta. Sign arguments give about 1/beta (row 1619 L1710, `library/gap-vir-down-fable.md:125,222`). Data from finitely many loops cannot bound the part of the spectrum they do not see (row 1638 L1729, check 1640 L1731).
- The one part that could start today is the weak half (box coupling still large; "not built" in `library/gap-direction7-fable.md:149`, "no proof on file" in `library/cmteu-campaign.md:202`). Without B it gives nothing.

**Verdict.** Nearer to the seed than L3 and L4, because less would be left to prove afterwards. But it asks for something stronger than the seed, and there is no method. So it gets no long run. A future run would need one new input first: a proved lower bound, of order one, on how fast the cold levels fall with beta (in substance the reopening condition written in row 1641).

### O2. The signed step between two box sizes at one cutoff ("uniform STEP-1", rows 1818 to 1884)

Claim wanted: the purity defect falls by a fixed amount when the box side is multiplied by L, uniformly in the cutoff.
- For: the one-loop sign is right and it reads group and dimension. The gain is +11 log L/(8 pi^2) g^2, zero for Maxwell, reversed in five dimensions (rows 1826, 1827, L1915, L1916; coefficient confirmed by check 1831, L2529). One reason for dropping it was too broad (check 2023 item W11, `library/gap-obscheck-weak-astra62.md:123,156`).
- Against: at a fixed physical size the box coupling is of order one, so the weak-coupling sign is not at the place where it is needed; the form for all sizes "is the order-one band itself" (check 1831). It was in fact taken up again: rows 2032 to 2057 and 2191. Check 2057 (L2142): the chain of reductions holds, but each new input is strictly stronger than the one it implies, "stop extending this chain". Row 2191 (L2280) tried the last condition directly and stopped at a signed average over the exterior. Nothing later.

### O3. Explicit constants plus a finite certified computation (rows 1418 to 1468, 1751 to 1757, 1859 to 1922)

This is the line that the changed rule on computer-assisted steps (forbidden until 20 November, allowed since) could have reopened, so I checked it with care.
- What it would need: a weak-coupling block step with explicit constants down to a moderate threshold, then certified steps through the order-one region.
- Against. (a) The only construction on file starts above beta = 2^2800, and the attempt to repair its own form ends above 2^3074 (row 2124 L2212). The best explicit design guesses a floor of 10^4 to 10^6 (row 1859 L1945), and the explicit step designed for it fails its own test (row 1922 L2007, row 1926 L2011). (b) A finite list of cutoffs never proves a statement about infinitely many (`library/gap-obscheck-medium-astra62.md:33`). The one-cutoff version needs L5 with constants, and its box has at least 1.2 x 10^17 sites on a side (row 1326 L1417, main verdict held by check 1331 L1422). (c) With the exterior frozen, a block has no gap uniform in beta, because a second well exists (Theorem WELL, row 1753 L1843).
- Check 2026 leaves one door open: "finite certificates with uniform coverage" are not excluded (`:246,250`). Nobody has described one.
- In the rows before the rule changed (656 to 1328) I found no line that was stopped *only* because computers were forbidden.

### O4. "Infrared measure first" (vector V4 of row 1053)

Start from a coarse measure that has a gap, and refine it so that the fine measures are asymptotically free.
- For: its author closed it as a renaming (`library/gap-wall-vectors-max.md:189-191`), and check 1061 found that argument false (`library/gap-wall-vectors-check-astra.md:460-478`). Among the lines I looked at, this is the one whose printed stop reason failed outright and that got no further work after rows 1068 and 1071 (L1159, L1162).
- Against: check 1071 explains why there was none. The free construction is possible but need not be Yang-Mills. Once the refinement is tied to the Wilson trajectory, the idea "renames the trajectory's open infrared statement". There is no concrete first step.

### Other stopped lines I looked at, one line each

- **Strong edge** (rows 1840 to 1908): stopped by the owner's resource decision, with a cap near beta = 1 that checks 2022 and 2026 found too broad (`library/ladders/SU2.md`, entry 2026-11-29T22:35:15Z). The later work moved the edge from 0.504 to 0.816 (rows 2186, 2187), so this stop *was* premature. It does not change the answer: the seed needs couplings that go to infinity.
- **Background-field bootstrap** (BG-SD-FLOW, rows 1834 to 1851): declared dead too broadly (check 2023 item W13), redone in row 2375 (L2467), checked in row 2386 (L2478): the tested systems fail, a signed Wilson bound is missing, and no transport to the seed exists.
- **Vacuum log-Sobolev line** (rows 931 to 984): its supremum form cannot give the seed (Theorem D2, row 977 L1064, check 979 L1066). What stays open is a contraction rate uniform in the cutoff, which implies the seed and has no method (row 982 L1070, check 984 L1072).
- **Local decoding of electric flux** (rows 859, 887, 891, L946, L974, L978): a real theorem about nested blocks, but it gives the flux half only, and its starting value is open.
- **Frustration bootstrap** (row 859 idea 4; rows 1967, 1984, 1991, L2052, L2069, L2076): a conditional area law only, not the neutral sector.
- **Free-wall engine** (rows 898, 907, 909, L985, L994, L996): conditional; its two wall inequalities are open for Wilson at every beta.
- **Rank bound at two periods** (RANK, rows 1707, 1712, 1735, L1797, L1802, L1825): on hold; it would imply purity, and nobody knows a supplier (`library/gap-obscheck-medium-astra62.md:116-118`).
- **Smoothed frustrated cell** (rung S1 of the SU2 ladder; dropped in row 1814, L1903): a scheduling decision, reopened on paper by check 2026 (`:43,248`), but its last reduction is equivalent to its own open half (row 1805 L1894, check 1809 L1898).
- **Typical-field stiffness** (rows 1141, 1283, 1387 to 1389, L1232, L1374, L1478 to L1480): a proved estimate on physical boxes that separates SU(2) from U(1) (check 1387). It holds in five dimensions too. Its named next step (decay of the force covariance on a distant shell) is specific and open, but "no on-file neutral-trace or mass-gap argument consumes it" (check 1389).
- **The owner's tiling idea** (rows 1273 to 1305): even its open step loses a factor 1/2 per doubling (check 1305 L1396).
- **Level convexity** (row 1021 L1112), **centre-circle lower tail** (rows 1556, 1585, 1597, 1598, L1647, L1676, L1688, L1689: flux half only), **local infrared statement** (rows 1713, 1723: it contains the decay itself): each is the hard step under another name, or serves the flux half only.
- **The seed-solving chain** ended by the owner's "Yes, switch" (row 1378 L1469): checks 1374 and 1376 had found its sufficient estimates equivalent to the seed.

## Additions to the sections above

- **L4.** The row range in the statement is also too narrow. It leaves out the mirror line, rows 1610 to 1649 (O1).
- **L5.** I checked that the last carry step (CA2f) has no row: no hit for `CA2f` in `FINISH.md`.
- **L5, the best argument against the "no" (MINE).** L5 is the only one of the six that needs no new idea about confinement, and it is not a private need: L1, L3 and L4 all reach the gap through Theorem T, so all three need it too. If one of them ever got a method, L5 would be the next thing to prove. Until then its product has no reader, so I still say no.
- **L1.** The hand range "beta up to 0.816" is for the Wilson weight. One Migdal-Kadanoff step leaves the Wilson family, so a chain of such steps cannot use it without a further comparison (MINE).

## All factual errors and overstatements in the six statements, in one list

1. **L1, "It fails for weak U(1)".** Right for Migdal-Kadanoff, wrong for the two-dimensional O(4) sheets: there U(1) fails only for couplings of about 1.01 to 1.12 (`library/opus56-exercise-2537.md:101`).
2. **L1, the displayed inequality.** It needs D >= 2 (`library/opus56-attempt.md:96-97,113-114`). At strong coupling it is false for large D (b = 3: below beta = 0.169; MINE).
3. **L1, "pass the tests made so far".** The case b = 3 with D >= 2 was never tested (`library/opus56-attempt.md:116`).
4. **L1, "(11/pi^2) log b and 1 - 1/b^2".** Only for Migdal-Kadanoff at large D (`:71`). For the sheets the numbers are 2.692 and pi.
5. **L1, omission.** The sign was already tried: rows 1390 and 1393 (`library/gap-dim-carry-fable.md:119-168`, `library/gap-dim-carry-check-astra62.md:49`).
6. **L2, "is open".** It is proved and checked for sizes from beta^(1/30) to about beta^(1/15) (row 2312 L2398, checks 2317 and 2318, L2403, L2404). It is false on the one-site torus at large beta (`library/gap-p4-1w-carbon-check-astra62.md:90-105`) and at strong coupling (row 2235 L2321, author's proof, unchecked).
7. **L2, "Row 2090 ended it under a rule that is now gone".** Only half: its own method failed at beta = 2 (`library/gap-h1w-var-astra62.md:84,169`).
8. **L2, "would give only the flux half".** Not proved for the Wilson law (check 2254 L2340, `library/cmteh-checkmixture-astra62.md:5,22,108`).
9. **L3.** The number exp(11 beta) is right (I get 11.08 to 11.13), but it is not in the record, which gives no rate (`library/gap-mech-k2-solve-fable.md:136-137`). The recorded reasons are missing from the statement: the comparison is false on small boxes at large beta (rows 1085, 1087 to 1090), and a decay rate would not give the seed (check 1550 L1641).
10. **L4, "every proved one does".** One exception: without spatial plaquettes the rate is proved and free of the volume, for time-like coupling up to 2 (Proposition EL, `library/gap-vir-sc.md:82-85`).
11. **L4, rows.** Rows 1941 to 1946 are a different line. Rows 1610 to 1649 are missing.
12. **L5, "was taken up by rows 2065-2081".** Only in part: those rows treat a weaker statement. The direct continuation is rows 1711 to 1778 (`library/ladders/CARRY.md:7-16`). The geometric rate itself was never attempted (row 1414 L1505).
13. **L5, "gives nothing without an infrared seed".** Too weak in one way: it needs a seed at *every* coupling above one value (`library/gap-shrink-box-fable.md:156,177`). Too strong in another: with explicit constants, one finite computation at one cutoff would do (`:169-173`).
14. **L6, "A gap exists at weak coupling for a small torus with a twist".** Not in the rows named first. They have it only for flip-even observables, even base sides up to a finite size, and beta above about n^54 log n (row 862 L949, check 880 L967). The general form is in rows 2453 and 2570b; 2570b is unchecked.

## What I did and did not do

- I followed each of the six lines to its last row, and I searched the log for the stop words named in the task ("parked", "stopped by the rule", "change of plan", "owner", "budget", "not queued", "equivalent") and for "held", "deferred", "dropped", "withdrawn", "superseded". I read the direction rows and the ladder files. I did not read all 1268 rows.
- I did not re-prove any theorem of the record. "Holds" means the record's own check says so.
- Items marked MINE (the strong-coupling sign change in L1, the one-loop exponent in L3, the variant with a shifted coupling in L1, the remark on explicit constants in L5) are unchecked.
- No lattice simulation was run. No forbidden file was opened.
- One empty temporary file (`.edit_tmp.py`) was created in `work/agents/` by mistake at 10:29 and removed at once. Nothing else was written outside this file.
