# Referee 1: report on attack.md

Refereed version: sha256 c083f5dc040a66f9..., copy in `work/ref1/author_copies/attack_as_refereed.md`. Line numbers "L" below refer to it.
Record files are under `record/library/`. Everything marked "derived" was derived by hand here; scripts are guides unless they are exact identities.

## 1. Bottom line

1. **The mathematics of sections 2, 3 and 4 holds.** I re-derived every lemma, label, normalisation and constant. I found no wrong step in Lemmas 1 to 4, Proposition 5, Theorem N, 3.1, 3.2, 3.4, or Theorem D with its five steps and corollary. All my attempts at a counterexample failed.
2. **The first step that does not follow is in 3.3**: "It passes to any continuum limit of these correlation functions." A sup-norm bound does not survive renormalisation. A one-line repair exists (section 4, error 5).
3. **The main errors are in what the note claims about itself.** It omits row 737 (`gap-means-max.md`, checked by row 744). That row already has a neutral-only criterion at one size, for every a >= 3, with explicit constants, giving the gap and the flux dichotomy. `gap-skeleton-final.md` 13.19 is titled "Theorem R is checked; the crux is the even seed". The new hypothesis is that criterion, by an exact identity:

       Phi_ev(a) = 2 delta + 16 log(1+eps) - log(1+eps'),

   where eps and delta are the two numbers of row 737's even seed (ES) and eps' >= 0 is the neutral excited sum on (2a)^4.
4. **So the answer to the brief's test 3 is: an equivalent restatement of something on file, with much better constants.** It is not a strictly weaker input than what the record had.
5. **In a confining phase the new condition is not easier than the old one. It is reached later.** The guide numbers in 5.3 (2.8 against 3.2) have the wrong order. The same dilute gas gives 3.39 (neutral) and 3.30 (full).

What is really new: the direct contraction inequality for the neutral trace (the maximum over the axes), the threshold 1/300 in place of 10^-7, and the bounds O(Phi_ev) on all 63 twist ratios.

## 2. Verdicts

| Statement | Verdict | Remark |
|---|---|---|
| Lemma 1 | HOLDS | valid on every box with sides >= 3 |
| Lemma 2 | HOLDS | exact check in `labels.py`, and in a real 4D lattice gauge theory (`z2_4d.c`) |
| Lemma 3 | HOLDS | uses Lemma 1 at times s >= 3 only |
| Lemma 4 | HOLDS | |
| Proposition 5 | HOLDS | the constant 2.16 is sharp to 0.6 percent for abstract spectra: weights (1,1,1,1,4d) give 2.1474 |
| Theorem N | HOLDS | constant 268.12 confirmed; "other groups" remark holds |
| 3.1 | HOLDS | |
| 3.2 | HOLDS, given EV-L(d) | hypotheses match: n_i = L_i/2, sigma_i -> 0, m_ev(L_i^3) >= m, L_i - n_i -> infinity, class (i) of 8.2 |
| 3.3 | HOLDS AFTER CORRECTION | replace the sup-norm bound by a spectral bound (error 5) |
| 3.4 | HOLDS | 7e-3, 3.43e-3, 8.24e-4; Phi_ev(8D) <= 8.25e-4 |
| Theorem D, Step 1 | HOLDS | h <= 0.7792 A, theta <= 0.8154 A |
| Theorem D, Step 2 | HOLDS | formula (5) confirmed for all labellings |
| Theorem D, Step 3 | HOLDS | inequality (6) confirmed |
| Theorem D, Step 4 | HOLDS | (7) confirmed; all ordered pairs of frames are covered |
| Theorem D, Step 5 | HOLDS | 3.225, 1.775, 2.59, 18.2, 2.565, Z/N >= 7.976 |
| Theorem D, corollary | HOLDS | Phi(32D) <= 0.0070 |
| 5.1 | HOLDS | the conclusion is conditional exactly on Phi_ev(D) <= 1/300 at one D |
| 5.2 | HOLDS | |
| 5.3, computation | HOLDS | 45 log 2 = 31.19; 16 log 7.9 - log 8.1 = 30.98 |
| 5.3, answer to test 3 | HOLDS AFTER CORRECTION | true against Phi <= 1/100; false against the record's criteria (error 2) |
| 5.3, guide thresholds | FAILS | the order is reversed (error 4) |
| 5.4 | HOLDS AFTER CORRECTION | needs kappa >= 0; see minor errors |
| 6, row 2206 | HOLDS | |
| 6, row 1592 | HOLDS | the quoted sentence is cut before "on the actual Wilson trajectory" |
| 6, row 2281 section 9 | HOLDS AFTER CORRECTION | only one sentence of it is superseded (error 8) |
| 6, prior work used | HOLDS AFTER CORRECTION | incomplete: rows 737 and 744, and 't Hooft (1979), are missing |
| 6, prior neutral-only criteria | FAILS | omits row 737; misdescribes row 1161 (errors 1, 6) |
| 6, "New here" | FAILS as written | neutral-only, aspect 2, every size >= 3, explicit constants: row 737. Persistence of the case: row 1161 (22) |
| 6, maximum over axes not on file | HOLDS as a text search | my own searches agree |

## 3. Re-derivation, in short

**Bookkeeping.** In frame j the average over e_ij is the projection (1+C_i)/2, and e_jl, e_jn are electric bits. So Lemma 1 is |Tr(C S)| <= Tr S for S = (1+C_i)/2 T^{x_j} >= 0. N_j read in frame i has the weight (1/8)*2 = 1/4 over sixteen sectors. The four quantities in E_r are all divided by the same power of lambda_0(x^i). This is legitimate because the slice x^i does not change when side i is doubled.

**Proposition 5.** 2 log(1+d) - log(1+4d^2) >= d(2-5d). d <= 0.028167, then 0.014941, so the divisor is 1.9253. 2 log E_2 <= 8d^2. 8/1.9252^2 = 2.1584.

**Theorem N.** A(D_i y) = 2A(y) - 16a_i(y) + a_i(2y) is an identity. Proposition 5 is used at D_jD_lD_n y, where a_i <= A(y) <= 1/36, and again at each x_k. So every use of "small" is licensed at the box where it is used, cubic or not. 2.16*(8+16*1.0036^2+32*1.01085^2+64*1.02557^2) = 268.12.

**Theorem D.**
- Step 1: h = sum q - sum q^2 <= 4(d_i(y)+d_j(D_i y)). The two deficits enter with a_i <= A/8 and a_j(D_i y) <= A/4.
- Step 2: the left side of (5) is within 0.0245 of 0 or 1, the right side within 0.0075 of a multiple of 1/4. Other four-element sets miss {0,4} by at least 2, so the rounding is safe.
- Step 4: 4*1.0018*0.0227 = 0.091 < 0.1; (3/4)(0.9772)^2/1.01 = 0.709.
- Step 5: the two-plane average in frame n gives 3d + 4e* + sum over three B of (1-rho_{0,B}) <= 3d+2theta.
Every constant is recomputed in `constants_ref.py`.

## 4. Errors, by severity

### Error 1 (major). The closest prior result is missing, and the novelty claims are wrong because of it.

L11-12: "The doubling step "Phi(D) <= 1/100 implies Phi(2D) <= 70 Phi(D)^2" was believed on file to need the full partition function. It does not."
L376-381: "Prior neutral-only criteria: rows 1161 and 2281 ... New here: the same form as Phi, aspect 2, every D >= 3, explicit constants, and persistence of the case under doubling."

What is on file:
- **Row 737**, `gap-means-max.md` 4.6-4.7, checked line by line by row 744 (`gap-means-max-check.md`: "no checked step breaks Theorem R"). Even seed (ES) at a >= 3: eps = S_ev(a; a^3) <= 1e-7 and delta = a(8 e(a^3) - e((2a)^3)) <= 1e-7. Then two of three seeds hold at aspect 2, the row says which one fails, and the neutral gap is at least 0.65/a on every cube of side >= 2a. L260: "The hypothesis is on the even sector alone, at one size."
- Corollary R7: (ES) follows from four neutral partition functions on a^4, (2a,a,a,a), (a,2a,2a,2a), (2a)^4.
- Its proof is the same as Theorem D, Steps 1 and 2: the vacuum of the doubled box bounds sum q^2 from below, sum p(1-p) is small, four weights are near one, and they form a self-dual group of order four.
- `gap-skeleton-final.md` 13.19 (L620): "So the crux of 13.16 has one form with no flux sector in it: the even seed (ES) at one physical size".
- Two ensembles other than the full partition function were already known to run the doubling, the all-twist sum and the Pfaffian sum: row 731 Theorem S-w, row 1592 section 2 (the section the note quotes), and row 2281 6.2: "Phi_kappa(2x) <= 70 Phi_kappa(x)^2".
- `cmtev-skeleton-r1.md`, which section 1 says was read, accepts a neutral entrance: N(r), items S1c and S11.
- Row 1161, which the note uses, cites row 737 at its L81 and L105 and again after (22).
- 't Hooft (1979) is never credited for the dichotomy. Row 737 and `gap-skeleton-final.md` L622 do credit it, together with later papers.

### Error 2 (major). Test 3 is answered against the wrong baseline.

L24: "the hypothesis is strictly weaker than the old one in the class of models the argument covers".
True against Phi <= 1/100. But the record's current input is (ES), and the new hypothesis is (ES).

*Identity (derived; exact).* On a cube put lambda_1 = lambda_0(a^3), lambda_2 = lambda_0((2a)^3), N(a) = lambda_1^a (1+eps), N(2a) = lambda_2^{2a} (1+eps'). Then
Phi_ev(a) = 16 log N(a) - log N(2a) = 2a(8 log lambda_1 - log lambda_2) + 16 log(1+eps) - log(1+eps') = 2 delta + 16 log(1+eps) - log(1+eps').

*Two-sided bound (derived), for Phi_ev(a) <= 1/36:*  max(delta, 15.4 eps) <= Phi_ev(a) <= 2 delta + 16 eps.
- eps = d <= a_1/1.9252 <= Phi_ev/15.4, by (2) and (3) of the note.
- a log lambda_1 <= log N(a), and a log lambda_2 >= log N(2a) - log N_1(a;(2a)^3). So delta <= 8 log N(a) - log N(2a) + log N_1(a;(2a)^3). The last term is at most M(a,2a,2a,2a) <= 8M(a^4) by telescoping. Hence delta <= Phi_ev(a).

Consequences:
- (ES) at a implies Phi_ev(a) <= 1.8e-6 **at the same a**.
- Phi_ev(a) <= 1e-7 implies (ES) at the same a. Theorem N reaches this from 1/300 at 128D.
- Rows 737 (R4, R5) and 1161 (22) then make "Phi_ev(D) <= 1/300 at some D" equivalent to "one of the three seeds at some size", and at fixed coupling to the neutral one-cube test.
- The defect delta is common to all four ensembles: Phi_w(a) = 2 delta + 16 log(1+S_w) - log(1+S_w').

The record already gave the answer to test 3 for this criterion. `gap-skeleton-final.md` L608: "so this is a cleaner statement, not a weaker one." Row 737 L322: "It is not a weaker statement, and by Corollary R5 it cannot be."
The Z_2 example that shows strictness against Phi <= 1/100 is also on file and not credited: row 2281 T4 and its RESULT line ("strictly weaker in the class (deconfined Z_2 passes N and fails the full criterion)"), and row 737 section 4.8.

The real gain in constants: delta alone may be 1.7e-3 instead of 1e-7, eps alone 2.1e-4 instead of 1e-7.

### Error 3 (major). The new condition is a statement about flux sectors.

L18: "which says nothing about centre-flux sectors".
- The note's own Theorem D contradicts this: the hypothesis forces every one of the 63 twist ratios to be near 0 or near 1.
- On file, row 751 Theorem V and Corollary V1 (checked by row 753): up to thermal sums, "the deficit of one doubling is half the weight of the twelve heavy crossed sectors". `gap-skeleton-final.md` L608: "The flux information is in the vacuum-energy defect".
- Numerically almost all of Phi_ev is flux weight. In the exact 4D flux-tube model at Phi_ev = 1/300 the neutral thermal sum is eps = 6e-9 to 7e-9 (`models.txt`). In the exact 2D Ising model at K = 0.2, a = 8, Phi_ev = 3.4913e-4. The vacuum-energy defect gives 3.4912e-4 of it and the thermal sum 8.9e-9 (`ising_split.txt`).

Correct wording: "whose form contains no flux sector".

### Error 4 (moderate). The guide thresholds in 5.3 are in the wrong order.

L355-356: "I expect both to hold at large physical size, with thresholds reached at about D sqrt(sigma) = 2.8 (neutral) and 3.2 (full)."
A flux tube that wraps two *spatial* directions of frame j shifts the vacuum energy. It contributes to N_j with full weight, for three of the six planes. With w = weight of one wrapped plane and g = glueball term, a dilute gas gives Phi = 16(6w+g) and Phi_ev = 16(3w+g).
- With remembered SU(2) masses (3.78, 5.35 and 6.02 in units of sqrt(sigma)) and Nambu-Goto tubes: Phi_ev = 1/300 at 3.39, Phi = 1/100 at 3.30 (`guide_thresholds.txt`).
- At 2.8 the same gas has Phi_ev = 0.077, more than twenty times the threshold.
- Leaving the tubes out of N but not out of Z gives 2.90 and 3.30, close to the note's pair. That is probably what happened.
- So Phi <= 2 Phi_ev in this regime, and Phi_ev <= 1/300 forces Phi <= 1/150 < 1/100 **at the same D**. All 18 confining solvable cases in `old_vs_new.txt` behave this way (ratio between 1 and 2).

This is a guide, not a theorem. It changes the reading in L25-26 from "the practical gain is small" to "for a confining theory there is no gain in size".

### Error 5 (moderate). 3.3 does not follow as written.

L201-202: "It passes to any continuum limit of these correlation functions."
The bound in 3.2 is |F| |H| e^{-md} with sup norms. For a renormalised field or loop the sup norm diverges as a_n -> 0, so the bound becomes empty at fixed physical distance. It passes only for observables that stay uniformly bounded.
*Repair.* 3.2 gives, for each n, a spectral gap m_n >= 0.105 a_n/l (lattice units) on the space generated by the local functions of the class. By reflection positivity <theta F, F>(t+t_0) <= e^{-0.105 t/l} <theta F, F>(t_0) for the connected two-point function, t and t_0 physical. This involves only renormalised correlation functions at the fixed distance t_0. It passes to the limit if those stay bounded.

### Error 6 (moderate). Row 1161 is misdescribed.

L378-380: "They need the time side to be a small fraction of the spatial side".
- False for row 1161 as a whole. Its equation (26) "characterizes the local finite-volume seed using only neutral traces at aspect two" (its L11; check row 1162, S18: HOLDS). It uses two spatial sizes, b and 512b.
- It is also false for row 737, which works at aspects 1 and 2.
- The fractions 1/19, 1/46, 1/32, 1/76 are correct values of 1/K (recomputed), but K is measured against the period v_i. On the cube n^3 the period is n/2, so the time is n/(2K): 1/38 to 1/92, and 1/64 to 1/152.

### Error 7 (moderate). "Persistence of the case under doubling" is not new.

L381. Row 1161 (22) proves at fixed coupling that the couplings with a periodic seed at *some* size and those with an all-magnetic seed at *some* size are disjoint (check row 1162, S37: HOLDS). This covers all sizes, not only doublings. Row 737 Corollary R6 argued the same.

### Error 8 (moderate). "Superseded" is too strong.

L373: "Row 2281, section 9 (the contraction cannot run on the neutral trace): superseded by Theorem N."
Theorem N supersedes one sentence of that section. The section is about the aspect-two form W^0, a combination of neutral *thermal sums* only, and about (EV-STEP). Neither contains the vacuum-energy defect, and Theorem N needs it. Both stay open.

### Minor errors

- L424: "Data at aspect 1 only: cannot suffice". False by the note's own Theorem N, whose hypothesis reads only the cubes D^4 and (2D)^4. The old condition does the same.
- L422-423: "on file as Lemma TW of row 1468". Wrong row. Lemma TW of row 1468 is the exact carry of twisted masses under a block map. The statement used here is Lemma TW (b) of **row 1004**, `gap-outside-box-max.md` 6.3. (The wrong pointer is already in `gap-direction8-fable.md` L348.)
- L412: "the background-uniform form is refuted on file (rows 1139/1140)". Overstated. Check 1140: the explicit example needs a coupling of at least about 4.0e3, and "Background-uniform mixing at window couplings stays OPEN".
- L354: "the full criterion never applies". Shown only on the cubes of side 3 x 2^k.
- L360: "For every kappa the model has ... a positive transfer operator". Needs kappa >= 0. Also L363-364, "cannot give the hypothesis", is proved only for a size bounded uniformly in kappa. For a fixed finite kappa the absence of a seed at every size is marked "a BELIEF" in row 1004.
- L16: "gives a mass gap". The proved statement concerns limit states along the tori 2^k D, at fixed beta, in lattice units. In case (C) the bounds give a flux energy of at least m, not one growing with the side, so "confinement" in the title of section 4 is a label and no area law is shown.
- L60: "every character coefficient ... is positive" fails at beta = 0 (zero coefficients). Harmless; "nonnegative" is enough.

## 5. The U(1) and gapless-model test

- Theorem N and Theorem D hold for compact U(1), for the SU(2) adjoint-Higgs family (kappa >= 0), and for any cubic-symmetric model with inputs (T1)-(T4) and positive twisted partition functions. They are implications. They do not prove a gap for any gapless model.
- The conclusion is conditional on exactly one thing: Phi_ev(D) <= 1/300 at some D >= 3. For a gapless model the theorem, read backwards, says that Phi_ev(D) > 1/300 at every D.
- Photon number confirmed by hand: Casimir part 2 x 0.8375 = 1.675, thermal part 0.027, total 1.702, times 15 gives 25.5.
- So nothing in sections 2-4 distinguishes SU(2) from U(1). The note says this itself, correctly.

## 6. Counterexample attempts and numerics (all in `work/ref1`)

| Script | What it tests | Result |
|---|---|---|
| `src/labels.py` | every label formula of sections 2 and 4, exact, all labellings, written from the text | all true |
| `src/z2_4d.c` | real 4D Z_2 lattice gauge theory on small boxes (sides 1 to 3): brute force over all links against twisted transfer matrices in up to four frames, all 64 twists, 8 couplings | agreement 3e-15; Lemmas 1-3 and (6) hold; Proposition 5: 386 cases, ratio at most 0.49 (bound 2.16) |
| `src/models.py` | exactly solvable 4D models with positive twisted transfer operators in every frame, 70 digits | Proposition 5: 1288 cases, ratio at most 0.51; Theorem N: 400 boxes, no violation; Theorem D and corollary at Phi_ev = 1/300: all bounds hold; the identity of error 2 holds to 1e-68 |
| `src/adversary.py` | abstract spectra against Proposition 5 | no violation in 700000 trials; 2.1474 attained |
| `src/ising_split.py` | 2D Ising, 50 digits: split of the neutral defect | identity to 1e-47; Phi_ev is almost entirely vacuum-energy defect; Phi/Phi_ev tends to 2 in the disordered phase |
| `src/guide_thresholds.py`, `src/old_vs_new.py` | which criterion is reached first | the old one |
| `src/constants_ref.py` | every constant of sections 2-5 | all confirmed |

Author's scripts, re-run from copies: `algebra.py` all true; `constants.py` 268.116, 1/71, 1/271, 1/603; `z2gauge3d.c` 3.7e-14; `ising_hp.py` 0.498530. `ising_doubling.c` prints 5.10 and 0.656 at its default cutoff (rounding noise, as the note says). The quoted 0.50 and 0.33 appear with the cutoff argument 1e-5.
My first version of `z2_4d.c` read uninitialised entries and printed a negative a_i. I fixed that; the output on file is from the corrected run.

## 7. Not checked

- Theorem EV-L, (TM-tw) and Theorem S-w were read and their hypotheses matched. I did not re-prove them. (TM-tw) is confirmed numerically for Z_2 only.
- Row 737 was read closely, and its R4 is confirmed independently by the identity plus Theorem N. I did not re-check its R5 or row 1161 line by line; I rely on checks 744 and 1162.
- No search can prove that Theorem N is absent from the record. I searched the top-level `library/*.md` by text, plus the log; not every subfolder.
- The remembered glueball masses in error 4. The order of the two thresholds does not depend on them: for any w, g >= 0, Phi = 96w+16g <= 2(48w+16g) = 2 Phi_ev at leading order. The dilute-gas form itself is a guide, not a theorem.
- Section 7: the claims about the 2D O(n) papers, "0.04-0.06 at aspect 1" for twisted gluons, and the SU(N>=5) bulk transition.

## 8. Suggested replacement text

*Section 0, second paragraph:* "Row 737 (checked by row 744) already replaced the full partition function by two neutral numbers at one size, eps and delta <= 1e-7, equivalent to the three seeds. Here the two numbers are combined into one, Phi_ev = 2 delta + 16 log(1+eps) - log(1+eps'), which satisfies its own doubling law. The threshold improves from 1e-7 to 1/300. This is a sharper form of a criterion on file, not a weaker input."

*Section 0, corollary:* replace "says nothing about centre-flux sectors" by "contains no flux sector in its form; by row 751 its main part is a flux weight".

*Section 6, new:* "the contraction inequality for max_j log N_j; the constants 1/300 and 270; exclusion of the third pattern and O(Phi_ev) bounds for all 63 ratios in this setting."
