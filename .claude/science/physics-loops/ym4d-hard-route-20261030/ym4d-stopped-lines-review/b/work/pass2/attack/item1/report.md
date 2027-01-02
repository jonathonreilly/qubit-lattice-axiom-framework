# Item 1: the flux inequality (FU-B) for SU(2) — attacker's working report

(working file; written as I go. Paths relative to `(SSD)/Mac Storage/Work/Codex/ym4d/review-b/`)

**Verdict: NOT A ROUTE TO THE GAP.** (FU-B) is open and looks true on the cube. A success would leave both inputs of the claimed use
unproved (small slab deficit at one physical size, neutral half), and the gap does not need it (F7, F8). Runs are finished.

## 0. What I read
- `record/library/cmteh-fluxbridge-opus.md` whole (279 lines), `cmtei-su2fluxorder-astra62.md` whole (196), `cmtei-periodicflux-astra62.md` whole (268), `cmtej-flux-average.md` whole (252).
- `record/FINISH.md` rows 2257 (L2343), 2264 (L2350, by grep), 2299 (L2385), 2306 (L2392), 2214 (L2300), 2235 (L2321), 2239 (L2325), 2241 (L2327), 2247 (L2333), 2252 (L2338), 2253 (L2339), 2254 (L2340), 2262 (L2348), 2263 (L2349), 2269 (L2355), 2275 (L2361), 2278 (L2364), 2279 (L2365), 2280 (L2366), 2289 (L2375), 2298 (L2384), 2301 (L2387), 2310 (L2396), 2315 (L2401), 2321 (L2407), 2336 (L2424-2425).
- `record/library/cmtew-crux-fable-5-2.md` L186-240 and its check L40-50, `gap-solve16-astra62.md` L20-75, `cmtej-checkneutralprop-astra62.md` L127-140, L225-240, `cmtej-neutralprop.md` L86-96, L205-224.
- FINISH.md rows 1175 (L1266), 1176 (L1267), 1179 (L1270), 1183 (L1274), 2281 (L2367), 2297 (L2383), 2431 (L2539), 2434 (L2542).
- `record/library/cmte-pressure-opus.md` L110-250, `cmteg-exit-opus.md` L180-290, `cmtej-checkledgers.md` L20-75, `cmteh-litneutral-luna.md` L30-88, `cmtei-oneneutralphase-opus.md` L1-40.

## 1. Restatement
R_t = Z^{e_1}/Z^0 = 1 - 2 Prob(electric flux e_1 odd) on the periodic (Z/P)^4.
R_s(d) = F_d(-1)/F_d(1) = 1 - 2 p_half on the slab of height d with both walls pinned to the flat field 1.
(FU-B): R_t >= R_s(P/m) for some m | P with m <= k (k fixed), i.e. odd-flux fraction on the torus <= odd-flux
fraction between flat walls: D_t <= D_s. Exact, by row 2257 Identity 3: Z^{e_1}/Z^0 = E_mu[rho(w)].

## 2. Findings so far

F1 (sheet, quantifier). The source has "(m <= k)" (`cmteh-fluxbridge-opus.md` L195-196) and "(some fixed m)" (L277). The sheet drops
it. Without the bound on m one may take slabs one lattice layer thick; their ratio goes to 0 along the cutoffs, so the
statement loses its content (the torus ratio is expected to keep a positive limit at a fixed physical size).

F2 (sheet, constant). At ONE fixed physical size "a constant that does not depend on P" says only D_t <= 1 <= C D_s,
C = 1/inf_K D_s. It has content only if C is explicit, C*D_s <= 8/4097 at that size, or if C is uniform in the physical size.

F3 (sheet, "reduced to the sign of one integral"). Equation (11) is d/dK log(R_K) integrated from 0 to infinity; the source
says "= log(R_t/R_s)" (`cmtei-su2fluxorder-astra62.md` L186-190). Its sign IS the claim. It is a restatement, not a reduction.

F4 (sheet, "the last note names what is missing"). It names it at beta = 1 (`cmtej-flux-average.md` L252: "at β=1"),
not at a fixed physical size with beta -> infinity.

F5 (on file: prices at most the charged part). `cmte-pressure-opus.md` L172-174: "I found no inequality between the pinned-wall
response and the torus twist ratio. Even with one, a wall exit prices at most C; the spectator test below shows it cannot
price N." and the table L190 "flux/wall/stiffness data => small X | (G) changes X, not rho, H, p_lm | **fails**".
The spectator (G) is defined at L178-183: it "leaves every flux ratio rho, every wall ratio and every p_lm unchanged".

F6 (on file: neutral half alone gives a gapped phase). FINISH row 2280 (L2366): "No charged estimate enters this conclusion."

