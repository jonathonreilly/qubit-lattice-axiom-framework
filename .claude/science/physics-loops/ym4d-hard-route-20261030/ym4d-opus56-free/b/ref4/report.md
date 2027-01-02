# Referee 4: report on work/pass5/theoremS.md (Section 12, Theorem S)

23 December 2026. "TS" = work/pass5/theoremS.md as of 01:39 (the text I was given). "am" = attack.md, "bm" = record/ym4d-fresh-attack-astra63/build.md. "L" = line number.
While I worked, a later draft of the same section was put into attack.md (02:06). My verdicts are about TS. Section 5 says what the later draft changes.

## 1. Summary

**Verdict.** Theorem S follows from the inputs (I1) to (I3). No step of the mathematics fails with weight. One sentence does not follow as written, and one symbol repairs it.
Everything rests on the inputs, which I did not verify from scratch. I read sections 713-724 of bm in full, twice, as asked, and found no step there that fails, neither for ordinary tori nor in the extension to twisted ones.

**First step that does not follow:** TS L101 (12.5). The text bounds e^{-D_k E_chi(M)} by "since D_k kappa_1(M) is bounded". But E_chi(M) = sigma_chi M + kappa_1(M) - kappa_chi(M), so the term that has to be bounded is D_k kappa_chi(M). The proof of (b) gives the same bound for it.
HOLDS AFTER CORRECTION (kappa_1 -> kappa_chi).

**Errors and required corrections, in order of weight**

1. *(12.7, L238-239: claim not proved.)* "What is non-abelian in Theorem S is (a), and that the tension is exponentially small in B." Theorem S does not prove that the tension is exponentially small. Its upper bound is S^2 sigma <= eps(B) -> 0 without a rate, and U(1) has that too (S^2 sigma of order 1/B). Delete the second half, or mark it as the semiclassical expectation.
2. *(12.5: missing credit.)* The area law from the flux energy is a known type of theorem: Tomboulis and Yaffe (CMP 100 (1985) 313) for SU(2), Kanazawa (Ann. Phys. 324 (2009) 1634, arXiv:0808.3442, Theorem 2, (26)) for SU(N): |<W>| <= <F[m]>^{A/(L_mu L_nu)} + (1 - <F[0]>)^{A/(L_mu L_nu)}.
   Together with (a) and (b) this gives |<W>| <= e^{-sigma_chi RT} + e^{-(min sigma) RT} at once. The version in 12.5 is a slight sharpening (one exponential, constant 1). Neither TS nor am names these papers.
3. *("What was known", L9-13: missing prior work.)* Lower bounds for an SU(2) twist ratio, obtained by spreading a vortex over a wide tube, are on file (as working arguments without an independent check; I did not check them either): _astra-thread/research/mass-gap/ym4d-20261215/followup/twist37.md (TW37) and vortex44.md (VT44), 16 and 17 December: W_xt(n^4)/W(n^4) >= c exp(-C D), D = (beta n^2/H^2) log(2H), H = min(n, sqrt(beta)),
   and the same for the loss of all charged states; the README of that folder has the improvement to exp(-C[beta + n^2 log(2 min(n, sqrt beta))]). Row 1533 (Proposition TW) has the box-uniform bound for 4D compact U(1) and an area law for SU(2). In all of these n counts bare sites, so for SU(2) none is uniform in the cutoff. They do not touch the novelty of (c), but the mechanism of Step 5 has these predecessors, and TS searched only build.md, record/library, FINISH.md and Misumi's paper.
4. *(Status line L3, "What is weak" L254: not quite accurate.)* "Nobody has checked independently" is right for sections 609-659 and 713-724. Parts of the sections around them have been checked by others: row 2458 B (sections 68-72, with 61-67 read as inputs), row 2468 (Lemmas 1194-1206, (2554)-(2572)), row 2469 (Lemma 198, Lemma 410, (524)-(542)).
   On the other side, the most exposed input should be named in 12.2 or 12.7: Lemmas 198, 410, 1072, 1103, 1104 re-select witnesses *inside* Lean proofs of the November release by edits described in prose, and nobody has compiled those edits (rows 2468 and 2469 say so for 198 and 410). (I2) needs exactly this freedom at two levels.
