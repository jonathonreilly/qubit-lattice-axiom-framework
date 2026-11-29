# Check of gap-band-tool-astra62.md (FINISH row 1836)

Checker: Claude Opus 5.5 (this file). Author of the checked note: gpt-6.2-astra max (row 1833).
This check is a different model on a different provider. My interval code is a separate
implementation, so the numeric part is an independent data path. The prose reasoning is one
reader's check, not an audit.

## Plan

1. Read the note in full, the crux card (section 3 filters), ladders/README.md (K7 twin test)
   and ladders/SU2.md.
2. Item (1): open-cell construction, m, independence of y_i, kernel, R^m, meaning of q,
   end-factor bound.
3. Item (2): Peter-Weyl bounds and inequalities (1).
4. Item (3): recompute every interval with my own rational-interval code in a scratch
   directory outside the clone.
5. Item (4): 1 - Q_3 > 1/20 on all of 0 <= b <= 2, and bound (E).
6. Item (5): K7 at the stated parameters with Haar-normalized adjoint term.
7. Item (6): proved failures (equal face sharing, two-path quartet, K7 version).
8. Item (7): what the result is; source of the sign pattern; d-dependence through m.
9. Item (8): overclaim check of RESULT and Ladder update; what a band engine still needs.
10. Verdicts and RESULT line.

## Log

- Step 1 (done). Checkout `claude/ym4d-hard-route` at `4351ba813` after pull. Read in full:
  gap-band-tool-astra62.md (360 lines), gap-purity-crux-card.md, ladders/README.md, ladders/SU2.md.
  Scripts for steps 4-7 live in a scratch directory outside the clone (`/private/tmp/claude-501/gapband-check-1836/`).
- Step 4, first part (done). Interval code `iv.py` (Fractions; Bessel series with geometric tail bounds;
  exp series with tail bounds; SU(2) mixed-weight moment series with the bound c_n <= v0^n/n!).
  Float cross-check `num.py` (Simpson quadrature on the class angle, 4000 panels; exploratory, not proof).
  `a_sec1.py`: Z(1), Z(2) for SU(2) and U(1), R, 61/64, the 5D, 4D U(1) and 3D U(1) inequalities: all PASS.
  `d_P.py`: every interval and inequality of section "A physical cell with a quarter of the central face"
  and of (E): all PASS (list in item (3) and (4) below).
- Step 4, second part (done). `e_rest.py`: sign-average table (2), circle variance bound, K7 moment sums,
  the coefficient signs at t = 1/(3 sqrt 3), (4) at its endpoints, equal-sharing numbers, quartet series
  and K7 quartet constants: all PASS. `f_window.py`, `g_frac.py`, `h_frac_rig.py`: new tests of where the
  sign pattern holds (results in item (7)).
- Steps 2-9 (done). Verdicts below.

## (1) Open-cell construction: HOLDS (scope stated)

- m = 2(d-2) - 1. A spatial link has 2(d-2) incident spatial plaquettes (two per other spatial axis).
  One is reserved. 4D: 3, 5D: 5, 3D: 1. PROVED (count).
- Independence of the y_i. Distinct pages use distinct side links (different axis or sign), so the
  three-link return paths share only the two end vertices of x. On side >= 3 no link is identified.
  Haar change of variable on one interior link per path gives independent Haar y_i. PROVED.
  Scope: in the patch the return links carry no other plaquette (free boundary). The note says so.
- A(x,x') = C(x^-1 x')^m. Substitution y = x z gives the convolution form. Checked line by line. PROVED.
- Top eigenvector and trace. A is convolution by the nonnegative central function C^m. The Schur test
  gives norm <= a = int C^m, and the constant attains it. A = F F^*, so A >= 0 and
  Tr A = ||F||_HS^2 = R^m. PROVED.
