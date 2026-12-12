lead: anthropic/claude-fable-5-2/max mac-mini-worker
lease_until: 2026-12-12T19:43Z

# cmtex-slice-r2: round 2 of the slice proof probe (FINISH row 2448)

Provenance: Anthropic claude-fable-5-2, effort max as launched, Mac mini worker, pinned at commit f0989ca7e, started 2026-12-12T05:38Z. Not an audit. One model, one session. Nothing here is checked by another provider.

Task (brief `ym4d-cmtex-slice2/prompt.txt`, verbatim from `committee/codex-X/brief-slice.txt`): prove or disprove

    sup_U log [ nu_b(Q_U^2) / nu_b(Q_U)^2 ] <= 1/16        (T)

on the nearest-neighbour graph (Z/8)^3 at b = s = 17/20, SU(2), x(g) = Re tr(g)/2.

Round 1 (row 2446, `library/cmtex-slice.md`, gpt-6.3-astra max) returned unresolved. Its first unproved step is the joint remaining log contribution (29) <= 0.0122.

Status of this file: in progress. Sections are appended as each step ends.

## 0. Log

- 05:38Z start. Read GOAL.md, FINISH.md head (rules 0-14, queue row 2448), the prompt.
- 2026-12-12T07:43Z restart: a new session of the same item, pinned at commit f8fb62703 (the first session, pinned at f0989ca7e, left only the header above and the 05:38Z log line; its lease line read 17:38Z and is replaced by now + 12 h). Re-read GOAL.md, FINISH.md head and rules, row 2448, the prompt.

## 1. Reading record, exact identities, sizes (step 1)

Labels: PROVED (complete written proof here), CHECKED (by me, this run, method named), ARGUED, GUESSED, CITED (file and line). Floating point is a guide only.

**1.1 What was read.** `prompt.txt` first, alone. Then round 1 (`library/cmtex-slice.md`, all 1068 lines), the slab check (`library/cmtex-slab-check.md` L1-L120), the GUIDE's result tables (`library/cmtex-slice-guide.md` L301-L329, CITED only for direction). Round 1's Lean folder `ym4d-cmtex-slice/` is not in this checkout, so its 52 kernel statements cannot be replayed here. I recheck by other means only what I use (section 2).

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

Take P = prod_p q_p, the square product of round 1's (4), with round 1's bound D(P) <= B_sq (its (28) paragraph "Square and chord prices"). B_sq = 1536 a^2 [0.234 + 0.0024 ((4/3)^2 (15/4) + 0.51)] with a = 73/10000 is 502039761/24414062500 = 0.0205635... (exact fraction by `ym4d-cmtex-slice2/recheck1.py`), so d < 0.14415. Then c <= 0.105 gives log(1 + c^2) - 2 log(1 - c d) < 0.04147 < 0.04193 < 1/16 - B_sq (float evaluation, a guide; the threshold is near c = 0.1059). So:

    (REM-P)   sup_U Xi(Q_U, P_U) <= log(1 + 0.105^2) = 0.01096...   implies (T), given D(P) <= B_sq.

This row is not in round 1's table (its rows are M_w, M_7, M_*, with c at most 1/40, 0.028, 0.03). By (V'), (REM-P) is a variance bound 0.0109 for log(Q_U/P_U), the exponent of all temporal supports other than single squares. GUESSED size of Xi(Q_1, P_1): about 0.0005 (hexagons 4 u^12 . 11264 = 0.00027, plus hexagon pairs through a common square about 0.0002). So the margin of (REM-P) is about 20 in variance. For round 1's row M_w the needed c^2 is 0.000625 against a GUESSED true value near 0.000015: about 40. Both rows ask the same thing: an L^2 bound, to all orders, for a remainder whose sup norm is of order one.

**2.3 A differential form in b (PROVED).** Write nu = nu_beta, f = Q_U/nu(Q_U), chi2 = nu(f^2) - 1 = e^{D_beta} - 1, H = sum_p x(A_p), and the probability measures mubar = f nu, theta = (f - 1)^2 nu / chi2. Then

    d/d beta log chi2 = E_theta(H) - 2 E_mubar(H) + E_nu(H).      (DB)

Proof. d/d beta nu(G) = nu(G H°), H° = H - nu(H). So (e^D)' = nu(f^2 H°) - 2 nu(f^2) nu(f H°), and nu(f^2 H°) = nu((f-1)^2 H°) + 2 nu(f H°). QED.
Consequence with the slab check's proved Haar value chi2_0 <= 0.0391: (T) holds if the right side of (DB) is at most 0.589 for every beta in [0, 17/20] and every U. The right side vanishes when f is log-normal jointly with H; it is a normalized third cumulant. GUESSED size: about 0.25 at beta = 0 (from the hexagon-square term 0.0051 against 0.0207). The two extensive pieces E_theta(H°) and 2 E_mubar(H°) are each about 5.8 at U = 1 (GUIDE: shift 2.88) and cancel.

**2.4 Obstruction notes (ARGUED sketches, unchecked; each concerns one proof style only).**

- O1, pointwise control of log Q_U fails. At A = U = 1 the vertex integral is the O(4) model at coupling 17/20. The random-walk majorant of its two-point function converges only below N/(2d) = 2/3. So no bound on the link response of log Q_U that is uniform in A can be summable; any estimate must average over A together with the vertex fields.
- O2, a Hoelder transfer from Haar to nu_b fails. The density W = d nu_b/dA has Haar log-variance 1536 b^2/4 = 277. A split with exponents (1 + eps, 1/eps) costs a factor exp(139 eps) and asks for moments of order 1/eps of the remainder; at eps = 1/139 the moment order is 139, and the square product alone has Haar moments E P^{2q} of order exp(0.04 q^2). Local versions lose Haar orthogonality between overlapping supports.
- O3, a Poincare inequality cannot give (T) at leading order. For gauge-invariant functions under Haar the sharp constant is 1/12 (four links, eigenvalue 3 each, radius-one metric on S^3), and it is attained by square characters. Any link-wise tensorization of the variance loses the factor 4 on the square term, against a margin of 2.3. Used on the remainder only, it asks for the L^2 norm of the gradient of log(Q/P), which is O1 again.
- O4, the selected-link device of round 1 does not extend as it stands. With unselected links held fixed, a temporal strand on an unselected link is not integrated, so its term is charged in sup norm. Round 1's chords are exactly the loops with two selected links. A loop with no selected link (the planar 2-by-2 perimeter, round 1 L1064) is charged 4 u^8 with no pairing; a loop with 2k selected links is a strand through 2k integrated nodes, and the pairing components are then ribbon graphs, not cyclic walks.

**2.5 What a complete proof needs (ARGUED).** A polymer expansion of the three-layer slab of 1.5, with exact Haar integration on every link that carries a temporal label and on the vertex fields, an activity bound with the right dimension factors (price about u per unpaired temporal link, u^2 per paired link, r near u_b per face), and exact values for the square sector (round 1's (4)) and the hexagon-square sector (0.0043 at U = 1). Crude activity bounds do not converge here: with the bound "integral at most 1" a one-copy loop filled by a strip of faces costs (2u)^2 (2 u_b) = 0.069 per two links against an entropy of 21.9. I did not build this expansion. It is the first place where this line needs a further estimate.

Section 2 written at 08:45Z (date -u).
