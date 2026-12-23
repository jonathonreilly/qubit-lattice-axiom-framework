# Referee 6: report on attack_as_given.md (frozen copy, 1310 lines)

23 December 2026. Line numbers are lines of `work/ref6/attack_as_given.md` ("L..."), or of `record/ym4d-fresh-attack-astra63/build.md` where that is said.
All verdicts below were written before I opened `work/ref1` to `work/ref5`. Looking at those files changed no verdict. The few edits made afterwards are listed in section 6.

## 1. The first step that does not hold

**None found.** I went through every statement marked PROVED, PROVED GIVEN or PROVED (as an implication) and redid each estimate that carries weight: two complete passes, a third over section 12 together with sections 713-724 of build.md, and a third over
sections 2, 3, 4, 7b, 7c, 8.2-8.8, 9, 10. No step fails.

This is a statement about the deductions in the file. Section 12 is PROVED GIVEN: it stands on the November 2026 release and on row 2453, which I did not check (section 5 below). The file says so itself, in the status line of section 12, in 12.2 and in 12.7.

The first *sentences* that do not hold are in section 0 and are not steps: L14 ("independent of each other", see 2.7) and L20 (the bounds on all 63 ratios as new, see 2.3). The error of most weight in the file is the credit statement L996, see 2.1.

## 2. All further errors and gaps, in order of weight

None of them touches a proof.

### 2.1 Section 12, L996: the statement about earlier sources is wrong as worded, and a credit is missing

L996 says: "Neither I nor referee 4 found an earlier statement of the lower bound in (c), in build.md, record/library, FINISH.md, ...". L992 names rows 862 and 2437 as places where bounds of this kind are listed as open.
It does not name the two files in record/library where this very statement is the target:

- `record/library/gap-skeleton-max.md` (row 669), B14, L289: "a mass gap and an area law, at weak coupling, with two infinite directions, uniformly in the cutoff"; nodes N3 and N4 (table near L460-472); L474: "N4 is a mass gap and (by N3) an area law for a four-dimensional SU(2) theory at weak coupling with
  two infinite directions, uniformly in the cutoff".
- `record/library/gap-skeleton-final.md` (row 676): T3(a) L84, T4 L85, S4 L183.

More important: **the argument of (S.2) in 12.4 is on file.** Lemma 5 of gap-skeleton-max.md (L297; also item P4 (b) there) says: a vortex free energy bounded for all long sides, together with a gap in the even sector that is uniform in the long side, gives F_e >= sigma L_3 L_4 with
sigma >= c F_0/L_0^2, L_0 = C' m^{-1} log(1/F_0). That is S^2 sigma >= c e^{-K}/(K+1)^2 of 12.4 in other words, with F_0 ~ e^{-K}: go to the box where the correction to the linear law is smaller than what one vortex costs. It is a sketch there and unchecked, and the vortex bound it uses is the bare one,
f_m <= 2b|S|, which is not uniform in the cutoff. So the words "uniformly in the cutoff" had no proof on file.

What is new in the document is therefore Proposition T (a vortex weight e^{-K} with K independent of the cutoff and of the long sides), and with it a proof of what was a target. The document cites row 669 (L454, L785, L809, L813) but never its Lemma 5, N3 or N4.
Referee 2 had already asked for this credit (see section 6 below).

*Repair.* Reword L996 ("the statement is a target in rows 669 and 676; we found no earlier proof"), and credit Lemma 5 of row 669 for the step from a vortex weight and a uniform gap to a tension: in "What was known", at 12.4, and in the row for section 12 in the table of section 0.

### 2.2 Section 12, L993: "vortex44.md (working notes, no check on file)" is wrong

`_astra-thread/research/mass-gap/ym4d-20261215/followup/vortexcheck44.md`, in the same folder, is a check of it: a same-family reading (its own words: "No independent verification or change in standing"). It found "no further failing step in VT44 §§1-6 on the supplied transfer normalization" and improves the exponent
D = (beta n^2/H^2) log(2H) to D_* = beta + n^2 log(2 min(n, sqrt beta)). Both bounds are at the bare coupling, so the point made in L992-994 (not uniform in the cutoff) stays right.

### 2.3 Section 0, L20: "Left as mine: ... the bounds on all 63 ratios" is too wide

Row 1161 (gap-solve9-astra62.md, L84-104; its check is row 1162) has two-sided bounds, linear in a small parameter, on all ratios: with eta = 2561 h <= 1/100 on the box (n,n,n,n/2), either all 64 ratios lie in [1 - 108 eta, 1] or every nontrivial one is at most 11 eta. What is new in Theorem D is that one number on one
cube, Phi_ev(D), controls them, with constants 3, 20, 2.7. The wording in section 4 (L262-264, "the direct derivation from Phi_ev and the O(Phi_ev) bounds on all 63 ratios") is right; the table in section 0 is not. *Repair:* "the bounds on all 63 ratios in terms of Phi_ev(D) alone".