- Meaning of q. q = sum over pi != 1 of d_pi^2 * (eigenvalue on pi) / a. Yes, it includes the full colour
  multiplicity d_pi^2. But it is the spectrum of one link kernel on L^2(G) with fixed end frames. All its
  nonconstant modes are gauge-variant matrix coefficients. A gauge projection at the ends of x removes
  them. So q is the nonconstant mass of the unprojected one-link kernel. It is an upper-bound proxy for a
  neutral spectrum (restriction to the projected space only lowers a positive trace). It is not a count of
  physical neutral states. The same holds for Q_m in (P).
- End-factor bound. A - a|1><1| >= 0; multiply the form by h: top eigenvalue >= a ||h||^2, trace
  = R^m ||h||^2, so excited/top <= q. Equality at h = 1. Common end factor only. PROVED.

## (2) Peter-Weyl bounds and inequalities (1): HOLDS

- |C - 1| <= E by Cauchy-Schwarz on the translates of f - 1; int C = 1; a >= 1 by Jensen. PROVED.
- Central f acts by a scalar r_j on each block (Schur). E = sum (j+1)^2 r_j^2,
  int (C-1)^2 = sum (j+1)^2 r_j^4 <= E^2/4 (since (j+1)^2 >= 4). Circle: both charges, bound E^2/2. PROVED.
- (1): a = int (1+u)^m, int u = 0, int |u|^k <= E^(k-2) int u^2 <= E^k/D. Gives
  a <= 1 + (R^m - 1 - mE)/D. The two sufficient conditions R^m + mE > 3 (SU(2)) and mE > 1 (circle)
  for q > 1 follow by algebra. Checked line by line. PROVED.

## (3) Numbers: HOLDS (all recomputed)

Own code, Fractions, Bessel series with geometric tail bounds (independent implementation; quadrature
cross-check agrees to 6 digits).
- Z_SU(2)(1) = 1.1303182, Z_SU(2)(2) = 1.5906369, Z_U(1)(1) = 1.2660659, Z_U(1)(2) = 2.2795853. All
  inside the stated intervals. The note's own truncation rule (through j = 4, plus 36/35 of term 5) also
  gives intervals inside them.
- Cross multiplication from the stated intervals: R_SU(2) in [1.24300, 1.24599], inside (6/5, 5/4).
  R_circle in [1.41968, 1.42255], inside (4/3, 3/2).
- q < (5/4)^3 - 1 = 61/64 in 4D SU(2): exact. 5D: (6/5)^5 + 1 = 3.488 > 3. 4D circle: 3E > 1.259 > 1.
  3D circle: a = 1, q = E < 1/2. PROVED.
- Float values at b = 1 (not proof): q = 0.855 (4D SU(2)), 1.631 (5D SU(2)), 1.316 (4D U(1)),
  0.422 (3D U(1)).
- Also checked: the b = 2 table D, O, B_3, B_4, B_5 (SU(2)) and D, O, B_1, B_3 (circle);
  R_mu < 33/25, 2a_5 < 3, 2a_4 < 12/5; the circle bound V < 35/1000; (4): B(eta) <= 1.99713 < 999/500
  at the upper endpoints. All PASS.

## (4) 1 - Q_3 > 1/20 on all of 0 <= b <= 2, and (E): HOLDS

- Whole interval. 1 + Q_3 <= p_* (1 + H)^3 because A_3 >= 1. p_* = e^(b/4)/Z(b/4) increases
  (log-derivative (1 - E x)/4 >= 0). H = sum (j+1)^2 r_j^5 increases because each r_j = I_(j+1)/I_1 is
  a product of increasing ratios I_(n+1)/I_n (the tilted-mean proof is correct). So b = 2 bounds the
  interval. PROVED.
- At b = 2: r_1 = 0.4331274 in (433, 434)/1000; r_2 = 1 - 2 r_1 = 0.1337451; H = 0.0613588 (direct
  sum), note bounds [0.06097, 0.06140] inside (3/50, 63/1000); p_* = 1.5982529 in (159/100, 8/5);
  t_p = 0.12372 <= 1/8. (8/5)(1063/1000)^3 = 1.92185 < 39/20. Float value of the real margin:
  1 - Q_3 = 0.137 at b = 2.