F7 (the line is closed on file, and why). The four probes of this step are rows 2257, 2264, 2277, 2292
(`FINISH.md` L2343, L2350, L2363, L2378). The committee closed it as a separate line:
- `ym4d-exercise-1208/committee-snapshot/J-opus/report.md` L24: "The slab-to-torus flux bridge reaches its rule-13 (c) limit and is parked."
  L233: "K4. Parked pending D1. Reopen only if 2279 or neutral-propagation fails."
- `K-opus/report.md` L196: "K4. Closed as a separate line; for Wilson it is implied by any proof of N (2281 §8, pending check)".
- `L-opus/report.md` L249: "Implied by any N proof under (13) (2297) | Close as a separate line (Phase K rule fired)". Same in `M-opus/report.md` L279.
The reopening condition did not occur: row 2279 was checked by 2280 (L2366, holds with correction) and row 2281 by 2297
(L2383, holds with correction). The sheet does not mention the closing or the rule.

F8 (why the closing is right). N(r) = the neutral one-cube bound (excited centre-neutral thermal weight <= 1/2 at a short
period on one physical cube).
 (a) N(r) alone gives the gap clause, in both flux alternatives: row 1179 (L1270) "the one-cube physical neutral bound
     (N-phys) alone gives a cutoff-uniform gap ... and, with the continuum datum ..., the Jaffe-Witten gap clause, in both
     flux alternatives"; check row 1183 (L1274): "Main chain HOLDS AFTER CORRECTION: one open lattice estimate, (N-phys),
     suffices in either flux alternative for the gap clause". Row 2280: "No charged estimate enters this conclusion."
 (b) N(r) also gives the electric half at the same cube unless Wilson sits in the magnetic branch:
     `cmtej-checkneutralprop-astra62.md` L133 "N(r) plus (13) yields the ordinary full-pressure entrance at side r".
 So FU-B + stiffness removes nothing that remains after the neutral half is proved. It cannot lower the neutral half (F5).

F9 (the other input is not there). FU-B only moves the electric half to: D_s (or H) small at one physical size, on the four
 shapes, at all fine cutoffs. If FU-B is true this input is STRONGER than the conclusion (D_t <= D_s). The line that was to
 supply it ended: row 2269 (L2355) "No lemma at a named order-one coupling was proved, so under rule 13 (c) the line ends.";
 row 2278 (L2364) "FAILED at the declared test beta=1"; at the calibrated couplings the decrement (14) of row 2298 (L2384)
 is "the first unproved step". Row 2336 (L2425) calls the whole entrance "an order-one-coupling confinement-and-gap estimate
 that no tool on file reaches".

F10 (shapes). The electric half needs the twist deficits on the four spatial shapes (2D)^j D^(3-j), j=0..3, at time D
 (`cmtei-periodicflux-astra62.md` L232-250; `cmteq-low-energy-complement.md` L84, L121: <= 8/4097 on all four). A later note needs
 ONE torus, D x (2D)^3: `cmtew-crux-fable-5-2.md` L190 "If theta^neu(D) <= 1/500 and 1 - z_1 <= 1/1000, then ... Phi_2(2D) <= 1/100"
 (check `cmtew-crux-fable-5-2-check.md` L44: HOLDS). The sheet states only the cube P^4, which is one of the four boxes and is not that
 torus. L214 there: "(N_D) the neutral excited trace with all multiplicities, and (T_D) one twist ratio. Both are open."
F10b (the proved large-beta range is not at a fixed physical size). `cmtei-periodicflux-astra62.md` L35-39, (4): beta > (12/5) P^4 log(648 pi^3 P^6).
 There P < beta^(1/4) lattice units, while a fixed physical size needs P growing exponentially in beta. And there the slab
 deficit is near 1 (L250: "the flat deficit itself is large"), so nothing is gained.

F11 (a use nobody wrote down; mine). For cubic tori at ONE fixed bare coupling and P -> infinity, unit-constant FU-B (any m,
 also m depending on P) together with the PROVED bound (10) of row 2264 (`cmtei-su2fluxorder-astra62.md` L176-181, with b=P, A=P^2)
 gives  -log Z^{e_1}/Z^0 <= -log R_s <= pi^2 beta P/2 = o(P^2/log P).  That is condition (6) of row 1175
 (`gap-solve16-astra62.md` L58-64; checked by row 1176, L1267). So FU-B for all P at fixed fine beta would exclude the magnetic
 branch with NO stiffness input, and N(r) would then give the whole seed. This is the only place where FU-B
 has real value. But (i) it needs P -> infinity at fixed beta, not the sheet's fixed physical size; (ii) a constant factor in the
 deficits destroys it (C*D_s >= 1 is empty when D_s -> 1); (iii) row 1179 says of the branch choice that it is "not on the path
 of the gap clause". It also shows the price: unit FU-B at fixed beta on large tori forces the twist cost to be at most linear in P,
 i.e. it excludes a Z_2-deconfined (area-law) torus. No soft convexity or positivity argument is likely to do that.

