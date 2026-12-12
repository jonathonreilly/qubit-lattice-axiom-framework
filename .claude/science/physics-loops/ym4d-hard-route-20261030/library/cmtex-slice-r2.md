lead: anthropic/claude-fable-5-2/max mac-mini-worker
lease_until: 2026-12-12T19:43Z

# cmtex-slice-r2: round 2 of the slice proof probe (FINISH row 2448)

Provenance: Anthropic claude-fable-5-2, effort max as launched, Mac mini worker, pinned at commit f8fb62703 (a first session at f0989ca7e, started 2026-12-12T05:38Z, wrote only this header; this session restarted the item at 07:43Z). Not an audit. One model. Nothing here is checked by another provider.

Task (brief `ym4d-cmtex-slice2/prompt.txt`, verbatim from `committee/codex-X/brief-slice.txt`): prove or disprove

    sup_U log [ nu_b(Q_U^2) / nu_b(Q_U)^2 ] <= 1/16        (T)

on the nearest-neighbour graph (Z/8)^3 at b = s = 17/20, SU(2), x(g) = Re tr(g)/2.

Round 1 (row 2446, `library/cmtex-slice.md`, gpt-6.3-astra max) returned unresolved. Its first unproved step is the joint remaining log contribution (29) <= 0.0122.

Status of this file: finished for this session at the time of the last line. Verdict: (T) unresolved; see section 6 and the RESULT line. Sections were appended as each step ended, so sections 7 and 8 are later than the verdict section and are referred to from it.

## 0. Log

- 05:38Z start. Read GOAL.md, FINISH.md head (rules 0-14, queue row 2448), the prompt.
- 2026-12-12T07:43Z restart: a new session of the same item, pinned at commit f8fb62703 (the first session, pinned at f0989ca7e, left only the header above and the 05:38Z log line; its lease line read 17:38Z and is replaced by now + 12 h). Re-read GOAL.md, FINISH.md head and rules, row 2448, the prompt.

## 1. Reading record, exact identities, sizes (step 1)

Labels: PROVED (complete written proof here), CHECKED (by me, this run, method named), ARGUED, GUESSED, CITED (file and line). Floating point is a guide only.

**1.1 What was read.** `prompt.txt` first, alone. Then round 1 (`library/cmtex-slice.md`, all 1068 lines), the slab check (`library/cmtex-slab-check.md` L1-L120), the GUIDE's result tables (`library/cmtex-slice-guide.md` L301-L329, CITED only for direction). Round 1's Lean folder `ym4d-cmtex-slice/` is not in this checkout, so its 52 kernel statements cannot be replayed here. I recheck by other means what I use (sections 3 and 8).

Notation as in round 1: b = s = 17/20, u = r_1(s) = I_2(s)/I_1(s) (0.2064 by float), d_n = n + 1, D(Y) = log[nu_b(Y^2)/nu_b(Y)^2], L_V(A) = prod_e k_s(A_e V_e^(-1)), (U^w)_e = w_x U_e w_y^(-1), Phi(r) = 2 I_1(r)/r, kappa = k_s * k_s.

**1.2 Identity I1 (CITED, GUIDE Claim P3, L48-L68; re-derived).** nu_b(Q_U) = nu_b(L_U), and with mu_U := L_U nu_b / nu_b(L_U),

    e^{D(Q_U)} = mu_U(Q_U) / nu_b(Q_U).

mu_U at U = 1 is the fixed-length SU(2) gauge-Higgs measure in unitary gauge (the record has this identification for another object, FINISH line 1010, `library/gap-thermpin-opus.md`).

**1.3 Identity I2 (PROVED here; no match for it in `library/open-core.md`, the FINISH rows, round 1, the GUIDE or the slab check: keyword counts for "relative gauge", "two-tilt", "relative variable" are 0 in the three slice files).** For every b and U,

    e^{D_b(U)} = integral prod_x dw_x exp Gamma_b(w; U),
    Gamma_b(w; U) := log nu_b(L_U L_{U^w}) - log nu_b(L_U) - log nu_b(L_{U^w}).      (I2)

Gamma_b is the truncated two-point function of two tilts in the pure spatial measure. At b = 0 it is the sum over links of log kappa(h_e), h_e = U_e w_y U_e^(-1) w_x^(-1), which is (1.1) of the slab check.

