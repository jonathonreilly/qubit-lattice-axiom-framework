# Reader 8 notes: chunk8.md, log rows 1705 to 1923

Status: done. Whole chunk read once (871 lines, 218 rows).
Labels: READ (stated in row or note), WORKED OUT (my arithmetic), ARGUED (my reasoning), UNCLEAR.

## Progress log

- Page 1: rows 1705-1729. Large-N ladders, purity direction passes, CARRY, RANK, LOCAL.
- Page 2: rows 1730-1754. Large-N, CONT/CT4 design, FLOOR FL1.
- Page 3: rows 1755-1774. Large-N, CARRY CA2c/CA2d, second wells, FLOOR FL2.
- Page 4: rows 1775-1794. CARRY CA2e, FLOOR FL2b/FL3, SU2 ladder S1, O1-STEP, (S-k)/(ORD-S).
- Page 5: rows 1795-1814. FLOOR FL3b/FL3c, SU2 S1/S2/SW-c/SW-e, G-k.
- Page 6: rows 1815-1834. Magnetic sign S5, TERM, STEP-1, band engine designs.
- Page 7: rows 1835-1854. Band ledger, strong-edge certificates, weak floor rows, BG-SD-FLOW.
- Page 8: rows 1855-1874. Averaged weak step (W-C) = E1, E2, E3; ternary step; strong-edge checks.
- Page 9: rows 1875-1894. Checks of the uniform step, ternary step decisions, middle band.
- Page 10: rows 1895-1923. CURV-L design and its end, effective-action strong ball, middle band, false twin.
- Row 1911 is not in the chunk and has no line of its own in FINISH.md (READ by grep).
- Two short temporary files under /tmp (a row list and an empty file) were made and removed at once; no other file was written.
- Notes opened: 11, more than the "about eight" of the brief. In full: 1861, 1830. Line ranges: 1860, 1706, 1832, check 1875. Grep hits only: 1883, 1876, check 1894, 1738, 1895.