5. *(L6-7, title: wording stronger than the theorem.)* The uniformity is along the lattice spacings 1/d_N and the bare couplings of one matched family, not "as the lattice spacing goes to zero" without qualification. "Survives the removal of the cutoff" and "does not disappear when the cutoff is removed" should read "is bounded below uniformly along these lattices", since L256 says that no continuum limit is constructed.
   "A gap ... in every sector of electric flux" should say: above the lowest state of each sector of flux along the long circle.
6. *(L243, GUIDE.)* "rho^2 times the largest plaquette distance of F^v [tends] to about 300" is not what the author's runs show. The values are 115, 151, 215 (my rerun of check_vortex.py at rho = 6, 9, 12), then 249, 282 (later draft, rho = 18, 24). They are still rising; linear fits in 1/rho give limits between 325 and 380, depending on how many points one uses. The run also has rho^2 eta = 17, outside the hypothesis rho^2 eta <= 1. The lemma itself is fine; my own construction converges (section 3).
7. *(L44.)* "<W> itself goes to 0 with the lattice spacing (self-energy of the line)" is standard but is neither proved nor cited. Mark it as a remark.

**The ten points**

| Point | Verdict |
|---|---|
| 1. Deductions in 12.3-12.6 | HOLD, except L101: HOLDS AFTER CORRECTION |
| 2. Lemma T1 | HOLDS. Lemma 1208 may be applied to the box it is applied to |
| 3. Lemmas T2, T3 | HOLD. Each statement of 713-724 that is used carries over; the constant c_loc is the same for both boxes; no circular choice of constants |
| 4. Lemmas T4, T5 | HOLD, checked by hand and by two independent numerical constructions |
| 5. Step 6 and the exponent | HOLDS, K = B^{1+o(1)} |
| 6. Uniformity | HOLDS, right units, fixed physical size a_v; the restriction to the family's spacings and couplings must be said in the summary paragraph |
| 7. Area law | HOLDS; known type of theorem, credit missing |
| 8. Tests | The U(1) answer is right: (I1)/(S.1) fails. One wrong side remark (item 1) |
| 9. Honesty and novelty | Status fair in substance. The lower bound in (c) is new as far as I can find. Credits missing (items 2, 3, 4) |
| 10. Overstatements | Items 1, 5, 6, 7 |

## 2. Line-by-line findings

### 2.1 Section 8 of attack.md, as far as it is used: HOLDS
- (F1)-(F4), Lemmas W1 and W2, inequality (W.1). I re-expanded (F3) and recomputed the constant of W1: ((1.025)^4 e^{2/1600} - 1)/.025 = 4.2077 < 4.21, and the square is at most 18 s_0^2.
- They hold for every G_chi. Used are only positivity of T_L, G_chi(t,L) = G_chi(L,t), and one vector psi of (F4) in H_chi. For SU(n) a representation whose centre acts as chi exists and has a positive coefficient in the Wilson weight.

### 2.2 Quotation of the inputs (TS 12.2): CORRECT
- **(I1).** Theorem 1112, (2366): sides k_j up to L^M, arbitrary integers through Lemma 1113, so the untwisted box (64S,2S,2S,64S) is allowed, and its bulk term (c + b_*)v is the one of (2393). Lemma 1128, (2393): k_1 >= 2, and for w not 1 k_0 >= 64 divisible by 32, fixed finite lists, uniform in N; satisfied by multiples of 64.
  Lemma 1129, (2396): R >= 64 divisible by 32, K/R in a compact interval; used with K = 2R. |Phi| <= C(1 + log s) is at the end of section 655. The constant in C R e^{-pi R/n} depends on n only, so R_0 = R_0(n,mu) is right.