### 2.4 Section 12.6, Step 5: a credit to the literature is missing

The idea that the cost of a twist is lowered by letting the flux spread over the two transverse directions is in T. G. Kovacs and E. T. Tomboulis, hep-lat/0002004 (Phys. Rev. Lett. 85 (2000) 704), text after eq. (2): the cost "may be lowered if there are configurations that contribute with finite measure in the
integral (2), and allow the flux introduced by the twist to spread in the two directions perpendicular to V". It is an idea there, without a bound. twist37.md (L94) and vortexcheck44.md (L76) cite it; the document cites twist37.md and vortex44.md but not this source.

### 2.5 Section 5.3, L394-399: delta is used without a definition

"max(delta, 15.4 eps) <= Phi_ev(a) <= 2 delta + 16 eps": delta is never defined in the file. It is row 737's a(8 e(a^3) - e((2a)^3)), e = log of the vacuum eigenvalue. With that definition the identity Phi_ev(a) = 2 delta + 16 log(1+eps) - log(1+eps') and both bounds are right.

### 2.6 Section 12.6, Step 5: chi' has two meanings

It is the derivative of the cutoff chi ("|chi'| <= C/rho") and also the name of the second cutoff ("let chi' = 0 for r <= .6 rho"). Harmless, but the reader has to guess.

### 2.7 Section 0, L14: "Sections 2 to 4, 8, 9 and 10 are independent of each other"

Not so for section 10. It is "a corollary of section 2" (its own heading, L928) and uses Proposition 5, (3) and the numbers of 2.7. The large-beta paragraph of section 9 (L916) uses the argument of Lemma W3. And Theorem S uses more of section 8 than "8.2 to 8.4": 12.3 (b) follows 8.6 (c), and 12.5 follows 8.7.
No circle arises. *Repair:* say which section uses which.

## 3. Verdict table

HOLDS means that I went through the argument myself. "Given" marks what is assumed.