- (M): |k - 1| <= H by |chi| <= d; 0 <= int p(k-1) <= t_p H; the k >= 2 terms use p <= p_* and
  int (k-1)^2 <= H^2/D_0. Checked line by line. PROVED.
- (E): trace <= e^eps c K_m(1) ||d||^2; Rayleigh at d >= 0 with K - A_m|1><1| >= 0 gives
  top >= e^-eps c A_m ||d||^2. Converse for d = 1 by the Schur test. PROVED. 2 - (50/49)(39/20) = 1/98
  exactly; e^(1/50) < 50/49. The eps = 1/1000 twin budget: 5D and 4D circle lower ratios 2.0144 and
  2.2893 > 401/200; 3D circle upper 1.9519 < 197/100; K7 margin = 30997871/10^10 exactly. PROVED.
- ARGUED only: that RP face interactions of total absolute action <= 1/100 give a positive
  semidefinite T after the exterior integration. The note gives no proof of the PSD property.

## (5) K7: HOLDS at the stated point; reach is narrow

- Haar normalization. (4x^2 - 1)/3 = chi_A/3 = (1/3) tr_A. 4x^2 - 1 = chi_A has mean zero and unit norm.
  The weight exp(beta_F x + beta_A chi_A/3) is the standard fundamental-adjoint form. Absorbing the
  constant gives alpha = 4c/3 = 6/5 at c = 9/10. Correct.
- (P) at (3/2, 9/10): Z = 2.0147965 < 81/40; numerator 0.8804846 > 879/1000; r_1 = 0.4370 > 13/30;
  quarter Z = 1.1016011 in (11/10, 551/500); e^(27/40) = 1.964033; p_* = 1.78289 > 177/100; min
  exponent -15/128; range bound 0.98835 < 1, so t_p < 1/4. The final difference is
  208729/25000000 > 0 (exact). The note's tail rules at N = 5 and N = 2 reproduce. Float Q_3 = 1.1215.
  PROVED.
- Sign-average regions: M thresholds 11557/41472000 and 1/3840 (exact), ratio conditions, the three
  coefficient signs at t = 1/(3 sqrt 3) (exact via t^2 = 1/27), constant term 0.1037 > 0. PROVED.
- Reach. The (P) neighbourhood is not quantified. Floats (not proof): at beta_F = 3/2 the (P) test
  rejects only for beta_A > 0.77; (1.4, 0.875) gives Q_3 = 0.977 (passes); (1.2, 1.1) gives 0.937;
  (1.0, 1.2) gives 0.817. The line and endpoint positions are CITED (row 669 recalls them from
  simulations). I did not verify them. So whether (P) rejects the true endpoint or the coexistence line
  is UNVERIFIED.
- Mechanism. The K7 rejection is the same local peakedness that makes pure Wilson fail at larger b
  (PROVED here: 4D SU(2) rejects at b = 11/5). It does not show that the test detects coexistence or the
  massless endpoint. It passes the K7 filter in the formal sense only: it reads the weight through numbers.

## (6) Proved failures: HOLDS

- Equal face sharing. Counts per anchor (6 spatial, 9 temporal, 1 central) and conservation fractions
  1/6 and (1 - zeta)/9 are correct. 1 + Q >= p(1) because k <= k(1). e^(18/25) > 2; Z(y) <= e^(y^2/8);
  e^(4/5) < 223/100; I_0(4/5) >= 29/25; 2/(6^5 - 1) < 1/3000; (223/116)(3001/3000)^3 = 1.92434 < 2.
  So SU(2) passing forces y < 4/5, and then the circle passes too. PROVED, at b = 2, homogeneous sharing,
  isolated cell. K7 version at zeta = 1/4: V range [-15/32, 27/10], k(1) - 1 < 1/256,
  (9/5)(257/256)^3 < 2. PROVED.
