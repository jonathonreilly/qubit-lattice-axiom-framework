base = "(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/new/"
def rd(n):
    with open(base+n, encoding="utf-8") as f: return f.read()
def wr(n,s):
    with open(base+n,"w",encoding="utf-8") as f: f.write(s)
def sub(s,old,new):
    c = s.count(old)
    assert c==1, (c, old[:80])
    return s.replace(old,new)

s = rd("appB.md")
s = s.rstrip("\n") + "\n\n" + r"""### B.15 The isotropic theory in all volumes: an upper bound for the gap

The large boxes of B.11, B.13 and B.14 have two thin directions. This section is about boxes without a twist that are large in all four directions, the setting of the crux. It gives the easy half of the expected law. In units of level zero the gap is at most a small number, for every cutoff and in every volume. So the correlation length of the lattice theory is at least a constant times d_N, and a continuum limit on R^4 is not trivial. The reason is simple: the average of a local function of U_0 over a cube of side s/2 has the value of the free field, up to an error C/s, except with a probability e^{-c L^2}; and the chessboard estimate carries such an event from X to every volume at the price of a factor e^{CL}.

*Notation.* B and s are as in Theorem 8, and N >= 0 is arbitrary. In this section Lam is a box without twist whose sides are any multiples of s, and v is its volume. P_Lam is Wilson's law on Lam for the coupling beta^(N), together with the kernels; u = U_0; E_Lam and Cov_Lam belong to P_Lam. Let f(x) = min(1, |x|^2) for x in R^3, and for y in T_0

  F_y = min(1, B |1 - u_p|^2),   p = the plaquette with the lowest corner y in the plane (1,2).

G(R) is the number from the proof of Corollary 8.2 (d): the Fourier coefficient at R e_3 of the entry (12,12) of d(q) Q(q)^{-1} d(q)* on the infinite lattice. Let (x,x') be a centred Gaussian pair in R^3 x R^3 with E x x^T = E x' x'^T = G(0) 1 and E x x'^T = G(R) 1, and put phi_1 = E f(x) and ga(R) = Cov(f(x), f(x')). In that proof it is shown that there are R_0 and c > 0, which depend only on c_2 and C_2, with

  ga(R) >= (G(R)/G(0))^2 |f_2|^2 >= c R^{-8}   for R >= R_0.     (B.28)

(G, phi_1 and ga may depend on N and B through W, but only within the class (G2).) In this section C, c > 0 depend only on constants that are fixed before B, and on P_2.

**Theorem 12 (PROVED from Theorem R and Z.minLength = 0).** Let B be large enough and s as in Theorem 8. For every N >= 0 and every box Lam as above:
(a) For all y in T_0 and all even R with 2 <= R <= s^{1/10}

  | E_Lam F_y - phi_1 | <= C/s,   | Cov_Lam(F_y, F_{y + R e_3}) - ga(R) | <= C R/s.     (B.29)

(b) Let la_1 > la_2 be the two largest eigenvalues of Wilson's transfer operator in some direction, for a cross-section with sides in s Z. Then d_N log(la_1/la_2) <= s^{-1/11}.
 In words: in units of level zero the gap is at most s^{-1/11}; in lattice units the correlation length of the isotropic theory is at least s^{1/11} d_N, in every volume.
(c) Let om be a limit of the states of the blocked fields on a sequence of boxes Lam that fill R^4, with N -> infinity, and let H be the Hamiltonian constructed from it as in Corollary 8.2 (a), (b). The lowest point of the spectrum of H on the orthogonal complement of Om is at most s^{-1/11}. In particular the theory on R^4 in Corollary 9.2 is not trivial, and its gap m satisfies 0 < m <= s^{-1/11}.
(d) (Uses also the field `running` of `Selected`, a part of Theorem R that is not used elsewhere: for every eps > 0 there is m(eps) with |beta_m - b_m| <= eps log d_m for all N >= m >= m(eps).) For N -> infinity log d_N = (1/g + o(1)) beta^(N). So in every volume the correlation length of the lattice theory with the coupling beta^(N) is at least exp((1/g - o(1)) beta^(N)). For SU(2) 1/g = 3 pi^2/11, the exponent of asymptotic freedom.

(In the release g = 11 C_A/(24 pi^2), `slopeConstant` in `Gauge/Colors.lean`, where C_A is the Casimir number of the adjoint representation for the norm in which i, j, k are orthonormal; so C_A = 8 for SU(2).)

*Proof of (a). Step 1 (the event).* Let q = [0,s/2]^4 and let Y_q be the set of the y in T_0 with a distance >= R + c_0 + 2 from the complement of q and with y = y_0 modulo 2, y_0 given; c_0 <= 2 ka_0 is the number from B.11. Its size n is at least s^4/400. Put

  Av = n^{-1} sum_{y in Y_q} F_y,   Pr = n^{-1} sum_{y in Y_q} F_y F_{y + R e_3},   phi_2 = ga(R) + phi_1^2,

 and let AA be the event that |Av - phi_1| > C_7/s or |Pr - phi_2| > C_7 R/s, with a constant C_7 that is chosen below.

*Step 2 (the explicit model on X).* Claim: P*(AA) <= e^{-L^2} on the cube X.
 Take the computation in Step 2 (d) of Section 5.3, with the origin of the comb gauge at the lowest corner of q; so no crossing link lies in q. Put the indicator function of the gauge-invariant event AA into the integrals. For given holonomies g let gam_g be the Gaussian law of Y in N_0 with the density proportional to exp(-(B/2) <d^Y + y, W^ (d^Y + y)>), let m_g >= 0 be the minimum of this exponent (without the sign), and let AA_g be the set of the Y with |Y_l| <= C s^2 tau for which e^Y A(g) lies in AA and has all plaquettes within tau of 1. Then

  P*(AA) <= e^{-s} + (Bs)^C sup_g e^{-m_g} gam_g(AA_g).     (B.30)

 Indeed the fields with f_X >= 5 s^4 L contribute at most e^{-s} (first item in Step 5 of Section 5.3); the determinants are bounded in (d) there, uniformly in g, by (Bs)^C exp(b_X s^4); and Z*(X) >= (Bs)^{-C} exp(b_X s^4) by (e).
 On AA_g let x_p = B^{1/2} (d^Y + y)_p. As log u_p = (d^Y + y)_p + O(s^C tau^{3/2}) and tau^2 = C s^4 L/B, we have F_y = f(x_p) + O(s^C B^{-1/4}) for the plaquettes p that occur in Av and Pr. f takes values in [0,1] and |f(x) - f(x')| <= 2 |x - x'|.
 - *The mean.* Let mu be the mean of x under gam_g. Then <mu, W^ mu> = 2 m_g, so |mu|^2 <= 2 m_g/c_2. The g with m_g > L^3 contribute at most (Bs)^C e^{-L^3} to (B.30). For the others, if x is replaced by xo = x - mu, Av and Pr change by at most 4 n^{-1/2} |mu| <= 1/s.
 - *The covariance.* xo is a centred Gaussian vector with the covariance K = d^ (d^* W^ d^)^{-1} d^*, the inverse taken on N_0. K = W^^{-1/2} Pi W^^{-1/2} with an orthogonal projection Pi, so K <= 1/c_2. Let K' be the same operator with all 1-forms in place of N_0 (and the inverse on the complement of the kernel of d^). By Step 2 (d) every 1-form is the sum of a gradient D^phi, an element of N_0 and a form on the four axis links, and d^ D^ = 0. So the ranges of d^ on N_0 and on all 1-forms differ by at most 12 dimensions: K' - K >= 0, and its trace is at most 12/c_2.
  In momentum space K' is d(k) Q(k)^{-1} d(k)* on the grids that are shifted by the holonomies. No crossing link lies in q. So for y in Y_q the covariance of the pair (x_p, x_{p'}), p' = p + R e_3, under K' does not depend on y, and it is the one of the pair (x,x') above up to O(R/s); the diagonal blocks are G(0) 1 + O(1/s). (The difference between a sum over a grid of mesh 2 pi/s and the integral, as in the proof of Corollary 8.2 (d).) The smallest eigenvalue of the covariance matrix of (x,x') is at least a constant, for all R >= 1, because d Q^{-1} d* is at least 1/C_2 times the projection onto the range of d(q), whose entry (12,12) is (|q^_1|^2 + |q^_2|^2)/|q^|^2.
 - *The expectation.* For two covariance matrices M, M' with M' >= c the coupling M^{1/2} X, M'^{1/2} X by one standard Gaussian vector X gives E|M^{1/2} X - M'^{1/2} X| <= C |M - M'| (Hilbert-Schmidt norms). So with xo in place of x the mean of Av is phi_1 + O(1/s) + O(n^{-1} tr(K' - K)), and the mean of Pr is phi_2 + O(R/s) + O(n^{-1} tr(K' - K)).
 - *Concentration.* As functions of xo, with the l^2 norm, Av and Pr have a Lipschitz constant <= 4 n^{-1/2}. So by the Gaussian concentration inequality each of them deviates from its mean by more than 1/s with a probability of at most 2 exp(-c_2 n/(32 s^2)) <= e^{-s}.
 So for a suitable C_7 and m_g <= L^3 we have gam_g(AA_g) <= 2 e^{-s}, and the claim follows from (B.30).

*Step 3 (the true law on X).* The field u of the cube data is U_0. So (5.9) gives P_X(AA) <= 2 e^{-L^2} + e^{-L^2} = 3 e^{-L^2}.

*Step 4 (every volume).* Cut Lam into the 16 v/s^4 cubes of side s/2 with walls in the hyperplanes y_i in (s/2) Z. These contain sites of all lattices T_m, and the number of cubes is even in every direction. Given U_N, the event AA has a probability w(U_N) that depends only on the links of U_N in q, since (U_0)_p depends on U_N and on the tags and noises only at a distance <= c_0 from p. For another cube q' let w^{(q')} be the image of w under the reflections that carry q to q'. Wilson's law is reflection positive, so by the chessboard estimate

  P_Lam(AA) = E_Lam[w] <= ( E_Lam[ prod_{q'} w^{(q')} ] )^{s^4/(16 v)}.

 If only the side ks of Lam in one direction varies, Z(Lam) E_Lam[prod w^{(q')}] is a trace Tr PP^k with one operator PP >= 0 (two layers of cubes, one the mirror image of the other), and this is at most (Tr PP)^k. Use this for the four directions one after the other. On X the product is at most w, so

  Z(Lam) E_Lam[ prod_{q'} w^{(q')} ] <= ( Z(X) P_X(AA) )^{v/s^4}.

 By Remark 4 of B.11, log( Z(X)^{v/s^4}/Z(Lam) ) <= C L v/s^4. Together

  P_Lam(AA) <= e^{CL} P_X(AA)^{1/16} <= e^{-c L^2} <= 1/s.     (B.31)

*Step 5 (end).* P_Lam is invariant under the translations by 2 e_i, i = 1, ..., 4: they are products of two reflections, as in the proof of Corollary 8.2 (b). So E_Lam F_y = E_Lam Av and E_Lam[F_y F_{y + R e_3}] = E_Lam Pr for all y = y_0 modulo 2; for the second factor note that R is even. All these functions lie in [0,1]. By (B.31) E_Lam F_y is within (C_7 + 1)/s of phi_1, and E_Lam[F_y F_{y+R e_3}] is within (C_7 R + 1)/s of phi_2 = ga(R) + phi_1^2. []

*Proof of (b).* Let the direction be 3. Give Lam the cross-section in question and the side ks in direction 3. Let h be an integer between c_0 and 2 ka_0 + 2 as in the proof of Corollary 8.2 (d), and let F^ be the conditional mean, given U_N, of F_y with y_3 = h; it is a function of links of U_N in y_3 > 0. By the reflection symmetry in (R1), as in (B.7), the covariance of the values of F at the heights -h and h + t is the one of th(F^) and ta_t F^. For k -> infinity it tends to <psi, T^{t d_N} psi>, T the transfer operator divided by la_1 and psi a vector orthogonal to the simple top eigenvector, with |psi| <= 1. Let t > 0 be even and R = 2h + t. Then by (a)

  (la_2/la_1)^{t d_N} >= ga(R) - C R/s.

 Take the largest even t with R <= s^{1/10}. For large B we have R >= R_0 and C R/s <= C s^{-9/10}, while ga(R) >= c s^{-8/10}. So d_N log(la_1/la_2) <= t^{-1} (8 log R + C) <= s^{-1/11}. []
 (The vector psi is gauge invariant and even under all flips, as F^ is local. So the bound holds for the gap in the flip-even sector, too.)

*Proof of (c).* (a) holds with the same constants for all Lam and N, so it passes to the limit. For v = [F_y] - om(F_y) Om, y_3 = h, and t as in (b), <v, e^{-tH} v> >= (c/2) R^{-8} > 0 and |v| <= 1. So the spectral measure of H in the vector v, which is orthogonal to Om, is not 0 and has mass in [0, t^{-1} log((2/c) R^8)]. In Corollary 9.2 H has a positive lower bound on the orthogonal complement of Om. []

*Proof of (d).* b_N = B + g log d_N, and |beta^(N) - b_N| <= eps log d_N for N >= m(eps). So beta^(N)/log d_N -> g. Insert this in (b). []
 (With the bound beta^(N) <= 2 b_N of Section B.1 alone one gets half of the exponent.)

**Corollary 12.1 (what the bound for Phi would give; PROVED as an implication, from Theorem R, Z.minLength = 0, (CONV) and the doubling step of the brief).** Suppose that Phi_inf(k) < 1/100 for one k (Corollary 9.2; by Corollary 9.3 one sufficiently large cutoff is enough for this). Then there is c_k > 0 such that for all large N the gap of the lattice theory in infinite volume lies between c_k/d_N and s^{-1/11}/d_N in lattice units. So its correlation length is exp((1/g + o(1)) beta^(N)). The blocked fields have one continuum limit on R^4, with one vacuum, and it has a gap m with c_k <= m <= s^{-1/11}.

*Proof.* The lower bounds and the uniqueness are Corollary 9.2. The upper bounds are Theorem 12 (b), (c), and (d) gives the exponent. []

*Remarks.*
1. *What this is, and what it is not.* Theorem 12 is an upper bound for the gap. It holds whether there is a gap or not, and massless theories satisfy it trivially. The hard half, a bound from below, is the crux, and nothing is said about it here. What Theorem 12 changes is the last step after the crux: until round 18 Corollary 9.2 had the remark that the limit theory might be trivial, that is, that the gap might be infinite in physical units. This is now excluded.
2. *Credit.* The README of the release says of its own continuum limits on R^4 that at short distances the correlation functions approach those of the free theory; so those limits are not trivial. New here is a statement for every cutoff and every volume, with a rate in lattice units, and a short proof from one small cube. I know of no earlier proof that the correlation length of a four-dimensional nonabelian lattice gauge theory grows at least like the power of the inverse spacing that asymptotic freedom predicts, but I did not search the literature for it systematically.
3. *Several vacua.* The chessboard estimate bounds the probability that AA (with its reflected and translated copies) happens in j given cubes by e^{-c L^2 j}. So in the infinite-volume limits the density of the cubes where it happens is at most e^{-c' L^2}, almost surely. Hence, if a limit on R^4 had several vacua, F_y would have the same mean in all of them up to C/s, and the same for F_y F_{y + R e_3} up to C R/s: they could not be told apart at distances up to s^{1/10}. (Not used.)
4. *Local fields (ARGUED).* The bound (B.21) holds for the boxes of this section with an easier proof, by Step 4 with the fields O_i in place of w. So under the hypothesis of Corollary 12.1 the proof of Theorem 10 should give limits of the renormalised local fields on R^4 along subsequences, with truncated functions that decay at the rate c_k.
5. *Check* (script `work/scripts/check_thm12_covariance.py`): for one colour on the tori with s = 2 and s = 3, with trivial and with general holonomies, W = 1 and W diagonal: the rank of K' - K is 0 or 3 (at most 4 is claimed), its trace is below 4/c_2, and K' is given by the momentum formula to 12 digits.
"""
s = sub(s, "(Not shown: that this theory is not trivial, the analogue of (d) of Corollary 8.2. The number 1/100 comes from the doubling step",
           "(This theory is not trivial, and its gap is at most s^{-1/11}: Theorem 12 in B.15. The number 1/100 comes from the doubling step")