- **(I2).** Lemma 1104 has the range U_v/2 <= log d_h <= 3v U_v. TS uses h only up to 2v U_v, so h' = h + i fits (i log ell <= (1/4) log B + log ell). b_{h'} = B + O(log B). Both levels lie in the same stage, use the same bare coupling, and may use the same s. "Any finite lower thresholds on B at stage v" can be imposed before U_v is chosen; this also gives log ell = o(log B), which the exponent 1 + o(1) needs.
- **(I3).** J_loc is (2581); F_loc is the action of section 714 in the extension of section 721; c_loc is (2576). C_0 = 2 suffices, since Lambda' <= s ell B^{7/4}.
- Quotations: section 659 (bm L37381) verbatim; Misumi III.3 "vanishes along the continuum scaling at fixed L" verbatim, and the continuum at fixed size is named there as the next step; row 862 lists the lower bound for the Z_2 tension as open. The line numbers L36815, L37287, L37324, L36469 are right.

### 2.3 TS 12.3: HOLDS
- Z^w = Z^{w^{-1}} by reflecting axis 0 (this keeps the (1,2) twist); exchange of axes 0 and 3; so G_chi is real and symmetric.
- (S.1), choice of R_0, (a): (18 s_0)^{1/D} <= e^{-mu/S}. (b): 4.2/18 = .233 <= 1/4; the factor S comes from y - x = S in (W.1). (c) upper bound: -L kappa_chi >= -2 g_chi(L/2;L) and g_chi(L;L) <= g_chi(L/2;L), so 3 g_chi in total.

### 2.4 TS 12.4: HOLDS
- c_n uses chi of order n' | n, n' >= 2; -log(1-x) >= x; 3/18 = 1/6; 2^j <= C(K+1); Lambda = 2^{j+1} R_0 S is a multiple of 64S and at most S B^{3/2} because K = B^{1+o(1)}. K is fixed for all Lambda <= S B^{3/2} before j is chosen, so there is no circle.

### 2.5 TS 12.5
- L101: see the summary. The rest of the limit argument is that of 8.7, with one sector chi = 1 and the sectors chi not 1, and holds. For the clustering rate mu/S the sectors chi not 1 do not matter, because E_chi(M) grows with M.
- Area law: HOLDS. f(T') = (1/n) Tr(T_L^{t-T'} Y^* T_ch^{T'} Y) is a positive combination of lambda^{t-T'} nu^{T'}; log f is convex on [0,t], end points included; YY^* is n times a projection; Tr T_ch^t = Z^1 <tr P_a conj(tr P_b)>, because the two gauge matrices at a and b appear as a trace each. Read along axis 3, tr P_a maps sector 1 to the sector of w -> w or of its inverse; both have the same top eigenvalue, so the ambiguity is harmless.
  The iterated limit (first L, then t) equals the joint limit by (d).
- Exact test on small Z_2 gauge tori: section 3 (d).

### 2.6 Step 1, Lemma T1: HOLDS
- (i) k and k' are multiples of 8, hence even. Hoelder with exponents k and k/(k-1). ||.||_k decreasing in k, once per direction. tL/(kk') = b^2/64. For log A: the slope of e on [b,2b] is at most l_1; b e(2b) >= log Z(2b,2b) - log Z(b,2b); b e(b) <= log Z(b,b); log Z(b,2b) <= 2 log Z(b,b). The volume terms cancel because 4 . 64^2 = 128^2. Exact test on the 2D Ising torus: section 3 (d).
- (ii) h is read on a lift, so the seam of z can be placed outside the slab of width S that carries h. V is unitary and commutes with Q; Cauchy-Schwarz in the Hilbert-Schmidt norm.
- (iii) Lemma 1208 says itself: "The estimate holds for all larger sides without the upper restriction in (2573)." It needs sides at least s, a test inside a chamber of s/8 sites, the same bare strength and the same forward rule. The untwisted box has sides (64 s ell^i, 2 s ell^i, 2 s ell^i, 64 s ell^i). Applicable.
- Exponent 2^-6 . 2^-1 . 2^-12 = 2^-19. Not circular: (I1) belongs to the family that starts at h, Lemma 1208 to the one that starts at h'.

