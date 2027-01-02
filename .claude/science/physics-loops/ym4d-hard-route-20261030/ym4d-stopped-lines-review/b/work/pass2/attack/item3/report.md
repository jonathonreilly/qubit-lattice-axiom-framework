# Item 3 — attack on inequality (9) of row 2312 (running log, added to as I go)

Paths below are relative to `(SSD)/Mac Storage/Work/Codex/ym4d/review-b/`.

## 0. Read so far
- COMMON.md, item3.md (whole)
- record/library/cmtel-wallrunning.md (whole, 258 lines)
- record/library/cmtel-checkwallrunning-opus.md (whole, 318 lines)
- record/library/cmtek-crossover-openai.md (whole, 306 lines)

## 1. The step in my words
Slab: spatial torus of side s, height s in time, SU(2) Wilson action with coefficient b, bottom spatial field = 1,
top spatial field = constant direction-1 Cartan field with TOTAL holonomy angle alpha. H_b(s) = -d^2/dalpha^2 log Z at alpha = 0.
Exact: H_b = b<c> - b^2<a^2>, tree value b (4D), Gaussian correction F(s) = -g_1 log s + O(1).
I_s(b) = dH_b(s)/db - 1. (9): for s = q = ceil(exp(sqrt(beta))), I_q(b) >= -C(1+log q)^2/b^2 for all b in [beta, q^16].
Integrating from b = q^16 (where the one-chart Gaussian comparison (2) is proved) down to beta gives
H_beta(q) <= beta + F(q) + C(1+log q)^2/beta + o(1) = beta - g_1 sqrt(beta) + O(1).

## 2. First finds in the record (line numbers checked by sed)
- FINISH.md:2403 (row 2317): "C5 and C6 hold, so (9) is the named next step, with no attack on (9) briefed until the committee answers whether there is an exit for the homogeneous Wilson wall".
- The committee answered. record/ym4d-exercise-1208/committee-snapshot/M-opus/report.md section 2.2: "No exit is on file." / "So the carry moves no critical-path item until the crux moves. After the crux moves, the carry is not needed for the gap." / "No attack on (9)."
- same folder, N-opus/report.md:157 table row: "Weak-side wall carry | ... | Decrement to beta^{1/15} checked ...; (9) open | Hold. No exit"
- same folder, codex-M/report.md: "Reopen the longer wall program when a proposed inequality distinguishes the neutral label, bounds the scalar on the moving scale, and survives one further blocking step with the stated error."
(to do: exact line numbers; later rows 2318-2589; big run files)

## 3. Later rows that touch the same quantity (found with grep, passages read)
- record/ym4d-fresh-attack-astra63/build.md (row 2453): Theorem 120 (390) line ~6224: fixed height h, all widths n <= exp(C_* beta): |H_h(n;beta)-beta-F_h(n)| -> 0. Theorem 128 (403) line ~6503: sup over 1<=h<=beta^theta, n>=3 of |H_h(n;beta)-beta-F_h(n)| <= C beta^{-c}. So the POLYNOMIAL height range is re-proved two-sided there, for every width. Line 8040: "At h=beta^theta the total logarithmic gain is still of order log beta, much smaller than the initial stiffness. A restart with control of the non-Gaussian effective law would be a separate result."
- record/ym4d-method-transfer-astra63/transfer.md (row 2456): (301) same comparison for h<=beta^gamma, log n <= beta^{1-eps}; (307). Line 5864 says expressly that this does not prove the cube goal at q: "A typical column at height q is outside the small-wall regime."
- So (9) itself: not attempted there. Check rows 2457-2589 next.
- Last pass, fixed patterns over every .md in the ym4d-* folders (both transfer notebooks, both fresh-attack notebooks, both two-slab notebooks, cube-attack, cube-test, link-cov): transfer.md:5749 "It does not cover a cube of side exp(sqrt(beta))."; :5864 names cmtel-wallrunning.md and calls (9) "a different goal". No attempt at (9) turned up.