s = sub(s, "about the running of the coupling beyond b_m/2 <= beta_m <= 2 b_m, and its other periods.",
           "about the running of the coupling beyond b_m/2 <= beta_m <= 2 b_m (used only in Theorem 12 (d)), and its other periods.")
wr("appB.md", s)

s = rd("sec0.md")
s = sub(s, "| Proposition 7.4, Corollaries 7.6, 8.4 |",
"| Theorem 12, Corollary 12.1 | The isotropic theory, four large directions: for every cutoff and in every volume the gap is at MOST a small constant in units of the physical scale (s^{-1/11}, s a power of log B), so the correlation length of the lattice theory at the coupling beta^(N) is at least exp((3 pi^2/11 - o(1)) beta^(N)), with the exponent of asymptotic freedom. This is the easy half of the expected law, a bound from above; it holds for massless theories too. Its use: the continuum limit on R^4 in Corollary 9.2 is not trivial. So if your bound for Phi holds, then the blocked fields have one continuum limit on R^4, with one vacuum and a gap that is positive and finite | PROVED FROM CITED THEOREM R and the remark on the least period (Section B.15); Corollary 12.1 PROVED as an implication, with (CONV) (READ OFF) and your doubling step |\n"
"| Proposition 7.4, Corollaries 7.6, 8.4 |")
s = sub(s, "How to get the bound is as open as before.",
"How to get the bound is as open as before. What comes after the bound is now complete for the blocked fields: the limit on R^4 is unique, has one vacuum and is not trivial (Corollary 12.1).")
s = sub(s, "and B.11 to B.14 for the continuum limit.", "B.11 to B.14 for the continuum limit, and B.15 for the isotropic theory in large volumes.")
s = sub(s, "Theorem 9 is about convergence, not about a gap, and its statement does not refer to the group (the proof given here is for SU(2): it uses the lower bound for twisted boxes, Step 2 (b) of Section 5.3).",
"Theorem 9 is about convergence, not about a gap, and its statement does not refer to the group (the proof given here is for SU(2): it uses the lower bound for twisted boxes, Step 2 (b) of Section 5.3). Theorem 12 is an upper bound for a gap, which a massless theory satisfies trivially.")
wr("sec0.md", s)

s = rd("sec9.md")
s = sub(s, "No estimate here bounds Phi for the isotropic theory at a fixed physical size.",
"No estimate here bounds Phi for the isotropic theory at a fixed physical size. What is proved about the isotropic theory in large volumes is convergence (Theorem 9) and the easy half of the expected law, an upper bound for the gap (Theorem 12); neither says anything against a massless theory.")
s = sub(s, "This is the weakest form of the crux that I know, and I have no idea how to prove it.",
"(The bound from below, with the exponent 3 pi^2/11 of asymptotic freedom, is Theorem 12.) This is the weakest form of the crux that I know, and I have no idea how to prove it.")
wr("sec9.md", s)
print("ok")
