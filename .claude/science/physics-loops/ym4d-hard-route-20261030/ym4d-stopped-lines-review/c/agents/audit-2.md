# Audit of `work/table.md`, entries 43 to 83

How to read this file. One short section for each entry that has a problem. "L" numbers are lines of `record/FINISH.md`; note names are in `record/library/` unless a path is given. "Matters" says how much the problem changes for the question "is any stopped line worth reopening?". The list at the end names the entries that I found right, the entries that I did not get to, and the steps of kind 3.

One source is used many times below and is not used in the table: the record's own audit of its obstructions of 1 December (rows 2022 to 2026, L2107 to L2111; notes `gap-obscheck-*.md`; citation pass in row 2036, L2121). It re-scoped 18 "medium" and 11 "high" stops. Several entries of this half repeat a wording that this audit withdrew.

## Entry 55, (T-down), (VIR-down)

The verdict (parked) follows. Three statements need repair.

1. "It restarts **only** with a lower bound on the rate at cold points" repeats a "reopen only" that the record withdrew. Row 2026, item K5 (`gap-obscheck-medium-astra62.md`:98, 100): "GAP as a universal stop"; "The 'reopen only' at check 1640:144–145 is a proposed trigger. A Wilson-specific hidden-fraction bound, other observations or a signed period comparison can reopen it."
2. The entry names one open input. The record names four. `gap-direction8-fable.md` (row 1643, L2531), "Verdict on row 1649", proposes the wording: "Its open inputs are (HOT), a weak-coupling carry below the release's floor, a uniform positive rate on the band, and the same on the infrared stretch. None has a method. The line is the thermal seed plus sign conditions ... not a reduction." So a lower bound on the rate at cold points of the band would not finish the line.
3. "Lean proves that its two open steps imply the gap" leaves out a hypothesis and the main finding of the check. The Lean theorem takes a third unproved-in-Lean input, the anchor A (L2441: "Not proved: node A in the kernel (hand proof rows 2299/2306, checked ...)"). Check 2352 proves that the pair of open steps asks for more than the seed: "The combined width is strictly stronger than the calibrated seed in the comparator class" (`cmteu-campaign-check-1.md`, table "Open-node judgements", node B). That is a better reason for the stop than "no untried mechanism".

Also: "It renames the crux" is said of the test route (E1) only (`gap-vir-down-e1band-check-opus.md`, section 3.4), not of (VIR-down). And the reduction to the order-one step is "a judgement from the record, not a theorem" (L1739). Matters: little for the verdict, but the "only" should go.

## Entry 63, exact transport of the carry (CONT, CT4)

The first sentence is right. The other two are not.

1. "The missing piece is an explicit weak-coupling step" is wrong as a description of what is missing. The design itself lists more: "(W-par) and its constant C; (BC); (LOC); (IR-X) for a ball of effective actions at aspect 512; p_2; ... the precision of dual certificates for conditional block expectations; ..." (`gap-cont-ct4-fable.md`:211). The check adds that row 1751 "proves none of these decrement bounds in O", the order-one group (`gap-cont-ct4-fable-check-astra62.md`:60), and names a further "missing input": that the end densities satisfy the common realization (:112). The order-one steps are the hard part, and they were attacked and stopped: the certificate for the head coupling from positivity duals is dead for the tested kind (row 1787, check 1811), the raw gap criterion fails on [2, 8] (row 1808, check 1816), closure of the class is open (rows 1783, 1810, 1813). The landing step was attacked too. Row 1912 supplied (IR-X) for a ball of effective actions, but only for period-compatible families, "which no scale chain is yet shown to produce" (check 1916, L2001). Rows 1951 to 1964 then tried to land in that ball: with the common volume constant set aside, an exact block step can enter it from any coupling, and for that reason "ENTRY CARRIES NO INFORMATION about the Wilson model" (check 1964, L2049). Two of the listed inputs were supplied later and are no longer missing: (BC), and a positive bound for p_2 (row 1849; check 1856, L1942: "closes (BC)"; p_2 >= 1/215000, with one lemma below it argued only). The same check rejects the claims that (LOC) and the fluctuation gap at order one were closed too. None of this is in the entry. It sends the reader to the weak side, which is the smaller half.
2. "rows 1787, 1794 and 1801 bound its probability" is too strong. Row 1801 bounds another class (frustrated fine plaquettes). Check 1816 says that the well of row 1753 itself is not in it: "two certified wells (row 1753 realization, row 1804 chimney) are unmarked and NOT absorbed" (L1905). Rows 1794 and 1787 bound the class that contains it, but only by 0.70 at beta = 2 and 0.19 at beta = 4 (L1876). Row 1804 then found more wells, and "The integrated weight of the newly exhibited exteriors is open" (`gap-su2-necessity-astra62.md`:238). Check 1800 lists "control of all second wells" as open (L1889).
3. What the second well does and does not kill is better stated by its author: it kills a gap bound that is uniform in beta; "order-one steps are not killed", because the barriers found are at most about 0.05 beta (floats, a local search; `gap-cont-wellsearch-fable.md`, section 7 and RESULT).

