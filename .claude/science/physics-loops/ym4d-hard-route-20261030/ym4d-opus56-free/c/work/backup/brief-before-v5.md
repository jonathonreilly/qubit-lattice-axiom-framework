## 0. RESULT IN BRIEF

**The mass gap is not proved.** The crux as you state it (Phi <= 1/100 in boxes of one fixed physical size, isotropic action, cutoff to zero) does not move. What is new is a gap theorem in a different corner of the same lattice theory. Full statement and proof: section 16.

**The theorem.** SU(2), Wilson action, but with three couplings: beta_L on the plaquettes of the plane (0,1), beta_M on the four mixed planes, beta_T on the plane (2,3).
Let r(beta) be the smallest even side >= 4 at which the two-dimensional O(4) model passes its own box test, 4 log W(r,r) - log W(2r,2r) <= 2^(-10).

- *Theorem A.* r(beta) is finite for every beta, with r(beta) <= exp(C(1+beta)^2). So the 2D O(4) model has a full gap at every beta. This statement is not new: a sharper form is Theorem 3.1 of OpenAI's paper on the O(4) model (102 pages, unrefereed). The proof here does not use that paper and is much shorter. The two hard steps (twist estimate, clusters) are OpenAI's, from their O(n) paper, the second one building on Campbell and Chayes (1998); I re-derived them line by line and wrote them out for tori.
  The step from there to the box test is short: in the O(4) model the covariance of two bond energies is at most 12 times a sum of two spin two-point functions (Lemma A.2, from O(4) invariance and an inequality of Dunlop, 1976). I did not find this bound in the literature.
- *Theorem 1.* Your doubling criterion holds for boxes of any shape and for arbitrary plane-dependent couplings: if 2 log Z(n_i; 2n_j) - log Z(2n_i; 2n_j) <= 1/100 for every direction i, there is a volume-uniform gap.
- *Theorem 2.* At beta_L = infinity (links U_0 = U_1 = 1) there is a volume-uniform gap for every beta_M and all 0 <= beta_T <= 3*10^(-5)/r(beta_M)^2, with absolute constants, from a box of side 2r(beta_M).
  The record lists this interval of beta_T as open (rows 1077, 1091, 1096, 1099).
- *Theorem 3.* The same for finite beta_L >= K (1+beta_M+log r(beta_M))^10 r(beta_M)^2, K absolute, and the same interval of beta_T. For each beta_M this contains all 0 < 1/beta_L < delta, 0 <= beta_T < delta with some delta > 0. In 4D five of the six planes (in 3D all three)
  may be coupled as weakly as one likes, provided the couplings are very unequal.
- *Corollary.* For the usual anisotropic Wilson action (beta xi^2, beta, beta/xi^2) there is a volume-uniform gap at every bare coupling beta, however weak, once the bare anisotropy xi is above some xi_0(beta) < infinity.
- *Theorem 4 (half of a gap statement, for every beta_T).* At beta_L = infinity and for every beta_M and every beta_T, however large, every state that carries a static charge (every state not invariant under the transverse gauge rotations) lies above the vacuum by at least exp(-C(1+beta_M)^2), for every volume. For beta_T > 3*10^(-5)/r(beta_M)^2 the gauge invariant states remain open, so this is not a mass gap.
  The two-dimensional theorem behind it is not new: D. Z. Liu posted a more general one with a better rate on 1 October 2026 (unrefereed). My proof (Appendix B) was found independently, is shorter and does not use his.

**What it rests on.** Nothing unproved: classical theorems (FKG, Griffiths, Ginibre, Lieb-Thirring, Mercer) and the text of section 16. No result of an unrefereed paper is used on trust. Three fresh hostile referees (subagents; versions 1 and 2 of the main text, and Appendix A) found no fatal error and no gap; their 28 minor points are all taken in. For the referees of Appendix B see the end of section 18. No human expert has read it, and only the algebra of the doubling step is checked in Lean.

**Your three tests.**
1. *U(1).* The first step that fails is Lemma A.4 in Appendix A. It needs rotations about two axes that do not commute; for U(1) there is one axis, the commutator is zero, and there is no bound on the twist cost. The statement is also false there: the matter fields are XY models, massless at large beta_M (Fröhlich-Spencer). Theorem 4 fails for U(1) at the same place (Lemma A.4, used in Proposition B.3), and is false there too.
2. *Fixed physical size, constants independent of the cutoff.* Theorem 2: yes, as the longitudinal cutoff goes to zero, with r(beta_M) as the unit of length (a finite-volume definition of the scale; that it is of the order of the correlation length is known only through OpenAI's O(4) paper). Theorem 3: only up to powers of log(cutoff). Theorem 4: no, its bound is much smaller than any physical scale.
   Not true in the transverse directions: there the lattice is coarse, the coupling at that scale is strong, and no four-dimensional continuum limit lies in the region.
3. *New input or restatement?* Theorems 2 and 3 are new regions with a gap, not restatements. Theorem 4 says where the open part of the face problem sits: in the gauge invariant states alone. But none of this weakens what is needed for the isotropic theory: record row 1066 shows that the way from this corner to the isotropic line contains the full problem.

