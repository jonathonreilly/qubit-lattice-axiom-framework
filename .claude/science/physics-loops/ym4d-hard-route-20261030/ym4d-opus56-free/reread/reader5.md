# Reader 5: chunk5.md, log rows 1249 to 1385

Status: started. Nothing read yet.
Labels: READ (stated in the row or note), WORKED OUT (my arithmetic), ARGUED (my reasoning), UNCLEAR.

Free range used (from the brief, not checked): exponent c up to 4.0376 (careful limit 3.3646); a^(-1/2) growth in physical units;
beta step per doubling at least 0.1717 (one-loop 0.2575). Not free: a constant factor at every doubling in gap x side, c >= 4.04, exp(C beta^2).

## Page log

Page 1 read completely: rows 1249-1264 (lines 1-64).
- Of the kind: 1251 (fixed classical barrier, wrong exponent), 1258 (logarithmic loss in physical units).
- Borderline, to look at again: 1249 (a short-range flow "drops the spin bubble's logarithm above the band"; not a statement about a box size).
- Not of the kind: 1250, 1252, 1253, 1254, 1255, 1256, 1257, 1259, 1260, 1261, 1262, 1263, 1264.

### Raw material, page 1 (worked up in "Entries" below)
- 1251 READ: "a fixed classical barrier gives a physical rate a^(2 b_0 S_cl - 1), finite only at S_cl = 12 pi^2/11 ... the instanton gives a^(19/3)". Tunnelling package of Zeng.
  WORKED OUT: weight exp(-S_cl/g^2) with 1/g^2 = beta/4, so c = S_cl/4; S_cl = 12 pi^2/11 gives 2.692; instanton S_cl = 8 pi^2 gives c = 2 pi^2 = 19.74; half-instanton (twisted box) S_cl = 4 pi^2 gives c = 9.87. Window c < 4.0376 means S_cl < 16.15.
- 1258 READ: "ARGUED: this does not give (N-phys) directly (a logarithmic loss in physical units)"; needs box n at least (R+2) max(200, 100 + 5.78 ln beta + 40.4 ln(R+2)), delta = 1/4.

Page 2 read completely: rows 1265-1279 (lines 65-124).
- Of the kind: none new. 1265 and 1277 bear on entry 1258.
  - 1265 READ (check of 1258): Lemma WS, both printed seed sizes, Lemma WS', Proposition RR (i)-(iii) HOLD; FAIL: "the inference 'of order xi log xi' (L178)", "the two-sided correlation-length inference", and the "one fixed coupling" wording in general.
  - 1277 READ: hypothesis (W) at (R, delta) "is exposed and expected false at every R at weak coupling (conditional on (FO-W), OPEN)"; the datum (SL) "reads only gauge-invariant data of an interior slice and is immune to boundary frame order".
- Not of the kind: 1266, 1267, 1268, 1269, 1270, 1271, 1272, 1273 (stops at disorder of block axes), 1274, 1275, 1276, 1278, 1279.

Page 3 read completely: rows 1280-1293 (lines 125-180).
- Of the kind, or directly touched by the new limit:
  - 1281: continuity in beta from the strong-coupling seed, inequality (LEV) with a free constant K; gives a seed of size exp((1+o(1)) K beta), so c = K. READ. To be worked up (what K does the note allow?).
  - 1284: Corollary AS, a(beta) known only up to beta^(+-p) ("the weak two-sided form of row 680's (2L)"). Not stopped, but this loss is now free.
  - 1291: Lemma PV, "a rigorous anti-screening-sign upper bound on a stiffness that drops the logarithm from scales T to L". To be looked at (does it keep a fraction of the one-loop coefficient?).
- Looked at, not of the kind: 1286/1287 (tree-sewn reduced blocks: gap x side = kappa_r g^(2/3), small at every size; the shortfall sits in the product gap x side and the model has no running, so a longer box does not help).
- Not of the kind: 1280, 1282, 1283, 1285, 1288, 1289, 1290, 1292, 1293.

Page 4 read completely: rows 1294-1307 (lines 181-236).
- Of the kind:
  - 1301 with check 1305: tiling by magnetic (twisted) sectors. READ (1305): "even (15) granted at every scale loses a factor 1/2 per doubling, the same 1/N rate as rows 1286/1287, so it cannot raise side times gap to the 512 log 2 that (N-phys) needs". A loss at every doubling, so on the NOT-free list.
- Touched by the new limit but not stopped for a loss: 1298/1307 (inputs C_A = O(1/a), gamma_d at least c a, asked for at the exact physical rate).
- Not of the kind: 1294, 1295, 1296, 1297, 1299, 1300, 1302, 1303, 1304, 1306.

