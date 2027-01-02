# Referee 2 report on attack.md: section 0, 5.4 (last paragraph), 7b (two items), sections 8, 9, 10

Date: 2026-12-22. Line numbers are those of attack.md as it stood during the review (774 lines, MD5 b1f2f507208f94e9977db06b951c91a8). I changed no file outside work/ref2.
Method: I derived every step by hand before comparing with the text, then ran my own scripts, then searched the record and the web.
"On file" means inside this folder. "Checked" means checked by me unless another check is named.

## 1. Result

**No step fails in the proofs of Theorem W, Theorem E, Proposition 10 or Corollary W4.** I tried to break them by hand and by machine and could not.

**The novelty claims fail.** The infinite-volume content of Theorem W is in a preprint of 1 December 2026 that the record itself lists (arXiv:2612.00849), and the same trace,
the same interpolation inequality and the same uniform gap are written out in row 2453 (labelled PROVED there, no second check found). Theorem E and Proposition 10 are on file with better constants for large boxes (row 2463; `_astra-thread`).

| Question | Verdict |
|---|---|
| 1. Section 8.2 | HOLDS |
| 2. Lemmas W1, W2 | HOLDS, every constant |
| 3. Lemma W3 | HOLDS, n = 2 included |
| 4. 8.5, 8.6, 8.7 | HOLDS. 8.6 can be replaced by a three-line bound that needs no hypothesis |
| 5. 8.8 and section 0 | HOLDS AFTER CORRECTION (U(1) exponent; several overstatements) |
| 6. Section 9 | HOLDS AFTER CORRECTION (one missing line in the strictness paragraph) |
| 7. Section 10 | HOLDS |
| 8. Novelty and credit | FAILS for the claims of novelty; the descriptions of the cited rows are right, one section number is wrong |
| 7b, flux classes | HOLDS |
| 7b, variational form | HOLDS AFTER CORRECTION (1/1500 -> 1/1600 if one fixed box is meant) |
| 5.4, last paragraph | computation HOLDS; the conclusion does not follow as worded |

## 2. The first step that does not follow

- In file order: **5.4, L392-393**, "does not exclude a Coulomb phase either". That the model with the hidden field has a Coulomb phase at some large finite kappa, kappa' is a belief, as the
  author says of the same model at L385. What follows is only: these structural facts cannot give the hypothesis at a size bounded uniformly in kappa, kappa'. Not load-bearing.
- In sections 8-10: **8.8, L671-672**, "Each of these four zero modes multiplies Z by beta^{1/2}, so a(D;2D) grows like 2 log beta". False; the growth is (3/2) log beta. Not load-bearing.
- In the proofs of the theorems: **none found.**

## 3. Corrections

1. **L671-672 (8.8, U(1)).** The kernel of the curl has dimension |L| + 3, not |L| + 4: the gauge directions have rank |L| - 1, because constant gauge transformations act trivially, and the four constant fields
   add 4. So Z ~ beta^{-(3|L|-3)/2} and a(D;2D) = 2 log Z(D) - log Z(2D) ~ (3/2) log beta. Checked by rank on three 4D boxes and against an exact 2D analogue (`r2_u1.py`). The conclusion s -> infinity stands.
   (Section 9, L736, uses the right count. On file: library/prior/outside-port-2026-12-12.md L154, L286.)
2. **L731 (section 9, strictness).** 2s - 2s^2 <= 1/100 also allows s >= .99495. Add: l_3(D) >= log(1+s) since s(2D) <= s(D), so s <= .01005 and the small root applies.
3. **L689 (8.8).** "a(D;2D) is a combination of two partition functions": it is a combination of two values of G, that is, of four partition functions (each G needs the second twist).
4. **L676 (8.8) and L413 (section 6).** The string-tension item of row 862 is in 7.4 of gap-pe-max.md (L676-681 there), not 7.3. 7.3 has (A1-all) and (B-all).
5. **L675 ("closes (B-all)").** (B-all) speaks of the limiting Gibbs state. W(iii) is a limsup over square tori. Add one line: changing one side of the base by a factor at most 3/2
   changes <F> by no more than the purity defects s and O/G of 8.7, which are exponentially small in the side, so the limit exists; or write "every limit point". If the distance is measured in l^1 the rate halves.
6. **L529 (W(ii)).** sigma and M_* as constructed in 8.6 depend on eps too, through D. Harmless; with the bound of section 5 below they do not.
7. **L687.** The limit of s_oo(3n;6n) is .00168, not "about 0.0018" (that is n = 12); the factor goes up to 14.9.
8. **L490 (7b).** log Z(D) - f D^4 <= 1/1500 gives Phi(2^k D) <= 1/100 for some k, and k is not bounded by it. For Phi(D) <= 1/100 at D itself, which is what the brief needs, take 1/1600.
9. **L392-393 (5.4).** Reword as in section 2.
10. **L416-418 and L702-703 ("New here").** Remove, or restrict as in section 6.
11. **L410-413 (credit for section 8).** Add arXiv:2612.00849; row 2453 (build.md sections 653-664); row 737, Remark R8 (iii); row 1004, Lemma TW (c); rows 669 Lemmas 4 and 5, 676 T3(b), 859 Stage 1a for 8.6.
12. **L414 and L745-747 (credit for sections 9, 10).** Add row 2463 Theorem 36, and `_astra-thread/.../followup/orientation141.md`, `critic141.md`, `critic142.md`.