Proof. nu_b(Q_U^2) = integral dg dg' nu_b(L_{U^g} L_{U^{g'}}), because k_s(A_e g_y U_e^(-1) g_x^(-1)) = k_s(A_e ((U^g)_e)^(-1)). nu_b is invariant under A -> A^h (GUIDE P3), and L_V(A^h) = L_{V^{h}}(A) with the same convention, so nu_b(L_{U^g} L_{U^{g'}}) = nu_b(L_U L_{U^w}) with w = g^(-1) g', and nu_b(L_{U^w}) = nu_b(L_U). Haar invariance removes g. Divide by nu_b(L_U)^2 = nu_b(Q_U)^2. QED.

Pointwise form (PROVED). For unit quaternions, x(B) + x(B h) = <B, 1 + h^(-1)>, so

    k_s(B) k_s(B h) = kappa(h) k_{t}(B c^(-1)),  t = s |1 + h| = s sqrt(2 + 2 x(h)),  c = (1 + h^(-1))/|1 + h|,

hence nu_b(L_U L_{U^w}) = prod_e kappa(h_e) . nu_b(prod_e k_{t_e}(A_e (c_e U_e)^(-1))): at fixed w the two tilts are one tilt with link-dependent strength t_e in [0, 2s] and background c_e U_e.

**1.4 Identity I3 (PROVED, one line).** With pi_j(dA) proportional to Q_U^j dA (Haar reference) and H = sum_p x(A_p),

    D_b(U) - D_0(U) = Lambda_2(b) - 2 Lambda_1(b) + Lambda_0(b),  Lambda_j(b) = log E_{pi_j} e^{bH}.

So d/db D_b = sum_p [E_2 - 2 E_1 + E_0](x(A_p)) at coupling b, a second difference in the number of copies.

**1.5 The slab picture (PROVED, by inspection).** k_s(A_e g_y U_e^(-1) g_x^(-1)) is a Wilson plaquette factor at coupling s on the plaquette with sides A_e, g_y, U_e, g_x. So Z_2 is the partition function of a slab of three time layers: fixed U on top and bottom, A in the middle with spatial coupling b, vertical links g and g'. D is the interaction of the two fixed boundaries through the middle layer. All couplings equal 17/20. The lane's proved strong endpoint for the four-dimensional bare Wilson gas is 816009490/10^9 on tori of even periods at least 26 (FINISH line 73, the yardstick); 17/20 is above it and the period here is 8. No result on file covers this slab.

**1.6 Sizes (GUESSED from leading orders by hand float; a guide, not a proof step).** At U = 1:

| Class of two-copy terms | Size at U = 1 |
|---|---|
| same square in both copies, exact one-face law: 16 u^8 Var_{k_b}(x) . 1536 | 0.0185 (b = 0: 0.0202) |
| two different squares, spatial correlation (GUIDE: Var H = 361.44 against 1536 . 0.229) | 0.0005 |
| domino hexagon in one copy, one of its squares in the other, one face | 0.0043 |
| skew hexagon against a square, two faces | 0.0006 |
| hexagon against hexagon (same, or sharing a square) | 0.0005 |
| octagon against a square, two faces | 0.0006 |
| rest | below 0.001 |

Sum: D_b(1) is about 0.027, against 0.0207 at b = 0 (slab check 1.3) and the GUIDE's sampled lower value 0.0232 +- 0.0014 from the square direction alone. If the supremum is at U = 1, the margin of (T) is a factor of about 2.3. I found no reason to expect a violating U: at b = 0 the supremum is at U = 1 (slab check Lemma D), and the b-dependent part is about 0.006.

**1.7 Where the budget sits (ARGUED).** One temporal cycle of length l has sup norm 4 u^l and there are about 4.68^l of them per site; 4.68 u = 0.97. So the one-copy exponent log Q_U has no usable sup-norm expansion at s = 17/20 (Q_1(1) is the O(4) model at 91 percent of its critical coupling 0.936). Squared, the ratio is 4.68 u^2 = 0.20. Every proof has to treat the remainder in L^2 of the two-copy system, with exact Haar orthogonality on the links that carry temporal labels. This is the content of round 1's first unproved step.

Section 1 written at 08:33Z (date -u).

## 2. The unpaid term in exact forms, and where each cheap route fails (step 2)

Kind of result: exact identities (PROVED, each in a few lines) and short obstruction notes. No bound on (29) is proved in this section. The obstruction notes are sketches for direction (FINISH rule 12 (f)); none is checked by another provider, and none closes a route.

**2.1 Variance form (PROVED).** Q_U is positive and bounded. Put L = log Q_U and Lambda(t) = log nu_b(Q_U^t). Then Lambda''(t) = Var_{nu^(t)}(L) with nu^(t) proportional to Q_U^t nu_b, and

    D(Q_U) = Lambda(2) - 2 Lambda(1) + Lambda(0) = integral_0^2 (1 - |t - 1|) Var_{nu^(t)}(L) dt <= sup_{0<=t<=2} Var_{nu^(t)}(log Q_U).      (V)

So (T) follows from a variance bound 1/16 for one function, log Q_U, under the measures Q_U^t nu_b. The same computation with Phi(t) = log nu_b(P^{2-t} Q_U^t), for any positive P, gives

    Xi(Q, P) := log [ nu_b(Q^2) nu_b(P^2) / nu_b(Q P)^2 ] = integral_0^2 (1 - |t - 1|) Var_{P^{2-t} Q^t nu_b}(log(Q/P)) dt.      (V')

**2.2 Round 1's (30), rechecked, and its cheapest row (PROVED; the algebra of (30) re-derived line by line).** With eta_j = P^j nu_b / nu_b(P^j), R = Q/P, rho = d eta_1 / d eta_2: eta_2(rho) = 1 and eta_2(rho^2) = e^{D(P)}; nu_b(Q^2) = nu_b(P^2) eta_2(R^2); nu_b(Q) = nu_b(P) eta_2(R rho) >= nu_b(P) eta_2(R)(1 - c d) by Cauchy-Schwarz on the centred factors, with c = sd_{eta_2}(R)/eta_2(R) and d = sqrt(e^{D(P)} - 1). Hence D(Q) <= D(P) + log(1 + c^2) - 2 log(1 - c d), which is (30). Note c^2 = e^{Xi(Q,P)} - 1.

Take P = prod_p q_p, the square product of round 1's (4), with round 1's bound D(P) <= B_sq (its (28) paragraph "Square and chord prices"). B_sq = 1536 a^2 [0.234 + 0.0024 ((4/3)^2 (15/4) + 0.51)] with a = 73/10000 is 502039761/24414062500 = 0.0205635... (exact fraction by `ym4d-cmtex-slice2/recheck1.py`), so d < 0.14415. Then c <= 0.105 gives log(1 + c^2) - 2 log(1 - c d) <= c^2 + 2 c d/(1 - c d) < 1/16 - B_sq, using log(1+x) <= x, -log(1-x) <= x/(1-x) and d^2 = e^{B_sq} - 1 <= B_sq + B_sq^2/(2(1 - B_sq)); the three rational inequalities are kernel-checked (`Budget.lean`, section 6.3; by float the threshold is near c = 0.1059). Also Xi <= 0.01096 gives c^2 = e^{Xi} - 1 <= 0.105^2 (same file). So:

    (REM-P)   sup_U Xi(Q_U, P_U) <= log(1 + 0.105^2) = 0.01096...   implies (T), given D(P) <= B_sq.

This row is not in round 1's table (its rows are M_w, M_7, M_*, with c at most 1/40, 0.028, 0.03). By (V'), (REM-P) follows from a variance bound 0.0109 for log(Q_U/P_U), the exponent of all temporal supports other than single squares, under the measures P^{2-t} Q^t nu_b, 0 <= t <= 2. GUESSED size of Xi(Q_1, P_1): about 0.0005 (hexagons 4 u^12 . 11264 = 0.00027, plus hexagon pairs through a common square about 0.0002). So the margin of (REM-P) is about 20 in variance. For round 1's row M_w the needed c^2 is 0.000625 against a GUESSED true value near 0.000015: about 40. Both rows ask the same thing: an L^2 bound, to all orders, for a remainder whose sup norm is of order one.

**2.3 A differential form in b (PROVED).** Write nu = nu_beta, f = Q_U/nu(Q_U), chi2 = nu(f^2) - 1 = e^{D_beta} - 1, H = sum_p x(A_p), and the probability measures mubar = f nu, theta = (f - 1)^2 nu / chi2. Then

    d/d beta log chi2 = E_theta(H) - 2 E_mubar(H) + E_nu(H).      (DB)

Proof. d/d beta nu(G) = nu(G H°), H° = H - nu(H). So (e^D)' = nu(f^2 H°) - 2 nu(f^2) nu(f H°), and nu(f^2 H°) = nu((f-1)^2 H°) + 2 nu(f H°). QED.
Consequence with the slab check's proved Haar value chi2_0 <= 0.0391: (T) holds if the right side of (DB) is at most 0.589 for every beta in [0, 17/20] and every U. The right side vanishes when f is log-normal jointly with H; it is a normalized third cumulant. GUESSED size: about 0.25 at beta = 0 (from the hexagon-square term 0.0051 against 0.0207). The two extensive pieces E_theta(H°) and 2 E_mubar(H°) are each about 5.8 at U = 1 (GUIDE: shift 2.88) and cancel.

**2.4 Obstruction notes (ARGUED sketches, unchecked; each concerns one proof style only).**

- O1, pointwise control of log Q_U fails. At A = U = 1 the vertex integral is the O(4) model at coupling 17/20. The random-walk majorant of its two-point function converges only below N/(2d) = 2/3. So no bound on the link response of log Q_U that is uniform in A can be summable; any estimate must average over A together with the vertex fields.
- O2, a Hoelder transfer from Haar to nu_b fails. The density W = d nu_b/dA has Haar log-variance 1536 b^2/4 = 277. A split with exponents (1 + eps, 1/eps) costs a factor exp(139 eps) and asks for moments of order 1/eps of the remainder; at eps = 1/139 the moment order is 139, and the square product alone has Haar moments E P^{2q} of order exp(0.04 q^2). Local versions lose Haar orthogonality between overlapping supports.
- O3, a Poincare inequality cannot give (T) at leading order. For gauge-invariant functions under Haar the sharp constant is 1/12 (four links, eigenvalue 3 each, radius-one metric on S^3), and it is attained by square characters. Any link-wise tensorization of the variance loses the factor 4 on the square term, against a margin of 2.3. Used on the remainder only, it asks for the L^2 norm of the gradient of log(Q/P), which is O1 again.
- O4, the selected-link device of round 1 does not extend as it stands. With unselected links held fixed, a temporal strand on an unselected link is not integrated, so its term is charged in sup norm. Round 1's chords are exactly the loops with two selected links. A loop with no selected link (the planar 2-by-2 perimeter, round 1 L1064) is charged 4 u^8 with no pairing; a loop with 2k selected links is a strand through 2k integrated nodes, and the pairing components are then ribbon graphs, not cyclic walks. (Lemma POLY in section 4 treats these loops; the sup-norm charge for loops with no selected link remains.)

**2.5 What a complete proof needs (ARGUED).** A polymer expansion of the three-layer slab of 1.5, with exact Haar integration on every link that carries a temporal label and on the vertex fields, an activity bound with the right dimension factors (price about u per unpaired temporal link, u^2 per paired link, r near u_b per face), and exact values for the square sector (round 1's (4)) and the hexagon-square sector (0.0043 at U = 1). Crude activity bounds do not converge here: with the bound "integral at most 1" a one-copy loop filled by a strip of faces costs (2u)^2 (2 u_b) = 0.069 per two links against an entropy of 21.9. I did not build this expansion. It is the first place where this line needs a further estimate.

Section 2 written at 08:45Z (date -u).

## 3. What of round 1 was rechecked (step 3)

Script `ym4d-cmtex-slice2/recheck1.py` (0.2 s, no lock needed; floats are guides, the fraction is exact).

- CHECKED (own float series): u = r_1(s) = 0.2063784701, r_2 = 0.0288072, r_3 = 0.0030335; 4 u^4 = 0.0072563 < a = 73/10000; Var_{k_b}(x) = 1 - 3u/b - u^2 = 0.229013 < 0.48^2; Phi(2s)/Phi(s)^2 = 1.177986.
- CHECKED (own depth-first count on the torus): 1536 squares, 11264 hexagons, 106176 simple eight-cycles = 105984 contractible (207 per site) + 192 straight winding lines.
- CHECKED (exact fraction): B_sq = 502039761/24414062500.
- PROVED again here: the algebra of round 1's (5) and (30) (section 2.2), and round 1's pairing bound (1), which is the case k = 2 of Lemma POLY in section 4 (the Haar pairing formula, the two symmetrizer averages, the Cauchy-Schwarz step and the count of labelled pairings per walk multiset).
- CHECKED (own enumeration on the selected-link graph, `ym4d-cmtex-slice2/recheck2.py`, exact integers and fractions; appended after section 6): 1536 faces, 768 selected links, G simple and 4-regular; cyclic non-backtracking words through a prescribed first arc at lengths 4, 6, 8, 10: 1, 2, 25, 130, and with zero mark 0, 2, 1, 10 (round 1's table L554); D_6 = 4265 and 1289 from round 1's formula; B_*(6/25) = 0.0023766 < 0.0024 with round 1's series A, Z, J. CHECKED by hand: the one-face identity d^2 log m/d lambda d mu = Var_{k_b}(h_p)/m^2 and the numbers (0.48 a + 8.10^-6)^2/0.996^2 < 0.234 a^2, 0.212 e^{0.1 + 8.0.0024} < 0.24.
- Rebuilt later in section 8: the exploration argument behind round 1's (2), its tree bound for (3) and the derivative majorants in (4). Read, not re-derived: its open-path tables and everything from its (6) on. Round 1's Lean files are not in this checkout. D(P) <= B_sq is rebuilt in section 8. No lemma of sections 4-5 depends on it; section 2.2 and Theorem E do.

## 4. Lemma POLY: Haar pairing for strands through any even number of integrated links (step 4)

Kind of result: a new lemma with a complete proof (PROVED), a sharpness check (PROVED by example) and a floating-point falsifier test (guide). It is not a bound on (29). It removes the limit that round 1 names at L1064 ("a selection gives zero, four or eight selected links and never the two required by the chord estimate"). Novelty check: no match for "polygon", "k-gon", "row walk" or a strand through more than two integrated nodes in `library/open-core.md`, the FINISH rows or the library notes that round 1 cites (keyword counts 0; "index circuit" occurs only in round 1 for two-node strands). Credit: the method is round 1's proof of its (1) (gpt-6.3-astra), which specializes the strand projector of rows 2097/2101 and the two-colour walks of `gap-walks-push-astra62.md` and `gap-effkp-fable.md`; the Haar pairing is the Brydges-Frohlich-Seiler loop method cited in the slab check.

**4.1 Setting.** N is a finite set of nodes; g_i in SU(2), i in N, are independent Haar variables. A strand block beta has a label n_beta >= 1, an even length k_beta >= 2, nodes i(beta, 1), ..., i(beta, k_beta) (repeats allowed) and fixed T_{beta,1}, ..., T_{beta,k} in SU(2). Its word is alternating:

    W_beta = g_{i(1)} T_1 g_{i(2)}^(-1) T_2 g_{i(3)} T_3 ... g_{i(k)}^(-1) T_k,     F = prod_beta chi_{n_beta}(W_beta).

A pass is one of the n_beta tensor factors of a block; a corner is a pair (pass, visit). Let 2 s_i be the number of corners at node i (if it is odd for some i the integral of F vanishes). A pairing M = (M_i) gives at each node a perfect matching of its corners with no pair inside one (block, visit); frak-M is the set of pairings. Each pass has k/2 row segments (from an even visit to the next odd visit, cyclically) and k/2 column segments (from an odd visit to the next even one). F_row(M) is the number of cycles of the graph on corners whose edges are the row segments and the pairs of M (every corner has one of each, so the graph is a disjoint union of cycles; call them row walks). F_col(M) is the same with column segments.

**4.2 Lemma POLY (PROVED).**

    | integral F prod_i dg_i | <= prod_i 1/(s_i + 1)! . [ sum_{M in frak-M} 4^{F_row(M)} ]^{1/2} . [ sum_{M in frak-M} 4^{F_col(M)} ]^{1/2}.      (P1)

Price form: sum_i s_i = K, the number of row segments (= the number of column segments), so prod_i 1/(s_i+1)! = 2^{-K} prod_i theta(s_i) with theta(s) = 2^s/(s+1)! <= (2/3)^{s-1}. Each row segment carries 1/2 and each closed row walk carries 4; the same for columns; the two sides enter through a geometric mean.

Counting form: the labelled pairings with a given unlabelled multiset of row walks number exactly prod_beta (n_beta!)^{k_beta/2} / prod_l p_l^{h_l} h_l! (p_l the period multiplicity of walk type l, h_l its number of copies). Hence

    sum_M 4^{F_row(M)} = prod_beta (n_beta!)^{k_beta/2} . sum over multisets of unlabelled cyclic row walks of prod_l (4/p_l)^{h_l} / h_l!,      (P2)

where a row walk is a cyclic sequence of row-segment types (block, j), each type used n_beta times in all, consecutive segments meeting at a common node and not at one (block, visit).

For k_beta = 2 for all beta the two graphs coincide and (P1)-(P2) are round 1's (1) before prices.

Proof. (a) Pairing formula. For 2s matrix elements of one Haar g, integral prod_c g_{alpha_c beta_c} dg = (1/(s+1)!) sum over perfect matchings M of prod_{{c,c'} in M} eps_{alpha_c alpha_c'} eps_{beta_c beta_c'}, eps the alternating 2-form. Derivation: for a standard Gaussian q in R^4 the matrix Q = q_0 + i q.sigma has E Q_{alpha beta} Q_{alpha' beta'} = 2 eps_{alpha alpha'} eps_{beta beta'} (check the four entry types), Q = |q| g with |q| independent of g, and E |q|^{2s} = 4 . 6 ... (2s+2) = 2^s (s+1)!; apply Wick. An inverse is g^(-1) = eps g^T eps^(-1), one matrix element of g with its two indices exchanged and fixed unitary factors eps.
(b) Symmetrizers. chi_n(W) is the trace of S W^{tensor n} on (C^2)^{tensor n}, S the symmetrizer. S commutes with X^{tensor n} and S^2 = S, so S may be put on both sides of every factor (g^{+-1})^{tensor n}. At node i collect all its visits. By (a) the integral of the tensor product of the factors S g^{tensor n} S is (tensor S) [(1/(s_i+1)!) sum_M |eps_M><eps_M|] (tensor S), the ket on row indices of g and the bra on column indices. If M pairs two corners of one (block, visit), (tensor S)|eps_M> = 0 by antisymmetry. Otherwise (tensor S)|eps_M> is the average of |eps_{sigma M}> over sigma in the product of the symmetric groups of the visits, and the same on the bra with an independent tau. So the node integral is (1/(s_i+1)!) sum_{M admissible} E_{sigma,tau} |eps_{sigma M}><eps_{tau M}|.
(c) Row and column circuits. At a + visit the strand enters at the row index of g and leaves at its column index; at a - visit it enters at the column index and leaves at the row index (by g^(-1) = eps g^T eps^(-1)). The word alternates, so every segment joins two column indices (after a + visit) or two row indices (after a - visit), through a fixed unitary (T, eps T, or a transpose). Pairs join rows to rows and columns to columns through eps. So the contraction is C_row(sigma M) C_col(tau M), where C_row is a product over the row walks of traces of products of 2-by-2 unitaries; each has modulus at most 2. Hence
    | integral F | <= prod_i 1/(s_i+1)! . sum_M a(M) b(M),  a(M) = E_sigma 2^{F_row(sigma M)},  b(M) = E_tau 2^{F_col(tau M)}.
(d) Cauchy-Schwarz over M, then Jensen: a(M)^2 <= E_sigma 4^{F_row(sigma M)}, and M -> sigma M is a bijection of frak-M, so sum_M a(M)^2 <= sum_M 4^{F_row(M)}. The same for b. This is (P1).
(e) Count. Relabel the passes of block beta independently for each row-segment index j (this permutes corners inside the visits 2j and 2j+1 at once, so it maps frak-M to itself and keeps the unlabelled row walks). Two pairings with the same unlabelled row walks differ by such a relabelling. A relabelling that fixes M acts on each cyclic walk by a rotation through a multiple of its primitive period or permutes equal walks; a reflection is impossible because it would fix a segment with its ends exchanged (the ends lie in different visits) or a pair (its corners would lie in one (block, visit)). This gives (P2). QED.

**4.3 Sharpness and test.** With all labels 1 and one admissible pairing the bound is prod_i 1/(s_i+1)! . 2^{F_row + F_col}, and it is attained at identity transports whenever no eps sign occurs. Examples (identity transports, values by hand from (a)): a 4-gon on nodes 1,2,3,4 with 2-gons on (1,2) and (3,4): (1/2)^4 . 2^{1+2} = 1/2; two 4-gons on the same nodes: (1/2)^4 . 2^{2+2} = 1. Falsifier test `ym4d-cmtex-slice2/poly_test.py`, log `poly_test.log` (16 instances, 3 . 10^6 Haar samples each, under the numeric lock at 75 percent free memory): eight block systems (4-gons, 6-gons, labels 1 and 2, a block that visits a node twice), each with random and with identity transports. Largest (|MC| - 4 sd)/bound = 0.998; the four unique-pairing instances at identity transports give |MC|/bound = 1.000, 1.001, 1.000, 0.998 (sd 0.0006). No violation.

**4.4 Every lattice loop is an alternating polygon (PROVED).** Use round 1's selection: C sites have all coordinate parities equal, D sites the others; a link is selected iff it joins two D sites, and unselected iff it joins a C site and a D site (a C site has six unselected links; a D site has four selected links in its two majority directions and two unselected links along its minority axis). Orient every link from its even end to its odd end. A closed lattice walk alternates between even and odd sites, so it traverses consecutive links with opposite signs. Unselected links on a walk occur in consecutive pairs (in and out of a C site, where all links are unselected), so between two successive selected links of a closed walk there is an even number of unselected links. Hence the selected links of any closed lattice walk alternate in sign, and their number is even. With the unselected links held fixed, tr(A_omega) for a closed walk omega with 2m >= 2 selected-link visits is a label-1 strand block with k = 2m, and Lemma POLY applies to any product of face characters and loop traces. A loop with no selected link is a fixed number of modulus at most 2.

Consequence for prices (PROVED from (P1), by Cauchy-Schwarz over configurations). In each of the two walk systems (row, column) a loop omega with coefficient c_omega appears as m chords, each joining two successive selected links of omega, with total price |c_omega| 2^{-m}; a face of label n has price d_n r_n n!/2^n as in round 1. A sum over configurations of |coefficient| . |integral| is at most the geometric mean of the two walk-system sums. The translation by (1,1,1) keeps the selection, exchanges even and odd sites, and so exchanges the two systems.

Worked check (hand). A domino hexagon gamma whose common link is unselected has four selected links: the two selected links of each of its squares p, q. In one system its chords are the pairs spanned by p and by q; with one traversal of p and one of q this gives two closed walks of length 2: |c| 2^{-2} (4 r)(4 r) = 4 |c| r^2. In the other system the chords join a selected link of p to one of q, and with p, q they form one closed walk of length 4: |c| 2^{-2} . 4 r^2 = |c| r^2. Geometric mean: 2 |c| r^2 = 4 u^6 r^2 |x(U_gamma)| for c = r_1^6 chi_1(U_gamma). The exact value of this one-copy term is 4 u_b^2 u^6 x(U_gamma) (two faces at 2 u_b, the common link gives 1/2). With r in place of u_b the bound is attained.

**4.5 Counts in one selection (CHECKED, exact enumeration, `ym4d-cmtex-slice2/polygons.py`; appended after section 5).** For all simple cycles of length 4, 6, 8 on (Z/8)^3: no violation of evenness or of sign alternation of the selected links. Number of selected links k per cycle:

| Length | k = 0 | k = 2 | k = 4 | k = 6 | k = 8 |
|---|---|---|---|---|---|
| 4 (1536 squares) | 0 | 1536 | 0 | 0 | 0 |
| 6 (11264 hexagons) | 0 | 6144 | 4608 | 512 | 0 |
| 8, contractible (105984) | 384 | 23040 | 60672 | 19968 | 1920 |
| 8, straight winding lines (192) | 96 | 0 | 0 | 0 | 96 |

The 6144 hexagons with k = 2 are round 1's good chords of one selection (4608 dominos and 1536 skews, its L302). The other 5120 hexagons, which round 1 reaches only through the average over four selections with doubled coefficients, are 4-gons and 6-gons of Lemma POLY in the same selection. Of the contractible octagons only the 384 planar 2-by-2 perimeters through C sites have no selected link in a given selection (each of the 1536 such perimeters in exactly one of the four selections); every other octagon is a polygon with k >= 2.

Sections 3 and 4 written at 09:07Z (date -u).

## 5. Route E: the unpaid term as joint cumulants of loop functions under one spatial measure (step 5)

Kind of result: two lemmas and one reduction, each PROVED; the reduction ends in one absolute-convergence bound, (E-b), which is NOT proved. This is a reduction whose new input is open, so by FINISH rule 13 (d) it is not recorded as progress on (T). It is recorded because it replaces a statement about a function with no convergent expansion ((29)) by a sum of terms that Lemma POLY prices.

**5.1 Lemma LOOP (PROVED): the vertex integral is a signed sum of loop traces.** Orient links from even to odd sites. Let n: E -> N have finite support, 2 s_x = sum of n_e over links at x. A pass is (e, a) with 1 <= a <= n_e. A vertex pairing M gives at each vertex a perfect matching of the pass-ends there, with no two passes of one link paired. Then

    integral prod_x dg_x prod_e chi_{n_e}(A_e g_y U_e^(-1) g_x^(-1)) = prod_x 1/(s_x+1)! . sum_M E_{sigma,tau} [ Aloop(sigma M; A) . Uloop(tau M; U) ],

where sigma, tau are independent uniform relabellings of the passes of each link at each of its two ends, Aloop(M'; A) = prod over the closed walks omega of M' of (+-) tr(A_omega), and Uloop(M'; U) = prod over the closed walks omega' of M' of (+-) tr(U_omega'). A closed walk of M' is a cyclic sequence of passes in which successive passes are paired at a common vertex; it never uses one link twice in a row. (If some 2 s_x is odd the integral is 0.)

Proof. Apply steps (a)-(c) of 4.2 with the vertices as nodes and the links as blocks: the word g_y U_e^(-1) g_x^(-1) A_e has a + visit at the odd end y and a - visit at the even end x; its row segment (from x to y) carries A_e and its column segment carries U_e^(-1). A row circuit is a trace of a product of matrices eps^(-1) A_e or their transposes joined by eps; since eps A^T eps^(-1) = A^(-1), it is +- the trace of the holonomy of A along the closed walk. The same on the column side with U. QED.

Special case (PROVED). If n_e <= 1 for all e there are no relabellings, the row and column walks coincide, and with K = |supp n| = sum_x s_x:

    prod_e d_{n_e} r_{n_e} times the integral = sum_M prod_x theta(s_x) prod_{omega} [ sgn_omega u^{|omega|} tr(A_omega) tr(U_omega) ],   theta(1) = 1, theta(2) = 2/3, theta(3) = 1/3,

with sgn_omega = +-1 the product of the two circuit signs. For a simple cycle this is r_1^l chi_1(A_gamma) chi_1(U_gamma), as in round 1 L39. CHECKED by hand on two squares p, q meeting at one vertex: the formula gives (2/3) u^8 [tr A_p tr U_p tr A_q tr U_q + tr(A_p A_q) tr(U_p U_q) + tr(A_p A_q^(-1)) tr(U_p U_q^(-1))], all three signs +, and this equals the direct value 4 u^8 E_g[tr(A_p g U_p^(-1) g^(-1)) tr(A_q g U_q^(-1) g^(-1))] = u^8 (16 X + (16/3) Y), X the product of the four scalar parts, Y = (a.b)(u.w) the product of the two inner products of vector parts. I did not prove that sgn_omega = + in general; only absolute values are used below.

**5.2 Proposition JOINT (PROVED): a pairing bound for every joint support.** Fix the unselected links. Let m be face labels and n^1, n^2 temporal labels of the two copies. Let M run over the vertex pairings of both copies (as in 5.1); M determines the A-loops, each with an even number of selected-link visits (4.4). Let N run over the pairings of the corners at the selected links (face passes and loop visits) with no two passes of one face paired. F_row(M, N) and F_col(M, N) count the row and column walks of Lemma POLY for the faces and the A-loops of M; F_U(tau M) counts the U-loops; z_0(M) is the number of A-loops with no selected link. Then

    | integral prod_{l selected} dA_l prod_{c,x} dg^c_x  prod_p chi_{m_p}(A_p) prod_{c,e} chi_{n^c_e}(A_e g^c_y U_e^(-1) (g^c_x)^(-1)) |
        <= prod_{c,x} 1/(s^c_x+1)! . prod_l 1/(s_l+1)! . [S_row S_col]^{1/2},
    S_row = sum_M 2^{z_0(M)} E_tau[2^{F_U(tau M)}] sum_N 4^{F_row(M,N)},   S_col likewise.

Proof. By 5.1 the vertex integral is sum_M ubar(M) E_sigma[Aloop(sigma M; A)] with |ubar(M)| <= u(M) := E_tau 2^{F_U(tau M)}, and u(sigma M) = u(M). For each fixed M', Lemma POLY with the faces and the A-loops of M' as blocks (loops as label-1 blocks, 4.4) bounds the integral over the selected links by prod_l 1/(s_l+1)! 2^{z_0} [R(M') C(M')]^{1/2}, R(M') = sum_N 4^{F_row(M',N)}. Sum over M, use that M -> sigma M is a bijection and u is invariant, and apply Cauchy-Schwarz with weight u. QED.

Reading. With all labels 1 the price of a temporal link pass is d_1 r_1/2 = u, a U-loop costs 2, a face traversal costs at most r as in round 1's (1), a closed row walk costs 4, and a loop with m >= 1 selected pairs enters each system as m chords with the further factor 2^{-m}. Round 1's chord price for a hexagon with two selected links, u^6 . 2 . (1/2) = u^6 = |b_c|/4 at b_c = 4 u^6, is the case m = 1.

**5.3 The reduction (PROVED): (T) follows from D(P) <= B_sq and one absolutely convergent cumulant sum.** Notation: k^(z) = sum_n z^n d_n r_n chi_n for 0 <= z <= 1. It is positive (k_s convolved with the Poisson kernel (1 - z^2)/(1 - 2 z cos theta + z^2)^2). Q_z, q_p^(z), P_z are the objects of round 1 built from k^(z). A temporal polymer tau is a connected labelled subgraph; zeta_tau(A) = prod_e d_n r_n times its vertex integral; polymers are compatible when their supports share no vertex; Q_z = sum over compatible families of prod_tau z^{|tau|} zeta_tau, |tau| the total label. phi^T is the Ursell coefficient of a cluster (a multiset with connected incompatibility graph). frak-J is the set of clusters that are not supported on one square. eta_2 = P^2 nu_b / nu_b(P^2) with the true P (z = 1). kappa_{eta_2} denotes a joint cumulant under eta_2.

    M_E := sum_{j >= 2} (2^j - 2) sum over multisets {C_1, ..., C_j} of frak-J of (1/symmetry factor) prod_i |phi^T(C_i)| . |kappa_{eta_2}(zeta_{C_1}, ..., zeta_{C_j})|.

Theorem E. If M_E is finite then Xi(Q_U, P_U) <= M_E. Hence, by 2.2, (T) follows from D(P) <= B_sq together with

    (E-b)   M_E <= 0.01096 for every U.

Proof. Put R_z = Q_z/P_z and Xi(z) = log eta_2(R_z^2) - 2 log eta_2(R_z); Xi(1) = Xi(Q, P) and Xi(0) = 0. Q_z and P_z are entire in z, P_z has no zero near [0, 1] (|q_p^(z) - 1| < 1/100 there), and Q_z > 0 on [0, 1], so eta_2(R_z) and eta_2(R_z^2) are analytic and positive on [0, 1] and Xi is analytic on a neighbourhood of [0, 1]. As formal power series in z with bounded functions of A as coefficients, log Q_z is the cluster series sum_C phi^T(C) z^{|C|} zeta_C, log P_z is the sum of the clusters supported on one square, so R_z = exp(sum_{C in frak-J} phi^T(C) z^{|C|} zeta_C); each coefficient is a finite sum. Then log eta_2(R_z^t) is, coefficient by coefficient, sum_{j>=1} t^j times the multiset sum of prod phi^T z^{sum |C_i|} kappa_{eta_2}(zeta_{C_1}, ..., zeta_{C_j}) / symmetry factor, and in Xi(z) the weight is 2^j - 2, which kills j = 1. If M_E is finite this series converges absolutely for |z| <= 1; it agrees with Xi near 0, hence on [0, 1) by analytic continuation along the segment, and at z = 1 by continuity. QED.

No pointwise convergence of the cluster series of log Q_U is used. (It is not expected: section 2.4, O1.)

**5.4 What (E-b) asks, and its size (GUESSED by hand float at U = 1).** Joint cumulants under eta_2 are connected sums of the spatial cluster expansion of round 1 with the functions zeta_C inserted; by 5.1 each zeta_C is a signed sum of products of loop traces with coefficients of size u per link pass, and by 5.2 every integral that occurs is priced by closed row and column walks. Leading terms of M_E: the same hexagon twice, 4 u^12 . 11264 = 0.00027; two dominos through a common square, about 0.0002; an octagon against the hexagon it contains, about 0.00013; the rest smaller. Guess: M_E is about 0.0008, against 0.01096 allowed. Round 1's own centred chord estimate (its (13), hexagons only, with coefficients doubled by the selection average that Lemma POLY makes unnecessary) is 0.0107.

**5.5 What is missing for (E-b) (ARGUED).** (i) A bound for joint cumulants under eta_2 of several loop-product insertions: round 1's rooted block and tree sums ((6), (10)-(13), (23)-(24)) redone on the row system with chord families from all closed walks, where one insertion owns several chords that must all be closed. (ii) The sum over frak-J in that norm: a temporal cluster is charged through its loops, each loop needing its selected pairs closed by faces or by a loop of the other insertion; by hand I guessed a one-insertion mass per link near 0.005; the GUIDE of section 7 gives 0.0007 for single loops with ratio 0.29 per two steps, so the sum should converge with room, but I did not prove a Kotecky-Preiss bound for it. (iii) The marks on unselected links for loops (4.4 gives parity only). I did not start (i)-(iii).

Section 5 written at 09:15Z (date -u).

## 6. Verdict (step 6)

**6.1 Which case occurred.** Unresolved. No violating U was found and none is expected (1.6). No identity of round 1 that I rechecked is broken (section 3). No majorant was run to its end, so no majorant is reported as exceeding the budget or diverging. (T) is neither proved nor disproved.

**6.2 What this round adds, by label.**

- PROVED, new: identity I2 (1.3), e^{D_b(U)} = integral dw exp Gamma_b(w; U), with the pointwise two-tilt form; the variance forms (V), (V') (2.1); the differential identity (DB) (2.3).
- PROVED, new: Lemma POLY (4.2) with its price and counting forms; every closed lattice walk is an alternating polygon in round 1's selection (4.4); Lemma LOOP (5.1); Proposition JOINT (5.2). CHECKED: falsifier test of POLY (4.3) and exact counts (4.5).
- PROVED, reduction with an open input: row (REM-P) of round 1's table (2.2), and Theorem E (5.3): (T) follows from round 1's D(P) <= B_sq and (E-b), M_E <= 0.01096.
- Not proved: (E-b), or any bound on (29), (REM-P) or M_E. Round 1's first unproved step stands, in the weaker form (REM-P).
- GUIDE (section 7, appended later, criteria fixed before the run): the one-insertion mass per selected link in the pairing norm is 7.4e-4 through length 12 with ratio 0.29; PASS on that indicator; not a proof step.
- CHECKED by rebuild (section 8, appended later): round 1's D(P) <= B_sq (its (1)-(4) and the constants of (28) that B_sq reads), first failing step none found. Its Lean receipts were not replayed.

**6.3 Kernel receipt.** `ym4d-cmtex-slice2/Budget.lean`, Lean 4.36.0 (commit 611c117bfaf7), `~/.elan/bin/lean -j1 -M 4000 Budget.lean`, run at 75 percent free memory, 4 s; log `Budget.log`. `import Init` only, `decide +kernel`, no `native_decide`, no `sorry`. The kernel checked exactly these five statements between rationals: B_sq = 502039761/24414062500; B_sq < 20564/10^6; 20564/10^6 + (20564/10^6)^2/(2(1 - 20564/10^6)) <= (14416/10^5)^2; c^2 + 2 c d/(1 - c d) < 1/16 - 20564/10^6 at c = 105/1000, d = 14416/10^5; and xi + xi^2/(2(1 - xi)) <= c^2 at xi = 1096/10^5. The three analytic inequalities named in 2.2 are written steps. `#print axioms`, verbatim:

```
'SliceR2.Bsq_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'SliceR2.Bsq_lt' depends on axioms: [propext, Classical.choice, Quot.sound]
'SliceR2.d_ok' depends on axioms: [propext, Classical.choice, Quot.sound]
'SliceR2.budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'SliceR2.xi_ok' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**6.4 First unproved step, and the first place a further estimate is needed.** (REM-P): sup_U log[nu_b(Q_U^2) nu_b(P_U^2)/nu_b(Q_U P_U)^2] <= 0.01096. By Theorem E it is enough to prove (E-b): the joint cumulants, under the square-tilted spatial measure eta_2, of the loop functions of all temporal clusters other than single squares sum absolutely to at most 0.01096 with the weights 2^j - 2. By hand the sum is near 0.0008 at U = 1. What is missing is 5.5 (i)-(iii): a Kotecky-Preiss bound for the spatial gas with polygon insertions at b = 17/20 and its sum over all closed walks. This is a three-dimensional strong-coupling estimate at the named coupling; it is the further physical estimate the method needs.

**6.5 Files.** `ym4d-cmtex-slice2/`: `prompt.txt` (lead's), `recheck1.py`, `recheck2.py`, `recheck3.py`, `poly_test.py`, `poly_test.log`, `polygons.py`, `guide_mass.py`, `guide_mass_10.log`, `guide_mass_12.log`, `Budget.lean`, `Budget.log`. Nothing else was edited. Nothing was committed or pushed.

**6.6 Provenance and limits.** One model, one session (Anthropic claude-fable-5-2, max), restarted once before any mathematics. Nothing here is checked by another provider. Sections 2.4, 2.5, 5.4 and 5.5 are ARGUED or GUESSED and must not be used to steer or close a route without a check (FINISH rule 12 (g)). Credit: round 1 (OpenAI gpt-6.3-astra) for the selection, the two-node pairing bound, the square estimate and (30); the slab check and the GUIDE as cited; Brydges, Frohlich and Seiler, and Durhuus and Frohlich, for the loop method and the diamagnetic bound used at b = 0. No statement of the Sussman-Alpoge account is read by this note.

Section 6 written at 09:22Z (date -u).

## 7. GUIDE for 5.5 (ii): one-insertion mass per selected link (step 7)

Criteria fixed before the run (FINISH rule 12 (e)), written at the time below, before `guide_mass.py` was run.

- Quantity. For a closed non-backtracking lattice walk omega of length l >= 6 through a fixed selected link, with its selected links l_1, ..., l_2m in cyclic order, the two chord systems are {(l_1,l_2), (l_3,l_4), ...} and {(l_2,l_3), ..., (l_2m,l_1)}. Price each chord kappa by 2 N(kappa), N(kappa) the generating function at v = 0.212 of non-backtracking paths of the selected-link graph G between the ends of kappa (the walk closed by faces alone; N includes the empty path when the ends coincide). G1(l) is the sum over such walks of length l of 2 u^l times the geometric mean of the two chord products. This is the leading part of the bound of Proposition JOINT for an augmented polymer with one single-loop insertion at coupling 1.
- What it can show. It is an estimate of one ingredient of a majorant, by floating point. It cannot prove (E-b) and cannot refute (T) or (REM-P). It can make Route E look infeasible.
- Criterion. Route E passes this indicator if G1(6) + G1(8) + G1(10) + G1(12) is below 0.01 and G1(12)/G1(10) is below 0.8. It fails if the ratio is 1 or more (no convergence in this norm).

Section 7 criteria written at 09:26Z (date -u), before the run.

**7.1 Result (CHECKED by script, floating point; `ym4d-cmtex-slice2/guide_mass.py`, logs `guide_mass_10.log`, `guide_mass_12.log`; 3 s, under the numeric lock at 75 percent free memory).**

| l | walks through the link | G1(l) | sum of 2 u^l alone | G1(l)/G1(l-2) |
|---|---|---|---|---|
| 6 | 44 | 5.157e-4 | 6.80e-3 | |
| 8 | 765 | 1.630e-4 | 5.04e-3 | 0.316 |
| 10 | 14900 | 4.610e-5 | 4.18e-3 | 0.283 |
| 12 | 302276 | 1.332e-5 | 3.61e-3 | 0.289 |

Sum through l = 12: 7.38e-4. Both criteria pass: the sum is below 0.01 and the last ratio is 0.289. The plain coefficient sums (third column) fall by only 0.74 to 0.86 per two steps, which is the sup-norm obstruction O1; the closure of the chords by faces lowers the mass by factors 13, 31, 91, 271. For comparison, round 1's spatial block masses per link are 0.007 and 0.014.

What this does and does not show. PASS on one indicator of feasibility for Route E: in the pairing norm of Lemma POLY the single-loop insertions are a small perturbation of the spatial gas, with a geometric ratio near 0.3 per two steps. It is a floating-point estimate of the leading closure only (each chord closed by faces alone, no marks, no non-backtracking constraint at the junctions, labels 1). It is not a bound on M_E and proves nothing about (E-b).

Remark (ARGUED). The weight is at most 2 u^l times the product over all successive selected pairs of (2 N)^{1/2}, a product of local factors along the walk. So a transfer kernel between successive selected links, with entries u^{steps} (2 N)^{1/2}, bounds these sums by its powers. By hand its row sums are about 0.52. A proof of the tail would compute this kernel exactly; I did not.

Section 7 results written at 09:28Z (date -u).

## 8. Rebuild of round 1's square estimate D(P) <= B_sq (step 8)

Kind of result: check of round 1's text (its (1)-(4), the parts of "Sharper prices" and of the (28) paragraph that B_sq reads). I rebuilt each step from the definitions and recounted every integer it uses. **First failing step: none found.** This is one reading by one other model (Anthropic), not an audit. Section 2.2 and Theorem E use this bound.

Statement. P = prod_p q_p, q_p = 1 + h_p, h_p = sum_{n>=1} r_n^4 chi_n(U_p) chi_n(A_p). Then 0 <= D(P) <= B_sq = 1536 a^2 [0.234 + 0.0024 ((4/3)^2 (15/4) + 0.51)], a = 73/10000, for every U.

Steps, each PROVED again here unless marked.

1. Switches. Z(lambda, mu) = integral dA prod_p e^{b x(A_p)} (1 + lambda h_p)(1 + mu h_p), and D(P) is the integral over the unit square of the mixed derivative of log Z. Write the face weight as Phi(b) m_p (1 + sum_{n>=1} c_n chi_n(A_p)); m_p = E_{k_b}[(1 + lambda h_p)(1 + mu h_p)].
2. Local term. The mixed derivative of log m_p is Var_{k_b}(h_p)/m_p^2 for every (lambda, mu) (direct computation: the numerator is E h^2 - (E h)^2). sd_{k_b}(h_p) <= 4 u^4 sd_{k_b}(x) + sum_{n>=2} (n+1)^2 r_n^4 <= 0.48 a + 8.10^-6 (floats: sd_{k_b}(x) = 0.47855, the tail is 6.2.10^-6). m_p >= (1 - 2 delta)/(1 - delta) > 0.996 with delta = 2 a t/4, t = b + 2a, by domination of character coefficients: (n+1) r_n^4 <= (2 u^4)^n/n! <= (a/2)^n/n! <= the chi_n coefficient of e^{a x}, so h_p is dominated by e^{a x} - 1, and domination multiplies. Result: at most 0.234 a^2 per face.
3. Majorants. |c_n| <= C_n = g d_n r_n(t), g = 1.007 >= 1/(1 - 2 delta) = 1.00635. Price test for the pairing bound: g r_1(t) <= g V(t) = 0.21119 <= r = 0.212 and (2/3) t/4 = 0.1441 <= r.
4. Pairing bound. Lemma POLY with k = 2 (section 4), the count (P2), d_n r_n n!/2^n <= r_1 (t/4)^{n-1}, and theta(s) <= (2/3)^{s-1} with at most F used selected links give round 1's (1): |I(n)| prod C_n is at most the sum over zero-mark multisets of cyclic non-backtracking walks of prod (4 r^{|l|}/p_l)^{h_l}/h_l!.
5. Counts (CHECKED, `recheck2.py`, `recheck3.py`, exact). Words through a prescribed first arc: 1, 2, 25, 130, 1119, 7756 at lengths 4 to 14; with zero mark 0, 2, 1, 10, 62, 238. Squared row norms of the arc matrix power B^6: 2497 on G and 1009 on the mark lift, below round 1's 4265 and 1289 (also 113, 499 and 89, 295 at powers 4, 5, below 145, 755 and 97, 347). So the tails C_m <= 4265 . 3^{m-12} and C_m^0 <= 1289 . 3^{m-12} hold for m >= 12 by Cauchy-Schwarz and the row sums 3. G has 384 four-cycles with 384 distinct marks of eight links each, and every word of length 6 has zero mark; these are the two facts behind the first terms of J. Symmetry of the counts was checked on three to five arcs, and is otherwise CITED from round 1 L58.
6. Block mass. For minimal zero-mark multisets (blocks), the mass through a graph edge with traversal multiplicity is at most B_* = 4 Z + 4 A J/(1 - 16 A): a block is one zero-mark walk, or a first walk (4A), then walks that cover with odd multiplicity a link chosen in the current mark (four squares, 16 A each), then a last walk with the exact remaining mark (J). The internal factorials pay for the choice of the first walk. B_*(6/25) = 0.0023766 < b_* = 0.0024. Blocks are link-connected; by the symmetry the mass through any one link is at most 2 B_*.
7. Kotecky-Preiss. With c(X) = 2 b_* (N_s + N_u): sum over polymers X through a link of |z_X| e^{theta K + c(X)} <= 2 B_*(6/25) <= 2 b_*, because a polymer's walk multisets split into blocks whose intersection graph is connected, the blocks are generated from a planted block link by link, and r e^{theta + 8 b_*} = 0.23884 <= 6/25 pays e^{theta k + 4 b_* . 2k} per block of length k (theta = 1/10). Rooted at a traversal the same sum is at most B_*. The tree bound then gives sum of M K e^{theta K} <= 1536 B_* over connected lists, M the absolute connected weight.
8. Derivatives. |d_lambda c_n| <= C_n a (4/3) n and |d_lambda d_mu c_n| <= C_n a^2 [((4/3) n)^2 + 0.51]. For n >= 2: H_n'/H_n <= n/t + t/8, (log H_n)'' <= 1/4, |d log m| <= 0.22 a, |d^2 log m| <= 0.254 a^2, and 1/t + (t/8 + 0.22)/2 = 1.3206. For n = 1: c_1 is the mean of 2x under the switched one-face law; its derivative is a covariance with the score h/(1 + lambda h), at most 0.5236 a <= (4/3) a C_1 since C_1 > 0.4; the mixed derivative is a third centred moment, at most 0.666 a^2 <= 0.915 a^2. Summed over a connected list: M a^2 [((4/3) K)^2 + 0.51 K].
9. Assembly. K e^{-K/10} <= 10/e <= 15/4. So the mixed derivative of log Z is at most 1536 a^2 [0.234 + b_* ((4/3)^2 (15/4) + 0.51)] = B_sq. The lower bound 0 is Cauchy-Schwarz.

Not covered by this rebuild: round 1's (5) onward except (30), its chord estimates, and its Lean files (absent here; the rational inequalities above were re-evaluated in floating point or exact fractions by my scripts, not by the kernel, except `Budget.lean`).

Section 8 written at 09:33Z (date -u).

Proofread and cross-references corrected at 09:35Z (date -u).

## 9. Close (step 9)

**9.1 State at the end of this session.** (T) is unresolved. The chain that would prove it is: D(P) <= B_sq (round 1, rebuilt in section 8) and (E-b) (open) give (REM-P) by Theorem E, and (REM-P) gives (T) by round 1's (30) with the kernel-checked arithmetic of 6.3. Every link of this chain except (E-b) has a written proof in round 1 or here. (E-b) has a GUESSED size of 0.0008 against 0.01096 allowed and one passing GUIDE indicator (section 7).

**9.2 Why I stopped (FINISH rule 4).** One reduction without closure was made ((29) to (REM-P) to (E-b)). Closing (E-b) needs the estimates of 5.5: a Kotecky-Preiss bound for round 1's spatial gas with polygon insertions, and its sum over all closed walks with rigorous tails. GUESSED cost: a text of the size of round 1's sections on chords ((6)-(13) and (23)-(24)) together, plus an exact transfer-kernel computation for the walk sums. I judged that I could not write and check this within the session at the standard of section 8, so I did not start it.

**9.3 For the lead's label (my reading, not a ruling).** Round 1's style, explicit exponent approximants with sup-norm control of what is left out, cannot reach all orders (O1, 1.7): the exponent of the vertex integral has no summable sup-norm expansion at s = 17/20. The target inequality is not touched by this: no counterexample, margin about 2.3 by hand. The changed style is: square product as approximant, the remainder through joint cumulants under the square-tilted spatial measure, every Haar integral priced by Lemma POLY. Its one open input is (E-b).

RESULT: (T) unresolved: no proof, no violating U. Proved here: the two-tilt identity I2, the variance forms (V), (V'), the differential identity (DB), Lemma POLY (Haar pairing for strands through any even number of integrated links, sharp on tested cases), the alternation of every closed lattice walk in round 1's selection, Lemma LOOP, Proposition JOINT, and Theorem E: (T) follows from round 1's D(P) <= B_sq (rebuilt here, first failing step none found) and the cumulant bound (E-b), M_E <= 0.01096; five rational inequalities of the budget are kernel-checked (Lean 4.36.0). Failed or not done: no bound on (29), (REM-P) or M_E; pointwise, Hoelder and Poincare transfers do not work (sketches O1-O3, unchecked). First unproved step: (E-b), a Kotecky-Preiss bound at b = s = 17/20 for the spatial gas with polygon insertions summed over all closed walks (hand size 0.0008; GUIDE indicator passes with mass 7.4e-4 per link and ratio 0.29).