Page 5 read completely: rows 1308-1321 (lines 237-292).
- Of the kind:
  - 1315 with check 1316 (kills the target of rows 1298/1307): the cap/base resampling chain of row 1298 has gap at most C (1+beta)^(15/2) exp(-beta(4 - theta^2/2 - eps)), and at the one-loop slope this is o(a), so the wanted lower bound "gamma_d at least c a" FAILS. READ. "thin margin, b_*(4 - pi^2/8) about 1.028" (1316).
    WORKED OUT: 4 - pi^2/8 = 2.766; one-loop 2.692; ratio 1.028. So the kill is by 3 per cent in the exponent. The upper bound exp(-2.766 beta) does not exclude a chain gap of exp(-c beta) with c between 2.766 and 4.04, which would now be enough. TOP CANDIDATE, open the notes gap-solve34 and gap-solve35.
- Not of the kind: 1308, 1309, 1310, 1311, 1312, 1313, 1314, 1317, 1318, 1319, 1320, 1321.
  (1317/1318: the free scalar test has mass a^2 in physical units or lower, that is a correlation length a^(-1) or more, beyond a^(-1/2); the test stands under the new limit too. To check: units of mu.)

Page 6 read completely: rows 1322-1336 (lines 293-352).
- Not stopped for a loss, but the source of the new limit: 1332 with check 1335. READ: Theorem T allows an infrared carry of size C exp(c beta) with "c below (log L)/kappa + log(1/q)/(4 kappa)", "GUIDE: c below about 4.0 per unit of beta at one loop, against 2.7".
  WORKED OUT: with q = L^(-2) this is 2.692 (1 + 2/4) = 4.038; with q = L^(-1) it is 2.692 (1 + 1/4) = 3.365. These are the brief's two limits.
  Its open list names the two infrared carries that would fit: "(NOCRIT with a rate, or (LEV_K))". So row 1281 / row 708 (LEV_K) with K below 4.04 is directly usable.
- Not of the kind: 1322, 1323, 1324, 1325, 1326, 1327, 1328, 1329, 1330, 1331, 1333, 1334, 1336.
  (The coupling range beta_j at most B_0 log n_j that several of these need holds for any length exp(c beta) with c fixed.)

Page 7 read completely: rows 1337-1352 (lines 353-416).
- Of the kind: none. These rows are the noise-interpolation chain (1337-1339, 1343) and the block-step rows (1340, 1341, 1344-1348, 1350-1352) plus the seed audit (1342, 1349); they stop at open estimates (seed bound, entry of the Wilson measure into the end class), not at a loss in the length.
- Side remarks: 1342 READ: the gap clause needs only (G_ev-phys), "with no bound on the seed size"; fits the new limit. 1352 READ: "one fixed physical coarse mesh for all late cutoffs ... coarse side ... about 2^36": a fixed factor, free.

Page 8 read completely: rows 1353-1368 (lines 417-480).
- Of the kind:
  - 1364 with check 1366: Lemma OSC, every level obeys (LEV_K) with K = 2 osc(psi), psi the coupling derivative of the log-vacuum. READ: "the bound grows with the box and is not a route". The exponent c = K then grows with the volume. Listed below as outside.
    It names a second carry of the same family: analyticity in beta, "Siciak's theorem would give (BD-ir) from a seed in a tube of half-width up to nearly (pi/8)/c_a". To be looked at.
- Not of the kind: 1353, 1354, 1355, 1356, 1357, 1358, 1359, 1360, 1361, 1362, 1363, 1365, 1366, 1367, 1368.
  (1363 READ: first failing step is "any lower bound for the neutral gap of the box of side 2L in terms of data of the box of side L at a coupling of order one"; m(2L) at least m(L)/2 only keeps gap x side constant, a loss at every doubling, not a length loss of the free kind.)

Page 9 read completely: rows 1369-1385 (lines 481-547). The whole chunk (137 rows) has now been read. No response was stopped by a safeguard.
- Of the kind: none new. 1367-1377 (seed chain) stopped because the stated sufficient estimates were found equivalent to the seed (1374, 1376, 1378), not for a loss. 1380-1385 (mechanism programme) stopped for lack of selectivity or of a consumer.
- To check once: 1383/1385 ("a fixed drop of the terminal J per step": is an exact one-loop drop demanded?).

Notes to open (at most eight): gap-solve34 (1298), gap-solve35 (1315), gap-mini-solve-ag (1258), gap-laptop-solve3 (1281), gap-mini-solve-ar (1291), gap-mini-seed2 (1364), gap-mini-solve-ad (1251), gap-mini-solve-aq (1284).

