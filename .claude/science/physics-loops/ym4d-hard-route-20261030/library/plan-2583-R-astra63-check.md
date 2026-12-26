# Check C of run R (row 2585), row 2586

Checker: Claude Opus 5.6, maximum effort, fresh session, not the author (author gpt-6.3-astra).
Status: complete. Section 0 gives the verdict. The RESULT line is at the end.

Short names. RETURN is `library/plan-2583-R-astra63.md` (1666 lines, SHA-256 beginning d467faa9). PLAN is `library/next-plan-2583-astra63.md` (2e5d5a95). Check 0 is `library/next-plan-2583-astra63-check.md`. LANE is as in the brief, and paths without a folder are under LANE. "RETURN:n", "PLAN:n" and "FINISH:n" are line numbers. As in RETURN, \(\mathcal V=8D^4\) is the number of sites, \(s=S_D=e^{-w}\) and \(J=1+\log\beta\). I write \(F(w)=(1+s)/(w\sqrt s)\) for the window factor. Labels: PROVED, CHECKED, ARGUED, GUESSED, CITED as in the process appendix. "Re-derived" means that I derived the statement by hand from the definitions. HOLDS means that the written proof is complete and correct at the stated scope, by my own reading.

## 0. Verdict

1. **The return passes check C.** I found no erroneous line in its mathematics. Every displayed result from (A) to (CF) holds at its stated scope, except (T1) and (V3), which the author marks as unproved (section 2).
2. **R-2583 stays OPEN.** There is no bound \(K\) independent of the size, and no Wilson counterexample. **The first unpaid line is RETURN:1259**: a bound, uniform in the size, on the low-frequency sum \(\mathcal S(R_Y)\) in (Z5). Before the subtraction it is the sum in (V2), RETURN:685.
3. **What is proved now** (by the author, checked here). Upper prices for the whole spectrum at every occupied coupling, \(\beta_D(21)\) included. At large \(\beta\) they are of order \(\mathcal V J^2\beta^{-3/2}\) and \(\mathcal V J^8\beta^{-49/32}\) at each point, and of order \(D^2\) in the root mean square over a coupling interval of fixed length. **All of them grow with the box.**
4. **(O).** No choice of \(K,\alpha,q,\gamma,u,b\) satisfies (O) with these prices (section 4). Paying the first unpaid line with a constant of order one would give a finite \(K\), but still no overlap: in the example window the remaining sum has to be below \(5.8\cdot10^{-5}(1+\alpha)\).
5. **Kill labels.** K1 none. K2 none. One K3, for one method only: the sharp dissipation comparison is false, by (X4). K4: I confirm that ordinary rounds on R-2583 end. R itself is not refuted and not closed.
6. **Repair.** Nothing is eligible.
7. **X can be sent now**, text unchanged (`ym4d-plan-2583/briefs/X.txt`, 90ebdb3d), with footer 8.3 of check 0. H stays held and gets no slot while R is open. Repair and N are not released (section 9.7).
8. **No progress credit** for the reformulations (T1), (V3), (Z5). The yardstick does not change.
9. My own arguments are in sections 3 and 10. Nobody has checked them. Section 3 only confirms a result of RETURN by a second route, and no decision rests on section 10.

## 1. Files and record

**CHECKED (by me, mechanically).**

- RETURN has the hash that its checkpoint names. Its first 880 lines have the hash 736e01b1 of the first pass, so the continuation did not change the first pass.
- The R text and the Resume text in the two literal briefs are the plan's texts, unchanged (14c2fb7d, c6bd11c4). The hashes that RETURN and its checkpoint give for PLAN, for `gap-crux-restate.md` and for the two K2-TWIN files are right. My copy of check 0 has another hash (1b5b2d9a) than the one RETURN names (6bec4b3a), because section 9 was taken out of my copy.
- The eight final Lean files equal their snapshots R01 and R03 to R09 byte for byte. R02 failed on a lemma name, its axiom output contains `sorryAx`, and RETURN:777 reports it as a failure and does not use it.
- My replay (Lean 4.36.0, `-j1 -M 4000`, no other Lean process, 79 percent free memory) exits 0 on all eight files. All eight logs are identical to the author's. 65 theorems (28 and 37). No `sorry`, no `native_decide`, no axiom declaration.
- The nine axiom blocks printed in RETURN §§11 and 20 are identical to the logs R01 to R09.
- `guide.py` and `heat.py` replay with identical numbers.

**Prerequisites, at the scope of check 0.** X, H and the November construction are not liabilities of this return. It uses none of them.

| Input | Where RETURN uses it | Admitted scope | Used inside that scope |
|---|---|---|---|
| Transfer facts PLAN:278–293 | everywhere | holds (check 0 §2) | yes |
| (5)–(10) | RETURN:384, 1560, 1652 | (5) is additive on intervals; (10) only on whole traversals | yes |
| Shape comparison PLAN:418–434 | (S1), RETURN:449–454 | holds | yes; re-derived for a period \(2D\) with one side \(D\) |
| (13), (14) | RETURN:398, 1658 | implications from a paid rate | yes, only as implications |
| (22)–(26) | RETURN:851, 1651 | total slab cost only | yes |
| (27), (28) | RETURN:865, 1658 | common usable set, valid from the first credited step | yes |
| Theorem S, `gap-crux-restate.md:192–203` | RETURN:846, 1642 | checked in rows 698, 699 | yes |
| K2-TWIN | RETURN:873, 1660 | excludes (VIR_K) for the TWIN weights only | yes, as a warning, not as a rejection |

## 2. The mathematics of RETURN, line by line

I went through every displayed line twice by hand. The remark names the step that could most easily have failed and what I found there.

### 2.1 Moments, frames and the first Ward identity (§§2–3)

| Item | RETURN | Verdict | Critical step |
|---|---|---|---|
| (A) thin strips | 47 | HOLDS | The charge cutoff \(Q\) only has to give the Taylor coefficients up to order \(2p\). It does, since each factor \(f\) raises an end degree by at most one. The circle \(\lvert z\rvert=\sqrt{2p\beta_t/l}\) gives \((2p)!\,(el/2p\beta_t)^p\), and the four coordinates give \(4^p\). The gauge weight enters once, as \(C_{2p}^{l/N}\). |
| (B) rectangles | 82 | HOLDS | The tilt weakens \(k\) temporal coefficients to \(\beta-C\lvert u\rvert k\). At radius \(c\sqrt{\beta/(kl)}\) this stays above \(\beta/2\), and the linear term costs \(c\sqrt{k^3l/\beta}\le c\). Only \(R^4\le\beta\) is used. |
| (C) averaged frames | 119 | HOLDS | \(b_{r/2}\le b_r/2+Cr/\sqrt\beta\) costs one logarithm. The loss of norm is a geometric sum dominated by the largest mesh, so \(R^2/\beta\) carries no logarithm. Nothing divides by \(G_v\). |
| (D) from local error to spectrum | 149 | HOLDS | Only diagonal terms of a positive trace are kept, so no derivative of an eigenvector appears. Subtracting the vacuum costs \((a+\sqrt s\,b)^2\le(1+s)(a^2+b^2)\). A divergence has zero diagonal because the end slices stay fixed. |
| (E) Hodge inverse | 164 | HOLDS | Exact cosine basis; the trace is \(\sum R^2/\lvert k\rvert^2\) over \(\lvert k\rvert\le2R\) in four dimensions. |
| (F) localization, and the centred form | 174; 229–236 | HOLDS | The \(1/R\) loss of the base-point form is real, and the centred weights remove it. My worst-case computation confirms both (section 8.2). |
| (G) | 198 | HOLDS | \(\lVert L\rVert a^2\le CRa^2\le Ca\) needs exactly \(R^4\le\beta\). |
| (I) action part | 214 | HOLDS | The transport error is \(\lvert\Im U_p\rvert\,\lvert G_zP-G_v\rvert\). The term \(1/(\beta R)\) at RETURN:227 would have been too large, and the author says so and removes it. |
| (II) divergence part | 217 | HOLDS | The derivative of the frame is first order times skew. Its colour trace vanishes at leading order, and the rest costs \(R^2\sqrt J/\beta\) per site. Without the trace one would lose a factor \(\sqrt R\) (RETURN:253 is right). |
| (J) price at one coupling | 266 | HOLDS | The scalar is the same for every level and drops out before the norm is taken. Whole spectrum, no tail left. Second derivation in section 3. |