## 4. Ideas for the kill, to be verified
(a) Size of the range: log q = sqrt(beta); physical size is log D = beta/g_1 = (3 pi^2/11) beta. Fraction g_1/sqrt(beta) -> 0. H falls from beta to beta(1 - g_1/sqrt(beta)): relative change -> 0.
(b) The descent of the FULL effective action from the bare coupling to inverse coupling >= 2^2800 at unit scale is already on file through the Sussman-Alpoge release (rows 2299, 2306, 1464/1467; gap-step1-carbon.md:62-63,320). So "first piece of a controlled descent" is behind what the record already has. To verify line by line.
(c) At b = s^16 (top end) inequality (9) is a statement about the two-loop coefficient only: I_s(b) = -F_2(s)/b^2 + ..., so (9) needs F_2(s) <= C(1+log s)^2. Falsifier: compute F_2(s) for small s, look for a power of s. RG expectation: F_2(s) = -g_2 log s + c, g_2 = 32 b_1 = 17/(3 pi^4) = 0.0582 (sign favourable to (9)).
(d) Twin: asymptotically free but infrared-conformal SU(2) (10 massless flavours) has the same fall of stiffness on [cutoff, exp(sqrt beta)] and no gap; (9) passes there because (log)^2 slack covers the wrong-sign two-loop term.
(e) (9)-type error C(1+log s)^2/beta at s = exp(c beta) is C c^2 beta, the same order as the tree value: the form of (9) cannot be pushed to the physical scale.

## 5. The extension was already proposed and declined (exact lines read)
All in record/ym4d-exercise-1208/committee-snapshot/:
- carbon2/B-carbon.md:180-196 and :341 "Route II ... Downward Coupling-Integral Extension of Checked Wall-Running": extend rows 2212, 2312, 2317, 2318 "from polynomial widths r ~ beta^{1/15} to exponential scale q_shelf = exp(kappa_1(beta - beta_shelf)) via downward multiscale coupling integration (10)". Same step, larger range.
- R-opus/report.md:232-241 (R-D2): "Stand-alone stiffness exits fail (row 2241 Theorem K, CHECKED by 2254)." "The downward multiscale integration to exponential widths would be a weak-shelf result at one bare coupling. It has no consumer on a trajectory, and it stops at the top of the band (Carbon's own wording)." "Mine: no slot."
- R-opus/report.md:198-203 (R-C5 "What not to spend effort on"): "single-chart Gaussian comparison at exponential widths; stand-alone stiffness exits".
- carbon2/B-carbon.md:125 comparator 4 = Banks-Zaks window: "same one-loop asymptotic-freedom sign (b_0 > 0)", kills "Every purely qualitative, perturbative, asymptotic, or one-loop-sign-only argument."
- M-opus/report.md:119-126 "No exit is on file." ... "No attack on (9)."; N-opus/report.md:157 "Hold. No exit"; codex-M/report.md:31 reopening condition.
- library/cmtei-scalereach-astra62.md (row 2268), section "What happens under repeated scale changes": already asked how far the one-loop stiffness law reaches; two-loop c = 17/(3 pi^4) > 0; for the RG route: "one needs the two angle derivatives of the matched one-wall partition after integrating boundary fields, cutoffs and histories. A bounded error on a bulk head or an integrated density does not evaluate that response."

## 6. Calculation: two-loop coefficient of H_b(s) (files calc/twoloop.py, calc/sunset.c, logs calc/*.log)
H_b(s) = b + F(s) + F_2(s)/b + O(1/b^2), hence I_s(b) = -F_2(s)/b^2 + O(1/b^3). At the top end b ~ s^16 of the range, (9) is exactly a bound on F_2(s).
Own code: exact derivative tensors of the quaternion plaquettes, momentum-space propagator, sunset sum over all plaquette pairs, Haar and collective-coordinate (Faddeev-Popov) terms, Richardson in alpha.
| s | F(s) mine | F(s) row 2312 | -F_2(s) = lim b^2 I_s(b) |
| 2 | -0.219943 | - | 1.139994 |
| 3 | -0.509652 | - | 0.904247 |
| 4 | -0.791457 | -0.7914546 | 0.751314 |
| 5 | -0.979910 | - | 0.679986 |
| 6 | -1.105400 | - | 0.647370 |
| 8 | -1.266729 | -1.2667272 | 0.625622 |
| 10 | -1.374603 | - | 0.621772 |
| 12 | -1.456642 | - | 0.622709 |
W_2(0)/s^4 -> about -0.91 by 1/s extrapolation, expected bulk value -6*0.15138 = -0.908.
Reading: -F_2 > 0 at every s, no power growth, minimum near s = 10, then rising; RG predicts + (17/(3 pi^4)) log s = 0.058 log s. So (9) is TRUE at leading order, with the sign on the good side (I_s > 0). Not refutable at the top end.