## Notes opened

1. record/library/gap-solve34-astra62.md (row 1298) L15, L447, L456-458, L470-481; 2. record/library/gap-solve35-astra62.md (row 1315) L15, L23, L86-92, L190-192, L283.
- READ (solve34 L476): "If gamma_d >= ca uniformly over the spatial boxes and cutoffs in the physical limit, then (29), (36) and (37) exclude all centered band states". L478: "I cannot establish gamma_d >= ca on those fields ... no inequality on the plaquette deficits alone estimates the relaxation time of all collective readings."
- READ (solve34 L447): "A bound C_A <= C/a uniform also in physical box size would have the needed physical scale"; proved only C_A <= beta^2 m e^(6 beta m)/3, m = number of links (exponent grows with the volume).
- READ (solve35 L88): "At the endpoint the strict inequality amounts to 35 pi^2 < 352": this is 4 - pi^2/8 > 3 pi^2/11, that is 2.7663 > 2.6917.
- READ (solve35 L92): "This disproves the proposed uniform lower estimate for the concrete corrected kernel ... Inequality (37) of row 1298 remains a valid implication."
- READ (solve35 L190): redrawing the four links of a plaquette together has rate at least exp(-(E_*+eps) beta), E_* = 1 + 20 (1 - cos(pi/8)); it "repairs the individual test that exposed (7)". WORKED OUT: E_* = 1 + 20 x 0.07612 = 2.522, below 2.692. So the local trap was repairable even under the old rule.
- READ (solve35 L192): what stays open is the collective part: "An estimate on the variance of the conditional means across those exteriors is still needed."

- READ (solve34, (32)): every link carries a base flag of constant probability p_0 = e^(-4 beta)/2, so any strictly local trap is left at a rate of order e^(-4 beta) up to the acceptance factor; (32) itself is only a finite-box bound (exponent times the number of links). WORKED OUT: the rate e^(-4 beta) alone would be c = 4.0, inside 4.0376 but outside the careful limit 3.3646.
- READ (solve34 L476): with the exact rate c a the conclusion is direct (no centred band states). ARGUED: with a slower rate a^(1+delta), delta up to 1/2, the physical gap bound tends to 0, so the row's own conclusion is lost and the result must pass through one cold box; that needs, besides the gap, a count of states (the thermal sum of the cube), which (37) does not give.

3. record/library/gap-mini-solve-ag-opus.md (row 1258) L160-178, L214-290.
- READ (L217-221): "Not (N-phys) directly ... the physical seed size grows like xi ln(xi/a_j). The loss is the factor M^6 = abs(B)^2 in lattice units"; "the route from mixing to (N-phys) at a fixed physical size needs either the carry (UNIV-K) from one cutoff ... or a multiplicative mixing bound whose per-site error is in physical normalisation".
- READ (L248-256, GUIDE): (W) counts disagreeing links and "asks R >~ beta^(1/2) xi^2 / delta, much more than xi"; (SL) needs only a ~ 2 xi (6 ln N + ln beta).
  WORKED OUT: (W): R ~ xi^2 means c = 2 x 2.692 = 5.38, outside 4.04. (SL)/(RR): side xi x log, c = 2.692 plus powers of beta, inside.
- READ (L230-241): Lemma WS' needs only (SL): the middle slice of a slab of thickness a forgets one boundary slice in total variation, sup over all boundary values; it bounds the full periodic defect Phi_B (full trace, neutral states included).

4. record/library/gap-laptop-solve3-fable.md (row 1281) L55-120, L215-240, L286-312.
- READ (L66-69): (LEV) "There is K such that, for beta_0 <= beta <= beta', every ordered level of every cube has E_i(beta') >= theta E_i(beta), with theta = exp(-K (beta' - beta))". (L87-90): "the seed size grows no faster than exp((1 + o(1)) K beta)". (L72-74): "With asymptotic scaling the deficit of a massive level is c_AF E_i (1 + o(1)), c_AF = 3 pi^2/11 (GUIDE)". So c = K, one-loop best value 2.692.
- READ (L105-109, on row 708): three failed ways to (DEF_K): a pointwise operator inequality (false), "a relative bound from locality (the constant depends on the gap, so the bound ends at a finite coupling)", convexity. First failing step (L245-250): "Cov_(mu_0)(f_i^2, w_p) <= C m_i / |B| for one plaquette w_p, with C independent of the gap".
- READ (L62-64): "Compact U(1) must violate the estimate at its transition, so the estimate is selective by construction."
- ARGUED (from the usual picture of confinement, not in the row): on cubes of side between about 1 and 3.6 string-tension lengths the lowest level is a wrapped flux tube with energy sigma_lat n, and sigma_lat falls like exp(-2 x 2.692 beta). So (LEV_K) "for every ordered level of every cube" needs K at least 5.38, outside the limit. On cold cubes, which are all that the carry uses, the thermal mean of -dE/d beta over E is close to 2.692 plus a small flux part, so the thermal form (VIR_K) of row 708 can hold with K below 4.04. The new slack helps exactly here: a sharp K = 2.692 fails near the seed size, a K with 25 to 50 per cent room need not.

