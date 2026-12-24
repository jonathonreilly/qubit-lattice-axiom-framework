# Referee 6 (fresh subagent, rewritten Appendix B). Report, saved from its final message.

**(A) Verdict.** No fatal error and no gap: every step of Appendix B follows, including the rewritten Prop. B.4, Section B.5 and Section B.6. Only MINOR points remain.

## (B) Points (all MINOR)
1. B.4 (5), "bK^2 <= s". Taken literally this gives b|A|^2/2 <= L_0^2 N, L_0 the Lipschitz constant of c'/K, about 750 to 1500, so C in e^{-CN} is about 10^6. Legal, since absolute. Repair: require C b K^2 <= s; costs nothing.
2. B.4 (2), "M <= e^{eps'}+C delta' M". Here C = 2(24 pi)^2 = 1.1*10^4, so one needs C delta' <= 1/2. Implied by the assumption with c small. Say so.
3. B.5 (i), "if psi has charge M, so has O_n". An L^2 function has a charge only almost everywhere, while the averaging over kappa is done for fixed omega. Repair: use the version (4 pi)^{-1} int e^{-iM kappa/2} psi(e^{kappa J_3} omega) d kappa.
4. Measurability. Theorem B (ii) should say "bounded Borel functions". "Good" is a condition on uncountably many c; measurable because P is compact and (c,omega) -> Z(c omega) is continuous.
5. "There is a power of two s". Nothing uses this. (i) and (ii) hold for every integer s >= exp(C b^2).
6. "(a) holds in all four directions" (frozen model). For directions 2 and 3 one also needs n_0, n_1 >= 2.
7. Notation. R denotes the form of A.3, the unitary action, R(h) and the loop length; t is also the lattice coordinate in Phi_alpha(X+t e_mu); "A.5" is both a section and a proposition.

## (C) What was checked
Re-derived: Lemmas A.3, A.4 for general w; A.5 (iii), (v), (vi); Lemma B.1; cells and Lemma B.2; B.3 (i)-(iv), (B.1); (B.2) and the class P; B.4 (1)-(6) (100 008 elementary events; both uses of (B.1) in step (2); signs in (4); in (5) the bi-invariant metric, every edge of Gamma in two cells, c' independent of sigma, expectation of the ratio exactly 1; constants in (6)); B.5 Phi_alpha, (B.3), expansion, law P, (B.4) (sum (2/3)4^{-j}), (ii), (i); B.6 (W1)-(W3), (a), (b); B.1 "What it covers"; U(1) remark and example weights in B.7. Only read: A.1, A.2, most of 2.1. Not checked: claims about the literature, Sections 8 and 18.

## (D) Attempts at counterexamples (none succeeded)
U(1)/XY: first failing step is Prop. B.3 through Lemma A.4, (B.2) is the second; all other steps survive for one axis. Three-dimensional O(3): the same construction gives only R <= C b^2 s, so the proof does not prove too much. Critical SU(2) chains (theta = pi): excluded by w > 0. Finite non-abelian groups: (W3), B.3 have no meaning. S^2 x S^1 with a decoupled XY part: the power law is in an SU(2)-invariant observable. Weights with a first order transition: only invariant observables are affected. Uniformity in S and nu: rigidly locked layers give an O(3) model with coupling b; no model found that violates (i) or (ii).

## (E) Numerical tests (scratch/)
t1 fourth-order identity of Lemma A.4 for a Heisenberg weight, an RP^2 weight and a weight with an internal label (errors 4e-10, 2e-12, 6e-9). t2 (B.2), (B.3), reflections of P (errors <= 1e-14; largest lift difference 10.8 pi). t3 chessboard estimate by exact enumeration on 4x4 (largest ratio 0.81). t4 Lemma B.1 with Q8 spins (max 0.989; a control without (W2) gives 1.18). t5 density ratio of step (5) (7e-16). t6 disconnected terms in B.5 vanish to 2e-16. t7, t12 Whitney family. t8 Monte Carlo of R(h,h)/|h|^2: XY beta=2 stays at 0.6 from s=8 to 128; O(3) beta=2 falls 0.49 to 0.33; O(3) beta=1.4 falls 0.26 to 0.06 at s=64. t9 bounds 2d*2^{-k} attained, so b = d beta_M is right. t10 2D versus 3D sums. t11 |E OO'| <= P(connected) in all 8 cases for Z_8 clock spins.