| Statement | Line | Verdict | Reason |
|---|---|---|---|
| 2.2 Lemma 1 (domination) | 85 | HOLDS | frame j, then frame l; \|Tr(Pi C T^t)\| <= Tr(Pi T^t), Pi commutes with C and T |
| 2.3 Lemma 2 (crossing) | 97 | HOLDS | re-derived; also exact rational test with my own code (alg.py), all axis labellings |
| 2.4 Lemma 3 (weights) | 106 | HOLDS | s-th roots of mu^s <= Z_{0,0}(s) |
| 2.5 Lemma 4 (cap) | 118 | HOLDS | majorisation by (1,1,1,1,s) |
| 2.6 Proposition 5 | 127 | HOLDS | e^{1/36}-1 = .02817, d <= z/1.9252, 8/1.9252^2 = 2.1584 < 2.16 |
| 2.7 Theorem N | 152 | HOLDS | path bounds .00333, .00669, .01348, .02735 < 1/36; 2.16 x 124.128 = 268.12 < 270 |
| 2.7 "Other groups" | 175 | HOLDS | cap a^2 in place of 4; my threshold for a = 3 is 1/602.7 |
| 2.9 (i)-(iv), contraction for Theta | 193 | HOLDS | Pf = k.B in every frame, so Theta = sum_B Tr(P_B T_B^t) with coefficient 1 |
| 3.1 uniform neutral gap | 217 | HOLDS | log(1/.9) = .1054; 270 x 1.9252 = 519.8 |
| 3.2 gap in infinite volume | 228 | HOLDS given Theorem EV-L | hypotheses of EV-L(d) are met by L_i = 2^{i+1}D, n_i = 2^i D |
| 3.3 continuum reading | 235 | HOLDS as an implication | spectral measure without mass in (e^{-m},1) |
| 3.4 follows from the old condition | 248 | HOLDS | .01 -> .007 -> .00343 -> 8.24e-4 |
| 4 Theorem D, Steps 1-5 | 266 | HOLDS | h <= .779A, th <= .8144A (.783 s on the cube); four heavy weights; subgroup; (6), (7), (8); type C 3.23 s, 1.78 s, 2.59 s, 18.2 s; type Dc 2.57 s, 7.98 |
| 4 Corollary | 275 | HOLDS | 53.8 x 1.27e-4 < .0071 |
| 5.1 U(1) test | 383 | HOLDS | the hypothesis fails, by the massless Coulomb phase |
| 5.2 constants | 390 | HOLDS | no dependence on beta, D, cutoff |
| 5.3 comparison with (ES), Phi | 394 | HOLDS | after defining delta (2.5); the Z_2 example gives 15 log 8 = 31.2 and 30.98 > 30 |
| 5.4 extra adjoint field | 414 | HOLDS as stated | the finite-kappa belief is labelled as a belief |
| 7b \|Z^(S)\| <= Z^({P}) | 517 | HOLDS | frames a and b, the two axes of P |
| 7b identity for log Z(D) - fD^4 | 517 | HOLDS | telescoping; 1/1600 and 1/1500 right |
| 7c \|f(e)\| <= f(0) | 537 | HOLDS | nonnegative Fourier transform on F_2^3, axes 1, 2, 3 in turn |
| 8.2 (F1)-(F4) | 619 | HOLDS | both sectors; (F3) written out |
| 8.3 Lemma Z, Theorem W (a) | 652 | HOLDS | average over base sign fields; \|sinh J\| <= t cosh J |
| 8.4 Lemma W1 | 671 | HOLDS | 4.2077 < 4.21, 17.72 <= 18; 796 random symmetric models, no violation |
| 8.4 Lemma W2 | 680 | HOLDS | every integer M >= 2D; (W.1) from convexity of e |
| 8.5 Lemma W3 | 701 | HOLDS | four orbits, stabiliser {1,-1}, det(Delta)^{1/2-3/2}; Step 5 exchanges no limits |
| 8 Theorem W (b) | 736 | HOLDS | also for 3 <= M < 2D (finitely many M) |
| 8 Theorem W (c) | 742 | HOLDS | 4.2/18 = .2333 <= 1/4 |
| 8 Theorem W (d) | 749 | HOLDS | (1), (2) at bases (6D_k,3D_k), (6D_k,6D_k), (3D_k,M); case x < M/2 + a; clustering; reconstruction |
| 8.8 U(1) paragraph | 775 | HOLDS (rank 3\|L\|-3) | the rest is marked argued, and is right |
| 8.8 SU(N) paragraph | 787 | HOLDS | Z^j(x,y) = Z^j(y,x); t = 1 - e^{-2 beta n^2}; (N-2)t^{xy}; N^2 orbits, stabiliser Z_N |
| 8.8 Corollary W4 | 803 | HOLDS as an implication | log(40/18) = .7985 |
| 8.9 unequal thin sides | 815 | ARGUED, as marked | formulas re-derived: V'' = -(4/3)/n_2^3, 2.40, 3.64, 2.72 beta^{1/2}; not a theorem and not claimed as one |
| 9 Theorem E, (E1)-(E3) | 889 | HOLDS | iteration recomputed: .00792, .00690, .00480, .00194, l_3(48u) = .00282 (printed bounds are larger) |
| 9 "strictly weaker than OF", large beta | 889-926 | HOLDS | .00088, .0014, .011; (1/2) log 8 = 1.04 |
| 10 Proposition 10 | 935 | HOLDS | induction P_k; D_i p_i = 2p = D_j p_j |
| 11 critic142, first bound not proved by its text | 460, 965 | HOLDS | 14/3 in place of 4 for h < c |
| 12 Theorem S (a) | 1065 | HOLDS given (I1) | (S.1), Lemma W2 for every chi |
| 12 Theorem S (b) | 1067 | HOLDS given (I1) | (W.1) with x = L - S, y = L |
| 12 Theorem S (c), upper | 1071 | HOLDS given (I1) | B -> infinity first, then R |
| 12 Theorem S (c), lower | 1075 | HOLDS given (I1)-(I3) | (S.2) with Lambda = 2^{j+1}D <= C(K+1)S <= S B^{3/2} |
| 12 Theorem S (d) and its area law | 1089 | HOLDS given (I1)-(I3) | log-convexity of f, YY^* <= n, exchange of axes 0 and 3 |
| 12.1 "Which sizes" | 1014 | HOLDS | h' = h + i stays inside (2343) |
| 12.1 "What is left when the cutoff goes to zero" | 1030 | HOLDS | bounded sequences at fixed stage, h, s; no continuum theory claimed |
| 12.6 Lemma T1 | 1114 | HOLDS given (I1), (I2) | 2^-6 x 2^-1 x 2^-12 = 2^-19; log A <= 3 log n + 4 Phi(64,64) - Phi(128,128) + o(1) |
| 12.6 Lemma T2 | 1130 | HOLDS given (I1), (I3) | free action of a finite group, Borel transversal |
| 12.6 Lemma T3 (i), (ii) | 1137 | HOLDS given (I3) | folding, convexity over the reflected evaluations |
| 12.6 Lemma T4 | 1166 | HOLDS | own numerics (vortex6.py): SU(2), SU(3), both charges |
| 12.6 Lemma T5 | 1184 | HOLDS given (I3) | order of the constants; R_x vanishes on gradients; chi'_0 R_x(U) <= 1/4 |
| 12.6 Step 6, Proposition T | 1224, 1077 | HOLDS given (I1)-(I3) | K <= ell^2 B LL^C; changed links, counted exactly: 20 rho^2 m^2 at rho = 1, falling to 10.2 rho^2 m^2, so <= 32 rho^2 m^2 |
| 12.2 quotation of the inputs | 1034 | CORRECT | all line tags and contents checked in build.md; the inputs themselves NOT CHECKED |