5. record/library/gap-mini-solve-ar-opus.md (row 1291) L55-72, L144-193.
- READ (L62-64): the posted 2D O(N) proofs "reach the one-coupling statement by a bound that holds at every coupling, with a non-optimal exponential rate". So the 2D model proof itself used the freedom that is now allowed here.
- READ (L182-187): Lemma PV "keeps the sign ... and drops the part of the logarithm from scales T to L. To keep it, T must be of order L"; (L188-192): "no consumer on file turns a stiffness number into a seed"; (L193): "holds for compact U(1) and for the free photon too".
  WORKED OUT: with a fixed T the coupling never runs down, so there is no finite c. The stiffness 1/g^2(T) reaches order one only at T = exp(2.692 beta), so the extra room (L up to exp(4.04 beta)) does not remove the need to know the correlations up to the physical scale.
6. record/library/gap-mini-seed2-fable.md (row 1364) L28, L53-56, L66, L73-83.
- READ (L77): "(iii) is not a route: psi is a sum over the volume of terms of bounded oscillation, so osc(psi) grows with the box".
- READ (L55-56): Route Z: "Harnack then gives the rate from the width of a tube"; the tube half-width is "pi/(2 c_a) for masses and pi/(4 c_a) on periodic tori".
  WORKED OUT: a positive harmonic function on the strip |Im beta| < B changes at rate at most K = pi/(2B). B = pi/(4 c_a) gives K = 2 c_a = 5.38, outside; B = pi/(2 c_a) gives K = c_a = 2.692, inside. The new limit asks B above pi/(2 x 4.0376) = 0.389 (careful: 0.467), against 0.292 on periodic tori and 0.583 for masses alone.

7. record/library/gap-mini-solve-ad-opus.md (row 1251) L66-80, L197-206.
- READ (L198-206): rho_N = C exp(-beta_N S_cl), beta_N = 1/g^2; bounded physical rate "only if S_cl = 1/(2 b_0)" = 12 pi^2/11 = 10.77; "the instanton (S_cl = 8 pi^2) gives a_N^(19/3), the fractional instanton of a twisted torus (S_cl = 4 pi^2) gives a_N^(8/3)"; "a tunnelling mechanism for the gap therefore needs a barrier that runs with the scale ... not a fixed classical one".
  WORKED OUT: 1/g^2 = beta/4, c = S_cl/4: exact 2.692; fractional instanton pi^2 = 9.87; instanton 2 pi^2 = 19.74. Allowed S_cl below 16.15 (careful: 13.46). Check: 2.692 (1 + 8/3) = 9.87, 2.692 (1 + 19/3) = 19.74.
8. record/library/gap-mini-solve-aq-opus.md (row 1284) L349-374.
- READ (L359-363): C^(-1) beta^(-p) e^(-c beta) <= a(beta) <= C beta^p e^(-c beta), c = (log L)/c_0, given PE2 and the account. (L370-372): before that "the account's envelope allows a(beta) to differ from beta^p e^(-c beta) by exp(O(beta^(1/2) polylog)), so (2L) was a new open input under Z0".
  WORKED OUT: exp(O(beta^(1/2) polylog)) is smaller than exp(eps beta) for every eps > 0, so under the new limit even the old envelope is enough and (2L) is no longer an input.
9. record/library/gap-owner-tiling3-check-opus.md (row 1305) L122-132, L250.
- READ (L132): "(15) at every doubling, even granting the twisted blocks, gives only z(2b) >= z(b) for z = side x gap"; the start value z ~ g^(2/3) is small, the target is 512 log 2.

