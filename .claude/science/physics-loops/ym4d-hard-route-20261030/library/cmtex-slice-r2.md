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
