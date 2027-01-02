# Reader 3: chunk3.md, log rows 1012 to 1108

Labels: READ (stated in the row or note), WORKED OUT (my arithmetic), ARGUED (my reasoning), UNCLEAR.

Limits used (from the brief): exact c = 3 pi^2/11 = 2.692; allowed c < 4.0376 (careful limit c < 3.3646);
step in beta per doubling must be above 0.1717 (one-loop 0.2575).

## Progress

(pages read are listed here as I go)
- page 1: chunk lines 1-36, rows 1012-1020: no row stopped for a loss in the length. (Rows 1013, 1015, 1016, 1018, 1020 stop because no colour frame exists below the band / no selective gain is found; 1017, 1019 because the limit objects are not excluded. READ)
- page 2: chunk lines 37-72, rows 1021-1029: one hit, row 1025 (with its check 1029).
- page 3: chunk lines 73-112, rows 1030-1039: no row stopped for a loss in the length in the row text. (1031, 1032: 10 + 13 far-afield ideas killed by the test table; the row texts do not give the reason idea by idea, so I will grep the two notes for length reasons. 1034-1039: route (ii), moving frames, stops at the pinned boundary, no length involved. READ)
- page 4: chunk lines 113-156, rows 1040-1050: no row stopped for a loss in the length. (1040-1048: route (ii) again, first failing consumer step is (N1), typical pins; 1049-1050: checks of 1032. READ)
- page 5: chunk lines 157-196, rows 1051-1060: no row stopped for a loss in the length in the row text. (1051: "temporal-gauge frames with beta^(2/3) L" is a bound on a twist response, not on a box side; 1053: V1 stopped because its bridge contains the target; 1058-1060: supply side, vacuum counterterm. READ)
- page 6: chunk lines 197-244, rows 1061-1072: no row stopped for a loss in the length in the row text. (1066/1069/1070: anisotropic anchor V2 stopped because the bridge back to the isotropic theory contains the target, not because of a size; 1072: BR-2 and BR-3 kept with open statements. 1065: "(N) at K = 512 can hold only on cubes of side about 2.9e3/sqrt(sigma)" is a fixed physical size, not a reason for stopping. READ)
- page 7: chunk lines 245-312, rows 1073-1089: no row stopped for a loss in the length. (Bridge BR-2 / BR-3, descent sign, checkerboard sub-lattice: stopped at open signs or missing mixing statements. 1086 mentions a rate "doubly exponentially small in b" for thin strips; that is a rate of a two-dimensional auxiliary model and not a reason for stopping. READ)
- page 8: chunk lines 313-387, rows 1090-1108: one hit, row 1108: "(FACE-SCALE) with BR-2 at all large beta, whose anchor analogue fails because pi exceeds 3 pi^2/11". This is a wrong-exponent rejection with c = pi. (1090-1107: stopped at open statements about the two-dimensional sheets or the descent sign, no length reason in the row text. READ)
- ALL OF THE CHUNK IS READ (lines 1-387, rows 1012-1108). Next: grep the notes of these rows for length reasons that the row texts do not show, then open the few notes needed.
- notes of these rows searched by grep for length reasons that the row texts do not show. Further hits: note of row 1021 (route LC), note of row 1031 (idea A9), note of row 1065 (one on-file line), note of row 1076 (VB-14, the same reason as row 1108), note of row 1051 (line D, repeats row 1025). A grep can miss a reason that is put in other words.
- notes opened, only at the lines needed: gap-cr-tomboulis-max, gap-br2-direction-fable, gap-bridge-vectors-max, gap-bridge-exercise-opus, gap-registry-after-checks-max, gap-afield-a-max, gap-afield-b-max, gap-measured-vectors-max, gap-direction3-max, gap-tiltproof-max; a few lines of the checks of 1025 and 1031. That is ten, more than the "about eight" of the brief.
- at the very end, to test my verdict on row 1108, I also read lines of three later notes: stopped-lines-review-c.md (row 2590 part c), gap-mech-k2-solve-fable.md with its check (row 1542), gap-sing-direction-fable.md (row 1115), and grep lines of opus56-attempt.md (row 2532). They changed the verdict on row 1108 and the entry on row 1025. The entries say where.

