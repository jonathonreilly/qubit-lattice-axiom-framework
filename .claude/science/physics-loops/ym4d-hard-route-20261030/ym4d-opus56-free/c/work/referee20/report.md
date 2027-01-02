# Referee report on entry (o) of Section 18 (attack.md, lines 1342 to 1351) and on the two sentences on simulations in F2 (lines 73 to 78)

23 December 2026. Part 1 (my own simulation) is in `part1.md`; it was finished at 15:59, before I opened attack.md, and has not been changed since.
attack.md is dated 14:09 in the version I read. I changed nothing outside the folder `work/referee20`.
"Low" and "high" below are the disordered and the ordered state; e is the mean mixed plaquette (1/2) tr U.

## Verdict

1. The part labelled PROVED ("Large beta_T alone is not the obstacle") is correct. I found no step that does not follow.
2. The parts labelled ARGUED are correct. Two small remarks on references and labels (point 9).
3. The numerical core is confirmed: two states on the double face on all eight lattices I tried from 6^4 to 48^4, and two states on the face at beta_T = 32 and 16.
   One quoted pair (beta_T = 16) contains a value from a run that had not relaxed; the claim it supports is right with other numbers.
4. Of the three consequences the first follows, if the transition stays of first order in infinite volume. The second does not follow.
   The third rests on a number that is too large by a factor of 2000 to 6000.

## 1. Main results of Part 1

Double face, own heat bath with overrelaxation, checked in eight ways (exactly solvable chains, a second program with plain Metropolis, Haar reweighting,
small and large b, a Schwinger-Dyson identity).

| L | hot start stays low up to / cold start stays high down to | equal free energy at b | e low / high there | jump |
|---|---|---|---|---|
| 6 | tunnels, two maxima in the histogram | 0.8826 | 0.311 / 0.442 | 0.131 |
| 8 | 0.950 / 0.940 | 0.9460 | 0.329 / 0.485 | 0.155 |
| 10 | (added in Part 2) mixed starts: down at 0.975, 1 of 3 up at 0.980, up at 0.985 | about 0.981 | 0.350 / 0.503 at 0.980 | 0.153 |
| 12 | 1.010 / 0.990 | 0.9996 | 0.366 / 0.512 | 0.147 |
| 16 | 1.030 / 1.010 | 1.0211 | 0.389 / 0.522 | 0.133 |
| 24 | 1.045 / 1.020 | 1.0391 | 0.419 / 0.530 | 0.111 |
| 32 | 1.050 / 1.040 (lowest tried) | 1.0467 | 0.441 / 0.533 | 0.092 |
| 48 | 1.050 / 1.050 (lowest tried) | about 1.053 | 0.4546 / 0.5318 at 1.05 | 0.077 |

L = 4 has only a smooth rise near 0.74. Estimate for infinite volume: b_c = 1.050 +- 0.004. Two states on these tori: practically certain.
First order in infinite volume: likely (jump about 0.07 to 0.09), not certain. No other transition between 0.5 and 1.5.

Addition to part1.md: the free energies use values of smaller lattices for the disordered branch at small b, where the dependence on L is below the errors
(L = 16: values of L = 12 for b <= 0.9; L = 24, 32, 48: values of L = 16 or 12 for b <= 0.98). part1.md mentions only the interpolation of the ordered branch.

## 2. Errors and doubtful points, in order of weight

**1. "Second" (line 1347) and F2 (lines 76, 77): claimed for the plain Wilson weight, seen only with frozen planes.**
Text: "such transitions occur for the plain SU(2) Wilson weight, with positive couplings and reflection positivity in all directions, as soon as the couplings may
depend on the plane"; F2: "The plain SU(2) Wilson weight has one as well when the couplings depend on the plane".
- Two states were found only with the plane (0,1) frozen (beta_L = infinity): double face, and face at beta_T = 32 and 16.
- With six finite couplings neither the author nor I have seen two states. Line 1344 says so itself. In my longer runs of the full theory hot and cold starts end at the same value
  (errors from blocks; close to the maximum of the fluctuations they are too small):