Verdict (parked): follows. Matters: medium. A reader would look for the missing input in the wrong place.

## Entry 64, FLOOR ladder

The reason given is that of row 1793, not of the stop at row 1803, and it is too narrow. Rows 1796 and 1798 proved the same failure for averaged blocks too: "no finite repeat threshold for whole-face kernels (3), including the Poisson average (3a) ... nor for nonlinear means (8), including the logarithmic mean" (L1885). Rows 1799 and 1803 then showed that the block of the public account, read by a Wilson plaquette fit, has a label that grows, and that a block with a local readout has a floor of 1/2 whose decrement is an artefact of the change of variables (L1888, L1892). So "a thin straight path" understates what was excluded. The scope of all four is "map **and readout** pairs", not maps (row 2026, item W3, `gap-obscheck-medium-astra62.md`:61-68).

"where the sign of the first step is proved": true, conditional on row 2389 (checked in 2404). But check 2428 says that the certified number "is not a per-step decrement" and is "mostly a first-step scheme constant" (L2536). The entry should say so, because its wording reads like progress on the flow.

Missing: the next step that rows 2425, 2427 and 2428 name, "a stiffness estimate for the second induced law". See the list of kind 3 at the end. No later row takes it up (search of all rows after 2430 for "second induced law", "block step", "weak side", "weak endpoint": no hit).

Verdict (parked): follows. Matters: little.

## Entry 65, SU(2) block ladder

The two facts are right. Two things are missing.

1. The first rung of the ladder, S1 (a signed response of one smoothed cell to the length of the time period), is not mentioned. It was not excluded. It was dropped by a direction row (1814, L1903), and the record's audit says: "S10 · GAP as an exclusion. OpenAI direction row 1814 makes a scheduling decision. ... A new signed period comparison, cancellation between contributions, or a different observation can reopen the rung" (`gap-obscheck-medium-astra62.md`:43, 45). The real reason for S1 is check 1809: its reduction is equivalent to the open half of S1 itself (L1898).
2. "The product form fails" is the product over **bad cells only**. The note and its check name what stays open: a return "with connected supports allowed to cross good cells", analytic closure, and any bound on the coupling after blocking (`gap-su2-o1rep-astra62.md`, ladder update; `gap-su2-o1rep-astra62-check-opus.md`, item (g)). I found no later row that tries it. See the list of kind 3.

Verdict (parked): follows. Matters: little.

## Entry 66, calibrated averaged block (BG-SD-FLOW)

The verdict "rightly stopped" does not follow from the text of the entry, and the text is behind the record.

1. "Dead for the straight block only" repeats a stop that the record withdrew. The kill used the U(1) twin as a veto. Row 2023, item W13: the common sign holds "but FAILS as a veto; REOPEN separate SU(2) estimates, other profiles, calibrated blocks" (L2108; `gap-obscheck-weak-astra62.md`:127, 157). Row 2024 says that "'dead at every s'" goes "beyond the tested truncations" (L2109).
2. The entry says that the calibrated block "was undecided and not even defined" and then only that the line "was taken up again". It should give the outcome, because the outcome is the only real reason for a stop. Row 2375 (check 2386) defined such a block and proved that it misses the window at beta = 2 for 0 < s <= 6/5. Row 2390 (check 2405) proved for the calibrated polar block at s = beta = 2 that the coupling falls by more than half in one step, so "this refutes the three-coupling enclosure for that block and schedule" (L2482).
3. Neither result closes the line. The upper edge y/2 of the window was a guess of the person who set the test: "The bracket [0.032, y/2] is my choice to exclude collapse; GUESSED as a threshold" (`gap-bgsd-reconcile-opus.md`, section (d)). Check 2405 says: "Other blocks, other strengths, and the true-law band at β = 4 and β = 8 stay open" and "No negative result rejects a wider statement than the one tested" (`redo-2022-2-check.md`). By the table's own definition this is "rightly parked".

Matters: medium for the verdict, little for the gap: the target is one step on a small torus, and the check adds that the iteration ("entry, return, and exit") was not built.

## Entry 69, weak-side block designs, (CURV-L)

The verdict (parked) follows. The main reason given does not carry it.