### 2.7 Step 2, Lemma T2: HOLDS
- The group of central site functions that are constant on the blocks over one site, restricted to the box and modulo constants, acts freely on the readings, because all coarse links of a connected box are read. A free Borel action of a finite group on a standard Borel space has a Borel transversal. The densities are invariant (Lemma 1126), so the joint law, and with it (2580) on X, is unchanged.

### 2.8 Step 3, Lemma T3: HOLDS

| Statement of 713-724 | Where the box enters its proof | On D(z,1) or D(z,w) |
|---|---|---|
| Lemma 1209, (2575) | (2574) carries one mean distance from X; count of cells | HOLDS on D(z,1). The factorisation of Lemma 208 is local, T1 replaces (2574), and B^C exp(-2^-19 c b_i^3) still beats the count B^C e^{C b_i} |
| (2579) | exact likelihood ratio and (2575) | HOLDS on D(z,1) |
| (2583), first half | proved on X, carried by (2574) | HOLDS on D(z,1) by T1. The second half is used on X only |
| Lemma 1213, (2587) | the difference is a function of one patch; (2580) on X; end point laws dominated by J | HOLDS on both; no other property of D enters |
| Lemma 1214, (2589), (2590) | (2583) and the count of faces | HOLDS on D(z,1); on D(z,w) under (2602) |
| (2596) and Lemma 1217, (2597) | x -> t(F at x) must have the periods of D | HOLDS. t is invariant under U -> phi.U, so x -> t(F^ at x) has the periods of D although F^ has not. The same holds for the terms near a turning point, because phi composed with the folding map is a periodic central function on D_p. Tested exactly, section 3 (c) |
| Lemmas 1215, 1216 | applied on D_p (sides 2s, 4s), untwisted | HOLDS. F^{b,p} is an ordinary periodic field; the contraction uses only small plaquettes ("does not require a triviality assertion for the topology of the original periodic field") |
| Corollary 1218, (2598) | (2597) and the two lemmas | HOLDS for every smooth background in every twist sector |
| Theorem 1219, (2599), (2601) | reflected copies gU | HOLDS on D(z,1). A reflection can turn z into z^{-1}; Z(z^{-1},1) = Z(z,1) |
| (2604) | bounds per site for every field | HOLDS on both |
| (2605) | product-base identity | HOLDS on D(z,w), exact |
| Lemmas 1221, 1222 | the cone of updates lifts injectively | HOLDS on lifts |
| Lemma 1220, (2603) | (2605), (2602), (2598), Jensen over translations and reflections | HOLDS on D(z,w), Z(z^{+-1},w^{+-1}) = Z(z,w) |

- *Is the constant the same?* Yes. c_loc is defined on X by (2576) and enters both boxes only through (2598), that is through D_p, which is untwisted in both cases.
- *Is a law used that is not known on D(z,w)?* No. Items 6 to 8 use only the exact identity (2605) and the law mu/I made by the sampler.
- *Order of constants:* accuracies; r, R, M_0, n of section 717; A_0; K_3, K_c; K_5 < K_4; M and the smoothing steps of Step 5; P last. The exponents of the first group do not grow with P (sections 716, 720, 724 say so). Not circular. rho <= m needs P >= M/2 or so.
- *The factor 2:* (4/3)(1 + small) <= 2.
- *Same tests on both boxes:* the sides are equal, so the same colouring can be used, and R_x is the same linear map.

### 2.9 Step 4, Lemma T4: HOLDS
- Arcs of length in [rho,2rho) exist for every m >= rho, also with a single arc. The edge formula has the right values at the ends for every lift of the transport. In the corner gauge each link of a cell closes a loop of at most 2 rho plaquettes. The compactness argument gives a constant that depends on n only (pi_2(SU(n)) = 0, collar, Arzela-Ascoli).