Note on conduct: one recursive grep with a heavy pattern ran past the tool limit; the tool itself moved it to the background with its output file under /private/tmp. I stopped it at once; ps shows nothing left. Later context searches use calc/ctx.py. Also: zsh passes here-documents through a short-lived file under /tmp (TMPPREFIX=/tmp/zsh), and I used some to create small scripts and to edit this file. The shell deletes them itself; I stopped using them once I had checked this.

## 7. The descent that the sheet wants a "first piece" of is already on file, over the whole weak range
- library/cmtek-uvanchor.md:232-234 (row 2299): along the Sussman-Alpoge family the inverse coupling stays above the floor at every blocking step j <= K, "with x_K = P_K >= y >= 2^1600"; Theorem A at :207 gives 0 <= Phi_2 <= S_0 n^4 at fixed physical side. The starting weight is the plain Wilson weight exp(-beta S) with product Haar measure (:116-123). This controls the full density, not the wall response, so it does not imply (9); it does supply the descent the sheet asks for.
- library/cmtek-checkuvanchor-astra62.md:68 (row 2306, C3 HOLDS) and :175 ("The floor x_K>=y>=2^1600 identifies a cold unit-scale theory ... The mass gap remains open in this argument.").
- library/cmtel-october-anchor.md:268-274: slope of the released flow is 11/(3 pi^2) log L per step = g_1 log L.
- library/gap-step1-carbon.md:62 and :321: K-independent window for the inverse coupling at unit scale, and the physical side still needed >= exp((3 pi^2/11) W).
So: full-density control with the same slope g_1 over ALL K steps (log of the scale ~ beta/g_1), ending at a fixed cold coupling. (9) would control one number over sqrt(beta)/log L steps, all of them inside that range.