1. "its cheapest price is 326700 against 313600 for the older design" compares with a design that is itself dead. 313600 is the conditional floor of row 1860. That design's own test failed: its first decrement lies in [0.7523, 0.7967], the allowed window is [0.3457, 0.4707] ("row 1860's single window FAILS", check 1903, L1989). The record's audit says the same: "313600 was the budget of another conditional design whose single window failed" (`gap-obscheck-medium-astra62.md`, item W6, :72-74). So a higher price than the older design stops nothing. The audit also corrects the number: 326700 is "a **lower** price", not the cheapest price, and it tells the record to replace "dead" by "fails the cheaper-than-313600 linear-price test" and to "reopen finite-radius loss, different marks or orders, and a conditional repeat floor above the old budget". Rows 2023 (L2108) and 2029 (L2114) say so too.
2. The result that really weighs on this design is not in the entry. Row 2391 (L2483, check 2406 L2498) took one admitted radius: the loss there is tiny (at most 2^-50), so the price argument disappears, but the zero-centred window fails for another reason. For one prescribed coarse field the law leaves the window with probability above 1 - 2^-16 while every true plaquette is inside. "Uniform window-exit payment and uniform mean clearance fail." The check limits this to "this zero-centred equal-radius window on this one fibre", so a chart centred at the constrained background, extra room between the two radii, and an average over coarse fields stay open (`redo-2022-3.md`, "What the obstruction tests").
3. "cannot start below about 2^2881": right for the release's step form with the comparison inputs kept (row 2026, item W1). A second, independent bound is stronger and closed that sub-line: x > 2^3074 (row 2124, L2212). The entry could cite it.

Matters: little for the gap (weak side only), but the entry gives a wrong reason for the most developed design of the weak side.

## Entry 80, a number that separates the Wilson weight from false twins

Facts and verdict are right, with one sentence too broad. "No finite list of one-plaquette data can decide" is proved for finite lists of Haar probes in L^2 and derivatives **away from the identity**. The note states the limit itself: "There is a specific limit to this conclusion. At the identity the matched weight has ... a different numerical curvature ... The peak, the cap number (18) and estimates on many-plaquette laws remain possible inputs for a stronger result" (`gap-middle-number-astra62.md`:431, 437), and its formula (22) is a finite test that uses the curvature at the identity (:406). It bounds only the size of a jump, so it does not decide either, but it is not excluded.

"Continued in 1924 to 1930 with the same end" leaves out where the question went: rows 1948, 1952 and 1953 (two more proved false twins), 2252 and 2263 (exact log-linearity of the weight "separates both coexistence twins", L2338, L2349) and 2283 (a one-plaquette shape property is a K3, L2369). What is missing is no longer a number. It is an argument that uses the property. Matters: little.

## Entry 60, RANK ladder

Two errors, one of them in the verdict.

1. Wrong check row. The check of row 2396 is row **2415** (L2507, `redo-2022-8-check.md`). Row 2416 (L2508) is the check of row 2397, the LOCAL redo of entry 62.
2. "rightly stopped" does not follow from the entry's own text ("stops at the sign of one averaged comparison of volumes"). Nothing refutes the target or the method. Check 2415: "No negative result rejects the averaged Wilson rank estimate (1)." The ladder file, corrected by the record's audit, says: "the HOLD is a scheduling hold only ... Open ...: a direct gluing or rank-volume supplier, a different controlled interval, or a finite certificate" (`ladders/RANK.md`, status line; row 2026, item K8). By the table's definition this is "rightly parked".

Does the open sign count as a step of kind 3? It is specific (formula (10) of `redo-2022-8.md`), the check calls it "a necessary median case of (1) and not a side step", and no row after 2415 tried it (search for "median", "rank estimate", "sublevel", "redo-2022-8"). But I do not count it. By the exact displacement formula of row 1712 (Theorem 1, `gap-purity-rank-build-fable.md`:66, kept by check 1735), (10) says: purity >= (4/5) x (ratio of two smoothed densities at the median). That is the purity bound itself up to one density ratio, so it asks for the neutral half of the seed at the same cutoffs. The entry should give this as the reason; it is the one that holds.

Matters: medium for the label, little for the gap.

## Entry 61, large N

The verdict (parked) is right. The reason given as "the reason that stands" is weaker than the entry says, in three ways.

1. It rests on a note that nobody checked: "Not checked by another model" (`opus56-largen-attack.md`:3; row 2535, L2643: "NOT CHECKED").
2. The note limits itself to another, later proposal (the seed for SU(N) on one finite box, row 2534): "This closes only my proposal. It does not show that the planar gap is out of reach, and it says nothing against large N in general" (section 5; also L2643, "large N in general is not closed"). The entry uses it as the reason for the whole line of rows 1708 to 1782.
3. That "the planar limit itself contains the gap" is true in the same way of every sufficient condition for a gap, so it is not a reason to stop by itself. The usable content of the note is narrower: centre symmetry of the planar solution gives no order-one bound, the finite box saves nothing, and "I have no method for" the planar fluctuation operator.