- Two-path quartet. I verified the strip holonomies (both faces have trace x(U h^-1 a)), the S^3 formula
  for W(a,h), and the series identity: terms j = 0, 1, 2 give -1 - t/2 + 31 t^2/12 exactly (checked at
  t = 1, 2, 4, 9/4); 9^j > 2*5^j for j >= 3. Both s = 1 (t = b^2/4) and s = 4 (t = b^2) give the pair
  (9t, 5t). Exact cross ratios: s = 1, b = 2: 3.048; s = 4, b = 2: 13.83. PROVED. Scope: the conditional
  law with all other links frozen to the identity.
- K7 quartet: exchange identity, disk density 1/pi, rectangle inside the disk, w(3/4) = e^(9/5) > 4,
  80 pi < 320, 3825/(640 * 3^17) > 1/(3 * 10^7). PROVED. The margin is 1 + 4.6e-8. It rejects only
  because delta_j is below 2^-90. At that tolerance almost every non-factorizing kernel fails. So the
  quartet kills carry little information beyond the size of the Wilson cross ratio.

## (7) What the result is

- It is a local statement. One open cell; free boundary on the return links; time links fixed to the
  identity; fixed end frames; no gauge projection; cap faces at full weight; a reference weight e^(bx),
  not a reached law. In the cell each spatial face is used 6 times and each temporal face 9 times per
  anchor relative to the lattice (the note's own count). HOLDS as stated by the note.
- Group half of the sign pattern. The operation (convolution of positive central weights, trace over top
  row sum) is not trivial for U(1). The group enters through the Haar law, the multipliers and the
  multiplicities. So the failure mode of checks 1698/1704 does not apply. But the sign is a threshold at
  a chosen b. New, PROVED with my interval code (`f_window.py`):
  - 4D U(1) passes at b = 1 (1 + Q_3 <= 1.404) and at b = 3/2 (<= 1.980).
  - 5D SU(2) passes at b = 3/2 (<= 1.573) and at b = 19/10 (<= 1.942).
  - 4D SU(2) rejects at b = 11/5 (1 + Q_3 >= 2.053) and at b = 5/2 (>= 2.399).
  - 3D U(1) rejects at b = 5/2 (1 + Q_1 >= 2.263).
  Floats (not proof): thresholds b* where Q_m = 1 are 2.142 (4D SU(2)), 1.958 (5D SU(2)), 1.562 (4D U(1)),
  2.118 (3D U(1)). The stated pattern holds only for b in about (1.958, 2.118). 4D SU(2) and 3D U(1) are
  believed gapped at all couplings, so the rejections above b* are false negatives. The test is a local
  order indicator, not a gap witness.
- Dimension half. In (P), d enters only through m = 2(d-2) - 1. The central fraction is fixed at the 4D
  value 1/4 in every twin. If each twin uses its own incidence share (a temporal face lies in 2(d-2)
  three-cubes: 1/6 in 5D, 1/2 in 3D), both signs reverse. PROVED (`h_frac_rig.py`): 5D SU(2), b = 2,
  fraction 1/6: 1 + Q_5 <= 1.854 (passes). 3D U(1), b = 2, fraction 1/2: 1 + Q_1 >= 2.498 (rejects).
  So the 5D rejection and the 3D acceptance come from the normalization of the cell, a counting choice.
- Reserved face. In (P) at b = 2, four pages still pass in 4D SU(2) (1 + Q_4 <= 1.969, PROVED). In the
  raw test of section 1 at b = 1, four pages reject 4D SU(2) (R^4 + 4E >= 3.383 > 3, PROVED). There the
  4D pass depends on the reserved face.
- Reading of d. m counts spatial plaquettes per spatial link. It is a real lattice count, but it is a
  coordination number: the mean-field reading of the dimension. It does not see what makes 4D SU(2)
  asymptotically free. The note states that exploratory quadrature chose the tests and allocations. The
  pattern was found by selection in (construction, fraction, b). It is not independent evidence.
- Ruling: FAILS as a claim that the cell reads the dimension. HOLDS AFTER CORRECTION as a group
  comparison: "at matched b = 2, in this cell, 4D SU(2) passes and 4D U(1) rejects; both pass for
  b <= 3/2". The agreement at b = 2 with the bulk phase structure (4D U(1) and 5D SU(2) past their bulk
  transitions) is ARGUED by me from memory and UNVERIFIED.