F12 (numerical GUIDE, own code `flux.c`, runs `batchP4.sh` -> `p4.out`; cross-check on 2^4 by direct reweighting `direct.c`).
 Thermodynamic integration in the sheet coupling from +1 to -1, 20 Gauss nodes, 40000-80000 sweeps a node. Torus 4^4 against the
 slab of cross-section 4^3 with flat walls, heights 4 (m=1) and 2 (m=2):

 | beta | R_t (4^4)   | R_s, d=4    | R_s, d=2     | D_t        | D_s, d=4  | D_s, d=2 |
 |------|-------------|-------------|--------------|------------|-----------|----------|
 | 1.6  | 1.009(8)    | 0.994(9)    | 0.2596(18)   | -0.009(8)  | 0.006(9)  | 0.740(2) |
 | 1.8  | 0.995(9)    | 0.982(11)   | 0.01966(17)  | 0.005(9)   | 0.018(11) | 0.980    |
 | 2.0  | 0.993(11)   | 0.583(9)    | 0.00183(2)   | 0.007(11)  | 0.417(9)  | 0.998    |
 | 2.2  | 0.731(10)   | 0.141(3)    | 2.2e-4       | 0.269(10)  | 0.859(3)  | 1.000    |
 | 2.3  | 0.416(7)    | 0.0716(14)  | 7.8e-5       | 0.584(7)   | 0.928(1)  | 1.000    |
 | 2.4  | 0.260(4)    | 0.0421(10)  | 2.9e-5       | 0.740(4)   | 0.958(1)  | 1.000    |

 Reading: (FU-B) holds with m=1 and with m=2 at every point, with large room from beta = 2.0 on (at 1.6 and 1.8 the m=1 difference is
 inside the errors). So I have no counterexample and I believe the inequality on cubes. The same table shows the price: the
 slab deficit is far larger than the torus deficit at the same box (0.42 against 0.007(11) at beta 2.0; 0.98 against 0.005(9) with m=2 at 1.8).
 "Small stiffness between flat walls" at one size is a much stronger demand than a small electric half at that size.