| lattice; beta_L, beta_T | beta_M | hot | cold | sweeps each |
|---|---|---|---|---|
| 12^4; 64, 64 | 1.09 | 0.4665(11) | 0.4681(11) | 8000 |
| 12^4; 64, 64 | 1.10 | 0.5061(7) | 0.5063(12) | 8000 |
| 16^4; 64, 64 | 1.10 | 0.5053(8) | 0.5025(7) | 3500 |
| 16^4; 64, 64 | 1.11 | 0.5267(4) | 0.5262(3) | 3500 |
| 16^4; 64, 64 | 1.12 | 0.5398(2) | 0.5397(3) | 3500 |
| 16^4; 128, 128 | 1.06 | 0.4317(6) | 0.4324(7) | 3500 |
| 16^4; 128, 128 | 1.07 | 0.463(1) | falls to 0.467 within 2000 sweeps | 3500 |
| 16^4; 128, 128 | 1.075 | 0.489 | falls slowly to 0.489, reached after 8000 sweeps | 10000 |
| 16^4; 128, 128 | 1.08 | rises to 0.521 within 3000 sweeps | 0.522 | 10000 |
| 16^4; 512, 32 | 1.07 | 0.4200(4) | 0.4203(3) | 4000 |
| 16^4; 512, 32 | 1.08 | 0.4400(5) | 0.4392(4) | 4000 |
| 16^4; 512, 32 | 1.09 | 0.4641(5) | falls to 0.465 within 1000 sweeps | 4000 |
| 16^4; 512, 32 | 1.10 | rises to 0.511 within 1000 sweeps | falls slowly to 0.510, reached after 3000 sweeps | 4000 |
| 16^4; 512, 32 | 1.11 | 0.530 | 0.532 | 4000 |

  At 64 the largest 4 L^4 var(e) is about 3.6 on 12^4 and 4.0 on 16^4, while the volume grows by a factor of 3.2. (16^4 is not a large lattice; this is no proof that there is no transition.)
  At 18:06, while I was writing this, the author started runs at beta_L = 512, beta_T = 32 on 32x32x16x16 (`finite_a.txt`, `finite_b.txt`). At 18:18 the values 1.07 and 1.075 were finished:
  the cold start falls to the value of the hot one (0.420; 0.429, there the last block of the cold start is still at 0.434). No second state so far.
- Two states at beta_L = infinity do not give two states at a large finite beta_L. The free energy is convex in beta_M; from its limit follows at most a rise
  that gets steeper and steeper with beta_L, not a jump. In fairness: a jump that stays finite in infinite volume should survive at very large finite beta_L, because transitions of first order are stable
  under small perturbations if both phases have a finite correlation length. But this is an argument, not a simulation, it depends on point 5, and "small" probably means beta_L far above the square of the
  correlation length. A test needs longitudinal sides well above (2 beta_L/3)^(1/2), otherwise the planes (0,1) are frozen by the finite size alone.