## 4. Overstatements

1. **L16, L503-508, L675-677:** Theorem W is measured against row 862 only. See section 6: the infinite-volume gap, clustering and tension were posted three weeks earlier, and row 2453 claims the uniform gap.
2. **L14-15 and L503-504:** "a gap that is uniform in the size of the two long directions" lacks "on C = +1" (no electric flux along the long circle). On the whole gauge-invariant space it is false: row 862 (A3) has an H_- level
   within 3(2M eps_1)^{1/2} of the vacuum for M <= M_1(n, beta). Theorem W itself states this correctly.
3. **L15, "with a positive string tension":** in this geometry it is a soft two-dimensional fact, true for every n, every beta > 0, with or without the twist, and for U(1) (section 5). It is not evidence of anything about SU(2).
4. **L19-20, "Corollary W4 reduces the continuum gap to a statement about one small box":** W4 covers only H_+, so the gap seen by clustering in infinite volume. It says nothing uniform about the tension. Existence of the
   continuum limit is a separate matter. And row 2453 (2406) claims that very input at fixed small physical size from the public construction (labelled PROVED there, not checked by anyone I could find).
5. **L21-25, "What is proved, in order of interest", items 2 and 3:** Proposition 10 and Theorem E are weaker than statements on file once the box is large (section 6).
6. **L392-393 (5.4)** and **L675 ("closes (B-all)")**, see section 3.

Not overstated, and right: "not proved on R^4", "the crux is not moved" (L8-9), "it does not count at a fixed physical size" (L18-19, L510-511, L673-674), "a gain in constants only" (L25, L698), "It is a restatement" (L492), L691-692.

## 5. The mathematics, question by question

**Q1, section 8.2.** T_y = (M_V P K^{1/2})(K^{1/2} P M_V) >= 0: P and K commute because k is a class function, k has nonnegative character coefficients, P^2 = P. The kernel is continuous and strictly positive, so trace class
and simple top. C commutes with M_V (0 or 2 flipped links per slice plaquette, also for n = 2, where the two links between a pair of sites are different links), with K and with P. The top vector is positive, so C-even.
Inserting C at one time flips the (3,4)-plaquettes at x_4 = 0 of one time step, for all (x_1,x_2): this is the second twist. Both partition functions are symmetric in (x,y) (exchange axes 3, 4; the orientation changes, tr U^{-1} = tr U).
So G is Tr over C = +1 in both frames. (a), (b), (c) re-derived; (c) term by term.

**Q2, W1 and W2.** W1: ((1+s)^4 e^{2s^2} - 1)/s = 4.2078 at 1/40 < 4.21; 4.21^2 = 17.73 < 18; 18/40 = .45. W2: convexity of e, existence of l (finite because S <= 2 per plaquette and 6n^2xy plaquettes, so
G >= (1/2)e^{-12 beta n^2 xy}), kappa >= 0 convex with kappa(y)/y -> 0 so nonincreasing, (W.1), the power-mean step, (1+s)^4 - 1 <= 4.1525 s at 1/40 < 4.2. All right.
Machine test (`r2_w1w2.py`): 700 random positive spin models with exact spectra and s_0 <= 1/40, and 10697 area-law families: no violation. Largest ratios: s(D;4D)/s_0 = 2.02 (bound 4.21), s_1/s_0^2 = .515 (18), s(D;M)/s_0 = 1.77 (4.2); smallest gap/bound = 1.18.

**Q3, W3.** Zero set: S = 0 forces every sigma_p U_p = 1. A spanning tree gives four holonomies with P_1P_2 = -P_2P_1 and the rest commuting, so P_3, P_4 = +-1: exactly four gauge orbits, stabiliser {1,-1}, for all fields, not only constant ones.
Hessian (1/4)D_1^*D_1; D_1^*D_1 + D_0D_0^* = Delta with Delta >= 4 sin^2(pi/(2n)) in every colour, so ker D_1 = ran D_0; det'(D_1^*D_1) = det(Delta)^3. Laplace: 4 orbits, 1/2 for the stabiliser, det(Delta)^{1/2} for the orbit volume, det(Delta)^{-3/2}
for the Gaussian: 2 e^{c|L|}/det(Delta). Steps 4 and 5 right; Step 5 uses the first claim at x and 2x for each fixed x and then all x, as it should.
Tests: `r2_hessian.py` (own second derivatives of the real action at all four V_ab; (n;x,y) = (2;3,3), (2;3,4), (3;3,3)): gradient 0, exactly 3|L| zero modes, spectrum Delta/4 three times to 2e-14, determinant identity to 1e-8.
`r2_zeroset.py`: 63 of 64 random starts reached S = 0, and at each end point P_1, P_2 are orthogonal and traceless and P_3, P_4 = +-1; with both twists the least action found is 6.96. `r2_norm2d.py`: exact 2D twisted torus against the Laplace value: ratio 1.0013 at beta = 400, so the volume,
the factor 1/2 and the power of beta are right.
`r2_mc.c` with `r2_mceval2.py`, `r2_mceval3.py`: Monte Carlo of the real 4D theory with the (1,2) twist at n = 2. The integral over all beta of <S>_{2x,y} - 2<S>_{x,y} must equal log 2 + a_oo(x;y), where log 2 = log(4 orbits x 1/2).
Found: (x,y) = (2,2): 3.116 +- .013 against 3.1073; (3,3): 1.286 +- .019 against 1.2842. So the prefactor 2 comes out as 2.02 +- .03 and 2.00 +- .04. (My first grid gave .892 for (3,3). It had two points on a bump of width about .35 near beta = 2.15.
The number quoted uses 35 points; the last ten moved the integral by .006.)

