# Referee I: positivity of the averaged null energy operators, (1249), and the operator framework (1299)-(1347)

File refereed: `record/ym4d-method-transfer-astra63/transfer.md`, called T. All plain line numbers refer to T. Release files are under `_releases/OpenAI-YM-20261028/YM/` (T's `O/LogFees` is `YM/OPE/Log/Fees.lean`, and so on). My test files are in `work/referee/`, names `refI_*`.

"Holds" below means: I recomputed the step by hand and it follows from the inputs listed in (b.3). It never means "looks plausible". Every display was gone through at least twice, the detector part (1258)-(1298) three times.

---

## (a) Verdict

**(1249), line 21991, obtained at 22883-22887: FOLLOWS, conditionally on the inputs of (b.3).** I tried to break every step and found none that fails. The scope is the one T states: the stress-generated space (936) of one phase, each fixed direction e, the null integral over the full line.

**The framework (1299)-(1347): HOLDS under the same inputs.** In detail:

| Question | Answer | Where |
|---|---|---|
| Existence and domain | For bounded Borel g, A(g) is an operator on Dom(K) with norm bound `\|A(g)psi\| <= \|g\|_inf \|K psi\|`, bounded on every cut K <= k, and it commutes with K. On the core W_0 it is the norm limit of compactly supported smears. For real g it is therefore essentially self-adjoint on the union of the K cuts (my remark, immediate from (1300)). | (1300) 22931, (1303) 22971 |
| Commutation for different g on one null plane | Yes, on every K cut, hence also in the strong sense. Nothing is claimed for different parallel planes. | (1304) 22992 |
| Vacuum | A(g) Omega = 0, because K Omega = 0. | (1300) |
| Bound by the total null momentum | `-\|g\|_inf K <= A(g) <= \|g\|_inf K` for real g, `0 <= A(g)` for g >= 0, A(1) = K. | (1250), (1300), (1304) |
| Transverse energy cost, f-sum rule | (1305), (1328)-(1335), (1337), (1338) hold. | 23012-23510 |

**The places where trouble was expected**

| Place | Result |
|---|---|
| Two real preparations of one vector (CLXXXVI) | Correct. The strip argument is sound at both edges (checked numerically to 1e-14, test H). Passing from W to V is done by analytic continuation of the positive kernel together with all axial derivatives (22344-22346), not by density. Density alone would not have been enough, and T says so. |
| Endpoint kernels (CLXXXIX) | Correct. Evenness of n = 2+2j is really needed (test A shows failure for odd n). |
| Upper end and small tip (CXC) | Correct. At n = 2 the plain norm bound (1290) is exactly marginal, Q^2 (D1 D2)^(-1/2). It is saved by the factorisation (1272)/(1273) for lengths up to Q^a and by the factor h^(-1/2) above that. |
| Lower end and normalisation (CXCI) | Correct, sign and constant. c_h = (pi/8) int h^2 dq/q was confirmed three times: test A, test B, and a one-photon computation by hand. |
| Exchange of limits | Q -> infinity is taken with fixed exponents, chosen in a non-circular order: J, then P_0(J) and P, then theta, P_1, c', A, and B last for the factorisation; the error order l after B (22246, 22720, 22735). The o(1) of (1111) is used only under an absolutely convergent integral. |
| Uniformity in the state | None is claimed and none is needed: constants depend on psi, and the sign is wanted for each fixed psi. |
| Vacuum subtraction | Consistent. It costs nothing in (1258) by the spectrum condition, cancels for j > 0, and equals the removal of P_Omega in (1284). |
| Logarithm of the trace | Handled correctly. The trace label has weight 0 under rotation of the longitudinal plane, and the averaged calibration (921) is exactly covariant, so the weight-2 projection removes it at every radius. No rate is needed against the logarithm. T_nn itself contains no trace part. |

**One printed statement is false as it stands:** the second statement of (1259), line 22186. T corrects it itself. See (b.2).

---

## (b) First step that does not follow

### (b.1) None found

### (b.2) Corrections and additions

1. **(1259), second statement (22186).** It has a factor Q^2 too many. The correct limit is (1295): the frame average of I itself, not Q^2 I, tends to c_h int g^2 a. T notes this at 22182 and 22812-22822. Nothing uses the wrong form. The first statement, liminf Q^2 I >= 0, is proved (22240-22260) and is stronger than needed.
2. **Hypothesis list.** (1256)/(1257) do NOT follow from (813), (814) and (1254) alone. They need the price of a *difference* (product of insertions minus one field) for an unlimited column of copies, at a cell size of positive height b < 1. This is a statement of the release: `cost_funding`/`ShortPrice`, `YM/OPE/Log/Fees.lean` 53-71, together with the chessboard inequality (`YM/Cells/Certificate.lean` 14-24, `YM/Cells/Chess.lean` 80-131) and `YM/OPE/Log/PricePlot.lean` 27-46. I read these statements. For each cutoff and volume there is one label z with a bounded quota (its limit along a finer filter is taken in `PricePlot.lean`), the same z is used in every cell, and the bound is on |E prod over ALL cells|^(1/#cells). So uniformity in the number of copies is included. The exponent (d+1/16)(1-b) is exactly that of (1257). This input should be added to the list of hypotheses of (1249).

### (b.3) Inputs actually used

| Input | T line | Used for |
|---|---|---|
| (772) translation Ward identity, (840) spectral form of the stress two-point function | 14395, 15530 | (1243), (1247), (1267), (1269), (1347) |
| (858) polynomial energy bounds, (936), (941)-(943) boosts, (1158)-(1160) locality and band estimates | 15802, 17151, 17232, 20511 | throughout |
| (1254) with the exact cap (d = 4 for the stress) | 22048 | (1255), (1269), (1282), (1290), (1308) |
| (813), (814): Maxwell limit | 15095, 15107 | first line of (1269), counterexample discussion after (1248) |
| (909), (911), (913), (917)-(921), (1111): several-field expansion in moving coordinates | 16629-16887, 19745 | (1256), (1282), (1294), (1295) |
| no invariant field of cap 1, 2, 3 (simple gauge group, CXXXIV.2) | used at 22485 | (1275), (1277), (1282), (1294) |
| release price at positive height | (b.2) item 2 | (1256), (1257) |
| (975), only for S >= Lambda | 17725 | third line of (1309) |
| (837), (842), only for the implication after (1336) | 15480, 15576 | the gap test |

### (b.4) Where the short-distance input enters

(1248) shows that locality, conservation and energy bounds are not enough. The extra information enters at five places, and all are needed:

1. Growth t^(-4-eps) of the shear in (1254)/(1255). For T + c Box T the exponent is 6. Then r^(-3) in (1269) becomes r^(-5), (1290) becomes Q^2 Z^(4-n) (D1 D2)^(-3/2), and at n = 2 the upper end is no longer controlled.
2. The vacuum norm r^(-3) without loss in (1269), first line, from (813).
3. No fields of cap 1-3. With an invariant scalar of cap 2, (1275) becomes rho^(-6), the tip integrals (1277) diverge, and (1282) with i = 2 costs Q^2 d^0, that is, no saving at all.
4. The explicit treatment of the retained blocks i >= 4 in (1281), (1282), (1294).
5. **Decisive for the sign:** (909) and (1111) identify the only weight-2, transversally invariant block of cap 4 as T_nn itself and give its coefficient -z^2/(2 pi^2 rho^6), (1297). For T + c Box T the detector still returns int g^2 a of T, not of T + c Box T. For a free scalar or Dirac limit the constant c_h is 0.

---

## (c) Table of displays

Inputs as in (b.3). "Given (1249)" means that the display is a consequence of the sign.

### CLXXXI-CLXXXII: ray integrals and what the sign would give

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1241 | 21829 | holds | (1242) at cost eta^(-p) for time gaps eta; ties removed by extrapolation from l displaced copies with error eta^l, p independent of l. |
| 1242 | 21843 | holds | i d/dt of the vacuum commutator gives a sum of two positive measures with bounded spatial density; mass of a dyadic energy shell <= C u^2. Sharp for a massless free field. |
| 1243 | 21870 | holds | (1246) + (1247) + flux bound R^(-7/20)+R^(-1/2). |
| 1244 | 21881 | holds | Exponent (r-d) kappa + d E; `\|b_0.k\| <= C(kappa+dE/r)`; measure dE dkappa; squared norm r^(-1-2j) d^(-5+2j). |
| 1245 | 21920 | holds | Harmonic barrier; value at (8,0) is 8/256+8*248/512^2 = 0.039 < 1/10. |
| 1246 | 21932 | holds | Powers recomputed, tail R^(-1/4). |
| 1247 | 21947 | holds | (772) with a step window; radial term R^3 R^(-3-alpha) -> 0. |
| 1248 | 21978 | holds | Box = d_s d_v - Lap_y; same charge. Valid counterexample to the weaker deduction. Seen numerically in free Maxwell (test F). |
| 1249 | 21991 | **holds, conditional** | (1263)+(1291)+(1295) give the sign on W, CLXXXVI.3 carries it to V. |
| 1250 | 21999 | holds given (1249) | Schwarz twice and (1243). |
| 1251 | 22004 | holds given (1249) | Average over directions of K is H, with (1252). |
| 1252 | 22014 | holds | Symbol recomputed; at a = 1 equals (1164). Algebra tested (test H). |
| 1253 | 22024 | holds given (1249) | u^(-2) from g, u^(-1) from the delta function, inversion (1228); (1191) is the only kernel. Free one-photon states reach the order w u^3, so the power cannot be improved in general. |

### CLXXXIII-CLXXXIV: engineering power and expansion between buffers

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1254 | 22048 | hypothesis | The derivation in T uses `YM/Cells/Packing.lean` 68-79, whose statement is this price. |
| 1255 | 22076 | holds | (858) with t = 1/(1+u). |
| 1256 | 22088 | holds given (b.2) item 2 | Column of differences, change of calibration (918)-(921), blocks m < j <= d by (1254). For ties: gluing by primitives and Morera, then interpolation in the relative time. |
| 1257 | 22098 | holds given (b.2) item 2 | Exponent equals that of `cost_funding` after restoring the product of a_j^(d_i). Cardinal coefficients <= 2 and contour error (C T^(-2))^(2T) e^(CT) recomputed. |

### CLXXXV: the detector

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1258 | 22170 | definition | Well defined by (1159); the measure becomes H_j(xi/Q^2) dxi dz/z^(n+1), n = 2+2j. |
| 1259 | 22186 | **holds with a correction** | First statement holds. Second is false as printed (extra Q^2); correct form is (1295). |
| 1260 | 22196 | holds | Counting estimate along the decreasing generator, then Sobolev on the vector rotated back, so no factor `\|r\|` is lost. |
| 1261 | 22223 | holds | Both arms lower K near the diagonal, two integrations by parts in u off it. The reversed order needs exterior energy ~ D. |
| 1262 | 22230 | holds | Fourier inversion; phases checked. |
| 1263 | 22251 | holds | Factorised weight gives a square. Taylor error D^(a*-2-3(2J+2)/4) with a* independent of J, so J can be chosen. |

### CLXXXVI: two real preparations

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1264 | 22281 | holds | Contour shift in the open strip, both edges continuous. Three expressions agree to 1e-14 on a one-particle amplitude (test H). |
| 1265 | 22298 | holds | Density of E dmu bounded; phase space of {K <= a, E <= R} <= 2 pi a R (test D). |
| 1266 | 22305 | holds | Same for any label, once locality with the stress smears is argued as in the text. |
| 1267 | 22312 | holds | Weight K^4 gives a^5 before the root (test D). |
| 1268 | 22322 | holds | S S^(-1/2) S^(-1/2) = 1 and S S^(-5/2) = S^(-3/2). |
| CLXXXVI.3 | 22328-22346 | holds | Strip argument for shells, removal of smears by moment matching, two-constants estimate on half disks, propagation of positivity through Taylor series of the kernel. |

### CLXXXVII: one boosted measurement

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1269 | 22364 | holds | First line: mass measure O(R^2) and transverse decay give R^6. Second line: neighbours save M^((-1+delta+4 eta)/2+2 eta), separated points save M^(-4 eta). |
| 1270 | 22418 | holds | Commute both arms, split at L = M^delta. |
| 1271 | 22427 | holds | Harmonic measure of [-4R,-2R] from height v is >= c v/R; Hahn-Banach with an error ball. |
| 1272 | 22437 | holds in the stated ranges | The coefficient sum is M^(o(1)) if B > a+l. The geometry conditions of 22443 are part of the statement. |
| 1273 | 22453 | holds | Trimmed preparations on both arms. |
| 1274 | 22460 | holds | Telescoping over widths loses only (d/d_j)^(1/2). |

### CLXXXVIII-CLXXXIX: tip functional and endpoint kernels

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1275 | 22481 | holds | (1256) at m = 3; needs no fields of cap 1-3. |
| 1276 | 22493 | definition | |
| 1277 | 22500 | holds (well defined) | Independent of R; finite jets fixed by an analytic test, high-order remainder by dyadic testing; odd tests give -i/2 times ordinary testing; boost covariance 22512-22525 checked. |
| 1278 | 22542 | holds | Bookkeeping of the cuts is exact. |
| 1279 | 22549 | holds | Scaling exact; smoothness and decay from the quarter circle, for even n. |
| 1280 | 22559 | holds | Agrees with direct integration to 2e-10 for n = 2, 4, 6 on s, v >= 0 (test A). |

### CXC: upper end

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1281 | 22584 | holds | Sum of (1282); horizontal pieces and far transverse pairs negligible to every order. |
| 1282 | 22620 | holds | Exponents recomputed exactly: Q^2 d^2 (d Z^eta)^(i-4) Z^eps. A buffer exponent b < 1 exists because nu + eta < lambda. |
| 1283 | 22630 | holds | Phase space of {K <= a, L <= b} is <= pi a b, with equality for mass 0 (test D). |
| 1284 | 22644 | holds | (1285) + (1286). |
| 1285 | 22653 | holds | Multiplier S(1+SK)^(-l) and graph norms of the moved preparation. |
| 1286 | 22670 | holds | Equals Z^(3/2) h^(-3/2) (exact arithmetic, test G). |
| 1287 | 22680 | holds | (1281), tails (1284), then (1273), (1272) and norms on h <= Q^(-a), up to Q^a, above. |
| 1288 | 22685 | holds | Same without the mixed region. |
| 1289 | 22693 | holds | From (1279) and the exponential compensation. |
| 1290 | 22711 | holds | Exponents exact; marginal at n = 2. |
| 1291 | 22729 | holds | Interior cut Z = S^theta; the choices theta, P_1, c', A, then l after B, are not circular. |

### CXCI: lower end

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1292 | 22770 | holds | Difference to the smooth end has transfers ~ Q, excluded by exterior energies <= Q^nu. |
| 1293 | 22790 | holds | Symmetrisation allowed for even n. Matches a Bessel form to 8 decimals (test A). |
| 1294 | 22805 | holds | All j > 0 and i > 4 give o(1). |
| 1295 | 22822 | holds | Confirmed by tests A and B and by hand. |
| 1296 | 22842 | holds | Quartic term cancels. |
| 1297 | 22854 | holds | -(2/(pi^2 rho^6)) (-z^2/4) on the sum of (F_iv)^2, which is -J(v,v). |
| 1298 | 22864 | holds | Two evaluations of the integral agree; value (pi/8) int h^2 dq/q. |

### CXCII: operators on one null plane

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1299 | 22916 | holds | Identification by analytic continuation in positions and boosts, uniqueness on a connected set. |
| 1300 | 22931 | holds | Middle operator commutes with the K group; extension to Borel g by total variation. |
| 1301 | 22942 | holds | Shell prices M^(1/2) S^(-3/2) and S^(-1), sum R^(-1/2) for M = R^2. |
| 1302 | 22954 | holds | Spin factor b_*^(-2), price Z^(1/2) S^(-3/2). |
| 1303 | 22971 | holds | Taylor expansion of the input translation, then the shells. |
| 1304 | 22992 | holds | `4\|ds dv\| <= C R^(-1/2)` for supports a positive distance apart; products tested with one factor on each vector; then inner regularity. |

### CXCIII-CXCVI: the sum rule

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1305 | 23012 | holds | Proved through (1306)-(1334). Exact on free two-particle states (test C). |
| 1306 | 23023 | holds | Area T^2 times S^(-2) with S = T^(2-eps). |
| 1307 | 23037 | definition | |
| 1308 | 23055 | holds | (1269)/(1270) and (1274) for every component. |
| 1309 | 23065 | holds | Neighbour count by locality and annular L transfer; S >= Lambda uses (975), r >= 1. |
| 1310 | 23093 | definition | |
| 1311 | 23105 | holds | Shell price S^(-1/2); edge terms S_0^(-1/2), Lambda^(1/2)/S_0. |
| 1312 | 23110 | holds | From (1311). |
| 1313 | 23119 | holds | Conservation twice (test H, 2e-15). |
| 1314 | 23139 | holds | Kernel negligible beyond distance Lambda^(-1/8); Fourier cost min(1, `\|q\|` Lambda^(-1/8)). |
| 1315 | 23161 | holds | Errors Z^(-0.435), Z^(-0.525), Z^(-0.475) at alpha = 0.99, eta = 1/20. |
| 1316 | 23166 | holds | (1312) summed over dyadic bands. |
| 1317 | 23181 | definition | |
| 1318 | 23190 | holds | Signs recomputed; one factor on each vector. |
| 1319 | 23207 | holds | Prices q_0/m and Lambda^(1/2) m^(-3/2) recomputed. |
| 1320 | 23226 | holds | rho^4 = (S/Z)^2 beats every band; fixed S by the connected comparison. |
| 1321 | 23246 | holds | All four entries recomputed, also for Lambda <= S. |
| 1322 | 23257 | holds | From (1326) and the span of three matrices. |
| 1323 | 23268 | holds | (1311) with multiplier m h-hat(Lambda xi/Z). |
| 1324 | 23276 | definition | |
| 1325 | 23280 | holds | 48 = 2 * 24: all four derivatives must hit the fourth power. |
| 1326 | 23290 | holds | (1320) and positivity (Fatou). |
| 1327 | 23301 | holds | Low bands by (1306), (1311); high bands by the fourth-order test at fixed T. |
| 1328 | 23324 | holds | Limit by (1322); charge term 2i(-i) = 2. |
| 1329 | 23336 | holds | Conservation in null coordinates. |
| 1330 | 23342 | holds | Deformation of the surface; boundary terms miss the commutator support. |
| 1331 | 23356 | holds | Norms Z/R, (Z/R)^(3/2), Z/R; bounded and weakly null on L <= R, R^(-1/2) gain above. |
| 1332 | 23376 | holds | Order-four vanishing and symmetry leave the quadratic term; positivity by t -> infinity. Checked (test C). |
| 1333 | 23399 | holds | Virial argument; trace finite first, then total. |
| 1334 | 23424 | holds | (1332), (1333); ratios <= 0.40 in test C. |

### CXCVII-CXCVIII.2: consequences

| Display | Line | Verdict | Reason |
|---|---|---|---|
| 1335 | 23459 | holds | Recomputed from (1305) with KL = M^2 + P_perp^2. Exact in test C. |
| 1336 | 23468 | hypothesis of an implication | The implication holds. T correctly says that (1336) itself is not proved. |
| 1337 | 23483 | holds | Second derivative <= 4k`\|grad f\|`^2 for the regularised L; constant sqrt(8kl). |
| 1338 | 23508 | holds | Same quadratic bound. |
| 1339 | 23525 | holds | Costs w delta^3 u^2 times u delta^(-2), u delta^(-3), u delta^(-2). |
| 1340 | 23533 | definition | |
| 1341 | 23539 | holds | (1337) with K_e, L_e <= 2w; factor omega + e.p = 2 omega. |
| 1342 | 23551 | holds | 2000 random conserved tensors, 3e-16 (test H). |
| 1343 | 23576 | holds | (1330) with second index n, (1344), and the norm error in (1315). |
| 1344 | 23584 | holds | (1308) at S = 1 on unit boxes. |
| 1345 | 23604 | definition | 2/3 is the correct spin-two weight for a null contraction. |
| 1346 | 23609 | hypothesis of an implication | |
| 1347 | 23616 | holds | Shell measure dK d^2p/(2K), both contractions K^2. |

Totals: 107 displays. One needs a correction, (1259). None fails to follow, none was left undecided.

---

## (d) Tests

Free fields only: no nontrivial interacting example is available to compute with. All runs used the standard library or clang, one process at a time.

| Test | Files | What was computed | Result |
|---|---|---|---|
| A | `refI_A_kernels.py/.out` | (1278) by direct integration against the arc formula (1280); (1293) against a Bessel form; four-dimensional pairing of W_0 with (1297) | Agreement to 1.9e-10 for n = 2, 4, 6. Fails for odd n and for v < 0, as the proof says it must. Pairing/c_h = 1.0513, 1.0040, 0.99983, 1.00002, 1.0000001 at cut 5, 10, 20, 40, 80. |
| B | `refI_B_detector.c/.out` | The detector (1258)/(1263), frame-averaged, exact kinematics at finite Q, one-particle packets | Maxwell: I/(c_h int g^2 a) = 0.921, 0.984, 0.9963, 0.9991, 0.99977, 0.99994, 0.99998 for Q = 4 ... 256. Massive scalar, minimal and xi = 1/6: I falls like Q^(-4). Massive Dirac: like Q^(-2). The lower cut is included; the upper cut at M never acts on these packets, because there z ~ Q^2. |
| C | `refI_C_framework.py/.out` | Free two-particle light-front states, four random cases | (1305), (1332), (1335): ratio 1.000000000. Bounds respected: (1337) ratio <= 0.066, (1334) <= 0.40, (1338) <= 0.84. |
| D | same | Phase space in (1265), (1267), (1283) | (1283) is an equality for mass 0, smaller for mass > 0; (1265) ratio tends to 2 pi a R; (1267) weight ~ 0.63 R a^5. |
| E | same | Vacuum + two-particle superpositions, free scalar, xi = 0, 1/6, -1 | The local null density is strongly negative (minimum -0.83 and -2.4 for xi = 0, -5.2 and -31.9 for xi = -1, in the two superpositions). The null integral converges to the same positive number for all xi (0.0772723 and 4.691142). The vacuum cross term and the improvement both drop out. |
| F | `refI_F_boxT.py/.out` | T + c Box T in free Maxwell | a^(c) is negative somewhere for c = +-0.3, +-1, total unchanged. The detector built with T^(c) stays positive and follows int g^2 a of T with the factor (1+cQ^2 q)^2 (ratio 1.006 and 0.998 at Q = 24), while int g^2 a^(c) = -0.440 and -0.0613. |
| G | `refI_C_framework.out` | Exponents of (1282), (1286), (1290), (1302), (1311), (1321), (1331), (1339) in exact fractions | All equal T's. |
| H | `refI_H_tensor.py/.out` | (1342), (1191), (1313) on 2000 random conserved tensors; the three expressions of (1264) | Errors 3e-16, 2e-15, 2e-15, 8e-15. |

By hand:
- One-photon matrix element of T_12 at equal K: `(zK/2) \|eps'_1 eps_2 + eps'_2 eps_1\|`. Inserted in (1263) it gives exactly (pi/8) int h^2 dq/q times int g^2 a. Three-photon intermediate states and the reversed order are excluded by the spectrum.
- One-photon states against (1253), (1306), (1308), (1311), (1312), (1319), (1337), (1339): no violation; (1253) is reached in order of magnitude.
- (1272) at fixed D and M -> infinity is the regime of small transverse size: the connected part in free Maxwell is about D^3/M relative to r^(-6). There is no conflict with nontrivial high-energy scattering, because for D ~ M only individual norms are used.

**Do the excluding hypotheses really matter?** Yes.
- T + c Box T satisfies locality, conservation, the charge law and some polynomial energy bound, and its ray density has no sign. The proof cannot be run for it: (1254) needs d = 6, so (1290) fails at n = 2, and (909)/(1111) fail. Test F shows that the detector then reports the ray integral of T, not of T + c Box T.
- A scalar with improvement term: the improvement is a second derivative along the ray and disappears from the null integral, so it is no counterexample to the sign. But the proof cannot be run either: fields of cap 1 and 2 exist, (1275) and (1282) lose their margin, and c_h = 0 (test B).

**Literature (plausibility only)**
- [Hartman, Kundu, Tajdini 2016](https://arxiv.org/abs/1610.05308) derive the condition from causality and the light-cone expansion with a Euclidean contour sum rule. Their introduction assumes no higher-spin symmetry at the ultraviolet fixed point and says that the argument does not immediately apply to free or asymptotically free theories. So the Yang-Mills case is not covered there as stated. T avoids the tower of higher-spin currents by the second moment (n = 2) and the weight-2 projection. This is consistent with their discussion of what goes wrong.
- [Faulkner, Leigh, Parrikar, Wang 2016](https://arxiv.org/abs/1605.08072) use monotonicity of relative entropy and shape variations of modular Hamiltonians. Different route, same conclusion.
- [Komargodski, Kulaxizi, Parnachev, Zhiboedov 2016](https://arxiv.org/abs/1601.05453) use the same kind of detector (stress probe, deep-inelastic moments). At spin 2 they need an assumed bound at small x. Its counterpart in T is the upper-end estimate (1287)-(1291), which T derives from its inputs. I regard this as the main new content of the argument.
- [Kologlu, Kravchuk, Simmons-Duffin, Zhiboedov 2019](https://arxiv.org/abs/1904.05905): commutation on one null plane needs care at the ends of the rays. T treats the ends with length R, thickness R^(-2) and the norm tail (1301). Consistent.
- [Hofman 2009](https://arxiv.org/abs/0907.1625) and [Bostelmann 2005](https://arxiv.org/abs/math-ph/0502004) were consulted for the light-ray positivity heuristic and for expansions controlled by energy norms. No conflict.

---

## (e) What I could not check

1. The release was read, not compiled. A text search finds no axiom declaration and one `sorry`, in `Challenge.lean`. The hypotheses of `cost_funding` (`LogPackage`, `Makes`, simple group) are asserted to be satisfiable in `YM/OPE/Log/Entrance.lean` 19-21; I did not follow that proof.
2. The upstream hand proofs of (813), (909), (911)-(921), (936), (941)-(943), (1111), (1158)-(1160). I read the statements and arguments and saw no obvious error, but took them as inputs. An error there would undo (1249). The lemma (971)-(975), used only in (1309) and what follows from it, I did recompute (17647-17725); it holds.
3. T's small Lean arithmetic files. They cover exponents only, which I recomputed separately.
4. The numerical tests do not exercise the upper end (1281)-(1290), the factorisation (1272) or the expansion (1256). In free fields the upper end is empty for smooth g, and no computable interacting example exists. These steps rest on the hand proof, which I followed line by line, and on the exact exponent check (test G).
5. Literature: I read web versions of the relevant sections, not whole papers. For Bostelmann I did not confirm the norms used.

---

## (f) Weakest steps, in the order in which I would have them read again

1. **(1256)/(1257), 22081-22128.** The only place where a release statement is used at a new parameter (positive height, column of differences). Points to re-check: the same label q in all copies along one cutoff sequence; the reduction to a price per copy before expansion; the interpolation at time ties.
2. **(1271)-(1274), 22422-22466.** One approximant shared by both probes, with an exponentially large coefficient sum beaten only because M = exp(Q^B); different widths of the two probes; crossing the origin.
3. **(1277)-(1286), 22489-22673.** The tip functional, its use in two frames, and the double projection with fixed mean v.
4. **CLXXXVI.3, 22328-22346.** From W to V: estimate at the strip edges, removal of the smears, propagation of positivity.
5. **(1320), (1328)-(1331), 23222-23366, and (1301)/(1315).** Edge terms and the order S fixed, Z -> infinity, then the sum over S.

If (1249) should turn out false, I expect the fault to lie in item 1 or 2 or in an upstream input of (e) item 2, not in the detector algebra or the normalisation, which are independently confirmed.