### 2.2 First hit, separate signs, intervals, winding loops (§§4–6)

| Item | RETURN | Verdict | Critical step |
|---|---|---|---|
| (K) one-face cost | 280 | HOLDS | The one-link derivative is bounded as a form by \(\mu\) times the kernel because \(I_{j+1}/I_1\) increases. The time direction is chosen inside the face, so every face is covered. |
| (L) first hit exists | 294 | HOLDS | \(a_k\) is convex in the winding length, so \(1-a_N\le N(1-a_1)\), seam included. \(r_1\le e^{-w/D}\) comes from the full sum. |
| Signed interval | 336 | HOLDS | The negative part of the path measure has mass at most \((1-r)/2\). The two ends are treated differently and correctly. No sign of the magnetic part is assumed. |
| (M) | 349 | HOLDS | For every fixed \(b>0\) and large \(D\). |
| (N), (N1) | 358, 364 | HOLDS | Needs \(m\,(R+2)\le D\) and \(m\) dividing \(D\). The constant \(C_m\) is not controlled, and RETURN says so. |
| (P) | 371 | HOLDS | All dropped terms are squares times nonnegative powers. |
| (Q), (Q1), (Q2) | 382, 390, 396 | HOLDS | The same block at both ends makes \(c_R\) cancel. The \(1/l\) loss is stated. |
| (R1) all derivative orders | 410 | HOLDS | Right minus left is a Gram kernel, exactly. My numerical test agrees and detects a missing term (section 8.2). |
| (R2), (R3) | 427, 435 | HOLDS | Different lines have no common derivative, so the average gains \(1/n_0\) without any independence. Positivity is required before squaring. |
| (R4) \(\beta=O(D^{4/3})\) | 440 | HOLDS | With \(r=1+\lfloor\beta/(192L_s)\rfloor\) the bracket is at least \(1/4\). Explicitly \(\beta\le306\,D^{4/3}(1+u/D)^{1/3}\) at \(u=18\). |

### 2.3 Concentration and the exceptional part (§7)

| Item | RETURN | Verdict | Critical step |
|---|---|---|---|
| (S1) | 452 | HOLDS | The comparison is at the same coupling. |
| (S2)–(S4) | 461, 474, 480 | HOLDS | Moment recursion with the finite normalized transfer. I re-derived the case \(n_s^{1/3}<k\le\sqrt{n_sg}\) with the added term \(Cj^2/\beta\). |
| No window box at \(\beta\le1/36\) | 505 | HOLDS | Each link has influences of total at most \(18\beta\le1/2\); the coupling needs no spectral input. |
| (S5) | 522 | HOLDS | Six different perpendicular transfers are used, and RETURN says that their eigenvectors are not identified. The vacuum part and the excited part add in quadrature. |

### 2.4 Conditional link updates (§§8–10)

| Item | RETURN | Verdict | Critical step |
|---|---|---|---|
| (T) | 549 | HOLDS | A polynomial \(p\) with \(p(0)=1\) in \(1-P\) keeps every relative diagonal, as long as the support stays inside the half period. |
| (T1) | 555 | **unproved hypothesis**, marked as such | Its consequence at RETURN:557 is right. |
| (T2) | 564 | HOLDS | It controls the wrong end of the spectrum, and RETURN says so. |
| (U), (U1)–(U3) | 580, 588, 604, 611 | HOLDS | \((9\mathcal V/\beta)^2/(18\mathcal V)=\tfrac92\mathcal V/\beta^2\). The second variation, not the squared first one, is used, and the collar is paid. |
| (U4) and \(c_R=9/2+O(1/R)\) | 647, 634–636 | HOLDS | The difference of the two projections is positive with trace \(4(R+1)^3\). |
| (V), (V1), (V2) | 661, 668, 685 | HOLDS | \(z^2(1-z)^{2t}\ge a^2/64\) on \((a/2,a]\). My constant in (V1) is \(N_e^2\) where RETURN has the weaker \(8N_e^2\). |
| (V3) | 689 | **unproved, labelled GUESSED** | Its arithmetic (\(32/(3n^4)\), \(2048/3\)) is right. |
| (W), (W1), (W2), (W3) | 715, 745, 756, 767 | HOLDS | The covariance identity is exact at every \(\beta>0\), also at a vanishing staple. RETURN:772 states correctly that (W3) does not iterate. |

### 2.5 The quadratic form of the update and the sign test (§§13–14)

| Item | RETURN | Verdict | Critical step |
|---|---|---|---|
| Small Gaussian test | 903–912 | HOLDS | On its own artificial law only. |
| (X1) | 934 | HOLDS | Re-derived: \(8\nabla Lf=G+\sum_c(D_c-B_c)\), then \(Q_cHQ_c=6Q_c\) and one completed square. |
| (X2), (X3) | 948, 963 | HOLDS | The bad staples are paid by \(C\beta\) times a probability smaller than every power. The series for the gradient converges because \(\mathcal A\le7/8\). |
| (X4) | 982 | HOLDS | Exact finite core checked in three ways (section 8.1). The deficit is \(-31\epsilon+496\epsilon^2\), which is \(-30.9\,\epsilon\) at \(\epsilon=1/4096\); RETURN claims only \(-20\epsilon\). |

### 2.6 The second Ward step and the traversal price (§§15–16)

Exponent ledger, with \(\beta=t^{32}\) and \(R\approx t^9\).