**Q4, 8.5-8.7.** Order of choices: n, eps, then D(n, eps), then beta_0(n, eps) (finitely many boxes), then for each beta the scales j, k and sigma, M_*. Every integer M >= 2D by W2, the finitely many M in [3, 2D) one by one with x = x(M). r >= e^{-2 beta n^2} for every base size
(n^2 plaquettes, factor at least e^{-2 beta} each). Recursion: 4w_k - 4 log(1+s_k) - 2 log(1+s_k^2) >= 4w_k - 5s_k, and w - (5/3)s grows by 4 per step because s decreases. General M: right. 8.7: |F^| <= |F| T^a pointwise, so ||F^|| <= |F|; F^ and H^ commute with C because the
supports do not wind around direction 4 and F, H are gauge invariant; ||R||_1 <= s(D_k;M) + O(D_k,M)/mu_0^{D_k} -> 0; separation in direction 4 by symmetry of the square torus. All right.

*A direct bound that replaces 8.6.* For zeta in {+-1}^{Z/M} let C_zeta multiply U_4(x) by zeta(x_4). It commutes with M_V, and on gauge-invariant functions it depends only on prod zeta. For g in H_-, T g = T_- g with
T_-(U,U') = avg_zeta (prod zeta) T(U, C_zeta U'). Under the integral over the direction-3 links zeta enters only through prod_{x_4} exp(beta zeta(x_4) A(x_4)), A(x_4) = the sum over the n^2 fibre sites of (1/2) tr of the (3,4)-plaquette, |A| <= n^2.
The average is prod sinh(beta A), and |sinh(beta A)| <= tanh(beta n^2) cosh(beta A). So |T_-| <= tanh(beta n^2)^M times the kernel of T(1+C)/2, and

    || T_M on H_- || <= tanh(beta n^2)^M mu_0(M)   for every M >= 1, n >= 1, beta > 0.

No twist, no smallness of s, no gap is used, and U(1) is included. So (ii) holds with sigma = -log tanh(beta n^2) >= 2e^{-2 beta n^2} and M_* = omega_n/sigma. Test: `r2_minus.py` (exact 3D Z_2 transfer matrices; equality at n = 1).
On file as a remark: gap-skeleton-final.md L84, T3(b) (row 676). The same constant tanh(beta N^2) per plaquette is the area law in Theorem 1 of arXiv:2612.00849.

**Q5, 8.8.** U(1): 8.2, 8.3, 8.6, 8.7 do go through with {1,-1}, and W3 Steps 1-2 are where it stops. Exponent wrong (section 3, item 1). W4 is a correct implication: log(40/18) = .7985 per K s. The example G = q^x + q^y is right
(at slice side y: eigenvalue q once and eigenvalue 1 with multiplicity q^y; symmetric; gap log q at every y; s(D;2D) = q^{2D}/q^D = q^D). The SU(N) remark (L680-681) is right: N^2 orbits / stabiliser N / average over N = 1; least momentum 2pi/(Nn); the average over all N twists
is symmetric because exchanging the axes sends the twist k to -k.

**Q6, section 9.** (E1)-(E3) right; (E3) checked term by term; the slices are y_k again up to a permutation; the iteration is monotone. certE.py read and rerun: l <= .008030, .007255, .005530, .002756, l_3(48u) <= .005124, as rounded in the text.
My own interval arithmetic (`r2_exactE.py`) gives .007916, .006896, .004798, .001935, .002815; every b_k <= .0859 < (1/2) log 2; the fixed point of the step is 1/116.5, so 1/120 is inside. Theorem OF (row 2431, cmtew-crux-fable-5-2.md 2.1; check row 2434) reads
Phi_2(2D) <= 68 l_3(D)^2 for l_3(D) <= 1/100, D >= 3, so the landing is right: 68 (.0052)^2 = .0018. Strictness: right after the added line; .00506^{4/3} = .00087, 2 log(1+1/180) - log(1+1/180^2) = .01105. Large beta: for each of the seven twists the zero set is four
nondegenerate orbits, Z^0 >= c beta^{-(9|L|-3)/2} (transverse dimension 9|L| - 3), so s >= 7 and l >= (1/2) log 8 = 1.0397 in the limit. modelsE.py rerun: 52 applicable cases, no violation.