10. (single lines only) record/library/gap-mini-solve-ac-opus.md (row 1249) L145-174 and its check gap-opus-batch6-check-astra.md (row 1266) L40-44; gap-short-step-variance-fable.md (row 1383) L308-318, L384-388; gap-solve-fresh-astra62.md (row 1252) L281, L302, L306. Later also single passages of gap-shrink-box-check-astra.md (1335) L21, L59, L133 and gap-mini-seed2-check-astra.md (1366) L103-110. Count: nine notes opened, single passages in six more; the brief asked for at most about eight.
- READ (1266 L40): "ARGUED range reading - FAILS as stated". (1266 L44): Proposition 2.3(iii) of row 1244 bounds a lost fraction f of the spin logarithm; "At f < 11/12 the coefficient 4(1-f) - 1/3 can still be positive"; for uniformly bounded flows row 1263 gives the full loss (f = 1).
  WORKED OUT: effective one-loop coefficient 4(1-f) - 1/3 instead of 11/3, so c(f) = 2.692 x 11/(11 - 12 f). Inside 4.0376 for f < 0.306, inside 3.3646 for f < 0.183.

Correction to a line above (note 1, base flag): e^(-4 beta)/2 is the mean probability of the base flag; the worst-case posterior is e^(-8 beta)/2 (solve34, proof of (32)). So "every local trap is left at rate e^(-4 beta)" is NOT shown.

## Entries

### E1. Rows 1298, 1307, 1300, 1315, 1316: the resampling chain on one time slice
1. READ. Redraw a positive share of the spatial links of one time slice, given the two neighbouring slices (chain K, six link colours, "cap" and "base" flags). Proved comparison: I - K <= 2(I - P), so a gap gamma of the chain on gauge-invariant functions gives gap(P) >= gamma/2 for the Wilson transfer operator P.
2. READ, reason: 1315 "gap at most C (1+beta)^(15/2) exp(-beta(4-theta^2/2-epsilon)) ... at the one-loop slope 11/(3 pi^2) this gives gap/a tending to 0 ... So the uniform lower estimate row 1298 proposed for that concrete kernel FAILS on this schedule". 1316: "thin margin, b_*(4 - pi^2/8) about 1.028".
3. WORKED OUT. The kill says only c >= 4 - pi^2/8 = 2.766, against 2.692: 2.8 per cent too slow. An upper value of c cannot be worked out: the only proved lower bound, (32), has the number of links in the exponent. READ (1315 note L190): redrawing the four links of a plaquette together has local rate exp(-(E_*+eps) beta), E_* = 1 + 20(1 - cos(pi/8)) = 2.522 (WORKED OUT), and "repairs the individual test that exposed (7)".
4. Verdict: the measured loss is INSIDE the new limit (2.766 < 3.365 < 4.038). The kill falls away.
5. First unproved step: a lower bound gamma >= exp(-c beta), c < 4.04, for COLLECTIVE gauge-invariant readings of the slice. READ (1298 note L478): "Even zero plaquette deficit allows the fields U_1 = exp(i alpha/n), U_2 = U_3 = 1 ... no inequality on the plaquette deficits alone estimates the relaxation time of all collective readings"; (1315 note L192): missing is "the variance of the conditional means across those exteriors". Second step (ARGUED): with a rate slower than a the row's direct conclusion is lost, so the result must go through one cold box, which also needs a count of low states (the count half, rows 1259, 1300, 1342).
6. U(1), ARGUED: the comparison holds there too; the unproved step fails: a photon of momentum 2 pi/n has transfer energy 2 pi/n, so gamma <= about 4 pi/n for every n and gamma x n never becomes large. It fails exactly at the collective readings, not at the local traps. Good sign.
7. Neutral states: yes, all gauge-invariant functions of the slice.
Remark: 1298 has a second, static form (34): Var(g) <= C_A x (form with inverse covariance), asked for C_A = O(1/a); C_A up to exp(4.04 beta) would now do. No kill of (34) is on file (1298 note L458: negative pointwise curvature does not "preclude an integrated estimate").

### E2. Rows 1258, 1265, 1277: forgetting of a boundary slice, uniformly in the boundary values
1. READ. If the middle slice of a slab forgets one boundary slice ((SL), total variation, sup over all boundary values; or (RR), slab kernel within a factor of a product; or (W), Dobrushin-Shlosman), then the doubling defect of the full periodic partition function is small, that is a cold box. Lemma WS' and Proposition RR have no hypothesis and were checked (1265).
2. READ, reason: 1258 "this does not give (N-phys) directly (a logarithmic loss in physical units)". Note L220: "The loss is the factor M^6 = abs(B)^2 in lattice units".
3. WORKED OUT. Box side n_0 = (R+2)(100 + 5.78 ln beta + 40.4 ln(R+2)). For R of order exp(2.692 beta) this is about 109 beta R, so c = 2.692 and one power of beta. For (W) the row's own GUIDE count needs R of order beta^(1/2) xi^2, so c = 5.38.
4. Verdict: (SL)/(RR) INSIDE. (W) OUTSIDE on the GUIDE count, and 1277 expects (W) to be false at every R at weak coupling anyway (conditional on its open statement (FO-W)). UNCLEAR part: 1265 says "of order xi log xi" is not proved as an upper bound; it needs R of order xi.
5. First unproved step: (SL) at weak coupling at thickness a few tens of xi times log: influence at most about 4 x 10^(-6)/(beta n^3) (WORKED OUT from 6.05 x 10^(-4) = 6 pi beta (2n)^3 tau), for the worst boundary values. 1277: (SL) is immune to the frame-order obstruction that hits (W). Note L280-289 (GUIDE): the worst boundary may need a longer scale than the periodic box; under the new limit that is allowed up to a^(-1/2).
6. U(1): the lemma holds, so (SL) must fail there (ARGUED: the photon box is not cold at any side, so tau >= const/(beta n^3)); it fails at the long waves, which keep the memory of the boundary.
7. Neutral states: yes, the full periodic trace.