## (8) Overclaim check and what a band engine still needs

- Body. The body says "a test at matched order-one parameters" and that (5) is open. That is accurate.
  But the sentence "The dimension changes the actual number 2(d-2)-1 of independent returns. Thus the same
  test ... rejects 4D U(1) and 5D SU(2) at b=2, and accepts 3D U(1)" presents the d-twins as a dimension
  reading. Item (7) shows they depend on the central fraction.
- RESULT line. Corrections needed: add "at b = 2" to the twin signs and "at (beta_F, beta_A) = (3/2, 9/10)
  and a neighbourhood of unstated size" to K7; state that the pattern reverses for b >= 11/5
  (4D SU(2)), for b <= 19/10 (5D SU(2)), for b <= 3/2 (4D U(1)), and under the twins' own incidence
  fractions; add "conditional, other links frozen to the identity" to the quartet; add "homogeneous,
  isolated cell, b = 2" to equal sharing.
- Ladder update. "The proof covers the bare cap band 69/250 <= b <= 2 ... and the K7 benchmark" is too
  wide for K7 (one point for (P)). "First components for the SU2 ladder" is fair only as reference-cell
  tests. The crux filter 1 (an estimate on the Wilson law at beta_K on a box, uniform in K) is not met.
  The note says so ("no passing cutoff or status change").
- Small defects. Line 139 has "1/500,qquad" (missing backslash). The section-1 claim "for all
  sufficiently small b the signs are positive in all four cases" is correct and is the same fact as the
  window above.
- A band engine still needs: (a) a reached open law at some fixed mesh, from actual interior integration,
  that is within (5) of a reference cell, with delta_j < 2^-90/(J+1) per cell (the (E) budget of 1/100 per
  cell cannot be spent cell by cell); (b) an allocation of every face, because the (P) cell overuses faces
  and the honest homogeneous allocation loses the group distinction; (c) a reached effective coupling inside
  the passing window (b below about 2.14 in this normalization) for SU(2), and outside it for the U(1)
  trajectory; the window is a numerical fact of this cell; (d) a dimension reading that survives the
  twins' own incidence fractions; (e) the gauge and neutral projections and all eight cuts on the long and
  short tori; (f) the K-uniform entry enclosure (link 1), which the note marks as a new analytic input;
  (g) K7 and twin tests on the reached law, not on the bare reference weight.

## Labels used by the note, checked

PROVED items above: checked line by line by Claude Opus 5.5 (this file), with numbers recomputed by my
own code. CITED: LOOPEQ, ISO-SD, SHEET, ORD-S, the Sussman-Alpoge account, Bessel ratio monotonicity
(standard, the note's proof is correct). ARGUED: the band design, the PSD claim after the exterior
integration in the (E) example. GUESSED: (5) for the reached law. Not checked line by line here: the
terminal-transfer bound (6) and the budget (7) beyond their arithmetic (checked: 6 * 2^-12 < 1/8 < h/2,
e^63 > 2^84, h >= 168/625).

RESULT: HOLDS AFTER CORRECTION. Every hand inequality and rational interval reproduces in my own interval code: 1 - Q_3 > 1/20 on all of 0 <= b <= 2 for 4D SU(2), (E), the b = 2 twin signs, the K7 rejection at (3/2, 9/10), equal sharing, and both quartets. The sign pattern holds only at the chosen couplings. These are PROVED here: 4D SU(2) rejects at b = 11/5, 3D U(1) rejects at b = 5/2, 5D SU(2) passes at b = 19/10 and 4D U(1) passes at b = 3/2. With each twin's own central-face share (1/6 in 5D, 1/2 in 3D), the 5D and 3D signs reverse. So the cell reads the group only at matched b = 2. It reads the dimension only through the coordination count and a fixed 4D normalization (the dimension claim FAILS). The RESULT must add these qualifiers. Band comparison (5) stays open.