| Item | RETURN | Verdict | Critical step |
|---|---|---|---|
| (Y3) \(\Rightarrow\) (Y1), (Y2) | 1046, 1031, 1035 | HOLDS | \(\mathcal V\beta^{-1}J^8t^{-17}=\mathcal VJ^8\beta^{-49/32}\). \(4t^9+8\le D\) holds on all large hits by (R4). |
| (Y4)–(Y7) | 1060, 1075, 1082, 1097 | HOLDS | Exact unit frames only outside an event smaller than every power, while the fields themselves are smooth everywhere. In the third line of (Y7) the two ends of an edge enter with opposite signs. |
| (Y8), (Y9) | 1110, 1120 | HOLDS | The cube identity by two orders of interchange. (Y9) is used for a complete scalar test each time. |
| (Y10), (Y11) | 1137, 1146 | HOLDS | Checked numerically as well (section 8.2). |
| (Y12) commutator term | 1155 | HOLDS | When the derivative hits either other leg, its scalar part is contracted against two different slots of the alternating tensor and gives exactly zero. Without this the term would be too large. Dominant cost \(J^4t^{-1}/r\). |
| (Y13) endpoint | 1175 | HOLDS | The fourth moment is obtained with an explicit \(m\approx J\), not by a limit of exponents. Cost \(J^5t^{-17}\). |
| Frame trace RETURN:1184–1188 | 1186 | HOLDS | \(J^2t^{-22}R^{1/4}=J^2t^{-79/4}\), below \(t^{-17}\). |
| (Y14) and the size \(D^{47/24}\) | 1199, 1201 | HOLDS | \(4-\tfrac43\cdot\tfrac{49}{32}=\tfrac{47}{24}\). |
| (Z1)–(Z4) | 1211, 1224, 1238, 1253 | HOLDS | The fields of the removed divergences are bounded link by link, not by volume. \(\mathcal S(F)\le C\lVert F\rVert\) is uniform in the lower cutoff. |
| (Z5) | 1259 | HOLDS | **It is an inequality with the unpaid quantity on the right.** |
| (Z6) | 1268 | HOLDS | The term \(9/2\) cancels exactly after integration. The \(1/l_I\) loss is stated. |

### 2.7 Occupied levels: sign, metric, companions (§§17–19)

| Item | RETURN | Verdict | Critical step |
|---|---|---|---|
| (AA), (AB)–(AF) | 1290; 1308–1357 | HOLDS | Real eigenfunctions, \(r_i\ge1/2\), \(\beta\ge1/36\). The commutator \([A_e,A_f^*]\) is local, which saves one power of the spatial volume in (AC). The sign \(c_e\) is constant in the variable that is differentiated. |
| (AG), (AH) | 1379, 1388 | HOLDS | The three exponents \(-5/2,-7/3,-7/4\) are right. The cost \(e^{4\beta}\) to \(e^{22\beta}\) is stated as a loss. |
| (BA)–(BE) | 1400, 1412, 1421, 1446, 1475 | HOLDS | Needs \(\beta\theta^2\ge C\log D\). The error is uniform in \(k\), since the iterates have polynomial bounds independent of \(k\). In (BC) the cancellation uses the projection onto the range of \(M_c^{-1/2}Q_c\). |
| (CA), (CB) | 1493, 1501 | HOLDS | \(4(a-b)(a^3-b^3)-3(a^2-b^2)^2=(a-b)^4\). (CB) forces another level only while \(v_i>0\) and \(m_{4,i}\) are controlled. |
| (CC), (CD) | 1517, 1530 | HOLDS | One vacuum chain with the time links kept. RETURN:1534 is right that fixed endpoints in temporal gauge would be a different conditional variance. |
| (CE), (CF) | 1545, 1558 | HOLDS | \(\mathcal M_h\) and \(\Psi_m\) stay on the right as unknown data. The omitted levels are not paid, and RETURN says so. |

### 2.8 Deductions and text (§§12, 20, 21)

- RETURN:846–865 and 1642–1658 use the estimates at their scope. The orders on logarithmic strips are right: \(D^4(1+\log\log D)^2(\log D)^{-3/2}\), \(D^2(\log D)^{-13/12}\) and \(D^2(1+\log\log D)^4(\log D)^{-49/64}\).
- RETURN:1658, "no overlap at any fixed finite \(\alpha\) follows from the proved size orders", is right.
- RETURN:18, 533, 691 and 896 are the four GUESSED labels. No proof in RETURN uses one of them.

## 3. The most consequential step by a second derivation

The most consequential step is the price at one named coupling, (J), since (Y1), (Q1), (Z6) and the budget all build on this kind of local identity. **I derived a price of the same power by another route:** the heat semigroup and one Ward identity. It uses (A) to (D), but not the Hodge inverse, not (E), not (F) and not the trace of a projection. The telescoping over scales is also what RETURN uses in §15. So this is a second route for (J), and for §15 it only confirms the first of its two Ward steps.

