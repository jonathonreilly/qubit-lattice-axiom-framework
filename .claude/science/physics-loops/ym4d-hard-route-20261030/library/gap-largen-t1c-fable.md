lead: anthropic/claude-fable-5-2 laptop subagent
Started Sat Nov 28 18:39:25 UTC 2026. Author only, checked by no one.

# Row 1730. Ladder THM-T, rungs T1-C (centre row) and T2-N (high multiplicity)

## 0. Plan

1. Read library/ladders/README.md, library/ladders/THM-T.md, row 1724 (gap-largen-t1-fable.md), row 1722 (gap-largen-ps7-fable.md).
2. (T1-C) Prove or refute the centre-row estimate (Z-lin), with explicit constants. Mark each line that uses SU(N) and not U(N).
3. (T2-N) Control the high-multiplicity N^-2 terms uniformly in the sequence length, or state the sharpest lemma.
4. Say whether the floor exp(-c N^(2/3)) of row 1724 can be removed, and what remains for a floor-free statement.
5. Ladder update. RESULT line.

(Steps are written below as they are done.)

Sources read in full: the brief; library/ladders/README.md; library/ladders/THM-T.md; row 1724 (library/gap-largen-t1-fable.md); row 1722 (library/gap-largen-ps7-fable.md). Nothing else was read. No web. Script: /private/tmp/claude-501/largen-t1c/centre_check.py (python3 -I, fractions only; a guide). Labels: PROVED, CITED, ARGUED, GUESSED, OPEN. Rows 1722 and 1724 are the work of one author and are not checked; I use their statements as written there.

## 1. Verdict first

