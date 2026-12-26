# Reader 6 - notes on work/scan/chunks/chunk6.md (log rows 1386 to 1547)

Labels: READ (stated in row or note), WORKED OUT (my arithmetic), ARGUED (my reasoning), UNCLEAR.
Limits used (from the brief): D = exp(c beta); true c = 2.692; allowed c < 4.0376 (careful limit 3.3646). Step in beta per doubling > 0.1717 (one-loop 0.2575).

## Progress
- finished: all 162 rows read; the entries and the summary are at the end of this file

## Entries

### Page 1 (rows 1386-1401) read
Candidates to work out (loss-related): 1391/1392 (UV carry in rate form: "neither form reaches Theorem T when the infrared loss is unbounded"), 1395/1397 (log two-cutoff comparison: "Loss paid: ... a loss growing like a power of K"), 1396/1401 (time coarsening: "no rate (delta = 0 against the 0.173 that (A3) needs)").
Not loss: 1386, 1387, 1388, 1389 (no consumer, not length), 1390, 1393 (no sign / selectivity), 1394 (literature), 1398-1400 (structural inputs open).

### Page 2 (rows 1402-1417) read
Candidates: 1413 (rarity of the discarded set: proved only while Gamma V_large <= (1/2) log(1/e_w); "exclude every r_K = o(1) on unrestricted sides"; stopped volume grows like k) and 1416 ("examples refute only a constant linear in V, with V growing like k^2"). Both are inputs of the ultraviolet carry of 1391/1395; take together with those.
Not loss: 1402/1407 (band direction: equivalence and selectivity), 1403-1406, 1408, 1410, 1415, 1417 (structure of the account's formulas), 1409/1411 (curvature transport false), 1412 (shells: rate and extensivity), 1414 (not run).

### Page 3 (rows 1418-1433) read
No loss-in-length row. 1418-1433 are the computer-assisted block-step at coupling of order one: stopped for cost/certificate error (1418), for no strict four-dimensional decrease (1421, 1424, 1425, 1430, 1431), Lean replays (1427, 1428, 1432, 1433), and two rows of the UV carry (1419, 1422: open inputs). No RESULT marker in the chunk: 1419, 1423, 1426, 1428 (only the assignment text is given).

### Page 4 (rows 1434-1449) read
No clear loss-in-length row. 1434/1436, 1438/1440, 1439/1441 (block-map noise factors: closed classes, not selective), 1442/1443 (direction: keep Wilson), 1444/1447/1448 (reading rows on the ultraviolet construction), 1445 (event-and-contraction input (GC): negative at small bare sides, U(1) passes the surviving variant), 1446, 1449 (reading rows).
Possible remark on 1449: it says the neutral seed must be stated on one trajectory, "not uniformly on the log window, which should fail at the window top (GUIDE)". Look again at the end.

### Page 5 (rows 1450-1465) read
Useful for the loss accounting: 1456 READ: "(A0) on the tail with any kappa above c_0, so (A3) becomes c below (3 pi^2/11)(1 + log(1/q)/(4 log L)), about 4.04 at q = L^-2". That is the same 4.04 as in the brief: the limit is the loss the ultraviolet carry (A1) with geometric rate q can pay.
Not loss: 1450-1455 (reading rows, replay), 1457-1459 (Lean design/build), 1460/1463 (large-block kernel: loss of the Hessian, not of the length), 1461/1462/1465 (averaged purity: open estimate), 1464 (release gives no step at order-one coupling).

### Page 6 (rows 1466-1481) read
Candidates to look at again: 1479 (one-step decrement (DR): "uniform strict drift fails on every family containing" fundamental-adjoint centres; "needed statement is (DR-orbit), b(S_k; a) at least b_min for every k with limit 0.2575 ... the tail needs a rate"); 1470 (closed "by count": number of steps from the weak-coupling floor down).
Not loss: 1466 (block side 2^40: readout and stiffness incompatible), 1467, 1468/1469 (design), 1471/1473 (end class only for beta <= 1/40000), 1472/1478/1480 (pointwise and integrated small-field bounds fail for the side-two map), 1474/1476 (no method at coupling of order one), 1475 (class-wide mixing refuted), 1477, 1481 (reading).

### Page 7 (rows 1482-1497) read
No clear loss-in-length row. 1482, 1486, 1487 (number-theory tools: closed), 1483 (check of 1479: one-step decrement on a finite torus undefined; first-step decrement not selective), 1484, 1485, 1488, 1489, 1491, 1493 (interface test at beta = 23/10: open), 1490, 1492, 1494, 1495 (side-two pin), 1496/1497 (direction checkpoint; several candidates listed as "all on file or dead", reasons not in the row).

### Page 8 (rows 1498-1513) read
STRONG candidate: 1511 (c) READ: "(4) diverges for every fixed physical side even with R, lambda, L chosen per cutoff; any bound paying a growing prefactor against a lattice-resolution covariance rate cannot give (PUR-io)"; "the excess test is not queued (by (c) a pass gives fixed-coupling decay, not the seed)". Stopped because the side grows in physical units -> work out c from the note.
Not loss: 1498/1501/1502 (finite list of loop expectations: re-encodes the seed), 1499/1500 (interface join refuted), 1503-1509 (Lean build), 1510/1512/1513 (covariance bound with decay open).

### Page 9 (rows 1514-1529) read
Candidates: 1514 (check of 1511: advice "queue the side-4 excess test only if a consumer reads fixed-coupling decay"), 1515/1516 (transport along beta: "a terminal coupling interval with its own rate and an absolute prefactor must shrink like b^(-4K)"), 1517/1519 and 1522/1523 (restarted transport, accepts K at most C log L for any C; the length depends on C -> work out), 1528 (COSET-STIFF needs "decrement delta_0 > 0.173 per doubling": already the new limit).
Not loss: 1518, 1524, 1525 (Lean), 1520/1521 (equivalent or stronger than the target), 1526/1527 (exact reformulation), 1529 (replica twist: contains the seed at a nearby coupling).

### Page 10 (rows 1530-1547) read: the whole chunk is now read once
STRONG candidate: 1542 READ: "row 1108 closed Way B of BR-2 because the sheet rate pi exceeds the asymptotic-freedom rate 3 pi^2/11, but Theorem T ... admits a seed size up to the power 1 + p/4 ... the sheet's power is 11/(3 pi) = 1.167 ... inside the window". So c = pi = 3.1416: inside both limits.
Not loss: 1530/1535, 1536/1540, 1538/1546 (spin response only for R <= beta^(1/16) or so: no consumer), 1531, 1534, 1545 (literature), 1532/1543, 1533/1541 (selective facts), 1529/1539, 1544, 1547 (block step obstructions).
Now opening notes (at most about eight): k2-solve-fable (1542), seed-solve-astra62 (1511), univk-rate-fable (1391), r11-tool-design-fable (1517), band-fresh-fable (1402), k2-signed-readout-fable (1479), seed-direction-fable (1515), time-coarsen-fable (1396).

### Note opened (1): gap-mech-k2-solve-fable.md L38-372 (row 1542) - main findings
- READ L86-104: Way B of BR-2 was closed because pi > 3 pi^2/11, "a lower bound by a sheet rate is zero in physical units". READ L94: "pi = 3.14 < 4.04".
- READ L125-129: posted two-dimensional O(4) theorem: c sqrt(beta) e^(-pi beta) <= m_lat <= C sqrt(beta) e^(-pi beta) "for the full transfer gap"; preliminary length exp(pi beta + C sqrt((1+beta) log(2+beta))) (posted, not checked in the lane).
- READ L192-197 table: sheets c = 3.142 (inside); (LEV_K) with the largest published logarithmic rate, c about 3.3 (inside 4.04, at the edge of 3.3646); doubled sheet rate 2 pi - eta (outside); a flow that keeps the fraction f of the one-loop drift at every scale, c = 2.69/f, inside iff f > 2/3.
- READ L336-341 first failing steps: sheets: (MON-L); levels: (LEV_K); stiffness flow: no continuous twist on gauge-invariant data, frame (N1)-(N3).
- WORKED OUT: ln 2/pi = 0.2206 per doubling, between 0.1717 and 0.2575. pi/2.692 = 1.167. pi < 3.3646 too.
### Note opened (2): gap-br2-direction-fable.md (row 1108, needed to read row 1542) L35-60, L72-133, L164-205
- READ: model W(beta_L, beta_M, beta_T) on Z^2 x Z^2 (one plane, mixed planes, other plane). Step (i) (FACE-SG): clustering of gauge-invariant local observables at the face (infinity, beta, beta). Step (ii) (MON-L): m(beta_L, beta, beta) >= m(infinity, beta, beta) for beta_L in [beta, infinity).
- READ L188-191: Way B (this at every beta >= beta_0) was dropped for (FACE-SCALE): "Since pi > 3 pi^2/11, the anchor rate times l/a_j tends to zero like e^(-0.45 beta_j) ... zero in physical units".
- READ first unproved steps: (MON-L), "no mechanism", first exact case (GH2-DESC) L95; face part (i-b), beta_T from about 10^-3 to beta, "no reduction", first lemma (P4-MIX) at kappa of order one, neutral sector; face part (i-a), sign-cluster decay in a field; the torus step with flux sectors (P-GAP) and (D-SUB).
- READ against at large beta: guide sign of the monotone form negative on boxes with one transverse plaquette at beta_M >= 8.5; at equal couplings near 3.4 (row 1090).
- READ U(1): L97 "Compact U(1) in the same model: the relative phase of the two fields stays massless at large beta_M"; the sheet itself is the XY model. So the argument fails for U(1) at the sheet's own gap and at (GH2-DESC): good.
- WORKED OUT: 0.45 = pi - 2.692; the box grows like a^(-0.167), below a^(-1/2).

### Note opened (3): gap-seed-solve-astra62.md (row 1511) L120-232
- READ (3): with costs counted after the best local gauge on the cube of side R, C_i < N_R + b_i gives exponential decay of gauge-invariant correlations (proved as an implication; checked in row 1514).
- READ (4): -log P_K <= 768 beta_K u n^3 N_R |V| / L * e^(-lambda D), D = u/2 - R - 4, u = n/512, if the criterion holds "throughout 0 <= t <= beta_K".
- READ reason for stopping L217: "For every fixed physical side l ... the right side of (4) tends to infinity"; L223 "a bound that pays a growing absolute prefactor against a single ordinary covariance rate at lattice resolution".
- WORKED OUT: with lambda = m a (physical rate) the right side is small as soon as lambda u/2 >= 4 log n + log beta + log(N_R |V|/L) + const, all terms O(beta). So n = const * beta / (m a): the side is the physical size times ONE POWER OF beta (= log(1/a)). c = 2.692 if the cube side R(t) is of physical size; if R(t) = exp(c_R t), c = max(2.692, c_R), again up to a power of beta. Inside. The obstruction (c) of row 1511 disappears completely.
- First unproved step: C_i(t) < N_R + b_i for some R = R(t), at every t in [0, beta] (only the case R = 4, t <= 23/10 was looked at: 796 residual links, excess sum below 554; at large t R must grow like the correlation length). Supremum over ALL exterior values.
- U(1): (3), (4) are group-blind; the hypothesis is false for U(1) at weak coupling (it would give exponential decay of plaquette correlations). So U(1) fails exactly at the unproved step.
- Neutral: yes, (3) is for all gauge-invariant local functions, (4) for the centre-neutral trace.

### Note opened (4): gap-univk-rate-fable.md (row 1391) L120-157, L191-216
- READ 5.4 table (what loss each form of the ultraviolet carry absorbs): geometric rate q^K with constant l^4: seed size up to (L^K)^(1 + log(1/q)/(4 log L)) (this is the 4.04 for q = L^-2); extensive but polynomial rate K^(-r): "a power of the logarithm of the cutoff scale", K^((r-1)/4); the account's own form (constant e^(c l^4)): only (log K)^(1/4).
- READ 5.5: "Theorem T needs (A1) at its full stated strength: a geometric rate and a constant at most polynomial in ell". (A1) is separated from the account by two statements: (LOG) and (GEO).
- ARGUED: this is the supply side of the new limit, not an infrared line. The brief says the new limit is known; the rows 1391-1422 were not dropped for a loss in the box size, they were asked to deliver exactly the rate that gives the limit. If the new limit rests on another proof, these rows are not needed; if it rests on (A1), they are still open. I list them once, as one entry.

### Note opened (5): gap-r11-tool-design-fable.md (row 1517) L28-62, L93-106, L149-262
- READ (VIR_K): D_s G(t;B;s) <= -K(s) t (dG/dt)(t;B;s), G = log of the vacuum-normalized thermal sum; level form (LEV_K): -dE_i/ds <= K E_i. READ Theorem TR: it gives G(t_0 E(s); B; s) <= G(t_0; B; beta_0), E = exp(integral of K).
- WORKED OUT: with K constant on [beta_w, infinity) the cold box at beta has time side t_0 exp(K (beta - beta_w)), so c = K. New limit: any constant K < 4.04 (careful: 3.36) is enough; the true asymptotic value is 2.692; so the rate may be wrong by 50 (25) per cent.
- READ TR2 (restart): accepts K <= C log L, any C, on cold cubes only, but the half side goes from a to 2 (2^k a)^2 every 1/(2C) in beta. WORKED OUT: log(side) doubles every 1/(2C): side = exp(exp(const * beta)). OUTSIDE for beta to infinity; harmless only on a bounded range of beta.
- READ first unproved step: a proof of (VIR_K)/(R11') itself: "the selective form bound", all classes of generators on file (table 2.2); known K <= 12|B|/m (volume factor) and K <= C m^(-p).
- READ U(1): Corollary FLOOR: for compact U(1) the inequality itself must fail on some cold cube inside the crossing interval. Good.
- Neutral: G is the full thermal sum (all sectors), so neutral states are covered.

### Note opened (6): gap-seed-direction-fable.md (row 1515) L137-182, L205-300, L306-356
- READ 2.3: "a majorant with an absolute prefactor A_K >= A_0 > 0 needs w_K <= C b^(-4K)/A_0. A terminal interval with its own rate must shrink like the fourth power of the spacing." READ 3.3: "an absolute bound is circular on the last root interval". Both conclusions are for ONE fixed physical side l.
- WORKED OUT: b^(4K) = a^(-4): the per-plaquette prefactor is paid by e^(-m L) as soon as m L >= 4 log(1/a) + O(log log) = 4 * 2.692 beta: L = (10.8 beta)/m physical units. One power of beta. Inside. So case (i) is no obstruction any more.
- READ 3.4 item 2 (VIR-top): "(VIR_K) on the last root interval at weak coupling, with the integral of K at most log b ... no consumer until the band is crossed ... I do not propose it as a row". WORKED OUT: log b is the exact one-loop value; the new limit allows 1.5 log b (careful: 1.25 log b).
- READ 4.1 (RATE-io): a rate lambda_K >= m_0 b^(-K) at infinitely many K with ANY prefactors gives the gap without the purity; the obstruction of row 1511 does not reach it.

### Note opened (7): gap-band-fresh-fable.md (row 1402), tables 3.1 and 3.4 only
- READ C1: "finite-size criterion at each beta: box at least xi(beta) ... infinite cost at late cutoffs unless a UV carry exists"; C2: transport along beta, d(m^2)/d(beta) at most C m^2, "a matrix-element bound in the band" (same as (VIR_K)); C3 exact two-scale inequality: no exact coupling. None of the nine classes was dropped for the size of a loss; the loss accounting is in rows 1391 and 1542.

### Note opened (8): gap-k2-signed-readout-fable.md (row 1479) L206-226, L295-331, L363-424
- READ: (DR-orbit) b(S_k; a) >= b_min > 0 for every step, limit 0.2575; the row works with b_min = 0.13. WORKED OUT: if the step map starts from the weak-coupling base of the continuum construction, any b_min > 0 is enough (finitely many steps below the floor); if it runs from the bare coupling at every scale, the AVERAGE decrement per doubling must exceed 0.1717 (careful: ln 2/3.3646 = 0.2060). 0.13 would give c = ln 2/0.13 = 5.33, outside.
- READ: Corollary SL1 ("uniform strict drift (DR) fails on every family containing ...") is a statement about ONE step. ARGUED: neither old nor new limit needs a drift at every single step, only on average; so SL1 is no reason to stop. But the rows were not stopped for that: they stopped because no bound of the step holds at coupling of order one (rows 1472, 1480, 1492) and the limits on a finite torus are undefined (check 1483).
- READ U(1): first-step decrement of Wilson U(1) is positive too (tadpole), persistent decrement 0. So U(1) fails only in the limit k to infinity of (DR-orbit).

### Completeness check done
Searched all TEXT parts of the chunk for "physical side/size/units/rate", "exponent", "grows", "diverges", "power of K", "per doubling", 0.173, 0.2575, 3 pi^2/11. No candidate beyond those listed above, except: 1397 "FAIL: the reading of Theorem E ... as (A1*), even with (GEO), because of the ell^8 term". WORKED OUT: an error l^8 q^K with q = L^-2 allows l up to L^(K/4), i.e. c < 2.692 * 5/4 = 3.3646. That is exactly the "more careful limit" of the brief. So the l^8 term is no reason to reject.

### Note lines opened (9): gap-sing-direction-fable.md (row 1115) L205-252 only, for the rate of the sheet model at full transverse coupling
- READ (guide grade, recalled one-loop formula): at beta_T = beta = 2.4 the slope of the two-point value gives a stiffness "B about 6.5, or 2.7 b" for the face; for the first-case model P4 "about 3.9, or 1.6 b". "(FACE-SCALE) of row 1108 fails at guide grade, as at the anchor or worse. So Way B ... is closed at guide grade."
- WORKED OUT: room above the anchor is 4.0376/pi = 1.285 (careful 1.071) in the stiffness. 2.7 beta gives c = 2.7 pi = 8.5; 1.6 beta gives 5.0. Both OUTSIDE if the ratio persists at large beta.
- WORKED OUT (Gaussian level, large beta): with A_A = 0 the two polarizations along B have the forms p_A^2 (longitudinal) and p_A^2 + p_B^2 (transverse); only the first gives a two-dimensional logarithm, and the average of p_nu^2/p_B^2 is 1/2. So a link of the face looks twice as stiff as a free sheet (2 beta against beta). This agrees in order with the 2.7 above. How the face coupling runs from there: UNCLEAR.

---

# ENTRIES

## Entry A. Row 1542 `gap-mech-k2-solve-fable` (re-reading of row 1108 `gap-br2-direction-fable`, "Way B", and row 1115)
1. Approach (READ): split Z^4 into two planes, freeze the plaquettes of one plane (coupling beta_L = infinity). The other links then form two-dimensional O(4) spin sheets, which have a posted mass gap. Bound the isotropic rate from below by the rate of this frozen model.
2. Reason for stopping (READ): 1542: "row 1108 closed Way B of BR-2 because the sheet rate pi exceeds the asymptotic-freedom rate 3 pi^2/11"; and 1542 itself recommends no row: "COMB moves no open input ((MON-L) has no mechanism, the face has no rate, (A1) is open)".
3. Length: single sheets (beta_T = 0): rate sqrt(beta) e^(-pi beta) (READ, posted theorem), so box about beta e^(pi beta), c = pi = 3.142 (WORKED OUT): 1.167 times the one-loop exponent, box growing like a^(-0.167), 0.2206 in beta per doubling. For the model that the route needs (beta_T = beta, "the face") no rate is on file. The record's own guide numbers give c = 8.5 (WORKED OUT from stiffness 2.7 beta), first-case model 5.0.
4. Verdict: single sheets INSIDE both limits. Face: UNCLEAR, at guide grade OUTSIDE.
5. First unproved step apart from the loss (READ): (MON-L), m(beta_L, beta, beta) >= m(infinity, beta, beta) for beta_L in [beta, infinity), at all large beta; first exact case (GH2-DESC): two O(4) fields coupled by a two-dimensional SU(2) gauge field cluster at a rate that does not depend on beta_L. Next: the gap of the face for beta_T from about 10^-3 to beta (first lemma (P4-MIX)). Next: the torus step with flux sectors ((P-GAP), (D-SUB)). Guide evidence against box-uniform proofs of (MON-L) above beta about 3.4 (row 1090).
   WORKED OUT: the unused part of the limit may be spent in (MON-L): a factor e^(-0.896 beta) (careful: e^(-0.223 beta)) can be lost there, if the face kept the rate of the free sheet.
   Remark (ARGUED, mine, unchecked): the leg at beta_T = 0 (loosen beta_L first) is named on file as a by-product of (GH2-DESC) (row 1108 L243). Taking that leg first avoids the stiff face; the remaining leg, beta_T from 0 to beta at beta_L = beta, has no statement in the lines I read.
6. U(1) (READ): the sheet becomes the XY model, massless at low temperature, so the argument fails at the very first input; (GH2-DESC) and (P4-MIX) are also false for U(1).
7. Neutral: yes for local gauge-invariant observables (the posted rate is for the full transfer gap). Flux sectors on finite tori are a separate missing step.

## Entry B. Row 1511 `gap-seed-solve-astra62` (check 1514; follow-up 1515 section 2.3 and 3.3)
1. Approach (READ): a finite-cube test for influence of boundary data, counting changed links after the best local gauge on the cube of side R. If C_i < N_R + b_i, gauge-invariant functions decay exponentially, (3); integrating the plaquette difference in the coupling gives a bound (4) on the neutral purity.
2. Reason (READ): 1511: "(4) diverges for every fixed physical side even with R, lambda, L chosen per cutoff; any bound paying a growing prefactor against a lattice-resolution covariance rate cannot give (PUR-io)"; "the excess test is not queued (by (c) a pass gives fixed-coupling decay, not the seed)". 1515: "a terminal coupling interval with its own rate and an absolute prefactor must shrink like b^(-4K)".
3. Length (WORKED OUT): right side of (4) is beta n^4 R^8 e^(-lambda n/1024) up to constants; small for n = const * beta/lambda. With lambda the physical rate: physical size times one power of beta, c = 2.692. With a cube side R(t) = e^(c_R t): c = max(2.692, c_R). ARGUED (Gaussian picture, unchecked): the test itself needs R of order sqrt(beta) times the correlation length, again only a power of beta.
4. Verdict: INSIDE. The recorded obstruction disappears completely, since the size may grow like log(1/a). The refutation of the older test (W) also stops at R about 14.8 (WORKED OUT from its bound 3[1 - ((R-1)/(R+1))^3] < 1), so it does not touch R growing with beta.
5. First unproved step: C_i(t) < N_R + b_i at some R = R(t) for EVERY coupling t in [0, beta]. The only case looked at is R = 4, t <= 23/10: "a uniform excess sum below 554 over 796 residual links". For large t: nothing on file; it is a supremum over all exterior values.
6. U(1): (3) and (4) hold for any compact group; the test must fail for U(1) at weak coupling at every R, because it would give exponential decay of plaquette correlations. So U(1) fails exactly at the unproved step.
7. Neutral: yes (all gauge-invariant local functions; centre-neutral trace). ARGUED: the same comparison of tori applies to Phi(D) itself, flux sectors included.
   Robustness (ARGUED): the loss is only a power of beta, not a power of 1/a. This is the weakest demand on the new limit of all entries.

## Entry C. Rows 1515 (3.3, 3.4), 1516, 1517, 1519, 1520, 1521, 1522, 1523 (transport along beta; the base is row 708)
1. Approach (READ): (VIR_K): the thermal mean of the level velocities in beta is at most K times the thermal mean energy. Then a cold box at beta_w is carried to beta with its side multiplied by exp(integral of K).
2. Reason (READ): note of 1515 L279-290: "(VIR-top): (VIR_K) on the last root interval at weak coupling, with the integral of K at most log b ... no consumer until the band is crossed ... I do not propose it as a row"; 1516: "integral of kappa at most log(u/v_0)"; 1522: "the open factor is t L^3/log L". So the exact one-loop rate was demanded at weak coupling, and at order-one coupling no method was found.
3. Length (WORKED OUT): c = K for constant K, times a power of beta. True value 2.692. Table in 1542 (READ): "largest published logarithmic rate near the window", about 3.3.
4. Verdict: INSIDE for every constant K < 4.04 (careful 3.36): the rate may be wrong by 50 (25) per cent. OUTSIDE: the restarted form with K <= C log L (row 1517, TR2), side = exp(exp(const beta)), useful only on a bounded range of beta; and the absolute form of 1522 (volume factor).
   WORKED OUT: the two fit together: any K <= C log L up to some fixed beta_1 (TR2), constant K < 4.04 above beta_1.
5. First unproved step: the inequality itself at coupling of order one ("no tool ... designed or built", 1517); then the same with constant K < 4.04 for all larger beta.
6. U(1): at weak coupling the inequality holds with small K (ARGUED: photon levels of a box do not move with beta, flux levels move like 1/beta), so this half is not selective. What fails is the start: no cold box in the massless phase, and by Corollary FLOOR (READ, 1517) the inequality breaks on the way through the transition.
7. Neutral: yes, the full thermal sum with all sectors.

## Entry D. Rows 1391, 1392, 1395, 1397, 1413, 1416, 1454 (ultraviolet carry (A1), the supply side of the new limit)
1. Approach (READ): compare log Z of one physical torus at two cutoffs, with an error extensive in the volume l^4.
2. Reason (READ): 1391: "neither form reaches Theorem T when the infrared loss is unbounded"; 1395: "with the account's polynomial rate, a loss growing like a power of K"; 1397: "FAIL ... even with (GEO), because of the ell^8 term"; 1413: rate only for volumes up to about (1/2) log(1/e_w).
3. Length: gives no box itself, it says how large a box may be. WORKED OUT with q = L^-2: error l^4 q^K pays 3/2 (4.04); error l^8 q^K pays 5/4 (3.3646, the careful limit of the brief); a polynomial rate K^(-r) pays only a power of log(1/a).
4. Verdict: the l^8 objection of 1397 is INSIDE the careful limit. A polynomial rate would still serve lines whose loss is a power of beta (Entry B), not Entry A or C.
5. First unproved step: (LOG) (error at the level of logarithms, extensive) and (GEO) (geometric rate; an age factor when old remainder coefficients are read).
6. U(1): nothing fails; not selective. 7. All sectors (partition functions).
   If the new limit rests on another proof, this entry needs no second look.

## Entry E. Rows 1396, 1401 `gap-time-coarsen-fable`
1. Approach (READ): show that doubling the time step does not raise the neutral quotient.
2. Reason (READ, partly loss): "no rate (delta = 0 against the 0.173 that (A3) needs) and no entry"; 1401 closes the line "with no proof row".
3. Length: beta does not fall at all per step, so no c from this step alone (WORKED OUT). The full chain would give a box polynomial in beta, "at belief grade, false at large beta" (READ).
4. Verdict: OUTSIDE; the new limit does not help (0 < 0.1717).
5. First unproved step: the inequality at beta in [2.3, 2.6]; then the space-like step (R), which must supply the whole rate.
6. U(1): expected false at weak coupling (guide, 1396), not derived (1401). 7. Neutral: yes.

## Entry F. Rows 1479, 1483 `gap-k2-signed-readout-fable` (partly)
1. Approach (READ): one block step of side 2 with an exact twist carry; show that the measured coupling falls by a fixed amount per step.
2. Reason (READ, partly a rate demand): "uniform strict drift (DR) fails on every family containing them"; "the needed statement is (DR-orbit) ... with limit 0.2575"; "the tail needs a rate". 1483: fails as stated on a fixed torus.
3. c = ln 2/(mean fall per doubling) (WORKED OUT): 0.2575 gives 2.692; allowed down to 0.1717 (careful 0.2060); the row's 0.13 gives 5.33.
4. Verdict: INSIDE if the MEAN fall is above 0.1717; single steps may even go up (ARGUED), so the first quoted reason is no obstacle. With 0.13 at every scale: OUTSIDE (harmless if used only on a bounded range of beta).
5. First unproved step: sign and size of the fall for the SU(2) Wilson action in the right order of limits (1483), with an error K/x uniform in the volume; then any step at coupling of order one.
6. U(1): the first step falls too (tadpole); only the persistent part is 0. So U(1) fails only in the tail of (DR-orbit). 7. Neutral: yes (the sixteen twisted masses are kept).

## Entry G. Rows 1528, 1537 `gap-mech-attack-neon` (one line)
COSET-STIFF asks "decrement delta_0 > 0.173 per doubling" (READ): this is already the new limit. It was dropped because the stiffness is never defined (1537), not for the loss. No second look on this ground.

## Remark on rows 1449-1465, 1468, 1510, 1529 (ARGUED)
These rows ask for a cold (neutral) box on ONE fixed physical side along one selected trajectory. No line was dropped there for a loss, but every new attack briefed after row 1449 inherited the fixed side. That is why row 1511 saw an obstruction where there is none now.

# DROPPED FOR ANOTHER REASON THAT LOOKS WRONG (sparing)
- 1529: dropped because "its unproved part ... contains the seed at a nearby coupling (ARGUED)". Check 1539 finds that deduction unsupported. The line (replica swap as an inner twist, test (HT)) is still at least as strong as the target, so only the recorded reason is wrong.
- 1407 names three open estimates that 1402 had treated as settled. Two were followed up (1409, 1445); the relative winding comparison of row 1131 was not, in my rows.

Correction to Entry D: row 1413 proves the rate when Gamma V_large <= (1/2) log(1/e_w) (READ). ARGUED: if e_w is a power of the number of steps K, that is a volume of order log log(1/a) only, too small even for a side that grows like a power of log(1/a).

# SUMMARY

| Row | Approach | c | Inside / outside | First unproved step (apart from the loss) | Weakly coupled U(1) | Neutral or flux only |
|---|---|---|---|---|---|---|
| 1511 (1514, 1515) | finite-cube boundary test up to a gauge; decay rate pays growing prefactors | 2.692 times powers of beta (c_R if the cube grows as e^(c_R beta)) | inside | C_i(t) < N_R + b_i at some R(t), for every t in [0, beta]; only R = 4, t <= 2.3 was looked at | fails exactly there | neutral, full trace |
| 1542 (on 1108, 1115) | isotropic rate at least the rate of the model with one frozen plane (O(4) sheets) | pi = 3.142 for free sheets; needed coupled model unknown, guide 8.5 | sheets inside; coupled model unclear, guide says outside | (MON-L) at all large beta; gap of the coupled sheets; torus step with flux sectors | fails at the sheet gap (XY model) | neutral local; flux on tori missing |
| 1515, 1516-1523 | carry a cold box along beta with relative rate K | K | inside for constant K < 4.04 (3.36); outside for K = C log L and for the volume-factor form | the inequality itself at coupling of order one; then constant K for all larger beta | weak-coupling half holds; start and crossing fail | full thermal sum |
| 1479, 1483 | fall of the measured coupling per block step | ln 2 / mean fall | inside if mean fall > 0.1717 (0.206) | sign and size of the fall for SU(2), error uniform in volume; step at order one | fails only in the persistent part | neutral |
| 1391-1397, 1413, 1416, 1454 | two-cutoff comparison (supplies the limit) | none; l^4 error pays 4.04, l^8 error pays 3.3646 | l^8 objection inside; polynomial rate pays only powers of beta | (LOG) and (GEO) | nothing fails | all sectors |
| 1396, 1401 | time coarsening | none (no fall of beta) | outside | the inequality at beta 2.3-2.6, then the space step | expected false, not derived | neutral |
| 1528, 1537 | colour-split stiffness | asks > 0.173 per doubling | already the new limit | stiffness undefined | - | - |

Rows not read: none (all 162 rows, 1386 to 1547, read once in full). No RESULT text in the chunk for 1419, 1423, 1426, 1428, 1534 (only the assignment). Notes opened: eight, plus about 50 lines of a ninth (row 1115).

How sure: the list of rows is fairly sure (full reading plus a word search). 1511: sure that the recorded obstruction disappears; no view on whether the test is true at large beta. 1542: sure of the arithmetic for free sheets; the guide number for the coupled model is one short run at one coupling. 1515-1523: sure of c = K. The remarks labelled ARGUED are mine and unchecked.