## Entries

### Row 1025 `gap-cr-tomboulis-max` (check: row 1029; repeated in row 1051) - decimation bracket (Tomboulis, Kanazawa, Ito-Seiler)

1. Approach. Compare the Wilson model on a torus with its Migdal-Kadanoff (MK) image, block factor b = 2, r = 1. One inequality (TB)_n, "the true model has the smaller odd-flux weight", plus Ito's theorem that the MK flow of SU(2) reaches strong coupling, gives the area bound for the odd-flux weights (the 't Hooft twists). READ (row 1025; note 4.1)
2. Recorded reason. Row 1025: "the Migdal-Kadanoff map at b = 2 drops beta by 1/4 per doubling against the true 0.2575, so the bracket's length leaves every physical size"; "the line is set aside because its conclusion is the flux half and its length is not physical". Note L847-849: "its bound starts at the decimation's own length, which at one-loop order grows faster than the physical length ... So it says nothing at a fixed physical size". READ
   So there are TWO recorded reasons: the length, and "flux half only".
3. Length. Drop 1/4 per doubling: D = 2^(4 beta) = exp(4 ln 2 beta) = exp(2.773 beta). WORKED OUT; the note has the same number (L364: 2.773 at b = 2, 3.708 at b = 3; the lane's run found a drop of 0.2515, that is c = 2.756). READ
   Against the physical size: exp((2.773 - 2.692) beta) = exp(0.081 beta) = a^(-0.030). The free room is a^(-0.5). WORKED OUT
   b = 3 gives 3.708: outside the careful limit 3.3646, inside 4.0376. For r < 1 the map raises beta at weak coupling (note L365-366), so r < 1 is out. READ
4. Verdict on the loss: INSIDE, with a lot of room (b = 2). The loss is 3 per cent in the exponent.
   Also READ (note L495-499) and now overtaken: "a one-sided decimation bracket can be true only for a flow that is too slow to reach a physical size". That was an a-priori objection to EVERY one-sided decimation bound. With the new limit it is no objection: a one-sided bound MUST lose in the exponent, and it may lose up to a factor 5/4 to 3/2. ARGUED
5. First unproved step apart from the loss: (TB)_n for SU(2) at r = 1 for n >= n_0(beta), n_0 about 4 beta: the odd-flux weight of the Wilson model on the fine torus is at most that of the MK image on the n times halved torus. Three ways at it stop (note 7.4); the exact second-order form of one step (Identity MOV) is a difference of variances plus a squared mean shift of the wrong sign, so the proof of the MK partition-function bounds gives no sign for the quotient. READ
   After that comes a second, separate gap, the "even half" (neutral states): by Corollary EVEN, even with (TB) the seed still needs that no centre-even critical element exists. READ
6. U(1): the argument fails for U(1) at (TB)_n itself: given Ito's theorem and the torus bound of Ito-Seiler Theorem 2.2 (2), (TB)_n is false for U(1) at large beta and large n (for Villain the MK map is beta' = beta up to exponentially small terms, so MK drifts to strong coupling and the true model does not; note 4.3, partly cited, partly argued there). For Z_2 (TB)_1 is proved false at weak coupling (Proposition SIGN). So (TB)_n is a selective statement. READ
7. Covers flux sectors only. By Lemma FAC the line reads one factor of a product, so it can never give the cold box alone. READ
   For a second look: the length objection is gone, the "flux half only" objection stays. What the line could now give is the flux half at D = exp(2.773 beta) for the price of one inequality. ARGUED