### 2.10 Step 5, Lemma T5: HOLDS
- *Typ:* every condition is about one patch, T1-based (2583) and a union over B^C patches; (A2) is (2613) with 1/4; (A4) uses that (1 - T^nu)Y has bounded variance in four dimensions. |q_e| is gauge invariant.
- *Gauge function:* transports from neighbouring points differ by at most 6 rho plaquettes (the text allows 8). For the links that cross the ray, g(x) is near w, c = w^{-1}, g(y) near 1: the orientation is right.
- *Transition region:* the cost of replacing chi by one value is |chi'||b| = O(rho^{-2}); the case chi = 1 bounds d_F b; rho^{-2} <= 4 eta. Correct, and confirmed numerically.
- *(V.1)* and V = U outside r < .9 rho: correct. The twist over p comes out as w or w^{-1}, depending on the orientation convention; this is harmless because w runs through Z.
- *Tests:* each Q lies in one of the two regions because its size is at most rho/100. R_x(V) = chi'_0 R_x(U) + small needs that R_x kills gradients (sweeps fix them, tree coordinates kill them); section 724 proves this. The chords and the reserve for changes of size B^{-10} are fine.
- *Action:* (2604) holds for every field, so the lower bound for U and the upper bound for V' are both legitimate.
- *|Core| <= 32 rho^2 m^2:* true for all rho >= 1; I count at most 20 rho^2 m^2 (rho = 1) and about 10.2 rho^2 m^2 for large rho.

### 2.11 Step 6: HOLDS
- The step "there is U_in with e^{-F_loc} >= J" needs no measurable selection, because the inequality is used for each U_out separately. Both boxes have the same links and the same Haar measure. K <= rho^2 m^2 LL^C <= ell^2 B LL^C = B^{1+o(1)}.

### 2.12 Uniformity and units: RIGHT
- Gap mu/S per bare step = 2 mu/a_v; tension sigma_chi per bare area = 4 (S^2 sigma_chi)/a_v^2. The size a_v = 2s/d_h stays fixed as N grows. No constant depends on N or on the long sides. The functions sigma_* and eps depend on the stage v as well as on B, which TS says.
- Restrictions: the sizes a_v of the family (said in L255), and the spacings 1/d_N with the couplings that the family supplies (said in the theorem, not in the summary paragraph). No other subsequence is used.

### 2.13 The tests in 12.7
- *U(1):* the argument proves nothing false. Sections 8.2-8.4, Proposition T and the area law would work, but the starting box fails: two neutral constant modes per flat direction give powers of B and no decay, so (S.1) is false, and (a), (b), (S.2) fall. The text's answer is right. "The tension alone does not separate" is also right: S^2 sigma is of order 1/B for U(1), and a box-uniform lower bound for its twist ratio is on file (row 1533).
- *Fixed size (test 2):* met, for the small sizes a_v. *Test 3:* correct.
- "Exponentially small in B": not proved, see item 1.

## 3. Numerical tests (mine; scripts and logs in work/ref4)
(a) *T5 with a closed-form path* (r4_vortex.py, r4_vortex_small.py), SU(2) and SU(3): w_tau = exp(2 pi i tau (P - 1/n)), P a rank-one projector that is a section of the twisted bundle, F a random smooth twisted field.

| group, m | rho | rho^2 eta | rho max abs(b) | rho^2 max plaquette of F^v | V - U outside |
|---|---|---|---|---|---|
| SU(2), 2 rho | 16, 32, 64 | 3.5-3.7 | 15.2, 14.7, 15.0 | 25.2, 29.0, 30.2 | 1e-13 |
| SU(3), 2 rho | 16, 32, 48 | 4.8 | 8.6, 8.7, 8.7 | 19.1, 20.5, 20.8 | 1e-13 |
| SU(2), 3 rho | 12, 24, 48 | .79 | 2.8, 2.9, 2.9 | 11.8, 12.7, 12.9 | 1e-13 |
| SU(3), 3 rho | 12, 24, 36 | .81 | 2.3, 2.6, 2.5 | 14.7, 15.0, 15.0 | 1e-13 |

   The plaquettes of V over p are w up to O(eta). The traces of the plaquettes of V and of U^v agree to 1e-13 after the central cut. All maxima sit in the transition region, as the proof says.