**PROVED here; unchecked by others; used only as a confirmation.** Let \(\beta\) be large, \(\epsilon=\beta^{-1/2}\), \(R\) the largest dyadic number with \(R^4\le\beta\), \(G_v\) the averaged frames of (C) on a cube of side \(R\), and \(p\) a face near its centre, based at \(z\). Put
\[
 F_q=\Im(G_yU_q\overline G_y)\ (q\text{ based at }y),\quad \mathbb A_e=\Im(G_vU_e\overline G_{v'})\ (e=vv'),\quad K=1-\Delta/16 .
\]
Let \(n,n'\) run over consecutive pairs in \(0,1,4,\dots,4^M\), let \(r=\max(1,\sqrt n)\), and let \(r_*=2^M\) lie between \(R/(256J)\) and \(R/(64J)\). Set
\[
 u^n=\tfrac1{16}\sum_{k=n}^{n'-1}K^ke_p,\quad b^n=(K^n+K^{n'})e_p,\quad \Phi_n=(K^nF)_p,\quad \Psi_n=\Phi_n+\Phi_{n'} .
\]

1. *Sizes.* By (A) to (C), \(\lVert\mathbb A_e\rVert_q\le CJ\epsilon\), \(\lVert F_q\rVert_q\le C\epsilon\), \(F=d\mathbb A+O_q(J^2\epsilon^2)\), and \(dF=O_q(J\epsilon^2)\) by the cube identity. Moving \(d\) onto the kernel gives \(\lVert\Phi_n\rVert_q\le CJ\epsilon/r\), because \(J\epsilon r_*\le1\).
2. *Telescoping.* \((K^n-K^{n'})e_p=\Delta u^n\) with \(\Delta=dd^*+d^*d\), so
\[
 |F_p|^2=|\Phi_{4^M}|^2+\sum_n\big(\langle d^*u^n,d^*F\rangle+\langle du^n,dF\rangle\big)\cdot\Psi_n .
\]
The kernels satisfy \(\lVert d^*u^n\rVert_1+\lVert du^n\rVert_1\le Cr\) and \(\lVert d^*u^n\rVert_\infty\le Cr^{-3}\). The term with \(dF\) costs \(Cr\cdot J\epsilon^2\cdot J\epsilon/r=CJ^2\beta^{-3/2}\) per scale.
3. *Action derivative.* For the variation \(D_{ea}:\ \delta U_e=(\overline G_vaG_v)U_e\) one has \((d^*F)_e\cdot a=D_{ea}A_{\rm tot}+O_q(J\epsilon^2)\). This again costs \(CJ^2\beta^{-3/2}\) per scale.
4. *One integration by parts.* Modulo divergences with varied links inside the cube,
\[
 \sum_{e,a}(d^*u^n)_e\Psi_n^aD_{ea}A_{\rm tot}\equiv\beta^{-1}\sum_{e,a}(d^*u^n)_e\big(D_{ea}\Psi_n^a+\Psi_n^a\operatorname{div}D_{ea}\big).
\]
   - The leading part is \(3\beta^{-1}\langle d^*u^n,d^*b^n\rangle\). By the symmetry of the kernel under permutations of the axes, the sum over all scales is \(\frac3{2\beta}(1-\lVert K^{4^M}e_p\rVert^2)\), a number that does not depend on the state.
   - The direct trace error is at most \(CJ\beta^{-3/2}\) in total.
   - The derivative of the frames in \(F_q\) is a commutator at leading order and has no colour trace. The remainder is \(Cm_{ye}R^{3/2}\beta^{-1}\), where \(m_{ye}\) counts visits. With \(\sum_e|d^*u^n|_em_{ye}\le C\min(Jr,Rr^{-3})\le CJR^{1/4}\) this costs \(CJ\beta^{-25/16}\).
   - The divergence of the generator is bounded crudely by \(CJ\) and costs \(CJ^2\beta^{-3/2}\) per scale.
5. *Endpoint.* \(\lVert|\Phi_{4^M}|^2\rVert_2\le C(J\epsilon/r_*)^2\le CJ^4\beta^{-3/2}\). The tails of the kernels at the boundary cost \(e^{-cJ^2}\), and \(|F_p|^2=2H_p+O_2(R^2\beta^{-2})\).

There are \(O(J)\) scales. Hence \(2\beta H_p\equiv\text{const}+O_2(J^4\beta^{-1/2})\), and by (D)
\[
 V_D(\infty)\le C(1+s)\,\mathcal V\,J^4\beta^{-3/2}.
\]
This is (J) with \(J^4\) in place of \(J^2\). The constant \(3/2\) per face agrees with (Y3) and with \(9/2\) per site in (U2) and (Y2).

**Second data path.** The two Ward estimates (I), (II) hold in a full nonabelian finite-difference test on 2000 links, and the prediction \(\beta P_D\to9/2\) holds in a small simulation of the actual periodic law (section 8.2). Both are guides.

**For the second Ward step, (Y12), I have only the line-by-line check.** It carries the gain from \(\beta^{-3/2}\) to \(\beta^{-49/32}\). No decision depends on that gain.

## 4. The budget (O), with all losses

### 4.1 What (O) allows

(O) with tail and density reads \(\kappa\,(K+K_{\rm tail})\log2/\log\gamma<q(1+\alpha)\), with \(\kappa=11/(3\pi^2)=0.37151\) and \(1/\kappa=2.6917\). The window needs \((2-\gamma)u\ge\log5041=8.525\).

| \(\gamma\) | smallest \(u\) | allowed \(K+K_{\rm tail}\), divided by \(q(1+\alpha)\) |
|---:|---:|---:|
| 1.25 | 11.4 | 0.867 |
| 1.5 | 17.1 | 1.575 |
| 1.75 | 34.1 | 2.173 |
| 1.9 | 85.3 | 2.493 |
| \(\to2\) | \(\to\infty\) | \(\to2.692\) |

At \(\gamma=3/2\) and \(q=1\) the total must be below 1.575, 2.362, 3.149, 3.674 and 4.724 for \(\alpha=0,\frac12,1,\frac43,2\). The value \(K=1/\kappa\) needs \(\alpha>0.7095\). The example window \(u=18\), \(\gamma=3/2\) is admissible, since \((2-\gamma)u=9.0\).

### 4.2 What is proved

| Price | Tail | Order at the largest admitted \(\beta\sim D^{4/3}\) | Order at bounded \(\beta\) |
|---|---|---|---|
| (J), full sum | paid, \(K_{\rm tail}=0\) | \(D^2\) | no gain, \(D^4\) |
| (Y1), full sum | paid | \(D^{47/24}\) | no gain, \(D^4\) |
| (Q2), (U4), (Z6), root mean square, \(\lvert I\rvert\) of order one | paid | \(D^{0.98}\) from (Z6) | \(D^2\) |
| (M), restricted sum | **not paid** | larger than (J) | \(D^4\) |
| (S5), full sum | paid | \(D^{8/3}\) without data on \(p_a\) | \(D^4\) without data on \(p_a\) |
| (AG), (CE), (CF), restricted | **not paid** | need \(d_i\), \(\mathcal M_h\), \(\Psi_m\) | need the same data |

(J) and (Y1) carry \(F(w)\), which is 450, 1729 and 27015 at \(w=18,21,27\). In (J) one can replace it by the factor of (N1), which is 0.15 at \(w=18\) for \(m=32\), at the price of an unknown constant \(C_m\).

- **No common choice works.** Each unconditional price tends to infinity with \(D\) for every fixed \(u,\gamma,b\) and every coupling in the window. No finite \(K\) follows. So (O) and (28) cannot be verified for any \(\alpha\), any density \(q>0\) or any strip slope \(\ell\). The strips (27) do not help, because the prices grow on every fixed strip. The tail is not the problem: the full-sum prices contain it.
- **The prices do not even start the induction.** With \(K(D_j)\) growing like a power of \(D_j\), the paid widths \(\log\gamma/K(D_j)\) in (13) have a finite sum. So (13) and (14) give no lower bound on the entry couplings that tends to infinity.
- **The gain of (Y1) over (J) is asymptotic only.** With equal constants (Y1) is smaller only for \(\log\beta>192\log(1+\log\beta)\), that is \(\beta>10^{603}\).

### 4.3 What the first unpaid line would have to deliver

(Z5) reads \(K\le F(w)\,N_2\), where \(N_2=2D^{-12}\lVert R_Y\rVert_2+\mathcal S(R_Y)\). **A finite uniform bound on \(N_2\) gives a finite \(K\), but (O) needs much more.** The square norm is taken in the full periodic law. It also counts vacuum fluctuations, which are not small like \(s\), and then pays \(e^{w/2}/w\) for them.

| Window | (O) with \(q=1\) needs \(N_2/(1+\alpha)\) below |
|---|---:|
| example, \(u=18\), \(\gamma=3/2\) | \(5.8\cdot10^{-5}\) |
| \(\gamma=1.25\), \(u=11.4\) | \(1.0\cdot10^{-2}\) |
| best over all admissible windows, \(\gamma\approx1.11\), \(u\approx9.57\) | \(2.1\cdot10^{-2}\) |

The two sufficient conditions of RETURN show the same loss. (T1) gives \(K\le9.8\cdot10^6\sqrt{C_H}\) and (V3) gives \(K\le2.0\cdot10^9\sqrt{C_F}\) in the example window. For \(\alpha=4/3\) one would need \(C_H<1.4\cdot10^{-13}\) or \(C_F<3.2\cdot10^{-18}\). RETURN reports the same overcharge in its own chain with known speed one (RETURN:541). (These are my numbers from its formulas; `check-2586/guide/budget.py`, `budget2.py`.)

### 4.4 Order of the limits

- \(u,\gamma\) are fixed first, then \(b\), then \(D\to\infty\). No bound takes \(u\to\infty\). RETURN:366 excludes it explicitly for (N1).
- The constants in (J), (Y1), (Z6), (S5) are absolute or depend only on \(u,\gamma\). Those in (CF) and in the simplified (M) depend on \(b\), which PLAN allows.
- In (BA) the exponent \(A_0\) is fixed before \(D\to\infty\), and then \(k\ge D\) is arbitrary.
- There is no limit in the lattice spacing anywhere in RETURN.

## 5. Competing phases and hidden sectors

I put each comparator into the proved prices and looked for the first statement that would exclude it. **ARGUED** throughout, except where an equation of RETURN is quoted.

| Comparator | What the proved estimates do with it | What has to fail there |
|---|---|---|
| **Coexistence at a finite coupling**, density jump \(\delta\) per site. The occupied level moves at order \(\delta\mathcal V/w\) over a width \(1/(\delta\mathcal V)\). | Nothing excludes it at bounded coupling. (26), (M), the term \(p_a\) in (S5) and the \(1/l_I\) loss in (Z6) all have room for it. At growing coupling (Y2) bounds the jump: \(\delta\le CJ^8\beta^{-49/32}\). | the uniform bound on \(\mathcal S(R_Y)\). The second phase sits at exponentially small update frequency. Vacuum concentration (S2) says nothing about it, as RETURN:528 states. |
| **Critical or Coulomb closing at finite coupling**, one level with \(k_i-k_0\) of order \(\sqrt D\) on a width \(D^{-1/2}\). | It passes every proved bound, also at the largest \(\beta\sim D^{4/3}\): pointwise \(D^{47/24}\) is allowed, and in the mean on that width \(D^{1.23}\). It fits the ordinary part of (S5), and (CC) only asks for \(\Psi_m\ge c'\). | again \(\mathcal S(R_Y)\), whose square would be at least of order \(D\). |
| **Compact U(1)** | (A) to (Y3) use a compact group, the defining action and local frames. The same prices should hold there with other constants. So **nothing proved here separates SU(2) from U(1)**, and RETURN:253 and 1660 say so. | a uniform \(K\) with its tail, if U(1) loses its cold boxes at a finite coupling. |
| **Gapless limit only at infinite coupling** | No conflict. R may hold there. | not a liability of R; the place is X or the exponents. |
| **Hidden spectator or many faint levels** | The restricted sum does not see them. The full-sum prices pay for them. (AG) and (CE) do not. | the tail in (13), if only a restricted price is used. |
| **Pure change of sign of the wave function** | **Excluded** as a carrier of the fast motion: (AA) forces \(d_i\) above the scale of (AH), \(D^{-5/2}\) at bounded \(\beta\). The exclusion weakens exponentially in \(\beta\), with factors from \(e^{-4\beta}\) to \(e^{-11\beta}\). | nothing; this case is out |

**Scope of the companion statement.** (CB) forces a second level only if \(v_i=d_i^2-c_i^2\) stays away from zero and \(m_{4,i}\) is bounded. A level that takes two unequal values escapes it, and the forced level may be much fainter and need not move (RETURN:1503). The ledger text of row 2585, "a broad one needs a companion level (CB)", should carry this condition.

**The surviving case of RETURN:1662 is stated correctly.** It is a requirement on the estimates. It has neither been realized nor excluded in the Wilson law.

## 6. Quantifiers, window, multiplicity, laws

- **Window.** The bounds hold at every hit in the window, not only at the first one, for all \(D\ge D_0(u,\gamma)\), with \(b\) added where stated. (R4) makes the block fit at growing \(\beta\). At bounded \(\beta\) only (26), (M) and the elementary bound \(6\mathcal VF(w)\) apply. The named coupling \(\beta_D(21)\) exists by RETURN:317.
- **Is \(\beta_D(21)\) growing?** RETURN proves only an upper bound and excludes \(\beta\le1/36\). It makes no claim of a lower logarithmic bound (RETURN:859). So (Y1) may never apply along a given sequence, and then the price stays of order \(D^4\).
- **Normalization.** \(k_i=-\mathcal Vy_i\) with \(y_i\) the diagonal of the six face costs at one vertex. Signs, \(\kappa\) and the factor \(D\) agree with PLAN:31–63.
- **Multiplicity.** Every level is counted with its multiplicity, in a real basis that diagonalizes the total compression of \(T'\). (D) and (P) use only diagonal entries, so they hold in that basis. In (AA) and (CC) the real basis is needed, and it is used.
- **Laws.** Which law each estimate uses:

| Estimate | Law |
|---|---|
| (A) to (D), (I) to (K), (N) to (Q2), (U), (Y1) to (Z6) | the actual periodic Wilson law at its own period and coupling |
| signed interval, (M) | the signed one-step path measure of one level, compared with the vacuum by Rayleigh bounds |
| (L), (R1) to (R4) | the vacuum of the original transfer, reached as the long-time limit of the periodic law |
| (T), (V), (W), (X), (Z1) to (Z5), (BA) to (BE) | the same law, with an auxiliary heat-bath chain that leaves it invariant. Its frequencies are not energies. |
| (S2) to (S4) | the vacuum of a perpendicular transfer; transferred to the periodic law only through \(p_a\) |
| (AA) to (AH), (CA), (CB) | the stationary vacuum chain in temporal gauge |
| (CC) to (CF) | the stationary vacuum chain with the time links kept |
| RETURN:903–912 | an artificial Gaussian law, used for nothing else |

I found no place where an estimate under one law is used under another without the stated change.

## 7. Status of the new inputs

| Input | Status | Relation to R |
|---|---|---|
| Uniform bound on \(\mathcal S(R_Y)\) in (Z5), or on the sum in (V2) | **unproved; the first unpaid step** | sufficient for the full-sum R, tail included. No converse is shown. |
| (V3), RETURN:689 | GUESSED | sufficient. Stronger than (V2) needs: it forbids an order-one mass of \(\sigma_Y\) far below \(D^{-2}\), which (V2) tolerates. |
| (T1), RETURN:555 | unproved | sufficient. It tolerates such a mass. |
| \(d_{[4]}=O(D^{-3})\), RETURN:1390 | unproved | sufficient for the restricted sum at bounded coupling only; does not pay the tail. |
| small \(p_a\) in (S5) | unproved | not sufficient: the ordinary term \(D^3(1+\log D)^2/(1+\beta)\) remains. |
| bounds on \(\mathcal M_h\) and \(\Psi_m\) in (CE) | unproved | sufficient only together, for the restricted sum: the product \(\mathcal M_h\sup\Psi_m\) has to be of order \(1/D\). |

- **None of these is shown to be strictly weaker than R on the retained Wilson class, and none is shown equivalent.** They are sufficient, and as far as is known they ask for more than R. RETURN claims no weakening (RETURN:701, 877, 1664).
- Under T-05 and T-13 (section 9.1) the reformulations earn no progress credit. The upper prices are proved lemmas and can be recorded at their exact scope (PLAN:239).
- Relation to the blocked items of G2: none of the inputs is \((3.7)\)/\(L_{\rm low}\), \((BI)\)/\((BI\text{-}\chi)\) or the cylinder tail.

## 8. Kernel record and guides

### 8.1 Kernel

**CHECKED (Lean 4.36.0 kernel, finite scope).** The author's 65 theorems are identities of integers and polynomials, counts and comparisons of exponents:

| File | Theorems | Content |
|---|---:|---|
| `Ward.lean` | 13 | quaternion norm and chord, skew cancellation, dyadic recurrence, centred product rule, the test \(e^9>5041\) |
| `More.lean` | 10 | telescoping at the seam, zeroth order of (R1), counts of edges and wraps, second variation |
| `Filter.lean` | 5 | support of the filters, geometric sum and factors of (V2) and (V3), the bound 24 for the curl square |
| `Soft.lean` | 5 | arithmetic of the Gaussian test |
| `Projected.lean` | 7 | completed square of (X1), trace algebra and return counts of (X4) |
| `LocalWard.lean` | 8 | alternating contractions, cube interchanges, exponents of §15 |
| `Costs.lean` | 10 | squares, radial centring, exponents of §§16–18 |
| `Companions.lean` | 7 | \((a-b)^4\), projection, step sizes, exponents, the count 2982 |

None of them states anything about the Wilson measure, a spectrum, a probability or a limit. RETURN:783 and 1573 say so. The files use `grind`, `omega`, `simp` and `decide +kernel`. Each of them produces a term that the kernel checks, and the axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. Under T-12 this is enough, because the analytic steps are written proofs and use no computation.

**My own receipt.** The only finite count that carries a negative result is the one behind (X4). I recomputed it in the kernel from the curl square on \(\mathbb Z^4\) itself, not from the author's formula. File `check-2586/lean/X4Count.lean`, exit 0, 81 percent free memory, no other Lean process. It proves, per component, \(\operatorname{tr}H^2=54\), \(\operatorname{tr}H^3=528\), \(\operatorname{tr}(\mathcal DH^2)^2=2982\), and the coefficient \(-528+2982/6=-31\). It does not cover the reduction of the Wilson expectation to these traces (RETURN:986–1004), which I checked by hand. Axioms, verbatim:

~~~text
'Check2586.symm_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2586.pinch_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2586.traces' does not depend on any axioms
'Check2586.pinched_square' does not depend on any axioms
'Check2586.coefficient' does not depend on any axioms
~~~

### 8.2 My guides

Scripts and logs are in `check-2586/guide/`. A violation in one of these tests would have refuted a line. Agreement proves nothing (rule 12(h)).

| Test | Result |
|---|---|
| (X4), a second implementation with the real conditional means on tori of side 8 and 10 | coefficients 0, \(-31\), \(+496\), as in the exact count |
| (F), worst case over all co-closed fields, \(R=8,12,16,24\) | centred weights: error times \(R^2\) is 54, 60, 62, 66. Base-point weights: error times \(R\) is 11.7, 14.5, 15.5, 16.2 |
| (W), quadrature on one link | the identity holds to about \(10^{-5}\). The distance of \(R_e\) from \(\mathcal I_U/6\) is \(0.177/\sqrt\beta\) for \(\beta\) from 100 to 6400 |
| (I), (II), full nonabelian finite differences on a cube with \(R=4\) | action error \(O(\delta^3)\), divergence error \(O(\delta^2)\) for fields of size \(\delta\). The first-order colour trace cancels |
| (C), averaged against axial frames, Gaussian limit, \(R=2\) to 32 | variance per colour times \(\beta\): bounded at 0.29 to 0.30 for the averaged frames, \(0.255R\) for the axial tree |
| (Y10) and the constant \(3/2\) | the ratios stay below 0.65 and 0.11. The sum over scales equals \(\frac32(1-\lVert K^{64}e\rVert^2)\) to 15 digits |
| (Y2), (U), heat bath on the actual law, \(8^4\) | \(\beta P=4.629(1),4.529(1),4.506(1),4.501(1)\) and \(\beta^2\operatorname{Var}(A)/\mathcal V=4.9(1),4.4(1),4.4(1),4.7(1)\) at \(\beta=8,32,128,512\). Expected limit \(9/2\) for both |
| (P), (U1), (CA), (CB), (CC) on 260 random transfer families, 90 digits | no violation; the largest ratio of the two sides is 1 up to the precision. Ten families with a vacuum component below \(10^{-25}\) were left out of the tests that divide by the vacuum |
| (R1), 160 Gram kernels | no negative eigenvalue. A control without the second-order term gives \(-0.20\) and \(-0.26\) at \(\beta=0.3\) and 1, so the test has power there. At \(\beta=4\) and 20 it has none |

**My own errors on the way.** In double precision the transfer test showed ratios of 1.17 in (CA) and 1.70 in (CC). This was round-off from vacuum components near zero, and the 90-digit run removes it. The first version of the one-link test cancelled badly for \(t\) below the mean. The first version of the finite-difference test used a pseudo-inverse without a cutoff. The first control of (R1) looked only at \(\beta=20\), where it has no power. All four are corrected in the files.

### 8.3 The author's guides

Both guides were registered before they ran, and they name the estimator, the criterion and the direction (rule 12(h)). Both are upper estimators on models that are not the Wilson law. They cannot decide R, and RETURN:39 and 541 say so. The flag \(2x_i/\beta\) was hit on the two-well rows \(D=48\) and \(96\) and was reported.

## 9. PLAN §3 and the owner's rules

### 9.1 The tests I apply, with their revisions

| Test | Text and revision | Applied to |
|---|---|---|
| T-05, rule 13(d), with T-13 | FINISH:70 (2026-12-02, reapplied in row 2363); FINISH:359 (2026-11-22) | progress credit for (T1), (V3), (Z5) |
| T-06, rules 13(c), (g) | FINISH:70 (2026-12-02), with PLAN:238, 241 | charges, K1–K4, repair |
| T-07, G1′, G2, G3 | `cmteq-owner-decisions-neon.md:65–69`, rows 2337, 2340, 2345; G3 wording of 2026-12-21 | nothing in RETURN needs a gate; X keeps the pass of check 0 |
| T-10, rule 14(b) | FINISH:71 as amended by row 2491 (FINISH:2599): one check by another model | this check; my confirmation of K3 and K4 |
| T-12, exact computation | `GOAL.md:10–19`, rule 13(e) | section 8 |
| Rules 12(e) to (h) | FINISH:69 | guides, (X4), the surviving case |

### 9.2 Tests inside RETURN that could steer or reject work

| Test | Use in RETURN | Verdict |
|---|---|---|
| Guide 1, RETURN:18–39 | warns against assuming a favourable magnetic sign | correct as a warning; rejects nothing |
| Guide 2, RETURN:533–541 | shows that the filtered square norm overcharges | correct; no evidence against R |
| Gaussian test, RETURN:903–912 | shows that (V3) can fail far below \(D^{-2}\) when the sum does not | correct on its own law; not a refutation of (V3) for Wilson |
| **(X4)**, RETURN:971–1021 | rejects one method | **confirmed as K3**, scope in 9.3 |
| (AA), (AH) | excludes the pure sign change | a proved lemma; used at its scope |
| K2-TWIN | cited as a warning | at the checked scope; the unchecked extension to R is not used (RETURN:873) |
| Surviving case, RETURN:875, 1662 | a demand on every estimate | labelled ARGUED and conditional; rejects nothing |
| Stop report, RETURN:1664 | ends the job | consistent with PLAN:237, see 9.6 |

### 9.3 Kill labels

- **K1: none.** Neither the pointwise R nor the line (with (10) and (27)) is contradicted. No Wilson lower bound on the speed is proved.
- **K2: none.** I found no wrong step.
- **K3: one, for a method only.** *Exact statement:* with \(L=1-P\) for the eight-colour update, the comparison \(48\langle\nabla f,\nabla Lf\rangle\ge\mathbb E\lvert C_U\nabla f\rvert^2\) is false for the class of all smooth gauge-invariant scalars, at every sufficiently large \(\beta\), on every sufficiently large even torus. The trial function is \(f=A_{\rm tot}-\frac\epsilon2\lvert\nabla A_{\rm tot}\rvert^2\) with \(\epsilon=1/4096\). *Not excluded:* the comparison with a smaller constant, the comparison on low update frequencies only, (V3), (Z5), R. It rejects no registered line.
- **K4: confirmed for ordinary rounds on R-2583** (rule 14(b)). Two ordinary rounds are used, and neither proved the named inequality at a named coupling. The R text itself says that "a generic bound growing with the volume … is insufficient" (`briefs/R.txt`). I follow the precedent of row 2517.
  - *Open scope question.* (J), (P), (U) and (Y1) are proved lemmas at \(\beta_D(21)\). If such a bound counts as "a proved lemma at a named coupling in the band", the label K4 falls away. The registry keeps this question open for line R of the row 2514 plan, and I do not decide it. **It changes nothing in practice**, because PLAN:238 asks for a new decision before any further slot in either case.
  - *Scope of K4.* It ends ordinary rounds in this allocation. It does not close the line and does not touch X or H.

### 9.4 Charges and remaining rounds

| Liability | Charged | Left |
|---|---|---|
| R-2583 | round one: W (rows 2583, 2584). Round two: row 2585, one return in two sessions; the continuation is part of the same round (PLAN:237) | **0 ordinary rounds** |
| X-2583 | round one: W, conservatively (PLAN:238) | 1 ordinary round, with one continuation |
| H-2583 | round one: W, conservatively (PLAN:238) | 1, held |
| Repair | none used | at most 1 in this allocation; nothing eligible |
| N | none used | at most 1; not needed |

### 9.5 Repair

**None is eligible, and I designate none.** PLAN:241 asks for one changed falsifiable step and a surviving estimate that would then pay the bill.

- The last failure is an unpaid estimate, \(\mathcal S(R_Y)\) in (Z5). That is bare openness, which PLAN:241 excludes. Line M of row 2544 was treated in the same way.
- (X4) is a K3, but it is not the last failure. RETURN went on with other methods in §§15–19 and stopped on open terms, not on refuted ones.
- The obvious change of (X4), a smaller constant, would not pay the bill (argument A1 in section 10). I name no other step that would. The decision does not need A1; the first two points are enough.

### 9.6 The stop report

**Consistent with PLAN:237.** The continuation did the calculations it had set itself: the exact projected form (§14), the sign test (§14.1), the direct subtraction (§15), its effect on the update sum (§16), the occupied-state tests (§§17, 19) and the weaker metric (§18). It applied each of them to the surviving case. It claims neither impossibility nor exhaustion of all methods.

**The footer of check 0 §8.2 is met.** The estimate, the criterion and the direction are fixed before each calculation (RETURN:18, 533, 896). The SU(2) properties are named (RETURN:253, 1115, 1660), and so are the places that fail at coexistence and at a Coulomb closing (RETURN:869, 871, 1660). Prices that grow with \(D\) are reported. The adverse parts are about 5 percent of the text.

**ARGUED: why I cannot name a further discriminating step either.** Every estimate here uses a fixed finite number of local integrations by parts, so it gains only powers of \(\beta\). At a crossing \(\beta\) is at most of order \(D^{4/3}\), and on the usual expectation of order \(\log D\). Such a gain cannot remove \(D^4\). A step that decides the surviving case has to control long distances or long update times, and neither RETURN nor I have one.

### 9.7 Release, and what this verdict means for PLAN §3, rules 5 to 7

| Job | Decision |
|---|---|
| **X** | **RELEASED now.** Body unchanged (`briefs/X.txt`, 90ebdb3d), footer 8.3 of check 0 unchanged. C confirms no K1 on R, so the condition of check 0 §8.1 is met |
| C on X | runs when X returns; not the author's model |
| Resume | only for the one continuation of X under PLAN:237 |
| H | HELD |
| Repair | not released |
| N | not released |
| W, R | done; not to be sent again without a new decision |

- **Rule 5.** R "just remains open", so X is next. The branch "H before X" is not available, because no speed with \(\kappa K\log2/\log\gamma<1\) was proved. While R is open, H gets no slot, also after C on X.
- **Rule 6.** No repair. No use of N. The addition U1 of check 0 is not needed.
- **Rule 7.** Not triggered by this verdict: rule 5 names the response to an open R. **It will be triggered after C on X**, because then the queue is exhausted, unless something in rule 7 comes earlier.
- **What X can and cannot do.** X has value by its own text even if R is open. But a success of X alone does not give (O). The sum on the left of (O) stays without a finite bound.

An optional extra line for the footer of X. It is not a condition of the release.

~~~text
11. R-2583 returned open (rows 2585, 2586). For an ordinary periodic isotropic SU(2) Wilson lattice, for example
    the reference, you may use (A), (B), (C), (K) and (Y2) of library/plan-2583-R-astra63.md at the scope listed
    in section 9.8 of its check. They say nothing about blocked laws or about the auxiliary Q. (T1), (V3), the
    guides, and sections 3 and 10 of the check are not premises.
~~~

### 9.8 Admissible imports after this check

All for the defining SU(2) Wilson action on a periodic lattice. Proved by the author (gpt-6.3-astra), checked here once.

| Result | Scope |
|---|---|
| (A) | any periods at least 3, any positive temporal coefficient, other weights arbitrary |
| (B), (C) | isotropic, \(R^4\le\beta\), no wrap; (Y4) to (Y5) for \(R\le\beta^{9/32}\) |
| (D), (N), (P), (U1) | every \(\beta>0\); supports as stated |
| (K), signed interval, (M) | every \(\beta>0\) for (K) and the interval; \(\beta\ge3/2\), fixed \(b\), large \(D\) for (M) |
| (L), first hit | \(D\ge6\) |
| (R4), (S1) to (S5) | occupied window, large \(D\) |
| (J), (Q1), (Q2), (U), (U4), (Y1), (Y2), (Z6) | large \(\beta\), block fits; whole spectrum |
| (T), (T2), (V1), (V2), (Z1) to (Z5) | large \(D\); auxiliary heat-bath chain; (Z1) to (Z5) at large \(\beta\) |
| (W) to (W3), (X1) to (X3) | identity in (W) at every \(\beta>0\); error bounds at \(\beta\ge1\) |
| (X4) | large \(\beta\), large even tori; adverse use only at the K3 scope of 9.3 |
| (AA) to (AH) | \(r_i\ge1/2\), \(\beta\ge1/36\), large window boxes, real eigenfunctions |
| (BA) to (BE) | \(\beta\theta^2\ge C_{A_0}\log D\), \(k\ge D\) |
| (CA) to (CF) | as stated; (CE), (CF) with \(\mathcal M_h\) and \(\Psi_m\) as data |

**Not admissible:** (T1), (V3), all guides, and sections 3 and 10 of this check. Nothing here is a statement about another gauge group, another action, a continuum limit or the Clay problem.

### 9.9 Lines for the records (suggestions for the team lead)

**Registry, Rejections table.**

~~~text
| Line R-2583 of the row 2583 plan (library/next-plan-2583-astra63.md), the speed of the occupied levels: round one
PLAN section 5 (rows 2583, 2584), round two row 2585 (library/plan-2583-R-astra63.md, two sessions). | T-06 (FINISH
rule 13 (c)/(g)) with PLAN:238 and 241. Check: row 2586, Claude Opus 5.6 max, library/plan-2583-R-astra63-check.md
section 9. | K4: ordinary attempts on R-2583 end; R-2583 stays mathematically OPEN. Not eligible for repair: the last
failure is the unpaid estimate (Z5). One method is K3 at the scope of section 9.3 of that check, (X4). Scope question
open as for line R of the row 2514 plan: whether a bound proved at every coupling counts as a lemma at a named
coupling in the band. | 2586, 2026-12-23 |
~~~

**Ledger notes.**

1. Row 2585, on (CB): add the condition. A companion is forced only if \(v_i=d_i^2-c_i^2\) is bounded below and the fourth moment is bounded.
2. Record (J) next to (Y1). The gain of (Y1) starts beyond \(\beta=10^{603}\) if the constants are equal.
3. The prices do not improve (26) at bounded coupling.
4. A bound of order one on \(\mathcal S(R_Y)\) gives a finite \(K\), but not (O). The numbers are in 4.3.
5. (V3) asks for more than (V2) needs. If somebody returns to this line, the target should be the sum itself.
6. A comment in `Costs.lean` says \(16R\le D\). The theorem uses \(32R\le D\), as RETURN:1572 says.
7. No yardstick change. Neither endpoint moves, and none of the lemmas is a seed estimate.

## 10. Checker additions (new, UNCHECKED; not premises)

No decision rests on these.

- **A1, a smaller constant in (X4) would not pay.** PROVED from the lines of RETURN, unchecked by others. Suppose \(48\langle G,\nabla Lv\rangle\ge c\,\lVert C_UG\rVert^2\) with a fixed \(c>0\) for \(v=P^{2k}Z\), \(G=\nabla v\), in the range of (BA). By (BB), \(\lVert C_UG\rVert\le C\sqrt\beta\,k^{-1}J_k^{1/2}\). The radial pairing RETURN:1462–1468 then gives
\[
 J_k\le C\mathcal V\left(\frac1{\beta^2k^2}+\frac{\beta^{-4}+\beta^{-2}D^{-1}}{k}\right)+\text{err}.
\]
In (V2) the bound for a single band near \(k\sim D^2\) is then still of order \(\mathcal V/\beta^2\) in the square. With \(\beta\le CD^{4/3}\) the resulting price grows at least like \(D^{2/3}\). The frequencies below the polynomial cutoff stay unpaid as well.
- **A2, (V3) implies (T1) at low frequency.** PROVED. If (V3) holds for all \(a_j\ge\delta\), then \(\sigma_Y((a_j/2,a_j])\le64\,a_j^{-2}J_{t_j}\le64\,C_F\mathcal Va_j^2\). Summing gives \(\sigma_Y([0,z])\le2731\,C_FD^4z^2\) for \(z\le z_*\), with no additive constant. (T1) allows an additive constant, so on this range (V3) asks for more.
- **A3, how much of (X4) is excluded.** GUIDE. In the Gaussian limit, over translation-invariant quadratic trial functions, the smallest ratio of the two sides is about 0.777, reached at soft momentum along one axis. So I see no evidence against a constant below that value.
- **A4, a norm without the window loss.** ARGUED. By (N) with a dyadic \(m\ge\gamma u\), a uniform bound on \(\lVert R_Y\rVert_m\) enters \(K\) with the factor \((1+s)^{1/m}(s^{-1/m}+1)/w\) in place of \(F(w)\). In the example window with \(m=32\), a bound of \(10.2\,(1+\alpha)\) would be enough for (O). The support has to fit \(D/m\). This moves the problem to a high moment of an extensive residual. It does not solve it.
- **A5, scaling of (V3).** ARGUED. In the Gaussian limit \(\sigma_Y([0,z])\) is of order \(\mathcal Vz^2/\beta^2\) for \(z\) above \(D^{-2}\), so (V3) has the free scaling. I have no argument against it.

## 11. Limits of this check

- Both readings of RETURN are mine, so they are not independent of each other. The second Ward step (Y12) and the estimates of §§16 to 19 have no second derivation.
- The constants \(C\) in RETURN are existence constants. I computed none of them, except where section 4 gives a number.
- The kernel covers only the finite statements of 8.1. The \(O(\beta^{-1/2})\) error in (X4) is a written estimate that I checked by hand.
- The simulation is small (\(8^4\), 2500 sweeps, four couplings, frames only at \(R=4\)). The transfer test uses small random matrices.
- I did not check again: check 0, Theorem S, the K2-TWIN files, or the November construction. RETURN does not use the last one.
- For earlier charges I rely on the search in check 0 §5.3 and on the registry.
- I made no novelty assessment. I used no unchecked addition of an earlier check. I wrote nothing outside this folder, and I posted and committed nothing.

RESULT: The return passes check C; I found no erroneous line. Proved by the author and checked here: upper prices for the whole occupied spectrum of the periodic SU(2) Wilson transfer at every occupied coupling, \(\beta_D(21)\) included, at large \(\beta\) of order \(D^4(1+\log\beta)^2\beta^{-3/2}\) and \(D^4(1+\log\beta)^8\beta^{-49/32}\) at each point and \(D^2\) in the mean, together with the conditional-update and occupied-state bounds at their stated scopes. Failed: the sharp dissipation comparison, by (X4), a K3 for that method only. R-2583 stays OPEN: no K1, no K2, both ordinary rounds used (K4), no eligible repair. All proved prices grow with the box, so no choice satisfies (O). The first unproved step is a size-uniform bound on the low-frequency sum \(\mathcal S(R_Y)\) in (Z5), RETURN:1259. X can be sent now, text unchanged with footer 8.3 of check 0; H, Repair and N stay held.
