# T13: first look at the outside two-cutoff theorem against the public November text (my own reading, 23 Dec)

Object: work/outside/canli-two/TWO_CUTOFFS.md, Theorem A. Text: work/outside/nov15-text/cym.txt (pages 1-760 of the public PDF, SHA-256 verified).
Only spot checks; the full attack is work/attack2/h5/.

Read by me: PDF pages 160-161, 194-207.

1. Page 161, Lemma 13.1: the regular part contracts by C_J/L + eps_L(g), with C_J fixed before L (page 194: "finitely many lower bounds on L"). So L(j) >= C_J^(2/eta) and a delay give a contraction L^(-1+eta). OK for D < 1.
2. Page 195: the published schedule only asks "the final inherited contraction ... to be below 1/8", with L(j) growing. So the published schedule gives no power of the spacing by itself. The outside note says this too and adds a lower bound on L(j). Page 194 allows "a finite list of additional requirements at each smoothing index". OK.
3. Page 197: |beta_m - betabar - b s_m| / s_m -> 0 uniformly in N and in the period. Needed for Corollary B. OK.
4. Page 199: in (17.1) the noise terms are the same for every N > r; the remaining errors are even functions, so the metric converges with a rate a^2. Plausible, not recomputed.
5. Page 204: r3' is affine in r3 with norm C L^-2, r4' in r4 with C L^-4, r2' in r2 with C L^-2. As quoted.
6. Pages 205-206: the arrays r2, r3, r4 are shown to converge by "normal families" and density of momentum meshes. No rate is stated. This is the note's Read-off 2. Its referee says that any power rate is enough.
   The text's argument fixes a period first ("without requiring a uniform contour in the physical period"), so a rate that is uniform in the momentum has to be written out. I expect it (the Hessian gap and the analytic strip are uniform), but it is not there.
7. Page 201: the uniqueness argument for the full limit is the same two-ended scheme (coupling fixed at the coarse end, interaction at the fine end) without a rate. The outside theorem is the quantitative version of it.
8. Page 197 says that fixed-period convergence does not "establish universality or remove the later infinite-volume extraction". Theorem A does not claim either.

Consistency: the statement is a fact about short distances. It holds for free photons too. So it cannot give the gap, and it does not contradict any massless example.
Known obstruction in the record: rows 1586, 1596 stopped the same comparison (A1) for the Sussman-Alpoge account by a decision (no use before (A2) has a method), not by a refutation.

Added 14:40: the attacker h5 found that the missing rate (Read-off 2) is displayed in the text after all. I read PDF pages 483-488: section 59.2 gives (59.3), all flat primitives at a common level i differ between cutoffs N' >= N by at most C y_i^C M_{i,N}^(-c) in every fixed moment norm; Lemma 59.1 gives (59.4), the same for the formal vacuum coefficients; the last part of its proof (page 488) says that every step is continuous in the flat inputs with polynomial bounds. c > 0 is not specified. The note needs only some power rate for the kernels.

Added 15:20: power count behind Lemma 4 (the sharpened contraction L^-2), redone by hand.
- One block step replaces the fine field near an anchor o by A_0 v. Split it in midpoint coordinates at o into a constant, a linear, a quadratic part and a rest. Each power of the coordinate costs one more factor 1/L, so the parts have sizes L^-1, L^-2, L^-3, L^-4 (weights 1, 2, 3, 4).
- A gauge-invariant term has no part of total weight <= 4 after normalisation: the quadratic part vanishes on constants against anything and on linear against linear (coupling removed); the cubic const.const.lin and the quartic const^4 belong to the same F^2 term.
- Weight 5: lin.quad; const.const.quad, const.lin.lin; const^3.lin; const^5. Under inversion, (theta u)_mu(y) = -u_mu(-y), a part of weight w gets the sign (-1)^w. So every weight-5 term is odd and cancels between a label and its mirror image about the same anchor.
- Weight 6 is left: L^-6 per term, L^4 anchors in a coarse cell, so L^-2. This is the usual statement that a gauge theory on a hypercubic lattice has no operator of dimension 5.
- Not redone: that the merging of a label with its mirror image is compatible with every later step (the text's families are covariant under inversion; the support at most doubles before it shrinks by L).

Added 15:20: plan 2583. (14) gives a box of side D <= C e^(rho beta) with S_D <= e^-u, for every beta. (12) squares S under doubling, (11) enlarges the other sides. So for n >= D: D_beta(n) <= C (n/D)^3 exp(-c n/D) up to constants, which is the hypothesis of Corollary B with X(beta) = C e^(rho beta). It asks rho < (3/2)/kappa, that is kappa K log 2/log gamma < 3/2.