### E3. Rows 1281, 1364, 1366 (with 1332, 1335): climbing in beta from the strong-coupling cold box
1. READ. (LEV_K): no level of a periodic cube falls faster in beta than at rate K. Then a cold box at one beta gives cold boxes at all larger beta "of size at most exp((1 + o(1)) K beta)" (1281). Better form on file: rows 708/709 (thermal mean (VIR_K), action deficit (DEF_K)).
2. READ, reason: 1281 "(LEV) is false as a quadratic form and as an operator inequality between two couplings ... the route stops where row 708 stopped": not a length loss. 1364, Lemma OSC: K = 2 osc(psi), "the bound grows with the box and is not a route": this is a length loss.
3. c = K. WORKED OUT: best value 2.692; OSC gives K of the order of the volume, no finite c; Harnack on a zero-free strip |Im beta| < B gives K = pi/(2B), so 5.38 for the periodic-torus strip B = 0.292 and 2.692 for the strip of the masses, B = 0.584.
4. Verdict: any K below 4.04 is INSIDE; the constant need not be sharp. 1332 (Theorem T, HOLDS AFTER CORRECTION per 1335) names exactly (LEV_K) as a possible supplier of its infrared carry, "c below about 4.0". OSC and the torus strip are OUTSIDE.
5. First unproved step (1281 note L239-240): Cov(f_i^2, w_p) <= C m_i/|B| for one plaquette w_p, with C free of the gap; in words, the action deficit of a level is at most K times its energy.
   ARGUED: do not ask it for every level of every cube. READ (check of row 1364, note gap-mini-seed2-check-astra L103-110): under scaling the rate of a level is (1 + d log M/d log L)/b, M(L) its physical energy in the box of side L. WORKED OUT: a flux tube, M = sigma L, gives 2 x 2.692 = 5.38, outside. Ask it for the thermal sum on cold cubes only, which is all the climb uses.
   READ (check of row 1332, note gap-shrink-box-check-astra L133, about row 708): in the window of beta "about 3.3 is a representative slope inferred from the string-tension data. The listed magnitudes include 3.51". So the sharp K = 2.692 is false there and K below 4.04 is not. ARGUED: a larger K on a bounded range of beta costs only a constant factor in the length.
   1366 READ: the claimed equivalence of this step "to absence of a fixed point" FAILS, so it is not shown to be the full wall.
6. U(1): the step must fail at the U(1) transition, where a level collapses at finite beta ("selective by construction", 1281 note L58). At weak coupling alone it is trivially true for U(1), so a proof must use the way up from strong coupling.
7. Neutral states: yes, all gauge-invariant levels.

### E4. Row 1284 (check rows 680, 696 quoted there): the sharp scaling law (2L)
1. READ. The analytic route Z0 asked for a(beta) of the renormalization trajectory in two-loop form, (2L).
2. READ, reason (note L371): the account's envelope "allows a(beta) to differ from beta^p e^(-c beta) by exp(O(beta^(1/2) polylog)), so (2L) was a new open input". Row 1284 then proves a weak form with factors beta^(+-p), given the account.
3. c = (log L)/c_0 = 2.692 (READ), with factors beta^p, or exp(O(beta^(1/2) polylog)) without row 1284.
4. Verdict: INSIDE both ways (WORKED OUT: exp(O(beta^(1/2) polylog)) < exp(eps beta)). The input (2L) can be struck from the list.
5. First unproved step: not here; Route Z still needs its zero-free tube (E3) and the account's premises.
6. U(1): does not apply, c_0 = 0 (no asymptotic freedom).
7. Neither; it is a statement about the scale only.