| Item | Statement | Status |
|---|---|---|
| Lemma C1 | The three SU(N)-only terms of (SD') are one term: (t_1/(i N^2)) zeta_e(tr l_1 Y), with zeta_e(F) = rho(dF + F dS_e), d = the derivative along U_e -> e^(i phi) U_e. For U(N) zeta_e = 0 | PROVED (section 2.1) |
| Lemma C2 | Exact centre row at finite N: beta sum_p rho(Im tr p Y) = (i/N^2) sum_i t_i rho(tr l_i Y_i) - N^-2 zeta_e(Y) | PROVED (2.2) |
| Lemma C3 | zeta_e is the weight of the sectors of nonzero determinant charge: conditional mean = i N sum_k k m_k(F e^S) / sum_k m_k(e^S) | PROVED (2.3); exact check N = 2, 3, 4 |
| Lemma C4 | The U(N) part of the centre row is small with explicit constants. For spectators that do not read e, the SU(N) part is at most 6 beta tan(pi/N) tau times the pinning bound | PROVED (2.4) |
| Proposition F1 | (T1-C) FAILS in the one-plaquette twin. The centre defect of the response to an odd source is the whole source at N = 2, and tends to the whole source as beta -> infinity at every fixed N >= 3. Line 2 of (RESP) of row 1722 is false for N^2 Cov in SU(N) | PROVED in the twin (3.1) |
| Proposition F2 | If (T1-C) holds, the hypothesis (RESP-Lip) is the same statement for SU(N) and U(N). So a proof through (T1-C) fails the twin test | PROVED as logic (3.2); the U(N) photon is ARGUED |
| (T1-C) in 4D | Not proved, not refuted. Expected false as a relative bound. The centre term is a part of the operator, not an error | ARGUED (3.3) |
| Proposition M1 | Merger terms are controlled by the multiplicity at one link, M_e(s), not by the length | PROVED (4.1) |
| Proposition M2 | The floor of row 1724 improves to exp(-c N^(2/(1+q))) for every q in (1, 2] | PROVED, same proof as Theorem R (4.2) |
| Lemma M3 | No product weight makes both the split sum and the merger ratio bounded. So this method stops below L = N | PROVED (4.3) |
| Lemma M4 | Moment pinning E\|x_p\|^Q <= eps^Q fails for Q > (12 beta N^2 + ln 2)/ln(\|W(p)\|/(2 eps)). So "(T2-N) with Q = infinity" has an empty setting, and the degenerate row (tr p)^(N^2) is outside every pinned scheme | PROVED (4.4) |
| Floor | It cannot be removed inside this architecture. A floor is harmless if the clustering is in total variation at one finite scale. That conversion is open | section 5 |

Short form. The centre row is not a small error. It is the place where SU(N) has no U(1) Ward identity, and the missing identity is replaced by an integer constraint. The response equation must keep the centre term on the left side. (T2-N) is controlled up to multiplicity of order N^2 at one link for short loops, and below length N for long loops; it cannot be made uniform in the sequence length, because pinning itself stops at order N^2 factors.

## 2. The exact centre structure

Notation of row 1724. e is a link. Each of the six plaquettes at e is written as a word p that starts with e, so t_e(p) = 1. S_e = N beta sum_p Re Tr U_p.

**The derivation d.** For a polynomial F in the entries of U_e and U_e^-1, put F_phi(U_e) = F(e^(i phi) U_e), where U_e^-1 goes to e^(-i phi) U_e^-1. Put dF = (d/d phi) F_phi at phi = 0. This is algebra; it does not need e^(i phi) U_e in SU(N). Then (PROVED, direct)

  d tr U_l = i t_e(l) tr U_l,      d S_e = - N^2 beta sum_p Im tr U_p = i N^2 (beta/2) sum_p (tr p - tr p^-1).

**Definition.** zeta_e(F) = rho( dF + F dS_e ) = rho( e^(-S_e) d(F e^(S_e)) ).

### 2.1 Lemma C1 (one SU(N) term). PROVED

In (SD') of row 1724 the first, fourth and last terms (the terms that are absent for U(N)) add to

  (t_1/(i N^2)) zeta_e(tr l_1 Y).

Proof. F = tr l_1 Y, Y = prod_{i>=2} y_i, y_i = tr l_i + constant. d is a derivation and kills constants. So dF = i t_1 F + i tr l_1 sum_i t_i tr l_i Y_i, and F dS_e = i N^2 (beta/2) sum_p (tr p - tr p^-1) F. Multiply by t_1/(i N^2): the result is (t_1^2/N^2) rho(F) + N^-2 sum_i t_1 t_i rho(tr l_1 tr l_i Y_i) + (beta/2) t_1 sum_p rho(tr l_1 [tr p - tr p^-1] Y). QED.

Reason (PROVED): the sum over a basis of su(N) is the sum over a basis of u(N) minus the trace direction, and the trace direction acts by d.

**Response equation in U(N) form, (R0).** Let D0^e be D^e of row 1724 without its last line. Then, for rho SD-homogeneous at e,

  delta_Y(l_1) - (D0^e delta_Y)(l_1) = E0_up + E0_N + (t_1/(i n N^2)) zeta_e(tr l_1 Y),            (R0)

  E0_up = -(1/n) sum_{x != y} eps_x eps_y rho(x_l' x_l'' Y),    E0_N = -(1/(n N^2)) sum_{i>=2} sum_{x,y} eps_x eps_y rho(tr m_xy Y_i).

(R0) is (R) of row 1724 with its terms regrouped; it is exact. Every term that reads the group is in zeta_e. This covers the three items of row 1724 section 9: the last line of D^e, the current term of E_up, and the diagonal term of E_N. In particular the degenerate row (tr p)^(N^2) of (T2-N) is not a merger effect. It is zeta_e: for F = (tr p)^M, dF = i M F, and the coefficient 1 - M/N^2 is the resonance of the charge M with dS_e.

### 2.2 Lemma C2 (the centre row at finite N). PROVED

Let W(p) be real. For every product Y of centred traces,

  beta sum_{p contains e} rho(Im x_p Y) = (i/N^2) sum_i t_e(l_i) rho(tr l_i Y_i) - N^-2 zeta_e(Y).          (CR)

Proof. Im x_p = Im tr p. beta sum_p Im tr p = - dS_e/N^2. So the left side is - N^-2 rho(Y dS_e) = N^-2 [ rho(dY) - zeta_e(Y) ], and dY = i sum_i t_i tr l_i Y_i. QED.

With a source: if rho = Cov_mu(., g), g a polynomial, then zeta_e(F) = zeta^mu(g F) - E_mu[F dg] - E_mu[g] zeta^mu(F), where zeta^mu(F) = E_mu[dF + F dS_e]. (PROVED: expand the covariance and use d(gF) = g dF + F dg.)

(CR) is the exact finite-N form of line 2 of the (RESP) equation of row 1722. For U(N) it holds with zeta = 0; that is the Ward identity of the trace direction. For SU(N) the last term is new.

### 2.3 Lemma C3 (determinant charge). PROVED

Fix all links except e. Let G be a polynomial in U_e, U_e^-1 times e^(S_e). For integer k put m_k(G) = int_{U(N)} G(U) det(U)^(-k) dU. Then

  int_{SU(N)} G dV = sum_k m_k(G),      int_{SU(N)} dG dV = i N sum_k k m_k(G).

So, if the conditional law of U_e is Z^-1 e^(S_e) dU_e on SU(N),

  E[ dF + F dS_e | other links ] = i N sum_{k != 0} k m_k(F e^(S_e)) / sum_k m_k(e^(S_e)) =: Xi_F,     zeta_e(F) = rho(Xi_F).

Proof. Haar measure on U(N) is the image of (d phi/2 pi) dV under (phi, V) -> e^(i phi) V. Put g(phi) = int_{SU(N)} G(e^(i phi) V) dV. g is entire in phi, and it has period 2 pi/N, because e^(2 pi i/N) is in SU(N). So g(phi) = sum_k c_k e^(i k N phi), and c_k = int (d phi/2 pi) g(phi) e^(-i k N phi) = m_k(G). Take g(0) and g'(0). QED.

**Where SU(N) is read, line by line.**
1. U(N): the fibre integral is invariant under every real phi. So g is constant, only k = 0 is present, and zeta = 0.
2. SU(N): the fibre integral is invariant under phi in (2 pi/N) Z only. That is the identity (Z-lin) of row 1724. All sectors k N are present. zeta is the first moment of the charge k.
3. The sector k has polynomial degree at least N |k| in U_e. To leading order at small beta, m_1(e^S)/m_0(e^S) = (N beta/2)^N det(Sigma_e)/N!, Sigma_e the sum of the six staples (PROVED: Schur-Weyl, the determinant has multiplicity one in (Tr)^N). So zeta is a baryon-type observable. It is not a function of sequences with fewer than N letters at e.
4. det(U_e Sigma_e) = det(Sigma_e). So the phase of det(sum_p U_p) does not depend on U_e. Xi_1 is a function of this phase, with period 2 pi/N under Sigma_e -> e^(i alpha) Sigma_e and mean zero over a period (PROVED: Xi_1 is the derivative of the periodic function log g).

Exact check (guide). centre_check.py, one-plaquette model, N = 2, 3, 4.
- Sector lemma: int_SU T^a conj(T)^b = sum_k int_U T^a conj(T)^b det^-k, T = Tr V; 55, 55 and 45 instances; no failure. The two sides use different Weyl integrals (N - 1 and N torus variables).
- D(beta) = E[Re tr V] - N^2 beta E[(Im tr V)^2] = zeta^mu(Im tr V), as a series in beta. U(N): zero to order 7 (N = 2, 3) and 6 (N = 4). SU(3): (9/8) beta^2 - (81/128) beta^4 - (81/128) beta^5 + (729/5120) beta^6 + (2187/2560) beta^7. SU(4): (4/3) beta^3 - (16/15) beta^5. SU(2): beta - (2/3) beta^3 + (2/3) beta^5 - (32/45) beta^7, equal to E[Re tr V] term by term.
- The series of i N sum_k k m_k/sum_k m_k, from U(N) integrals only, equals D_SU in each case. The mutation "sign of k" is detected.
The leading coefficient is (N beta/2)^(N-1)/(N-1)! in the three cases (9/8, 4/3, 1); this is item 3.

### 2.4 Lemma C4 (what is small in the centre row, with constants). PROVED

Setting and weights of row 1724 sections 5 and 6. Let e be in G0 and Y a sequence with |Y| <= L.

(a) U(N) part. With psi in the place of rho(x_.) and c_3 = sup_h h^3 a^(-h/2) as in row 1724,

  | (1/N^2) sum_i t_i rho(tr l_i Y_i) | <= ( 16 L (1 + c_3/2) / (a^4 eta^2 N^2) ) w((p),Y) Psi.

Proof. tr l_i Y_i = x_i Y_i + W(l_i) Y_i. First part: sum_i |t_i| |psi(Y)| <= L w(Y) Psi, and w(Y)/w((p),Y) <= 16/(eta a^4). Second part: w(Y_i)/w(Y) = h_i^2 a^(-h_i)/eta, |t_i| <= h_i, so sum_i h_i^3 a^(-h_i) <= (L/2) c_3 over at most L/2 loops. Use eta <= 1. QED.

(b) SU(N) part, spectators that do not read e. If no loop of Y contains e or e^-1, then Xi_Y = Y Xi_1, and

  | N^-2 zeta_e(Y) | = N^-2 | rho(Y Xi_1) | <= 6 beta tan(pi/N) tau prod_i b(l_i),    N >= 3,

with b as in the proof of Theorem R (eps on pinned loops, 2 on long loops), under (AP).
Proof. Xi_1 = E[dS_e | others] = - N^2 beta sum_p E[Im tr p | others]. The proof of Lemma Z of row 1722 uses only the invariance of the fibre integral, so it holds for the conditional law: |sum_p E[Im tr p | others]| <= 6 tan(pi/N). Then (AP) with the bounded function F = (long factors) Xi_1/N^2. QED.
Sharpness (ARGUED): the conditional value of order 1/N is reached. For large beta the link U_e sits at the SU(N) matrix nearest to the inverse of the unitary part of Sigma_e, and Im tr(U_e Sigma_e) is near sin(alpha_r) tr|Sigma_e|, where N alpha_r is the phase of det(Sigma_e) reduced mod 2 pi. This phase is not zero for three or more different staples (example: staples 1, 1 and diag(i, i, -1): the phase is 2 arctan(1/2)).

(c) SU(N) part, spectators that read e. Xi_Y is E[dY | others] plus the conditional covariance of Y with N^2 beta sum_p Im tr p. I have no bound for it better than the trivial one, |beta sum_p rho(Im x_p Y)| <= 6 beta w((p),Y) Psi. A better bound needs the conditional variance of N Im tr p at scale one; the action is not convex on the fibre for beta > 1/12 (row 1717, as quoted in row 1722).

Consequence (PROVED from (a), (b), with row 1724 section 11.3): for the rows whose spectators do not read e, the centre defect is at most 16 L (1 + c_3/2)/(a^4 eta^2 N^2) times w Psi, plus an absolute term 96 beta tan(pi/N) tau/(eta a^4) times a^(-|Y|/2) w. The second term has no factor e^(-mR). As a residual it is a floor of order tau/N. That is far above the floor exp(-c N^(2/3)) of Theorem R.

### 2.5 Lemma C5 (the integer that replaces the Ward identity). PROVED

For every closed loop l and every configuration in SU(N), let theta_1,...,theta_N in (-pi, pi] be the eigenangles of U_l. Then

  n_l := (1/2 pi) sum_i theta_i  is an integer.

If no eigenvalue is -1, then (1/N) sum_i theta_i = 2 sum_{j>=1} ((-1)^(j+1)/j) Im tr U_l^j (the Fourier series of theta on (-pi, pi), convergent, not absolutely). So

  sum_{j>=1} (2 (-1)^(j+1)/j) Im tr U_(l^j) = 2 pi n_l / N.          (Q)

Proof. det U_l = 1. QED. For U(N) the left side of (Q) is a continuous variable. (Q) is the relation in loop variables that only SU(N) has. The winding family of row 1722 section 2.2 is the family n_p/N = nu fixed.

## 3. Rung T1-C

(T1-C) of row 1724 asks: Z_rho <= theta Psi + C tau e^(-mR), with kappa theta < 1/2, where Z_rho is the weighted centre defect of the response. By (CR) and Lemma C4(a), (T1-C) is the same as the bound

  sup_{Y, e} | zeta_e(Y) | / ( N^2 w((p), Y) ) <= theta' Psi + C tau e^(-mR)          (T1-C')

up to a term of relative size L/(eta^2 N^2) (PROVED). So (T1-C) says: the response of the charged sectors is small.

### 3.1 Proposition F1: (T1-C) fails in the one-plaquette twin. PROVED

Twin: one matrix V in G, law mu = Z^-1 exp(N beta Re Tr V) dV, one link, one plaquette p = V. Take the odd source g = Im tr V = Re(-i tr V) and rho = N^2 Cov_mu(., g). Line 2 of the (RESP) equation of row 1722 reads beta Im chi(p) = W_1, with W_1 = E[Re tr V]. By (CR) with a source (E[Im tr V] = 0 by V -> conj V):

  beta N^2 E[(Im tr V)^2] = E[Re tr V] - zeta^mu(Im tr V).

Put theta_G(N, beta) = zeta^mu(Im tr V)/E[Re tr V]. This is the centre defect of the response divided by the source.
(i) G = U(N): theta = 0 for all N and beta.
(ii) G = SU(2): theta = 1 for all beta. Proof: all traces are real, so Im tr V = 0. QED.
(iii) G = SU(N), N >= 3 fixed: theta -> 1 as beta -> infinity.
Proof of (iii). Put u = N - Re Tr V >= 0; u = 0 only at V = 1. If n_V = 0 (Lemma C5), then Im Tr V = sum_i (sin theta_i - theta_i), so |Im Tr V| <= (1/6) sum |theta_i|^3 <= (1/6)(sum theta_i^2)^(3/2), and u >= (2/pi^2) sum theta_i^2. So (Im Tr V)^2 <= C_0 u^3, C_0 = pi^6/288. If n_V != 0, then sum theta_i^2 >= 4 pi^2/N and u >= 8/N. So E[(Im Tr V)^2] <= C_0 E[u^3] + N^2 P(u >= 8/N). The density is e^(-N beta u)/Z(beta), u has a nondegenerate minimum at one point of a manifold of dimension N^2 - 1, so Z(beta) beta^((N^2-1)/2) tends to a positive constant (Laplace). Then E[u^3] <= sup_u(u^3 e^(-N beta u/2)) Z(beta/2)/Z(beta) <= C_N beta^-3 and P(u >= 8/N) <= e^(-4 beta) Z(beta/2)/Z(beta). So beta N^2 E[(Im tr V)^2] = beta E[(Im Tr V)^2] <= C_N' beta^-2 -> 0, and E[Re tr V] = 1 - E[u]/N -> 1. QED.
(iv) N = infinity, beta > 1 (ARGUED). For U(N), with S = sum sin theta_i and T = sum theta_i, the Ward identity gives Var S = W_1/beta and Cov(S, T) = 1/beta exactly. The SU(N) law is the U(N) law conditioned on T in 2 pi Z, and the sectors T != 0 cost exp(-c(beta) n^2). If the pair (S, T) is Gaussian in the limit, then theta = 1/(beta W_1 Var T), the squared correlation of S and T. It is of order one and tends to 1 as beta grows. I did not prove the Gaussian limit.
(v) Small beta (exact series for N = 3, 4, a guide; the general formula is ARGUED from Lemma C3 item 3): theta = N (N beta/2)^(N-2)/(N-1)! + higher order (N = 3: 9 beta/4; N = 4: (8/3) beta^2). The leading term is of order (e beta/2)^N. So for small beta the defect is exponentially small in N, and on the weak side it is of order one.

Meaning.
- In the twin the centre defect of the response is not a small multiple of anything. At the link that the source reads, it is the source itself, up to a factor that tends to 1.
- Line 2 of (RESP) (row 1722 section 5.3) is false for the finite-N object N^2 Cov in SU(N). The derivation there differentiates the sourced centre equation. Lemma Z with sources has an error of order (1/N)(6 beta + |J|) at each fixed source strength J; the derivative at J = 0 is not controlled. The exact picture in the twin (ARGUED): as a function of J, the mean of Im tr V is a staircase with steps of width of order 1/N around the U(N) line. The U(N) slope is the planar derivative. The SU(N) slope at J = 0 is the slope on a tread, where the integer n is frozen. The limit N -> infinity and the derivative at J = 0 do not commute in the odd sector.
- A gap at fixed N is a statement about N^2 Cov, that is about the tread. So the object that rung T6 needs is the response at frozen winding, and its centre row is (Q) with n fixed, not the Maxwell line.

### 3.2 Proposition F2: a proof through (T1-C) cannot read the group. PROVED as logic

Let W(p) be real. Let delta be a function on loops with zero centre defect at e: sum_p (delta(p) - delta(p^-1)) = 0. Then (D^e delta)(l) = (D0^e delta)(l) for every l (PROVED: the last line of D^e is (beta/2) t [ W(l) sum_p (delta(p) - delta(p^-1)) + sum_p (W(p) - W(p^-1)) delta(l) ] = 0).
So the hypothesis (RESP-Lip) of row 1724 section 11.3, which has the D^e rows and the centre row, is one statement about the operator D0 and the Maxwell row. For a general delta the two operators differ by (beta/2)(t/n) W(l) times the centre defect, which the centre row of (RESP-Lip) holds; so (RESP-Lip) for D^e and (RESP-Lip) for D0 are the same up to a change of kappa by a factor that depends on (beta, a) only (ARGUED: one line with the weights, constant not written). It does not contain N or the group. Now compare the two groups.
- U(N): by (R0) and (CR) with zeta = 0, the response satisfies the D0 rows with the errors E0_up, E0_N and the centre row with the small term of Lemma C4(a). So the proof of Theorem R, form 11.3, applies to U(N) with no (T1-C).
- SU(N): the same, if (T1-C) holds.
So, if (T1-C) is true, then Theorem R (form 11.3) gives the same decay for U(N) and for SU(N) from the same hypothesis. By the twin rule of the ladder README the hypothesis must then be false wherever U(N) does not cluster. ARGUED: U(N) does not cluster on the weak side. The U(N) theory holds a U(1) gauge field with coupling of order N^2 beta, which is in a Coulomb phase; then N^2 Cov(Im tr p, Im tr p') decays as a power. (The Coulomb phase of the 4D U(1) lattice theory at weak coupling is a theorem that I recall as due to Guth and to Froehlich and Spencer, about 1980 to 1982; from memory, UNVERIFIED, and not the U(N) statement.)
Conclusion (PROVED given that ARGUED fact): on the weak side, (T1-C) and (RESP-Lip) with m > 0 on a class that holds the U(N) responses cannot both be true. A large-N theorem that bounds the centre term as an error has no content for SU(N).

### 3.3 (T1-C) in 4D, and what the theorem must change

Status in 4D: not proved, not refuted.
ARGUED against it, as a relative bound. Take N fixed and beta large. For SU(N) and n_p = 0, N Im tr U_p = -(1/6) sum_i theta_i^3 + ..., a cubic function of the su(N) field. Its response to an odd perturbation is of order beta^-3 per unit of the perturbation, and the sum over the six plaquettes at a link has no reason to vanish: no Ward identity makes it a divergence-free field. In U(N) the same cubic part is present, and the U(1) field adjusts so that the total sum is zero. So in SU(N) the centre defect beta sum_p rho(Im x_p Y) is of the same order as the odd responses rho(Im x_p Y) times beta. It is a fixed multiple of a part of Psi, not a small one.
ARGUED for the frozen picture. Given the class of the configuration mod the centre (the orbit of U -> z^k U, k an integer on each link), the law of k is a Z_N gauge theory with plaquette weights exp(N^2 beta Re(z^(dk_p) tr U_p)) (PROVED: this is the Wilson weight on the orbit). The cost of a unit of dk_p is N^2 beta |tr U_p| (1 - cos(2 pi/N)), about 2 pi^2 beta |tr U_p|, with a tilt 2 pi beta N Im tr U_p. Both are of order one: this is the "order-one tilt" of row 1724. For 2 pi^2 beta W(p) large the integers n_p are frozen at 0 with activity about exp(-12 pi^2 beta W(p)) for the smallest excitation (one link, six plaquettes). GUESSED: a Peierls bound proves this, if the tilt N Im tr U_p has exponential moments of order one.

**What the large-N theorem must change.**
1. Use (R0). Put the term (t_1/(i n N^2)) zeta_e(tr l_1 Y) on the left side, as a part of the operator. Its leading part is i beta (t_1/n) W(l_1) sum_p rho(Im x_p Y), of order one. Do not bound it.
2. Drop the centre row (C) from the linear hypothesis for the response. (C) is right for means at fixed source (Lemma Z, row 1722), and (PS') keeps it. It is wrong for N^2 Cov.
3. Add the quantisation row in its place. For the response at frozen winding: rho(Theta_p Y) = (2 pi/N) rho(n_p Y), where Theta_p is the left side of (Q). The right side is small if the vortex events n_p != 0 are rare; it is zero in the twin tangent test: the tangent of the winding family has d/d nu of 2 pi nu != 0, so the row excludes it (ARGUED).
4. New open lemmas, which replace (T1-C):
   - **(VORT).** There are c_v > 0 and C, depending on beta only, such that for every N >= 3, every region and boundary condition in the setting of Theorem R, and every plaquette p with its links in G0: P(n_p != 0) <= C exp(-c_v beta). Sharper: the same for the event "some eigenvalue of U_p is within gamma of -1", so that a trigonometric polynomial of degree J replaces the series (Q) with error exp(-c gamma J).
   - **(RESP-Q).** The form of (RESP-Lip) with the SU(N) operator D^e, no centre row, and the row "delta(Theta_p^(J)) = 0" on the response class. U(N) twin: the row is false for U(N) (Theta is a Gaussian variable of variance of order 1/(N^2 beta)), so the statement reads the group. U(1) twin at N = 1: (Q) is empty for U(1) and the row is absent; the theorem then has no centre control and proves nothing, as it must.
   I do not know if (RESP-Q) is true. It is the first form of the hypothesis in this ladder that is not the same for the two groups.

## 4. Rung T2-N

After Lemma C1 the N^-2 terms are of two kinds. The diagonal term, and with it the degenerate row (tr p)^(N^2), is in zeta_e (section 2.1) and belongs to rung T1-C. What is left for T2-N is E0_N, the mergers. They are the same for both groups.

Weight with an exponent q in (1, 2]:  w_q(s) = eta^(k-1) prod_i ( a^|l_i| / |l_i|^q ) e^(m lambda(s)).  Psi_q is the weighted supremum. c'_q = sup_{h>=2} h^q a^-h. Z_R(q) = sum_{mu>=1} mu^-q.

### 4.1 Proposition M1 (multiplicity, not length). PROVED

For a row (s; l_1, e), h = |l_1|, h_i = |l_i|, put

  M_e(s) = sum_{i>=2} n_e(l_i) min(h, h_i)^q.

Then, with psi in the place of rho(x_.), for every row of every length:

  |E0_N| <= ( 2^q/eta + c'_q^2/(2^q eta^2) ) ( M_e(s)/N^2 ) w_q(s) Psi_q ,      |E0_up| <= 4^(1+q) Z_R(q) eta w_q(s) Psi_q.

Proof. tr m = x_m + W(m). Term psi(m, Y_i): the sites of m are sites of s, so lambda does not grow. |m| is h + h_i or h + h_i - 2, so a^(|m| - h - h_i) <= 1 and |m| >= (h + h_i)/2. The weight ratio is at most eta^-1 (h h_i/|m|)^q <= eta^-1 (2 min(h, h_i))^q. After the division by n there are n_e(l_i) terms for the spectator i. Term W(m) psi(Y_i): the ratio is at most eta^-2 h^q a^-h h_i^q a^-h_i <= eta^-2 c'_q^2, and n_e(Y) <= 2^-q M_e(s). Split: as in row 1724 section 5 with the exponent q: equal signs give (1/j + 1/j')^q <= (2/min)^q, opposite signs (4/min)^q, and at most 4 occurrences have a given value of min(j, j'). QED.

Consequence (PROVED). A row is an equation row when M_e(s) <= theta_M eta^2 N^2, for a fixed small theta_M. The length of s does not enter.
- If the distinguished loop is short, h <= K: the row is an equation row as long as the spectators have at most theta_M eta^2 N^2/K^q letters on the link e. So for short loops T2-N is controlled up to multiplicity of order N^2, for sequences of any length.
- The rows that are lost have a long distinguished loop and long spectators, with many letters on one link. The shortest lost row has |s| of order (eta^2 N^2)^(1/(1+q)).

### 4.2 Proposition M2 (a higher floor exponent). PROVED as an implication, same proof as Theorem R

Let (PS-Lip_q) be (PS-Lip) of row 1724 with |l|^q in place of |l|^2. Under (PS-Lip_q)(beta; m, a, kappa), with eta = 1/(4 kappa C_up(q)), C_up(q) = 4^(1+q) Z_R(q) + 6 beta a^4 4^-q e^m, a constant C_N(q) that depends on (a, q) only, and L = the integer part of (N^2 eta^2/(4 kappa C_N(q)))^(1/(1+q)), the conclusion of Theorem R holds with the weight w_q and the floor a^(-L/2) = exp(-c N^(2/(1+q))).
Proof. I rechecked each use of the exponent 2 in row 1724: the split sum (Z_R(q) in place of zeta(2)); the ratio of the current term (a^4/4^q); the E_N bound (sum_i n_e(l_i) min^q <= L^(1+q), in place of L^3); step (a) (the condition on K is 2 h^q a^(-h/2) <= eta for h > K, and eps <= eta/c'' with c'' = sup h^q a^(-h/2)); step (c) (h^q a^-h in place of h^2 a^-h); step (d) (no change). QED.
The exponent 2/(1+q) is any number below 1. As q -> 1, Z_R(q) grows like 1/(q-1), so eta tends to 0 and the constants are not uniform. (PS-Lip_q) is a different hypothesis for each q. Like (PS-Lip) it is not proved at any beta and is doubted on the weak side.

### 4.3 Lemma M3 (no product weight does better). PROVED

Let phi be a positive function on the integers h >= 2. Suppose the split sum is bounded, sum_{j=2}^{h-2} phi(j) phi(h-j) <= C_s phi(h) for all h. Then for every h >= 5 there is j with phi(h)/(phi(j) phi(h-j)) >= (h-3)/C_s.
Proof. The sum has h - 3 terms; one of them is at most C_s phi(h)/(h-3). QED.
Meaning. A weight a^|l| phi(|l|) per loop needs the split bound (the split has coefficient one). Then a merger of two loops of lengths j and h - j costs at least (h-3)/C_s in the weight, and it comes with n_e/N^2. For two loops that pass the link e a number of times proportional to their length, the merger row sum is of order h^2/N^2. So a weighted supremum norm of product form cannot give equation rows beyond h of order N. Proposition M2 reaches N^(1-delta). Control "uniform in the sequence length" is not possible in this norm.

### 4.4 Lemma M4 (pinning stops at order N^2 factors). PROVED

Let mu have the Wilson conditional law at a link e of the plaquette p, let W(p) != 0, N |W(p)| >= 3, and 0 < eps < |W(p)|/2. Then

  E_mu |x_p|^Q >= (1/2) (|W(p)|/2)^Q e^(-12 beta N^2)   for every Q,

so the moment pinning E|x_p|^Q <= eps^Q fails for Q > (12 beta N^2 + ln 2)/ln(|W(p)|/(2 eps)).
Proof. Given the other links, the density of U_e with respect to Haar measure is e^(S_e)/Z with |S_e| <= 6 beta N^2, so it is at least e^(-12 beta N^2). Under Haar measure U_p is Haar distributed, E|tr U_p|^2 = N^-2, so P(|tr U_p| >= |W(p)|/2) <= 4/(N^2 W(p)^2) <= 4/9. On the complement |x_p| > |W(p)|/2. QED.
Consequences (PROVED).
- (AP) holds only for Q up to a constant times N^2. Theorem R needs Q >= L/2 + 1. So in every scheme of this kind L is at most a constant times N^2, and the floor is at least a^(-c N^2), for every choice of weights.
- "(T2-N) with Q = infinity" (row 1724 section 8) has an empty setting for the Wilson law. The row (tr p)^(N^2) has N^2 pinned factors. It is at the edge of the pinned range or outside it. Its content is a large-deviation statement at speed N^2, not a perturbative one.

### 4.5 The sharpest lemma for T2-N. OPEN

**(T2-N*).** In the setting of Theorem R with the weight w_q and with Q = Q_N, the largest number of factors for which (AP) holds (of order N^2 by Lemma M4): there are theta < 1/(4 kappa) and C, depending on (beta, m, a, kappa, q) only, such that for every row (s; l_1, e) with s inside G, e in G0, at most Q_N loops, and M_e(s) > theta_M eta^2 N^2:

  |E0_N(s; l_1, e)| <= theta w_q(s) Psi_q + C tau w_q(s) e^(-m R).

By Proposition M1 the rows with M_e(s) <= theta_M eta^2 N^2 need nothing. By Lemma M3 the lemma cannot follow from a count of weights. With (T2-N*) the floor of the merger part is a^(-Q_N), that is exp(-c N^2) (ARGUED: step (c) of Theorem R, the rows with more than Q_N loops have |s| >= 2 Q_N). The floor does not go away.
What the lemma says in plain terms: the response of the trace of a merged loop m, when both parents are long and share a link many times, is small against the product weight of the parents. The true size of tr U_m is at most 1, far below the weight a^|m|. The loss is in the norm, which lets long loops be large. GUESSED: the right repair is not a better weight but a bounded class for long loops (the C*-seminorm class R_W of row 1722), where a merger is a product in an algebra and costs no polynomial factor.

## 5. The floor

### 5.1 Can the floor of row 1724 be removed?

No, not inside this architecture (a weighted supremum norm on centred sequences, one linear inversion, pinning as the a priori input). Three separate reasons:
1. Pinning stops at order N^2 factors (Lemma M4, PROVED). Best floor: exp(-c N^2).
2. Product weights stop below length N (Lemma M3, PROVED). Proved floor: exp(-c N^(2/(1+q))), q > 1 (Proposition M2).
3. The centre term. In the form of row 1724 section 11.3 its a priori size is tau/N on the rows where the spectators do not read e (Lemma C4(b)), and of order one on the others. That is a floor of order 1/N, above the two others. In the corrected form (section 3.3) it is in the operator, and its floor is the vortex rate of (VORT).
The floor can be raised in the exponent. It cannot be removed, because all three reasons are statements about events of probability exp(-c N^2) or about observables of degree N, and the response equation on short sequences does not see them.

### 5.2 What remains for a floor-free clustering statement

A floor is not the obstacle by itself. ARGUED: a clustering bound with a floor phi is enough for a gap at fixed N if it holds in the sense of total variation at one finite scale. The tool is a finite-size criterion of Dobrushin-Shlosman type (CITED from memory, UNVERIFIED; I recall the "constructive criterion" of Dobrushin and Shlosman, about 1985: for a finite-range specification with compact spins, if for one finite set V the sum over y in the boundary of V of k_y is less than |V|, where k_y is the largest Kantorovich distance, for the metric that counts the sites where two configurations differ, between the conditional laws in V for two boundary conditions that differ at y only, then the Gibbs state is unique and its correlations decay exponentially at all distances). Arithmetic (ARGUED): if the law at a link x changes by at most C(e^(-m|x-y|) + phi) in total variation, then k_y <= C' m^-4 + C phi |V|; a cube of side R_0 of order m^-4 passes the criterion if phi R_0^3 is small. R_0 does not depend on N, so phi = exp(-c N^(2/3)) is small enough for all large N. The N-uniformity of m is then used at one scale only.

So the inputs that a gap at fixed N needs are, by name:
- **(CONV), OPEN.** From the bounds of Theorem R on sequences of at most L letters to a bound in total variation for the law of a link (or of a small block of gauge-invariant variables) under a change of the boundary condition: TV <= C_N' sup_s |rho(x_s)|/w(s), with C_N' at most a power of N. The difficulty: a total variation distance on SU(N) tests polynomials of degree of order N^2, and Theorem R covers degree below N. GUESSED route: TV^2 <= (1/2) relative entropy, and the relative entropy of two block laws is N^2 times a difference of a rate function in loop variables; a strictly convex rate function then gives TV <= C N times the response on short loops. This is the free-entropy route that row 1722 section 7 names; no formula is known to me.
- **(ALL-BC), OPEN.** The criterion takes a supremum over all boundary conditions. Theorem R needs (AP), which holds for pinned laws. Boundary conditions that are not pinned have probability exp(-c N^2) but are not excluded by a supremum. This is rung T3 (bad regions); the criterion must be used in a form with rare bad blocks.
- **(RESP-Q) and (VORT)** (section 3.3), in place of (T1-C) and of the centre row of (RESP-Lip).
- **A true linear hypothesis at the chosen beta.** (PS-Lip), (PS-Lip_q) and (RESP-Lip) are hypotheses; none is proved at any beta (row 1724), and Proposition F2 shows that (RESP-Lip) cannot hold on the weak side on a class that holds the U(N) responses.
- (T2-N*) is not needed for a gap if (CONV) holds with the floor of Proposition M2. It is needed only if a better floor is wanted.
Rung T5 (floor-free clustering gives a transfer gap) is unchanged and is reached only after (CONV) and (ALL-BC).

## 6. Twin tests (README rule)

- Lemmas C1 to C3: they state the difference of the groups as an identity; for U(N) zeta = 0. PASS (they read the group by construction).
- Proposition F1: theta = 0 for U(N), theta = 1 for SU(2). PASS.
- Proposition M1, M2, Lemma M3, M4: no group is read (mergers and pinning are the same for U(N)). They claim nothing about SU(N) against U(N). At N = 1 Proposition M2 is empty (N >= N0 fails), as in row 1724.
- (RESP-Q): the quantisation row is false for U(N) and absent for U(1). It reads the group. It is a hypothesis, not a result.

## 7. Open items by name

(VORT); (RESP-Q); (T2-N*); (CONV); (ALL-BC); the Gaussian limit in Proposition F1 (iv); a bound for Lemma C4(c) (the conditional variance of N Im tr p at scale one for beta > 1/12); the U(N) Coulomb statement used in Proposition F2; the constants C_N(q) of Proposition M2 written out; (T1-C) in 4D (not proved, not refuted).

## Ladder update

| Rung | Change |
|---|---|
| T1-C | REFUTED in the twin, REROUTED. Kept with its counterexample: Proposition F1 (one-plaquette SU(N): the centre defect of the response to the odd source Im tr V is the whole source at N = 2, and tends to it as beta -> infinity at fixed N >= 3; exact series for N = 2, 3, 4; U(N): zero). In 4D: not proved, not refuted, expected false as a relative bound. If it were true the hypothesis (RESP-Lip) would be the same for U(N) and SU(N) (Proposition F2). New exact structure, PROVED by the author: all SU(N)-only terms of the response equation are one term zeta_e (Lemma C1); the exact centre row (CR) (Lemma C2); zeta_e is the first moment of the determinant charge (Lemma C3); the integer relation (Q) (Lemma C5). Needs the cross-provider check |
| T1-Q (new, replaces T1-C) | (VORT): the winding integers n_p are frozen, P(n_p != 0) <= C exp(-c_v beta), uniformly in N and the boundary. (RESP-Q): the linear hypothesis with the SU(N) operator, no centre row, and the quantisation row. Open; statement check first |
| T2 / T2-N | SPLIT. The diagonal term and the degenerate row (tr p)^(N^2) move to zeta_e (rung T1-Q). The mergers: controlled by the multiplicity at one link, for every length (Proposition M1, PROVED); floor exp(-c N^(2/(1+q))), q in (1, 2] (Proposition M2, PROVED as an implication); no product weight passes length N (Lemma M3, PROVED); pinning stops at order N^2 factors, so Q = infinity is an empty setting (Lemma M4, PROVED). Remaining: (T2-N*), open, and not needed for a gap if (CONV) holds |
| T1 | The response equation is now (R0): U(N)-form operator D0, split and merger errors, and the one SU(N) term zeta_e. Theorem R holds with the exponent 2/(1+q) |
| T3 | New demand (ALL-BC): a finite-size criterion takes a supremum over boundary conditions; the bad boundary conditions must enter as rare blocks |
| T5 | Unchanged. Reached only after (CONV) and (ALL-BC) |
| T6 | CORRECTED. The planar connected response that a gap at fixed N needs is the limit of N^2 Cov at frozen winding. It is not the derivative of the sourced planar field in the odd sector: the limit in N and the derivative at zero source do not commute for SU(N) (twin, PROVED at N = 2 and at large beta). Its centre row is (Q), not the Maxwell line |
| T7 (new) | (CONV): from response bounds on sequences of fewer than N letters to total variation of a link or block law, with a loss of at most a power of N. Then a finite-size criterion (CITED from memory, UNVERIFIED) turns clustering with a floor at one scale into floor-free clustering. Open |
| PS ladder | PS9 (RESP): line 2 (the Maxwell line) is false for N^2 Cov in SU(N); replace by (Q) at frozen winding. Row 1722 Lemma Z and (PS') are not affected: they are statements about means at fixed source |

RESULT: T1-C refuted in the twin and rerouted; T2-N bounded, not uniform. PROVED (author only): every SU(N)-only term of the response equation is one term, the Ward defect zeta_e of the trace direction, equal to the first moment of the determinant charge (exact check N = 2, 3, 4); in the one-plaquette twin the centre defect of the odd response is the whole source (N = 2; any N as beta grows), so (T1-C) fails there and the Maxwell line of (RESP) is false for N^2 Cov; if (T1-C) held, the hypothesis would not read the group. Replacement: frozen winding integers, (VORT) and (RESP-Q), open. Mergers: controlled by multiplicity at a link; floor exp(-c N^(2/(1+q))), q > 1; product weights stop below N; pinning stops at N^2 factors. The floor cannot be removed here; a gap needs (CONV), total variation at one scale, open.