What the entry does not say, and a reader should know: when "no bridge to N = 2" lapsed, nobody went back to the ladders that had been parked for that reason. No row after 1782 works on the ladders LANGEVIN, PS or THM-T or on their rungs (search of all later rows). Only the record's audit comes back to the stop itself: parking large N "is a fair priority call but excludes nothing" (row 2025, L2110). The check of the last rung lists what was left untested there: the block gap for blocking strength 0 < a < 67/50 and for the hard kernel, the class of functions blind to the centre, and one single-plaquette estimate (`gap-largen-lv5g-neon-check-opus.md`, "What stays open after row 1774"); rung LV5e (bad regions integrated, not frozen) is "not written" (`ladders/LANGEVIN.md`). These are untried and specific. They concern one bare coupling range (lambda in [1, 2]), as the strong edge does, so even a success does not give the seed. I list them last under kind 3. Matters: medium for the text, little for the verdict.

## Entry 49, soft-block rules (Q2), (K2-STEP)

Verdict (parked) right. Small errors and one omission.

1. Four rule classes are excluded, not three: entire actions and fixed temporal range (row 1544), polynomials of the electric Gram determinant (row 1549), its log-cosh form (row 1552, "a fourth excluded class", L1643).
2. "Tube, which the log calls refuted": only the author's row says so (1547, L1638). The next check in the same log says that "the refutation of Tube is conditional" (1554, L1645).
3. Not said: the stop itself was recorded by a direction row (1553, Decision 2) and **withdrawn by its own check**: "Row 1556 withdraws Decision 2's stop on band proof work" (`gap-mech-direction4-check-astra62.md`, last line). What was followed afterwards was another object (the cut rotation of entry 50), not the soft block. So the soft block was left for a change of object, not for an obstruction. Matters: little; (K2-FLOW-DEC), its cleanest open form, is "STRONGER than (PUR-io)" (L1645), so there is no cheap step here.

## Entry 51, circle of link maps for the replica swap

Verdict right. The deciding result is missing from the entry. "The winding moment is at least half of 1 - purity" only says that the test is at least as hard as the seed. What stopped the line is that the moment is as large as it can be: of order beta n^3 at every late calibrated cutoff for every local circle built from pairs of links (row 1581, "HOLDS" in check 1583, L1674). The two classes that check leaves open are named there: circles that are not local, and local circles of other shapes. No later row tries them (search: no hit), and nobody has a method, so I do not count them as steps. Matters: little.

## Entry 43, K-II tools and the finite certificate

The facts are right and "There is no first lemma for it" (:485) stands. The label does not follow from it: "no first lemma" is the definition of parked, not of stopped. The last check parks: "Park 1495 and T1. The remaining band work waits on R1-R9" (`gap-k2-direction-checkpoint-check-astra62.md`:90). A later audit of the record says of the count argument behind this line: "GAP as a count obstruction ... Replace 'closed by count' ... by 'the priced list exceeds the budget under its drift and representation assumptions'" (`gap-obscheck-medium-astra62.md`, item W2, :57-59). Not mentioned: one finite test was left open, the row sum of the interface criterion at beta = 23/10, which lies between 529/2048 and 7 (rows 1485, 1489, 1493). No later row settles it. Even a pass "would still have only its local meaning" (check 1497, :51), so I do not count it as a step. Matters: little.

## Entry 44, two-period condition (TWO-PER)

"The condition is strictly stronger than the target" is proved only for abstract transfer data. For the Wilson weight: "Whether Wilson-specific estimates give a converse is open" (`gap-twoperiod-solve-fable-check-astra62.md`:32), and the same check decides "Keep TWO-PER open and separate from R11" (:125). Nothing is refuted, so the label should be parked. No later row takes it up, and there is no named step. Matters: little.

## Entry 48, (R11), (ABS-band)

Same problem with the label. The note says "Obstruction: no" (`gap-r11-thermal-solve-fable.md`:276), check 1523 (L1614) leaves (ABS-band) open, and the entry itself says the question "is live again as R-2583". A question that is live again was not rightly stopped. Not said in the entry: what the line could have given is only "a conditional fixed-spacing seed consumer" (`gap-r11-tool-design-fable-check-astra62.md`:79). The generator class of check 1519 was never tried, and the note gives the reason itself: "a commutator has zero trace against any power of the transfer operator", so it cannot change the thermal numerator (:359-361). I could not compare this with section 2, item 4 of the review, which I may not open. Matters: little.

## Entry 50, cut covariance (BC)

The reason that decides (it does not see neutral sectors) is right, and so is the verdict. The sentence "It also fails for weak compact U(1)" reads as a second reason to stop. It is the opposite: a statement that reads the phase has to fail there, and the check counts it in favour ("it passes (g3) on the 4D U(1) family", `gap-band-cut-covariance-neon-check-opus.md`:89, also :117). Matters: little, but the sentence misleads.

## Entry 54, (W-MIX)

Verdict right. Two sentences are not exact.