**Q7, section 10.** a_i(D_j q) <= 2a_i(q) + a_j(D_i q); D_i p_i = 2p = D_j p_j, so the last term is a_j(D_j D_R p_j) and Proposition 5 applies with P_k for (j,R); b_3 = .02735 < 1/36; the final sum is 268.1 l^2 < 270 l^2. On a cube the four hypotheses are one number. Right.

**7b, flux classes.** In frame a, Z^(S) = (1/8) sum_B +- Tr(P_chi T_B^t), at most the same sum without signs, which is Z^ of the planes of S containing a. Twice gives {P}. Right. Test: exact 3D Z_2 tori, all 8 twists (`r2_flux.py`).

**5.4, last paragraph.** (1/2) tr(W U W'^{-1} U^{-1}) = phi . Ad(U) phi' for W = i phi.sigma: right. The face attached along the loop twice with sign -1 does favour W^2 = -1. The conclusion: section 2.

## 6. Novelty and credit

**Theorem W.**
1. **arXiv:2612.00849v1 (T. Misumi, 1 December 2026)**, "Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on R^2 x T^2 with 't Hooft flux". Same action, same twist, fixed N >= 2 sites in the compact directions. Theorem 1: for small bare coupling, infinite-volume
   vacuum (limit of open rectangles), clustering at a rate independent of the base volume, area law |<tr U(C)/2>| <= tanh(beta N^2)^{A(C)}. Theorem 2: gap -> omega_0 = 2 arcsinh(sin(pi/(2N))), neutral gap -> 2 omega_0. This is the infinite-volume content of Theorem W, by a convergent expansion.
   It is in the record: library/prior/arxiv-scan-2026-12-02-luna.md L27-33 (first on the shortlist), ym4d-fresh-attack-astra63/plan.md L158, L785, and five notes in _astra-thread. attack.md does not mention it.
2. **Row 2453, record/ym4d-fresh-attack-astra63/build.md sections 653-664 (L37110 ff.), labelled PROVED there.** (2385), Lemma 1123: the average over the second twist "is ... the trace with projection to the invariant subspace for that cut. The latter trace is symmetric on interchanging lengths 0 and 3. The largest eigenvalue is
   unchanged by the projection and is simple at finite mesh" = G(x,y), for SU(n). Lemma 1124 = Steps 1 and 4 of W3; Lemma 1125 = Step 3; Lemma 1129 = the mode sum; (2399) = the interpolation of W2; **Theorem 1130 = the gap on the projected sector for every integer long length L >= 2R_0 S, "no upper limit", with clustering.**
   Theorem 1133: sharp value uniformly in L. (2406): the same at fixed small physical compact lengths. Differences: its compact side grows at least like a power of log B, so fixed n with beta -> infinity is not literally a case of it; it says nothing on the C = -1 sector. Pointers inside library/: cube-attack-2567-carbon.md L14 (row 2473). I found no
   check by another provider, and I did not verify it.
3. **Row 737, gap-means-max.md L278, Remark R8 (iii) (argued):** the average over an isotropic group with the fibre twist on "is symmetric in (a, b) and is a trace of powers; so Lemma K and Corollary S2 hold for it", and this gives "a finite criterion for the gap of the twisted thin torus in its two long directions". With Lambda = {m_3 = m_4 = 0} this is G(x,y).
   L126-130 (Route 2) names the weak-coupling input. Row 1195 (gap-mini-solve-f-fable.md L57) has the same plan. Row 1004, Lemma TW (c), checked in row 1008: the engine runs in the two long directions.
4. Lemma W1 is Corollary S2 of row 697 (there with threshold 1/20). Lemma W2 is Lemma E' of row 699 (credited). 8.6: rows 669 (Lemmas 4, 5), 859 (r >= e^{-2 beta n^2}), 676 T3(b).
5. *What I did not find anywhere:* one transfer operator on a periodic base circle, at fixed n, with a gap on H_+ for **every** finite side M >= 3 and all beta >= beta_0(n), proved without an expansion in one page. That is a fair claim for Theorem W: a short self-contained proof, and finite periodic bases.

*Does Theorem W settle what row 862 left open?* As mathematics yes: (A1-all) by (i), with odd M and a better rate but no explicit beta_0; (B-all) after the line in section 3, item 5; the tension by (ii) or, better, by the direct bound. As a matter of record these items were settled or claimed before.

**Theorem E.** record/ym4d-method-transfer-1214-astra63/transfer.md L4699-4801, **Theorem 36, "A larger one-box entrance"** (row 2463, labelled PROVED): any rational ratio r > 1, D = log Z(T,b^3) - (1/r) log Z(b^4), b = rT. In the units of Theorem E (l = rD) its threshold at r = 3/2 is .01179 = 1/84.8 against 1/120, in trace form 1/126.7 against
1/180; at r = 2 it is 1/18 against 1/100. It needs T above an absolute constant. I re-derived its main estimates (309)-(312); they hold. In the author's own GUIDE it needs side 3.45/sqrt(sigma) against 3.54. What stays with Theorem E: explicit validity from u >= 2, and a different proof (Grover's identity with unequal ratios).