(b) *T4 for a general F* (r4_pathT4_ml.py), SU(2), m = 4 rho, rho^2 eta = 2.1-2.6, covariant harmonic relaxation, coarse-to-fine: rho times the largest covariant difference at rho = 6, 12, 24 is 1.646, 1.651, 1.649 (seed 1), 2.298, 2.322, 2.347 (seed 2), 1.481, 1.497, 1.498 (seed 3). So the constant does not depend on rho.
   A first version (r4_pathT4.py), started from independent random fields at each rho, gave 1.5 to 4.3 for m = rho, 2 rho, 4 rho, with one series that rose from 1.5 to 3.1; that was a change of local minimum from one rho to the next, as the second version shows.
(c) *Folding identity (2597) with a twist* (r4_folding.py), 2D, rough random SU(2) fields, a nonlinear reflection-invariant rule, D = 5x5, 5x10, 10x10, z = +1 and -1: equal to rounding (1e-12).
(d) *Exact small models* (r4_transfer.py): the bound on log A on 2D Ising tori; the inequality <W> <= <P_a P_b>^{T/t} on Z_2 gauge tori. Both hold in all cases.

These tests check geometry and algebra. They say nothing about the inputs.

## 4. Novelty
- *On file.* No lower bound on a tension, a vortex weight or a twist ratio that is uniform in the cutoff at a fixed physical size, in build.md, FINISH.md, record/library or _astra-thread. Such bounds are listed as wanted or open (row 862; "twist floor" 2^-45 at a fixed physical side, row 2437; row 1533). build.md (2827) concerns flux along the short circles.
- *Published.* Misumi, arXiv:2612.00849 (v1 only): an upper bound on loops at fixed N, no statement at fixed size. Tanizaki and Unsal, arXiv:2201.06166, and later papers (2405.12402, 2505.07467): semiclassical, not rigorous. Kanazawa and Tomboulis-Yaffe: inequalities, no such lower bound. arXiv:2612.06189: a roadmap.
  One published paper *claims* a positive tension in the continuum on R^4: Faizal and Shabir, arXiv:2606.19362 (Fortschr. Phys. 74 (2026) e70097). The record already rates it as not accepted. I read only the abstract page. It is not a source for Theorem S, but a sentence "no one has claimed" would be wrong. TS makes no such statement.
- So the claim "new here: the lower bound in (c)" stands, relative to these searches.

## 5. The later draft (attack.md, section 12 as of 02:06)
- L101 is repaired there in the way I require. The GUIDE sentence no longer says "about 300". Section 11.5 now lists what the author read (sections 61-67, 74-80, 127-130, 609-664, 713-724 and the choice of the family), so the status line and section 11 agree; when TS was written they did not.
- *New proof of Lemma T4 (projectors): HOLDS.* I checked the determinant, the end values, the choice of the vector a (measure C_n eps^2 per ball, C_n/eps balls), and the Lipschitz bound of the filling at the centre. It is simpler than the old one and needs no compactness.
- *New paragraph "Which sizes".* The first sentences hold if P' > P in (2326), so that the range of s covers a factor ell. The last sentence does not follow: from U_{v+1} > 2(v+1) U_v one only gets that the next window starts above about (v+1) U_v, while the window of v ends near 2v U_v. So gaps are not implied. Say "may be separated by gaps, since U_{v+1} must exceed thresholds that are not bounded in terms of U_v".
- Items 1, 2, 3, 5 and 7 of my list are still open there, and item 4 in 12.2 and 12.7 (section 11.5 now does name the Lean files that were not followed).

## 6. Not checked
- The inputs from the bottom up. Of bm I read 609-613, 629-638, 645-646, 653-661 and 713-724, parts of 61-62, 205-208, 500 and 625. I did not read most of 614-628, 639-644, 647-652 and 662-664, nor the proofs of Lemmas 206 and 208, Theorem 201 and (524)-(542).
- The November release and its Lean files; the prose edits behind Lemmas 198, 410, 1072, 1103, 1104. No Lean was run.
- The author's statement that the inputs were read line by line; I cannot verify it.
- Lemma 1126 and Lemma 1128 were read and used, not re-derived in every detail.
- The original article of Tomboulis and Yaffe (I read Kanazawa's restatement) and the full text of arXiv:2606.19362.
- The list "What I tried before this worked" in 12.7.