**The three tests of BRIEF.txt** come out as the file says. Sections 2-4, 9, 10: they hold for U(1), where the hypothesis fails; constants do not depend on the cutoff; weaker conditions, by a constant factor in size, on the same crux. Section 8: U(1) fails at Lemma W3; fixed physical size not met. Section 12: U(1) fails at (I1)
(no twist-eaters, no gap at the starting box); fixed physical size met for small tori only; a new estimate, not an input for R^4.

**Nothing marked PROVED is only argued.** Section 0 and the headings do not claim more than is proved, apart from L20 (2.3) and the sentence "all are corrected" in L42 (section 6).

## 4. Overstatements, and wrong or missing credits

1. L996 (2.1): "no earlier statement" is wrong; the target and the deduction of the tension from vortex weight plus uniform gap are in row 669 (Lemma 5, N3, N4) and row 676 (T3(a), T4, S4).
2. L993 (2.2): vortex44.md has a check on file, vortexcheck44.md, with a better exponent.
3. L20 (2.3): bounds on all 63 ratios exist in row 1161 on another box shape.
4. 12.6 Step 5 (2.4): Kovacs and Tomboulis, hep-lat/0002004, for the idea of spreading the flux.

*Checked and right.* The credits to rows 671, 676, 678, 697, 698, 699, 705, 707, 731, 732, 737, 744, 862, 880, 1004, 1011, 1139/1140, 1161, 1195, 1533, 1592, 2080, 2206, 2245, 2281, 2297, 2431, 2432, 2434, 2437, 2453, 2458, 2463, 2469, 2471 (26,012 of 37,657 files). Misumi, arXiv:2612.00849, Theorems 1 and 2 and the
sentence "vanishes along the continuum scaling at fixed L" (read in the paper); Kanazawa, arXiv:0808.3442, Theorem 2 (read in the paper). The sentence quoted from section 659 of build.md is at L37381 there (with the word "also").

*Is there an earlier lower bound on the tension or on a twist weight in build.md?* No. Sections 662-664 treat flux around the short circles only. Sections 780-785 treat two untwisted short circles, without a twist in the (1,2) or (0,3) plane, and the flux levels there go to zero. L37192 and L37286 give upper bounds only for w not 1.
Section 659 says itself that flux along the long circle is not bounded.

*Is there an earlier contraction for the neutral traces N_j with a maximum over the axes?* I found none. cmtej-neutralprop.md, L98, says that the contraction cannot run on the neutral trace, as the document reports.

*8.9, L868-870* (no statement on unequal circles without a stabilising term in the two papers named): right for the parts I read. arXiv:2405.13696 has an asymmetric torus in section 4, but with a centre-stabilised holonomy. arXiv:2505.10396 has square tori only (first 100,000 characters read).

*On the web* I found no rigorous lower bound on the tension on R^2 x T^2 that is uniform in the cutoff. Some unrefereed preprints claim far more (for example arXiv:2606.19362); I did not examine them. These are text searches, not a guarantee.

## 5. What I did not check

- The November 2026 release and its Lean files, and the edits behind Lemmas 198, 410, 1072, 1103 of row 2453 (read as prose only). This is what the file calls its most exposed input, and I agree with that label.
- The proofs in build.md. I read sections 613-615, 624-625, 629-639, 644-646, 653-664, 711-725, 767-768, 780-785, to compare the quotations and to look for earlier results, not as a referee.
- Theorem EV-L of row 731 (used in 3.2), Theorem OF of row 2431 (used in 9), and Theorem 36 of row 2463: used as cited, apart from the thresholds 1/16.8 and 1/84.8, which I recomputed.
- The author's Monte Carlo data and scripts, the numbers marked GUIDE, the last column ("Side") of the second table in section 0.
- The proofs in Misumi's paper; Tomboulis and Yaffe 1985; section 3 of critic141; the full text of orientation141. vortex44.md and vortexcheck44.md were read, not checked line by line.
- Most of the literature quoted in 8.9.

