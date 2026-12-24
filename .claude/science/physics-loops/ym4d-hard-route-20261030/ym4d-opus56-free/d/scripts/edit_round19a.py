p='work/new/sec5.md'
s=open(p,encoding='utf-8').read()
assert '### 5.5' not in s
new = r'''
### 5.5 The centre-neutral sector: two gluons

Corollary 7.1 bounds the whole flip-even spectrum. The lowest excitation in it is one gluon, and one gluon carries the charge of a centre symmetry of the thin torus. This section treats the states without such a charge. Their gap is asymptotically twice as large, again uniformly in the cutoff and in the base. (The question is Misumi's: arXiv:2612.00849 proves both limits for a fixed lattice torus and conjectures them for the continuum theory. The comparison is in Section B.11, after Corollary 8.4.)

*Thin flips.* In the setting of Section 2 let C_1 (C_2) multiply all links U_1 (U_2) of a slice x_3 = const that cross from x_1 = n-1 to 0 (from x_2 = n-1 to 0) by -1. C_1, C_2 and C commute with each other and with K, V, P, hence with T_3. Their squares are 1, and they map positive functions to positive functions, so C_1 Omega = C_2 Omega = Omega. A vector is *neutral* if C_1 = C_2 = 1 on it. The flip-even gauge-invariant sector is the sum of the neutral sector, which contains Omega, and of three charged sectors, on which C_1^a C_2^b = chi(a,b) with a character chi != 1 of (Z/2)^2. For g = (a,b) in {0,1}^2 and k in {0,1} put

  Z^{g,k}(M_3,M_4) = Tr(T_3^{M_3} C_1^a C_2^b C^k),   Z_+^g = (Z^{g,0} + Z^{g,1})/2.

As in Section 2.1, Z^{g,k} is the partition function with the twists n_12 = 1, n_13 = a, n_23 = b, n_34 = k. In frame 4 the first three belong to the cross-section, and the last one is the flip C' of the 3-links. So

  Z_+^g(M_3,M_4) = Tr((T_4^g)^{M_4} (1 + C')/2),     (5.11)

where T_4^g >= 0 is the operator of Section 2.1 for the direction 4, with the signs eta_p of the twist g on the plaquettes of the slices. It is trace class and commutes with the projection (1 + C')/2.

Let lambda_1(M_4) be the top eigenvalue of T_3 on the cross-section M_4, N(M_3,M_4) the sum of (lambda/lambda_1(M_4))^{M_3} over the eigenvalues of T_3 in the neutral flip-even sector other than lambda_1, with multiplicity, and K_chi(M_3,M_4) the same sum over the sector of chi. Then y_g = Z_+^g(M_3,M_4) lambda_1(M_4)^{-M_3} is 1 + N + sum_chi chi(g) K_chi, and by the orthogonality of the characters

  (1/4) sum_g y_g = 1 + N,   (1/4) sum_g y_g^2 = (1 + N)^2 + sum_chi K_chi^2.     (5.12)

**Proposition 7.4 (doubling without charges; PROVED, for all n and beta).** Let Phi_+(M) <= 1/50, theta = 13 Phi_+(M) and u = max(theta^2, 16 N(M,2M)). Then u < 1/4, and for every M_4 >= 2M every eigenvalue of T_3 on the neutral flip-even sector except lambda_1 is at most u^{1/M} lambda_1.

(One neutral trace N(M,2M) of the order theta^2 therefore doubles the rate. The reason: a doubling step in direction 4 squares every Z_+^g, and after averaging over g the charged states enter only through K_chi^2.)

*Proof.* Z_+ = Z_+^{(0,0)} satisfies (T) with D = 2. Use Theorem 1 with a = (M,M) and K_2 = 13; so theta <= 0.26, and f and E are as there. (If Phi_+(M) = 0, take a small positive theta.)
 *Top eigenvalue.* M_3^{-1} log Z_+(M_3,M_4) decreases in M_3 to log lambda_1(M_4), and E >= 0. So

  f M_4 <= log lambda_1(M_4) <= f M_4 + E(M_3,M_4)/M_3   for all M_3.     (5.13)

 In particular 1 + N + sum K_chi = Z_+/lambda_1^{M_3} <= e^{E(M_3,M_4)}.
 *One step.* Let k >= 0, M_3 = 2^k M, M_4 = 2^{k+1} M, N_k = N(M_3,M_4), Th = theta^{2^{k+1}} <= 0.068. By Theorem 1 (b), E(M_3,M_4) <= (2/39) theta^{2^k} and E(M_4,M_4) <= Th/39. So N_k + sum K_chi <= 0.052 theta^{2^k}; hence N_k <= 0.0136 and sum K_chi^2 <= 0.0028 Th.
 By (5.11), Z_+^g(M_3,2M_4) <= Z_+^g(M_3,M_4)^2. Divide by lambda_1(2M_4)^{M_3}, average over g and use (5.12):

  1 + N(M_3,2M_4) <= r ((1 + N_k)^2 + sum K_chi^2),   r = (lambda_1(M_4)^2/lambda_1(2M_4))^{M_3}.

 By (5.13), log r <= 2 M_3 E(M_4,M_4)/M_4 = E(M_4,M_4) <= Th/39. So N(M_3,2M_4) <= 2.02 N_k + 0.03 Th. As N(2M_3,2M_4) <= N(M_3,2M_4)^2, this gives N_{k+1} <= (2.02 N_k + 0.03 Th)^2.
 *Induction.* N_k <= u^{2^k}/16 for all k. For k = 0 this is the definition of u. Since Th <= u^{2^k}, N_{k+1} <= (2.02/16 + 0.03)^2 u^{2^{k+1}} <= u^{2^{k+1}}/16. And u <= max(0.068, 16 . 0.0136) < 1/4.
 *All base sides.* Let A = 2^{k+1} M <= M_4 <= 2A, M_4 = (1-t) A + t . 2A, M_3 = 2^k M. By (5.11) log Z_+^g(M_3, .) is convex. By (5.13) lambda_1(M_4)^{M_3} >= e^{f M_3 M_4}, lambda_1(A)^{M_3} <= e^{f M_3 A + E(A,A)/2} and lambda_1(2A)^{M_3} <= e^{2 f M_3 A + E(2A,2A)/4}. So

  y_g(M_3,M_4) <= e^{Th/78} y_g(M_3,A)^{1-t} y_g(M_3,2A)^t <= e^{Th/78} ((1-t) y_g(M_3,A) + t y_g(M_3,2A)),

 and the average over g gives 1 + N(M_3,M_4) <= e^{Th/78} (1 + max(N(M_3,A), N(M_3,2A))). Both numbers are <= 0.157 u^{2^k}. So N(M_3,M_4) <= 0.2 u^{2^k}, and each term (lambda/lambda_1)^{2^k M} of this sum is <= u^{2^k}. []

*More twists.* Boxes as in Section 5.2 may carry twists in several planes. The twist (1,a,b,k) in the planes (12), (13), (23), (34) means the periods l_2, l_4 in the directions 2, 4 and

  U(e + l_1 e_1) = (-1)^{eps_2(e)} U(e),   U(e + l_3 e_3) = (-1)^{a eps_1(e) + b eps_2(e) + k eps_4(e)} U(e).

"Any twist" in (S2) includes these. (In Appendix B the rules are local and commute with signs that are constant on cells; which twist the box has plays no role there.) Let w_g = 1, j, i, k for g = (0,0), (1,0), (0,1), (1,1). It commutes with i if a = 0 and anticommutes with i if a = 1; the same for j and b. Let V^g be the field of twist (1,a,b,0) that has, on the links of the box, the value i, j, w_g on those that cross in the directions 1, 2, 3, and 1 elsewhere. It is flat. Let tau_mu^g and L_0^g be its covariant shifts and its Laplacian, as in Section 2.2, Step 2; V^{(0,0)} = V.

**Proposition 7.5 (PROVED, an implication).** Make the assumptions of Theorem 7, let k_3, k_4 be integers with 2 <= k_3, k_4 <= k_max, and let Lam be the box with the sides (2s, 2s, k_3 s, k_4 s). Then for every g, with o(1) for B -> infinity uniformly in d (k_max is fixed),

  Z^{g,0}(Lam) = (1 + o(1)) 2 exp(v (c_X + log kappa(beta) - (3/2) h_0)) / det L_0^g(Lam),   Z^{g,1}(Lam) <= e^{-c L^2} Z^{g,0}(Lam).     (5.14)

*Proof.* For g = (0,0) and k_3 = k_4 this is (5.8) together with (5.3). The proof in Section 5.3 works for all g. These are the places where the twist enters.
 - *Step 1.* sig may be a product of flips in several directions j != i. It commutes with T_i and preserves the measure, and sig^2 = 1; the proof of Lemma 7.2 uses nothing else.
 - *Step 2 (b), (c).* In part (i) of the proof of Proposition 2.2, g_1 and g_2 are brought near i and j as before. g_3 commutes or anticommutes with them up to C e, exactly as w_g does. So w_g^{-1} g_3 almost commutes with i and j, and g_3 is near w_g or -w_g. g_4 is near 1 or -1, and for k = 1 this contradicts |g_3 g_4 + g_4 g_3| <= e. So for k = 0 there are again four vacua, V^g and its images under the flips of the 3-links and of the 4-links, each with the stabiliser {1,-1}; for k = 1 every field has a plaquette with |1 - u_p| >= c s^{-2}. The tau_mu^g commute, and L_0^g >= c s^{-2} already because of the directions 1 and 2. The sums in (a) are uniform in the shifts of the grids. So (5.3) and (c) hold with L_0^g in place of L_0.
 - *Step 2 (f).* t om is now also nonzero on links that cross in direction 3. The bounds c s^3 |om|^2 <= |t om|^2 <= C s^3 |om|^2 remain true, and in part (i) of the proof c still commutes with i and j up to small errors. The rest of the proof of Lemma 7.3 does not see the direction 3.
 - *Step 3.* The lift of V^g to Z^4 has values in {+-1, +-i, +-j, +-k} and no curvature. So it is h~.1 with h~ in this group, h~(0) = 1. It has the periods 2 l_mu; so h~(x + 2 l_mu e_mu) = h~(x) c_mu, where c_mu is up to a sign the square of a holonomy, that is 1 or -1, and h~ has the periods 4 l_mu. The rest is unchanged.
 - *Step 4 (b)* is needed also for i = 4 and the cross-section (2s, 2s, k_3 s) with the twists (12), (13), (23). The proof is the same: Z^{tw} <= Z, because one can insert the flips one after the other, and the lower bound comes from Steps 3 and 2 (b), for the boxes with l_4 = s and 2s.
 - *Step 5.* The transfers are now (s,s,s,s) -> (s,s,s,k_4 s) -> (s,2s,s,k_4 s) -> (2s,2s,s,k_4 s) -> (2s,2s,k_3 s,k_4 s), the third with the flip of the 2-links, the last one with sig = C_1^a C_2^b. In the last one M_3^sig(k_3 s) >= Z^{g,0}(Lam)/Z^{(0,0),0}(Lam) >= B^{-C} by Steps 3, 2 (b) and 4 (a). This gives (5.7) and the first half of (5.8) for the twist (1,a,b,0). For the second half leave out the step in direction 4, and then use (5.2) in direction 4 with the twists (12), (13), (23) in the cross-section and sig = the flip of the 3-links, as before. []

*Gaussian numbers.* In the colour basis i, j, k the operator Ad(w_g) is diagonal, with the entries chi_i(g) = (-1)^a, chi_j(g) = (-1)^b, chi_k(g) = (-1)^{a+b}. So the gluons of the colours i, j, k carry the charges of C_1, of C_2 and of both. Let the base sides M_3, M_4 be in units of level zero. The momenta k_1, k_2, k_4 and the energies omega(k) are those of (2.2) with n = 2s, while k_3 runs over (2 pi Z + phi)/M_3 with e^{i phi} = chi_c(g). As prod_{k_3} (2 cosh w - 2 cos k_3) = 2 cosh(M_3 w) - 2 cos phi,

  1/det L_0^g = Lam_G(M_4)^{M_3} G^g(M_3,M_4),   Lam_G(M_4) = exp(- sum omega(k)),   G^g = prod (1 - chi_c(g) e^{-M_3 omega(k)})^{-2},     (5.15)

sum and product over the colours c and (k_1,k_2,k_4). Put 1 + N_G = (1/4) sum_g G^g and X = -2 sum log(1 - e^{-M_3 omega(k)}).
 (i) 0 <= N_G <= X^2 e^X, if M_3 >= 2s. Expand G^g in powers of the chi_c(g). The coefficients are >= 0 and add up to e^X. The average of chi_i^p chi_j^q chi_k^r over g is 1 if p, q, r have the same parity, and 0 otherwise. So besides the constant term 1 only terms of degree >= 2 survive, and N_G <= e^X - 1 - 2 sum y, y = e^{-M_3 omega(k)}. As M_3 omega >= 1.76, y <= 1/2 and X - 2 sum y <= sum y^2/(1-y) <= 2 (sum y)^2 <= X^2/2.
 (ii) Let M = 2sm with an integer m >= 1. By the proof of Lemma 2.1 the sum of e^{-M omega(k)} over the colours and momenta is at most C(eta) e^{-(1 - eta/2) omega_{2s} M} for M_4 <= 2M, with C(eta) independent of m and s. The sum of the p-th powers of the terms is at most the p-th power of the sum. So for p = 1, 2, 4: X(pM,2M) <= C(eta) e^{-p (1 - eta/2) omega_{2s} M}. The same bound with p = 1 holds for Phi_G(M).

**Corollary 7.6 (the neutral gap; PROVED, an implication).** For every eta in (0,1) there are an integer m and a number B_0(eta) such that the following holds for B >= B_0(eta), in the situation of Corollary 7.1, for ALL j. Let T be T_3^{d_j}, the transfer operator for one unit of level zero, and write its eigenvalues on the flip-even sector as e^{-E} times the top one.
(a) On all base sides M_4 >= 4sm every neutral state except the vacuum has E >= (2 - eta) omega_{2s}.
(b) On the base side M_4 = 4sm the lowest neutral E > 0 is at most (2 + eta) omega_{2s}, and the lowest E > 0 of all lies between (1 - eta) omega_{2s} and (1 + eta) omega_{2s}.

*Proof.* Write omega = omega_{2s}, M = 2sm, lambda_1 for the top eigenvalue of T at M_4 = 2M, and a_0 = exp(4 s^2 M (2M) (c_X + log kappa(beta) - (3/2) h_0)) Lam_G(2M)^M. By (5.14) and (5.15)

  Z_+^g(pM,2M) = (1 + o(1)) a_0^p G^g(pM,2M),   p = 1, 2, 4.     (5.16)

 m is fixed first, depending on eta; then B is large. C(eta) does not depend on m. Note 1.76 m <= omega M <= pi m.
 *Top eigenvalue.* By (5.13) and Theorem 1 (b), lambda_1^{2M} >= Z_+^{(0,0)}(2M,2M) e^{-theta^2/39}, and G^{(0,0)} >= 1. By (5.12), lambda_1^{4M} <= (1/4) sum_g Z_+^g(4M,2M). So

  (1 - o(1)) a_0 e^{-theta^2/78} <= lambda_1^M <= (1 + o(1)) a_0 e^{N_G(4M,2M)/4}.

 *(a)* 1 + N(M,2M) = (1/4) sum_g Z_+^g(M,2M)/lambda_1^M <= (1 + o(1)) e^{theta^2/78} (1 + N_G(M,2M)). By (i) and (ii), N_G(M,2M) <= C(eta) e^{-(2 - eta) omega M}; by Theorem 7 and (ii), theta <= C(eta) e^{-(1 - eta/2) omega M} + o(1). So the number u of Proposition 7.4 is at most C(eta) e^{-(2 - eta) omega M} + o(1). For m large, and then B large, this is <= e^{-(2 - 2 eta) omega M}. Proposition 7.4 gives (a) with 2 eta in place of eta.
 *(b)* 1 + N(2M,2M) >= (1 - o(1)) (1 + N_G(2M,2M)) e^{-N_G(4M,2M)/2}. Two gluons in the lowest mode of the colour i give N_G(2M,2M) >= 3 e^{-4 omega M}, while N_G(4M,2M) <= C(eta) e^{-(8 - 4 eta) omega M}. So N(2M,2M) >= e^{-4 omega M} for m large and then B large. If E is the lowest neutral energy, N(2M,2M) <= e^{-EM} N(M,2M) <= e^{-EM} e^{-(2 - 2 eta) omega M}. So E <= (2 + 2 eta) omega.
 For all flip-even states together let S_p = Z_+^{(0,0)}(pM,2M)/lambda_1^{pM} - 1. In the same way S_2 >= (1 - o(1)) (1 + 2 e^{-2 omega M}) e^{-N_G(4M,2M)/2} - 1 >= e^{-2 omega M}, and S_1 <= theta <= e^{-(1 - eta) omega M} by the proof of Proposition 7.4. As S_2 <= e^{-EM} S_1 for the lowest energy E, E <= (1 + eta) omega. The bound from below is Theorem 1 (c): e^{-EM} <= theta. []

*U(1).* Section 5.5 uses Theorem 1, which holds for every group, and Step 2, which fails for U(1) (Section 5.4, item 4).
*Checks* (script `work/scripts/check_neutral.py`): (5.15) with its charges against the determinant of the matrix L_0^g built from quaternions, 7 boxes and all g, to 3e-13. All inequalities in the proof of Proposition 7.4, and (i), for the exact Gaussian traces y_g = G^g with n = 1, 2, 3, 4, 6 and m = 3 to 6 (17 cases with Phi_G <= 1/50): no violation. There the quotient of -M^{-1} log u and omega grows from 0.36 to 1.2 for m = 3 to 6, and tends to 2 only slowly, like 2 - C/m; the upper bound (1/M) log(N(M,2M)/N(2M,2M)) is between 2.04 and 2.10 times omega.
'''
s = s.rstrip('\n') + '\n' + new
open(p,'w',encoding='utf-8').write(s)
print('ok')