**Proposition 10.** `_astra-thread/research/mass-gap/ym4d-20261215/followup/`, 21 December: orientation141.md, critic142.md (1), critic141.md section 2 (their status line: working argument, independent verification open). Same boxes M x (2M)^3 and (2M)^4, B and C = the averages over the eight electric twists with the short or a long axis as time, A the average on (2M)^4,
r = BC/A - 1. For M >= 64, r <= 1/122 gives a neutral gap >= .055/M on every cube of side >= 2M (r <= 1/108 for M >= 1024). The hypothesis of Proposition 10 implies r <= .0034. I re-derived the two bounds this uses; they hold (`r2_cr141.py`). What stays with Proposition 10: every D >= 3, and one page.
(Aside: the first bound of critic142.md (1), D - 1 <= 4r + 24r^2, is not proved by the text there. Its last step fails when h < c. It is not needed for the above.)

**The author's descriptions of rows** 669, 678, 679/695, 697, 699, 705/707, 737, 842/856, 862/880, 1592, 2431/2434 agree with the files. One wrong section number (section 3, item 4).
The remark in 5.4 on hiding the field in links: I found no earlier hit either.

## 7. Files

In work/ref2/: r2_hessian.py, r2_zeroset.py, r2_u1.py, r2_w1w2.py, r2_exactE.py, r2_modes.py, r2_norm2d.py, r2_minus.py, r2_flux.py, r2_mc.c with r2_mcplan.py, r2_mcplan2.py, r2_mceval.py, r2_mceval2.py, r2_mceval3.py, r2_thm36.py, r2_thm36_guide.py, r2_cr141.py; author_copies/ (copies of the author's scripts); out/ (all outputs).

## 8. Not checked

- The proofs in arXiv:2612.00849 (I read the abstract and the statements of Theorems 1 and 2 through a fetch tool, which saw the first third of the paper).
- The proofs in build.md sections 653-664 (read, not verified). The discretisation and landing paragraph of Theorem 36 (read only).
- Sections 2-4 of attack.md, taken as given; Proposition 5 and 2.7 used as stated.
- The size of beta_0(n, eps): no number is claimed and none was sought.
- Grover's paper itself. The Lean check of the doubling step.
- The record beyond text searches with many terms (FINISH.md, library/, the thread folders, _astra-thread). Something under other names can have been missed.
- work/pass3 and work/pass4 (drafts that appeared during the review, including attack_new.md): not read. This report is about attack.md with MD5 b1f2f507208f94e9977db06b951c91a8.
- The guide numbers in 9 beyond rerunning the author's script (the masses in it are remembered values, as the author says).

---

# Appendix: running notes, in the order written

Kept so that nothing is lost. Where they differ from the report above, the report counts.

Method: I derived every step by hand first, then compared with the text, then ran independent scripts (in this directory).

## Running notes

### Hand derivations done (before comparison with the text)
- 8.2: T_y >= 0, trace class, simple top, C-even vacuum: re-derived, OK. Trace formulas, sign position, symmetry, facts (a),(b),(c): OK.
- W1, W2: every inequality and constant re-derived, OK (4.2077 < 4.21; 4.21^2 = 17.72 < 18; 4.1525 < 4.2).
- W3: orbits, stabiliser, Hessian, det identity, factor 2, powers of beta: re-derived, OK. Steps 4, 5 OK.
- 8.5, 8.6, 8.7: re-derived, OK (details below).
- 8.8: "2 log beta" for U(1) is WRONG: rank of ker(curl) is |L|-1+4 (constant gauge transformations act trivially), so Z ~ beta^{-(3|L|-3)/2}
  and a(D;2D) ~ (3/2) log beta. (Section 9 uses the correct count -3/2 for SU(2).)
- Section 9: (E1)-(E3), slices, iteration: re-derived, OK. Section 10: re-derived, OK. 7b flux classes: OK.

### Record search, first findings (credit)
- Row 737 gap-means-max.md L278 Remark R8 (iii) (argued): W_Lambda(a,b) = sum over an isotropic group of sector sums with the fibre twist
  k_34=1 and chi_2=0 "is symmetric in (a,b) and is a trace of powers; so Lemma K and Corollary S2 hold for it ... This is a finite criterion for the
  gap of the twisted thin torus in its two long directions, at a fixed fibre." With Lambda = {m_3=m_4=0} this is exactly G(x,y) of 8.2.
  Same file L126-130, Route 2: "Remark R8 written line by line, then (ES_tw) for beta >= beta_0(s) at one base size, from the chart (CH)" = the plan of Theorem W.
- Row 1004 gap-outside-box-max.md L319, Lemma TW (c) + Reading L324 + check gap-outside-box-check.md L276ff (HOLDS): the engine runs in the two long directions of the twisted thin torus.
- Row 697 gap-crux-restate.md L205 Corollary S2 = Lemma W1 (threshold 1/20, constant 19); Lemma E' (row 699) = Lemma W2.
- Row 859 gap-brainstorm-max.md L652 Stage 1a (PROVED): 0 <= -log r(n,M) <= 2 beta n^2 = the input of 8.6.

### Findings added in the second session (saved before the numerics)
- 8.8 U(1): first step that does not follow so far (not load-bearing): "four zero modes each beta^{1/2}, so 2 log beta" -> (3/2) log beta.
- 8.8 wording: "a(D;2D) is a combination of two partition functions": two values of G, i.e. four partition functions.
- 0 item 1: "a gap that is uniform in the size of the two long directions" lacks the qualifier C=+1. On the full gauge-invariant space it is
  false uniformly in M (row 862 (A3): an H_- level within 3(2M eps_1)^{1/2} of the vacuum for M<=M_1); the full gap holds for M>=M_*(n,beta) only.
- "closes (B-all)": W(iii) is a limsup bound; (B-all) speaks of the limiting Gibbs state. Existence of the limit is not stated or shown. It follows
  easily by the same purity defects (state differences along M -> M' <= 3M/2 are bounded by exponentially small terms). l^1 distance halves the rate.
- "string-tension item of row 862 (its section 7.3)" is in 7.4 of gap-pe-max.md.
- 7b variational: 1/1500 = (1/100) sum_k 16^{-k-1} gives only SOME 2^k D with Phi <= 1/100 (pigeonhole); at D itself one needs 1/1600.
- Section 9 strictness: small root of 2s-2s^2 <= 1/100 needs the exclusion of the large root (one line: l_3 >= log(1+s) so s <= .01005).
- 5.4 last paragraph: computation right; "does not exclude a Coulomb phase" needs the caveat of the paragraph above it (finite-kappa Coulomb phase is belief).
- Credit, 8.6: row 669 gap-skeleton-max.md Lemma 4 (D-plane) + Lemma 5 (L297) = the string-tension argument, conditional on an even gap uniform in L_4;
  row 859 gap-brainstorm-max.md L652 Stage 1a = the lower bound r >= e^{-2 beta n^2}.

### Numerics (scripts in work/ref2, outputs in work/ref2/out)
- Author's certE.py, modelsE.py, thinW_gauss.py, thinW_check.py rerun from copies (author_copies/): all quoted numbers reproduced
  (l: .008030, .007255, .005530, .002756; l_3(48u)<=.005124; s_oo(3n;6n)=.00976 at n=2, .00179 at n=12).
- r2_hessian.py (own code, analytic second derivatives, 2x2 matrices): at all four twist eaters V_ab, (n;x,y)=(2;3,3),(2;3,4),(3;3,3): S=0, gradient 0,
  exactly 3|L| zero modes, H D_0=0, spectrum = Delta/4 with multiplicity 3 to 2e-14, log det' H = 3 log det Delta - 9|L| log 4 to 1e-8. n=2 is fine.
- r2_zeroset.py: 88 random starts on (2,2,3,3),(2,2,3,4),(3,3,3,3) with the (12) twist: at every S<1e-10 end point tr P1 = tr P2 = 0, u.w = 0, |P3|=|P4|=1
  (to 2e-8), all four signs seen (three of four on (3,3,3,3) with 8 starts). With twists (12)+(34) the smallest action found is 6.9617 > 0.
- r2_u1.py: rank(curl) = 3|L|-3, kernel |L|+3 on three 4D boxes; exact 2D analogue confirms the exponent rule. So the U(1) exponent is 3/2, not 2.
  On file already: prior/outside-port-2026-12-12.md L154 and L286, "(3/2) log beta for U(1)".
- r2_w1w2.py: 700 random positive spin models (exact spectra) with s0<=1/40 and 10697 area-law families: no violation of W1 or W2.
- r2_exactE.py: own interval arithmetic for Theorem E: l <= .007916, .006896, .004798, .001935, l_3(48u) <= .002815; every b_k <= .0859 < (1/2)log 2.
  The author's bounds are larger, so they hold. Fixed point of the step 1/116.5, so 1/120 is inside.
- r2_modes.py: s_oo(3n;6n) = .00976 (n=2) ... .00179 (n=12), limit .00168 (text: "about 0.0018 for large n"; ratio to 1/40 up to 14.9, text "14").
- r2_norm2d.py: exact 2D twisted torus: Z_tw / Laplace value -> 1 (1.0013 at beta=400), so v=16 pi^2, the stabiliser factor 1/2 and the power of beta are right.

### More credit findings
- Row 737 L278 R8 (iii): Lambda = {m_3=m_4=0} is isotropic and meets the light (magnetic) group in 0 only, and W_Lambda = (1/2) sum over the twist in the plane of the
  two long directions with the fibre twist on = G(x,y). R8 even names the threshold S_Lambda(a;2a) <= .045 < 1/20. L52 and L126-130 name the weak-coupling input.
- Row 1195 gap-mini-solve-f-fable.md L57 (ARGUED, "on file"): "For the 2D engine of Corollary S2 with the two short sides as a fixed twisted fibre, a seed at weak
  coupling is plausible, because the fibre has a tree-level gap." Same plan.
- Row 1008 = gap-outside-box-check.md (check of row 1004).

### MAIN NOVELTY FINDING (web search, then record search)
- **arXiv:2612.00849v1, Tatsuhiro Misumi, 1 Dec 2026, "Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on R^2 x T^2 with 't Hooft flux".**
  Abstract and Sec. II.3 read (HTML version, first 100000 characters, through a fetch tool, so statements are close paraphrase). Same action beta sum(1 - tr/2), beta = 4/g_0^2,
  same single -1 stack in the thin plane, fixed N >= 2 sites per compact direction, two infinite directions. Theorem 1: infinite-volume vacuum (open rectangles), exponential
  clustering at a rate independent of the base volume for all small g_0, area law |<tr U(C)/2>| <= [tanh(beta N^2)]^{A(C)}, both compact centre symmetries unbroken.
  Theorem 2: a m_gap -> omega_0 = 2 arcsinh(sin(pi/(2N))) as g_0 -> 0. That is the infinite-volume content of Theorem W, posted three weeks before the author's session.
- It is on file in the record: library/prior/arxiv-scan-2026-12-02-luna.md L29; ym4d-fresh-attack-astra63/plan.md L158 and L785.
  attack.md does not mention it.
- What Theorem W has and that paper (as far as read) has not: the periodic base circle at EVERY finite side M >= 3 with one transfer operator, and a proof without expansion.
- **Record row 2453, ym4d-fresh-attack-astra63/build.md sections 653-664 (labelled PROVED there; author gpt-6.3-astra; I found no check by another provider of these sections; checks 2457, 2458, 2466, 2468 cover others).**
  Lemma 1123, eq. (2385), L37133: for SU(n) with primitive flux in the compact pair, Z^inv(z) = (1/n) sum_{w'} Z(z,w') "is the trace with projection to the invariant subspace for that cut.
  The latter trace is symmetric on interchanging lengths 0 and 3. The largest eigenvalue is unchanged by the projection and is simple at finite mesh." = the G(x,y) of 8.2.
  Lemma 1124 = Steps 1 and 4 of W3 (n^2 flat representatives, stabiliser n, no flat field for the double twist). Lemma 1125 (2389) = Step 3 (n^2/n, determinant). (2396) = the mode sum.
  (2399) = the interpolation in Lemma W2. **Theorem 1130: for any mu < pi/n and every integer long length L >= 2 R_0 S, all excited levels of the projected sector have S E >= mu, uniformly over the
  refinement, "with no upper limit"; clustering stated.** Theorem 1133: sharp value pi/n uniformly in L. (2406): the same at fixed small PHYSICAL compact lengths = the input that attack.md 8.8 calls missing (W4).
  Pointers inside library/: cube-attack-2567-carbon.md L14 ("sections 653-664 (twisted 't Hooft flux)"). plan.md L783-793 tells the same story and cites Misumi.
- gap-skeleton-final.md L84 (row 676), item T3 (b): "Without the gap, at every beta > 0 and n: tension at least c (-log tanh(beta n^2))" (remark) = a better form of 8.6.

### A direct proof that replaces 8.6 (mine; exact test in r2_minus.py, Z_2 in 3D, equality at n=1)
For zeta in {+-1}^{Z/M} let C_zeta multiply U_4(x) by zeta(x_4). It commutes with M_V; on gauge-invariant functions it depends only on prod zeta (gauge transformations with site signs eta(x_4)).
For f, g in H_-: <f, T g> = <f, T_- g>, T_-(U,U') = avg_zeta (prod zeta) T(U, C_zeta U'). Under the integral over the direction-3 links the only zeta-dependence is prod_{x_4} exp(beta zeta(x_4) A(x_4)),
A(x_4) = sum over the n^2 fibre sites of (1/2) tr of the (3,4)-plaquette, |A| <= n^2. The average is prod sinh(beta A) and |sinh(beta A)| <= tanh(beta n^2) cosh(beta A). So
|T_-(U,U')| <= tanh(beta n^2)^M avg_zeta T(U, C_zeta U'), and the last kernel is that of T (1+C)/2, of norm mu_0(M). Hence
   ||T_M on H_-|| <= tanh(beta n^2)^M mu_0(M)   for EVERY M >= 1, n >= 1, beta > 0, with or without the twist, also for U(1); no smallness of s(D;2D) is used.
So (ii) holds for all M with sigma = -log tanh(beta n^2) >= 2 e^{-2 beta n^2}, M_* = omega_n/sigma. The string tension of the thin geometry is a soft two-dimensional fact and carries no information on SU(2).

## Third session: Theorem E on file (saved at once)

- `record/ym4d-method-transfer-1214-astra63/transfer.md` L4699-4801, "Theorem 36. A larger one-box entrance" (row 2463, launched 15 Dec, label PROVED by its author): general rational shape ratio r>1, loss D = log Z(T,b^3) - r^{-1} log Z(b^4) with b = rT; threshold d_r(s_r), s_r the root of log(1/s)(1-4 s^{r-1}(1+s)/(1+s^r)) = 3(1+s)log(1+s)/s. My evaluation (`r2_thm36.py`, `out/r2_thm36.out`): at r = 3/2, s_r = .008408 (1/118.9); in the units of Theorem E (l = r D) the threshold is .011788 = 1/84.8, against 1/120; in trace form 1/126.7 against 1/180. At r = 2 it gives the recorded 1/36-type constants.
- So the "unequal ratios" improvement of section 9 is on file with a better constant (for T sufficiently large). Theorem E keeps: explicit constants for every u >= 2.

### Proposition 10: found on the same boxes in `_astra-thread` (unchecked there), dated 21 Dec (saved at once)
- `_astra-thread/research/mass-gap/ym4d-20261215/followup/orientation141.md`, `critic142.md` (1), `critic141.md` section 2. On the boxes M x (2M)^3 and (2M)^4 put B, C = the partition
  function averaged over the eight electric twists with the short / a long direction as time, A = the same average on (2M)^4, r = BC/A - 1. CR142 (1): r <= 1/100 gives
  min(O,D) - 1 <= (7/3) r + 12 r^2, O = the full trace over all charges, D = a signed twist sum with positive spectrum; both contain the whole neutral trace. CR141 section 2: excess <= 1/50 at M >= 64
  (or <= 1/44 at M >= 1024) propagates to every cube of side >= 2M, with neutral rate >= .055/M (.012/M). So r <= 1/122 (M >= 64), r <= 1/108 (M >= 1024) is enough.
- Proposition 10 on a cube asks 2 max(log B, log C) - log A <= 1/300, which implies r <= .0034. So its hypothesis is stronger than the one in CR142 and its conclusion (neutral gap in all larger cubes)
  is the same in kind. Status of those notes by their own words: "Working argument", "Independent verification remains open"; I did not check them. What stays with Proposition 10: every D >= 3, a short
  proof, and the A(2p) <= 270 l^2 form.
- `plateau9.md` (15 Dec) there also has a neutral-only propagation: theta(u;n^3) <= 1/4 with u/n <= 2^{-3000}, u >= 4, gives a small neutral excess on all larger boxes.

### Hand checks of the on-file results that pre-empt Theorem E and Proposition 10 (third session, saved at once)
- **transfer.md Theorem 36:** I re-derived (309)-(312) and the final sign condition (= the equation for s_r). They hold. The discretisation and the landing paragraph I only read. Largest side in the author's own GUIDE
  (`r2_thm36_guide.py`): Theorem 36 at r = 3/2: 3.45/sqrt(sigma), Theorem E: 3.54, Theorem OF: 4.51. So for large boxes Theorem E is not a gain over the file.
- **critic142.md (1), second bound, and critic141.md section 2:** re-derived. min(O,D) - 1 <= (7/3)r + 12r^2 for r <= 1/100 holds; the propagation (5) there, C = 1.2453 <= 1.25, K = 3.792 <= 3.795,
  gamma = .0577 >= .055 at M >= 64, d = 1/50 holds, for the ordinary list O and for the signed list D (D = (1/8) sum_z (-1)^{Pf z} W_z is symmetric in the four axes, a positive trace in every frame, with
  the vacuum once). With M >= 64: r <= 1/122 gives a neutral gap >= .055/M on every cube of side >= 2M. The hypothesis of Proposition 10 (l <= 1/300) gives r <= .00334. So for D >= 64 Proposition 10 is weaker than what is on file.
- Aside: the first bound of critic142.md (1), D - 1 <= 4r + 24r^2, is not proved by the text there: its last step h + (7/3)min(4c-h, h+2c) <= 4(h+c) fails for h < c (at h = 0 it reads 14/3 <= 4). Not needed here.
- **SU(N) remark in 8.8 (L680-681):** checked by hand. N^2 orbits, stabiliser Z_N, average over N twists: N^2/N/N = 1, so the prefactor cancels; colours P^aQ^b, (a,b) != 0, have least momentum 2pi/(Nn), so omega = 2 arcsinh(sin(pi/(Nn))).
  The average over all N twists is symmetric in (x,y) because exchanging the axes sends the twist k to -k. OK.

### Monte Carlo test of Lemma W3, first grid (saved at once)
- (n;x,y) = (2;2,2): 3.105 +- .017 against log 2 + a_oo = 3.1073. Agreement. (2;3,3): .892 +- .026 against 1.2842: DISAGREEMENT as computed, but the integrand D(beta) is a narrow bump between beta = 1.4 and 2.6
  that the 22-node grid samples at two points only (.89 at 1.82, .65 at 2.39), so the quadrature error is not in the quoted error. The test is not valid as it stands. Rerun with 22 nodes on [0.8, 4.2] (r2_mcplan2.py).
- Second grid (fixed before the run): (2;3,3): 1.280 +- .021 against 1.2842; (2;2,2): 3.116 +- .013 against 3.1073. Prefactors 1.99 +- .04 and 2.02 +- .03 (Lemma W3: 2). The bump of (2;3,3) peaks at D = 2.9 near beta = 2.15.
  Because the first grid failed for lack of resolution, I check the second one with 10 extra points in [1.6, 2.75] (mc3_*).