1. "Every bounded two-sample form is the seed again (check 1605)" holds only for the law of a whole slice. Check 1605 (L1696) excepts the one-cell forms, and check 1609 says "A scale-iterated consumer such as the proposed (CONV-two) remains open" (`gap-direction7-fable-check-astra62.md`:20). That form was tried in rows 1115 to 1123 (entry 24) and not since.
2. "What is left there is a bound that does not see how far apart the two faces are" describes what was **proved** (estimate (I'), "blind to the slab depth", `gap-direction7-p0ring-astra62-check-fable.md`:113), not what is left. What is left is a bound on the correlation between the two faces at depth n/1024, summed over the faces, and then the seed (:122-125). The checker expects that bound "to hold or fail alike for the gapless comparisons", so it is no way in.

Matters: little.

## Entry 58, uniform (W) as an influence bound (E)

Verdict right. One definite question named by the check is missing: what is the cheapest coupling, in a box of side R, of two near-free 4D gauge fields that differ in one boundary link, of order R or less? "A proof that the optimal W_H grows linearly would make the row a negative for its consumer" (`gap-kernel-solve-astra62-check-opus.md`:57). This is a question about a Gaussian field, needs no seed, and has no later row. It can only kill or clear a condition that is stronger than the gap, so I put it last under kind 3. Matters: little.

## Entry 67, uniform signed first step (STEP-1)

Two errors, and a verdict that does not follow. This is the most serious entry of the group.

1. The reason quoted, "under 1.5 percent of the budget", was withdrawn by the audit that the entry itself cites (row 2023). `gap-obscheck-weak-astra62.md`:14: "GAP for the engine exclusion"; :24: "Restore uniform STEP-1 as a candidate, including a signed estimate with scale-dependent gains"; :123 gives the wording that replaces it ("The initial budget and the trajectory remainder are unproved") and lists `gap-band-tool-fable.md`:149, the very line the entry quotes, among the lines to correct; :156: "Reopen uniform signed STEP-1." The ladder file carries the correction: "so uniform signed STEP-1 is not excluded as an engine" (`ladders/SU2.md`:23).
2. "Reopened and followed to the end" is not what the log shows. The conditional chain that ends in a negative cubic step was accepted by its check (row 2057, L2142) and then **paused** by the lead: "no further (P) attack until the combined skeleton is frozen" (row 2058, L2143), "the weak chain stays paused" (row 2061, L2146). After that there was one unchecked session of 48 minutes (row 2191, L2280). It ends: "First unproved step: the signed exterior average in (12) at the margin of row 2032. Condition (6), (S) and CUB-SEED remain open." No later row takes this up.
3. The reason that does hold is the other sentence of the entry: the step works on the weak side only, and a band estimate is needed as well.

So the target is neither excluded nor used up. By the table's definition it is "rightly parked". I do not count the open signed average as a kind-3 step: the same bound was tried in rows 1830, 1864, 1876, 2029, 2032, 2035, 2049, 2054 and 2191, and none names a new idea. Matters: medium. A reader would take from this entry that the weak side was finished and is worth 1.5 percent. Both are wrong.

## Entry 68, strong edge and the effective-action ball

Verdict right. One omission. The ball 0.44 for effective actions (row 1912, check 1916, L2001) was meant as the landing place of the weak side, and the entry does not say what became of that. Rows 1951 and 1956 (L2036, L2041): no exact block chain enters the literal ball from any coupling at or above 11/25. Rows 1957 and 1964 (L2042, L2049): with the common volume constant set aside, one exact step can enter it from any coupling, and for that reason "ENTRY CARRIES NO INFORMATION about the Wilson model". Rows 2194 to 2197 enlarged the ball up to 0.816, and check 2197 says that entry would need a pure Wilson action at a coupling of at most 0.816 to an extreme precision (about 10^-137 per cell or better), "so entry contains the whole weak-to-strong crossover" (L2283). The run aimed at 17/20 (row 2188, L2277) was ended by a change of target after its first tests only. Matters: little.

## Entry 70, PCAE and IAEM

The facts are right. Three remarks.

1. The label. In integrated form (PCAE) is equivalent to uniform STEP-1, and the record has reopened STEP-1 (see entry 67). An equivalent form of an open statement is not excluded, so this is parked too. (REL-PCAE) is different: it implies the seed.
2. Row 2029 (L2114) is missing. It restated (PCAE) exactly as (ENT-UP) and attacked it four times, each time to a named stop.
3. One result of the line was completed later and the entry does not say so: a bound -log(purity) <= M at one fixed physical side for every late cutoff (Theorem 3.2, `gap-iaem-carbon.md`:173-177). Check 1884 left five hypothesis checks open ("Given (a)-(e), this is a real advance", `gap-iaem-carbon-check-opus.md`, section F7). Rows 2299 and 2306 (L2385, L2392) proved the same kind of bound for cubes and for all flux sectors on the public family, with the hypotheses written out. They do not cite this line. The bound is enormous ("its S grows like the volume, and nothing here moves in scale", L2385), so it is a start value and no step towards the small number of the seed. Nothing is left open here.

Matters: little.

## Entry 72, hand-off to the strong-coupling zone, (EXIT), (E17-phys)

The verdict follows, but the main reason is a sentence that its own check rejected, and the line has a later row.

1. "is therefore circular for the seed" (`gap-exit-max.md`:760) belongs to the passage that check 877 marks "FAILS as written (X671-694, X750-762)" (`gap-exit-check-astra.md`:194). The check goes on: "It does not show every “soft step then HO” proof is circular. A separate normalization estimate could supply the missing input" (:234-236). What stays true is weaker: "Normalized softening alone supplies no seed" (:531).
2. That estimate was supplied later, under a condition. Row 1340 (L1431; the table has it under entry 34), Theorem TL: "this is the normalization estimate that row 861 and check 877 left open". Check 1346 (L1437) says that the theorem holds if the pinned measures have a comparison property (CP). (CP) is proved by hand at strong coupling only (beta below 2/9, or below 0.0384 with strong pins), and nobody has a method for it at a coupling of order one. So 877 is not the last row. The present state is: conditional on a contraction bound for one block at order-one coupling. It is not: circular. I do not count (CP) as a step: it is the strong-edge problem of entry 68 at a coupling of order one, and it is worst case over the exterior.
3. Line 531 does not say that no other step beyond that scale is known. It says that "no order-one EXIT or mass gap is established".
4. The missing estimate in exact form is (PATH). For the Wilson action it is the seed itself, written as an integral over the coupling of the difference of two mean plaquettes (`gap-exit-max.md`:712-717, identity (6.3)). The same integral came back in rows 2313 and 2482 (L2399, L2590), again without a method at intermediate couplings. That is the reason that holds.
5. The entry gives no reason for (E17-phys). It concerns electric flux only and waits for the other half (rows 844, 848).

Matters: medium for the text, little for the gap.

## Entry 73, recursion of clean boxes

Verdict right, reason out of date. "Too slow for the condition that was to use it" was true of the condition in use at that moment. Row 892 (L979; its Proposition ABS holds after correction, check 893, L980) showed the same day that the chain needs a bound at one size and no rate, and says so for this line: "row 887's question is answered yes, so (SEED-DEC-H) reaches the periodic-seed chain at fixed coupling". The note itself also has a form that reached the old condition, (SEED-DEC-U) ("This is the form that reaches (FQ)", `gap-seeddec-max.md`:285). The reasons that stand: flux half only; the starting smallness (below 8.93e-7, :199) is itself an unproved order-one statement; and the author expects it to fail along the continuum trajectory (:237, argued). No later run. Matters: little.

## Entry 74, (TS-theta)

Right. A better reason is missing: row 892 found that nothing needs it ("(TS-theta) is not on the critical path", `gap-crux-core-max.md`:314, argued). Matters: little.

## Entry 75, Casimir form of the seed

The label does not follow, 1024 is not the last row, and two of the three sentences are out of date.

1. "Equivalent to the seed" holds for the pair (BDD-Delta) and (Z-UNB). It does not hold for (MONO-Delta): "This is not an equivalence" (`gap-phys-seed.md`:388). (MONO-Delta) is a sign: above some coupling, the mean plaquette of a finite symmetric torus is never below that of the infinite lattice at the same coupling (:355). The form with two tori says the same for sides D and 2D.
2. The Ising run does not touch SU(2): "it says a proof must be selective, not that the statement is false for SU(2)" (`gap-crux-exercise2-max.md`:445). For the Wilson weight a part of the sign has been proved since, and the entry does not say so. Row 1143 (L1234; `gap-solve-astra62.md`:203-218) proves it at every fixed lattice size for all large couplings, "fixed-size part of row 720's monotonicity condition"; check 1144 (L1235) confirms all 24 statements. What is left is stated there in one sentence: "Row 720's (MONO-Delta) requires a single starting coupling that works for every $n$" (:283). At a fixed physical side the number of sites grows faster than any power of the coupling, so the fixed-size result does not reach the trajectory (section 8 of the note).
3. "Nothing supplies either half" was the state of early November. By Corollary MB1 as its check corrected it (`gap-phys-seed-check.md`:94) four inputs give the seed: (BASE-Phi), (APR), (MONO-Delta), (Z-UNB). Two of the four have been supplied since. (APR): row 1153 (L1244; `gap-solve6-check-opus.md`:225-237). (BASE-Phi), a bound on the defect at one physical side uniform in the cutoff: rows 2299 and 2306 (L2385, L2392). So on the public family the sign alone would now bound the defect Phi_2 at all larger physical sides n L^j by one number, at every late cutoff. (One line: Phi_2(D) at the coupling of an early cutoff is at most Phi_2(D) at the larger coupling of a later cutoff, and there D is the side of the start value. This uses a stride of cutoffs along which the coupling increases: row 1876, Theorem 3.3, corrected in check 1884, F8.)
4. Two later rows used the sign, and the entry has no pointer to them. Row 2043 (L2128, unchecked) has it as (SIGN), one of three sufficient forms of its top step, together with a rigidity statement (RIGID); it needs the sign on the window of the trajectory only (`gap-crux-sketch-fable.md`:388-392). Its author adds: "It is not a likely route". Row 2350 (entry 55) took the line up again because of the new start value: "Row 720 lacked the anchor: its (BASE-Phi) was open" (`cmteu-campaign.md`, section 6). It also says what the sign is worth: "it gives boundedness, not the seed" (:88).

By the table's definition this is parked. I count one step of kind 3: **a threshold for the sign that does not depend on the size of the torus**, for Wilson SU(2) in four dimensions. The note of row 1143 names it as open. It is specific, it does not need the seed, and no later row works on it (search of all rows and notes for "MONO-Delta", "starting coupling", "plaquette shift", "interaction measure"). What was tried on the sign itself is one idea, twice: compare a torus with its cover by an inequality of Griffiths or Ginibre type (row 1201 for U(1), `gap-mini-solve-k-fable.md`:56; row 1619 for the neutral form, `gap-vir-down-fable.md`:136-140). Both stop at the same line, because the inequality compares different couplings. Row 1832 (L1920) lists the sign with a size as a tool that "must be INVENTED" (`gap-band-tool-fable.md`:124).

The sign was not measured on file: the reading of row 728 came back unresolved (L815), and the data on file are below their errors (`gap-measured-vectors-max.md`:279). So I ran the cheap kill test myself: two runs of under a minute each (heat bath, floats, errors from 32 bins), checked by nobody, a guide only. P_n is the mean plaquette on the torus of side n.

| beta | P_3 - P_6 | | beta | P_4 - P_8 |
|---|---|---|---|---|
| 1.8 | 0.0009(2) | | 2.2 | 0.0057(4) |
| 2.1 | 0.0172(4) | | 2.3 | 0.0073(3) |
| 2.4 | 0.0076(3) | | 2.5 | 0.0022(1) |
| 2.8 | 0.0031(1) | | | |
| 3.5 | 0.0019(1) | | | |
| 6.0 | 0.0008(1) | | | |

Control: P_8 at 2.3 came out as 0.60232(16); the value on file is 0.60226(26). The sign holds at all nine points, on both sides of the crossover, so the test does not kill the statement. It says nothing about large tori and is no part of a proof.

Three limits. First, there is no idea for a proof in the middle, on file or from me. A proof cannot use only what also holds for the ordered Ising model or for Z_2 gauge theory in four dimensions, where such signs are false (row 720; row 1832, Proposition Z2, `gap-band-tool-fable.md`:135-139), nor association of plaquettes (refuted, entry 76). Second, the half that the sign would supply is the one that holds in the comparison models as well. The other half, (Z-UNB), is "the crux in its plain form" (`gap-phys-seed.md`:388). Third, it gives a bound and not the small number of the seed.

Matters: medium. This is the one place in my half where later rows supplied inputs that a stopped line had listed as missing.

## Entry 76, (KP) and (EP)

Real error in the second half. "The narrow form has no method" is wrong: the narrow form of (EP) is **refuted**. (EP) is stated "for all beta_p >= 0" (`gap-means-astra.md`:114-120). Row 754 (L841), Theorem EP-NO, gives two products of elementary plaquettes with negative covariance at beta = 0 and for 0 <= beta_p <= 2^-197, on every torus with all sides at least 5, also in the centre-even state. Check 756 (L843) says HOLDS (`gap-loop-eq-check.md`:50, 150-230). The author draws the consequence: "no Ginibre-type or Griffiths-type proof over monomials of elementary plaquettes can exist for four-dimensional Wilson SU(2)" (`gap-loop-eq-opus.md`:135). Rows 1304 and 1308 (L1395, L1399) then proved that association of the plaquette field fails at every finite coupling on large tori (`gap-positivity-astra-check-opus.md`:211). Entry 33 of the same table says so ("These fail for plaquette fields at every coupling"), so the two entries contradict each other.

So the last row is not 738, and (EP) is "rightly stopped". Only (KP) is parked, and for (KP) the entry is right. What check 756 leaves open is narrower: restricted families, and the covariance of two single plaquettes (:228-230). Matters: medium. The entry keeps a refuted statement on the list of open ones.

## Entry 79, magnetic sign (S5)

Verdict right. One phrase is misread and the main reason is missing.

1. "The part that was to read the dimension is void": in check 1824 "VOID" means that there is nothing to test yet: "No proof of Lemma (3) for calibrated 4D SU(2) exists. The 5D compact SU(2) comparison is open" (`gap-su2-u1traj-check-opus.md`:196-197). It was not shown to be blind to the dimension. The park note in row 1829 (L1918) makes the same slip ("dimension-blind per check 1824").
2. The reason that decides: full success would pay one term, log(1 + C) <= log(33/32), and leave the purity defect of the compressed operator, "which carries the whole neutral sum" (`gap-purity-direction-fable2.md`:206; identity (5) of row 1814). It is a probe, not a route.

Matters: little.

## Entry 81, start values (E0-tor)

Right, but 1060 is not the last row. Check 1932 (L2017) used Lemma WT of row 1058 to remove the vacuum number as an obstacle. Rows 1934 to 1939 (L2019-L2024) reduced the rest to one probability, (WRAP-H), which is open. The lead put it aside because such obligations "matter only once the crux closes" (row 1940, L2025). No entry of the table covers rows 1930 to 1939. Matters: little.

## Entry 83, searches for new ideas

Verdict right. "What they found was already on file or serves the flux half only" is too sweeping. Check 1675 (L1765) found a "Missed proof row with a method": purity >= 2/3 gives the gap directly. Row 1676 (L1766) built it in Lean, and it is now the entry condition of the chain. Row 1065 (L1156) put together the chain that needs only the neutral half. Row 838 restarted the twisted thin torus (rows 842, 862, 880; entry 3). The open points that these rows name ((HM) in 1195, (N1) in 1199, (Sigma-unif) in 1189, (X) in 1200, (3.9) in 1202) have no use on the way to the gap by their authors' own words, or belong to the flux half. I count none. Matters: little.

## General remark on the two labels

The table defines "rightly stopped" as: excluded at the scope that matters, or nothing left to try. Nine entries of my half carry this label although their own text, or the last check, excludes nothing: 43, 44, 46, 48, 60, 66, 67, 70, 75. Their reasons are that there is no method, or that the statement is equivalent to an open one, or that it is stronger than the target. (For 46 the check says that a bound "at intermediate and large hopping, with the required Wilson quantifiers, is open", `gap-mech-attack-fable-check-astra62.md`:122.) The record's own rule is: "a stuck line is parked and not closed, and only a K1 kill closes a line" (row 2588, L2696). In the other direction, (EP) in entry 76 is marked as parked and is refuted. I found no case where the label hides a route to the seed. The cases that matter are 60, 66, 67 and 75.

## Closing list

**Checked and found right** (small omissions are noted above where there are any): 45, 46 (apart from the label), 47, 52, 53, 56, 57, 59, 62, 68, 71, 74, 77, 78, 81, 82. One number I could not check: the reviewer's own simulation value in entry 45 (667 +- 10).

**Entries not reached:** none.

**Steps of kind 3, best first.** None is a route to the gap by itself.

1. Entry 75: a threshold for the sign (MONO-Delta) that does not depend on the size of the torus (is the mean plaquette of the smaller torus never below that of the larger one at the same coupling?). Proved at each fixed size for large coupling (row 1143, check 1144); the uniform form is named as open there and has no later row. The start value that the argument lacked has been proved since (rows 2299, 2306). With the sign, the defect stays bounded at the larger physical sides; the smallness would still be missing. The cheap kill test is done (above, a guide): the sign holds at nine points on small tori. What is missing is an idea for a proof. Nobody has one, and I have none.
2. Entry 64: a stiffness estimate for the second induced law (`cmtew-block-sign.md`:7131; checks `cmtew-block-sign-check-fable.md`:370, 461, `cmtew-block-sign-check-xai.md`:220). Numeric guide in row 2423: second increment -0.503 +- 0.012. No row after 2428 takes it up. Weak side only.
3. Entry 65: the return step with connected supports that may cross good cells (`gap-su2-o1rep-astra62.md`:185; check 1813, item (g) (1): "needs decay of (4a) in r; open even for two marks"). Never tried after 1816.
4. Entry 66: test (7) of `redo-2022-2.md`, the sign of u - beta C - 4/5 at beta = 4 and 8 for the calibrated polar block. One finite-volume step, low value.
5. Entry 69: the bare mark bound (7) of `redo-2022-3.md` ("What the obstruction tests"). Check 2406 calls it a side step. Weak side only.
6. Entry 61: the open rungs of the LANGEVIN ladder (check 1780, "What stays open after row 1774"; LV5e "not written"). One range of bare couplings only.
7. Entry 58: the cost of the cheapest coupling of two near-free gauge fields that differ in one boundary link (check 1677, :57). It can only kill or clear a condition stronger than the gap.

**Looked at and not counted:** the comparison property (CP) of row 1340 at order-one coupling (72: the strong-edge problem again), the cutoff-free cap on the purity (70: closed by rows 2299 and 2306), formula (10) of `redo-2022-8.md` (60), the two open circle classes (51), (Z-MODE) (57), (K2-FLOW-DEC) (49), the interface row sum (43), the generator class and the strong-coupling row (48), the fixed interval of 1616 and (CONV-two) (54), the largest barrier per unit beta of the second wells (63), the band comparison (5) (78: per-cell error below 2^-90, no method), (A17) (79), (WRAP-H) (81), the first test of (TUBE') (82: the entry names it, flux half only), the 17/20 run (68).

**Would I reopen a line of this half?** Not as a route to the gap. Four labels should change from stopped to parked (60, 66, 67, 75). If there is room for one piece of thinking, I would give it to item 1.