- In a frozen plane every Wilson loop is 1. So the frozen models are also no example for the sentence that follows in F2 ("area law + reflection positivity + a one-plaquette
  action cannot imply the neutral half"). That sentence stands without them, because of SU(N >= 5) and the mixed action.
- Repair, line 1347: "Second, with one plane frozen (beta_L = infinity) such transitions occur already for the plain SU(2) Wilson weight in the other planes, with positive couplings
  and reflection positivity. With all couplings finite I have not seen one; I expect one for very large beta_L (ARGUED)." F2 in the same way; or delete the sentence in F2.
  These are the only two places with the claim for the plain weight. Lines 29, 701, 974, 1297 and 1305 speak of the face or the double face and are not touched by this point
  (701, "There two phases coexist, and the test fails in every box", needs the reservation of point 5). In line 1334 "such a line" should read "such a line on the face".

**2. "Third" (line 1347): "about 10^5 at the line up to an unknown factor. So a computer cannot do the box test there".**
- The rate is right. My own one-loop calculation (Ricci flow, `ricci_check.py`) gives 10.63 for 2x2 and 11.12 for 4x4 transverse sites, and the simulation agrees: from beta_M = 1.0
  to 1.1 the measured length grows by a factor of about 3 (e^1.11 = 3.0).
- The unknown factor can be measured, and it is small. Second-moment correlation length of a transverse link at beta_T = infinity behind the line:

| transverse box, beta_M | side: length | e^(11.1 beta_M) |
|---|---|---|
| 4x4, 1.00 | 32: 13.4; 64: 22.1; 128: 24.9 +- 0.7 | 6.6 x 10^4 |
| 4x4, 1.10 | 64: 29.8; 128: 52.7; 256: 71.6 +- 1.9 | 2.0 x 10^5 |
| 8x8, 1.10 | 64: 26.1; 128: 41.4; 256: 68.0 +- 1.3 | 2.0 x 10^5 |
| 16x16, 1.06 | 64: 19.8; 128: 22.9 +- 0.3 | 1.3 x 10^5 |

  So the length at the line is about 25 (16x16, 1.06), and below or near 100 at 1.10. The figure 10^5 is too large by a factor of 2000 to 6000.
- Hence "So a computer cannot do the box test there" does not follow from the reason given. It may well be true in practice, but because of the cost: sides of one to a few hundred in four
  directions, and log Z to an absolute accuracy of 1/100.
- If the line ends, the region behind it can be reached around the end without crossing a transition. "Only behind the line" should not be read as "only across a transition".
- Repair: quote the measured lengths, keep e^(11 beta_M) as the rate of growth only (also in lines 34 and 976, where it is given as the size), and give the cost as the reason.

**3. Line 1344: the pair 0.433 and 0.494 at beta_T = 16, beta_M = 1.10 on 16^4. The value 0.494 is a transient.**
- The number is copied correctly from `face_L16_long.txt`. But a cold start falls from 0.52 to 0.437 within 1000 sweeps and stays there for 15000 more
  (hot 0.4361(3), cold 0.4356(2)). At this point there is one state.
- The claim itself (the line reaches beta_T = 16) is right. Two states that hold: 24^4 at 1.120: 0.4737(3) and 0.5139(1), both stable for 5000 sweeps;
  16^4 at 1.105: 0.462 (for about 5000 sweeps, then it goes over to 0.503) and 0.502. On 24^4 at 1.115 and 1.125 there is one state.
- The pair at beta_T = 32 is fine: 16^4 at 1.07: 0.4291(3) and 0.5053(3), both stable for 16000 sweeps (quoted: 0.426 and 0.508). Also 24^4 at 1.085: 0.4600(3) and 0.5182(2), 5000 sweeps.
- Repair: replace the pair at beta_T = 16 by one of the pairs above, with the number of sweeps.

**4. Line 1345: "before the line it falls by a factor of about 5 per lattice unit".** True only far from the line. Ratios G(r)/G(r+1), r = 1, 2, ...:

| lattice, beta_M | ratios |
|---|---|
| 32x32x8x8, 0.60 | 5.8, 5.7, 5.3 |
| 32x32x8x8, 0.80 | 3.9, 3.6, 3.5, 3.4 |
| 32x32x8x8, 0.90 | 3.1, 2.9, 2.7, 2.6, 2.5 |
| 24^4, 1.02 (low state) | 2.2, 2.0, 1.9, 1.8, 1.8, 1.7 |
| 32^4, 1.04 (low state) | 2.0, 1.8, 1.7, 1.6, 1.6, 1.6, 1.55 (correlation length 2.3) |

- The numbers 0.59 and 0.18 at beta_M = 1.10 are right (mine: 0.590 and 0.184). But distance 16 is half the period of that lattice, so the two ways around the torus contribute equally and the value is too high.
  On 64x64x8x8 I get G(16) = 0.142 and G(32) = 0.108.
- Repair: "just before the line by a factor of 1.6 to 2 per lattice unit (correlation length about 2), against a length of 20 and more just behind it". The contrast stays, the factor 5 goes.

**5. Lines 1343 and 1344: two statements on infinite volume that the data do not carry.**
- "nothing in the data points to one [a crossover]" is too strong. The jump at equal free energy falls steadily (0.155, 0.147, 0.133, 0.111, 0.092, about 0.077 for L = 8 to 48), and the fluctuations
  of the low state grow towards the transition. A discontinuity that decreases steadily with the side is what the paper of Gavai, cited in F2, takes as a sign that there is no first order transition.
  On the other side, at the fixed value 1.05 the distance of the two states hardly changes: 0.080 on 32^4, 0.077 on 48^4. This speaks for a jump.
- "so the line ends at a beta_T of order ten" holds for lattices up to 24^4 only. I confirm one state at beta_T = 8 (16^4: 1.15 to 1.18; 24^4: 1.175 to 1.19) and two at 16. But at beta_T = 32 the
  jump shrinks with the side here too (0.076 on 16^4 at 1.07, 0.058 on 24^4 at 1.085); at beta_T = 16 it does not (0.041 and 0.040). Two sides are not enough to fix the end point in infinite volume.
- Repair: "The data favour a jump that stays, but do not exclude that it disappears on much larger lattices"; "on lattices up to 24^4 the line ends between beta_T = 8 and 16".

**6. Line 1343: "If it went to zero, the transition would be continuous and the conclusions below the same".** Not quite. For a continuous transition the box test still fails and the gap still vanishes, but "two phases coexist which
differ in a gauge invariant quantity" would be false. Repair: "and of the conclusions below only the coexistence of two phases would fall".

**7. Records in `work/facemc`.** `df_fluct.txt`, `long_runs.txt` and all files of the face and of the full theory contain no command line, so the run lengths (among them "15,000 sweeps" for 10^4 and 14^4) cannot be verified; for the face the text gives none. There is no output of the two-point function and none of the four program tests. The column sd is the
fluctuation per measurement, not an error, and no autocorrelations are given; several runs near the line are not relaxed (besides point 3: 24^4, beta_T = 8, 1.185, hot 0.496, relaxed 0.512; full theory 12^4, 64, 1.10:
0.496 and 0.512, relaxed 0.506). I reproduced the two-point function, the program tests and the 12^4 values of `df_fluct.txt`. I did not run 10^4 and 14^4 at the quoted beta_M; the 10^4 pair agrees with my neighbouring values (interpolated 0.3426, extrapolated 0.494 at 0.9736), and the 14^4 pair fits my values for 12^4 and 16^4 (high state between them, low state slightly above 16^4). So nothing seems wrong here except the documentation. Repair: store the outputs and command lines, and say that no errors are quoted.

**8. Small numbers.** 16^4 at 1.02: the files give 0.5204 to 0.5207, so 0.521, not 0.520. 24^4 at 1.04: the file gives 0.4195 (relaxed: 0.4207). The branches exchange nearer to 0.98 than to 0.97 on 10^4.
The jump at the exchange on 48^4 is about 0.077; the quoted 0.09 is measured at 1.045, below the exchange. So "from 0.15 to 0.08".

**9. Small points of text.**
- Line 1351 (smaller model): the claim on charged states is right, but the reference "Theorem B with H as a background" is misleading, since B.8 (line 978) says that Lemma B.1 is false for a fixed background. The model is exactly the theory of
  Theorem 5 in d = 3 with two transverse sites, one of them frozen, beta_M = beta, beta_L = kappa; for one rotation alone the remark after Theorem 5 (line 1001) is needed. Cite these. The paragraph has no label.
  For kappa = infinity on a torus one gets two O(4) models only up to the holonomies of H.
- Line 1350: "What is hard is a closed loop ... only then the plaquette changes the dynamics" is a heuristic remark directly after a QED and has no label.
- Line 1349: with the weight w_b = exp(-b(1 - (1/2) tr U)) of Section 16 the c_j carry a further factor exp(-beta_23). It drops out of c_j/c_0 and of the test.

## 3. (a) The PROVED part, step by step: correct

| Step | Result |
|---|---|
| For beta_03 = beta_13 = 0 the links U_3 occur only in the (2,3) plaquettes and form one closed chain along direction 2 for each (x, y_3) | correct; n_0 n_1 n_3 chains of length n_2 |
| Integral of a chain = sum_j c_j^(n_2) chi_j(P) chi_j(P') | correct (character expansion, convolution commutes with translations, trace on the spin j block). Checked for SU(2) with n_2 = 1 against exp(b cos a cos c) sinh(b sin a sin c)/(b sin a sin c): relative error below 4 x 10^-9. `check_chain.py` runs: 180 cases, 6 x 10^-15, its control fails as it should |
| c_j = 2 I_(2j+1)(beta_23)/beta_23, and c_0 = 1, c_j = 0 at beta_23 = 0 | correct (integral of chi_j is I_2j - I_(2j+2) = 2(2j+1) I_(2j+1)/beta) |
| abs(e) <= sum (2j+1)^2 (c_j/c_0)^(n_2), exponentially small | correct; at beta_23 = 10: 1.7 x 10^-4 for n_2 = 64; at 40: 0.37, 0.031, 2.4 x 10^-4 for 64, 128, 256 |
| log Z formula with error 2 n_0 n_1 n_3 e(n_2) if e(n_2) <= 1/2 | correct (abs(log(1+e)) <= 2 abs(e)) |
| First term drops out; second gives 2 n_3 times the d = 3 test in directions 0, 1, 2 and nothing in direction 3 | correct |
| Theorem 1 with n_3 = 1 | allowed (n_mu >= 1, any shape, any couplings >= 0); for n_3 = 1 one has P' = P, which does no harm |
| The four numbers become small | correct: eps(2n) <= 50 eps(n)^2 makes the d = 3 numbers go to 0; the errors are at most a constant times 4^k e(2^k n_2) |
| Continuity in beta_03, beta_13 on one box, then Theorem 1 | correct; delta depends on beta_L, beta_M, beta_23 and may go to 0 when beta_23 goes to infinity, as the text says |
| Couplings claimed | the ones proved: (0,1), (0,2), (1,2) in the region of Theorem 3 for d = 3, beta_23 arbitrary, beta_03 and beta_13 at most delta |

Extra test (`z2_check.py`): the same factorisation for the group Z_2 one dimension lower, against brute force over all links (5 boxes, error below 3 x 10^-14); the bound 2 n_0 n_2 e holds in all 216 cases tried.

## 4. (b) The ARGUED parts: correct

- Eight terms, two with a minus sign: recomputed by hand. z_1 z_2 z_3^* z_4^* (+), z_1 z_2 w_3 w_4^* (-), w_1 w_2^* z_3^* z_4^* (-), w_1 w_2^* w_3 w_4^* (+), and four terms with one z and one w from
  each side (+): z_1 w_2 w_3^* z_4^*, z_1 w_2 z_3 w_4^*, w_1 z_2^* w_3^* z_4^*, w_1 z_2^* z_3 w_4^* (* is complex conjugation). Against the matrix product: error 3 x 10^-16.
  No shift of phases removes the signs: the phases of the first, second, fifth and sixth term satisfy T_1 - T_2 - T_5 + T_6 = 0, while the product of their signs is -1.
- Mixed derivative: the phase average of W^2 is (1/4)(1 + C_1 C_2 C_3 C_4) with C_l = cos(2 a_l). So the logarithm of the density has the term (beta_T^2/8) C_1 C_2 C_3 C_4 at second order, and its derivative in a_1, a_2 is
  (beta_T^2/2) sin(2a_1) sin(2a_2) cos(2a_3) cos(2a_4). This is the claim. The sign depends on a_3, a_4, so the FKG condition fails for every choice of an order on each link: correct.
- "Even with all signs positive the coupling between the two XY systems would have the wrong sign": correct, by Ginibre's inequality and because abs(w) falls when abs(z) grows.
- The description of Section 3.11 of the O(4) paper agrees with its text.
- Smaller model: the limits kappa = 0 (weight a function of s_x . s_y, s = g_1 g_2^+) and kappa = infinity are correct up to the remark in point 9.

## 5. (c) The numbers

I read `face_mc.c`, `face_corr.c` and `full_mc.c` line by line (staples, heat bath, energies): correct.

| Quoted | File | Mine | Verdict |
|---|---|---|---|
| 10^4, 0.974: 0.342 / 0.495 | 0.34245 / 0.49470 | not at this value | correct |
| 12^4, 1.00 (not quoted) | 0.36600 / 0.51258 | 0.36604(15) / 0.51254(7) | agree |
| 14^4, 1.026: 0.402 / 0.532 | 0.40174 / 0.53163 | not run | correct |
| 16^4, 1.02: 0.387 / 0.520 | 0.3868 to 0.3873 / 0.5204 to 0.5207 | 0.38719(9) / 0.52059(7) | 0.521 |
| 24^4, 1.04: 0.420 / 0.530 | 0.41949 / 0.53046 | 0.42066(12) / 0.53062(5) | fine |
| 32^4, 1.045: 0.434 / 0.531 | 0.43400 / 0.53104 | 0.4331(2) / not run | correct |
| 48^4, 1.045: 0.433 / 0.526 | 0.43316 / 0.52556 | at 1.05: 0.4546 / 0.5318 | correct |
| beta_T = 32, 1.07: 0.426 / 0.508 | 0.42575 / 0.50837 | 0.4291(3) / 0.5053(3) | two states confirmed |
| beta_T = 16, 1.10: 0.433 / 0.494 | 0.43293 / 0.49375 | 0.4361(3) / 0.4356(2) | point 3 |
| beta_T = 8, near 1.18: one branch | one branch | one state, 16^4 and 24^4 | confirmed |
| beta_T = 4, near 1.27: one branch | one branch | not run | agrees with the file |
| full theory, 32 and 64: no second branch | none | 64, 128 and (512, 32): none | confirmed |
| two-point function 0.59, 0.18 | no file | 0.590, 0.184 | correct |
| isotropic 6^4: 0.569, 0.632 | no file | author's program 0.569, 0.632; mine 0.569 at 2.2 | correct |

At beta_T = 8, 24^4, 1.1825 the hot start stays at 0.488 and the cold start sinks slowly from 0.512 to 0.492 in 5000 sweeps; I count this as one state that relaxes slowly.
The tests for small beta_M (beta_M/4), large beta_M (1 - 3/(8 beta_M)) and I_2/I_1 are correct and were reproduced.
The sentence on Gavai's paper agrees with its abstract on arXiv (adjoint coupling 1.25, lattices up to 16^4, no first order transition). I read the abstract only.

## 6. (d) "What follows from it"

- **First**: follows from coexistence. If a box passed the test at a point of the line, it would pass in a neighbourhood, the limits would be uniform there and the mean mixed plaquette continuous, against the jump. An argument that carries a gap
  monotonically from strong coupling would have to cross the line. It needs coexistence at finite beta_T, which my runs on 24^4 support, and it inherits the label NUMERICAL and the reservation of point 5.
- **Second**: does not follow (point 1).
- **Third**: Theorem 7 and the rate are used correctly; the size 10^5 and the conclusion on computers do not follow (point 2).

## 7. Not checked

The proofs of Theorems 3, 4, 5 and 7 (only their statements were used; the proof of Theorem 1 was read). The one-loop rate for transverse sides 8 and 16. The papers of van Enter and Shlosman. Gavai's paper beyond the abstract.
The order of the transition in infinite volume remains open.

## 8. Resources

Part 1: 14:12 to 16:00, 2.8 hours of processor time in two processes. Part 2: 3.4 hours. Never more than two simulations at a time; short tests and analysis scripts of a few seconds sometimes ran beside them. Memory far below 2 GB.
`full_copy` is the author's `full_mc.c`, compiled in my folder. One public web page was read (the arXiv abstract of hep-lat/9603003); nothing was sent. One small edit script lay in /tmp for a moment and was deleted; everything else was written in this folder.