8. Added after the grep of the notes.
   - Row 1051 (`gap-direction3-max`, line D, note L237-250) sets the same line aside again: "so even a proof would be a statement at one coupling", "off the path of (W); no row now". Same reason, same verdict. READ
   - The margin. Note L811-814: at weak coupling "the margin between the map and the true flow is 3 percent of the one-loop rate at b = 2", so no argument with looser constants can work on intermediate scales. READ. With the new limit the comparison need not be made with the MK map. A comparison of the Wilson model with itself, "doubling the side is at least as good as lowering beta by delta", serves with any delta above 0.1717 (careful: 0.2060) and is true at one loop for any delta below 0.2575. So the margin can be 33 per cent (20 per cent) and not 3. ARGUED. One-sided step inequalities are on file in kind ((AF-step), (MON'), `gap-crux-exercise2-max.md` L367, `gap-brainstorm-max.md` L659), without a mechanism. READ (grep lines only)
   - The second reason, "flux half only", has a later answer. Row 2532 (`opus56-attempt.md` L41) writes the inequality for the full partition function: Phi[f](bD) <= Phi[R_b f](D), f any one-plaquette weight, R_b the MK step. In that form neutral states are covered. Its table (L57-61) has c = 2.773 for b = 2, 3.708 for b = 3, 4.436 for b = 4, so b = 4 is OUTSIDE. READ (grep lines only)
   - So BOTH recorded reasons of row 1025 are gone. What is left is the sign of that one inequality along the whole flow: "No mechanism for the sign is offered" (`opus56-attempt.md` L137). It fails for weakly coupled U(1) somewhere on the flow (L121). READ

### Row 1108 `gap-br2-direction-fable`, "Way B" (same objection: row 1076, idea VB-14; the route BR-2 is from row 1072)

1. Approach. Three couplings (beta_L, beta_M, beta_T) on Z^2 x Z^2. At beta_L = infinity and beta_T = 0 the model is a set of independent two-dimensional O(4) sheets, which have a gap by posted, unrefereed theorems. Step (FACE-SG): keep a gap while beta_T goes from 0 to beta, at beta_L = infinity. Step (MON-L): m(beta_L, beta, beta) >= m(infinity, beta, beta). Way B does both at every large beta. READ
2. Recorded reason. Row 1108: "missing to T_JW-lat: that carry, or the new open statement (FACE-SCALE) with BR-2 at all large beta, whose anchor analogue fails because pi exceeds 3 pi^2/11". Note L189: "A lower bound by the anchor rate is a positive lattice rate at every coupling and zero in physical units." Note L170 rejects the outcome by rule: "A gap in lattice units that is not uniform in the cutoff". Row 1076, note L245 (VB-14): "It needs a family of paths with a physical rate; no mechanism." READ
3. Length. Two numbers must be kept apart.
   - The sheets (beta_T = 0), the number the row rejects: rate exp(-pi beta) up to powers of beta, so c = pi = 3.142. Ratio to one loop 1.167, extra factor a^(-0.167), step 0.6931/3.1416 = 0.2206 per doubling. INSIDE both limits. WORKED OUT
   - The face point (infinity, beta, beta), the number the argument really uses. The note says "the scaling law of the rate is unknown" (L190). READ. My one-loop count by hand: at long distances in the sheets the transverse plaquettes freeze, U_xy = V_x V_y^(-1), and a two-dimensional sigma model is left with metric (beta/4) x (transverse graph Laplacian). Its one-loop flow, t = log of the length, N sites, eigenvalues M(k) of the metric:
     dM(k)/dt = -(1/(4 pi N)) sum_q [M(k)^2 - (M(q) - M(k-q))^2] / (M(q) M(k-q)).
     (The terms q = 0 and q = k are taken in the limit M(0) -> 0 and count 2 each. For a square with x = M(pi)/M(pi/2) and M' = -2 pi dM/dt this gives M(pi)' = 1/2 + x^2/4 and M(pi/2)' = 1 - x/4, start x = 2, end x = 1.)
     Control: one free link collapses at t = pi beta, as it must. A triangle: 1.8 pi beta = 5.65 beta. One square plaquette: 2 pi e^(3/2) beta x (integral from 1 to infinity of v^(1/2) e^(-3v/2) dv) = 5.32 beta. The 2 x 2 torus: twice that, 10.6 beta. WORKED OUT (one loop, not a theorem)
     After this I found the same count on file, made by program: 5.32 for one plaquette, 5.82 to 5.88 for open patches of 3x3 to 6x6 sites, 11.13, 11.11, 11.09, 11.08 for periodic sides 4, 8, 16, 32 (`stopped-lines-review-c.md` L142-147, row 2590 part c; "not a theorem"). READ
4. Verdict. The recorded reason (pi against 3 pi^2/11) no longer holds. But the line is OUTSIDE for a better reason: the length that matters has c at least 5.3 and about 11 in the bulk, against 4.04. Way B should stay closed. Row 1115 closed it "at guide grade" too (`gap-sing-direction-fable.md` L247). READ/WORKED OUT
   Row 1542 (`gap-mech-k2-solve-fable.md` L86-112, L166) had already said that Way B needs only a face rate with c < 4.04; it did not know the face's own exponent. READ
   Way A (BR-2 at one coupling between 2.3 and 2.6, then a carry to finer cutoffs) is not touched by the face exponent. Its carry is asked in the form "(NOCRIT) plus a climb at the asymptotic-freedom rate" (note L178). That demand is now too strong: 0.1717 per doubling is enough instead of 0.2575. But the carry itself has no method. READ/ARGUED
5. First unproved step apart from the loss: (FACE-SG). Even the strip 0 < beta_T <= about Xi^(-2) is open (rows 1091-1100); beyond it there is no reduction and no mechanism. Then (MON-L), no mechanism. Then on tori (P-GAP) with flux sectors and (D-SUB) (note L176-177). READ
6. U(1). It fails at the input, as it must: the sheets become plane rotators, massless at large beta. (FACE-SG) is false for U(1). READ
7. Neutral states: yes, clustering of gauge-invariant local observables in infinite volume. The electric-flux sectors of a torus are NOT covered (note L176). READ

### Row 1021 `gap-registry-after-checks-max` (check: row 1023), route LC (level convexity)

1. Approach. Convexity of the fluctuation action at each level of the block-spin account, (P1)-(P3), plus one log-Sobolev inequality at the unit scale, gives a log-Sobolev inequality for the law of one fine time slice, and with it decay of the thermal sum. READ
2. Recorded reason. Rule N2 of row 982 forbade the route because of T3: "the port is short by beta_K/beta_0" (note L349); obtained is "alpha of order a_- beta_K a/l_unit" (L535). Row 1021 withdraws T3 as a reason to discard, and parks the route again: "Reason: not T3, but (S-b) and (S-d)" (L730). READ
3. Length. The rate is short by beta_K/beta_0, one power of beta: D = beta x exp(2.692 beta), c = 2.692. WORKED OUT
4. Verdict: INSIDE. A power of beta is free, so T3 is no obstacle even as a warning. The proved level-by-level bound (Lemma TEL, row 982) is good enough as it stands; the finer estimate that was wanted to avoid its loss is not needed. ARGUED
5. First unproved step: a log-Sobolev inequality at the unit scale for a gauge-invariant variable of one time slice. (S-b): it is "not a port", because the account speaks of four-dimensional fluctuation fields and not of one time slice (L700). (S-d): "In log-Sobolev form it is stronger than the seed. It is the wall." (L707-708). READ
6. U(1): the convexity of the levels holds there too, so the argument must fail at the unit-scale inequality. ARGUED
7. Gauge-invariant functions of one slice, so neutral states are covered; flux sectors UNCLEAR.

### Row 1031 `gap-afield-a-max` (checks: row 1033, and `gap-afield-a-check-astra.md`), idea A9, statement (CARRY)

1. Approach. Dynamic renormalisation with sprinkling (Grimmett and Marstrand): a cold box of side N at beta gives a cold box of side N' <= C N at beta + delta, for all beta >= beta_1. READ (only in the note, L313-319, not in the row text)
2. Recorded reason. Note L417: "Needs a monotone coupling of the measures at beta and beta + delta: none"; and "The constant C would have to equal the ratio of lattice spacings: that is asymptotic scaling, the carrier problem of row 978 itself." READ
3. Length. c = (log C)/delta. The note wants c <= 2.692. No value of C is constructed, so no number for what the method would give. WORKED OUT
4. Verdict: INSIDE by definition of the demand. C may now be as large as exp(4.0376 delta) (careful: exp(3.3646 delta)), so the second reason is gone. The first reason stands. ARGUED
5. First unproved step: any usable comparison of the measures at beta and beta + delta. The check (`gap-afield-a-check-astra`, L335) notes: "Absence of FKG is not a theorem excluding every monotone coupling." READ
6. U(1): (CARRY) with any C is false, because it would carry a seed across the transition. So a proof must use the group (note L417). READ
7. Full seed: neutral states and flux sectors both. READ
   Sprinkling occurs in no other note of the library (grep), so nobody has come back to it. READ

### Row 1065 `gap-measured-vectors-max`, on-file line (NOCRIT-HF) = (SUM-RULE) (note L141, L277; home row 978, another chunk)

1. Approach. By Hellmann-Feynman the speed of a level in beta is its action excess. "Action excess at most C times mass" gives m(beta) >= m(beta_0) exp(-C (beta - beta_0)). READ
2. Recorded reason. The line was written with "c near c_AF"; note L277: "The constant must be at least 3.5 in the band, 30 percent above one loop. A form with c within 25 percent of c_AF is refuted there for the string scale (guide-grade refutation)." READ
3. Length: c = C. Measured slopes for beta 2.30 to 2.70: 3.11 to 3.51 for the string tension, 2.44 to 3.43 for the glueball; one loop 2.69. READ
4. Verdict: INSIDE. C < 4.0376 leaves room above every measured slope. The careful limit 3.3646 is broken only inside the band, and a band of bounded width costs a constant factor, which is free. ARGUED
5. First unproved step: the inequality itself, with C < 4.04, for all large beta and with no dependence on the volume. No mechanism is named. READ
6. U(1): the inequality must fail at the transition, where the mass goes to zero at finite beta. ARGUED
7. Neutral states if it is applied to the lightest neutral level; flux levels need the same bound separately. ARGUED
   The same question at bounded coupling is being worked on in rows 2583 to 2589, according to `stopped-lines-review-c.md` section 1.5. READ

### Remark on rows 1025, 1031, 1065 and Way A of row 1108

All four (row 1025 in its one-step form) now ask for ONE statement in different clothes: raising beta by delta lengthens the cold side by at most a factor exp(4.04 delta) (careful: 3.36), for all large beta. The new limit makes this weaker than asymptotic scaling by the factor 3/2, but it brings no method for it. ARGUED

## Lines whose loss is OUTSIDE the limit

- Row 1021, table entry B8(a) (about row 978, 5.7), "every one-shot method loses a square root": rate a^2 in place of a, so c = 2 x 2.692 = 5.38. OUTSIDE. (Row 1021 withdraws the word "every"; the loss is shown for the scalar restriction only.) READ/WORKED OUT
- Route Z (row 978, quoted in the note of row 1108, L189), "a lattice mass of order a^2": c = 5.38. OUTSIDE. WORKED OUT
- Row 1108, Way B: c at least 5.3, about 11 in the bulk (entry above). OUTSIDE.
- Theorem D2 (row 977, another chunk), used as a kill test in many of my rows. It is a loss of rate, so I checked it: the supremum over tilts obeys kbar >= lam k00 with lam = 4 A (1/4 - G_S/beta) for a sheet of area A = S^2, G_S about (log S)/(2 pi), and the rate obtained is at most 2 lam beta/(e^(lam beta) - 1) (`gap-tiltproof-max.md` L246-266, L388-396). At side S = exp(1.5 beta): lam is about 0.04 exp(3 beta), so the rate is about exp(-0.04 beta exp(3 beta)). OUTSIDE by a double exponential; the new limit does not reopen it. READ/WORKED OUT
- Lemma SHEET (row 996, another chunk), the other common kill test: a frozen tube whose covariance tends to 1/4. No decay at all, so not a loss in the length. READ

## A filter that should be changed

The lane keeps a list of "outcomes that do not count". It contains "A gap in lattice units that is not uniform in the cutoff" (`gap-crux-exercise3-max.md` L138-151; used in the notes of row 1108 L170, row 1052 L96-100, row 1031 L103). As a filter this is now too strong: a lattice rate of at least exp(-c beta) with c < 4.04 at EVERY large beta does count. A gap at one coupling, or a rate without an explicit exponent, still does not. Lines may have been turned away by this filter without a word in the log. READ/ARGUED

## Dropped for another reason that is plainly wrong

- Rows 1025 and 1051: "(TB)_n renames the flux half". It is not a renaming. (TB)_n implies the flux half; the converse is not known (check of row 1029, L434-442). READ
- I found no other in rows 1012-1108. (V2/V4 of row 1053 and the threshold of row 1038 were wrongly closed, but the log itself reopened them in rows 1061, 1070, 1071 and 1040, 1041.)

## Summary

| Row | Approach | c | Verdict on the loss | First unproved step apart from the loss | Weakly coupled U(1) | Neutral or flux |
|---|---|---|---|---|---|---|
| 1025 (check 1029; again 1051; later form row 2532) | compare the model with its Migdal-Kadanoff image | 2.773 (b = 2), 3.708 (b = 3) | INSIDE (b = 3 only in the wide limit) | the sign: the true model is at most its image, at every step of the flow; no mechanism | the inequality is false there, so it is selective | row 1025: flux only; form of row 2532: all states |
| 1021 (check 1023), route LC | convexity of the levels plus one unit-scale inequality | 2.692, with one power of beta | INSIDE | log-Sobolev inequality at the unit scale for a gauge-invariant variable of one slice; the note calls it "the wall" | must fail at that inequality (ARGUED) | neutral; flux UNCLEAR |
| 1031, idea A9 (CARRY) | carry a cold box to larger beta by sprinkling | no value constructed; allowed C <= exp(4.04 delta) | INSIDE as a demand | any usable comparison of the measures at beta and beta + delta | false for any C, so it is selective | both |
| 1065, line (NOCRIT-HF) = (SUM-RULE) | bound the speed of the mass in beta by C times the mass | C; measured 2.44 to 3.51 at beta 2.3 to 2.7 | INSIDE 4.04 (above 3.36 in the band only) | the inequality itself, free of the volume; no mechanism | must fail at the transition (ARGUED) | neutral; flux needs its own bound |
| 1108, Way B (also 1076, VB-14) | gap of the face model as a lower bound | 3.142 for the sheets (the recorded reason); at least 5.3, about 11, for the face itself | recorded reason gone, but OUTSIDE | (FACE-SG), then (MON-L); no mechanism | fails at the input: the sheets are massless | neutral only |
| 1021 B8(a); Route Z in the note of 1108 | one-shot methods; mass of order a^2 | 5.38 | OUTSIDE | not looked for | - | - |

Result in one sentence: the new limit removes a recorded reason in rows 1025, 1021, 1031 (A9), 1065 and 1108, but in none of them does it leave a next step that has a method.

Order for a second look: row 1025 in the form of row 2532 first (both recorded reasons are gone, one clean selective inequality is left). Rows 1031 (A9) and 1065 ask for the same thing in other words. Row 1021 only needs its reason corrected. Row 1108 Way B should stay closed.

Rows not read: none. All 97 rows (1012 to 1108) were read in full.

How sure:
- Rows 1025 and 1108 say the length reason in the log text: certain.
- The other three were found by grep in the notes. A reason put in other words can have been missed.
- c for rows 1025 and 1021: sure, as leading exponents at one loop. pi for the sheets rests on a posted, unrefereed theorem.
- The face exponent is a one-loop count and not a theorem. My hand value for one plaquette (5.32) was made before I found the same number on file.
- The U(1) statements for rows 1021 and 1065 are my own reasoning.
- An earlier review on file, `record/library/stopped-lines-review-c.md` (row 2590 part c, 23 December, not checked by another model), covers rows 656 to 1923 with the same limit 4.04. I found it only at the end. It agrees on rows 1025, 1021 and 1108. It lists rows 1031 and 1065 in its table but does not name idea A9 or the line (SUM-RULE).