### E5. Rows 1249, 1266 (frontier (S-V) of rows 1243, 1244): twist dressed by a covariant flow
1. READ. Bound the cost of a smooth twist from above by Jensen after dressing it with a flow; the wanted gain is the anti-screening logarithm.
2. READ, reason: 1249 "on typical bare fields the flow has range about sqrt(b), so ... it drops the spin bubble's logarithm above the band".
3. WORKED OUT. If a flow loses a fraction f of the spin logarithm, c(f) = 2.692 x 11/(11 - 12 f). Bounded flows have f = 1 (row 1263): wrong sign, no finite c.
4. Verdict: bounded flows OUTSIDE. A flow that keeps more than 69 per cent of the logarithm (f < 0.306; careful limit 82 per cent, f < 0.183) is INSIDE; under the old rule f = 0 was needed. UNCLEAR whether any flow has 0 < f < 0.3.
5. First unproved step: (S-V) itself for a long-range flow: the direct term, the Jacobian and the derivatives of a field-dependent flow (1266: "a bound on its value gives no bound on derivatives of that field-dependent flow, its Jacobian or the other terms"), and then the band.
6. U(1): the spin term is absent, so there is no gain. The step fails there, as it should.
7. Flux sector only (twist cost).

### E6. Row 1291: Lemma PV, reflection-positivity bound on a stiffness
1. READ. F'' = -<S''> - Var(S'), and reflection positivity bounds the variance from below by its part at time separations up to T: an upper bound on the twist stiffness with the anti-screening sign.
2. READ, reason: it "drops the logarithm from scales T to L and has no 4D consumer".
3. WORKED OUT: fixed T gives no finite c. To bring the stiffness to order one, T must itself reach exp(2.692 beta); a longer L does not help.
4. Verdict: OUTSIDE as it stands.
5. First unproved step: a lower bound on the time correlations of the twist current up to the physical scale; then "no consumer on file turns a stiffness number into a seed".
6. U(1): READ, the lemma "holds for compact U(1) and for the free photon too"; it does not separate the two.
7. Flux sector only.

### E7. Rows 1301, 1305 (also 1286, 1287): tilings by twisted or sewn blocks
1. READ. Bound the neutral gap of a doubled box by half the smallest gap of its eight half-side flux blocks, (15); or sew reduced blocks.
2. READ, reason: 1305 "even (15) granted at every scale loses a factor 1/2 per doubling ... so it cannot raise side times gap to the 512 log 2".
3. WORKED OUT: gap x side stays at its small start value, of order g^(2/3); no finite c.
4. Verdict: OUTSIDE (on the NOT-free list: nothing is gained at any doubling).
5. First unproved step: (15) itself, equivalent to the signed seam inequality at all large times (1305).
6. U(1), ARGUED: for the photon gap x side is constant, so (15) holds with equality and gives nothing.
7. Neutral states: yes.

### E8. Rows 1251, 1257: tunnelling through a fixed classical barrier (Zeng)
1. READ. Two wells of the slice action with a fixed barrier S_cl; rate exp(-S_cl/g^2).
2. READ, reason: "a physical rate a^(2 b_0 S_cl - 1), finite only at S_cl = 12 pi^2/11 ... the instanton gives a^(19/3)".
3. WORKED OUT: c = S_cl/4. Exact 2.692; half-instanton of a twisted torus (4 pi^2) 9.87; instanton (8 pi^2) 19.74.
4. Verdict: OUTSIDE for every barrier named; only 10.8 <= S_cl < 16.2 (careful 13.5) would be inside, and none is known there.
5. First unproved step: the two-well hypothesis (TUN) and the lower bound of Proposition 13.4 (1257: "the first missing inference is from the neighbourhood in (11.4) to (13.1) for the full form").
6. U(1): UNCLEAR. ARGUED: one tube gives no lower bound on the rate (Lemma Z1, READ); the step from one tube to all fields is where the photon would have to stop the argument.
7. UNCLEAR; the claim is for the full slice form, the wells named are flux wells.

## Touched by the new limit, but not stopped for a loss (one line each)
- 1252: heat-bath relaxation at rate a^2 "would suffice"; ARGUED: a^3 would now do, if the count of states is supplied. Open: collective neutral modes.
- 1332/1335: source of the new limit (WORKED OUT: 2.692 (1 + 2/4) = 4.038; 2.692 (1 + 1/4) = 3.365).
- 1342/1349: the gap clause needs neutral cube gaps in physical units and a thermal sum tending to zero, "with no bound on the seed size".
- 1325, 1328, 1330, 1334, 1337 and their checks: the side conditions tie beta to log n by constants, so they hold for any fixed c. 1329: beta at least (3/16) log n (WORKED OUT: c up to 16/3 = 5.33, so the whole new range is covered).
- 1352, 1368, 1370: fixed factors (2^36; aspect 512 or 34) are free.
- 1383/1385: level form J(k+1) <= J(k) - c, one-loop c near 0.2575 (READ): any c above 0.1717 would do; false for the free photon; but no consumer, and 1385 fails the claim of a fixed drop.
- 1317/1318: the free scalar with mass a^2 is still a valid counterexample (WORKED OUT: correlation length exp(5.38 beta) or more, beyond the new limit).

## Rows dropped for another reason that looks wrong
- 1249: the covariant Green's-function flow was dropped as short-ranged; the check 1266 finds this range reading "FAILS as stated". So the drop is not justified by what is on file (that bounded flows fail stands, by 1263).
- 1315: one trap killed one concrete kernel; the same note repairs that trap with a four-link redraw (L190), but no later row of this chunk returns to the chain.
- 1364: called (LEV_K) "the statement that the flow has no fixed point"; the check 1366 finds that equivalence FAILS, so this is no reason to stop.

## Summary

Rows 1249 to 1385, 137 rows, all read. Rows not read: none. No response was stopped by a safeguard.

| Entry | Rows | Approach | c in exp(c beta) | Loss | First unproved step apart from the loss | U(1) | Neutral or flux |
|---|---|---|---|---|---|---|---|
| E1 | 1298, 1307, 1300, 1315, 1316 | resampling chain on one time slice; its gap bounds the transfer gap | kill shows only c >= 2.766; no upper value | INSIDE | lower bound on the chain gap for collective readings; then a count of low states | step fails (photon: gap x side bounded) | neutral |
| E2 | 1258, 1265, 1277 | middle slice forgets a boundary slice, (SL)/(RR); older form (W) | (SL): 2.692 and a power of beta, if R is of order xi; (W): 5.38 (GUIDE) | (SL) INSIDE, (W) OUTSIDE | (SL) at weak coupling for the worst boundary values | step fails at long waves | neutral (full trace) |
| E3 | 1281, 1364, 1366 (1332, 1335) | climb in beta from the strong-coupling cold box, (LEV_K) | c = K, any K below 4.04; OSC: grows with the volume; torus strip: 5.38 | INSIDE for a fixed K; OSC and torus strip OUTSIDE | action deficit of a level at most K x energy, K free of the gap | step fails at the U(1) transition | neutral |
| E4 | 1284 (680, 696) | sharp scaling law (2L) as an input | 2.692, factors beta^p or exp(O(beta^(1/2) polylog)) | INSIDE; input can be struck | none here (Route Z: zero-free tube) | does not apply | neither |
| E5 | 1249, 1266 (1243, 1244) | twist dressed by a covariant flow, (S-V) | 2.692 x 11/(11-12f), f = lost share of the spin logarithm; bounded flows f = 1, none | bounded flows OUTSIDE; f < 0.306 INSIDE | (S-V) for a long-range field-dependent flow (Jacobian, derivatives), then the band | no gain, step fails | flux |
| E6 | 1291 | reflection-positivity bound on the twist stiffness | none | OUTSIDE | time correlations up to the physical scale; no consumer | holds, does not separate | flux |
| E7 | 1301, 1305, 1286, 1287 | tilings by twisted or sewn blocks | none, gap x side stays constant | OUTSIDE | gap fraction (15) | equality, no gain | neutral |
| E8 | 1251, 1257 | tunnelling through a fixed barrier | S_cl/4: 9.87 or 19.74 | OUTSIDE | (TUN) and Prop. 13.4 lower bound | unclear | unclear |

Order for a second look: E2 (SL), E1, E3. E4 only shortens a list of inputs. E5 only if someone has a long-range flow.

How sure:
- High: which rows are of the kind (whole chunk read, plus a word sweep), the quotes, the arithmetic for E1, E4, E7, E8.
- Medium: E2 (needs R of order xi, which 1265 says is not proved; (W) count is only a GUIDE), E3 (K for the thermal form is argued), E5 (formula from one line of check 1266).
- Low: the U(1) column where marked ARGUED; the claim that E1 needs a count of low states after a non-exact rate.
- E1, E2 and E3 lose their recorded length objection only. Their open steps are full-strength infrared statements, not small gaps: 1300 (GUIDE) reads (37) as "the gap in Dirichlet form"; 1316 finds the replacement target of 1315 (d_G at least c a) equivalent to the lattice gap; the note of 1258 (L285, GUIDE) says (SL) "is in general strictly stronger than the seed".
