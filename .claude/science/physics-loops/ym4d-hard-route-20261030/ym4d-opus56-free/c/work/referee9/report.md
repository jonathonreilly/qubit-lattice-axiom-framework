# Report of referee 9 (fresh subagent; scope: B.9 and the changed parts of B.8; text: referee9/text.md). Saved from its final message.

## (A) Verdict
I found no fatal error and no gap. Every step of B.9 follows, and so do the parts of B.8 in scope: (W1') and its use, the third-order statement, "The limit", and the U(1) sentences. The constant (N/6)4^{-m} is correct, also for m = 2. All points below are minor. The most useful is point 1: Consequence 1 is weaker than what its own proof gives.

## (B) Points
FATAL: none. GAP: none.
1. MINOR, Consequence 1 (line 336): the exponent is needlessly weak. With m = min(n_0,n_1)/s the bound becomes empty when n_0 -> infinity at fixed n_1, because N grows and m does not. The field a^{(g)} has theta_1 = 0, so only chains whose total translation has p_0 != 0 matter. If S has no such chain, q_0(X) is still well defined, and alpha_X -> alpha_X - q_0(X)theta_0 removes the twist. In a shortest chain with p_0 != 0 the first l cells project to different cells. If k^_j = k^_i + p' with p'_0 != 0, the piece between them is a shorter chain. If p'_0 = 0, cut that piece out and shift the rest by -p'. Hence l >= N_0, and Tr T^{n_0}(1-P_y) <= (N/6)4^{-n_0/s} Tr T^{n_0}. Taking n_0-th roots as n_0 -> infinity gives Theorem 5 (a) and Theorem B (i) directly, without the charge and density argument.
2. MINOR, step (3) (line 332): one unstated fact. "The u_k^theta, k in S, become the u_k" needs K^ to project onto a whole class of S, with different components above one class being translates of each other. Both follow by lifting chains to the covering. One sentence is enough.
3. MINOR, step (4) (line 333): two unstated details. The count N8^{l-1} is up to a common translation, with k^_1 in the fundamental domain. "Otherwise a shorter sequence would exist" covers two cases: k^_i = k^_j, or k^_j is a nonzero translate of k^_i.
4. MINOR, first claim (line 325): cite item 1 of B.8, not just "Lemma B.1". For fixed u the inequality is false, as B.8 itself says. The first claim also needs no condition on n_0, n_1, so Omega(a) <= Omega(1) holds on every torus.
5. MINOR, Consequence 1: the step from 1-Pi P_y <= Sum(1-P_y) to traces uses T^{n_0} >= 0. True by 1.1, but not said. The condition n_0, n_1 in 2sN should be repeated.
6. MINOR, Consequence 2 (line 339): flat fields are the minima of the magnetic energy only for beta_L > 0. "Large torus, at every coupling" means 4^m >> N with s = s(beta_M), so it is not uniform in beta_M.
7. MINOR, U(1) (line 341): the ratio is not itself a helicity modulus. The helicity modulus is, up to normalisation, the second derivative of -log(ratio) in the twist at 0.
8. MINOR, Corollary (lines 303-312): "The mixed third derivative is at most" should read "in modulus at most". "Between one of the two vertices and one of these corners" should read "each ... each". Say explicitly that e = e' is excluded in (B.5).
9. MINOR, notation. theta is a reflection in B.8, an angle in B.9 and a superscript in u_k^theta. m also clashes with m_k.
10. Cannot be checked: the sentence on the "box test of Theorem 1" (line 337) refers to a theorem that is not in the text.

## (C) What was re-derived and what was only read
Re-derived by hand: all of B.9; B.8 items 1-5 and (W1') for every type of factor (no fourth place where the symmetry in (W1) is used); the Corollary at orders two and three, "The limit"; the U(1) sentences including the reduction by Ginibre's inequality; B.2-B.6: Lemmas B.1, B.2, Proposition B.3 and (B.1), (B.2) and all six steps of Proposition B.4, (B.3), the expansion, 32^{-l} and (B.4), both parts of Theorem B; Appendix A: Lemmas A.3, A.4 including the 4+11 partitions and 6b^2+4b^{3/2}+b, the parts of A.5 used later.
Only read: A.1, most of A.2, sections 1.1 and 2.1 except where used; the literature claims.
Answers: arbitrary a: the longitudinal factors over y are at most 1, the rest is item 1 in both directions. Infima: m_k is the same with and without twist (bijection of T^4). Uniformity in M_2: s depends only on beta_M. Third order: E X_e(J_+)X_{e'}(J_-)X_{e''}(J_3) = -2it, so the factor 1/2 is right; plaquette terms vanish unless all three edges lie in one plaquette; D >= half the diameter of the triple.

## (D) Attempted counterexamples
A set S violating step (3): all S on small tori, none fails. U(1) with one frozen site: equality, charged sector empty. U(1) with two neighbouring frozen sites: only the input P(k in S) <= 1/32 fails. Fixed background u: the first claim fails there, but the text uses only the integrated law. Massless bulk in d = 5 (heuristic): no contradiction. First-order transitions or many internal states (heuristic): no contradiction. Fields with g_0g_1 = -g_1g_0 are not flat in SU(2), not covered and not claimed.

## (E) Numerical tests (programs testA to testJ in referee9/scratch)
A, I: terms of S with and without twist, exact integers, all S on 2x2 up to 4x4, 2x5, 2x6; random S on 4x4, 4x6, 2x6, 6x2: no non-winding S changes; l >= m always; first l cells always distinct.
B: d = 3 gauge theory with S_3 and Z_4 on 2x2xM_2, all 1393 gauge orbits of a for S_3: Z(a) <= Z(1), also with the plaquette factors over y divided out. Omega maximal exactly on the orbit of a = 1. Z_4: ratio 1 to 12 digits.
C: operator T in direction 0 built independently (S_3, Q_8, Z_4): commutes with the rotations; for S_3 the trace formula agrees with B to about 1e-11; for Q_8 the element -1 acts trivially with one frozen site.
D: S_3 spin model, full expansion against direct sum: agree to about 1e-11. Z(a)/Z(1) >= P(no winding). For theta_1 = 0 only direction-0 winding matters.
E: all flat fields on small tori, S_3 and Q_8: all reduce to commuting seam holonomies.
F: step (2) in SU(2), sample by sample, with reflections, random lifts and a background: exact to rounding. In (B.3) |w| <= 1 and lifts stay below 12 pi.
G: third derivatives, spins in the binary icosahedral group: t eps_{abc} with the factor 1/2; zero for coinciding edges; a beta_L term only when all three edges lie in one plaquette.
H, J: winding probability at p = 1/32, shortest direction-0 chains: below the bound with room to spare; point 1 confirmed.
What the tests cannot show: they do not touch Propositions B.3 and B.4, the size of s, or P(k in S) in the real model; for those the referee relies on its hand check. Unsure about: the uniform power-law lower bound for the XY model on finite tori (from the literature), and the reference to Theorem 1.