## 8. More prior decisions (read in full at the lines named)
- record/ym4d-exercise-1208/committee-snapshot/codex-R/report.md:84: "The proposed bound C(1+log q)^2/b^2 costs up to C(1+log q)^2/beta on the interval [beta,q^16] ... This is bounded for log q=O(sqrt beta) and permits an error of order beta for log q ~ beta. At the latter scale it can consume the entire proposed gain. A useful continuation needs a signed or sharper integrated estimate and a neutral periodic consequence."  = my argument (e), already on file.
- same folder codex-S/report.md:82: "Wall stiffness alone admits the coexistence counterexample."
- library/cmtek-crossover-openai.md:242: "No inference from (14) alone to either physical seed is proposed."; :252 (T7): the neutral spectator leaves "the wall derivative in (14) ... exactly unchanged" while the defect gains 15 log 2.
- library/cmteg-exit-opus.md:87-105 Theorem K, checked in cmteh-checkmixture-astra62.md:168-172 (homogeneous-only exit stays open).
- library/cmteh-nexito-astra62.md:206: the missing all-neutral-event estimate "is equivalent, within fixed relaxation-time factors, to the neutral gap on the four physical spatial boxes".
- No attempt at a PROOF of (9) found: grep for the symbol I_q / I_s, "wall running", "wall carry", "downward coupling/multiscale" over FINISH.md and library/*.md hits only rows 2312, 2317, 2318; over committee folders Q-U, Y and ym4d-plan-* only the decisions above.

## 9. Check of the two-loop number by simulation, and the picture at all couplings (calc/mc.c, mc_weak.log, mc_check.log, mc_scan.log)
Heat bath on the actual slab, H = b<c> - b^2<a^2> in the harmonic lift.
- s=2: b(H-b-F) = -0.993(4), -1.065(7), -1.117(14) at b = 8, 16, 32; two-loop code F_2(2) = -1.1400 with a 1/b correction 1.19/b fits all three. s=3: -0.92(3), -0.79(6), -1.07(16) against -0.904. Fit with a free intercept (calc/mc_fit.py, mc_fit.log): F_2(2) = -1.145(12), slope 1.22(11), chi2 0.8 for 1 dof, i.e. the code value within 0.4% +- 1.0%. At s=3 the test is weak (consistent only).
- -F_2(s) - 0.05817 log s = 0.543, 0.505, 0.488, 0.478 at s = 6, 8, 10, 12; steps are 3.2, 3.0, 3.2 times the steps of 1/s^2. So -F_2(s) = 0.058 log s + 0.456 + 3.1/s^2 describes the data: RG slope, no power growth.
- Scan of s=4: H = 0.00(1), 0.03(1), 0.35(2), 0.91(3), 1.26(3), 1.93(3), 3.02(3), 5.16(4), 7.11(4) at b = 1, 1.5, 2, 2.25, 2.5, 3, 4, 6, 8. dH/db ~ 0 below b ~ 1.5, above 1 from b ~ 2 on. So in these small cubes (s = 2, 3, 4) I_s < 0 only at strong coupling and I_s > 0 beyond; for large s this is expected from the RG, not shown.
- Exact sum rule (H_0 = 0, H_b - b -> F): int_0^infinity I_s(b) db = F(s) = -g_1 log s + O(1). The whole one-loop logarithm is collected at couplings b of order g_1 log s, where the box is as big as the correlation length. (9) looks only at b >= beta = (log s)^2, i.e. at b/(g_1 log s) >= sqrt(beta)/g_1 -> infinity: it never touches that region.
Conclusion: (9) is very likely TRUE (with I_s > 0). I cannot kill it as a statement.

## 10. Twin test of the step itself
Compact U(1), same slab, own code calc/u1.py (F agrees with row 2312's U(1) column: -0.23213, -0.24106 at s = 4, 8): -F_2 = 0.0347, 0.0419, 0.0446, 0.0472, 0.0484, 0.0492 at s = 2, 3, 4, 6, 8, 10: positive, bounded. So (9) holds at leading order in weak U(1), which has a massless photon. The step carries no nonabelian information; that sits only in F(s) = -g_1 log s, which is already proved. The fall itself (g_1 > 0) also holds in asymptotically free, infrared-conformal SU(2) with many light flavours (ARGUED; the test is on file, carbon2/B-carbon.md:125), where (9) passes because its (log)^2 slack covers the wrong-sign two-loop term.

## 11. Structure of (9)
- (9) is the b-derivative of the wanted bound H_b(q) <= b + F(q) + C(1+log q)^2/b. Conversely an O((log q)^2/b) bound on |H - b - F| for complex b in a disc of radius b/2 gives (9) by Cauchy. So it is the target restated at every b in [beta, q^16], not a reduction; the hardest point b = beta already needs the multiscale control that would give H_beta(q) directly.
- Form at the physical scale: with log q = kappa beta the right side of (9) at b = beta tends to the constant -C kappa^2 and the integrated allowance is C kappa^2 beta, the size of the tree value (same remark in codex-R/report.md:84). CORRECTED (an earlier version said "informative only for log q = o(beta)", which was too strong): the gain is g_1 log q = g_1 kappa beta, so the bound is informative as long as kappa < g_1/C. At the physical scale kappa = 1/g_1 this needs C < g_1^2 = 0.138; with an unspecified C it says nothing there.
- At the endpoint: beta - g_1 sqrt(beta) = beta(1 + o(1)), so the q-box is still cold: its effective inverse coupling tends to infinity with beta. There (ARGUED) Phi ~ (45/2) log(beta) -> infinity by the record's zero-mode count (cmtek-uvanchor.md, G4; count corrected in row 2306), so q is a size where the seed is false, not merely open.
- Tool needed: Balaban-type small/large-field RG for a slab with two pinned walls and two source derivatives. Row 2268's table says the published RG statements do not evaluate that response. No published result found (web: Luscher et al. hep-lat/9207009; Narayanan-Wolff hep-lat/9502021, two-loop only, perturbative).

## 12. VERDICT: NOT A ROUTE TO THE GAP
(9) is open and very likely true; I could not refute it, and no attempt at a proof is on file. Success would not move any step towards the seed.

Reasons, in order of weight
1. The record has put exactly this question and answered it. FINISH.md:2403 held (9) back "until the committee answers whether there is an exit for the homogeneous Wilson wall". M-opus/report.md:119-123 (line 120: the homogeneous exit is open, "but its open step is the neutral gap at physical size, that is, the crux"): "No exit is on file." ... "After the crux moves, the carry is not needed for the gap." ... "No attack on (9)." N-opus/report.md:157 "Hold. No exit". R-opus/report.md:236 on the longer version: "It has no consumer on a trajectory, and it stops at the top of the band". codex-M/report.md:31 gives the reopening condition; the sheet meets none of its three parts. Most direct, on (9) at q = ceil(exp(sqrt(beta))) itself, codex-N/report.md:15: "Even a decrement there would require iteration with controlled error and a comparison with a periodic observable sensitive to neutral states and vacuum normalization."; :66: "Reopen the wall carry for an estimate that also prices the moving periodic neutral normalization." O-opus/report.md:124 "Hold. No exit" again; codex-O/report.md:35 "supplies no exit to the periodic neutral trace". No row of FINISH.md after line 2404 names the line again. (All under record/ym4d-exercise-1208/committee-snapshot/.)
2. The source says it itself: cmtek-crossover-openai.md:242; its check: cmtel-checkwallrunning-opus.md:239-240 ("(9) is short of the seed and of the gap").
3. H is blind to what the seed needs: neutral spectator, cmtek-crossover-openai.md:252; coexistence twin, cmteg-exit-opus.md:87-103 (checked: cmteh-checkmixture-astra62.md:168-172, which leaves the homogeneous-only exit open); the open step of that exit is equivalent to the neutral gap, cmteh-nexito-astra62.md:206.
4. The "descent" is already on file for the whole density, with the same slope, over all K blockings, down to a fixed cold coupling: cmtek-uvanchor.md:207, 232-234; cmtek-checkuvanchor-astra62.md:68, 175; cmtel-october-anchor.md:268-274. (9) covers sqrt(beta) out of beta/g_1 units of log scale.
5. The form of (9) stops being useful before the physical scale: codex-R/report.md:84, and section 11 above.
6. Own calculation: b^2 I_s(b) -> +0.62 as b -> infinity (s = 8 to 12), compatible with the RG slope, no power growth; also positive in weak U(1), which is gapless. So the inequality is a statement that nothing happens at weak coupling; the logarithm is all in F(s), already proved.

What would still be missing after a success: H from exp(sqrt(beta)) to the physical scale (with another inequality), the passage through order-one coupling, and an exit from H to the periodic neutral trace. The last two are the open problem.

This is not a K1 kill of (9): the inequality is not refuted. Under row 2588 (FINISH.md:2696) the line is parked, not closed.

Errors and omissions in the sheet
- (9) with (10) gives only an upper bound on H_beta(q) (a fall of AT LEAST g_1 log - O(1)), not the two-sided law that "extends the logarithmic fall" suggests.
- "First piece of a controlled descent": see reasons 4 and 5.
- It does not mention the decisions in reason 1, nor the later two-sided result build.md:6504-6508 (row 2453, |H_h(n)-beta-F_h(n)| <= C beta^{-c} for h <= beta^theta and every n >= 3; author only, I found no check of its sections 42-47: the checks on file cover sections 23-31 (row 2457), 13, 19-21 and 68-72 (row 2458), Theorems 1204 and 1207 with inputs (rows 2466, 2468), Lemmas 198 and 410 (row 2469) and section 510 (row 2472); see FINISH.md:2565, 2566, 2574, 2576, 2577, 2579).
- The rest of the sheet (rows, formula, range, g_1) agrees with the sources.

## 13. Not read / not done
- Not read: review.md; anything in work/ outside this folder except COMMON.md and item3.md; the proofs of rows 2212 and 2318 line by line; most of the eight large run files (searched with several patterns, passages near the hits read); the committee files beyond the passages quoted; the release sources themselves (cited through rows 2299 and 2306).
- The two-loop slope is seen only for s <= 12; its value 0.058 is not measured independently, only found compatible.
- The Banks-Zaks and "seed false at q" remarks are ARGUED, not proved.