F13 (numerical GUIDE: the unit inequality is FALSE for SU(2) on short tori). `thermal.sh` -> `thermal.out`. Torus n^3 x 2 (time side 2),
 slab of height 2 cut across time (m=1), cross-section n^3:

 | beta | n | -log R_t | -log R_s (d=2) |  order          |
 |------|---|----------|----------------|-----------------|
 | 1.8  | 4 | 0.295(8) | 3.929(9)       | R_t > R_s       |
 | 2.0  | 4 | 2.108(10)| 6.302(10)      | R_t > R_s       |
 | 2.2  | 4 | 5.779(14)| 8.417(11)      | R_t > R_s       |
 | 2.2  | 6 | 13.93(4) | 12.80(3)       | R_t < R_s FAILS |
 | 2.4  | 4 | 8.666(16)| 10.456(13)     | R_t > R_s       |
 | 2.4  | 6 | 21.46(4) | 15.96(4)       | R_t < R_s FAILS |
 | 2.4  | 8 | 39.01(9) | 21.79(8)       | R_t < R_s FAILS |

 The torus cost grows like n^2 (domain wall of the short Polyakov loop), the slab cost like n (as (10) of row 2264 says). This is the case
 row 2264 has as ARGUED (T3, `cmtei-su2fluxorder-astra62.md` L174-181: "Under the stated area-law input at fixed beta, R_t<R_s eventually in
 this orientation"). Test of the wall sampling at s=-1: `trans.c` -> `trans.out`, translation invariance holds.
 Consequence. For U(1) the same inequality is a theorem on every torus shape (Ginibre, row 2257 Theorem A; the proof does not
 use the shape). For SU(2) it is false on short tori. So a proof for SU(2) on the cube must use the cubic shape or the low
 temperature, and a correlation inequality that does not see the shape (Ginibre type, pinning path, FKG type) is excluded, not only
 "not found". This does not refute the sheet's statement, which is for the cube P^4.

F13b (`thermal2.out`, `thermal3.out`, `quad.out`). beta 2.4, torus n^3 x 2 against the slab of height ONE (m=2):
 n = 6, 8, 10, 12, 16: -log R_s = 46.1, 62.6, 79.1, 97.8, 129.8(4) (48 nodes for n=16; 20 nodes gave 139.0, a quadrature error),
 -log R_t = 21.5, 39.0, 61.5, 89.3, 161.4(3). So m=2 also fails, at n=16. By (10) of row 2264 every fixed m fails at large n.
 Quadrature checks with 48 nodes: slab 2x6^3 at 2.2: 12.84(3) (20 nodes 12.80(3)); slab 2x8^3 at 2.4: 21.45(8) (21.79(8));
 torus 2x6^3 at 2.4: 21.46(4) (21.46(4)). No change of order anywhere.
 Aspect 2, i.e. the fourth box (2D)^3 x D of the seed at D=2, m=1: beta 2.6: 10.31(2) against 12.46(2); 3.0: 12.03(4) against 16.34(2);
 3.5: 12.73(6) against 21.20(2). The inequality holds there at every coupling tested; the closest point is a cost ratio 0.83 at 2.4-2.6.

F14 (cube 6^4, `batchP6.sh` -> `p6.out`):

 | beta | -log R_t | -log R_s, d=6 (m=1) | -log R_s, d=3 (m=2) | D_t      | D_s, m=1 | D_s, m=2 |
 |------|----------|---------------------|---------------------|----------|----------|----------|
 | 2.3  | 0.10(4)  | 1.10(6)             | 6.75(4)             | 0.10(4)  | 0.67(2)  | 0.999    |
 | 2.43 | 0.82(5)  | 1.93(7)             | 8.11(5)             | 0.56(2)  | 0.85(1)  | 1.000    |

 (FU-B) holds for m=1 and m=2. With 6^4 at 2.43 and 4^4 at 2.3 the box has about the same physical size (both near the inverse
 deconfinement temperature): -log R_t agrees (0.82(5), 0.88(2)), but the m=1 slab cost falls from 2.64(2) to 1.93(7), so the room for
 m=1 shrinks on the finer lattice. I did not follow it to the continuum. With m=2 the room is large (8.1 against 0.8).
 The price again: at beta 2.3, P=6 the torus deficit is 0.10(4) and the slab deficit is 0.67(2) for m=1 and 0.999 for m=2. A slab deficit
 of 1/1000 needs a much larger box than an electric deficit of 1/1000.

## 3. Errors in the sheet
 E1 "for some divisor m": the source has "(m <= k)" (F1).
 E2 "a constant factor that does not depend on P": without content at one physical size unless explicit (F2). In the seed's one-torus form it
    would have to give C*D_s <= 1/1000 there.
 E3 "reduced on file to the sign of one integral": equation (11) is log(R_t/R_s) itself (F3).
 E4 "the last note names what is missing": it does so at beta = 1 (F4).
 E5 the shape: only the cube P^4 (F10).
 E6 the sheet does not say that the committee closed the line and why (F7).

## 4. What a success would give, up to the gap
 (FU-B) at one physical size => on the cube, torus deficit <= slab deficit. Still missing: (i) the same on D x (2D)^3 (or on the four boxes);
 (ii) a small slab deficit there at all fine cutoffs, an order-one-coupling estimate uniform in the cutoff, for which the record has no
 lemma; if FU-B is true (ii) is stronger than the electric half; (iii) the neutral half (N_D). With (iii) in the form N(r) the gap clause follows
 without (i), (ii) and FU-B (F8), and so does the electric half unless Wilson is in the magnetic branch.
 Honest limit of this argument: N(r) reads the time n/512. If somebody proves the neutral half only at aspect one or two, the electric
 half does not follow on file (rows 2301 L2387, 2315 L2401, 2321 L2407 did not close it) and stays a real obligation. Also then FU-B only
 exchanges it for (ii).

## 5. What I tried against the statement itself
 - exact limits: beta -> 0 (ratio 1/4 for m=1, on file), beta -> infinity at fixed P (on file, proved);
 - Monte Carlo on 4^4 and 6^4 cubes (F12, F14): no failure for m=1 and m=2;
 - short tori n^3 x 2 (F13): failure for m=1 from n=6, for m=2 at n=16;
 - box (2D)^3 x D at D=2: no failure;
 - U(1): theorem at every beta, also in the Coulomb phase without a gap (`cmteh-fluxbridge-opus.md` L118-127, L229), so the
   inequality carries no information on a gap;
 - neutral spectator: unchanged (`cmte-pressure-opus.md` L178-183);
 - literature: Sylvester, CMP 73 (1980) 105 (abstract only): Ginibre's inequality fails on some graphs for spin dimension >= 3, and
   SU(2) is the sphere of dimension 4. No published slab-to-torus comparison found; row 2264 and `cmteh-litneutral-luna.md` L63 also found none.

## 6. Not read
 `review.md` and every other file in `work/` except COMMON.md and my sheet (by rule). The large run files, `_astra-thread/`, `committee-Y/` and
 the plan folders were only searched by grep. FINISH.md only at the rows named here. Sylvester's paper beyond the abstract. I did not re-derive
 rows 1161, 1175, 1179, 2281 or their checks; I rely on their check rows.