Constants used below (WORKED OUT from the brief's numbers; y = beta, b = 11/(3 pi^2) = 0.37151):
one-loop drop per doubling 0.2575, per tripling 0.4081; needed for the 3/2 limit: more than 0.1717 per doubling, 0.2721 per tripling; for the 5/4 limit: 0.2060 per doubling, 0.3265 per tripling. c = log(scale factor)/drop.

## Entries (lines stopped, rejected or parked because of a loss in the length)

### Entry 1. The ternary (scale 3) weak-coupling step: rows 1860, 1868, 1870, 1878, 1879, 1880, 1883, 1900, 1903; successor CURV-L 1895, 1902, 1905, 1906, 1920

1. Approach (READ). An exact marginal of the Wilson law: average of parallel transports over 3^4 blocks. It carries every twisted and untwisted partition function without loss. Target (W): y - (c + 5/32) <= y' <= y - (c - 5/32) per step, c = 0.4081, repeatable down to an explicit floor (313600, or 102400 with a wider chart).
2. Recorded reasons.
   - Row 1883 (READ): "b^0 in [0.752295, 0.796663], ABOVE the original window c +- 1/16 = [0.3457, 0.4707] by more than 0.28: row 1860's single-window split FAILS". Row 1903 (READ): "row 1860's single window FAILS".
   - Note 1895 line 153 (READ): "The first-passage depth must match the available depth to an additive constant; a bracket of width 1/8 per step does not give that." Note 1860 line 262 says the same. This is the length loss in its plain form: a box of one fixed physical size was demanded.
3. c (WORKED OUT). First drop 0.7745 alone: log 3/0.7745 = 1.42. Depth one, 0.453 (row 1920; I did not check whether this is the full drop or the charged part, the neutral part is only 0.0005): 2.42. Lower edge of the window, 0.3457: 3.18. Limit of the ladder, 0.4081: 2.69. The edges c - 5/32 (4.36) and c - 7/32 (5.80) are outside, but those errors (32/sqrt(y) and the marks) die out as y grows, so they touch only finitely many steps near the floor and cost a constant factor in the length.
4. Verdict: INSIDE both limits. The window failure is on the harmless side: the first drop is too LARGE. Only a one-sided bound is needed: average drop above 0.2721 (0.3265) per tripling. The failure of the two-sided test and the failure to match the depth to a constant are both void now.
5. First unproved step apart from the loss (READ). The interacting return at every depth: one-sided bound on the regular part r_j, the map N_{j+1} <= 3N_j/4 + 1/4 and z_{j+1} <= z_j/2 + B for old marks (both marked INVENT in note 1860), and the returned covariance ceiling v <= 16. Row 1900 proves the needed exterior tail only for the bare entry, y >= 2^512, coarse field V = 1. Smaller open item: a lower bound on the Gaussian drop b_j for all depths j >= 2 (row 1902: "the all-depth approach to c (rate 9^-j GUESSED)"). After that: the exit. The strong ball for effective actions reaches beta = 0.44 (row 1912, check 1916); between it and the floor nothing is proved.
6. U(1) (READ, note 1895 line 135): bare drop 0.237 at the first step (a tadpole offset), 0.0005 at depth one, then zero. So no positive lower bound on the drop exists and the chain does not descend. It fails at the right place.
7. Coverage: all states. Exact marginal, so full partition functions are carried (READ, note 1860 line 29).

### Entry 2. Size recursion of the bare Wilson law, (E3)/(E3*) and uniform STEP-1: rows 1859 (part E3), 1861, 1864, 1866, 1875; status rows 1830, 1831, 1876, 1884

1. Approach (READ). Read an effective coupling y^(n, beta) from the thermal purity Z_0(n, 2u)/Z_0(n, u)^2 of the bare Wilson law, and show y^(Ln, beta) = y^(n, beta) - b log L + r. Row 1861 shows that a block map drops out: this is a statement about the Wilson law on two tori.
2. Recorded reasons. Row 1861 (READ): "(E3) in the form of row 1859 is FALSE", because |r| <= C/y was demanded. Row 1864 (READ): the coordinate "cannot reach O(1/y) (stalls at about 3.278/log y)".
3. c (WORKED OUT from check 1875, F9). Drop = 0.2575 (1 - 12.73/log y + ...), so c = 2.692 (1 + 12.73/log beta + ...), which tends to 2.692. In physical units the box grows like a^(-12.7/log beta).
4. Verdict: INSIDE. The loss per step is below 1/3 once log y > 38.2 and below 1/5 once log y > 63.6. The two-loop rate is not needed. Below y about e^38 this coordinate is not good enough; the repaired coordinate of row 1864 covers that range, on the same ARGUED expansion. Row 1861's other findings stay true (no decrement on one fixed box; tori must have n^2 >= c_0 y).
   Row 1830 itself was not stopped by a loss: it already allows half of the leading gain (READ).
5. First unproved step (READ, note 1830 (5)-(6a)): the thermal cost E_mass(K), the integrated negative part of four differences of mean plaquette actions, bounded uniformly in the cutoff. The expansion behind the 1/log y statement is itself ARGUED (check 1875). After that the order-one band remains; the weak steps pay under 1.5 per cent of the budget (row 1832).
6. U(1) (READ): identities (5), (6a) hold, the gain is zero for Maxwell. It fails at the gain term b log L. Correct.
7. Coverage: the neutral thermal trace (mean of the eight twisted partition functions), so all neutral states. Electric flux sectors are projected out.

### Entry 3. Stochastic localization with link tilts (tool T4), and the fixed contraction rate, in the band-engine row 1832

1. Approach (READ, note 1832 table 4.2). T4: tilt the links, bound the covariance norm of typical tilted laws, get a Poincare constant <= exp(integral), feed clustering of all local observables. The chain BAND-U of the same row asks for (E-u): the excited thermal weight X falls by a factor theta < 1 at each doubling, theta "fixed before K".
2. Recorded reason for T4 (READ): the integrated covariance norm is at least "about 2 log(xi) ... so the hypothesis must hold with the asymptotic-freedom constant, not with a crude one"; also "circular at the first step". For (E-u): no tool; the fixed theta is part of the specification.
3. c (WORKED OUT). T4: if the integral is kappa times 2 log(xi), then c = 2.692 kappa (ARGUED: correlation length about the square root of the Poincare constant, up to powers of beta). (E-u): with theta = 1 - C/beta and the note's 30 halvings, c = 2.692 + 14.4/C.
4. Verdict. T4: INSIDE for kappa up to 3/2 (5/4); a cruder constant stays outside. (E-u): INSIDE for C above 10.7 (21.4); theta need not be fixed before K.
5. First unproved step. T4 (READ): the covariance bound at small tilt, which "needs summable clustering of the untilted law" (circular). (E-u): the inequality itself, no tool on file.
6. U(1). T4 (ARGUED): the covariance norm of the massless law grows with the box, the hypothesis is false, correct. (E-u) (READ): Maxwell step is zero, X does not change, theta = 1, correct. Note that with a rate C/beta the difference from U(1) is only the size of C: row 1876's U(1) slope is 3/(2 beta) (READ).
7. Coverage: T4 all local gauge-invariant observables; (E-u) all neutral states.
   T6 (vacuum hypercontractivity "at a physical rate", row 978) may gain in the same way; its "square-root test" was not opened. UNCLEAR, belongs to the reader of row 978.

### Entry 4. The rule "exact carry through all weak scales": row 1706 (T5) and question (Q4); 1707 agrees with the hold

1. Approach (READ). Not a construction. A gate for later rows: any loss per scale is forbidden.
2. Recorded reason: "(T5) its total loss over all scales stays inside log(625/457), so the weak scales need an exact carry" (row 1706, READ); "any loss per scale is summed about beta_K times" (note line 67, READ).
3. c (WORKED OUT). Organise the comparison as (D, beta) -> (2D, beta + 0.2575) on cold boxes and insert one doubling at fixed beta after every m steps. Average raise 0.2575 m/(m+1): m = 3 gives c = 3.59, m = 4 gives 3.36 (just the careful limit), m = 5 gives 3.23.
4. Verdict: INSIDE for a small fixed loss in Phi per doubling (ARGUED: the idle doubling makes a cold box colder and pays it back). OUTSIDE for a fixed factor in gap times side at every doubling. The rule is too strict and should not be used as a gate any more. In my chunk no later row is rejected by (Q4) alone; rows 1712, 1713, 1723, 1735 fail at (Q1) to (Q3) (READ), so nothing has to be reopened because of it here.
5. First unproved step: the comparison of the two Wilson laws itself. The row offers none.
6. U(1): the rule is blind. The comparison must fail there, because beta does not run.
7. Coverage: the rule asks for the whole neutral sum.

### Entry 5. Two-cutoff comparison CARRY (A1): rows 1711, 1718, 1737, 1738, 1756, 1758, 1760, 1762, 1772, 1775, 1778 (partly of this kind)

1. Approach (READ). In the block-spin account of Sussman and Alpoge (Balaban's method), compare the blocked laws of two cutoffs on one fixed physical box.
2. Recorded reasons. Loss type (READ): "CA3 OPEN: needs the upper bound in (9) with a summable tail (10)" (row 1738). Note 1738 (10): sum_j (j - K_0 + 1) e_j must be finite, so errors better than K^-2. Main stop, not a loss (READ): "the carry has again not advanced" (1756); no admitted pair with a real displacement at a filed read.
3. c: calibrated exactly, c = 2.692. The line asks for more than is needed.
4. Verdict: INSIDE; the summability demand can go. ARGUED caution: this helps only if the error is measured on Phi, where the bulk cancels. Total variation on a box that grows in physical units adds up over its blocks.
5. First unproved step apart from the loss (READ): row 1711 (10), later (5) of 1738 and (4) of 1758: the change of the action's first variation at a real displacement at a filed read, bounded by C_cut times the strip norm with C_cut fixed before the cutoffs. Also outstanding inputs of the account (Proposition 9.2, antecedent (B)). The comparison lives at weak box coupling, not on cold boxes.
6. U(1) (ARGUED): the comparison itself should hold; only the running b > 0 is missing. So the step reads no group.
7. Coverage: all bounded functions on the box, so all states.

### Entry 6. Block gap that is not uniform in beta (frozen exterior): rows 1751 (criterion), 1753, 1757, 1783, 1786, 1804, 1807, 1808, 1816

1. Approach (READ). A scale chain in which each block step needs a fluctuation gap for every exterior field.
2. Recorded reason (READ, row 1753): the block action has a second well whose "depth scales with beta, so NO beta-uniform sup-form block gap exists".
3. c (WORKED OUT). Certified wells have barrier at most about 0.1 beta (0.097 beta in 1807, 19/200 beta in 1808 and 1816). Used ONCE the factor exp(0.1 beta) gives at most c = 2.79. Used at EVERY scale the factors multiply to about exp(0.19 beta^2).
4. Verdict: UNCLEAR. Inside if the bad gap enters once or additively over scales, outside if it enters as a factor per scale. The rows do not say which.
5. First unproved step: a lower bound exp(-kappa beta) for the block gap over ALL exteriors with kappa below 1.35 (0.67). Only the found wells are known to be shallow; the general bound (Theorem B) gives 10 beta to 80 beta (READ 1794, 1807), which is outside. Then closure of the class of actions.
6. U(1) (READ 1816): barrier at least 1.391 beta, so the gap is exponentially small there too. The statement reads no group; the running would have to enter elsewhere.
7. Coverage: all functions of the block field.

## Close, but not of this kind (so that nobody looks twice)

- 1766, 1769, 1770: the missing item is the SIGN of the decrement over a too large class, not its size to some per cent.
- 1781, 1783, 1786, 1810, 1813 (O1-STEP): asks a drop 3/32 in 1/g^2 per factor 4, that is 0.73 of one loop, c = 3.70 (WORKED OUT; inside 3/2, outside 5/4, but it was asked only for beta in [2, 8]). Killed by second wells and by the class, not by the rate.
- 1793, 1795, 1796, 1798, 1799, 1803: "not a physical one" means an artefact of the coordinate, equal in U(1) and 5D.
- 1835, 1845, 1851 (BG-SD-FLOW): the enclosure is wider than the whole increment 0.064. The straight pin fails for U(1) too.
- 1841, 1863, 1784, 1790, 1820: ranges that are too SHORT (powers of beta in lattice units), not too long.
- 1850: valid for log n <= 97 beta/36 = 2.694 beta. Stopped because no decrement and no purity gain come out.
- 1867, 1888: the rate budget already has a factor 3 of slack; stopped at a collective level (coexistence).
- 1876, 1884, 1885 (PCAE): no exact slope is used.
- 1708-1777 large N: windows at small bare coupling, or gaps that collapse exponentially in N.

## Rows dropped for another reason that looks plainly wrong

- 1901, 1913, 1922 and the lead's note in 1920 (CURV-L "dead" above kappa = 43): the note says "kappa = 43 | 313600: no gain over row 1860" (READ, note 1895 line 146). So kappa = 46.6 only moves the conditional floor to about 366000 (WORKED OUT, 675 kappa^2/4). It does not refute the step. Any finite floor serves the exponent equally well; the range below the floor stays open in both designs.
- 1825, 1828 (TERM): not wrong then, but out of date. Part of the NO rests on the old geometry (twisted boxes of aspect 512, 1024 | l, "an exact label sum exists only on cubic 2L^m untwisted tori"). Phi uses untwisted cubes. The torus-dependent wrapping and vacuum terms, the 2L^m side condition for the pair D, 2D, and the open large-field expansion remain (ARGUED).

## Summary

| Rows | Approach | c | Limit | First unproved step apart from the loss | U(1) | States |
|---|---|---|---|---|---|---|
| 1860, 1868, 1880, 1883, 1900, 1903 (1895, 1902, 1906, 1920) | exact scale-3 block, drop of the coupling per step | 3.18 at the window edge, 2.69 in the limit | inside | interacting return at every depth; then exit into the ball beta <= 0.44 | drop goes to zero, fails correctly | all |
| 1859, 1861, 1864, 1866, 1875 | coupling read from purity of the bare law, size recursion | 2.692 (1 + 12.7/log beta) | inside | thermal cost E_mass(K), uniform in K (1830 (6a)) | gain zero, fails correctly | neutral trace |
| 1832 (T4; E-u) | localization with link tilts; contraction per doubling | 2.692 kappa; 2.692 + 14.4/C | inside for kappa <= 3/2; C >= 10.7 | covariance bound at small tilt (circular); no tool for E-u | hypothesis false, correct | all local observables; neutral |
| 1706 (T5, Q4) | rule: no loss per scale | 3.59 with one idle doubling in four | inside for a small fixed loss in Phi | the comparison itself | rule is blind | neutral |
| 1711, 1738 and the CARRY rows to 1778 | two cutoffs on one physical box | 2.692 | inside (summability not needed) | displacement bound at a filed read | holds, reads no group | all |
| 1751, 1753, 1757, 1783, 1786, 1804-1808, 1816 | block gap for every exterior | 2.79 if used once; exp(0.19 beta^2) if used at each scale | unclear | gap bound over all exteriors with small exponent | same behaviour, reads no group | all |

Rows not read: none in the chunk. Row 1911 is absent from the chunk and from the log.

How sure: high that the chunk holds no row stopped with an explicit "size not physical" verdict; these rows are mostly large-N, order-one coupling and strong-edge work. High for entries 1 and 2 (notes read at the lines). Medium for 3 to 5. Low for 6. The arithmetic for c is mine and unchecked. The rows' own claims are mostly "author only" and I did not check them.

None of the entries crosses the range between the last weak scale and beta about 0.5. The new freedom does not help there.
