# ref43: referee report on Proposition K4, Corollary K5, Theorem D9, question (Q3') (round19/full.md)

Order: find the first step that does not follow. Read: lines 1-135, 267-383, 480-641, 905-1130, 1401-1530, 1563-1590, 1700-1735, 2690-2722.

## Overall verdict
**No FATAL finding.** The theorems K4(a)-(c), K5(a),(b), D9(a)-(c) and the remarks marked PROVED are correct as implications; all constants are right; reflection positivity is not used on the road of D9(c).
What is wrong are sentences *about* them: one false ranking (Q3' "asks for least"), one self-contradiction (DER' and U(1)), one missing condition without which a sentence of section 0 is empty (A against R), one wrong coordinate (x = M), one false physical statement (photon mass near t = 0), one corollary whose hypothesis cannot hold in the expected theory (K5(b)), and equivalences for (DER') that are not proved with the lower cut eps_R. Most of this is repaired by ONE change: ask the inequalities only in a window of values of the box number (finding 6).

| item | verdict | severity |
|---|---|---|
| K4(a), (b), (c), proofs and constants | correct | - |
| K4 remarks marked PROVED | correct; "Nothing is lost" covers only compact intervals of masses > -1, section 0 claims it for the whole road | MINOR |
| K5(a) | correct | - |
| K5(b) | correct, but the hypothesis is false in the expected theory | SERIOUS |
| D9(a), (b), (c), proofs | correct; no reflection positivity used for t > 0 | - |
| D9: "less than (ZF')", "equivalent to a gap on the whole road" for (DER') | not proved, false for general functions; window repairs it | SERIOUS |
| D9: size of R | only ARGUED, and A is not the change of log m | SERIOUS (section 0), MINOR (6.3) |
| D9 test U(1), frozen Higgs | conclusion right, reason false | SERIOUS |
| D9 tests U(1) neutral, SO(3) | correct as statements | - |
| D9 "A reason with a sign" | signs right, marked ARGUED; two silent assumptions (no a_0 dependence; v^2 ~ kappa down to 0) | MINOR |
| 8.1 table | all 24 numbers reproduced | - |
| 8.1 on (Q3') | "follows from (Q1')", "theories that show a gap", "clustering" wrong for the road of D9(c) | SERIOUS |
| 0: "the first one asks for least" (also l. 1710, 1713) | false | SERIOUS |
| 0: "(DER') ... also hold there" | contradicts l. 1096 | SERIOUS |
| 0: table row K4, "x = M" | false for the end M = infinity | SERIOUS |
| 0: l. 21, inequality without the condition on R | empty as written | SERIOUS |
| 10, step 1: sign "at a fixed Higgs coupling kappa" | false in large boxes next to the first-order line, by Theorem O (if the Higgs side has a small box number) | SERIOUS |

## Findings

**1. Line 25 "one of these; the first one asks for least" (also l. 1710 "It is the weakest hypothesis of this kind that I have", l. 1713 "with the smallest hypothesis"): false.**
Given the start, (Q2') is equivalent to the target, a small box number at the END (l. 68, 8.1), and (Q3') to a small box number on the WHOLE road (l. 26, l. 68). So (Q3') with the start implies (Q2') at the size 2^{K+4} l_0 (there phi(1), phi(0) < 0.0027), and not conversely: a gap may close in the middle and open again.
Replace l. 25: "one of these. (Q2') asks for least, because it compares the two ends only; given the start it is the target itself. (Q3') asks for less than (Q1') and (ORD)." L. 1710: "It is weaker than (ZF'), (ZF'') and (ORD), but, given the start, stronger than (Q2') and (6.6), which concern the end of the road only." L. 1713: delete ", with the smallest hypothesis,".

**2. Line 68 "(DER') and (DER'') also hold there" [U(1) with a neutral gluino]: contradicts l. 1096.** (DER') is by definition (l. 57, 1081) the condition for a frozen Higgs field; there U(1) has a start and (DER') FAILS. Replacement: see finding 6.

**3. Line 75, row K4: "x = M or 1/(M+4)", result "pure Yang-Mills theory is gapped": false for x = M.** K4 is proved for compact J. Counterexample (functions): Phi_n(M) = f(n/M), f smooth and decreasing: |dPhi_n/dM| = (1/n) s^2|f'(s)| <= C/n, every finite mass is gapped, and M = infinity is not. The same omission in l. 19 (and |dg/dM| <= C g log(1/g) holds for g = 1/M).
Replace l. 75: "x = 1/(M+4) (x = M only up to a finite mass)". L. 19, after "at most C log n": "(with respect to 1/(M+4), if the road goes to M = infinity)".

**4. Line 21: the inequality without the relation between A and R is empty.** For every R >= R_1 it holds with some A, uniformly in N: |dPhi_R/dt| <= C R^4, and Phi_R log(1/Phi_R) >= eps_R log(1/eps_R) on the range. The content of D9(c) is cR - log C >= 3.93 e^A, and this is not mentioned. And "Then R is a constant times the correlation length" stands in a sentence with the mark PROVED but is only ARGUED (see 8).
Replace "in one large box R the mean energy ... Then R is a constant times the correlation length." by: "there are a number A and one box R with cR >= 3.93e^A + log C (c, C from Lemma D5) such that, at all points of the road with e^{-3.93e^A} <= Phi <= 0.0198, the mean energy of the Higgs field per site is larger in the box R than in the box 2R by at most (A/16R^4) Phi log(1/Phi). I expect that R can be a constant times the correlation length (ARGUED)." L. 57: add "at one size R with cR >= 3.93e^A + log C". L. 82: "one inequality ... at each point of the road".

**5. Line 1096, U(1) with a frozen Higgs field: "Near t = 0 the photon has a mass g of the order t^{1/2} ... at a t of the order R^{-2}": false.** A compact Higgs field of fixed length does not give the photon a mass for small hopping. By gauge invariance log<F> has, after the volume term, its first term at order kappa^4 (plaquettes). So Phi_R(t) - Phi_R(0) = O(R^4 t^4) = O(R^{-4}) at t ~ R^{-2}: there Phi_R still is the number of the Coulomb phase, 22.5 log beta + 66.9 (l. 1577), not 0.01. The photon is massless up to kappa_c(beta) > 0 (at beta = infinity the XY model, kappa_c = 0.30). The file knows this for SU(2): l. 1104, "disordered for w below about 0.6". The conclusion is right, by contraposition of D9(b),(c).
Replacement: "At weak coupling the photon stays massless up to a critical strength t_c > 0 (for beta = infinity that of the XY model, kappa = 0.30). If its mass starts there like (t-t_c)^{1/2}, Phi_R is about 0.01 at t - t_c of the order R^{-2}, and there -dPhi_R/dt ~ R^2 Phi_R log(1/Phi_R); at a first-order transition it is of the order R^4. So the smallest A grows at least like R^2, and 3.93e^A <= cR - log C fails for all large R." (L. 1108, "when the last pin goes away, because the mass of the photon goes to 0 with it", has the same error: it goes to 0 at a critical strength of the last pin.)

**6. (DER') with the lower cut eps_R: "They ask for less than (ZF') ...", "given the start they are equivalent to a gap on the whole road, up to constants" (l. 68, 1713), "It follows from (Q1') ... If the whole road is gapped, it holds" (l. 1442): not proved for (DER').** The inequality is relative to Phi_R down to Phi_R = Ce^{-cR}, and nothing controls the relative derivative of so small a number.
*Counterexample (functions, as in the warning of 6.3).* P_1 = 1, P_2 = exp(Phi(0)-Phi(t)), Phi(t) = eps_R[1/4 + e^{(cR/2)(0.9-t)}(t-1/2)^2]. Entire, no zeros, |Phi| <= eps_R on [0.9,1], Phi(0) ~ e^{-0.55cR}. But (DER') needs A >= 3.1, 65, 5200 for cR = 40, 80, 160, and only A <= 2.3, 3.0, 3.7 is allowed (scripts/cex.py). For (DER'') the converse needs derivative bounds uniform in the cutoff at masses u > 1/4, where single Pfaffians can be negative; there is no proof. And in K4 the converse is proved only for compact intervals of masses > -1, not up to M = infinity as l. 19 says.
*Repair, one change for all.* The proofs use the inequality only while the box number climbs from the value that is known to 0.0198. So:
 - (3.4a), l. 561: "at every x in J **with 0.0027 <= Phi_k(x) <= 0.0198**"; the same window in K4(c), K5(a), D9(b), and in (DER''), l. 1069: "at all t in [0,1] **with 0.0027 <= phi_k(t) <= 0.0198**".
 - (DER'), l. 1081 (and the same words in (Q3'), l. 1439): "at all t in [0,1] **with e^{-3.93e^A} <= Phi_R(t) <= 0.0198**", and in the proof (l. 1087) "Put y = log(1/max(Phi_R,e^{-3.93e^A})). At t = 1 it is 3.93e^A, because eps_R <= e^{-3.93e^A}." The same in (DER1) and (3.4d).
 These are weaker hypotheses with the same proofs. Then "Nothing is lost" is trivial and holds up to M = infinity and for M <= -1: if all points of a compact J are gapped, Phi_k < 0.0027 on J for large k, and nothing is asked. In the same way (ZF') in one large box (depending on A) makes (DER') empty, and (END'') with (ZF'') makes (DER'') empty for k >= K_*+4 (take B_K = 1/58.5). (K4(b) cannot be cut like this: xi may lie where Phi_k < 0.0027.)
 L. 68, replace the two sentences by: "(DER'') also holds there; (DER') belongs to the Higgs road, and there it fails for U(1), as (ZF') does. Given the start both are equivalent, up to constants, to a small box number on the whole road (on the road of D9(c) there is no transfer matrix, so this is not a gap there). They ask for less than (ZF') and (ZF''), and for more than the target, which concerns the end of the road only."

**7. K5(b), l. 601: the hypothesis is false if SU(2) theory behaves as expected.** Let Phi = f(n m(beta)), m ~ e^{-C_0 beta}. Then dPhi/dbeta = C_0 rho Phi log(1/Phi), rho = -s f'(s)/(f log(1/f)), s = nm. For a dilute gas of one scalar particle rho = 1.95 at Phi = 0.0198, 1.45 at 8e-5, 1.33 at 8e-7, 1.25 at 2.7e-9 (scripts/gas.py, rho.py); more with more states or with winding flux. Every large beta has an n = 2^k with 8.8 < nm <= 17.7, where rho >= 1.37 > 5/4. So no A < (5/4)C_0 exists, and (b) says nothing.
Replacement: "Suppose in addition that there are delta in (0,0.0198], beta_2, n_2 and A < (5/4)C_0 = 3.36 such that ... for all beta >= beta_2 and all n = 2^k >= n_2 with Phi <= delta." Proof: "as long as the right side is >= log(1/delta)". Nothing else changes (rho -> 1 for delta -> 0).

**8. Line 1094 (2) "A is what one expects for the change of the logarithm of the mass along the road. So R is a constant times the correlation length".** By 7, -dPhi/dt = rho (d log m/dt) Phi log(1/Phi): A is up to about twice the largest rate of log m, not its change; and on the road with the pins, the only one for which the author has hope, c is of the order 1/ell (addition (c) to Lemma D5). With the window of 6 one may fix A = 1, and the claim becomes plausible. Mark it ARGUED: "(2) In (c) R >= (3.93e^A + log C)/c. With A = 1, and t chosen such that log(1/Phi_R) changes slowly in the window, I expect R to be a constant times the correlation length at the end of the road (ARGUED), and not an unknown power of it as R_* in Theorem D6."

**9. Lines 1442, 1443.** "it asks only about theories that show a gap at this size" and "(Q3') can be attacked with everything that is known about a box with a gap: exponential clustering, positivity, convexity": wrong on the road of D9(c). There is no transfer matrix for t > 0 and Phi_R may be negative (l. 1087), so a small Phi_R is not a gap and gives no clustering. Add after "convexity": "(for the coarse gluino and the lattice Higgs field; on the road of Theorem D9(c) only positive weights and the convexity of log <F_i> are left)". L. 1442, first sentence: "For the coarse gluino it follows, given the start, from (Q1') at all sizes l with a zero-free width c/log l; for the Higgs field from (Q1') with a fixed width in one large box; and in both cases from (ORD) for the added field." (With the window of 6.)

**10. Line 1729 "does the box number decrease when the bare gauge coupling is made stronger at a fixed Higgs coupling kappa?"** Fixed kappa is not the fixed v of 6.3: kappa_c falls with beta (maximum of the link susceptibility on 6^4 at kappa = 0.74, 0.70, 0.68, 0.66, 0.66 for beta = 2.8, 3.5, 5, 8, 20, resolution 0.02; O(4): 0.604). So at a fixed kappa between 0.604 and the end point a stronger gauge coupling leads out of the Higgs side, across the first-order line, into the confining side. If the box number is <= 0.0198 on the Higgs side at (beta_1,kappa), the sign at this kappa would exclude, by the argument of Theorem O(b),(d) in beta, every first-order transition below beta_1; but there is one (arXiv:0911.1721). So the sign is false there in large boxes, for U(1) next to its Coulomb phase too. NUMERICAL (scripts/su2h.c): see the table below.
Replacement: "... at a fixed strength v of the Higgs field? (Not at a fixed kappa: the critical kappa falls when beta rises, so next to the first-order line the sign at fixed kappa is the opposite one, by Theorem O.)"


| pair n, 2n | kappa | beta: e_2n - e_n in units of 10^-5 (error) |
|---|---|---|
| 4, 8 | 0 | 2.8: +110(6); 3.2: +69(5); 3.6: +55(4); 4.2: +36(4); 5: +29(3) |
| 4, 8 | 0.70 | 2.8: +133(7); 3.2: +58(7); 3.6: +32(5); 4.2: +27(4); 5: +27(3) |
| 8, 16 | 0.70 | 2.85: +0.5(3.8); 2.92: -1.0(3.5); 3.00: -5.7(3.8); 3.04: -2.7(1.5) and, with other seeds, -1.4(1.4); 3.08: -7.3(4.3); 3.2: 0(3); 3.5: +2.4(2.1); 3.8: +2.3(2.0); 4.2: +3.1(1.8) |
| 8, 16 | 0 | 3.04: +6.1(1.9) |

So the sign is right in the boxes 4, 8. For 8, 16 at kappa = 0.70 next to the line it is -2.0(1.0) at beta = 3.04 (both runs; with 3.00 and 3.08 together -2.5(1.0)), against +6.1(1.9) at kappa = 0. So the difference is reduced and perhaps negative there. This is 2 to 2.6 sigma, not decisive; the point rests on the argument with Theorem O, which is about large boxes, and on the published first-order line.

## MINOR
- L. 579 "real masses, positive weights": for -1 < M < 0, where the light gluino is, single Pfaffians can be negative (l. 227). Write "positive partition functions".
- L. 19 "Without any input one knows n^2 in the place of log n, where the susceptibility of the condensate is bounded." Without any input it is n^4 (Lemma C1(iii)); n^2 only where the susceptibility is bounded. The same in l. 1443 ("What these give at present is n^2").
- L. 1095 "falls faster than like an exponential of the length of the road, (3.4c)": right for (DER'), (DER1). With B_k = Ck, so in (DER''), (b) and (3.4c), it is a double exponential.
- L. 1094 (1) "the width w_k/2": it is w_{k+1}/2 (step (1) of D8 uses w = w_{k+1} for phi_k).
- L. 565, K4(c): say that x_k(y) is lower semicontinuous (Phi_k is continuous on the square), so measurable.
- L. 1098: r, the frames and u_1 have to be fixed on [Y,Y+1]; then l_0 = r nu_0 a changes there by a factor e^{C_0} = 15.
- L. 77, row D9(b): add "for all large n = 2^k".
- L. 1097: "In the continuum Phi_R is a function of R Lambda and Rv": the frozen field of D9(c) lives on the lattice of the spacing a_0, a third length; R d/dR has the additional term - a_0 d/da_0, which is dropped silently. And v^2 ~ kappa only in the Higgs region (v = 0 below a critical kappa, or a jump at a first-order line). The signs in the paragraph are right: -v d_v Phi = -R d_R Phi + Lambda d_Lambda Phi <= C Phi log(1/Phi).
- L. 1442, (3.4c) and the sigma term: mark ARGUED.

## Checked and correct
- K4(a): 8e^{-8} = 0.002684; 0.0198-0.0027 = 0.0171; residue classes mod 4; one-sided versions; order of quantifiers; even sizes on [0,z_b]; the hypothesis is used only where Phi <= 0.0198 (in fact only between 0.0027 and 0.0198).
- K4(b): signs of the Lagrange polynomials, T_{q-1}(3) <= e^{1.7628(q-1)}, 8e^{-6.62} = 0.010667, + 1/111 = 0.019676 < 0.0198; |I| >= L is kept, because w_k is cut at 4|I_0|; for q_k <= k^s the steps are j_i <= C log k_i and the sum with 1/log k is the right one; x_* - x_i <= w/2.
- K4(c): Cauchy-Schwarz in x, then in y; 1/0.0171^2 = 3419.9.
- Remarks: q_k = 5k; (q!)^2 allowed with w_k ~ 1/k; Lemma C1 gives |Phi''| <= Cn^8; 16^{1+58.5B|J|}; 234 = 4/0.0171; 8e^{A|J|}+4.2 gives n/(2n_0)-log 8 >= 4e^{A|J|}+0.02; Phi = 0 case; 0.8 = (2*0.0198*16)^{1/2}.
- K5(a): d Phi/d beta = 96 n^4 (e_2n - e_n), start at beta = 0; (b) gives X = 2n(beta).
- D9(a): 0.0171*58.5 = 1.00035; (DER1). D9(b): -dPhi/dkappa = 64n^4 (x_n-x_2n). D9(c): Phi_R(1) <= eps_R, y loses at most the factor e^A; reflection positivity only at t = 0. Formulas for the derivatives (signs) right. K >= 4*3420 D right.
- Tests: neutral gluino in U(1): free box number increases with u up to 1/4 (8.2; checked for nu = 2, 4, 8, scripts/free.py). SO(3): right by contraposition.
- 8.1: ./dphi for r = 2 and r = 3 gives all 24 entries of the table; the zeros quoted agree with z_*.txt; "D >= -0.0099" right.
- Section 10, step 1: e_n <= e_2n is the right translation of the sign (at fixed kappa).
