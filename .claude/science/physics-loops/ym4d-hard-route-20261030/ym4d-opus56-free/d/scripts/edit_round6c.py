import sys, io
base = sys.argv[1]
def sub(path, pairs):
    s = io.open(path, encoding='utf-8').read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            print("NOT UNIQUE (%d): %r" % (n, old[:90])); sys.exit(1)
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8').write(s)
    print("ok", path, len(pairs))

sub(base + "/appA.md", [
("So E[q^1_x q^1_y] = E[rho_x rho_y E(s^1_x s^1_y | v)] lies in [0, A_0 e^{-m_0 d}]. This is (A.0). []\n",
 "So E[q^1_x q^1_y] = E[rho_x rho_y E(s^1_x s^1_y | v)] lies in [0, A_0 e^{-m_0 d}]. This is (A.0). []\n\n*A second proof, for every torus.* (A.0), with other constants, is also a special case of Theorem 6' (G = SU(2) = S^3, phi(g) = the coordinate q^1 of g, R = dist(x,y)). This way uses only A.1 to A.3 and Section 6.1, which does not depend on A.4 to A.6. It needs no condition on the sides of the torus, and for couplings of both signs with |b_e| <= B it gives |E[q^1_x q^1_y]| <= A_0 e^{-m_0 dist(x,y)}.\nFor b_e >= 0 the lower bound in (A.0) comes from the splitting into two rotators in A.5 and (G). (Pointed out by referee H.)\n"),
])
sub(base + "/sec7.md", [
("He did not check the rate by simulation.",
 "He did not check the rate by simulation.\n\n**Round 5, on the rewritten Section 6 with 6.3, and A.0 to A.3.**\n\n*Referee H* (files in `work/refH/`). Verdict: no false step; A.1 to A.3, Theorem 6, Theorem 6' and Corollary 6'' hold after two small repairs; the credit for the O(N) models was wrong. Found and repaired (I compared each point with the sources):\n1. Credit. For couplings >= 0 the decay of the O(N) models with arbitrary pins is already inside OpenAI's paper on the continuum limit of the O(3) model (Lemma 2.2 and Section 2.4), which I had not cited; for couplings of both signs and N >= 4 it is inside the O(4) paper. The boundary conditions of the published theorems were also described wrongly. Section 6.3 now claims only what is left.\n2. Theorem 6' was stated for any Ad-invariant norm. The shortest logarithm is then not unique almost everywhere: he has a counterexample, G = SO(3) x SU(2) with a maximum norm. It has to be an inner product.\n3. (b) was stated for E[f h], but (6.2) uses a bound for every value of the pins. The proof of (b) gives that bound; now it is the statement.\n4. \"Every spin correlation decays\" in Remark 2 of Section 6.2 was too much; only the charged ones do.\n5. Measurability in Corollary 6''; Proposition D.1 of arXiv:2610.41256 in A.0; the paper of van Enter and Shlosman on RP^{N-1} models.\n6. He observed that Theorem 6' gives (A.0) on every torus and for both signs (now a second proof in A.4), and that the constants for O(N) do not depend on N.\nHis computations, with his own programs: (A.2) for S^2 spins with bonds of both signs that are not bilinear, to 2e-13, and for SU(2) spins to 2e-8; Z'' = -R_t(h,h) Z to 1e-8; the test family for N <= 32, also on random subgraphs (||T||^2/(1 + log N) stays constant); (6.3) for SU(2) and SO(3) to 6e-11 and 3e-8, and a control with a logarithm that is not equivariant, where the average of F_b does not vanish;\nthe second iterate to 4e-8; the geometry of Step 4 for up to 100 steps with adversarial choices (smallest distance between balls 12.25). His simulations of the influence of a pinned boundary show fast decay for O(3) at beta = 1.3 (0.50 at R = 4, 0.013 at R = 24) and RP^2 at K = 2.4 (0.63 at R = 3, 0.20 at R = 15), and slow decay for the XY model at beta = 1.3 (0.78 at R = 4, 0.66 at R = 24), as it must be.\nHe tried to break the statements with first-order transitions, frustrated and random couplings, vortices forced by the pins, theta terms, spin models with an abelian symmetry, and three dimensions, without success. He notes that with these cutoffs (a) beats the trivial bound only for log N of order 10^5, so that the result is purely qualitative."),
])
sub(base + "/sec9.md", [
("The rate in Theorem 6 (c) is explicit but far from the expected one (exp(-C beta^2) instead of exp(-c beta)).",
 "The rate in Theorem 6 (c) is explicit but far from the expected one (exp(-C beta^2) instead of exp(-c beta)), and with an enormous C: the annulus bound (a) says something only on scales N with log N of order 10^5 or more."),
("Of arXiv:2610.16824 and arXiv:2611.04908 I read the introductions and the statements, not the proofs.",
 "Of arXiv:2610.16824, arXiv:2611.04908 and arXiv:2611.01532 I read the introductions and the statements, not the proofs; of OpenAI's paper on the O(3) continuum limit only the introduction and Section 2."),
])