## Own scripts (all in work/ref6)

- `num2.py`: constants of section 2, thresholds for a = 2, 3.
- `num8.py`: s_oo(3n;6n) (.00976 at n = 2 to .00171 at n = 24), n omega_n, V''(pi/2).
- `num9.py`: iteration of Theorem E, "strictly weaker" paragraph, thresholds of Theorem 36.
- `alg.py`: exact rational test of Lemma 2, (5)-(8) and the two-plane average, all axis labellings: all identities true.
- `doubling6.py`: 796 random symmetric models with s_0 <= 1/40: no violation of W1 or W2.
- `vortex6.py` (arguments n k rho m seed): own construction of the vortex of T4 and T5 on a tube, from a field U with fluctuations and its smoothing F, scaled so that rho^2 eta = 1. rho^2 times the largest plaquette distance of F^v:

  | group, w, m | rho | value |
  |---|---|---|
  | SU(2), -1, m = rho | 9, 12, 15 | 45.3, 47.2, 49.2 |
  | SU(2), -1, m = 2 rho | 6, 9, 11 | 26.1, 41.4, 42.1 |
  | SU(3), e^{2 pi i/3}, m = rho | 6, 9, 12 | 23.7, 32.0, 34.8 |
  | SU(3), e^{4 pi i/3}, m = rho | 6, 9, 12 | 24.5, 33.5, 35.6 |

  The series level off, as the lemma says; three values of rho each do not prove it, the hand proof does. V = U for r >= .9 rho to 1e-13. The plaquettes of V over p are within .015 of w (and far from w^{-1} for SU(3), so the orientation of the cut is right). With fluctuations the plaquettes of V away from p
  are not larger than those of U. delta_n of Lemma T4 comes out between .57 and .70. Largest memory measured: 1.5 GB, one process at a time.

## 6. Comparison with work/ref1 to ref5 (opened only after sections 1 to 5 were written)

*Mathematics.* No disagreement. Referees 1 to 4 find the same statements to hold that I find to hold, and referee 5 found no failing step in sections 609-659 of build.md, which I did not check. The steps that the first four found wrong in earlier versions (sup norms in 3.3; the exponent for U(1); the term (N-2) t^{xy};
kappa_1 for kappa_chi in 12.5) are right in this version. Our numbers agree where they overlap: 4.2077; 268.12; 3.225 s, 1.775 s, 2.565 s, 7.976; .007916, .006896, .004798, .001935, .002815; .0098 and .00168; 1/84.8 and 1/16.83; 20 rho^2 m^2 falling to 10.2 rho^2 m^2 changed links.

*Section 13* reports the five reports correctly, as far as I compared it. One sentence in section 0 is too strong: L42, "all are corrected". **Referee 2 had asked for the credit that 2.1 above is about**: section 3, item 11 of work/ref2/report.md ("rows 669 Lemmas 4 and 5, 676 T3(b), 859 Stage 1a for 8.6"), and in its notes
"Lemma 5 (L297) = the string-tension argument, conditional on an even gap uniform in L_4". Row 676 T3(b) was added. Rows 669 Lemma 5 and 859 were not. The argument in 8.6 for which it was asked has since been replaced by Lemma Z, so section 8 no longer needs it. But 12.4 uses the argument of Lemma 5 again, without the credit.
So L996 is at odds with referee 2's report.

*vortex44.md (2.2).* Referee 4 wrote "without an independent check", which is compatible with the same-family reading in vortexcheck44.md. The document turned this into "no check on file". Referee 4 also gave the better exponent, beta + n^2 log(2 min(n, sqrt beta)); the document prints only the older one.

*New in this report, not in the other five:* 2.2 (the file vortexcheck44.md), 2.3 (row 1161 for the bounds on all ratios), 2.4 (Kovacs and Tomboulis), 2.5, 2.6, 2.7, and the observation that (S.2) is Lemma 5 of row 669.

*Edits made to sections 1 to 5 after opening those files.* No verdict changed. (i) The number of changed links in Step 6: I had written the crude bound 20.4 rho^2 m^2 (eight links per site); referee 4's figure made me count exactly. (ii) In 2.1 the mention of L992 and the sentence on referee 2. (iii) Item 2.7 and the wording of
section 1 that goes with it; I found it on a last reading of section 0, it is not in the other reports. (iv) The larger radii in the table for vortex6.py.
