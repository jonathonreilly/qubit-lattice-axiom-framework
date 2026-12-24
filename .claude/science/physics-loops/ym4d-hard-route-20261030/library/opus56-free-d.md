> Row 2570, run d. Author: Claude Opus 5.6 at max effort (three rounds, 2026-12-22 to 12-24 UTC). Theorems 1, 3 and 4 with Corollary 4.1 and Appendix A are CHECKED by another provider (row 2606, library/carbon-check-unequal.md); the rest is NOT CHECKED: its referees are subagents of the same model. It does not prove the gap and does not move the crux. Files named work/... are in ym4d-opus56-free/d/ (own scripts and referee reports only; downloaded papers, copied release sources and old drafts are left out).

# Attack on the Yang-Mills mass gap

Status labels: PROVED (complete argument in this file, using only textbook facts that are named), CITED (external or from ./record, not rechecked by me), READ OFF (taken from the general lemmas or from the proofs of a cited source, for a case that its final theorem does not state; weaker than CITED), PROVED FROM CITED THEOREM R (complete argument here, given that theorem and the remark on its source in Appendix B; further inputs are named), ARGUED (reasons given, not a proof),
GUESS, OPEN, FAILED (tried, with the reason). "Record" and "row" refer to ./record.

## 0. Where things stand

**The mass gap is not proved here. The crux as you state it (Phi <= 1/100 at one physical size, isotropic coupling, beta -> infinity) is not moved.**
What I have is a more flexible form of your doubling criterion, and proofs of gaps in regimes that your record left open. None of them reaches the isotropic continuum limit in four large directions.

*The line of attack.* Keep the doubling step, but free it from cubes, from the periodic boundary condition and from the isotropic coupling. Then a good box (a "seed") may be looked for anywhere in the space of shapes, twists and anisotropic couplings. Two kinds of seeds can be proved: a thin torus with a centre twist (Theorem 2 at very large beta; Theorems 7 and 8, given the public construction, at one fixed small physical size for all cutoffs),
and a stack of two-dimensional sheets, the limit in which one plaquette coupling is infinite (Theorems 3 and 4). In both, non-commuting group elements make the seed exist (an anticommuting pair of holonomies for the torus, the relation [a,b] = c for the sheets); for U(1) there is nothing of the kind. The step that is missing is the way from a seed to the isotropic theory in four large directions, at a fixed physical size. I found no way to do it; Section 8 says what I tried.

| Item | Statement in one line | Status |
|---|---|---|
| Theorem 1 | The doubling criterion for boxes of any shape (D = 2, 3 or 4 doubled directions): one good box gives a gap on all larger boxes of comparable shape and a unique infinite-volume limit | PROVED, elementary |
| Theorem 2 | SU(2) on (Z/n)^2 x (Z/M_3) x (Z/M_4) with the centre twist in the thin plane: for beta >= C(eta) n^44 the flip-even gap is at least (1 - eta) times the exact tree-level mass, for ALL base sizes, and all tori with untwisted base have the same infinite-base limit, with that decay | PROVED, elementary. This is (A1-all) and (B-all) of row 862, recorded OPEN there. For fixed n, Misumi, arXiv:2612.00849, has a statement of the same type in infinite base volume; uniformity in n and all finite bases are new |
| Theorem 3 | The face (12-coupling infinite): for every bound B there is lambda_0 > 0 such that for all mixed couplings beta <= B and 0 <= beta_34 <= lambda_0 there is a gap in all four directions; in the two longitudinal directions it is uniform in the transverse size | PROVED. This is (17) of row 1077 on a positive interval, recorded OPEN after rows 1077-1100 |
| Theorem 4 | One good box on the face gives, for all large FINITE beta_12, a gap in the infinite-volume limit, bounded below uniformly in beta_12. Corollary: SU(2) Wilson lattice gauge theory in d = 3 and d = 4 has a gap in all directions for mixed coupling anywhere in [0,B], beta_12 >= B_0(B), and, in d = 4, 0 <= beta_34 <= lambda_0(B) | PROVED. This goes in the direction of (BR-L') of row 1053, recorded there as having no mechanism, but it is not (BR-L'): that statement starts from a gap on the face, Theorem 4 from a good box, and the range beta <= beta_12 < B_0 stays open |
| Theorem 6 | The face at EVERY beta_34 and every transverse size: correlations that carry colour charge decay exponentially, at a rate that depends only on the mixed coupling | PROVED, self-contained. These are (FACE-TW) and (FACE-CH) of row 1053, recorded OPEN there. For SU(2) the decay can also be read off an estimate in OpenAI's unrefereed O(4) paper, so there only the short proof is new. Theorem 6' gives the same for every compact connected semisimple gauge group and, as a by-product, for all two-dimensional nearest-neighbour spin models with such a symmetry whose weights are smooth, with bounded logarithmic derivatives up to order 4, and for all boundary conditions (for the O(N) models mostly known; see the credits in Section 6.3). Says nothing about neutral observables, where the gap sits |
| Theorem A | Exponential decay for the two-dimensional O(4) model and the resulting box bound (H') | PROVED in Appendix A. The method is that of a posted OpenAI paper, rewritten and slightly generalised |
| Proposition 5 | In the continuum limit on R^2 x T^2_s with twist, a cutoff-uniform gap follows from one inequality between partition functions on two finite tori (each with and without a twist of the base), if it holds for all large cutoffs | PROVED as an implication; its input (UV-tw) is what Theorem 7 delivers |
| Theorem 7, Corollary 7.1 | At one fixed (small) physical size: a gap on R^2 x T^2_{2s} with twist, with constants that do not depend on the cutoff, for all base sides >= 8s. The input ("cube data") is an exact local identity between the lattice theory and an explicit weakly coupled model at the thin scale, plus one estimate; the estimate concerns one periodic cube only, without twist and without a long direction | PROVED as an implication. The statement and several tools are due to a draft in your record (row 2453, Theorem 1130), which had no check on file. The hypotheses are put in a form of their own here, and the proof is new and much shorter (one cube instead of two, no mixed differences). See Section 5.4 |
| Theorem 8, Corollary 8.1 | The public construction delivers the cube data: for SU(2) and lattice theories to which the internal theorem of OpenAI's November release applies (for calendars with the periods of Lemma B.0, not those of its final theorem), for all large B, for every s that is a power of two between two fixed powers of log B, and for EVERY number of refinement steps, with the same constants. So along these trajectories the gap of Corollary 7.1 holds for ALL cutoffs | PROVED in Appendix B from two inputs: the internal theorem of the release (Theorem R there, CITED: it is in Lean, which I did not run; my transcription contains the conditions on a calendar, (P1) to (P6)) and one remark on its source (the least period of a calendar, READ OFF). The scheme and several steps are due to the same draft; what is new is a complete proof in one place, shorter, for SU(2) |
| Corollaries 8.2, 8.3 | A continuum limit with a mass gap for SU(2) on R^2 x T^2_{2s} with twist, for a thin torus that is small in physical units: the lattice theories converge (along subsequences of cutoffs, and by Theorem 9 for the whole sequence) to a theory with a Hilbert space, a Hamiltonian H >= 0, a unique vacuum, no spectrum in (0, log(50/13)/(8s)), and some spectrum above. The gap is known up to a factor that tends to 1 when the coupling at the thin scale goes to 0 (B -> infinity): it is (1 + o(1)) pi/(2s) | PROVED FROM CITED THEOREM R in Appendix B, Section B.11: the same two inputs and one more clause of Theorem R, on the blocking kernels; for the whole sequence of cutoffs also (CONV), see Theorem 9. This is node T4 of Route T for small s, for the blocked fields and for each pair (B,s) separately: every s has its own sequence of couplings, while T4 has one sequence for all small s. For the renormalised local fields see Theorem 10 |
| Theorem 9, Corollaries 9.1 to 9.3 | From one cube to larger boxes, on the trajectories of the release: if the blocked fields converge on the small periodic cube of side s as the cutoff is removed, they converge at the same bare couplings on the untwisted tori with sides in s Z, on the thin tori of side 2s with the twist (1,0), and in their infinite base. So for a fixed calendar, B and s the limits of Corollaries 8.2 to 8.4 exist without passing to a subsequence, and lim_N Phi exists at every physical size ks. For the crux this gives only: if Phi <= 1/100 - eps along some sequence of cutoffs, then the gap holds for ALL large cutoffs; and a bound Phi(k s d_N) <= 1/200 at ONE cutoff N >= N_0 would do, for a size k <= k*(N); but the proof gives neither N_0 nor k*(N) (Corollary 9.3) | PROVED FROM CITED THEOREM R, the remark on the least period and (CONV), the convergence on the small cube (Section B.12). The release states (CONV) for its own calendars; for the periods used here it is READ OFF. The number 1/100 uses your doubling step Phi(2D) <= 70 Phi(D)^2, checked in Lean in the record; with Theorem 1 alone it is 1/1000. No bound for Phi is given |
| Theorem 10 | The renormalised local fields of the release, tr F^2 among them, on the same thin twisted torus: their correlation functions are bounded uniformly in the cutoff at separated points, converge along subsequences, and their truncated functions decay at the rate m_1 = log(50/13)/(8s), uniformly in the cutoff. This is node N4 (T4) of the record for small s, for each pair (B,s) separately, with the renormalised fields and the trajectories of the release in place of those named there | PROVED FROM CITED THEOREM R, the remark on the least period and (FB), the bounds of the release on periodic cubes (Section B.13). The release states (FB) for its own calendars; for the periods used here it is READ OFF. NOT shown: that the limits do not depend on the subsequence |
| Theorem 11 | The connected two-point function of tr F^2 on the thin twisted torus, for separations between s and Ks along a direction of the base: uniformly in the cutoff it is a constant times that of three free gluons whose momenta are shifted by the twist, up to a factor that tends to 1 for B -> infinity. (The constant is the normalisation of the field. It is explicit and depends only on B, not on the cutoff.) So the limit field is not a constant, and the lightest state that it creates has the energy (1 + o(1)) 2 pi/(2s) | PROVED FROM CITED THEOREM R, with the inputs of Theorem 10 and one more, (INS): the formula of the release for the conditional mean of a product of local fields, given the field at level zero (Section B.14). All of them are needed for calendars that start at stage 7, which the general lemmas of the release allow but its final theorem does not use: READ OFF |
| Theorem 12, Corollary 12.1 | The isotropic theory, four large directions: for every cutoff and in every volume the gap is at MOST a small constant in units of level zero (s^{-1/11}, s a power of log B), so the correlation length of the lattice theory at the coupling beta^(N) is at least exp((3 pi^2/11 - o(1)) beta^(N)), with the exponent of asymptotic freedom. This is the easy half of the expected law, a bound from above; it holds for massless theories too. Its use: a continuum limit on R^4 has states besides the vacuum. (That it is not Gaussian is not shown.) So if your bound for Phi holds on the trajectories of the release, at a size k s, then the blocked fields have one continuum limit on R^4, for the given calendar and kernels, with one vacuum and a gap that is positive and finite | PROVED FROM CITED THEOREM R and the remark on the least period (Section B.15), the exponent also from the clause (R3) on the running of the coupling; Corollary 12.1 PROVED as an implication, with (CONV) (READ OFF) and your doubling step |
| Proposition 7.4, Corollaries 7.6, 8.4 | The flip-even states without centre charge (one gluon is charged): a doubling step for the neutral sector alone, at every coupling where one box has Phi_+ <= 1/50, and with it the neutral gap (1 + o(1)) 2 pi/(2s), for all cutoffs and in the continuum limit. With Corollary 8.3 these are the two limits that Misumi (arXiv:2612.00849) conjectures for the continuum theory, L m_gap -> pi and L m_n -> 2 pi | Proposition 7.4 PROVED, elementary; Corollary 7.6 PROVED as an implication; Corollary 8.4 PROVED FROM CITED THEOREM R, with the same inputs and restrictions as Corollaries 8.2, 8.3 |

Your three tests, applied to these results:

1. *Weak compact U(1) must fail.* Theorem 2 fails for U(1) at Step 2: there is no anticommuting pair, so the vacuum is not isolated and the thin torus keeps massless modes. Theorem 3 (through (H')) and Theorem 6 fail for U(1) in Appendix A, Proposition A.2: the commutator [a,b] = c is 0 there,
   and the two-dimensional XY model is indeed massless at large beta. Theorem 4 is a criterion and holds for U(1) too; what fails there is its hypothesis at large beta, that is, Corollary 4.1. Proposition 7.4 is a criterion as well; for weakly coupled U(1) its hypothesis Phi_+ <= 1/50 fails. Theorem 9 is about convergence, not about a gap, and its statement does not refer to the group (the proof given here is for SU(2): it uses the lower bound for twisted boxes, Step 2 (b) of Section 5.3). Theorem 12 is an upper bound for a gap, which a massless theory satisfies trivially. Theorem 7 and everything that rests on it (Theorem 8 only delivers its hypotheses; Corollaries 7.1, 7.6 and 8.1 to 8.4, and Theorems 10 and 11) fail for U(1) at Step 2 (b) of Section 5.3, for the reason that stops Theorem 2: a twisted plane has no flat field, an untwisted one has a continuum of them, and the energies of the thin modes are not shifted away from 0.
2. *Fixed physical size, constants free of the cutoff.* Theorem 2 does NOT pass on the physical trajectory: it needs beta >= C n^44, where the running coupling at the thin scale tends to 0. Theorem 4 does not pass: B is fixed while beta_12 -> infinity, and the continuum limit is not taken in any direction. Theorem 3 passes in the two longitudinal directions only, and only through Corollary 3.2, which uses a long unrefereed paper; there beta_34 has to stay in an interval that shrinks with the cutoff, 0 <= beta_34 <= 1/(550 n_N^2) with n_N proportional to the inverse longitudinal spacing, and the transverse lattice stays. Corollary 8.1 passes in the two large directions, given the theorem of the release and the remark on its least period (READ OFF): one fixed physical size, all cutoffs, constants free of the cutoff. Corollaries 8.2 to 8.4 pass to the continuum limit there, and by Corollary 9.1, which needs (CONV) too, the limit exists without passing to a subsequence. The thin size is small in physical units, and the other two directions stay thin.
3. *New input, not a restatement.* Theorems 2, 3 and 4 are statements about infinite volume that were not known on file. (Theorem 6 was recorded as open, but its statement follows from a posted paper; see the credit in Section 6.) For Route T, Proposition 5 replaces "T1 + T2" by one inequality in finite volume, Theorem 7 replaces that inequality by an exact local identity and one estimate on one small periodic cube, an ultraviolet input without twist and without a long direction, and Theorem 8 proves this input from the public construction. For the isotropic crux the hypothesis is not weakened. What is new is on the side of the conclusion: on the trajectories of the release Phi has a limit at every physical size ks (given the release and (CONV), which is READ OFF for these calendars), so if the bound holds with a margin along some sequence of cutoffs, the gap holds for all large cutoffs (Corollary 9.2; for the bound 1/100 it uses your doubling step). At each size k s one sufficiently large cutoff is enough (Corollary 9.3), but nobody can say how large, because the convergence has no rate. How to get the bound is as open as before. What comes after the bound is settled for the blocked fields, for a fixed calendar and fixed kernels: the limit on R^4 is unique, has one vacuum and a finite gap (Corollary 12.1). Not settled are its rotation invariance, its independence of the calendar and the kernels, and the local fields.

*Where to start reading.* Theorem 1 (Section 1) and Theorem 2 (Section 2) are self-contained and elementary. The line that keeps one physical size fixed, with constants free of the cutoff, is: B.1 (what is taken from the release; a mistake in this transcription would be the most serious one in this file), Theorem 7 (Sections 5.2 and 5.3), Theorem 8 (B.2 to B.9), B.11 to B.14 for the continuum limit, and B.15 for the isotropic theory in large volumes. Theorems 3, 4 and 6 with Appendix A do not depend on that line, nor it on them.

Sections 1 to 6 contain the statements and proofs, Section 7 the referee log, Section 8 the failed and blocked lines, Section 9 what is weak. Appendix A proves the two-dimensional input of Theorems 3, 4 and 6, Appendix B the input of Theorem 7.

---

## 1. Theorem 1: the torus criterion for boxes of any shape

*Credit.* Doubling of purity is not my idea: OpenAI's spin-one chain paper and "Sharp mass bounds for the two-dimensional O(4) model" (Proposition 2.2), T. Grover, arXiv:2611.07400 (cubes in any dimension), your rows 697, 2080 and 2344, and the sources listed in `library/prior/outside-credit-2026-12-12.md`. What is used below and is not in the forms I have seen: boxes of any fixed shape,
the bound E(b) >= 0 with E small on every larger box of comparable shape, the unique limit, and doubling a subset of the directions, part (d).

### 1.1 Setting

Fix D >= 2. A *side vector* is b = (b_1, ..., b_D) with integers b_i >= 1; |b| = b_1 ... b_D. Let Z(b) > 0 be given for all side vectors, F = log Z.

**(T)** For every i and every choice of the other sides b^ = (b_j)_{j != i} there is a positive (self-adjoint, >= 0) trace-class operator T_i(b^), not zero, with
Z(b) = Tr T_i(b^)^{b_i} for all b_i >= 1.

D_i doubles side i, D_J doubles all sides in J, 2b doubles all sides. Put

  P_i(b) = 2F(b) - F(D_i b),   Phi(b) = 2^D F(b) - F(2b).

For a given direction i and cross-section b^ let lambda_1 >= lambda_2 >= ... be the eigenvalues of T_i(b^) with multiplicity, and s_i(b) = Z(b) lambda_1^{-b_i} - 1 = sum_{k>=2} (lambda_k/lambda_1)^{b_i} >= 0.

### 1.2 Three identities

**Lemma 1.1.** (i) P_i(b) >= 0 and s_i(b) <= e^{P_i(b)} - 1. (ii) s_i(D_i b) <= s_i(b)^2 and P_i(D_i b) <= 2 (e^{P_i(b)} - 1)^2.
(iii) For i != j: P_i(D_j b) = 2P_i(b) - 2P_j(b) + P_j(D_i b).

*Proof.* Let r_k = (lambda_k/lambda_1)^{b_i}, r_1 = 1. Then e^{-P_i(b)} = (sum r_k^2)/(sum r_k)^2. This is <= 1, and it is <= max r_k / sum r_k = 1/(1 + s_i(b)).
That is (i). s_i(D_i b) = sum_{k>=2} r_k^2 <= (sum_{k>=2} r_k)^2, and P_i(D_i b) = 2 log(1 + s_i(D_i b)) - log(1 + s_i(D_i^2 b)) <= 2 s_i(D_i b). That is (ii).
(iii): P_i(D_j b) - 2P_i(b) = 2F(D_j b) - F(D_i D_j b) - 4F(b) + 2F(D_i b) = P_j(D_i b) - 2P_j(b). []

**Lemma 1.2.** For every ordering pi of the directions, Phi(a) = sum_{k=1}^D 2^{D-k} P_{pi(k)}(D_{pi(1)} ... D_{pi(k-1)} a). All terms are >= 0. Hence for J not
containing i: P_i(D_J a) <= 2^{|J|+1-D} Phi(a). In particular P_i(D_J a) <= Phi(a), for J = all directions other than i.

*Proof.* The sum telescopes. For the second statement order J first and then i; the coefficient of that term is 2^{D-|J|-1}. []

### 1.3 The doubling step

Put Q_0 = x, Q_m = 2Q_{m-1} + 2(e^{Q_{m-1}} - 1)^2, and

  Psi_D(x) = sum_{k=1}^D 2^{D-k+1} (e^{Q_{k-1}} - 1)^2.

Psi_D(x)/x^2 is increasing in x and tends to 2^D (2^D - 1) as x -> 0. Numerically (script `work/scripts/check_tc_and_det.py`; a ten-line hand computation):
Psi_2(x) <= 13 x^2 for x <= 1/50, Psi_3(x) <= 57 x^2 for x <= 1/1000, Psi_4(x) <= 244 x^2 for x <= 1/1000.
Write K_2 = 13, K_3 = 57, K_4 = 244 and eps_2 = 1/50, eps_3 = eps_4 = 1/1000.

**Lemma 1.3.** Let x = Phi(a). For i, and J a set of m directions not containing i, let c(i,J) be the side vector with side i equal to a_i, sides j in J equal to 4a_j, all
other sides 2a_j. Then P_i(c(i,J)) <= Q_m. Consequently Phi(2a) <= Psi_D(Phi(a)).

*Proof.* m = 0 is Lemma 1.2. For m >= 1 choose j in J, J' = J \ {j}; then c(i,J) = D_j c(i,J'), so by Lemma 1.1 (iii), dropping -2P_j <= 0,
P_i(c(i,J)) <= 2P_i(c(i,J')) + P_j(D_i c(i,J')). The vector D_i c(i,J') has side i = 2a_i, side j = 2a_j, sides in J' = 4a, others 2a, so it is D_j c(j,J'). By Lemma 1.1 (ii)
P_j(D_j c(j,J')) <= 2(e^{P_j(c(j,J'))} - 1)^2 <= 2(e^{Q_{m-1}} - 1)^2. This gives Q_m. For the last statement use Lemma 1.2 for 2a in the order 1, ..., D:
D_1 ... D_{k-1}(2a) = D_k c(k, {1..k-1}), so P_k of it is <= 2(e^{Q_{k-1}} - 1)^2. []

No symmetry under exchange of axes is used. This is the reason why very elongated boxes are allowed later. (For cubes in D = 4 the threshold 1/1000 and the constant 244 are weaker than the 1/100 and 70 of the brief; what is new is the freedom of shape, the unique limit, and part (d).)

### 1.4 The theorem

**Theorem 1.** Let D be 2, 3 or 4, assume (T), and suppose Phi(a) <= eps_D for ONE side vector a. Put theta = K_D Phi(a); then theta <= 0.26. If Phi(a) = 0, let theta
below be any small positive number instead.

(a) Phi(2^k a) <= K_D^{-1} theta^{2^k} for all k >= 0.

(b) There is a real f such that E(b) := F(b) - f|b| satisfies E(b) >= 0 for ALL side vectors b, and
 E(b) <= (|t|/(2^D - 1)) K_D^{-1} theta^{2^k} whenever 2^k a_i <= b_i <= t_i 2^k a_i for all i (t a vector of positive integers, |t| = t_1...t_D). For t = (2,...,2) the first factor is <= 4/3.

(c) If 2^k a_i <= b_i <= 2^{k+1} a_i for all i, then s_i(b) <= theta^{2^k}. So on every cross-section b^ with 2^k a_j <= b_j <= 2^{k+1} a_j (j != i) the largest eigenvalue
 of T_i(b^) is simple and every other eigenvalue is <= lambda_1 theta^{1/a_i} (take b_i = 2^k a_i). The gap is at least a_i^{-1} log(1/theta), for all k.

(d) (D = 4, sending two directions to infinity first.) Let b be as in (c), I a pair of directions. On all tori obtained from b by doubling the two sides in I any number m of times,
 the gap in each direction i in I is at least (2^k/b_i) log(1/theta) >= (2a_i)^{-1} log(1/theta), uniformly in m and k.

*Proof.* (a) Induction with Lemma 1.3: K Phi(2^{k+1}a) <= (K Phi(2^k a))^2; the sequence stays below eps_D since theta < 1.

(b) From F(b)/|b| = Phi(b)/(2^D|b|) + F(2b)/|2b| the numbers F(2^k a)/|2^k a| decrease with summable steps; let f be the limit. Then
E(2^k a) = sum_{m>=k} 2^{-D(m-k+1)} Phi(2^m a) lies in [0, K^{-1} theta^{2^k}/(2^D - 1)]. Two general facts: E(D_j b) <= 2E(b), because P_j(b) = 2E(b) - E(D_j b) >= 0;
and E is convex in each side separately, because b_i -> log Tr T^{b_i} is convex and f|b| is linear in b_i.

*E >= 0.* First, for fixed t, E(t o 2^k a) -> 0 as k -> infinity (o = product side by side). Upper bound: Tr T^{t_i b_i} <= (Tr T^{b_i})^{t_i} gives E(t o b) <= |t| E(b). Lower
bound: for t_i >= 2, convexity in side i at the points b_i, 2b_i, t_i b_i gives E(t_i o_i b) >= (t_i - 1) E(D_i b) - (t_i - 2) E(b). Start from the vectors with all factors in {1, 2}: there
0 <= 2^{-(D-|J|)} E(2^{k+1} a) <= E(D_J 2^k a) <= 2^{|J|} E(2^k a) -> 0. Replace the factors by t_1, t_2, ... one at a time; each step keeps the limit 0. Now let b be arbitrary. Since a o 2^m b = b o 2^m a,
|a| E(2^m b) >= E(b o 2^m a) -> 0, so liminf E(2^m b) >= 0; and E(b) >= 2^{-Dm} E(2^m b). Hence E(b) >= 0.

*Upper bound.* On the product of intervals [2^k a_i, t_i 2^k a_i] the separately convex E is maximal at a vertex, where E <= |t| E(2^k a).

(c) P_i(b) = 2E(b) - E(D_i b) <= 2E(b) <= (8/3) K^{-1} theta^{2^k} <= 0.21 theta^{2^k}, and s_i <= e^{P_i} - 1 <= theta^{2^k}. The spectral statement is s_i(b) >= (lambda_2/lambda_1)^{b_i}.

(d) Fix the two sides outside I and use Lemma 1.3 with D = 2 in the directions I. Phi^I(b) = 4F(b) - F(D_I b) = 4E(b) - E(D_I b) <= 4E(b) <= (16/3) K_4^{-1} theta^{2^k} <= 0.0219 theta^{2^k}. This is
<= 1/50 and 13 Phi^I(b) <= theta^{2^k}. By (a) and (c) with D = 2, on the torus with sides 2^m b_i in I: s_i <= theta^{2^{k+m}}, that is lambda_2/lambda_1 <= theta^{2^{k+m}/(2^m b_i)}. []

### 1.5 From spectra to correlations

In every application T_i(b^) is an integral operator with a strictly positive continuous kernel (or such an operator restricted to an invariant subspace that contains its positive top vector Omega and is
invariant under the observables used). A bounded observable O supported in a slab of r consecutive steps in direction i gives an operator A_O whose kernel is dominated by ||O|| times the
kernel of T^r, so ||A_O|| <= ||O|| lambda_1^r, and <O>_b = Tr(A_O T^{b_i - r}) / Tr T^{b_i}.

**Lemma 1.4.** Let omega_{b^}(O) = <Omega, A_O Omega> lambda_1^{-r}.
(i) |<O>_b - omega_{b^}(O)| <= 2||O|| s_i(b'), b' = b with b_i replaced by b_i - r (b_i > r).
(ii) If O_1, O_2 are supported in slabs separated by d steps, |omega(O_1 O_2) - omega(O_1) omega(O_2)| <= ||O_1|| ||O_2|| (lambda_2/lambda_1)^d.
(iii) Under the hypothesis of Theorem 1, <O>_b has a limit as all b_i -> infinity with bounded ratios b_i/b_j, for every bounded local O. The limit does not depend on the sequence. In this limit
covariances decay in direction i at rate at least m_i := a_i^{-1} log(1/theta), and the reconstructed transfer operator in direction i has no spectrum in (e^{-m_i}, 1) on the space generated by local observables.

*Proof.* (i) Expand both traces in eigenvectors: the numerator is omega(O) + R with |R| <= ||O|| s_i(b'), the denominator 1 + s_i(b), and s_i(b) <= s_i(b'). (ii) Insert 1 = |Omega><Omega| + (1 - |Omega><Omega|)
between the slabs. (iii) Two side vectors that differ in side i only have the same omega_{b^}. Change one side at a time; by (i), Theorem 1 (b) with a fixed t, and s_i <= e^{2E} - 1, each change costs
at most C_t ||O|| theta^{2^{k-1}}. Compare every b in the sequence with a dyadic 2^k a, and 2^k a with 2^{k+1} a; the errors are summable. The decay is (ii) with Theorem 1 (c) in the limit. For the last
statement: for a local O with mean zero supported in {x_i >= 0}, the matrix elements <O, T^d O> are covariances of two slabs at distance >= d - const, so the spectral measure of O has support in [0, e^{-m_i}]; such vectors are dense
in the orthogonal complement of the vacuum. []

---

## 2. Theorem 2: the thin twisted torus, for every base size

### 2.1 Model and statement

n >= 1 is the thin size. For M_3, M_4 >= 1 let Lambda = (Z/n)^2 x (Z/M_3) x (Z/M_4), coordinates (x_1, x_2 | x_3, x_4): directions 1, 2 are *thin*, 3, 4 are the *base*. N = n^2 M_3 M_4 is the number of sites. Link variables U_mu(x) in SU(2), Haar probability measure. For k in {0, 1}

  S_k(U) = sum_p (1 - eta_p (1/2) tr U_p),   Z^k(M_3, M_4) = int exp(-beta S_k(U)) dU,

where eta_p = -1 for the (1,2)-plaquettes at (x_1, x_2) = (n-1, n-1) (all base points), for k = 1 also for the (3,4)-plaquettes at one base point (all thin points), and eta_p = 1 otherwise. So the thin plane always carries the centre twist, and k is the twist of the base plane.
Multiplying links by -1 moves the exceptional plaquettes, so only the twists matter for Z^k. If nothing else is said, the exceptional base point is (M_3 - 1, M_4 - 1).

*Transfer operator in direction 3.* On L^2 of the link variables (directions 1, 2, 4) of a slice x_3 = const put
T_3 = e^{-beta V/2} K P e^{-beta V/2}: V is the sum of 1 - eta_p (1/2) tr U_p over the plaquettes in the slice; K has the kernel prod_l exp(-beta(1 - <U_l, U'_l>)), <A,B> = (1/2) tr(A B*);
P is the average over gauge transformations of the slice (the links U_3 between two slices). Each factor of K is a positive-definite kernel, P is a projection that commutes with K and V. So T_3 >= 0. It is
trace class with a strictly positive continuous kernel, hence its top eigenvalue lambda_1 is simple with a positive eigenvector Omega, and Omega is gauge invariant.

*Flip.* C multiplies the links U_4(x_1, x_2, x_4 = M_4 - 1) of the slice by -1. C^2 = 1, C commutes with K, V, P, and C Omega = Omega because C maps positive functions to positive functions. Then
Z^0 = Tr T_3^{M_3} and Z^1 = Tr(T_3^{M_3} C): inserting C between two slices changes the sign of exactly the (3,4)-plaquettes at one base point.

*Flip-even sector:* the gauge-invariant functions with C psi = psi. A gauge-invariant observable whose base support misses one full column x_4 = c of 4-links commutes with C on gauge-invariant functions, because the
flip at column c differs from C by a gauge transformation. So local observables act in the flip-even sector. Put omega_n = 2 arcsinh(sin(pi/(2n))); n omega_n increases from 1.762 (n = 1) to pi.

**Theorem 2.** For every eta in (0,1) there is a constant C(eta) such that for all n >= 1, all beta >= C(eta) n^44 and ALL base sizes:
(a) for every M_4 >= 1, every eigenvalue of T_3 on the flip-even sector except lambda_1 is at most e^{-(1-eta) omega_n} lambda_1;
(b) the measures with k = 0 converge on gauge-invariant bounded local observables, as min(M_3, M_4) -> infinity, to one state on (Z/n)^2 x Z^2, and in it |<O_1 O_2> - <O_1><O_2>| <= ||O_1|| ||O_2|| e^{-(1-eta) omega_n d} for observables that are separated by d steps in a base direction.

*Status on file.* Row 862 proves a flip-even gap 1/(12.4 n) for even M in a window 4 <= M <= M_1(n, beta) and lists every larger M as OPEN. (A1-all) is (a) for even M >= 4 with some rate c/n. (B-all) asks for |Cov(F, G)| <= C(n, F, G) e^{-(c/n) D} for local gauge-invariant F, G whose supports have base distance D.
It follows from (b): some base direction separates the rectangles that enclose the two supports by at least (D - the sum of their extents)/2 steps, so (b) gives it with c/n = (1-eta) omega_n/2. The flip-odd sector really is nearly
degenerate with the vacuum for moderate M (row 862, (A3)); it is not claimed here to be heavy. The power 44 is not optimised.

*Status in the literature.* T. Misumi, arXiv:2612.00849 (1 December 2026, unrefereed; I read the statements, not the proofs; listed in your scan of 2 December) constructs, for fixed n >= 2 and coupling below a threshold that depends on n, the vacuum on (Z/n)^2 x Z^2 by a cluster expansion, with exponential clustering, a gap that tends to omega_n, and the glueball pole. His vacuum is the limit of open base rectangles, not of tori. So a statement of the type of (b) for fixed n is already public.
He writes that no estimate uniform in n is claimed, and conjectures the limits of the full and of the centre-neutral gap in the continuum theory (Sections 5.5 and B.11 come back to this). New here relative to that paper: a threshold polynomial in n with all other constants free of n, the statement for every finite periodic base, and a proof of two pages without an expansion.

### 2.2 Proof

**Step 1 (criterion in the base).** Z_+(M_3, M_4) := (Z^0 + Z^1)/2 = Tr[T_3^{M_3} (1 + C)/2] is the trace of T_3^{M_3} over the flip-even gauge-invariant sector. The exchange of the axes 3 and 4 maps S_k to S_k. Therefore
Z_+(M_3, M_4) is also the trace of T_4^{M_4} over the flip-even sector of frame 4. So (T) holds for Z_+ with D = 2. (For a base of dimension q the right normalisation is 2^{-(q-1)} times the sum over all twists of the base planes; this is not the average when q >= 3.) By Theorem 1 it is enough to find ONE M with

  Phi_+(M) = 4 log Z_+(M, M) - log Z_+(2M, 2M) <= 1/50.     (2.1)

Then for all M_4 >= M the gap on the flip-even sector is at least M^{-1} log(1/(13 Phi_+(M))).

**Step 2 (the Gaussian values, uniformly in n).** Let V be the configuration with V_1 = i on the links that cross from x_1 = n-1 to 0, V_2 = j on the links that cross from x_2 = n-1 to 0, and 1 elsewhere. On su(2)-valued functions (su(2) = imaginary quaternions with the norm of S^3) let (tau_mu w)(x) = V_mu(x) w(x+mu) V_mu(x)*. The tau_mu are unitary and commute.
In the colour basis i, j, k: tau_1^n = Ad(i) = diag(1,-1,-1), tau_2^n = Ad(j) = diag(-1,1,-1), tau_3^{M_3} = tau_4^{M_4} = 1. Let L_0 = sum_mu (tau_mu - 1)*(tau_mu - 1). Its eigenvalues are sum_mu 4 sin^2(k_mu/2) with k_3 in (2 pi/M_3) Z, k_4 in (2 pi/M_4) Z, and for the three colours k_1 in (pi/n)(2Z + e_1), k_2 in (pi/n)(2Z + e_2),
(e_1, e_2) = (0,1), (1,0), (1,1). Since sin(pi/(2n)) >= 1/n, 4/n^2 <= L_0 <= 16.
 Let D(M_3, M_4) = 1/det L_0 and 2 sinh(omega(k)/2) = 2 (sin^2(k_1/2) + sin^2(k_2/2) + sin^2(k_4/2))^{1/2}. Since prod_{k_3} (2 cosh w - 2 cos k_3) = e^{M_3 w}(1 - e^{-M_3 w})^2,

  P^G(M_3, M_4) := 2 log D(M_3, M_4) - log D(2M_3, M_4) = sum over colours and (k_1, k_2, k_4) of 2 log((1+x)/(1-x)),  x = e^{-M_3 omega(k)},     (2.2)

and Phi_G(M) := 4 log D(M,M) - log D(2M,2M) = 2 P^G(M,M) + P^G(M, 2M).

**Lemma 2.1.** For every eta in (0,1) there is an integer m = m(eta) such that for all n >= 1, with M = m n: (1-eta) omega_n M >= 2, Phi_G(M) <= (1/26) e^{-(1-eta) omega_n M}, and P^G(M, M_4) <= (1/4) e^{-(1-eta) omega_n M} for 1 <= M_4 <= M.

*Proof.* The minimum of omega(k) is omega_n. For |k_mu| <= pi, omega(k) >= 0.279 (|k_1| + |k_2| + |k_4|): arcsinh(s) >= 0.76 s on [0, 3^{1/2}], Cauchy-Schwarz, and |sin(k/2)| >= |k|/pi. So omega(k) >= (1 - eta/2) omega_n + (eta/2) 0.279 (|k_1| + |k_2| + |k_4|). The momenta k_1, k_2 lie in (pi/n) Z and k_4 in a lattice of spacing at least pi/M.
Hence the sum of e^{-M omega(k)} over colours and momenta is at most e^{-(1-eta/2) omega_n M} times 3 S(eta m)^2 S(eta), S(y) = sum_{j in Z} e^{-0.43 y |j|}. This constant does not depend on n and stays bounded as m -> infinity. Since log((1+x)/(1-x)) <= 2x/(1-x), x <= e^{-1.76 m}, and omega_n M >= 1.76 m, the factor e^{-(eta/2) omega_n M} gives the claim for m large. []

**Step 3 (two fixed lattices with an explicit error).** Let kappa(beta) = (2 pi^2)^{-3} (2 pi/beta)^{9/2}.

**Proposition 2.2.** Let R >= 1. There is C_R such that for all n >= 1, 1 <= M_3, M_4 <= R n and beta >= C_R n^44

  Z_+(M_3, M_4) = kappa(beta)^N det(L_0)^{-1} (1 + vartheta),   |vartheta| <= C_R n^21 (log beta)^{3/2} beta^{-1/2}.     (2.3)

*Proof.* C, c > 0 denote constants that depend only on R; N <= R^2 n^4. dist is the geodesic distance on SU(2) = S^3, phi_p = dist(eta_p U_p, 1), phi(U) = max_p phi_p. For h in {1,-1}^2 let V^h be V with the links that cross from x_3 = M_3 - 1 to 0 equal to h_3 and those that cross from x_4 = M_4 - 1 to 0 equal to h_4.

(i) *Small plaquettes force a vacuum.* Claim: if phi(U) <= c n^{-2} then k = 0, and there are h and a gauge transformation g with dist((gU)_l, V^h_l) <= C n^2 phi(U) for all links l.
 Use the comb gauge: U_4 = 1 on all non-crossing 4-links; U_3 = 1 on non-crossing 3-links at x_4 = 0; U_2 = 1 on non-crossing 2-links at x_3 = x_4 = 0; U_1 = 1 on non-crossing 1-links at x_2 = x_3 = x_4 = 0. Going down in x_4, then x_3, then x_2, one plaquette per step (none of them exceptional), every non-crossing link is within 3Rn phi of 1, and every crossing 1-link is
within 3Rn phi of the one at the origin column, g_1. For the crossing links in the directions 2, 3, 4 use in addition the plaquettes with one other, non-crossing direction; each step costs at most phi plus two non-crossing links, so all of them are within C n^2 phi of g_2, g_3, g_4 (their values at the origin). The plaquettes in which both links cross give |g_1 g_2 + g_2 g_1| <= e, |g_3 g_4 - (-1)^k g_4 g_3| <= e
and |[g_mu, g_nu]| <= e for the other pairs, e = C n^2 phi. For unit quaternions g_a = s_a + v_a,

  |g_1 g_2 + g_2 g_1|^2 = 4 ( s_1^2 + s_2^2 |v_1|^2 + (v_1.v_2)^2 ).

So for small e there is a constant rotation that brings g_1, g_2 within 3e of i, j; then g_3, g_4, which almost commute with both, are within C e of 1 or -1; for k = 1 this contradicts |g_3 g_4 + g_4 g_3| <= e. This proves the claim. In particular S_1 >= c n^{-4} everywhere.

(ii) *Coordinates near one vacuum.* Take V = V^h. D w = ((tau_mu - 1) w)_mu, so D*D = L_0; E_0 = ker D* in the 1-forms. For w in su(2)^N, a in E_0 let F(w,a) = log( (e^w.(e^a V)) V^{-1} ), that is F_mu(x) = log( e^{w(x)} e^{a_mu(x)} e^{-(tau_mu w)(x)} ). Its derivative at 0 is Lam(w,a) = a - D w, and |Lam(w,a)|^2 = |a|^2 + |Dw|^2 >= |a|^2 + (4/n^2)|w|^2 (l^2 norms), so |Lam^{-1}| <= n.
F is local, so |DF(w,a) - Lam| <= C(|w| + |a|). By the contraction principle F is injective on the ball |(w,a)| <= c/n, its image contains the ball |b| <= c/n^2, and |(w,a)| <= 2n|b| there.
 *Tube.* For r <= r_n := c n^{-4} the map (g,a) -> g.(e^a V), a in E_0, |a| < r, is injective up to g -> -g. Indeed, let g.(e^a V) = e^{a'} V. Then dist(g(x), V_mu(x) g(x+mu) V_mu(x)*) <= 2r for every link; the closed paths in the directions 1 and 2 show that g(0) commutes with i and j up to 2nr, so after a change of sign g(0), and then every g(x), is within C n r of 1; so g = e^w with |w| <= C n^3 r <= c/n, and F(w,a) = F(0,a')
gives w = 0. The tubes of the four vacua are disjoint, since the holonomies in the directions 3, 4 distinguish them.
 *Volume.* The Haar measure of a link is the volume of S^3 divided by 2 pi^2, and the gauge group modulo {1,-1} has the volume (1/2)(2 pi^2)^N. So for gauge-invariant f the integral of f over the tube is (1/2)(2 pi^2)^{-3N} times int_{|a|<r} f(e^a V) J(a) da, where J(a) is the determinant of the derivative (w,b) -> Lam(w,b) + O(|a|_inf)(|w| + |b|). Lam has orthogonal ranges on the two summands, so J(0) = det(D*D)^{1/2} = det(L_0)^{1/2}, and
|log(J(a)/J(0))| <= 12N . 2 . n . C|a| <= C n^5 |a|.
 *Action.* log(eta_p U_p) for U = e^a V is (da)_p + O(|a|_p^2), (da)_{mu nu} = (tau_mu - 1) a_nu - (tau_nu - 1) a_mu, |a|_p the largest of the four values. So |S_0(e^a V) - (1/2)|da|^2| <= C |a|^3. Since the tau_mu commute, |da|^2 + |D* a|^2 = <a, L_0 a> (L_0 acting on each component), so |da|^2 = <a, L_0 a> >= (4/n^2)|a|^2 on E_0. L_0 (x) 1_4 acts on the range of D as L_0, so its
determinant on E_0 is det(L_0)^4/det(L_0) = det(L_0)^3. dim E_0 = 9N.

(iii) *Assembly.* Let s_0 = 20 N (log beta)/beta. If S_0(U) <= s_0, then phi(U) <= C n^2 ((log beta)/beta)^{1/2}. By (i) and (ii), if beta/log beta >= C n^22, U lies in the tube of radius r_1 := C n^7 ((log beta)/beta)^{1/2} <= r_n around one of the four vacua. So Z^0 is the sum of the integrals over the four tubes of radius r_1, up to at most e^{-beta s_0} = beta^{-20N}. The four are equal, by the flips of base columns.
In a tube beta S_0 = (beta/2)<a, L_0 a> + O(beta r_1^3) and log J(a) = log J(0) + O(n^5 r_1). The Gaussian integral over |a| < r_1 differs from the full one by a relative error beta^{-N}, because (beta/4)(4/n^2) r_1^2 >= 40 N log beta (the constant in r_1 is chosen for this). Hence

  Z^0 = 4 . (1/2)(2 pi^2)^{-3N} det(L_0)^{1/2} (2 pi/beta)^{9N/2} det(L_0)^{-3/2} (1 + O(beta r_1^3 + n^5 r_1 + beta^{-N})) + O(beta^{-20N}) = 2 kappa^N det(L_0)^{-1} (1 + O(n^21 (log beta)^{3/2} beta^{-1/2})),

because the main term is at least e^{-CN} beta^{-9N/2}. By (i), Z^1 <= exp(-c beta n^{-4}). Relative to the main term this is smaller than the error, because beta/log beta >= C n^8. Z_+ = (Z^0 + Z^1)/2. []

(The prefactor 1 says that the flip-even sector has exactly one vacuum. Checks: the determinant identity and (2.2) on four small lattices to 1e-13, script `work/scripts/check_tc_and_det.py`; for n = M_3 = M_4 = 1 a direct Gaussian integration over the four matrices, by hand and without (2.3), gives Z^0 = (2 pi^2)^{-3} (2 pi/beta)^{9/2}/64, and det L_0 = 4.4.8 = 128. Two referees
confirmed the Hessian on 6 lattices each, and the prefactor by Monte Carlo on 1, 2, 4 and 6 sites; log Z^0 minus the logarithm of the main term falls like 1/beta.)

**Step 4 (proof of (a)).** Let m = m(eta), M = m n, R = 2m. The number of sites is multiplicative, so kappa cancels in Phi_+(M) and in P_+(M, M_4) := 2 log Z_+(M, M_4) - log Z_+(2M, M_4). By (2.3), Phi_+(M) <= Phi_G(M) + 10 max|vartheta| and P_+(M, M_4) <= P^G(M, M_4) + 10 max|vartheta| for M_4 <= M.
The numbers e^{-(1-eta) omega_n M} are >= e^{-pi m}, so for beta >= C(eta) n^44 the errors are at most (1/26) e^{-(1-eta) omega_n M}. Then 13 Phi_+(M) <= e^{-(1-eta) omega_n M} <= e^{-2}, which implies (2.1), and for M_4 >= M the gap is at least M^{-1} log(1/(13 Phi_+(M))) >= (1-eta) omega_n.
For M_4 < M use Lemma 1.1 (i): (lambda_2/lambda_1)^M <= e^{P_+(M, M_4)} - 1 <= 2 P_+(M, M_4) <= e^{-(1-eta) omega_n M}. []

**Step 5 (proof of (b)).** Let <.>_+ = (Z^0 <.>_{k=0} + Z^1 <.>_{k=1})/(Z^0 + Z^1), where the exceptional base plaquette of the k = 1 measure is kept outside a fixed rectangle Q of the base that contains the support of the observables; the sides of Q are smaller than M_3 and M_4. Where it sits outside Q does not matter: it can be moved along any path of base plaquettes that avoids Q, by sign changes of links that are not over Q.
So <.>_+ is the normalised trace over the flip-even sector in both frames, as Lemma 1.4 needs. By Step 4, Theorem 1 and Lemma 1.4 the states <.>_+ converge as the base grows with bounded aspect ratio, and the limit has the decay stated. If M_3/M_4 is unbounded,
compare M_3 with a length between M_4 and 2M_4: s_3 on the cross-section M_4 decreases in M_3, so by Lemma 1.4 (i) the difference tends to 0.
 *The measure with k = 0 has the same limit.* Multiply all links U_mu(x_1, x_2, y), mu = 3, 4, by a sign that depends only on the base link (y, mu), and average over these signs. This preserves the Haar measure and changes only the (3,4)-plaquettes: those over the base plaquette p get the factor sigma_p = product of the four signs. Let X_p = sum over the thin points of (1/2) tr U_34 over p, so |X_p| <= n^2.
Fix the signs inside Q. Then the sigma_p with p outside Q are uniformly distributed on the set where their product equals s = the product of the sigma_p inside Q. Therefore the average of prod_{p not in Q} exp(beta eta_p sigma_p X_p) is prod cosh(beta X_p) + (-1)^k s prod sinh(beta X_p), products over p outside Q. Since |sinh(beta X_p)| <= tanh(beta n^2) cosh(beta X_p), for every bounded O supported over Q

  | Z^0 <O>_{k=0} - Z^1 <O>_{k=1} | <= 2 ||O|| tanh(beta n^2)^{M_3 M_4 - |Q|} Z_+.

With O = 1 this also bounds Z^0 - Z^1. So <O>_{k=0} - <O>_+ -> 0 as the base grows (n and beta fixed). (The exact sum over these signs is also formula (36) of Misumi's paper; he gets from it the area law |<W(C)>| <= tanh(beta n^2)^{area}, his (40).) []

### 2.3 Remarks

1. *Size of the box.* Exact values of Phi_G(M) (scripts `work/scripts/gaussian_and_bessel.py`, `check_theorem2_uniform.py`): for M = 3n it is 0.039, 0.0162, 0.0113, 0.0078, 0.0072 at n = 2, 3, 4, 8, 12, and for M = 4n it is 0.0029, 0.00097, 0.00062, 0.00039, 0.00035, with limit 0.00033.
   These are the values at beta = infinity. There a base side of 3n is enough for n >= 3, 4n for n = 2, and 5n for n = 1. The m(eta) that the proof uses is larger.
   *For all n (PROVED, with a small computation):* Phi_G(4n) <= 0.0030 for n >= 2 and Phi_G(3n) <= 0.0162 for n >= 3. Write k_mu = th_mu/n and keep the colour and th fixed. With t = 1/n and S = (sum sin^2(th_mu t/2))^{1/2} one has n omega(k) = 2 (S/t) (arcsinh(S)/S). For |k_mu| <= pi both factors decrease in t.
   So the term of each label (colour, th) in (2.2) with M = cn decreases as n grows. Hence for n >= n_b, Phi_G(cn) is at most the sum of the terms at n_b, where a label with a component k_mu = pi counts twice for each such component (for larger n the labels th_mu = +-pi n_b are different),
   plus, for every n' > n_b, the terms at n' of the labels that occur at n' for the first time. These have a component |k_mu| > pi(1 - 1/n'), and their sum is below 10^{-6}. Script `work/scripts/phiG_all_n.py`. (Referee I pointed out that the table alone does not cover all n; the monotonicity is his.)
2. *Where U(1) fails.* For U(1) no two elements anticommute. The adjoint action is trivial, all k_mu = 0 is allowed, L_0 has a kernel, the vacuum comes in continuous families, and Phi_+ does not become small. The base theory contains massless modes.
3. *What the theorem does not test (found by referee A).* The proof needs one pair of anticommuting elements, unique up to conjugation, with a finite centralizer. For the finite groups Q_8, 2T, 2I the pair is not unique (6, 2, 2 classes), the prefactor is not 1, and the conclusion is false. For Pin(2) = the normalizer of U(1) in SU(2), with thin sides of a fixed ratio different from 1, the
   same method should give a uniform gap (ARGUED: there are three classes of vacua, and one needs a lower bound, uniform in n, for the differences of their Gaussian free energies, which I have not written down), although the four-dimensional theory is expected to have a massless photon. So a gap on the thin torus is no evidence for a gap in four large directions; the limit of a large thin side must bring in something new.
4. *Other groups.* The proof is the same for SU(N) with a twist k coprime to N; the vacuum is the clock-shift pair, and the thin momenta are shifted by multiples of 2 pi/(nN). The base sum is over the N twists. (ARGUED, not written out.)
5. *What it does not do.* At a fixed physical thin size s = n a one needs beta = (11/(3 pi^2)) log n (1 + o(1)), far below n^44. Along beta_j >= C n_j^44 the theorem is uniform in the cutoff at fixed s, with rate (1-eta) pi/s in the limit, but the running coupling at scale s then tends to 0 and the limit is a free field. The physical trajectory is an ultraviolet question; see Section 5.

---

## 3. Theorem 3: a positive, size-uniform interval for the face

### 3.1 The two-dimensional input

For n_1, n_2 >= 1 let z_beta(n_1, n_2) = int exp(beta sum_u sum_{mu=1,2} <q_u, q_{u+mu}>) dq be the partition function of the nearest-neighbour O(4) model on the torus (Z/n_1) x (Z/n_2): q_u in SU(2) = S^3,
one term for every site u and every mu (also when a side is 1 or 2), <A,B> = (1/2) tr(A B*). Put Delta_beta(n) = 4 log z_beta(n, n) - log z_beta(2n, 2n) >= 0.

**(H')** *For every B > 0 and eta > 0 there is an n with Delta_beta(n) <= eta for all beta in [0, B].* PROVED in Appendix A.

(A quantitative form, (H), is formula (3.3) of Theorem 3.1 of OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", posted 23 September 2026, unrefereed: Delta_beta(n) <= C (1+beta)^p n^p e^{-c n/Xi(beta)} for even n >= C Xi(beta),
Xi(beta) = exp(pi beta + C ((1+beta) log(2+beta))^{1/2}). It is not used in the theorems; it tells how large n has to be.)

### 3.2 Model and statement

Longitudinal sites u in (Z/n_1) x (Z/n_2), transverse sites x in (Z/M_3) x (Z/M_4). Fields q_3(u,x), q_4(u,x) in SU(2) with Haar measure. Weight

  exp{ beta sum_{u,x} sum_{mu=1,2} sum_{alpha=3,4} <q_alpha(u,x), q_alpha(u+mu,x)> + lambda sum_{u,x} (1/2) tr[ q_3(u,x) q_4(u,x+3) q_3(u,x+4)* q_4(u,x)* ] }.

At lambda = 0 it is 2 M_3 M_4 independent O(4) sheets. For d = 3 there is one transverse direction, one field q_3(u,x), and no lambda; the model is then M_3 independent sheets.

This is the *face* of SU(2) lattice gauge theory: 12-coupling infinite and longitudinal links gauged to 1. On a longitudinal box without holes it is the limit beta_12 -> infinity. On a longitudinal torus that limit also leaves a pair of commuting holonomies at every
transverse site; the face model sets them to 1. (Theorem 4 works with finite beta_12 and takes the holonomies into account.)

F^f = log of the partition function, Phi^f its doubling defect (Section 1).

**Theorem 3.** Let beta >= 0 and n >= 1 be such that Delta_beta(n) <= 1/64000. Put a° = (n,n,2,2) and lambda_0 = 1/(550 n^2). For 0 <= lambda <= lambda_0, Phi^f(a°) <= 0.000924 < 1/1000. Hence, with theta = 0.226:
(a) the tori with bounded side ratios have a unique infinite-volume limit; the gap is >= n^{-1} log(1/theta) in the directions 1, 2 and >= (1/2) log(1/theta) in the directions 3, 4;
(b) for EVERY transverse torus (Z/T_3) x (Z/T_4), T_3, T_4 >= 2, the longitudinal tori (Z/L_1) x (Z/L_2) have one local limit as min(L_1, L_2) -> infinity, and in it |Cov(O_1, O_2)| <= ||O_1|| ||O_2|| e^{-m d} for bounded local observables separated by d steps in a longitudinal direction,
 m = n^{-1} log(1/theta) >= 1.4/n. The rate does not depend on T_3, T_4 or on lambda in [0, lambda_0].
For d = 3: Phi^f(a°) = 4 Delta_beta(n) with a° = (n,n,2), so (a) holds with Theorem 1 for D = 3, and (b) holds with m = n^{-1} log(64000/13).
By (H'), for every B one n, hence one lambda_0, serves all beta in [0,B].

(b) is the statement (17) of row 1077 on the interval [0, lambda_0]. Rows 1078, 1091, 1096 and 1099 leave exactly this open and reduce it to single-sheet inputs (FST-F, FST-P, PIN-U, EV). None of them is used here.

### 3.3 Proof

**Positivity, (T) with D = 4.** *Direction 1 (and 2).* The slice variables are all q_alpha at fixed u_1; T_1 = e^{W/2} (prod exp(beta <q, q'>)) e^{W/2} with a real function W. The kernel e^{beta<q,q'>} is positive definite, so T_1 >= 0.
*Direction 3 (and 4 by symmetry).* The slice variables are Q = q_4(., x_3 fixed, .). Between two slices one integrates over g(u, x_4) = q_3(u, x_3, x_4). The 34-plaquette is
<Q(u,x_4), g(u,x_4) Q'(u,x_4) g(u,x_4+1)*> = <Q, g.Q'>. So T_3 = w^{1/2} K A w^{1/2}, w(Q) = exp of the mixed plaquettes of Q, K(Q,Q') = exp(lambda sum <Q,Q'>), A = int f(g) R_g dg, (R_g phi)(Q) = phi(g^{-1}.Q),
f(g) = exp(beta sum_{x_4} sum_{bonds uu'} <g_u, g_{u'}>).
- K >= 0 because lambda >= 0, and K commutes with every R_g because <g.Q, g.Q'> = <Q,Q'>.
- A >= 0: f(h^{-1} g) = exp(beta sum <h_u^{-1} g_u, h_{u'}^{-1} g_{u'}>) = exp(beta sum <g_u g_{u'}*, h_u h_{u'}*>) is a positive-definite kernel in (g, h).
- K and A commute, so K A >= 0 and T_3 >= 0. All kernels are continuous and strictly positive.
(For d = 3 the operator in direction 3 is the number z_beta(b_1, b_2) on a one-dimensional space.)

**The base box.** At lambda = 0 there are 8 sheets on a° and 32 on 2a°, so Phi^f_0(a°) = 16 . 8 log z(n,n) - 32 log z(2n,2n) = 32 Delta_beta(n) <= 1/2000.
F^f_lambda is convex in lambda. Each 34-plaquette contains four different sheets, and at lambda = 0 the reflection q -> -q of one whole sheet is a symmetry; so the first derivative at lambda = 0 vanishes, on a° and on 2a°. The second derivative is the variance of a sum of N_p terms in [-1,1],
hence <= N_p^2, N_p = 4 n^2 on a°. Therefore F^f_lambda(2a°) >= F^f_0(2a°), F^f_lambda(a°) <= F^f_0(a°) + lambda^2 N_p^2/2, and

  Phi^f_lambda(a°) <= Phi^f_0(a°) + 8 lambda^2 (4 n^2)^2 <= 1/2000 + 128 (lambda n^2)^2 <= 0.000924,  so K_4 Phi^f(a°) <= 0.226 = theta.

(For d = 3: 2 sheets on a°, 4 on 2a°, Phi^f(a°) = 4 Delta_beta(n).) Theorem 1 with D = 4 (D = 3) and Lemma 1.4 give (a).

**(b) for d = 4.** The directions 3 and 4 can be exchanged; let T_4 <= T_3. Choose k >= 0 with 2^{k+1} <= T_4 <= 2^{k+2} and put b = (2^k n, 2^k n, 2^{k+1}, T_4). Theorem 1 (b) with t = (1,1,1,2) gives E(b) <= (2/15) K_4^{-1} theta^{2^k}.
 *Directions 1, 2, 3 at fixed T_4.* As in the proof of Theorem 1 (d), 8F(b) - F(D_{123} b) = 8E(b) - E(D_{123} b) <= 8E(b) <= 0.00438 theta^{2^k}. This is <= 1/1000, and 57 times it is <= theta_1 := (1/4) theta^{2^k} <= 0.057. So Theorem 1 with D = 3 applies to (L_1, L_2, L_3) -> Z(L_1, L_2, L_3, T_4) at the side vector (2^k n, 2^k n, 2^{k+1}). Let E' be its function E.
 *Directions 1, 2 at fixed T_3, T_4.* Choose j >= 0 with 2^{j+k+1} <= T_3 <= 2^{j+k+2} and put b' = (2^{j+k} n, 2^{j+k} n, T_3). By part (b) with t = (1,1,2), E'(b') <= (2/7) K_3^{-1} theta_1^{2^j}. So 4F(b') - F(D_{12} b') <= 4E'(b') <= 0.0201 theta_1^{2^j}, which is <= 1/50, and 13 times it is <= theta_1^{2^j}.
So Theorem 1 (b), (c) with D = 2 and Lemma 1.4 apply to all larger longitudinal tori of bounded side ratio, not only to the dyadic ones, and the gap is at least (2^{j+k} n)^{-1} log(theta_1^{-2^j}) >= (2^k n)^{-1} log(theta^{-2^k}) = n^{-1} log(1/theta).
Unbounded ratios L_2/L_1 are allowed: for L_2 > 2L_1 compare L_2 with L_2' = 2L_1 on the cross-section L_1. By Lemma 1.4 (i) both states differ from omega_{b^} by at most 2||O|| s_2(L_1, L_2' - r), because s_2 decreases in L_2; and s_2(L_1, 2L_1 - r) -> 0 by Theorem 1 (b) with t = (4,4).
**(b) for d = 3.** The T sheets are independent, and Theorem 1 with D = 2 applies to z_beta itself at (n,n): 13 Delta_beta(n) <= 13/64000. []

**Corollary 3.2 (GIVEN one bound from the O(4) paper cited in 3.1).** The proof of its Theorem 9.2 (which rests on its Theorem 3.1, its calibration (9.4) and its Proposition 9.1) establishes: there are couplings beta_N -> infinity, a blocking factor L, and fixed M_0, K_0 with Delta_{beta_N}(M_0 L^N) <= 2^{-10} for all N >= K_0. By Theorem 1 with D = 2,
Delta_{beta_N}(2 M_0 L^N) <= 13 . 2^{-20} < 1/64000. So Theorem 3 applies at the single coupling beta_N with n_N = 2 M_0 L^N and 0 <= lambda <= 1/(550 n_N^2). With longitudinal spacing a_N = l_ref L^{-N} the longitudinal gap is >= log(1/theta)/(2 M_0 l_ref) for every N >= K_0:
one fixed physical size, constants free of the longitudinal cutoff. The transverse directions remain a lattice. (This corollary is the only place where the long O(4) paper is used.)

### 3.4 Remarks

1. *U(1).* For U(1) the sheets are XY models. At large beta these have power-law correlations (Frohlich-Spencer), Delta_beta(n) does not go to 0, and no base box exists. The algebra of the proof is the same for U(1); the only input that separates the groups is (H').
2. *Relation to row 1077's example (16).* That example (one pinned Ising sheet) shows that a gap of one sheet plus a small perturbation is not enough in general. It is not translation invariant and violates (T) in the pinned direction. There is no conflict.
3. *Scope.* By (H) the interval is of order Xi(beta)^{-2} up to powers of 1 + beta. The constants that Appendix A itself gives are far worse: already for B = 1 a referee estimated log N_B ~ 10^24 with one choice of the cut-off functions. (The condition 4 p_N^{1/25} < 1 means log N_B > 4^{25} C, about 10^{15} C, with C the constant of Proposition A.3. This estimate has C ~ 10^9; the C ~ 10^5 quoted in Section 9 belongs to other cut-off functions and would give 10^{20}.) So lambda_0 is positive, but it is explicit in a useful sense only if (H) is accepted.
   On the interval the transverse correlation length is at most 2/log(1/theta) < 1.5 lattice steps, so no isotropic continuum limit exists there. This is step (i) of route BR-2 near lambda = 0 only; (FACE-SG) up to lambda = beta stays open.
4. *The target (17) itself (ARGUED).* Row 1077 asks for (17) uniformly in T >= 3 and 0 <= lambda <= beta, for beta in [2.3, 2.6], with supports that may wrap the transverse torus when T is small. For a small fixed T this is probably false at lambda = beta. For fixed T and large beta the system is a two-dimensional one with the discrete centre symmetry of the two short directions.
   Fluctuations favour transverse holonomies near the centre elements, and a domain wall between two of them is expensive. So the transverse Polyakov loop should have long-range order, and the periodic state is a mixture (deconfinement at T sites). For the isotropic theory the transition at N_tau = 3 is near beta = 2.18, below this window. The statement needs T >= T_0(beta). Theorem 3 is not affected: there lambda is small.

---

## 4. Theorem 4: from the face to finite 12-coupling

### 4.1 Statement

Let r be 1 or 2 and d = 2 + r. SU(2) Wilson theory on tori with side vector b = (b_1, ..., b_d), weight prod_p exp(beta_p (1/2) tr U_p), couplings

  beta_12 = 1/eps;   beta_{1 alpha} = beta_{2 alpha} = beta for alpha >= 3;   beta_34 = lambda if d = 4 (put lambda = 0 if d = 3).

F^f and Phi^f belong to the face model of Section 3.2 with the same (beta, lambda); eps_d and K_d are the constants of Theorem 1, and eps without an index is always 1/beta_12.

**Theorem 4.** Let B > 0, let 𝒦 be a set of couplings (beta, lambda) in [0,B]^2, and let a° = (a_1, ..., a_d) be a side vector with a_alpha >= 2 for alpha >= 3. Suppose Phi^f(a°) <= eps_d for all (beta, lambda) in 𝒦. Then there is B_0, depending only on B, a° and d,
such that for all (beta, lambda) in 𝒦 and all beta_12 >= B_0 the Wilson theory satisfies the hypothesis of Theorem 1 at some side vector. Hence:
- the tori with bounded side ratios have a unique infinite-volume limit on bounded gauge-invariant local observables;
- in this limit covariances decay exponentially in every lattice direction, and the transfer operator in each direction has a gap above the vacuum on the space generated by local observables. The rates are at least c = c(B, a°, d) > 0, uniformly in beta_12 >= B_0.

In words: one good box on the face gives a gap for all large finite beta_12, and the gap does not close as beta_12 -> infinity.

**Corollary 4.1.** For every B > 0 there are n_0 and B_0 such that the SU(2) Wilson theory has the properties of Theorem 4
- in d = 3 for all beta in [0,B] and beta_12 >= B_0;
- in d = 4 for all beta in [0,B], 0 <= beta_34 <= lambda_0 = 1/(550 n_0^2), and beta_12 >= B_0.

In particular: for every beta > 0 there is zeta_0(beta) such that the classically isotropic theory on a stretched lattice, (beta_12, beta_mixed, beta_34) = (beta zeta^2, beta, beta/zeta^2), has a gap in all directions for all zeta >= zeta_0(beta).

*Proof.* (H') gives an n_0 with Delta_beta(n_0) <= 1/64000 on [0,B]. Theorem 3 gives Phi^f(a°) <= 1/1000 for a° = (n_0, n_0, 2, 2), beta in [0,B], lambda in [0, lambda_0], and the same for d = 3 with a° = (n_0, n_0, 2). Apply Theorem 4 with max(B, lambda_0) in place of B. []

*Why Section 3 is not enough.* At finite beta_12 the longitudinal links are dynamical. In a box of longitudinal area << beta_12 the holonomies cost almost nothing, there are many nearly degenerate states (electric flux in every representation at every transverse site), and Phi is large.
The way out is an elongated base box: width w of order log beta_12 in direction 2, length n of order beta_12 in direction 1. Such a box is a quasi one-dimensional system: the matter is in its ground state, the only slow variables are the holonomies around the short side, and first-order
perturbation theory in eps, with an error that vanishes with eps, is enough. Theorem 1 allows such boxes because it uses no exchange of axes.

### 4.2 The matter in a longitudinal background

**Constants.** C, c, delta > 0 and k_0 depend only on B, a° and d; C may change from line to line. k is an integer >= k_0, and k_0 is enlarged a finite number of times. q_k := 0.26^{2^{k-1}}.

*From Theorem 1 for the face* (box 2^{k-1} a°, t = (32, ..., 32)): there is f = f(beta, lambda) such that for all b with 2^{k-1} a_i <= b_i <= 2^{k+4} a_i for all i

  F^f(b) = f |b| + E(b),  0 <= E(b) <= C q_k,  and s^f_i(b) <= C q_k for every direction i     (4.1)

(s_i <= e^{P_i} - 1 and P_i <= 2E).

*Level k.* w = 2^k a_2. The transverse torus has the sides 2^k a_alpha, alpha >= 3, and v = prod_alpha 2^k a_alpha sites x; its edges are e = (x, x+alpha) = (e_-, e_+). There are ell := w v longitudinal links l = (u,x), u in Z/w. Variables U = (U_x(u)) and q = (q_e(u)), all in SU(2). Put

  m_U(q)^2 = exp{ beta sum_{e,u} <q_e(u), U_{e_-}(u) q_e(u+1) U_{e_+}(u)*> + lambda sum_{u,x} (1/2) tr[ q_3(u,x) q_4(u,x+3) q_3(u,x+4)* q_4(u,x)* ] },

let K be the operator on L^2(dq) with kernel prod_{e,u} exp(beta <q_e(u), q'_e(u)>), and S_U = K^{1/2} m_U^2 K^{1/2}. K >= 0, so S_U >= 0; it is trace class and maps real functions to real functions. The operator m_U K m_U has a strictly positive continuous kernel and the same nonzero spectrum
mu_1(U) > mu_2(U) >= ... as S_U. Let psi_U > 0 be its normalised top eigenvector and Omega_U := mu_1(U)^{-1/2} K^{1/2} m_U psi_U. This is a real unit vector with S_U Omega_U = mu_1(U) Omega_U.

*Gauge covariance.* For g = (g_x(u)) put (gU)_x(u) = g_x(u) U_x(u) g_x(u+1)*, (g.q)_e(u) = g_{e_-}(u) q_e(u) g_{e_+}(u)*, (R_g phi)(q) = phi(g^{-1}.q). Then m_{gU}(g.q) = m_U(q) and R_g commutes with K. So S_{gU} = R_g S_U R_g^{-1}, psi_{gU} = R_g psi_U (uniqueness of the positive vector), Omega_{gU} = R_g Omega_U.
Given a column u_0, every U is gauge equivalent to a configuration with U_x(u_0) = h_x and U_x(u) = 1 for u != u_0 ("seam at u_0").

*Rotated frame.* Tr S_U^N is the partition function of the face model on the torus (N, w, 2^k a_3, ...) with the longitudinal links U in every row. Let T_N be the transfer operator of the face model (without background) in direction 2, acting on functions of q_e(t), t in Z/N; Lambda_1(N) its top eigenvalue and
Omega^N > 0 its top eigenvector. With the seam gauge, Tr S_U^N = Tr(T_N^w R_h), where R_h is the rotation by h_x, constant in t. R_h commutes with T_N, because <q_e(t), q_e(t+1)> and the transverse plaquettes are invariant and the bonds in direction 2 are invariant under rotations at each t. R_h maps positive functions to positive functions, so R_h Omega^N = Omega^N. Therefore

  | Tr S_U^N - Lambda_1(N)^w | <= Lambda_1(N)^w s^f_2(N, w, ...).     (4.2)

**Lemma 4.2.** For k >= k_0, (beta, lambda) in 𝒦 and all U at level k:
(S1) sum_{j>=2} (mu_j(U)/mu_1(U))^N <= C q_k for 2^{k-1} a_1 <= N <= 2^{k+3} a_1.
(S2) |log mu_1(U) - f w v| <= C q_k.
(S3) mu_2(U) <= (1 - delta) mu_1(U). Omega_U is smooth in U, <Omega_U, D Omega_U> = 0 for every first derivative, and all derivatives of order j <= 4 along unit vectors in at most j link variables have norm <= C.
(S4) For a link l = (u,x) let D_{a,l} be the derivative along U_x(u) -> e^{t X_a} U_x(u), (X_a) an orthonormal basis of the imaginary quaternions, and sigma_l(U) = sum_{a=1}^3 ||D_{a,l} Omega_U||^2. There is a number s_k in [0, C], independent of U and l, with

  |sigma_l(U) - s_k| <= varpi_k,   |s_{k+1} - s_k| <= varpi_k,   varpi_k := C 4^k ( q_k + (1 - delta)^{2^k a_1} ).

*Proof.* (S1) By (4.2) and (4.1), |log Tr S_U^N - F^f(N, w, ...)| <= C q_k for 2^{k-1} a_1 <= N <= 2^{k+4} a_1 (both sides are compared with w log Lambda_1(N)). So 2 log Tr S_U^N - log Tr S_U^{2N} <= P^f_1(N, w, ...) + 3 C q_k <= C q_k, and Lemma 1.1 (i) gives (S1).

(S2) By (S1), Tr S_U^N = mu_1(U)^N (1 + O(q_k)). Hence |N log mu_1(U) - f N w v| <= C q_k, with N >= 1.

(S3) (S1) with N = 2^{k-1} a_1 gives mu_2/mu_1 <= (C q_k)^{1/N} = C^{1/N} 0.26^{1/a_1}, which is <= 1 - delta := (1 + 0.26^{1/(2 a_1)})/2 for large k. A derivative of order j <= 4 of m_U^2 is J m_U^2 with |J| <= C (only the 2r edges at each link concerned enter). So +-D^j S_U <= C S_U as forms,
||D^j S_U|| <= C mu_1(U). The spectral projection p_U on Omega_U is the integral of the resolvent over the circle of radius delta mu_1/2 around mu_1, where the resolvent is <= 2/(delta mu_1); so ||D^j p_U|| <= C. psi_U is smooth (simple eigenvalue, positive normalised vector), hence Omega_U too.
Omega_U is real and normalised, so <Omega, D Omega> = 0; differentiating p Omega = Omega gives D Omega = (D p) Omega, and by induction the higher derivatives are sums of products of derivatives of p applied to Omega.

(S4) *A formula for sigma.* Let D = D_{a,l}. D m_U^2 = J_a m_U^2, where J_a is a function of q and U with |J_a| <= 2 r B, and D S = K^{1/2} J_a m_U^2 K^{1/2}. Differentiate S Omega = mu_1 Omega and project orthogonally to Omega: (mu_1 - S) D Omega = Pi' (D S) Omega, Pi' = 1 - p_U. Since (mu_1 - S)^{-2} = sum_{m>=0} (m+1) S^m mu_1^{-m-2} on Ran Pi',

  sigma_l(U) = sum_a sum_{m>=0} (m+1) c_{a,m}(U),   c_{a,m}(U) = mu_1^{-m-2} <(DS) Omega, Pi' S^m (DS) Omega> = <J_a(0) J_a(m+1)>_U - <J_a>_U^2.

Here <.>_U is the state of the infinite chain of rows with transfer operator S_U, and J_a(t) is J_a on row t. By (S3), 0 <= c_{a,m} <= C (1 - delta)^m.
 *Finite chains.* Let N = 4 . 2^k a_1 and m <= 2^k a_1. In the periodic chain of N rows, <J_a(0) J_a(m+1)>_{U,N} = Tr[(DS) S^m (DS) S^{N-m-2}]/Tr S^N. As in Lemma 1.4 (i) it differs from the infinite chain by at most C sum_{j>=2} (mu_j/mu_1)^{N-m-2} <= C q_k, by (S1). The same holds for <J_a>.
 *Dependence on U.* Choose the seam at a column u_0 different from u. (sigma_l does not change under gauge transformations: Omega_{gU} = R_g Omega_U, and the basis X_a is conjugated by g_x(u), which is orthogonal.) Then J_a(t) = beta [ sum_{e: e_- = x} <q_e(t,u), X_a q_e(t,u+1)> - sum_{e: e_+ = x} <q_e(t,u), q_e(t,u+1) X_a> ] does not contain U, and

  <J_a(0) J_a(m+1)>_{U,N} = Tr( T_N^{w-1} R_h Y_a ) / Tr( T_N^w R_h ),   Y_a = the operator with kernel T_N(q,q') J_a(0) J_a(m+1).

||Y_a|| <= C Lambda_1(N), since the kernel is dominated by C T_N(q,q'). Expand in eigenvectors of T_N and use R_h Omega^N = Omega^N: the numerator is Lambda_1^{w-1} <Omega^N, Y_a Omega^N> + O(Lambda_1^w s^f_2(N, w-1, ...)), and by (4.1), (4.2) the quotient is Lambda_1^{-1} <Omega^N, Y_a Omega^N> + O(q_k). The main term does not depend on U.
Likewise <J_a>_U = Lambda_1^{-1} <Omega^N, Y'_a Omega^N> + O(q_k). The expression J_a is linear in X_a, and a constant rotation by g at x changes X_a into g* X_a g; since Omega^N is invariant, X -> <Omega^N, Y'_X Omega^N> is a linear form on the imaginary quaternions that is invariant under conjugation, so it is 0 and <J_a>_U^2 = O(q_k).
 So |c_{a,m}(U) - c_{a,m}(1)| <= C q_k for m <= 2^k a_1 and U in the seam gauge, and both are <= C (1-delta)^m for larger m. (For a single a the number c_{a,m}(U) depends on the gauge; sigma_l does not, so the seam gauge is enough.) Multiply by m+1 and sum: |sigma_l(U) - sigma_l(1)| <= varpi_k. By translation invariance sigma_l(1) =: s_k does not depend on l, and it is <= C by (S3).
 *Two levels.* At U = 1 and m <= 2^k a_1, c_{a,m} at level k is, up to C q_k, the expectation of J_a(0) J_a(m+1) in the face model on the torus b = (4 . 2^k a_1, 2^k a_2, ..., 2^k a_d), and at level k+1 the one on 2b. Double the sides one at a time. By Lemma 1.4 (i) each doubling changes the expectation by at most C (s^f_i(b') + s^f_i(b'')),
where b', b'' have the side i shortened by the extension of the observable (at most 2^k a_1 + 2 in direction 1, at most 2 in the others), so they are in the range of (4.1). So the terms with m <= 2^k a_1 change by at most C q_k, and the others are <= C (1-delta)^m on both levels. []

### 4.3 The slice operator of the Wilson theory

Replace the 12-weight by the probability density rho_eps(g) = exp((1/eps)((1/2) tr g - 1))/z_eps, z_eps the normalising constant. This multiplies Z(b) by a constant to the power |b| and changes neither Phi nor any P_i. Let H be the convolution with rho_eps in each of the ell links: H has the kernel c(U,U') = prod_l rho_eps(U'_l U_l^{-1}).
For n >= 1

  Z(n, w, 2^k a_3, ...) = Tr_inv ( H^{1/2} S H^{1/2} )^n,   (S psi)(U, .) = S_U psi(U, .),     (4.3)

the trace being over gauge-invariant functions of (U, q). [The transfer operator in direction 1 is P m K H m with m = m_U and P the projection on gauge-invariant functions. H commutes with K; P commutes with everything. H >= 0 because its eigenvalues are products of the numbers c_j below, K >= 0. So m K H m = A* A with A = H^{1/2} K^{1/2} m, and
A A* = H^{1/2} S H^{1/2} has the same nonzero spectrum.]

*Facts about rho_eps.* (i) It is a class function; on the representation of dimension j+1 it acts by c_j = I_{j+1}(1/eps)/I_1(1/eps), 0 < c_j <= 1, decreasing in j. For nu >= 0 and y > 0, I_{nu+1}(y)/I_nu(y) <= exp(-arcsinh((nu+1/2)/y)). [Amos 1974. Proof: R = I_{nu+1}/I_nu solves R' = 1 - R^2 - (2nu+1)R/y. The function
z(y) = exp(-arcsinh((nu+1/2)/y)) is increasing and solves 1 - z^2 - (2nu+1)z/y = 0, and R < z for small y. At a first point with R = z one would have R' = 0 < z', which is impossible.] Summing over nu = 1, ..., j and using arcsinh(x) >= 0.88 x on [0,1]:

  c_j <= exp(-0.4 eps j(j+2)) if j + 1/2 <= 1/eps,   and c_j <= exp(-0.3/eps) for larger j (eps small).     (4.4)

(ii) If g has the law rho_eps and distance phi from 1 on S^3, then E phi^2 = 3 eps (1 + O(eps)) and E phi^4 = O(eps^2). For one link and a smooth Hilbert-space valued function, by Taylor's formula along geodesics (odd orders vanish): H_l f - f = (v_eps/2) Lap_l f + O(eps^2 sup||D_l^4 f||), v_eps = E phi^2/3 = eps (1 + O(eps)); also
||H_l f - f|| <= C eps sup||D_l^2 f|| and ||(H_{l'} - 1)(H_l - 1) f|| <= C eps^2 sup||D_{l'}^2 D_l^2 f|| for l' != l.

For unit vectors put d(U,U')^2 = ||Omega_U - Omega_{U'}||^2 = 2 - 2<Omega_U, Omega_{U'}>, and let Av_U be the average over U' with density c(U, .). If eps ell <= 1, then uniformly in U

  Av_U d^2 = eps ell s_k + O(eps ell varpi_k + eps^2 ell^2),  Av_U d^2 <= C eps ell,  Av_U d^4 <= C eps^2 ell^4,  ||(H Omega)(U) - Omega_U|| <= C eps ell.     (4.5)

*Proof.* H - 1 = sum_l (H_l - 1) + sum_l [ (prod_{l'<l} H_{l'}) - 1 ](H_l - 1), and the second sum applied to Omega has norm <= ell^2 C eps^2 by (ii) and (S3). Since <Omega, D_a Omega> = 0, <Omega, Lap_l Omega> = -sigma_l(U). So Av_U d^2 = -2<Omega_U, ((H-1)Omega)(U)> = v_eps sum_l sigma_l(U) + O(eps^2 ell^2), and (S4) gives the first claim. The second follows
because s_k + varpi_k <= C. For the third, d(U,U') <= C sum_l phi_l, and E (sum_l phi_l)^4 <= ell^4 max_l E phi_l^4. The fourth is (ii). []

### 4.4 The base box, and the upper bound for its partition function

Fix A = A(B, a°, d) so large that q_k + (1-delta)^{2^k a_1} <= eps^2 whenever 2^k >= A log(1/eps). (Then A >= 2.9, because q_k <= eps^2 means 2^{k-1} log(1/0.26) >= 2 log(1/eps).) For small eps let k = k(eps) be the smallest integer with 2^k >= A log(1/eps), and let n be an integer with

  tau := n eps w in [2^k, 2^{k+1}].   (So 1/(a_2 eps) <= n <= 2/(a_2 eps).)   Put a(eps) = (n, w, 2^k a_3, ..., 2^k a_d).

2^k, w, v, ell and tau are at most a power of log(1/eps). Write 𝒪 for any quantity that is at most C eps^{1/2} (log(1/eps))^p in absolute value, with C and p depending only on B, a°, d. Examples: n q_k and n eps^2 ell^2 (order eps), tau v varpi_k (order eps^2), v e^{-0.42 tau} (order eps^{1.2}), each up to logarithms, and tau v eps^{1/2} ell^3. Let mubar_k = max of mu_1(U) over U at level k.

**Lemma 4.3.** log Z(a(eps)) <= n log mubar_k - (1/2) tau v s_k + 𝒪.

*Proof.* Let Pi be the projection onto the functions F(U) Omega_U(q) and Pi' = 1 - Pi, on the space of gauge-invariant functions. (F(U) Omega_U(q) is gauge invariant iff F is.) By (S3), S/mubar_k <= Pi + (1-delta) Pi' = R^2, R = Pi + (1-delta)^{1/2} Pi'. Let X = H^{1/2} S H^{1/2}/mubar_k. X is compact; let x_1 >= x_2 >= ... be its eigenvalues. X <= H^{1/2} R^2 H^{1/2}, and this operator and
Y = R H R have the same max-min values y_1 >= y_2 >= ... as long as these are positive (B*B and BB* with B = R H^{1/2}; Y need not be compact). So x_i <= y_i.

*Lower bound for 1 - Y.* Let psi = phi + chi, phi = F Omega in Ran Pi, chi in Ran Pi'. Since 0 <= H <= 1,

  <psi, (1-Y) psi> >= <phi, (1-H) phi> + delta ||chi||^2 - 2 ||Pi' H phi|| ||chi|| >= <phi, (1-H) phi> - (2/delta) ||Pi' H phi||^2 + (delta/2) ||chi||^2.     (4.6)

Let a_0 = 1 - H acting on functions of U alone, so that int int |F(U') - F(U)|^2 c(U,U') = 2 <F, a_0 F>.

(i) <phi, H phi> = int int F(U)* F(U') c (1 - d^2/2). In the term with d^2 write F(U') = F(U) + (F(U') - F(U)) and use Cauchy-Schwarz and (4.5):

  <phi, (1-H) phi> >= <F, a_0 F> + (1/2) int |F|^2 Av_U d^2 dU - (1/2) (2<F, a_0 F>)^{1/2} (C eps^2 ell^4)^{1/2} ||F||
         >= (1 - eps^{1/2}) <F, a_0 F> + [ (1/2) eps ell s_k - C eps ell varpi_k - C eps^2 ell^2 - C eps^{3/2} ell^4 ] ||F||^2.

(ii) (Pi' H phi)(U) = F(U) Pi'_U [(H Omega)(U) - Omega_U] + int c(U,U') (F(U') - F(U)) Pi'_U (Omega_{U'} - Omega_U) dU', because Pi'_U Omega_U = 0. Hence by (4.5)

  ||Pi' H phi||^2 <= C eps^2 ell^2 ||F||^2 + 4 <F, a_0 F> sup_U Av_U d^2 <= C eps^2 ell^2 ||F||^2 + C eps ell <F, a_0 F>.

Insert both in (4.6). With kappa = eps^{1/2} + C eps ell and kappa' = C (varpi_k + eps^{1/2} ell^3), both 𝒪,

  1 - Y >= [ (1-kappa) a_0 + (1/2) eps ell (s_k - kappa') ] (+) (delta/2) Pi'     (4.7)

as forms, the bracket acting on F. A gauge-invariant F is a class function of the holonomies h_x = prod_u U_x(u); the functions prod_x chi_{j_x}(h_x) are an orthonormal basis, and H multiplies this one by prod_x c_{j_x}^w. So a_0 has the eigenvalues 1 - prod_x c_{j_x}^w, j in {0,1,2,...}^v.

*Eigenvalue sum.* Let nu(j) = (1-kappa)(1 - prod_x c_{j_x}^w) + (1/2) eps ell (s_k - kappa'), and let nu_1 <= nu_2 <= ... be those of these numbers that are < delta/8, in increasing order. By (4.7) and min-max, y_i <= max(1 - nu_i, 1 - delta/8) (with 1 - delta/8 alone if there is no nu_i). So the eigenvalues x_i > 1 - delta/8 of X are finite in number and satisfy x_i <= 1 - nu_i.
 If nu(j) < delta/8, then prod_x c_{j_x}^w >= 1/2 (eps small), and by (4.4) every j_x + 1/2 <= 1/eps. On [0, log 2] one has 1 - e^{-y} >= 0.72 y. So for these j: 1 - prod_x c_{j_x}^w >= 0.72 . 0.4 eps w sum_x j_x(j_x+2). Since n eps w = tau and n eps ell = tau v,

  sum over x_i > 1 - delta/8 of x_i^n <= sum over {j : nu(j) < delta/8} of e^{-n nu(j)} <= e^{-(1/2) tau v (s_k - kappa')} ( sum_{j>=0} e^{-0.14 tau j(j+2)} )^v <= e^{-(1/2) tau v s_k + 𝒪}.

In the second step each term is bounded first, and then the sum is extended to all j. In the third step the bracket is <= 1 + 2 e^{-0.42 tau}, and v e^{-0.42 tau} = 𝒪.
 The other eigenvalues contribute at most (1 - delta/8)^{n-1} Tr X. Here Tr X <= rho_eps(1)^{ell} sup_U Tr S_U/mubar_k. We have rho_eps(1) <= C eps^{-3/2}, Tr S_U <= e^{C ell}, and mubar_k >= <1, S_1 1> >= 1 by Jensen (all terms of the exponents have mean zero). So the logarithm of this part is at most -(delta/8)(n-1) + C ell log(1/eps), which is <= -c/eps for small eps, while
(1/2) tau v s_k is at most a power of log(1/eps). Adding the two parts and taking logarithms gives the lemma. []

### 4.5 The lower bound for the doubled box, and the end of the proof

**Lemma 4.4.** log Z(2a(eps)) >= 2n log mubar_{k+1} - 2^{r+1} tau v s_{k+1} - 𝒪.   (v, tau, n, w are those of level k.)

*Proof.* The box 2a(eps) = (2n, 2w, 2^{k+1} a_3, ...) has level k+1 and ell' = 2^{r+1} ell links. Z(2a) is at least the 2n-th power of the top eigenvalue of H^{1/2} S H^{1/2}, which is that of S^{1/2} H S^{1/2}. Use the gauge-invariant unit vector Omega_U(q): S^{1/2} Omega_U = mu_1(U)^{1/2} Omega_U. By (S2), (mu_1(U) mu_1(U'))^{1/2} = mubar_{k+1} (1 - r(U,U')),
0 <= r <= C q_{k+1}. The overlaps are at most 1 in absolute value (they may be negative). So the top eigenvalue is at least

  mubar_{k+1} [ int int c(U,U') <Omega_U, Omega_{U'}> - C q_{k+1} ] = mubar_{k+1} [ 1 - (1/2) int Av_U d^2 dU - C q_{k+1} ] >= mubar_{k+1} [ 1 - (1/2) eps ell' s_{k+1} - C (eps ell' varpi_{k+1} + eps^2 ell'^2 + q_{k+1}) ].

Take the logarithm and multiply by 2n; n eps ell' = 2^{r+1} tau v, and the errors, including the square of the bracket, are of the order n eps^2 ell'^2 + tau v varpi_{k+1} + n q_{k+1} = 𝒪. []

**Proposition 4.5.** Phi(a(eps)) <= C eps^{1/2} (log(1/eps))^p on 𝒦 for all small eps, with C and p depending only on B, a°, d.

*Proof.* 2^d = 2^{r+2}. By Lemmas 4.3 and 4.4

  Phi(a(eps)) = 2^d log Z(a) - log Z(2a) <= n ( 2^{r+2} log mubar_k - 2 log mubar_{k+1} ) + 2^{r+1} tau v (s_{k+1} - s_k) + 𝒪.

By (S2), log mubar_k = f w v + O(q_k) and log mubar_{k+1} = f 2^{r+1} w v + O(q_{k+1}); so the first term is O(n q_k) = 𝒪. The second is <= 2^{r+1} tau v varpi_k = 𝒪 by (S4). []

*End of the proof of Theorem 4.* For all couplings beta_{mu nu} >= 0 the transfer operators of the Wilson theory in every direction have the form e^{V/2} K P e^{V/2} with positive-definite plaquette kernels, so they are >= 0 with continuous strictly positive kernels, and (T) holds with D = d. By Proposition 4.5 there is eps' > 0, depending only on B, a°, d, such that K_d Phi(a(eps)) <= eps^{1/4} and Phi(a(eps)) <= eps_d for eps <= eps' on 𝒦. Put B_0 = 1/eps'.
Theorem 1 and Lemma 1.4 apply, with theta = eps^{1/4} (a larger theta than K_d Phi is allowed). By Theorem 1 (c) the rate in direction i = 2, 3, ..., d is at least (2^k a_i)^{-1} log(1/theta) >= (1/4) log(1/eps) / (2A log(1/eps) a_i) = 1/(8 A a_i), since 2^k < 2A log(1/eps).
The limit is unique and the model is symmetric under the exchange of the directions 1 and 2, so the rate in direction 1 is the same as in direction 2. []

### 4.6 Remarks

1. *U(1).* Theorem 4 is blind to the group: the same proof runs for U(1) (with charge conjugation instead of the conjugation argument for <J_a>) on every set 𝒦 where the face has a good box, that is, at small beta. At large beta there is none. At lambda = 0 the face consists of XY sheets with power-law correlations (Frohlich-Spencer), and by Ginibre's inequality
   these correlations do not decrease when lambda is raised; a good box would force exponential decay. What separates SU(2) from U(1) is Corollary 4.1, through (H'). In d = 4 weakly coupled U(1) has a massless phase, so the hypothesis cannot be dropped.
2. *Where the region lies.* It contains the classically isotropic couplings (beta zeta^2, beta, beta/zeta^2) at every beta, however large, once the anisotropy zeta is large. It is not near a continuum limit in the transverse directions. On the face, beta/zeta^2 <= lambda_0 means that the transverse correlation length is shorter than about one and a half coarse lattice steps (Section 3.4); at finite beta_12 the proof gives a bound that does not depend on beta_12, but not this number.
3. *What it gives for route BR-2 of the record.* Row 1053 lists as open, without a mechanism, that a gap on the face survives for large finite beta_12, (BR-L'). Theorem 4 proves a variant for beta_12 >= B_0: it starts from a box with Phi^f <= 1/1000 on a set 𝒦. That is more than a gap on the face; I have no proof that a gap produces such a box. And (BR-L') asks for every beta_12 >= beta. What remains open on that route is the face at larger beta_34 (FACE-SG), and the way from beta_12 = B_0 down to beta_12 = beta.
4. *Weak coupling in most planes.* In d = 3 all plaquette couplings can be as large as one likes at the same time (first choose beta, then beta_12). In d = 4 this holds for five of the six planes; beta_34 stays small.
5. *Comparison with the literature.* Shen, arXiv:2611.39042 (as read in row 2106), has beta_12 and beta_34 arbitrary and the mixed couplings below a small constant, unconditionally. Corollary 4.1 has the mixed coupling arbitrary and large. In d = 3 the region is that of P. Orland's anisotropic weakly coupled theory (arXiv:0704.0940 for the spectrum, arXiv:0710.3733 for the static potential; I saw the abstracts only), where
   confinement and the spectrum were derived with the exact S-matrix of the chiral model, not as a theorem. I found no rigorous precedent; my search was not exhaustive.
6. *How large B_0 is (ARGUED, power counting).* In Corollary 4.1 the constants of the proof enter only through powers of 1 + B and of 1/delta, and delta is of order 1/n_0. Following the powers, with ||D^j Omega_U|| <= C delta^{-j}, the largest error is of order eps n_0^7 up to logarithms. So B_0 = C (1+B)^p n_0^8 is enough.
   With the quantitative input (H) of Section 3.1 this is exp(8 pi B (1 + o(1))). Without (H) the proof gives no useful size for n_0.
7. *Not claimed.* No uniformity in the longitudinal continuum limit (eps = 1/beta_12 = e^2 a^2/4 at fixed physical e, beta = beta_N). By the count in 6 the errors then grow like a power of the correlation length of the sheets, while eps only decreases like its square.

---

## 5. Route T: two large directions at one fixed physical size, from data on one small periodic cube

Route T of the record: twisted thin torus R^2 x T^2_s; node T1 (ultraviolet input at small s), T2 (decay for a class of measures, uniform in the base), T4 (the continuum limit exists for s <= s_0 and has a gap >= c/s), T5 (all s; "the approach dies here").

### 5.1 One finite box for each cutoff is enough

Write Phi_+(n; M; beta) for the quantity (2.1) with thin side n.

**Proposition 5 (PROVED, an implication).** Let (n_j, beta_j) be any sequence with n_j -> infinity, thought of as a fixed physical thin size s and spacings a_j = s/n_j. Suppose that for one integer m, limsup_j Phi_+(n_j; m n_j; beta_j) < 1/50. Put m_1 = log(50/13)/(m s).
(i) For all large j and EVERY base size M_4 >= m n_j the flip-even gap is at least (m n_j)^{-1} log(50/13) in lattice units, that is m_1 in physical units: uniform in the cutoff and in the base volume.
(ii) Let O_j be local flip-even observables and G_j(t) their connected correlation with the reflected observable at physical distance t in the infinite-base state. If c_j G_j(t) -> G(t) for all t > 0 with some constants c_j > 0, then G(t) <= e^{-(t - t_0) m_1} G(t_0) for t >= t_0 > 0.

*Proof.* (i) is Step 1 of Section 2.2 for each j, with M = m n_j. (ii) The infinite-base state exists for each large j by Theorem 1 and Step 5 of Section 2.2, whose second half holds at every coupling. For finite M_4 >= m n_j and M_3 = infinity, G_j(t) = <psi, T^{t/a_j} psi> with T normalised to lambda_1 = 1 and psi orthogonal to the vacuum (t/a_j is rounded to an integer; the factor that this costs tends to 1),
so G_j(t) <= e^{-(t - t_0) m_1} G_j(t_0) by (i). This passes to M_4 -> infinity and then to j -> infinity; the constants c_j cancel. []

So for the gap part of T4 the following is enough, along the sequence (n_j, beta_j) on which T4 is posed:

**(UV-tw)** For some integer m: limsup_j Phi_+(n_j; m n_j; beta_j) < 1/50.

*Correction.* Until round 6 this file called (UV-tw) open (with m = 4) and put it first in the list of open inputs. I had missed that your record contains an argument for it: `record/ym4d-fresh-attack-astra63/build.md` (row 2453), sections 631 to 659. Theorem 1130 there is a gap on the thin twisted torus, uniform in the refinement and in the long lengths, GIVEN the public construction. I found no check of these sections on file.
I have worked through sections 127, 128, 631 to 634 and 644 to 659 of that draft and found no error in the way that leads from a periodic cube to the twisted boxes. Sections 5.2 and 5.3 reach the same conclusion by a shorter way. Everything that is needed from a construction is a list of hypotheses, and the only estimate among them concerns one periodic cube. Section 5.4 says what is due to the draft, what is different here, and where the hypotheses come from.

### 5.2 Theorem 7: from one periodic cube to the thin twisted torus

*Boxes.* Level zero is the lattice Z^4. For an integer d >= 1 the fine lattice is (1/d) Z^4. It carries Wilson's action with coupling beta_d. A box Lam has integer sides l_1, ..., l_4 and volume v = l_1 l_2 l_3 l_4. For a, b in {0,1} a field on Lam with twist (a,b) is an SU(2) field U on the oriented links in R^4, U(-e) = U(e)^{-1}, with periods l_2, l_4 in the directions 2, 4 and

  U(e + l_1 e_1) = (-1)^{a eps_2(e)} U(e),  U(e + l_3 e_3) = (-1)^{b eps_4(e)} U(e),  eps_j(e) = floor(y_j/l_j) - floor(x_j/l_j) for e from x to y.

Its plaquettes are periodic, and the action counts each of them once. Z^{ab}(Lam) is the partition function of Wilson's action on the fine lattice, P the normalised law. For l_1 = l_2 = n/d, l_3 = M_3/d, l_4 = M_4/d the number Z^{1b}(Lam) is Z^b(M_3, M_4) of Section 2 with thin side n. A single twist in another coordinate plane is defined in the same way, and so are twists in several planes at once: U(e + l_mu e_mu) = (-1)^{sum_nu n_{mu nu} eps_nu(e)} U(e) with n_{mu nu} in {0,1} and n_{mu nu} n_{nu mu} = 0. *Any twist* means any such choice; each period then acts by a sign transformation that is constant on the cells x + [0,1)^4, x in Z^4. The same definitions are used on Z^4 itself, with u in place of U.
A *central gauge transformation* changes U(x,y) to si(x) U(x,y) si(y), si = +-1. Only those are used whose si is constant on the cells x + [0,1)^4, x in Z^4, so that they also act on the fields u on Z^4. *Seeds* on Lam are independent uniform variables in [0,1], one for each site of Z^4 in Lam, continued periodically.

*Cube data.* Let s >= 2 be an even integer, B >= 3 and L = log B. Cube data of side s, radius r and strength B, for given d and beta_d, consist of a number c_X and of measurable functions of a fine field U and seeds xi, namely a field u = u(U, xi) on the links of Z^4 and numbers zeta_x = zeta_x(U, xi) in [0,1], x in Z^4, together with measurable functions phi_x(u, zeta) and f_x(u) >= 0, x in Z^4. They have the following properties.

- (S1) The values of u and zeta at x depend only on the links and seeds at distance <= r from x; phi_x and f_x depend only on (u, zeta) and u at distance <= r from x. The map (U, xi) -> (u, zeta) and the family phi commute with the translations by s Z^4, the family f with those by Z^4. f is gauge invariant. If a central gauge transformation is applied to U, then u undergoes the same transformation and zeta does not change; phi does not change if a central gauge transformation is applied to u.
 (So on a box with sides in s Z and any twist, u is a field with the same twist, and zeta, phi_x, f_x are periodic.)
- (S2) Let Lam be a box with sides in s Z, with any twist. Put f_Lam = sum_{x in Lam} f_x, Z*(Lam) = int e^{-f_Lam(u)} du, and let P* be the law e^{-f_Lam} du/Z*(Lam). Let pi = P* x dzeta be the law of u with the law P* and independent uniform zeta_x, and S = sum_{x in Lam} phi_x. If U has the law P and the seeds xi are independent, then the pair (u, zeta) has the law

  dQ = (Z*(Lam)/Z(Lam)) e^{S(u, zeta)} dpi.     (5.1)

- (C) On the periodic cube X of side s, without twist, |S - c_X s^4| <= B^{-1/4} except on a set of Q-measure <= exp(-L^2), and except on a set of pi-measure <= exp(-L^2).
- (G1) f_x(u) >= c_1 B sum_p |1 - u_p|^2, over the six plaquettes p with lowest corner x.
- (G2) If |1 - u_p| <= tau <= r^{-K_0} for all plaquettes at distance <= r from x, then |f_x(u) - (beta/2) q_x(cu_x)| <= B r^{K_0} tau^3. Here B/2 <= beta <= 2B; cu_x(p) is the logarithm of u_p, transported to x along the coordinate path; and the q_x are translates of one quadratic form q_x >= 0 which is the identity on colours.
 For y with finite support sum_x q_x(y) = <y, W y>, where W is a convolution on Z^4 with a real 6 x 6 matrix kernel; its symbol satisfies c_2 <= W(q) <= C_2, |d^alpha W(q)| <= C_2 for |alpha| <= 5, and W(0) is a multiple of the identity. (So 0 <= q_x(y) <= <y, W y> <= C_2 |y|^2. The condition on W(0) is used in Step 2 (a), and it cannot be dropped there: without it h has no limit at 0, and the sums over shifted grids differ by a constant of order one.)

In words: the fine theory is described from level zero upwards. u is a field of an explicit weakly coupled model P*, zeta is the noise from which the finer levels are drawn by local rules, and S is the logarithm of the likelihood ratio of the true law and this description, an exact sum of local terms. On the periodic cube it is almost constant. (S2) is an identity. (G1), (G2) speak about an explicit function at level zero. (C) is the only estimate on the fine theory, and it concerns one periodic cube alone.
(For d = 1 the data u = U, zeta = xi, phi = 0, f = the density of Wilson's action, B = beta_1, satisfy all of this trivially.)

**Theorem 7 (PROVED, an implication).** Fix c_1, c_2, C_2, K_0, K, put P_0 = 10K + 3, and fix P_2 >= P_0. For every integer m >= 1 and eta > 0 there is B_0 such that the following holds for all B >= B_0, all d >= 1 and all beta_d.
Suppose that s is even, L^{P_0} <= s <= L^{P_2}, and that there are cube data of side s, strength B and radius r <= L^K. Then for the thin side n = 2sd

  | Phi_+(n; m n; beta_d) - Phi_G(2sm) | <= eta,

where Phi_G is the Gaussian quantity in (2.2) with 2s in place of n. Moreover, on the box with the sides (2s, 2s, 2sm, 2sm) and the twist (1,0) the laws Q and pi differ by at most eta in total variation.

Phi_G(4n') <= 0.0030 for n' >= 2 (Remark 1 in Section 2.3). So (UV-tw) holds with m = 4. With Step 4 of Section 2.2:

**Corollary 7.1.** Let B >= B_0 and s be fixed, and let d_j -> infinity be refinements for which the data of Theorem 7 exist. In units of level zero the thin side is 2s. Then for ALL j and ALL base sides >= 8 s the flip-even gap is at least log(50/13)/(8 s), and Proposition 5 (ii) applies. For every eta in (0,1) let m(eta) be the integer of Lemma 2.1. There is B_0(eta) such that for B >= B_0(eta) the gap is at least (1 - eta) omega_{2s} for all base sides >= 2 s m(eta), hence also in the infinite-base state; here omega_{2s} = pi/(2s) up to a relative error O(s^{-2}). (Use Theorem 7 with m = m(eta), and Theorem 1 with a = (2 s m(eta), 2 s m(eta)). For base sides between 8 s and 2 s m(eta) only the first bound is proved.)

This is a statement at one fixed physical size, with two large directions, whose constants do not depend on the cutoff.

### 5.3 Proof of Theorem 7

*Plan.* On the twisted box the explicit model P* has isolated vacua and a spectral gap that is polynomial in s. By reflection positivity, events in a small region that are very unlikely on the cube X are very unlikely on the twisted box (Step 1). One such event is that S changes noticeably when the field is redrawn at one link. So the square root of dQ/dpi is almost invariant under all local moves, and a variance inequality for P*, in which powers of s may be lost, makes it almost constant (Steps 2 (f) and 5): Q and pi are close. The constant value of S is found under the explicit law (Step 3).

C and c are positive constants that depend only on the constants fixed in the theorem and on m; their values change. o(1) is meant for B -> infinity, uniformly in d. r and s are at most powers of L, and s >= L^3. So B^{-a} s^C = o(1) for all a, C > 0, and s^C absorbs powers of r and L. All boxes have sides in s Z, at most Cs.

**Step 1 (from the cube to larger boxes).** Let i be a direction and T_i Wilson's transfer operator of a box in this direction, divided by its largest eigenvalue (Section 2.1). It depends only on the cross-section; a twist in a plane that does not contain i belongs to the cross-section. Put M_i(N) = Tr T_i^{dN}, N the length in units of level zero. M_i(N) >= 1 decreases in N.
Let sig be 1 or the flip, which multiplies by -1 the links in a direction j that cross a hyperplane y_j = const in l_j Z. sig commutes with T_i (Section 2.1). The box of length N with the closing sig has the partition function M_i^sig(N) = Tr(T_i^{dN} sig) > 0, up to the power of the eigenvalue; for the flip it is the box with a twist in the plane (i,j).

**Lemma 7.2 (transfer).** Let 0 <= A <= 1 be a function of the links and seeds between the slices y_i = j_0 and y_i = j_0 + s/2, j_0 in Z. For a fixed cross-section let E_s be the mean in the box of length s with closing 1, and E_N^sig the mean in the box of length N >= s with closing sig. Then

  E_N^sig[A] <= (M_i(s)/M_i^sig(N)) (E_s[A])^{1/2}.     (5.2)

*Proof.* The seeds are independent of the field. Include them in the states: a state x is the list of the links and seeds of a slice y_i = j, j in Z, and one step is T = T_i^d x (projection onto the constants in the seeds); this does not change the traces. Let t = s/2, let K_n(x,y) be the kernel of T^n, and A(x,y) the conditional mean of A, given the states x and y in the two slices. A(x,y) is the same in both boxes, because given x and y the law of what lies between them does not depend on the rest. K_n is symmetric, and A(x,y)^2 <= A(x,y). So by the Cauchy-Schwarz inequality

  M_i^sig(N) E_N^sig[A] = int int A(x,y) K_t(x,y) K_{N-t}(y, sig x) dx dy <= (int int A K_t^2 dx dy)^{1/2} (int int K_{N-t}(y,x)^2 dx dy)^{1/2} = (M_i(s) E_s[A])^{1/2} M_i(2N - s)^{1/2},

and M_i(2N - s) <= M_i(s), as N >= s. []

(This is Lemma 207 of the draft. It uses only that the number M_i(s) is not too large.)

**Step 2 (level zero).** Let lap(q) = sum_mu 4 sin^2(q_mu/2), D(q) and d(q) the symbols of the lattice gradient and curl, Q(q) = d(q)* W(q) d(q) + D(q) D(q)* (4 x 4), h(q) = log det Q(q) - 4 log lap(q); h_0 and I are the means of h and log lap over the momentum torus. With kappa(beta) from Section 2 put

  b_X = log kappa(beta) - (3/2) h_0 - 3 I.

(a) *Sums over grids.* c lap <= Q <= C. For W = w.1 the eigenvalues of Q are w lap (three times) and lap, so h = 3 log w. As W(q) - W(0) = O(|q|), h is continuous at 0 and |d^alpha h| <= C |q|^{1-|alpha|} for 1 <= |alpha| <= 5. So its Fourier coefficients are O(|x|^{-5} (1 + log|x|)).
Let k run over a grid {k_mu in (2 pi Z + th_mu)/l_mu} modulo 2 pi, v = prod l_mu, with sides of bounded ratio. By Poisson summation sum_k h(k) = v h_0 + o(1), uniformly in th. (If k = 0 is a grid point, h(0) = 3 log w there.) For rho = s^{-K_1}, K_1 >= 20 fixed: sum_k log(lap(k) + rho) = v I + O(log s), uniformly in th.
Indeed log(y) = int_0^infinity (e^{-a} - e^{-ay}) da/a, and sum_k e^{-a lap(k)} = v sum_{j in Z^4} e^{i th.j} p_a(l j) with the heat kernel p_a >= 0 of Z^4. So the difference to v times the mean is at most int_0^infinity e^{-a rho} v sum_{j != 0} p_a(l j) da/a. By the Gaussian bound for p_a the sum (with v) is <= a e^{-cs} for a <= 1 and <= C s^4 a^{-2} e^{-c s^2/a} + e^{-cs} for 1 <= a <= s^2; for a >= s^2 it is at most sum_k e^{-a lap(k)} at th = 0, which is <= C. This gives O(log(1/rho)). The mean of log(lap + rho) differs from I by O(rho).

(b) *Twist in one plane.* Let V be the flat field of Section 2.2, Step 2, and tau_mu, D, L_0 = D*D, E_0 = ker D* as there (thin plane = the plane of the twist; its sides need not be equal; L_0 >= c s^{-2}). Let d_V be the curl with tau_mu in place of the shifts, W_V the operator W with tau, and Q_V = d_V* W_V d_V + D D*. In momentum space Q_V is the sum of Q(k) over the three colours and their shifted grids. It leaves E_0 and ran D invariant and is D D* on ran D, so det(d_V* W_V d_V on E_0) = det Q_V/det L_0. Claim:

  Z*(Lam) = (1 + o(1)) 2 kappa(beta)^v det(L_0) det(Q_V)^{-1/2} = (1 + o(1)) 2 exp(v (log kappa(beta) - (3/2) h_0)) / det L_0.     (5.3)

This is the proof of Proposition 2.2 with f_Lam in place of beta S_0. Part (i) there used only that the action bounds the squares of the plaquettes, which is (G1). In a tube around a vacuum, (G2) gives f_Lam(e^a V) = (beta/2) <a, d_V* W_V d_V a> + O(B v r^C |a|^3), because log u_p = (d_V a)_p + O(|a|^2) and V is a gauge transform of 1 near every point. Tube, volume and assembly are unchanged, and all errors are powers of s and r times B^{-1/2} L^C.
So Z* = 4 . (1/2) (2 pi^2)^{-3v} det(L_0)^{1/2} (2 pi/beta)^{9v/2} (det Q_V/det L_0)^{-1/2} (1 + o(1)). The second form follows from (a): log det Q_V = sum h + 4 log det L_0. By (a) again log det L_0 = 3 v I + O(log s), so log Z*(Lam) = b_X v + O(L).

(c) *The twisted trial law.* In the box of (b) let Y be a Gaussian su(2)-valued 1-form with covariance Q_V^{-1}, g independent Haar gauge transformations, V^h one of the four vacua with probability 1/4 each, all independent, and u = g.(e^{Y beta^{-1/2}} V^h). Let P_tr be the law of u restricted to |Y| <= s^8 (l^2 norm); its mass is 1 - o(1). Then dP_tr <= (1 + o(1)) dP*.
*Proof.* By Section 2.2, Step 3 (ii), e^{Y beta^{-1/2}} V^h = e^w.(e^a V^h) with (w,a) = F^{-1}(Y beta^{-1/2}), a in E_0, F(w,a) = a - Dw + O((|w|+|a|)^2). As g is Haar and independent of Y, g e^w is Haar and independent of a. The density of a is the integral over w of the Gaussian density at F(w,a) times |det DF|. Here (beta/2) <F, Q_V F> = (beta/2)(<a, d_V* W_V d_V a> + |L_0 w|^2) + o(1) and |det DF| = det(L_0)^{1/2} (1 + o(1)).
Extending the w-integral to all of su(2)^v gives for a at most (1 + o(1)) times the Gaussian density on E_0 with precision beta d_V* W_V d_V. In the coordinates (g,a) of the four tubes, P* has weight (1 + o(1))/4 on each and there the density (1 + o(1)) times the same Gaussian, by the computation in (b). []

(d) *The periodic cube, from above.* Z*(X) <= (Bs)^C exp(b_X v), v = s^4.
*Proof.* The fields with f_X >= 5 v L contribute at most e^{-5vL}, which is negligible because b_X >= -(9/2) L - C. For the others |1 - u_p| <= tau with tau^2 = C v L/B. Use the comb gauge of Proposition 2.2 (i): u = 1 on a tree, and g_mu are the values on the four links that close the axes through the origin. Let A(g) be the field that is g_mu on every link that crosses in direction mu and 1 elsewhere. Then u = e^Y A(g) with |Y| <= C s^2 tau for every link, Y = 0 on the tree and on the four axis links, and |g_mu g_nu - g_nu g_mu| <= C s^2 tau.
So there are commuting g^_mu, functions of g, with |g_mu - g^_mu| <= C s tau^{1/2}: let v_mu be the imaginary part of g_mu and v_1, say, the longest. If |v_1| <= s tau^{1/2} take g^_mu = +-1. Otherwise the components of v_nu orthogonal to v_1 are <= C s^2 tau/|v_1| <= C s tau^{1/2}; rotate g_nu onto the circle through g_1. Let A^ = A(g^), a flat field, and d^ its curl. Then log u_p = (d^ Y)_p + y_p + O(s^C tau^{3/2}), y_p = the logarithm of the plaquette of A(g),
and transport with u differs from transport with A^ by O(s^C tau^{1/2}). By (G2) f_X(u) = (beta/2) <d^Y + y, W^ (d^Y + y)> + O(B s^C tau^{5/2}), and the error is o(1). For fixed g integrate over the 3v - 3 links on which Y is free. The minimum of the quadratic form is >= 0, so

  Z*(X) <= (1 + o(1)) (2 pi^2)^{-3v+3} (2 pi/beta)^{(9v-9)/2} sup_{g^} det(H_{g^})^{-1/2} + e^{-5vL},     (5.4)

H = d^* W^ d^ restricted to the space N_0 of the 1-forms that vanish on the tree and the four axis links. It remains to show log det H >= 3 v h_0 + 6 v I - C log s, uniformly in the commuting quadruple g^.
 *From the tree gauge to a covariant gauge.* Let D^ be the gradient of A^, D_0 its restriction to functions with phi(0) = 0, and R Y = the four transported sums of Y along the axis cycles, so R R* = s, R D_0 = 0, and for forms that vanish on the tree R Y = 0 means that Y vanishes on the axis links. For every 1-form Y there is exactly one phi with phi(0) = 0 such that Y - D_0 phi vanishes on the tree, and this change of variables has determinant 1. Insert 1 = det(D_0* D_0) (2 pi)^{-3(v-1)/2} int e^{-|D_0*(Y - D_0 phi)|^2/2} dphi in the Gaussian integral over N_0. The result is

  det H = s^{12} det(Q_0 restricted to ker R) / det(D_0* D_0)^2,  Q_0 = d^* W^ d^ + D_0 D_0*.     (5.5)

 *Interlacing.* Let L^ = D^* D^ and Q^ = d^* W^ d^ + D^ D^*, the full operators, diagonal in momentum space with three shifted grids (phases 0, th, -th of the adjoint action of g^). D_0* D_0 is the compression of L^ to a subspace of codimension 3, so its i-th eigenvalue is at most the (i+3)-rd of L^, and log det(D_0* D_0) <= Tr log(L^ + rho) + C log s. Q^ - Q_0 >= 0 has rank <= 3, so the i-th eigenvalue of Q_0 on the subspace ker R (codimension 12) is at least the i-th of Q_0 and at least the (i-3)-rd of Q^.
 All eigenvalues of Q_0 on ker R are >= rho = s^{-K_1} (K_1 large enough): write Y = D_0 phi + Y' with Y' = 0 on the tree; R Y = 0 gives Y' in N_0; every Y'_l is a transported sum of at most C s^2 values of d^Y' = d^Y; and phi is controlled by D_0* D_0 phi = D_0* Y - D_0* Y' and sums along the tree. So log det(Q_0 on ker R) >= the sum over all eigenvalues e of Q^ of log max(e, rho), minus C log s. Only boundedly many e are below c s^{-2}, and Q(k) >= c lap(k). So this sum is >= sum_k [h(k) + 4 log(lap(k) + rho)] - C log s.
 With (a) and (5.5), log det H >= 3 v h_0 + (4 - 2) . 3 v I - C log s. Insert this in (5.4). []

(e) *The trial law on the cube.* On X let Y be the Gaussian with covariance Q(q)^{-1} for q != 0 and 1 for q = 0, on each colour, and u = g.e^{Y beta^{-1/2}} with independent Haar g. The law P_tr of u, restricted to |Y| <= s^8, satisfies dP_tr <= (Bs)^C exp(-b_X v) e^{-f_X} du <= (Bs)^C dP*, and P(|Y| > s^8) <= e^{-s}.
*Proof.* The second inequality is (d). For the first, the law of Y is invariant under constant rotations, so we may take g(0) = 1. Write e^{Y beta^{-1/2}} = e^w.e^a with w(0) = 0 and D* a = 0 (a contains the constants). The derivative of (w,a) -> log(e^w.e^a) at 0 is a - Dw, a bijection with inverse <= s^C, and as in Section 2.2, Step 3 (ii), the maps (w,a) -> log(e^w.e^a) and (g,a) -> g.e^a, g(0) = 1, are injective for |a|, |w| <= s^{-C}.
Let ta = det'(lap)/v for one colour. The matrix lap with row and column 0 deleted has the determinant ta, and lap^2 with row and column 0 deleted has the determinant v ta^2 (Cauchy-Binet; all cofactors of lap are equal). So du = (2 pi^2)^{-3v-1} ta^{3/2} (1 + o(1)) dg da. As in (c), dropping the Gaussian weight of the constants, the density of a is at most (1 + o(1)) (beta/2 pi)^{(9v+3)/2} det(Q_X)^{1/2} ta^{3/2} (v ta^2)^{-3/2} e^{-(beta/2) <da, W da>}.
Divide, and use det Q_X = prod_{q != 0} (e^{h(q)} lap(q)^4)^3, (a), and f_X(e^a) = (beta/2) <da, W da> + o(1): the density is at most (Bs)^C kappa(beta)^{-v} exp((3/2) v h_0 + 3 v I) e^{-f_X}. []

(f) *Local moves and a variance inequality.* Let Lam be a box as in (b), with the twist in the plane (1,2), and pi = P* x dzeta on it. Three kinds of *moves* lead from x_0 = (u, zeta) to a random x_1:
 at a link l, u_l is drawn again from its conditional law under P* given the other links; at a site x, the gauge rotation at x by an independent Haar distributed element is applied to u; at a site x, zeta_x is drawn again.
Each of them is reversible with respect to pi. For psi in L^2(pi) let Dir(psi) be the sum over all 6v moves of E|psi(x_0) - psi(x_1)|^2, where x_0 has the law pi. Let tau = s^2 (C_3 L/B)^{1/2}, and let G be the set of the fields with |1 - u_p| <= tau for all plaquettes p. If C_3 is large, P*(G^c) <= e^{-s}, by (G1) and (5.3).

**Lemma 7.3.** Let psi in L^2(pi) be invariant under the flips of the 3-links on a hyperplane y_3 = const and of the 4-links on a hyperplane y_4 = const. Then there is a number c_psi with

  int 1_G |psi - c_psi|^2 dpi <= s^C ( Dir(psi) + int 1_{G^c} psi^2 dpi + e^{-c L^2} int psi^2 dpi ).     (5.6)

*Proof.* *Coordinates.* Let T be the comb tree of Section 2.2, Step 3 (i): v - 1 links, none of them crossing. Let N_T be the space of the su(2)-valued functions y on the 3v + 1 links outside T, with the l^2 norm, V = V^{(1,1)}, and e^y V the field with the values e^{y_l} V_l outside T and 1 on T.
Let H be the operator of the quadratic form <d_V y, W_V d_V y> on N_T, and (t om)_l = om - V_l om V_l^{-1} for om in su(2), l outside T. Up to the sign t om is the covariant gradient D om of the constant function om. So H t = 0. t om vanishes except on the links that cross in the directions 1 and 2, hence c s^3 |om|^2 <= |t om|^2 <= C s^3 |om|^2.
On the complement of ran t, H >= s^{-C}: write y = D phi + a with D* a = 0. Then <y, H y> >= c_2 |d_V a|^2 = c_2 <a, L_0 a> >= c s^{-2} |a|^2. On T we have D phi = -a, so phi differs from phi(0) by at most s^C |a|, and y + t phi(0) = a + D(phi - phi(0)) is at most s^C |a|. If y is orthogonal to ran t, then |y| <= |y + t phi(0)|.
Let P_t be the projection onto ran t, kap = s^{-K_2}, H' = H + kap P_t, and gam the centred Gaussian law on N_T with covariance (beta H')^{-1}. Under gam the parts P_t y and y_o = (1 - P_t) y are independent. Let

  Y = { |P_t y| <= L (beta kap)^{-1/2},  |y_o| <= s^{K_3} B^{-1/2} },   Y_0 = the same set with both bounds divided by C_4.

K_3, C_4 and K_2 are large and are chosen in this order, with K_2 > 2K_3 + 10. Then gam(Y^c) and gam(Y_0^c) are <= e^{-c L^2}. On Y we have |y| <= s^C B^{-1/2}; so by (G2) f_Lam(e^y V) = (beta/2) <y, H y> + o(1), and the density of the Haar measure in the coordinates y is constant up to a factor 1 + o(1).

 *(i) The law of g.(e^y V).* Let Phat be the product of the Haar measure on SU(2)^v (variable g), gam and dzeta. Claim: the image of 1_Y(y) Phat under (g, y, zeta) -> (g.(e^y V), zeta) has a density with respect to pi which is <= 4 + o(1) everywhere, and >= 4 - o(1) on G_V, the set of the fields in G that belong to the vacuum V. On G_V the image of 1_{Y minus Y_0}(y) Phat has a density <= e^{-c L^2}.
 (By Section 2.2, Step 3 (i), G is the disjoint union of four sets, one for each vacuum V^h; the flips permute them; and the u in G_V are of the form g.(e^y V) with |y| <= C s^4 tau.)
 P* is the image of (Haar measure) x e^{-f_Lam(w)} dw/Z*(Lam) under (g, w) -> g.w, where w runs over the fields that are 1 on T, and the second factor is invariant under constant rotations w -> c.w. Let om_0(e^y V) = 1_Y(y) exp(-(beta kap/2) |P_t y|^2), om_0 = 0 at all other w, and om(w) = int om_0(c.w) dc over c in SU(2). Then for F >= 0 and a constant A_1

  int 1_Y(y) F(g.(e^y V)) dPhat = (1 + o(1)) A_1 int int F(g.w) om_0(w) e^{-f_Lam(w)} dw dg = (1 + o(1)) A_1 int int F(g.w) om(w) e^{-f_Lam(w)} dw dg;

 for the last step replace (g, w) by (g c^{-1}, c.w) and average over c. So the density is A_1 Z*(Lam) om(w) at u = g.w, up to a factor 1 + o(1).
 Let om(w) be nonzero. Since om(c.w) = om(w), we may assume w = e^{y'} V with y' in Y. If also c.w = e^y V with y in Y, then c commutes with i and j up to s^C B^{-1/2}. So c = +-e^x with |x| <= s^C B^{-1/2}, and y = y' + t x + O(s^C B^{-1}); the last term changes beta kap |P_t y|^2 only by o(1). Therefore om(w) <= (1 + o(1)) om_1 with om_1 = (1/pi^2) int exp(-(beta kap/2) |t x|^2) dx, x in R^3.
 If g.w is in G_V, we may take |y'| <= C s^4 tau. This is far below the bounds in Y_0, so y is in Y_0 as soon as |P_t y| <= L (beta kap)^{-1/2}/C_4. Hence om(w) >= (1 - o(1)) om_1, and the part of the integral that comes from Y minus Y_0 is <= e^{-c L^2} om_1.
 The support of om lies near the vacuum V and has three disjoint copies under the flips, so its P*-measure is at most 1/4, while P*(G_V) = P*(G)/4 = 1/4 - o(1). The total mass Phat(Y) is 1 - o(1). So A_1 Z*(Lam) om_1 = 4 + o(1), and the claim follows.

 *(ii) One link.* For l outside T let y^l be y with the component y_l drawn again from its conditional law under gam. Claim: if y is in Y_0, then y^l is in Y except with probability e^{-s}; if y and y^l are in Y, then the density of this conditional law at the new value is at most 1 + o(1) times the density, in the same coordinate, of the value that the move at l gives to u = g.(e^y V).
 First part: y^l - y is the sum of -(H'_ll)^{-1} (H' y)_l and of a centred Gaussian variable with covariance (beta H'_ll)^{-1}, where 6 c_2 <= H'_ll <= C and |(H' y)_l| <= C |y_o| + kap |P_t y|. So |y^l - y| <= (C/C_4 + 1/4) s^{K_3} B^{-1/2} except with probability e^{-s}, and this is far below L (beta kap)^{-1/2}.
 Second part: let R = s^{K_3 + 1} B^{-1/2}. If y and y^l are in Y, then |y^l - y| <= R/2, because |P_t y'| <= C s^{-3/2} |y'| for y' supported on l. Let y' differ from y only at l, by at most R. Then beta kap |P_t y'|^2 differs from beta kap |P_t y|^2 by at most 3 beta kap L (beta kap)^{-1/2} R = o(1), and f_Lam(e^{y'} V) = (beta/2) <y', H y'> + o(1). So up to normalisation and factors 1 + o(1) both densities are exp(-(beta/2) <y', H y'>) there.
 The integral of the first one over all y'_l is at least the part with |y' - y| <= R. That of the second one is at most 1 + o(1) times the same part, plus the contribution of the values with |y' - y| > R. There a plaquette p at l has |1 - u_p| >= c R, because |1 - u_p| <= C s^{K_3} B^{-1/2} at y; so f_Lam >= c s^{2K_3 + 2}, and this contribution is negligible, since the first part is at least c beta^{-3/2} exp(-C s^{2K_3}).

 *(iii) A variance inequality for gam.* For F in L^2(gam), Var F <= (|H'|/lambda_min(H')) sum_{l outside T} E Var_l F <= s^C sum_l E Var_l F, where Var_l is the variance under the conditional law of y_l given the other components.
 Proof: let q_l be the orthogonal projection, in the space of the linear functions of y, onto those that do not depend on y_l. The conditional expectation given the other components acts on the n-th Hermite chaos, the symmetric tensors of order n, as the n-th tensor power of q_l, and 1 - q_l^{(x) n} >= (1 - q_l) (x) 1 (x) ... (x) 1. So it is enough to have sum_l (1 - q_l) >= lam on the linear functions, with lam = lambda_min(H')/|H'|.
 For F = <b, y>, sum_l E Var_l F = sum_l <b_l, (beta H'_ll)^{-1} b_l> >= |b|^2/(beta |H'|), and Var F = <b, (beta H')^{-1} b> <= |b|^2/(beta lambda_min(H')).

 *(iv) Conclusion.* Let F(g, y, zeta) = 1_Y(y) psi(g.(e^y V), zeta) and c_psi = int F dPhat. The variance on a product space is at most the sum, over the factors, of the mean variance in one factor. With (iii)

  int |F - c_psi|^2 dPhat <= sum_x E Var_{g(x)} F + sum_x E Var_{zeta_x} F + s^C sum_{l outside T} E Var_l F.

 To draw g(x) again is the gauge move at x. So by (i) the first two sums are at most 3 Dir(psi). In E Var_l F = (1/2) E|F(y) - F(y^l)|^2, the part where y and y^l are both in Y is, by (ii) and (i), at most 3 times the contribution of the move at l to Dir(psi). The part where exactly one of them is in Y is int 1_Y(y) 1(y^l not in Y) psi^2 dPhat. By (ii) and (i) this is at most e^{-s} int 1_Y psi^2 dPhat + int 1_{Y minus Y_0} psi^2 dPhat <= e^{-c L^2} int psi^2 dpi + 5 int 1_{G^c} psi^2 dpi, because the fields near V which are not in G_V are not in G.
 On the other side, int |F - c_psi|^2 dPhat >= int 1_Y |psi - c_psi|^2 dPhat >= 3 int 1_{G_V} |psi - c_psi|^2 dpi. The flips carry G_V to the other three parts of G. []

**Step 3 (the value of S on a twisted box).** Let Lam be a box with sides in s Z, at most Cs, with a twist in one plane. Then S = c_X v + o(1) except on a set of pi-measure o(1), and log Z(Lam) >= c_X v + log Z*(Lam) - o(1).

*Proof.* The second statement follows from the first, because (5.1) has total mass 1, that is, Z(Lam)/Z*(Lam) = int e^S dpi. For the first statement let u have the trial law of (c) (without the restriction on Y) and let the seeds zeta be independent. By (c) this law differs from pi by o(1) in total variation. The four vacua V^h differ on Z^4 by central gauge transformations, so by (S1) we may take V^h = V.
 *The start.* By (e) and (C) the statement holds on X: with u = g.e^{Y_X beta^{-1/2}} and independent seeds, |S(X) - c_X s^4| <= B^{-1/4} except with probability eps_1 <= e^{-L^2/2}. Let Lam^ be the periodic box with the sides 4 l_mu, v^ = 256 v. Repeat the experiment on X periodically on Lam^. The sum is then (v^/s^4) S(X).
 *The end.* On Z^4 the lift of V is h~.1 with h~ : Z^4 -> {+-1, +-i, +-j, +-k}, h~(0) = 1, and h~ is periodic on Lam^ (i^4 = 1). The lift of g.(e^{Y beta^{-1/2}} V) is (g h~).e^{Y^ beta^{-1/2}} with Y^(x,mu) = Ad(h~(x)^{-1}) Y(x,mu), g and Y continued periodically. With the seeds of Lam, continued periodically, the sum over Lam^ is 256 S(Lam), by (S1). So it is enough to go from the start to the end on Lam^ and to bound the change.
 *Path.* Let e_x = (gauge variable at x, seed at x). First replace, site by site, the periodic e_x of the start by independent ones. Then replace the Gaussian field Y_X (continued periodically) by Y^, independent of it: Y^{(j)} = cos(al_j) Y_X + sin(al_j) Y^, al_j = j pi/(2s), j = 0..s, and in each step change one real coordinate after the other. Finally replace the independent e_x, site by site, by the e_x = (g(x) h~(x), seed) of the end; g and the seeds of the end are independent of everything used before, Y^ included. There are at most s^C replacements.
 *One replacement* at x changes the sum only by terms with centres at distance <= r + 1 from x. The change is a function of the variables at distance <= 3r + 3 from x (the *patch*), it is the same function as on X, because the phi are s-periodic, and the patch has pairwise different sites modulo s Z^4.
 - Replacing e_x: on the patch the old and the new e's are independent with the right law, both at the start (the patch injects into X) and at the end (it injects into Lam, and g h~ is Haar if g is). Compare with X, where e_x is replaced by an independent copy: there the change is <= 2B^{-1/4} except with probability 2 eps_1. If the Gaussian on the patch is Y_X, the laws are equal; at the end, where it is Y^, use the next item.
 - The Gaussian on the patch: let C_0 be the covariance of Y_X there and C_1 that of any of the intermediate fields. Then C_0 >= c, since Q_X <= C, and the entries of C_1 - C_0 are O(r/s + s^{-2}). Indeed Y_X and Y^ have on the patch the covariances v^{-1} sum_k Q(k)^{-1} e^{ik.(x-y)} over their grids (in every colour, since h~ makes Y^ quasi-periodic on Z^4), and both sums differ from the integral over the momentum torus by O(r/s):
 cells with |k| >= C/s contribute (C/s) int (|k|^{-3} + r |k|^{-2}) d^4k, the boundedly many others O(s^{-2}). And the angles in one patch differ by at most pi/(2s). There are at most C r^4 coordinates, and s >= L^{10K+3}; so the Hilbert-Schmidt norm of C_0^{-1/2} (C_1 - C_0) C_0^{-1/2} is o(1). For two centred Gaussian laws with this norm at most 1/2, E_0[(dP_1/dP_0)^2] = prod (1 - (v_i - 1)^2)^{-1/2} <= 2, v_i the eigenvalues of C_0^{-1/2} C_1 C_0^{-1/2}. So P_1(G) <= 2 P_0(G)^{1/2} for every event G.
 - Replacing one real coordinate of Y: insert between the old and the new value an independent N(0,1) variable, used only for this comparison. On X, let Y_X' be Y_X with this coordinate replaced by an independent N(0,1) variable. Given the others the old coordinate is N(m, s_1^2) with c <= s_1^2 <= C and Var(m) <= C, so the quotient of the two laws has a bounded p-th moment for some p > 1, and P(Y_X' in G) <= C P(Y_X in G)^c. So on X the change is at most 2B^{-1/4} except with probability C eps_1^c. By the previous item the same holds, with other constants, for the intermediate fields, for the old and for the new value.
 So all replacements together change the sum by at most s^C B^{-1/4} = o(1), except with probability s^C eps_1^c = o(1). []

**Step 4 (free energies and traces).** (a) For every untwisted box Lam with sides in s Z, at most Cs: |log Z(Lam) - (c_X + b_X) v| <= C L.
(b) M_i(s) <= B^C for every direction i and every cross-section with sides in s Z, at most Cs, without twist or with a twist in one plane.

*Proof.* (a) (5.1) and (C) give Z*(X)/Z(X) = int e^{-S} dQ >= (1/2) exp(-c_X s^4 - 1), so by (d) log Z(X) <= (c_X + b_X) s^4 + C L. For a fixed cross-section (Tr T_i^N)^{1/N} decreases in N. So v^{-1} log Z(Lam) decreases in every side, and log Z(Lam) <= (v/s^4) log Z(X).
From below, Z(Lam) >= Z^{tw}(Lam) for a twist in one plane, because Z^{tw} = Tr(T_i^{l_i d} sig) for a direction i in this plane; use Step 3 and Step 2 (b).
(b) As M_i(2s) <= M_i(s), log M_i(s) <= 2 log M_i(s) - log M_i(2s) = 2 log Z(l_i = s) - log Z(l_i = 2s). Bound the first term by (a) (Z^{tw} <= Z if there is a twist), and the second from below by (a), or by Step 3 and Step 2 (b) if there is a twist. The volume terms cancel. []

**Step 5 (the twisted boxes).** Let 2 <= k <= C be an integer and Lam the box with sides (2s, 2s, ks, ks). Then, with the twist (1,0) on Lam,

  ||Q - pi||_TV <= s^C B^{-1/4},     (5.7)
  log Z^{10}(Lam) = c_X v + log Z*^{10}(Lam) + o(1),   Z^{11}(Lam) <= e^{-c L^2} Z^{10}(Lam).     (5.8)

*Proof.* *On the cube X.* By (5.1) and (C), 1 >= Q(|S - c_X s^4| <= B^{-1/4}) >= (1 - e^{-L^2}) (Z*(X)/Z(X)) exp(c_X s^4 - B^{-1/4}). So dQ/dpi <= 2 on this set, and for every event E on X

  Q(E) <= 2 pi(E) + e^{-L^2}.     (5.9)

 - For every plaquette p, Q(|1 - u_p| > tau) <= 3 e^{-L^2}. Indeed on this event f_X >= c_1 B tau^2 >= 5 s^4 L, and P*(f_X >= 5 s^4 L) <= e^{-5 s^4 L}/Z*(X) <= e^{-s}, because Z*(X) >= (Bs)^{-C} exp(b_X s^4) by (e) and b_X >= -(9/2) L - C.
 - Let x_0 have the law Q and let x_1 arise from it by a move (defined on X as in Step 2 (f)). Then |S(x_1) - S(x_0)| <= 2 B^{-1/4} except with probability 4 e^{-L^2}. Indeed pi is invariant under the move, so (5.9) holds for the law of x_1 too; use it for the event |S - c_X s^4| > B^{-1/4}, and (C) for x_0.

 *Transfer.* The conditional probability of either event, given (U, xi), is a function 0 <= A <= 1 of the links and seeds in a cube of side at most 8r + 8 < s/2 - 1, and it is the same function on all boxes: a move changes only the phi_x at distance <= r + 1 from its place, and it uses only the f_x at such distances. (The hyperplanes at which the signs of a twist sit can be moved away from the cube by a central gauge transformation, and A does not change under these.) The box Lam with the twist (1,0) arises from X in four steps,

  (s,s,s,s) -> (s,s,ks,s) -> (s,s,ks,ks) -> (s,2s,ks,ks) -> (2s,2s,ks,ks),

 the last one with the flip of the 2-links. Use (5.2) each time. M_i(s) <= B^C by Step 4 (b), and M_i(N) >= 1; in the last step M_1^sig(2s) >= Z^{10}(Lam)/Z^{00}(Lam) >= B^{-C} by Step 3, Step 4 (a) and Step 2 (b). So a mean <= 4 e^{-L^2} on X becomes a mean <= B^C e^{-L^2/16} on Lam. Hence for the law Q on Lam

  Q(G^c) <= e^{-c L^2},  and every move changes S by more than 2 B^{-1/4} with probability <= e^{-c L^2}.     (5.10)

 *The square root of the density.* On Lam let psi = (dQ/dpi)^{1/2} = (Z*/Z)^{1/2} e^{S/2}, so int psi^2 dpi = 1. The flips of the 3-links and 4-links on a hyperplane are central gauge transformations on Z^4, so they leave pi and psi invariant. For a move, by reversibility,

  E|psi(x_0) - psi(x_1)|^2 = 2 E[(psi(x_0) - psi(x_1))^2; psi(x_1) < psi(x_0)] = 2 E_Q[(1 - e^{(S(x_1) - S(x_0))/2})^2; S(x_1) < S(x_0)] <= 2 (B^{-1/2} + e^{-c L^2}),

 where x_0 has the law pi in the first two terms and the law Q in the third, and (5.10) was used. So Dir(psi) <= s^C B^{-1/2}, and by Lemma 7.3 and (5.10) int 1_G |psi - c_psi|^2 dpi <= s^C B^{-1/2}. As int 1_G psi^2 dpi = Q(G) and pi(G) are 1 - O(e^{-c L^2}), it follows that |c_psi - 1| <= s^C B^{-1/4}. Hence ||Q - pi||_TV = (1/2) int |psi^2 - 1| dpi <= s^C B^{-1/4}, which is (5.7).
 So (Z*/Z) e^S = 1 + o(1) except on a set of small pi-measure. By Step 3, S = c_X v + o(1) except on such a set. This gives the first half of (5.8).

 *Second twist.* By Section 2.2, Step 3 (i), every field u on Lam with the twist (1,1) has a plaquette with |1 - u_p| >= c s^{-2} > tau. The same transfer without the step in direction 4 shows that |1 - u_p| > tau has probability <= e^{-c L^2} on the box (2s,2s,ks,s) with the twist (1,0). Now use (5.2) in direction 4 with N = ks, where the cross-section has the twist in the plane (1,2) and sig is the flip of the 3-links. Summing over the plaquettes, 1 <= 6v B^C e^{-c L^2}/M_4^sig(ks). So Z^{11}(Lam)/Z^{10}(Lam) = M_4^sig(ks)/M_4(ks) <= M_4^sig(ks) <= e^{-c L^2}. []

**Step 6 (end).** By (5.8) and (5.3), log Z_+(Lam) = log((Z^{10} + Z^{11})/2) = v (c_X + log kappa(beta) - (3/2) h_0) - log det L_0(Lam) + o(1) for the boxes with k = 2m and k = 4m. The first term is a constant times the volume; it cancels in Phi_+ = 4 log Z_+(k = 2m) - log Z_+(k = 4m). What remains is Phi_G(2sm) + o(1), with thin side 2s in (2.2). The last statement of the theorem is (5.7) for k = 2m. []

**Remark (a growing base; PROVED, used only in B.14).** (5.7), (5.10) and the bound Z^{11}(Lam) <= e^{-c L^2} Z^{10}(Lam) hold for all integers 2 <= k <= L^{1/4}, with constants c, C that do not depend on k. Moreover the law of u = u(U, xi) on Lam with the twist (1,0) differs from the trial law of Step 2 (c) by at most s^C B^{-1/4} in total variation.
*Proof.* The proof is the same. The volumes are at most 4 k^2 s^4 <= s^5. In several places a constant C becomes C k^C, which is absorbed in s^C: the bound for the sides, the upper bound for |t om|^2 and the numbers C s^4 tau in Step 2 (f), the constants in Proposition 2.2. Besides, these are the places where something changes.
 - *Step 2 (a).* The first sum over the grid is v h_0 + O(k^2 s^{-1} log s). In the second one v times the sum of the heat kernels is at most C k^2 s^4 a^{-2} e^{-c s^2/a} + e^{-cs} for 1 <= a <= s^2, and at most C (1 + k^2 s^2/a) for a >= s^2; so its error is O(log s + k^2), and in (b) log Z*(Lam) = b_X v + O(L + k^2). The bound L_0 >= c s^{-2} comes from the thin plane and does not change. The errors o(1) in the first formula of (5.3) and in (c) are at most s^C B^{-1/2} + e^{-s}; this gives the last statement, with (5.7).
 - *Step 2 (f).* tau gets the factor k. Then P*(G^c) <= e^{-s} remains true.
 - *Step 3.* In the comparison of C_1 and C_0 there are now up to C k^2 momenta with |q| < C/s, each with the weight 1/v; their contribution is still O(s^{-2}).
 - *Step 4.* For the boxes and cross-sections that occur in Step 5 |log Z(Lam) - (c_X + b_X) v| <= C L k^2 and M_i(s) <= e^{C L k^2}.
 - *Step 5.* The factors B^C that come from (5.2) become e^{C L k^2}. They multiply e^{-L^2/16}, and k^2 <= L^{1/2}. A field with the twist (1,1) has a plaquette with |1 - u_p| >= c (ks)^{-2}, which is larger than tau. []

*Checks.* The identity (5.5), the determinant v ta^2 and the uniformity in th of the sums in (a) were tested on small tori (script `work/scripts/check_thm7_level0.py`): (5.5) for one colour with random phases, W = 1 and W = 1 + alpha lap, to 10 digits. The inequality (5.2) was tested exactly on random finite chains, with and without a flip, also for the functions A that are worst for the quotient of the two laws (script `work/scripts/check_transfer.c`): 624 000 cases, no violation, and equality occurs.
The relation A_1 Z*(Lam) om_1 = 4 in Step 2 (f), combined with (5.3), becomes the exact identity det(H on the complement of ran t) det(L_0)^2 = det(t* t) det(Q_V). It holds to 10^{-12} in 8 cases (7 shapes of twisted boxes up to 4^4), for every colour, with W = 1 and W != 1 (script `work/scripts/check_tree_gauge.c`). This is an independent test of (5.3), prefactor included. The smallest eigenvalue of H on the complement of ran t is 0.14 on 2^4 and 0.008 on 4^4.

### 5.4 Where the hypotheses come from, credit, and limits

1. *Status of the hypotheses.* Theorem 8 in Appendix B: for SU(2) and the lattice theories of OpenAI's November release, cube data exist for EVERY number of refinement steps, with the same constants. Its input is the internal theorem of the release, written out there as Theorem R (CITED: proved in Lean according to its authors; neither I nor a referee ran it), and one remark on its source, which concerns the least period of a calendar (READ OFF). The calendars are those of Lemma B.0.
   So Corollary 7.1 is PROVED given cube data, and for the trajectories of the release it is Corollary 8.1, PROVED from these two inputs.
   The scheme is that of the draft. Its Lemma 1094 (section 631) compares two laws on the whole history (the fields on all levels with their tags): the one that the fine theory produces by blocking, and the one that is drawn from the explicit model at level zero by local reverse rules. The quotient is the exponential of an exact sum S of local terms, and on the periodic cube S is almost constant. The draft claims this for every compact simple group; behind it stand its sections 62 to 67, 77, 129, 611, 621, 625 and 635. In round 8 a fresh subagent went through Lemma 1094 and what stands behind it, for ordinary boxes. No step failed; one estimate was used and stated nowhere.
   Three things that Theorem 7 needs are not in the draft or only in a weaker form: boxes with a twist (only for SU(n), and only in law), rules that commute with central gauge transformations, and the seeds zeta as local functions of (U, xi). Up to round 13 this file cited the draft for all of them, which was too much. Appendix B proves everything that is needed and does not use the draft's proofs.
2. *Central gauge transformations* are used in the lift to Lam^ in Step 3 and in Step 5. The draft has the invariance of the reverse description only in law and repairs this by a coupling on the cover (Lemmas 1126, 1127). In Appendix B the rules themselves are chosen equivariant, part (d) of the proof of Theorem 8. Then (S1) holds as stated, and the lift is immediate.
3. *Credit.* Due to the draft: the two-way sampling with an exactly additive log likelihood; the transfer lemma (its Lemma 207); the comparison of two laws by a variance inequality for the square root of the density, in its Lemma 1088, where gradients and the smoothness of the release's densities are used and the holonomies are held fixed; the path of local replacements with a Gaussian trial law (Lemma 1098); the lift to a cover (Lemma 1127).
   Different here: the separation from the construction; the observation that on the twisted box, where no holonomies are left, local moves and the transfer lemma alone give the full law and with it the partition function, so that only one cube is needed. The draft transfers the sum S itself from the cube, by loops of four bridges and a mixed difference, with a second cube and a chain of lemmas on lengthening, closing and cutting (Theorems 313, 316, Lemmas 1095, 1113, 1118, 1128); the versions of this file up to round 12 did the same.
   Also different: the trace bound from monotone densities (Step 4); the trial law through the tube of Section 2; (5.5) in place of a cutoff argument; one real coordinate compared by a one-dimensional quotient; and the use of Theorem 1 at the end.
4. *U(1).* For U(1) a twisted plane has no flat field, and an untwisted one has a continuum of them. Step 2 (b) fails: there is no isolated vacuum, L_0 has a kernel, and Phi_+ is not small. Lemma 7.3 fails with it. Step 1 makes no difference between the groups. (For U(1) the trivial data at d = 1 satisfy the hypotheses, so the theorem must use the group, and it does so in Step 2.)
5. *What it does not do.* B_0 is not computed, and the thin side is small in physical units: the running coupling at the thin scale has to be weak. By Remark 3 of Section 2.3 a gap at small s is no evidence for a gap at large s. The crux is not touched. For the trajectories of the release a continuum limit with a gap exists for the blocked fields (Corollary 8.2 in Section B.11, with the size of the gap in Corollaries 8.3 and 8.4, PROVED from the same two inputs as Theorem 8, with one clause on the kernels that is part of Theorem R but is not used for Theorem 8). The limit is unique (Corollary 9.1 in Section B.12, which uses in addition that the blocked fields converge on the periodic cube). Theorem 10 in Section B.13 treats the renormalised local fields, along subsequences. Theorem 11 in Section B.14 finds the two-point function of tr F^2 at distances of the order s, and with it the energy of the lightest state that this field creates.
6. *T5.* For s -> infinity, that is, for the isotropic theory, the fixed threshold 1/50 gives only the rate m_1 = log(50/13)/(m s), which tends to 0. For T5 (for all large cutoffs) it would be enough to have one m_0 > 0 and, for every s >= s_0, an m with m_0 m s >= 1.35 and limsup_j 13 Phi_+(n_j; m n_j; beta_j) < e^{-m_0 m s}; the condition m_0 m s >= 1.35 keeps Phi_+ below the threshold 1/50.
   This asks for more than T5 itself, because Phi_+ is a trace and a gap does not bound it uniformly in the cutoff. By your third test it is not progress, and I do not count it.

### 5.5 The centre-neutral sector: two gluons

Corollary 7.1 bounds the whole flip-even spectrum. The lowest excitation in it is one gluon, and one gluon carries the charge of a centre symmetry of the thin torus. This section treats the states without such a charge. Their gap is asymptotically twice as large. The lower bound is uniform in the cutoff and in the base, for base sides >= 4sm (Corollary 7.6 (a)). The upper bound is proved, for all cutoffs, at one base size (Corollary 7.6 (b)) and, for the lattice theories of Appendix B, in the infinite base (end of the proof of Corollary 8.4). (The question is Misumi's: arXiv:2612.00849 proves both limits for a fixed lattice torus and conjectures them for the continuum theory. The comparison is in Section B.11, after Corollary 8.4.)

*Thin flips.* In the setting of Section 2 let C_1 (C_2) multiply all links U_1 (U_2) of a slice x_3 = const that cross from x_1 = n-1 to 0 (from x_2 = n-1 to 0) by -1. C_1, C_2 and C commute with each other and with K, V, P, hence with T_3. Their squares are 1, and they map positive functions to positive functions, so C_1 Omega = C_2 Omega = Omega. A gauge-invariant flip-even vector is *neutral* if C_1 = C_2 = 1 on it. ("Flip-even" is needed: on a finite base there is a flip-odd state with C_1 = C_2 = 1 which is almost degenerate with the vacuum, by the second half of (5.14).) The flip-even gauge-invariant sector is the sum of the neutral sector, which contains Omega, and of three charged sectors, on which C_1^a C_2^b = chi(a,b) with a character chi != 1 of (Z/2)^2. For g = (a,b) in {0,1}^2 and k in {0,1} put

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

These are among the twists allowed in (S2). (In Appendix B the rules are local and commute with signs that are constant on cells; which twist the box has plays no role there.) Let w_g = 1, j, i, k for g = (0,0), (1,0), (0,1), (1,1). It commutes with i if a = 0 and anticommutes with i if a = 1; the same for j and b. Let V^g be the field of twist (1,a,b,0) that has, on the links of the box, the value i, j, w_g on those that cross in the directions 1, 2, 3, and 1 elsewhere. It is flat. Let tau_mu^g and L_0^g be its covariant shifts and its Laplacian, as in Section 2.2, Step 2; V^{(0,0)} = V.

**Proposition 7.5 (PROVED, an implication).** Make the assumptions of Theorem 7, let k_3, k_4 be integers with 2 <= k_3, k_4 <= k_max, and let Lam be the box with the sides (2s, 2s, k_3 s, k_4 s). Then for every g, with o(1) for B -> infinity uniformly in d (k_max is fixed),

  Z^{g,0}(Lam) = (1 + o(1)) 2 exp(v (c_X + log kappa(beta) - (3/2) h_0)) / det L_0^g(Lam),   Z^{g,1}(Lam) <= e^{-c L^2} Z^{g,0}(Lam).     (5.14)

*Proof.* For g = (0,0) and k_3 = k_4 this is (5.8) together with (5.3). The proof in Section 5.3 works for all g. These are the places where the twist enters.
 - *Step 1.* sig may be a product of flips in several directions j != i. It commutes with T_i and preserves the measure, and sig^2 = 1; the proof of Lemma 7.2 uses nothing else.
 - *Step 2 (b), (c).* In part (i) of the proof of Proposition 2.2, g_1 and g_2 are brought near i and j as before. g_3 commutes or anticommutes with them up to C e, exactly as w_g does. So w_g^{-1} g_3 almost commutes with i and j, and g_3 is near w_g or -w_g. g_4 is near 1 or -1, and for k = 1 this contradicts |g_3 g_4 + g_4 g_3| <= e. So for k = 0 there are again four vacua, V^g and its images under the flips of the 3-links and of the 4-links (they still differ by central gauge transformations of Z^4 that are constant on cells), each with the stabiliser {1,-1}; the paths of the comb do not meet the plaquettes at which the signs of the new twists sit; for k = 1 every field has a plaquette with |1 - u_p| >= c s^{-2}. The tau_mu^g commute, and L_0^g >= c s^{-2} already because of the directions 1 and 2. The sums in (a) are uniform in the shifts of the grids. So (5.3) and (c) hold with L_0^g in place of L_0.
 - *Step 2 (f).* t om is now also nonzero on links that cross in direction 3. The bounds c s^3 |om|^2 <= |t om|^2 <= C s^3 |om|^2 remain true, and in part (i) of the proof c still commutes with i and j up to small errors. The rest of the proof of Lemma 7.3 does not see the direction 3.
 - *Step 3.* The lift of V^g to Z^4 has values in {+-1, +-i, +-j, +-k} and no curvature. So it is h~.1 with h~ in this group, h~(0) = 1. It has the periods 2 l_mu; so h~(x + 2 l_mu e_mu) = h~(x) c_mu, where c_mu is up to a sign the square of a holonomy, that is 1 or -1, and h~ has the periods 4 l_mu. The rest is unchanged.
 - *Step 4 (b)* is needed also for i = 4 and the cross-section (2s, 2s, k_3 s) with the twists (12), (13), (23). The proof is the same: Z^{tw} <= Z, because one can insert the flips one after the other, and the lower bound comes from Steps 3 and 2 (b), for the box with l_4 = 2s.
 - *Step 5.* The transfers are now (s,s,s,s) -> (s,s,s,k_4 s) -> (s,2s,s,k_4 s) -> (2s,2s,s,k_4 s) -> (2s,2s,k_3 s,k_4 s), the third with the flip of the 2-links, the last one with sig = C_1^a C_2^b. In the third one M_1^sig(2s) is bounded from below as before, now on the box (2s,2s,s,k_4 s), whose side s is allowed in Steps 2 (b), 3 and 4 (a). The flips in the argument for the square root of the density are central gauge transformations here too. In the last one M_3^sig(k_3 s) >= Z^{g,0}(Lam)/Z^{(0,0),0}(Lam) >= B^{-C} by Steps 3, 2 (b) and 4 (a). This gives (5.7) and the first half of (5.8) for the twist (1,a,b,0). For the second half leave out the step in direction 4, and then use (5.2) in direction 4 with the twists (12), (13), (23) in the cross-section and sig = the flip of the 3-links, as before. []

*Gaussian numbers.* In the colour basis i, j, k the operator Ad(w_g) is diagonal, with the entries chi_i(g) = (-1)^a, chi_j(g) = (-1)^b, chi_k(g) = (-1)^{a+b}. So the gluons of the colours i, j, k carry the charges of C_1, of C_2 and of both. Let the base sides M_3, M_4 be in units of level zero. The momenta k_1, k_2, k_4 and the energies omega(k) are those of (2.2) with n = 2s, while k_3 runs over (2 pi Z + phi)/M_3 with e^{i phi} = chi_c(g). As prod_{k_3} (2 cosh w - 2 cos k_3) = 2 cosh(M_3 w) - 2 cos phi,

  1/det L_0^g = Lam_G(M_4)^{M_3} G^g(M_3,M_4),   Lam_G(M_4) = exp(- sum omega(k)),   G^g = prod (1 - chi_c(g) e^{-M_3 omega(k)})^{-2},     (5.15)

sum and product over the colours c and (k_1,k_2,k_4). Put 1 + N_G = (1/4) sum_g G^g and X = -2 sum log(1 - e^{-M_3 omega(k)}).
 (i) 0 <= N_G <= X^2 e^X, if M_3 >= 2s. Expand G^g in powers of the chi_c(g). The coefficients are >= 0 and add up to e^X. The average of chi_i^p chi_j^q chi_k^r over g is 1 if p, q, r have the same parity, and 0 otherwise. So besides the constant term 1 only terms of degree >= 2 survive, and N_G <= e^X - 1 - 2 sum y, y = e^{-M_3 omega(k)}. As M_3 omega >= 1.76, y <= 1/2 and X - 2 sum y <= sum y^2/(1-y) <= 2 (sum y)^2 <= X^2/2.
 (ii) Let M = 2sm with an integer m >= 1. By the proof of Lemma 2.1 the sum of e^{-M omega(k)} over the colours and momenta is at most C(eta) e^{-(1 - eta/2) omega_{2s} M} for M_4 <= 2M, with C(eta) independent of m and s. The sum of the p-th powers of the terms is at most the p-th power of the sum. So for p = 1, 2, 4: X(pM,2M) <= C(eta) e^{-p (1 - eta/2) omega_{2s} M}. The same bound with p = 1 holds for Phi_G(M).

**Corollary 7.6 (the neutral gap; PROVED, an implication).** For every eta in (0,1) there are an integer m and a number B_0(eta) such that the following holds for B >= B_0(eta), in the situation of Corollary 7.1, for ALL j. Let T be T_3^{d_j}, the transfer operator for one unit of level zero, and write its eigenvalues on the flip-even sector as e^{-E} times the top one.
(a) On all base sides M_4 >= 4sm every neutral flip-even state except the vacuum has E >= (2 - eta) omega_{2s}.
(b) On the base side M_4 = 4sm the lowest neutral flip-even E > 0 is at most (2 + eta) omega_{2s}, and the lowest E > 0 of all lies between (1 - eta) omega_{2s} and (1 + eta) omega_{2s}.

*Proof.* Write omega = omega_{2s}, M = 2sm, lambda_1 for the top eigenvalue of T at M_4 = 2M, and a_0 = exp(4 s^2 M (2M) (c_X + log kappa(beta) - (3/2) h_0)) Lam_G(2M)^M. By (5.14) and (5.15)

  Z_+^g(pM,2M) = (1 + o(1)) a_0^p G^g(pM,2M),   p = 1, 2, 4.     (5.16)

 m is fixed first, depending on eta; then B is large. C(eta) does not depend on m. Note 1.76 m <= omega M <= pi m.
 *Top eigenvalue.* By (5.13) and Theorem 1 (b), lambda_1^{2M} >= Z_+^{(0,0)}(2M,2M) e^{-theta^2/39}, and G^{(0,0)} >= 1. By (5.12), lambda_1^{4M} <= (1/4) sum_g Z_+^g(4M,2M). So

  (1 - o(1)) a_0 e^{-theta^2/78} <= lambda_1^M <= (1 + o(1)) a_0 e^{N_G(4M,2M)/4}.

 *(a)* 1 + N(M,2M) = (1/4) sum_g Z_+^g(M,2M)/lambda_1^M <= (1 + o(1)) e^{theta^2/78} (1 + N_G(M,2M)). By (i) and (ii), N_G(M,2M) <= C(eta) e^{-(2 - eta) omega M}; by Theorem 7 and (ii), theta <= C(eta) e^{-(1 - eta/2) omega M} + o(1). So the number u of Proposition 7.4 is at most C(eta) e^{-(2 - eta) omega M} + o(1). For m large, and then B large, this is <= e^{-(2 - 2 eta) omega M}. Proposition 7.4 gives (a) with 2 eta in place of eta.
 *(b)* 1 + N(2M,2M) >= (1 - o(1)) (1 + N_G(2M,2M)) e^{-N_G(4M,2M)/2}. Two gluons in the lowest mode of the colour i give N_G(2M,2M) >= 3 e^{-4 omega M}, while N_G(4M,2M) <= C(eta) e^{-(8 - 4 eta) omega M}. So N(2M,2M) >= e^{-4 omega M} for m large and then B large. If E is the lowest neutral energy, N(2M,2M) <= e^{-EM} N(M,2M) <= e^{-EM} e^{-(2 - 2 eta) omega M}. So E <= (2 + 2 eta) omega.
 For all flip-even states together let S_p = Z_+^{(0,0)}(pM,2M)/lambda_1^{pM} - 1. In the same way S_2 >= (1 - o(1)) (1 + 2 e^{-2 omega M}) e^{-N_G(4M,2M)/2} - 1 >= e^{-2 omega M}, and S_1 <= theta <= e^{-(1 - eta) omega M} by the proof of Proposition 7.4. As S_2 <= e^{-EM} S_1 for the lowest energy E, E <= (1 + eta) omega. The bound from below is Theorem 1 (c): e^{-EM} <= theta. []

*U(1).* Section 5.5 uses Theorem 1, which holds for every group, and Step 2, which fails for U(1) (Section 5.4, item 4).
*Checks* (script `work/scripts/check_neutral.py`): (5.15) with its charges against the determinant of the matrix L_0^g built from quaternions, 4 box shapes and all g, to 3e-13. All inequalities in the proof of Proposition 7.4, and (i), for the exact Gaussian traces y_g = G^g with n = 1, 2, 3, 4, 6 and m = 3 to 6 (17 cases with Phi_G <= 1/50): no violation. There the quotient of -M^{-1} log u and omega grows from 0.36 to 1.2 for m = 3 to 6, and tends to 2 only slowly, like 2 - (log m + C)/(omega M); the upper bound (1/M) log(N(M,2M)/N(2M,2M)) is between 2.04 and 2.10 times omega.

---

## 6. Theorem 6: the charged half of the face, at every beta_34

Row 1053 splits the open problem on the face into two parts: observables that carry colour charge under the rigid rotations at a transverse site, and neutral observables. This section proves the first part in a self-contained way: charged correlations decay exponentially,
at a rate that depends only on r beta, for every beta_34 and every transverse size. This is (FACE-CH) of that row, recorded OPEN there; but see the credit below, for SU(2) it can also be read off a posted paper. Nothing here touches the second part, where the mass gap sits.

Setting: the face model of Section 3.2 with beta >= 0, any real lambda, r = 1 or 2, any transverse torus with sides >= 2. (The proof uses only that everything except the longitudinal bonds is invariant under gauge rotations at fixed u. So any finite transverse graph without a self-loop at x_0 and any positive, bounded, gauge-invariant on-site term are allowed, with r beta below replaced by beta deg(x_0)/2.)
Fix a transverse site x_0. For g in SU(2) let g.sigma be the rotation of all edges at x_0 by g, the same for all u.

**Theorem 6.** (a) (Statement (FACE-TW) of row 1053.) Let Z_N(eta, eta') be the partition function of the annulus N <= |u|_inf <= 2N with the fields on its two boundary layers pinned to eta and eta'. For all N >= 2, all pins and all g: Z_N(g.eta, eta') >= (1 - C/log N) Z_N(eta, eta'), where C depends only on r beta.
(b) Let f be a bounded function of the fields at |u|_inf <= N_0, N_0 >= 2 an integer, with int f(g.sigma) dg = 0. On a longitudinal torus with sides > 2^{L+1} N_0, for every choice eta of the fields at |u|_inf >= 2^L N_0,

  |E[f | sigma = eta at |u|_inf >= 2^L N_0]| <= ||f|| prod_{j=0}^{L-1} min(1, C/log(2^j N_0)).

So |E[f h]| <= ||f|| ||h|| times the same product, for every bounded function h of those outer fields.

(c) (Statement (FACE-CH) of row 1053.) There are m > 0, depending only on r beta, and C', depending only on r beta and N_0, such that for f as in (b), every R > N_0, every longitudinal torus with sides > 2R and every choice eta of the fields at |u|_inf >= R

  |E[f | sigma = eta at |u|_inf >= R]| <= C' ||f|| e^{-mR}.

So |E[f h]| <= C' ||f|| ||h|| e^{-mR} for every bounded function h of the fields at |u|_inf >= R. The proof gives m >= exp(-C_0 (1 + (r beta)^2)) with an absolute C_0.

An example is f = a matrix element of an open transverse transporter that starts at x_0. The bounds are uniform in lambda and in the transverse size.

*Credit.* (a) is Proposition 3.1 of OpenAI's O(n) paper, carried over to arbitrary pins and to the face (see A.0). (b) is Proposition ITER of row 1053, with nearly the same proof; there it was conditional on (a). Oshikawa, arXiv:2610.41256, has annulus bounds uniform in the boundary values for the RP^2 and RP^3 models, and with thinner annuli a decay exp(-c (log r)^2), better than (b).
The statement (c) is NOT new for the SU(2) face, if one trusts OpenAI, "Sharp mass bounds for the two-dimensional O(4) model" (23 Sept 2026, posted, unrefereed): its estimate (3.61) gives exponential decay of charged observables for one O(4) sheet with signed couplings, fixed right twists and arbitrary pins.
Given the neutral variables, the rotation g(u) at x_0 is such a sheet, with bond weight Re(g(u) M g(u')^{-1}), M = beta sum_e ŝ_e(u) ŝ_e(u')^{-1}, |M| <= 2 r beta. (The record has this reduction for related models: row 1076, Proposition CB-CH, and row 1110, (O4)-(O5), checked in row 1114. I found it only after I had written the proof below.) Their rate is better: exp(-2 pi r beta (1 + o(1))). Their way from a small twist cost to exponential decay is also different: independent coarse orientations and disagreement percolation (Section 3.10 there).
What the proof below adds: it is short, rests only on Appendix A, and does not use that the weight is bilinear in the charged variables (Section 6.3).
Local Ward identities (rotations of a finite region) are old (Driessler, Landau and Perez). That fast power decay implies exponential decay is known for ferromagnets: Simon, Commun. Math. Phys. 77 (1980) 111, and Aizenman and Simon, ibid. 137, for two, three and four components (I know these two papers from abstracts and citations only). They use correlation inequalities. Here the environment is arbitrary and there is no such inequality;
its place is taken by uniformity in the pins and by regions whose radii grow with the age of each bond. This step is mine as far as I know.

*Proof of (a).* This is Proposition A.3 for the system (E2) with g = the rotation at x_0. The constant there is at most C_0 (bh + bh^2) with bh = r beta: Step 3 of that proof gives R_t(hh,hh) <= C (bh + bh^{3/2} + bh^2)(1 + log N)/(log N)^2, and the change from hh to h costs at most C (bh + bh^{3/2} + bh^2)/N. []

*Proof of (b).* Put N_j = 2^j N_0, let sigma_j be the fields on the layer |u|_inf = N_j, and F_j(eta) = E[f | sigma_j = eta]. The weight is invariant under g, so int F_j(g.eta) dg = E[ int f(g.sigma) dg | sigma_j = eta ] = 0. Given sigma_{j+1} = eta', the law of sigma_j has the density p(eta) prop. to Z_in(eta) Z_{N_j}(eta, eta'), where Z_in is the
partition function of the inside and Z_in(g.eta) = Z_in(eta). By (a), p_min(eta) := min_g p(g.eta) >= (1 - eps_j) p(eta), eps_j = C/log N_j. The bonds are nearest-neighbour in u, so F_{j+1}(eta') = int F_j p. The product Haar measure is invariant under g; hence

  |F_{j+1}(eta')| = | int int F_j(g.eta) [ p(g.eta) - p_min(eta) ] dg deta | <= sup|F_j| (1 - int p_min) <= eps_j sup|F_j|,

and trivially |F_{j+1}| <= sup|F_j|. The bonds are nearest-neighbour in u, so the conditional expectation in (b) is F_L(eta on the layer L), and sup|F_L| is at most ||f|| times the product. []

### 6.1 Proof of (c)

*Idea.* Rotating only a finite region U instead of the whole plane gives an identity E[f] = sum over the bonds b that leave U of E[(a charged function near supp f) x (a charged function at b)]. Each charged factor at a bond that is far from all other factors is small by (b). Iterate. The difficulty is that the regions must contain all earlier bonds, so their boundary grows with the number n of steps, and the
naive bound contains a factor n!. It disappears if the radius around the j-th bond grows with its age n - j: the sums over the boundary then converge uniformly in n.

*Notation.* Work with the law E given the fields eta at |u|_inf >= R. Everything below happens at sites u with |u|_inf < R, which form a square of Z^2. B_s(k) = {u : |u - k|_inf <= s}. For a set U of longitudinal sites and g in SU(2), R_U(g) rotates by g the edges at x_0 at all u in U.
Let b = (x, y) be a longitudinal nearest-neighbour bond with x in U and y not in U, and X in su(2). Put J_b^X(sigma) = d/ds at s = 0 of w_b(e^{sX} sigma_x, sigma_y), w_b = beta sum_{e at x_0} <s_e(x), s_e(y)> as in (E2). Then J_b^X is linear in X, |J_b^X| <= bh |X| (a, b, c orthonormal), and, by the invariance of w_b,

  J_b^X(R_V(k) sigma) = J_b^{Ad(k^{-1})X}(sigma)  if both ends of b lie in V.     (6.1)

For g != -1 let X_g be the unique X with e^X = g and |X| < 2 pi. Then X_{k g k^{-1}} = Ad(k) X_g.

*Step 0, the input.* For real r >= 2 let del(r) be the supremum of |E[phi | the fields at |u - k|_inf >= r]| over all k, all phi with ||phi|| <= 1 that depend on the fields in B_1(k) and satisfy int phi(g.sigma) dg = 0, all values of the fields at |u - k|_inf >= r, and all face models with the given r beta on longitudinal tori with sides > 2r. It is nonincreasing in r. By (b) with N_0 = 2,
del(2^{L+1}) <= prod_{j=1}^{L} min(1, C/(j log 2)). So

  del(s) <= C_4 s^{-4} for all s >= 2,  C_4 <= exp(C_0 (1 + bh^2)).     (6.2)

(With A = C/log 2 the product times 16^L is at most 16^{A+1} e^{16 A}.)

*Step 1, a local Ward identity.* Let A be a subset of U, U a finite set of sites with |u|_inf < R, and let F be a bounded function of the fields at A with int F(R_U(g) sigma) dg = 0. Then

  E[F] = sum_{b in dU} E[F_b],  F_b(sigma) = int dg int_0^1 dt F(R_U(e^{t X_g}) sigma) J_b^{X_g}(sigma),     (6.3)

where dU is the set of bonds b = (x,y) with x in U, y not in U. Moreover, F_b depends only on the fields at A and at the ends of b, and if V contains A and both ends of b, then int F_b(R_V(k) sigma) dk = 0.

Indeed, substitute sigma' = R_U(e^{tX}) sigma. The reference measure, rho_0 and the bonds that do not cross dU are invariant, so E[F(R_U(e^{tX}) sigma)] = Z^{-1} int F(sigma') rho(R_U(e^{-tX}) sigma') dsigma'. Differentiate in t and substitute back: d/dt E[F(R_U(e^{tX}) sigma)] = - sum_{b in dU} E[F(R_U(e^{tX}) sigma) J_b^X(sigma)].
Integrate over t from 0 to 1 with X = X_g, and average over g; the term at t = 1 is E[int F(R_U(g) sigma) dg] = 0. This is (6.3). For the last claim, (6.1) gives F_b(R_V(k) sigma) = int dg int dt F(R_U(e^{t X_g} k) sigma) J_b^{Ad(k^{-1}) X_g}(sigma); put g = k g' k^{-1}, so that e^{t X_g} k = k e^{t X_{g'}} and Ad(k^{-1}) X_g = X_{g'}.
Then the average over k acts on the factor F(R_U(k e^{t X_{g'}}) sigma) only, and it vanishes because the Haar measure is invariant.

*Step 2, iteration.* Choose regions: U_0 contains supp f; after bonds b_1, ..., b_n have been chosen, U_n = U_n(b_1, ..., b_n) contains supp f and both ends of b_1, ..., b_n. As long as the regions stay in |u|_inf < R, Step 1 can be applied again and again (for each history b_1..b_n separately, so U_n may depend on it):

  E[f] = sum_{b_1 in dU_0} sum_{b_2 in dU_1} ... sum_{b_K in dU_{K-1}} E[F_{b_1...b_K}],

and by (6.1) F_{b_1...b_K}(sigma) is the average of f(R(om) sigma) prod_{i=1}^{K} J_{b_i}^{Y_i(om)}(sigma) over a probability space of parameters om = (g_1, t_1, ..., g_K, t_K), where R(om) is one rotation applied to all of supp f, and |Y_i(om)| = |X_{g_i}| <= 2 pi.

*Step 3, the gain.* Let k_i be the end of b_i outside U_{i-1}; both ends of b_i lie in B_1(k_i). Suppose that r_i >= 2, that the balls B_{r_i}(k_i), i = 1..K, have distance at least 2 from each other, do not meet supp f, and lie in |u|_inf < R. Then

  |E[F_{b_1...b_K}]| <= ||f|| prod_{i=1}^{K} 2 pi bh del(r_i).     (6.4)

To see it, fix om and condition on all fields outside the sets {|u - k_i|_inf < r_i}. No bond joins two of these sets, so given the outside the fields in different sets are independent, and f(R(om) sigma) is fixed. The function J_{b_i}^{Y_i} depends only on the fields in B_1(k_i), and it has zero average under joint rotation, by (6.1) and int Ad(g) Y dg = 0.
So its conditional expectation is at most ||J_{b_i}^{Y_i}|| del(r_i).

*Step 4, the choice of the regions.* Let rho >= 16 be a number to be fixed. Put k_0 = 0, D_0 = 16 N_0, and for i >= 1

  D_i = min_{0 <= j < i} |k_i - k_j|_inf,  r_i = D_i/8;  s_j^{(n)} = max(D_j/2, rho (n + 1 - j)),  U_n = union_{j=0}^{n} B_{s_j^{(n)}}(k_j).

U_n contains supp f and both ends of b_1..b_n, because s_0^{(n)} >= 8 N_0 and s_j^{(n)} >= rho >= 1. The point k_{n+1} is not in U_n, so

  |k_{n+1} - k_j| > s_j^{(n)} for all j <= n.     (6.5)

(i) *Balls.* Let 1 <= i < j. Then |k_i - k_j| >= D_j by definition, and by (6.5) |k_i - k_j| > D_i/2 and |k_i - k_j| > rho. So r_i + r_j = (D_i + D_j)/8 < (3/8)|k_i - k_j|, and the distance of the two balls is more than (5/8) rho >= 10. By (6.5) with j = 0, |k_i| > 8 N_0; as D_i <= |k_i|, the ball around k_i stays outside |u| <= 7 N_0. By (6.5), D_i > rho, so r_i > 2.

(ii) *Size.* Let E_j = |k_j| + D_j. The point k_{n+1} is a neighbour of a point of B_{s_j^{(n)}}(k_j) for some j <= n; so D_{n+1} <= |k_{n+1} - k_j| <= s_j^{(n)} + 1 and E_{n+1} <= |k_j| + 2 s_j^{(n)} + 2 <= E_j + (2 rho + 2)(n + 1 - j). By induction E_n <= 16 N_0 + (2 rho + 2) n.
Also |k_j| + s_j^{(n)} <= E_j + rho (n + 1 - j). So U_n and the ball B_{r_{n+1}}(k_{n+1}) lie in |u| <= 16 N_0 + (2 rho + 2)(n + 1). Hence K steps are allowed if 16 N_0 + (2 rho + 2) K < R.

(iii) *The sum over one bond.* Fix b_1..b_n and sum over b_{n+1} in dU_n. Let D_{n+1} = |k_{n+1} - k_j| = d for the nearest k_j. By (6.5), d > rho (n + 1 - j). There are at most 8d points at distance d from k_j, and each is the outer end of at most 4 bonds. With (6.2)

  sum_{b_{n+1} in dU_n} del(D_{n+1}/8) <= sum_{j=0}^{n} sum_{d > rho (n+1-j)} 32 d del(d/8) <= 32 . 8^4 C_4 sum_{l >= 1} sum_{d > rho l} d^{-3} <= 32 . 8^4 . 2 C_4 rho^{-2},

uniformly in n and in b_1..b_n. So nothing grows with n.

Choose rho >= 16 such that 2 pi bh . 32 . 8^4 . 2 C_4 rho^{-2} <= e^{-1}. In (6.4) the factor number i depends only on b_1..b_i. So the K sums can be done one after the other, beginning with b_K, and each gives a factor e^{-1}: |E[f]| <= ||f|| e^{-K}. Take K = the largest integer >= 0 with 16 N_0 + (2 rho + 2) K < R (if there is none, the claim is trivial).
Then K >= (R - 16 N_0)/(2 rho + 2) - 1. This proves (c) with m = 1/(2 rho + 2) and C' = exp(1 + 16 m N_0); and rho <= exp(C_0 (1 + bh^2)). []

(Numerical checks: (6.3) and its second iterate on a frustrated three-site system with pins, and the claims (i) to (iii) for random and adversarial choices of the bonds, script `work/scripts/check_charged_iteration.c`; and independently by referee G, `work/refG/tests/`.)

### 6.2 Remarks

1. *What is used.* Steps 1 to 4 use the local rotations of A.1, the nearest-neighbour structure in u, the fact that the adjoint action has no invariant vector (Step 3), and the decay (6.2) uniformly in the pins, with an exponent larger than 3 (in D dimensions: larger than D + 1). They use nothing else about the weight. Section 6.3 draws the consequence.
2. *What this does not give.* Neutral observables, for example the transverse plaquette (1/2) tr U_34 at one u. Two examples show that charged decay alone does not give neutral decay.
 First, take the product of the SU(2) face with a U(1) face at large U(1) coupling (row 1053, test K1, ARGUED there). The SU(2) charges decay as before. At lambda = 0 the rest is rigorous: the phase of a transverse U(1) plaquette is neutral, its two-point function is a product of four XY two-point functions, and these decay like a power (Frohlich and Spencer).
 The second example has no U(1) factor: the nonlinear O(3) models of van Enter and Shlosman (Phys. Rev. Lett. 89 (2002) 285702, arXiv:cond-mat/0205455) with interaction beta ((1 + s_x.s_y)/2)^p, p large, have a first-order transition at some beta_t in two dimensions (their proof is written for two components; they call the extension to all n immediate).
 At beta_t two Gibbs states coexist, although by Section 6.3 every charged correlation, for instance E[s_x.s_y], decays exponentially with a rate that does not depend on the state. (The bond energies are neutral. In a mixture of the two states they do not cluster.) The same authors have the RP^{N-1} models in the same way (arXiv:cond-mat/0306362, Theorem 1). These models are nearest-neighbour, reflection positive and SO(3) symmetric. So no argument that uses only these properties leads from (c) to a gap.
3. *U(1).* For U(1) two steps fail. Statement (a) is false at large beta, as it must be; the proof stops at [a,b] = 0 in A.2. And Step 3 fails: the adjoint action is trivial, so the currents J_b are neutral, and (6.2) says nothing about them.
4. *Dimension.* The proof is the same for every finite transverse graph, so also for the face of the five-dimensional theory (three transverse directions), where a massless phase is expected at weak coupling (row 1053, K7). So (c) by itself cannot give a mass gap.
5. *All charges.* (FACE-CH) of row 1053 speaks of functions with zero average over the whole group of rotations at all transverse sites. Let x_1, ..., x_n be all end points of the edges on which such an f depends, and let A_i be the average over the rotations at x_i, so that A_1 ... A_n f = 0. Then f = sum_i A_1 ... A_{i-1} (1 - A_i) f, each term is charged at x_i and at most 2||f||, so (c) holds for f with a factor 2n.

### 6.3 The general form: every compact connected semisimple group, and a by-product in two dimensions

**Theorem 6'.** Let G be a compact connected semisimple Lie group, with an Ad-invariant inner product on its Lie algebra. Let Lam be a finite subgraph of the nearest-neighbour graph of Z^2. Give the spins g_x in G, x in Lam, the law with density prop. to prod_{e=(x,y)} exp(W_e(g_x^{-1} g_y)) with respect to Haar measure. Let the W_e : G -> R be smooth, and suppose that
for 1 <= k <= 4, all h in G and all unit vectors X_1, ..., X_k of the Lie algebra, the derivative of W_e(h exp(t_1 X_1 + ... + t_k X_k)) in t_1, ..., t_k at 0 is at most B in absolute value. Then there are m, C > 0, depending only on G and B, such that for every z in Lam, every R >= 1, every bounded function phi on G with int phi = 0, and all values of the spins at |x - z|_inf >= R

  |E[phi(g_z) | the spins at |x - z|_inf >= R]| <= C ||phi|| e^{-mR}.

**Corollary 6'' (general spins, general invariant weights).** Let G act measurably on probability spaces (S_x, mu_x) and preserve mu_x. Let sigma_x in S_x have the weight rho_0(sigma) exp(sum_e w_e(sigma_x, sigma_y)), where w_e(g sigma_x, g sigma_y) = w_e(sigma_x, sigma_y), the functions h -> w_e(s, h s') satisfy the condition of Theorem 6' with the constant B for all s, s', and rho_0 >= 0 is any function of the orbits G sigma_x (it need not be local) for which the total weight is finite and not zero (w_e and rho_0 are measurable).
Then, for every bounded f on S_z with int f(g s) dg = 0 for all s, |E[f(sigma_z) | the spins at |x - z|_inf >= R and ALL orbits G sigma_x]| <= C ||f|| e^{-mR}, with the same m, C.

*Proof of the corollary.* Let g_x be Haar distributed and s_x have the law mu_x, all independent. Then sigma_x = g_x s_x has the law mu_x, and rho_0 is a function of s alone. Given s, the g_x have the law of Theorem 6' with W_e(h) = w_e(s_x, h s_y), and phi(g) = f(g s_z) has the integral 0. So the bound holds given almost all s_x with rho_0(s) > 0 and all g_x with |x - z|_inf >= R; these determine the fields on which the corollary conditions. []

*Proof of the theorem.* The proof of Theorem 6 with three changes.
(i) *Annulus.* For a root of G choose a, b, c in the Lie algebra with [a,b] = c, [b,c] = a, [c,a] = b that span the corresponding su(2) subalgebra. Sections A.1 to A.3 use only these three elements, the brackets, the automorphisms Ad(e^{pi a}) and Ad(e^{pi b}) (Step 1 of Proposition A.2), and the bound (iii) for a, b, c and for Ad(k)a, Ad(k)b, Ad(k)c, k in G,
which holds with bh = C_G B. So Z(e^{tau c'} eta, eta') >= (1 - C/log N) Z(eta, eta') for c' = Ad(k)c, all tau and all pins (e^{tau c'} has period 4 pi). Every g in G lies in a maximal torus, and a maximal torus is the product of the one-parameter groups generated by the elements c of its simple roots. So g is a product of rank(G) factors e^{tau_i c_i};
the pins are arbitrary, so the factors can be applied one after the other, and Z(g eta, eta') >= (1 - C rank(G)/log N) Z(eta, eta').
(ii) *Fast decay.* Part (b) and (6.2) follow as before.
(iii) *Ward identity.* For almost every g the centralizer of g is a maximal torus T and there is a unique shortest X_g in the Lie algebra of T with e^{X_g} = g. Then X_{k g k^{-1}} = Ad(k) X_g and |X_g| <= diam(G), and int Ad(g) Y dg = 0 for all Y because G is semisimple. With this X_g Steps 1 to 4 are the same, with 2 pi replaced by diam(G). []

*(1) The face with gauge group G.* Take Wilson's action with a compact connected simple (or semisimple) group G and a unitary representation. Condition on all fields that are not on the 2r edges at x_0, and apply Corollary 6'' to these edges: S_x = G^{2r}, and the transverse plaquettes depend only on the orbits. So on the face charged correlations decay exponentially, at a rate that depends only on G, the representation, r and beta,
for every real beta_34 and every transverse size.
("Connected" is needed: for G = O(3) and f = det the sheets carry an Ising sign, which orders at large beta.)
When beta and beta_34 are both small, Dobrushin's uniqueness theorem gives decay for neutral observables too, for every G. For larger beta the neutral half is known only for SU(2) and small beta_34 (Theorem 3). For SU(N), N >= 3, I know no proof even at beta_34 = 0: the decoupled sheets are then principal chiral models, and Lemma A.4, which splits an O(4) spin into two plane rotators, has no analogue for them that I know.

*(2) Two-dimensional spin models at every temperature.* This has nothing to do with gauge theory; I record it because recent papers leave special cases open.
- *O(N) model, N >= 3, ALL boundary conditions*, couplings of any sign bounded by B: |E[sigma_z | boundary]| <= C e^{-mR}, with C and m depending only on B, not on N (let SU(2) rotate three coordinates, one of them along the vector E[sigma_z | boundary]). Most of this can be read off posted papers, although none of them states it for N = 3:
 for couplings >= 0 and N = 3, OpenAI, "The canonical massive continuum limit of the two-dimensional O(3) model" (4 Oct 2026, unrefereed), Lemma 2.2 and Section 2.4, uniformly in arbitrary pins and in the couplings in [0,b]; for N > 3 condition on the other coordinates. For couplings of both signs and N >= 4, (3.61) of OpenAI's O(4) paper (again condition on the other coordinates),
 and Theorem 1.5 of Pei, arXiv:2611.01532v2 (11 November 2026), with a much better rate, exp(-pi beta (1 + o(1))), GIVEN three estimates from the O(4) paper; his Remark 7.11 says that the argument does not reach N = 3. For couplings >= 0, free boundary conditions are the theorem of OpenAI's O(n) paper, and constant and free ones that of Ding, Huang and Yang, arXiv:2611.04908v2 (16 December 2026),
 who write in Remark 1.3 that decay for all boundary conditions is natural to expect but does not seem immediate, with either method. So what is new here is N = 3 with frustrated couplings, weights that are not bilinear, and a short self-contained proof.
- *RP^{N-1} models, N >= 3*, with interaction K (s.s')^2 or any smooth function of (s.s')^2: exponential decay of the quadrupole correlation and of the influence of every boundary condition on it. (For a != b the function s_a s_b, and s_a^2 - s_b^2, have zero average under rotations of three coordinates that include a and b; the functions s_a^2 - 1/N are combinations of these.)
 For RP^2 and RP^3, Oshikawa, arXiv:2610.41256 (30 October 2026), proves exp(-c (log r)^2) with free boundary conditions and calls exponential decay open; he notes that the correlation inequalities which turn fast decay into exponential decay are not established for these models, and that arbitrary pinned boundaries are not covered. Steps 1 to 4 need no such inequality and cover both. I found no later proof; my search was short, and so was that of referee H.
- *Principal chiral models* with values in any compact connected semisimple G: exponential decay of <chi(U_x U_y^{-1})> for the character chi of every nontrivial irreducible representation of G.
In each case only the charged correlations are controlled. Neutral ones can have long-range order (Remark 2).

---

## 7. Referee log

Every referee was a fresh subagent that got the text and the task, not my reasoning. All objections below were checked by me before I changed the text.

**Round 1, on the first draft (kept as `work/attack-v1.md`).**

*Referee A* (Sections 0, 1, 2, 5; files in `work/refA/`). Verdict: Theorem 1 holds in all parts, and the spectral claim of Theorem 2 holds. Found and repaired:
1. "This is (A1-all) and (B-all)" did not follow: the draft covered only M_4 >= M_0 and only an iterated limit for the plain measure. Repair: Lemma 1.1 (i) with a long torus for small bases, and the average over signs of base links (Step 5).
2. "Proposition 5 replaces T1 + T2 by a strictly weaker input" was wrong; (UV-tw) is a different input. Section 5 now says what it saves and what it asks in addition.
3. The states <.>_+ see the exceptional base plaquette; it must stay away from the observables.
4. A remark that (T) needs a base of one plane was false.
5. (UV-tw) had no precise trajectory and no quantifier on s, and T4 also asserts the existence of the limit.
6. Several lines of the table said too much ("any number of directions", "all larger sizes", "sharper").
7. He supplied the examples in Remark 3 of Section 2.3 (Q_8, 2T, 2I, Pin(2)), which show what a gap on the thin torus does not test.
His computations: the constants of Theorem 1; 658 boxes in solvable models without a violation; the Hessian by finite differences on 6 lattices; the prefactor in (2.3) by Monte Carlo on 1, 2, 4 sites, off by -0.01 +- 0.02, 0.02 +- 0.01, 0.03 +- 0.02 in log Z^0.

*Referee B* (Sections 1, 3, 4; files in `work/refB/`). Verdict: Theorem 3 holds given (H); the old Theorem 4 (condition beta_34 <= c_0/beta_12, given (H)) holds after two one-line repairs. Found and repaired:
1. The convolution over the links is a product, not a sum; the cross terms have to be estimated (now in the proof of (4.5)).
2. Overlaps of ground states can be negative, so mu_1(U) and mu_1(U') must be compared before the overlap is used (now in Lemma 4.4).
3. Corollary 3.2 quoted Theorem 9.2 of the O(4) paper for a bound that stands inside its proof. (My first repair named Proposition 9.1 as the source, which was wrong again; see round 2.)
4. The smooth choice of the sign of Omega_U rested on simple connectedness, which does not cover U(1); now it comes from the positive eigenvector.
5. The face model sets the flat longitudinal holonomies to 1; this has to be said. A statement for unbounded longitudinal ratios needed one more line.
After round 1, I replaced (H) by the statement (H'), proved in Appendix A, and the old Theorem 4 by the present one.

**Round 2, on version 2 of this file** (kept as `work/attack-v2.md`).

*Referee C* (Appendix A, Sections 3 and 6; files in `work/refC/`). Verdict: no failing step in Appendix A, in Theorem 3 for d = 4, or in Theorem 6; two statements did not follow as written. Found and repaired:
1. Corollary 3.2 named the wrong source (Proposition 9.1 of the O(4) paper compares cutoffs and gives no smallness; the bound 2^{-10} is derived inside the proof of Theorem 9.2). I checked this in the paper.
2. The same corollary used Theorem 3 at one coupling while Theorem 3 assumed its hypothesis on an interval. Theorem 3 is now stated for a single beta.
3. Theorem 3 (b) for d = 3 had no proof, because Theorem 1 (d) is for D = 4. It is now reduced to independent sheets.
4. In Proposition A.3 the basis is rotated, so the bound (iii) on the derivatives has to hold in every rotated basis. It does; now it is stated.
5. In Theorem 3 (b), d = 4, the step from dyadic to general longitudinal tori was missing.
6. Credits: Proposition ITER of row 1053 for Theorem 6 (b); arXiv:2610.41256 for the family inequality. Scope: uniformity in the transverse size holds only in the directions 1 and 2.
His computations: the identity (A.2) to 2e-14 on random data, also with an on-site coupling; the eleven non-square terms; Lemma A.4 in 12000 cases; the direction-3 operator with the group Q_8 against brute force; and, as a guide only, a Monte Carlo of the twist response: for SU(2) it falls with N at lambda = 0 (11.3, 6.6, 2.4, 0.3 at N = 2, 4, 8, 16)
and at lambda = 4 (12.8, 9.9, 8.3, 7.2, 6.0 at N = 2, ..., 32), for U(1) it levels off at 12.4.

*Referee D* (Section 4; files in `work/refD/`). Verdict: no failing step; Lemma 4.3 needed two one-line repairs. Found and repaired:
1. The sum over all representation labels diverges as it was written; it has to be restricted to nu(j) < delta/8 before the terms are bounded.
2. Y = RHR is not compact; the comparison of eigenvalues has to use max-min values.
3. (BR-L') of the record asks for every beta_12 >= beta; Theorem 4 gives only beta_12 >= B_0.
4. Remarks on U(1) at lambda > 0, on the correlation length at finite beta_12, and on the reference to Orland were corrected.
He also observed that the proof gives more than the draft claimed: rates bounded below uniformly in beta_12, not only c/log beta_12. I re-derived this (Phi(a(eps)) is of order eps^{1/2} up to logarithms, so log(1/theta) grows like the box side) and it is now in the theorem.
His computations: Lemma 4.3 with explicit matrices of dimension 525, the first-order formula against exact U(1) and SU(2) slices, (4.5) by sampling (ratio 1.014 +- 0.015 and 1.009 +- 0.012), and the d = 4 geometry with the group Z_2.

*Referee E* (new Sections 2 and 5; files in `work/refE/`). Verdict: no failing step in Theorem 2, Lemma 2.1, Proposition 2.2 and Proposition 5; several sentences around them were wrong. Two of these had come in as my repairs after round 1. Found and repaired (I compared each point with the record):
1. (UV-tw) was posed along the two-loop trajectory, T4 of the record along the account's data. The account does not fix a(beta) that precisely, so the sentence "for the gap part of T4 this is enough" did not follow. (UV-tw) is now posed along the trajectory of T4.
2. The list of what (UV-tw) asks in addition to T1 was incomplete: the torus with both twists, the short base, the Hessian of the effective action.
3. The remark on T5 was wrong: with the fixed threshold 1/50 the rate tends to 0 as s grows.
4. A power of log beta_* (running coupling at the stopping level), not of log beta.
5. The sentence on the gap of a continuum limit had no proof. It is now Proposition 5 (ii).
6. The remark in Step 1 on a base of dimension q >= 3 had the wrong normalisation.
7. (B-all) is posed for the distance of supports; one line was missing. Misumi's vacuum is a limit of open rectangles, so only the analogue of (b) is public. Step 5 needed two lines on the position of the exceptional plaquette.
8. The renormalisation-group form in Section 5 is equivalent to (UV-tw), not a reduction. Remarks 1, 3 and 5 of Section 2.3 were made precise.
His computations: (2.2) against direct products on 6 lattices to 1e-12; the Hessian identity to 4e-16; the prefactor in (2.3) by integration from beta = 0 on 1, 2, 4 and 6 sites (deviations fall like 1/beta, to 0.007 +- 0.009, -0.002 +- 0.009, -0.019 +- 0.014, 0.016 +- 0.031 at beta = 256); the comb gauge on 12 lattices; the sign average in 7 cases;
the group Q_8 by brute force (six nearly degenerate vacua, so the conclusion fails there as Remark 3 says).

**Round 3, on version 3 of this file.**

*Referee F* (revised Sections 3, 4, 5, then 1, 0, 9; files in `work/refF/`). Verdict: no failing step in anything marked PROVED in Sections 1, 3, 4 or in Proposition 5; one wrong sentence and some loose ones. Found and repaired:
1. The finite-torus condition for T5 in Section 5 was not sufficient as written (for small m_0 m s it allowed Phi_+ above the threshold 1/50), and the word "needs" had no proof. Nothing else used it.
2. (UV-tw) is a finite-volume statement for all large cutoffs, not "a finite statement"; the same in the table.
3. (BR-L') starts from a gap on the face, Theorem 4 from a good box. The text now says that these differ.
4. In the table, the uniform rate of Theorem 4 belongs to the infinite-volume limit; on finite tori the rate in direction 1 is only what the base box gives.
His computations: the constants of Theorem 1 and of the base box of Theorem 3; the bounds for c_j in (4.4); Phi_G(3n) and Phi_G(4n) for n = 2, 3, 4, 8, 12; the spread of mu_1 and sigma over the holonomies for one XY and one SU(2) sheet (it decreases with the width as claimed); the first claim of (4.5) by Monte Carlo (ratios 1.041, 1.034, 0.959, 0.988, errors about 0.011 to 0.015);
the chain in Lemma 4.3 on 335 random matrices of dimension 70 without a violation; the coefficient (1/2) eps ell s_k in a solvable abelian model (2.044e-4 against 2.041e-4); positivity and the equality of traces from different directions with the group S_3. In d = 4 the direction-3 operator has a negative direction at lambda = -0.5, so lambda >= 0 is really used there.

**Round 4, on the new Section 6.**

*Referee G* (Sections 6.1, 6.2 and A.1 to A.3; files in `work/refG/`; Section 6.3 was not in his text). Verdict: (a) and (b) correct, (c) correct after a one-line repair. Found and repaired (I checked each point):
1. Step 3 asked only for disjoint balls; two disjoint balls with non-integer radii can be adjacent, and then the factors are not independent. Now the distance has to be at least 2. Step 4 gives at least 10, so the theorem and the constants did not change.
2. A false sentence about U(1): Step 3 fails for U(1) too, because the adjoint action is trivial there.
3. A non sequitur in the remark on the dimension: gaps are expected in d = 3 and d = 4 alike. The row's warning K7 is about five dimensions.
4. The proof used that the on-site term is local in u, and that the adjoint action has no invariant vector; the remark on what is used said neither. Condition on the orbits and no locality is needed (now Corollary 6'').
5. The product with a U(1) face has no gap only at large U(1) coupling, and that is ARGUED in the record; at lambda = 0 it is rigorous.
6. The row's symmetry group is that of all transverse sites; one line was missing (now Remark 5).
7. More precise credits (A.0; Simon; Aizenman and Simon).
His computations, none of which contradicts the text: (A.2) with couplings of both signs and arbitrary pins to 6e-14; the same with a frozen environment for r = 1, 2 to 5e-9, and with a nontrivial rho_0 to 4e-10; a control in which rho_0 is not invariant at one site fails by 3e-2, as it must; Q = -i lam hh for N <= 24 to 3e-14;
(6.3) to 2e-12 and the zero average of F_b to 5e-17; two steps of the iteration with a region that depends on b_1 to 1e-9; the geometry of Step 4 (sets at least 12 apart). He tried to break the theorem with O(3) and O(4) models, first-order points, frustrated systems at zero temperature and WZW points, and in three dimensions, where the test family of A.3 gives nothing. He did not check the rate by simulation.

**Round 5, on the rewritten Section 6 with 6.3, and A.0 to A.3.**

*Referee H* (files in `work/refH/`). Verdict: no false step; A.1 to A.3, Theorem 6, Theorem 6' and Corollary 6'' hold after two small repairs; the credit for the O(N) models was wrong. Found and repaired (I compared each point with the sources):
1. Credit. For couplings >= 0 the decay of the O(N) models with arbitrary pins is already inside OpenAI's paper on the continuum limit of the O(3) model (Lemma 2.2 and Section 2.4), which I had not cited; for couplings of both signs and N >= 4 it is inside the O(4) paper. The boundary conditions of the published theorems were also described wrongly. Section 6.3 now claims only what is left.
2. Theorem 6' was stated for any Ad-invariant norm. The shortest logarithm is then not unique almost everywhere: he has a counterexample, G = SO(3) x SU(2) with a maximum norm. It has to be an inner product.
3. (b) was stated for E[f h], but (6.2) uses a bound for every value of the pins. The proof of (b) gives that bound; now it is the statement.
4. "Every spin correlation decays" in Remark 2 of Section 6.2 was too much; only the charged ones do.
5. Measurability in Corollary 6''; Proposition D.1 of arXiv:2610.41256 in A.0; the paper of van Enter and Shlosman on RP^{N-1} models.
6. He observed that Theorem 6' gives (A.0) for both signs and without a condition on the sides (now a second proof in A.4; for long thin tori it needed a supplement, see referee J), and that the constants for O(N) do not depend on N.
His computations, with his own programs: (A.2) for S^2 spins with bonds of both signs that are not bilinear, to 2e-13, and for SU(2) spins to 2e-8; Z'' = -R_t(h,h) Z to 1e-8; the test family for N <= 32, also on random subgraphs (||T||^2/(1 + log N) stays constant); (6.3) for SU(2) and SO(3) to 6e-11 and 3e-8, and a control with a logarithm that is not equivariant, where the average of F_b does not vanish;
the second iterate to 4e-8; the geometry of Step 4 for up to 100 steps with adversarial choices (smallest distance between balls 12.25). His simulations of the influence of a pinned boundary show fast decay for O(3) at beta = 1.3 (0.50 at R = 4, 0.013 at R = 24) and RP^2 at K = 2.4 (0.63 at R = 3, 0.20 at R = 15), and slow decay for the XY model at beta = 1.3 (0.78 at R = 4, 0.66 at R = 24), as it must be.
He tried to break the statements with first-order transitions, frustrated and random couplings, vortices forced by the pins, theta terms, spin models with an abelian symmetry, and three dimensions, without success. He notes that with these cutoffs (a) beats the trivial bound only for log N of order 10^5, so that the result is purely qualitative.

**Round 6, on the whole file.**

*Referee I* (files in `work/refI/`). Verdict: no false theorem and no failing step in the proofs of Theorems 1 to 4, 6, 6' and A, Proposition 5, Corollaries 3.2 (as a conditional statement), 4.1 and 6''. The first step that did not hold as written is in a side remark marked PROVED (Section 5, the comparison with an effective theory at n' >= 2):
it used Phi_G(4n') < 1/50 for every n' >= 2, and the file had only a table for five values. He gave the monotonicity argument that closes it; it is now in Remark 1 of Section 2.3, with my own computation. His other points, all accepted:
1. Theorem 3 (b) was announced for all transverse sizes and proved for square ones. His extension to all rectangles is now in the proof (lambda_0 = 1/(550 n^2) in place of 1/(506 n^2)); I checked it again.
2. "Every compact semisimple group" has to be "connected" (O(3) with f = det is a counterexample).
3. The remark on Pin(2) in Section 2.3 had no status mark; it is ARGUED.
4. Remark 5 of Section 6.2: the list of sites must contain both end points of every edge.
5. The neutral half is of course known when all couplings are small.
6. (F7): the exponent is C itself, so C has to be small enough, not only free of the box size.
7. Credit: the sum over signs in Step 5 of Section 2.2 and the area law in (F30) are formulas (36) and (40) of Misumi's paper.
8. Four trivial corrections of wording.
He derived every proof outside this section again by hand. His programs test Theorem 1 on 188 exact Ising tori and 420 free-field models, (2.2) on four lattices, the Bessel bound (4.4) (worst constants 0.467 and 0.468 against the 0.4 and 0.3 used), (6.3) by quadrature to 5e-7 and its second iterate by simulation, (A.2) to 2e-11, and Lemma A.4 on 6000 random cycles.

**Round 7, on the whole file.**

*Referee J* (files in `work/refJ/`; he fixed his verdict before he read this section and did not open the folders of the earlier referees). Verdict: no failing step in the proofs of Theorems 1 to 4, 6, 6' and A, Proposition 5, Corollaries 3.2 (as a conditional statement), 4.1, 6'' and Remark 1 of Section 2.3, and Section 0 does not claim more than the text proves.
The first statement that did not hold as written is a side remark in A.4: the second proof of (A.0) by Theorem 6' covered only distances up to half of the short side, which is not enough on a long thin torus (his example is 3 x 2000). Nothing depends on it. He gave the argument for larger distances; I checked it, and it is now in the text. His other points, all accepted:
1. The two estimates of the scale at which the annulus bound says something (log N of order 10^5 and 10^24) belonged to different values of the constant C; now both are derived in the same way.
2. Section 4, Remark 7: eps = e^2 a^2/4 in the units used there.
3. One entry of this log (H's point 6) claimed too much for long thin tori.
4. (F17) and (F21) had no status mark; both are ARGUED.
He derived all proofs again by hand. His programs test Theorem 1 on exact Ising tori (E is at most 0.19 of its bound), (2.2) to 1e-13, the prefactor in (2.3) by integration from beta = 0 (off by 0.004 +- 0.011 on one site at beta = 400, within +- 0.027 on two sites), the numbers in Remark 1 of Section 2.3, the class counts for Q_8, 2T, 2I and Pin(2), (4.4), (6.3) with its second iterate on five fresh seeds (40 comparisons, chi^2 = 39.6),
(A.2) to 1e-14, and Lemma A.4 on 4000 random cycles. He compared the citations with the sources that he could open. Not checked by him: OpenAI's paper on the O(3) continuum limit, the proofs inside cited papers and inside the Lean release, the size estimates of the constants, and novelty beyond a short search.
After this round I replaced the old Section 5.2 (what (UV-tw) asks in addition to node T1, and a remark on effective theories that referee I had repaired) by Theorem 7.

**Round 8, on Section 5.**

*Auditor K* (notes in `work/auditK/`), a fresh subagent that did not see my reasoning, was asked to find the first step that fails in Lemma 1094 of the draft (`record/ym4d-fresh-attack-astra63/build.md`, l. 36185 to 36232), on which the hypotheses of Theorem 7 rest, and to check it against the release. Verdict: no step fails; one gap, closed.
1. The gap: the bound for one step backwards that is needed at l. 36215 (cells up to 60 w, common pins, tags among them, error exp(-L^{H_0+3})) is stated nowhere; section 625 has the pins, but only the error exp(-c L^3). His lines: take two copies of the step, independent given the outputs near the cell and the pins. Except with probability 2 exp(-L^{H_0+5}) neither copy has large plaquettes near the cell, and there the free variables fill a product of balls.
   Pins only delete coordinates, tags are uniform and independent. The interpolated cost is uniformly convex with range at most L^{2H_0+21}, so the covariance bound (243) of the draft across the distance w/3 bounds the difference by B^C exp(-c L^{2H_0+19}).
2. The case "B -> infinity with a period that is a power of log B" is not a theorem of the release. He read the order of the choices in the Lean files and found that it allows the re-run. I checked two points of this again myself: the function that fixes the least period (`Wait.engine`) and all places where a least length is assigned.
   (Later I read the statement once more. It is universal in B and in the calendar. So no part of the release has to be proved again; what is needed is a calendar with the right periods that satisfies the requests. This is Lemma B.0 in Appendix B, which has a written proof there since round 24.)
3. Wording: l. 36191 "any shift there" is too strong for the theorem quoted; the statement of the lemma does not say "for B >= B_0, uniformly in N"; "(2276) before gauge fixing" has to be read literally, because (2276) itself has the error B^{-1/4+o(1)}, which would not be enough.
On trust remained: the interiors of the release's proofs, Lemma 202 and Theorem 203 in part, (524), (525), (528) behind (2309), Lemma 174, and the outer files of Lemma 410. His numerical test of the flat coercivity gave the lowest eigenvalues 0.024, 0.021, 0.022 for 1, 2, 3 blocks per axis. Among 37 657 Lean files `sorry` occurs only in the two stubs that state the challenge; no axiom and no native_decide.

*Referee L* (files in `work/refL/`), a fresh subagent, read Section 5 as it stood in round 12, with cube data for two sides. Verdict: no failing step in 5.1 and in the proof of Theorem 7; the theorem follows from its hypotheses. He found no dependence on d, no circular step and no hidden conclusion: the trivial data (phi = 0, f = the density of Wilson's action) satisfy the hypotheses at d = 1, also for U(1), where the conclusion is false; so the group must enter in the proof, and it does so first in Step 2 (b). His points, all accepted:
1. The last sentence of Corollary 7.1 claimed too much for base sides between 8 s and 2 s m(eta).
2. The equivariance in (S1) was demanded for all sign functions on the fine lattice; only those that are constant on the cells of level zero are used, and only for those can it be expected.
3. That W(0) is a multiple of the identity is essential in Step 2 (a) (for a non-scalar W(0) the sums over shifted grids differ by 1.37 at s = 24, for a scalar one by 0.009).
4. The constant in the cut of large actions has to exceed 9/2; the bound q_x <= C_2; a sup norm that was not named as such; one use of z = z^{-1} that holds only for SU(2); two citations (sections 625 and 631 of the draft).
His tests: (5.5) with random phases and random matrices W on sides 2 to 5, to 2e-11; log det H - 2 v I between -4.7 and 2.6 on sides 2 to 5; the sums over grids on sides 4 to 64; the formula for Z* on a one-site twisted box by simulation, log-ratios -0.049(11), -0.020(13), -0.000(17), -0.013(18) at beta = 20, 40, 80, 160; Phi_G(4n') from 0.00291 at n' = 2 to 0.00033 at n' = 64.
Not checked by him: that cube data exist for d > 1, and the theorem end to end for d > 1.

**Round 9, on the new proof of Theorem 7.**

After referee L's report I found a shorter proof of Theorem 7, which needs the data on one cube only; it is the one in Section 5 now. The old text with four bridges, a mixed difference and a second cube is kept as `work/bak/round13/sec5.md`. What referee L checked and what is unchanged: 5.1, Step 2 (a) to (e), the path in Step 3, Step 4, Step 6. New: Lemma 7.2 in place of the four bridges, Step 2 (f) with Lemma 7.3, and Step 5.

*Referee M* (files in `work/refM/`; a fresh subagent, who fixed his verdict before he read this section and did not open the folders of the earlier referees), read Sections 1, 2 and 5 as they stood in round 13. Verdict: no failing step in Proposition 5, Theorem 7, Corollary 7.1, Lemmas 7.2 and 7.3 and Steps 1 to 6, after three passes line by line. He looked in particular at the order of the constants K_3, C_4, K_2 in Lemma 7.3, at A_1 Z* om_1 = 4 + o(1), at the uniformity in d, and at losses e^{O(L)} against e^{-L^2/16}. For U(1) the first step that fails is Step 2 (b), as the text says. His points, all accepted:
1. The status of the cube data was overstated. The audit in round 8 covered Lemma 1094 for ordinary boxes only. The draft has twisted boxes only for SU(n) (l. 37114), it says itself that equivariance of the rules at fixed seeds is not assumed (l. 37244), and zeta as a local function of (U, xi) was my own addition. All of this is now proved in Appendix B.
2. The table in Section 0 said "for ALL base sizes"; Corollary 7.1 proves base sides >= 8s.
3. Section 9 said that the proofs of the release are not needed any more. The remark on the least period contradicts this.
4. Two citations of the release (`Bar.exists_above` states only that some admissible value exists above any b, and the rest is the monotonicity of the conditions; the theorem with the quantifiers in its statement is `himalayasV`).
His tests: the identity det(H off ran t) det(L_0)^2 = det(t* t) det(Q_V) in 13 cases with three kinds of W, to 1.2e-12; (5.5) in 27 cases on sides 2, 3, 4 with random phases, to 5e-12; Lemma 7.2 exactly on 272 113 random chains, no violation, worst ratio 1.000; the sums in Step 2 (a) on sides 4 to 24 (differences below 7e-4 for a scalar W(0), constants up to 0.14 for a non-scalar one); lowest eigenvalue of H off ran t 0.141, 0.027, 0.0083 on 2^4, 3^4, 4^4; Phi_G(4n') again; the variance inequality for Gaussian measures (smallest ratio 1.48); and by hand Z* = pi^{-6} (pi/(2 beta))^{9/2} on the one-site twisted box, equal to (5.3).
Not checked by him: that cube data exist for d > 1 (he read only parts of the draft), the Lean release (not compiled), no Monte Carlo, Sections 3, 4, 6 and Appendix A.

**Round 10, on Appendix B.**

After referee M's report I wrote out a proof that the public construction delivers the cube data: Appendix B, with Theorem 8 and Corollary 8.1. It replaces the citation of the draft in Section 5.4.

*Referee N* (files in `work/refN/`; a fresh subagent who did not open this section or the earlier referees' files) was asked to find the first step that fails in Appendix B, and to compare Theorem R, (K1) to (K3) and Lemma B.0 clause by clause with the Lean source. Verdict: no failing step; Theorem 8 and Corollary 8.1 follow from the two stated inputs, Theorem R and Z.minLength = 0; no real gap. He found no overclaim in the transcription of the release and confirmed the remark on the least period by following the source himself. His points, all accepted and repaired:
1. The cells of level zero are z + [-1/2,1/2)^4 in the appendix and x + [0,1)^4 in Section 5. I had written that this makes no difference. As it stood, the clause on signs in (S1) was false. His repair, a translation of the fine lattice, is exact and is now in the text.
2. The least period is a property of the proofs in the release and not of its theorem; the text says so now.
3. A quotient e_A may be 0/0 where a tag has probability 0; such histories do not matter.
4. The spanning tree that fixes the signs has to include the end points outside N(A).
5. beta_N = beta^(N) was used and not listed in Theorem R. It is in the source (`Selected.starts`).
6. Erasing clusters may leave new bad points that are not flags; this is harmless.
7. Constants and units: C_0 + 1 in (K3), a distance 2 in place of 1 in the definition of the marks, a factor ka^C, the units of r_1.
His tests: the exchange argument (B.4) by exact enumeration on 3800 random chains with pins and marks (no violation, largest quotient of the two sides 0.98); Lemma B.5 on 60 chains with hard walls (decay 0.40 to 2.38 per site against the 0.011 to 0.092 of the lemma, so a weak test); the construction in Lemma B.7 in four dimensions for ro = 3 to 8 (C_3 between 10 and 64, often growing by a factor 1.4 to 2 between ro = 4 and 8, so these sizes do not confirm that it is bounded; the proof does); the linearised coercivity in Lemma B.4 in d = 2, 3, 4 (least eigenvalue times l^d between 1.4 and 1.9 for d = 3, 4, independent of the volume); the inequalities between the parameters, which hold for log L >= 801. So B_1 is astronomically large.
Kill test: if b_n did not grow with n, the proof would stop at the bound log |T_n| <= C b_n and at the union bounds that use it.
Not checked by him: Theorem R itself (nothing was compiled), Theorem 7, the draft, and Lemmas B.1, B.6, B.8 by numerical means.

**Round 11, on Section B.11.**

Corollary 8.2, the continuum limit along a subsequence, was added after referee N's report.

*Referee O* (files in `work/refO/`; a fresh subagent, who was asked only for the first step of B.11 that does not follow). Verdict: the corollary holds after a small repair; nothing fatal. His points, all accepted and repaired:
1. The first step that did not follow: "K_{m,M} depends on N only through the couplings". Theorem R, as I had written it, only says that kernels exist for every N. The clause is true in the source (only the noise contains a coupling), it is now part of (R1), and I checked it again there. He also gave a way to do without it (Remark 6 in B.11).
2. "It is node T4" was too strong: T4 in the record speaks of the renormalised local fields.
3. The uniformity in N of the infinite-base limit holds for the flip-even states; for the untwisted base alone there is one more error.
4. "Reflection positive" was claimed for all functions in y_3 > 0; it is proved for those at a distance c_M from the plane.
5. In (d) the covariance matrix W, and with it the Gaussian pair, depends on B and N; the convergence has to be uniform over the class of (G2). It is.
6. In (d) Lemma 1.4 (iii) states no rate; the rate is in its proof.
7. In (c) the base must be large enough for the blocked observable to miss a column of links.
8. Two labels: a comparison of two periods "would be enough" for uniqueness is ARGUED, not proved; in (F34) the condition on r_B has to hold given the fields outside.
He found correct: the density bounds and the compactness, the construction of the Hilbert space, the semigroup and the Hamiltonian, the order of the limits in (c), the order of the choices R, m', B in (d), and Remark 4. His tests: pi^2 R^4 w G(R) = 1.037, 1.013, 1.003 at R = 12, 20, 40 for W = w.1; for random non-scalar W with scalar W(0) 1.060, 0.975, 1.037 at R = 12. For U(1) the argument stops at the first sentence of B.11, because Phi_+ < 1/50 fails (no isolated vacuum).
Not checked by him: Lean was not compiled; Theorems 7 and 8 were not refereed again; the ARGUED steps of Remark 5. While searching he saw three lines of this section.

**Round 12, on Section B.11 with Corollary 8.3.**

Corollary 8.3, the size of the gap, was added after referee O's report.

*Referee P* (files in `work/refP/`; a fresh subagent, asked for the first step of B.11 that does not follow, and for a check of Corollary 8.3). Verdict: nothing fatal; Corollary 8.2 follows as written; the statement of Corollary 8.3 stands, but its proof had one real gap. His points, all accepted and repaired:
1. The gap: I had normalised the observable of Corollary 8.3 to variance 1. The variance contains the number w = W(0), which may depend on N, so the observable depended on N, and a limit of correlations exists only for a fixed one. Repair (his): fix the normalisation independently of N; then the variance lies between two positive constants, and only a constant in the lower bound changes.
2. The proof of (d) uses that the field u of the cube data is the blocked field U_0. This is true by the construction in B.9, but it was not said.
3. "As the thin side goes to 0 in physical units" is a comment, because Theorem R contains no physical unit. The text now speaks of B -> infinity.
4. Two conditions on m' were missing in the proof of Corollary 8.3 (the width of the slab in Lemma 1.4 (i), and the size of the error e^{-m'}).
5. Wording: a gap "of at least" in B.1; finite base sides at the end of the proof; closeness of two limits in Remark 5; the clause on the kernels and the words about the thin side in Section 0; the U(1) test for Theorems 7 and 8 in Section 0; "the ultraviolet part of the route is done" in Section 9.
His tests: the entry 1/(w lap(k)) + O(1/|k|) for 12 random admissible W; rho(T) T^{1/2} e^{pi T/2} from 1.58 to 1.72 for T = 1 to 20; a Monte Carlo simulation of the twisted SU(2) theory at N = 0 (thin side 4, beta = 24) with the observable of the proof: mass 0.7505 at distance 1 against omega_4 = 0.7478, and 0.96 of the predicted amplitude. For U(1) he found the same stop as referee O.
Not checked by him: the proofs of Theorems 1, 2, 7 and 8, the rest of Theorem R, Z.minLength = 0; nothing was compiled.

**Round 13, on Section 5.5 with Corollaries 8.3 and 8.4.**

*Referee Q* (files in `work/refQ/`; a fresh subagent, asked for the first step that does not follow in Section 5.5, in the repaired Corollary 8.3 and in Corollary 8.4, and for a check of the comparison with Misumi's conjecture). Verdict: no failing step; repairs of wording and scope, all accepted:
1. "Neutral" was defined by C_1 = C_2 = 1 alone. Then Corollary 7.6 (a) would be false on a finite base, because of a flip-odd state that is almost degenerate with the vacuum. The definition now says flip-even.
2. "Uniformly in the base" is proved for the lower bound only; the text says now where the upper bounds hold. The proof of Corollary 8.4 gives the neutral upper bound for the lattice theories in the infinite base, which the comparison with the conjecture needs; a sentence was added.
3. "Any twist" was used in Section 5.2 before it was defined.
4. "The coupling at the thin scale is B + O(log log B)" is perturbation theory and is now marked ARGUED.
5. Four harmless places were missing in the list of the places where the twist enters the proof of Proposition 7.5.
6. The script tests 4 box shapes, not 7; the correction to the rate is of the order (log m)/(omega M), not C/m.
7. Labels: results that rest on Theorem R are now called PROVED FROM CITED THEOREM R in Section 0.
His tests: Proposition 7.4 on the two-dimensional Ising model, exactly (29 035 inequalities), and on random two-frame models with a search for violations (about 103 000 inequalities), no violation; (5.11) and (5.12) in an exact gauge theory with the group Q_8; the prefactor of (5.14) for SU(2) by Monte Carlo at n = 1, within 0.03 in log Z; the lift of V^g. For U(1): Proposition 7.4 stays true, its hypothesis fails.
Not checked by him: Theorem R and its source, B.2 to B.8, Steps 2 (d), 2 (f) and 3 of Theorem 7 in detail, Misumi's proofs.

**Round 14, on Section B.12.**

Theorem 9 with Corollaries 9.1 and 9.2 (uniqueness of the continuum limit) was added after referee Q's report.

*Referee R* (files in `work/refR/`; a fresh subagent, asked for the first step of B.12 that does not follow, for the reading of (CONV) in the source, and for false consequences). Verdict: no failing step. His points, all accepted and repaired:
1. The one serious point is a claim, not a step: Section 0 and B.12 said that the crux is "needed for one large cutoff only" and called this weaker than what the brief asks for. The convergence has no rate, so no cutoff can be known to be large enough, and the usable hypothesis is the one of the brief. What is gained is on the side of the conclusion. The text now says this.
2. Section 0 said "all boxes", "every fixed physical size", and gave the result as an abstract implication. It is proved for the boxes of Theorem 9 and for the sizes ks, on the trajectories of the release.
3. Theorem R and (CONV) were cited from two different existence theorems; they are needed for the same histories. The structure `Jewel` of the release contains both; I checked this in the source.
4. The status of (CONV) for the periods used here (read off the proof, not a statement of the release) was not in Section 0.
5. "Do not distinguish the groups" is true of the statement of Theorem 9 but not of the proof, which uses the lower bound for twisted boxes.
6. "Unique" means: no subsequence is needed for one calendar. Independence of the blocking scheme is not shown.
7. In Corollary 9.2 nontriviality is not shown (it is since round 19, by Theorem 12), and the doubling step of the brief is an input.
8. The Claim needs the reflection invariance of BOTH laws, which was not said. His counterexample without it: a lazy random walk on Z/10 and its tilt by e^{c.step} have the same law on loops of length 8, but for c = 1 and k = 2 the left side of (B.17) is 3.53.
9. Several small omissions (positivity of the limit density, 0 < de < 1, b_X depends on N) and two stale sentences.
His tests: that a rule obeying (B.13) which sums to zero on all short loops does so on all long ones, exactly, modulo a prime, on 48 chains (and that this fails without the reflection clause, through the winding number); the four bridges with random states inside the halves (4.9 million cases); (B.14) for k = 2, 3, 4 (15 000 cases) and (B.16) (300 000 cases, attained); no violation. For U(1) no false gap follows.
Not checked by him: nothing was compiled; Theorem R, the proofs of B.3 to B.8 and most of Section 5.3; the doubling step of the brief was taken from the record.

**Round 15, on Section B.13.**

Theorem 10 (the renormalised local fields on the thin twisted torus) was added after referee R's report.

*Referee S* (files in `work/refS/`; a fresh subagent, asked for the first step of B.13 that does not follow, for the reading of (FB) in the source, and for false consequences). Verdict: Steps 1 to 4 and (a), (b) hold; one step in the proof of (c) does not follow as written. His points, all accepted and repaired:
1. The first failing step: "the translations ta_t, 0 <= t in DD, act on the completion of WW_+". Words were built from continuous functions of the blocked fields. A translation by a t that is finer than the lattice T_m is defined after lifting the function to a finer level, and the lift K^_{m,M}F need not be continuous: the mean of a blocked link jumps where the kernel goes over from its regular case to the others (I checked this in `RG/Patch.lean`: the bond rule changes at `predictor_cut`). So the translated word was not a word, and the limits needed for it were not known. Only the common space of local and blocked fields was affected; for words of local fields alone, and so for (B.20), the proof was complete. Repair (his, and simpler than the original): admit all bounded Borel functions as factors; a countable set that is dense in L^1 of the Haar measure is enough, because the noise of the blocking kernel has a bounded density (B.21').
2. "In the form in which it is stated there" was too strong for the comparison with node N4: the fields are the renormalised ones and not the plain sums, and the trajectories depend on s.
3. The remark on U(1) was wrong: Step 1 already uses the lower bound for twisted boxes, which is false for U(1).
4. The status of (FB) for the periods used here was missing in Sections 0 and 9.
5. The list of what is not shown was incomplete (HH^ = HH, rotations, the dependence on the normalisation, no growth bound in n).
6. Small points: multiples of one time step are enough by the spectral theorem; for more than two fields the decay is in the gap between two groups of supports; Theorem 10 belongs to the list of results that rest on Theorem 7.
His tests: (B.21) and the operator bound of Step 3 (ii) in a two-dimensional spin model with a flip in the thin direction, by exact sums: 7330 cases, no violation; with the exponent of one prefactor lowered by a fifth, violations occur. He notes that such a test says nothing about SU(2) or about (FB).
Not checked by him: nothing was compiled; Theorem R, Theorems 7 and 8 and the proofs in Section 5.3 and B.2 to B.9 were taken as given.

**Round 16, on Section B.14.**

Theorem 11 (the two-point function of tr F^2), the remark on a growing base in Section 5.3 and the repaired proof of Theorem 10 (c) were read by one referee, the transcription (INS) by another. Both were fresh subagents.

*Referee T* (files in `work/refT/`; asked for the first step that does not follow, for wrong uses of the inputs, for false consequences, and for numerical tests). Verdict: no step fails. His points, all accepted:
1. An overclaim in the headline: (B.22) contains the number w_N, so the two-point function is that of free gluons only up to a constant that may depend on the cutoff. The dependence on the distance and all of part (b) are not affected. Corrected in Section 0, in the introduction of B.14 and in its Remarks 1 and 3.
2. The theorem is about separations along a direction of the base. This is now said where the result is summarised.
3. In B.13, Step 5, the inequality for finite N holds as written only if all blocked factors of a word belong to one level. Repair: lift them to one level first.
4. Step 2 (a) of B.14 needs that the r_i are twice continuously differentiable. The source has this (field `smooth` of `Regular`); it is now part of (INS).
5. "G(t) is positive for integers t >= s" is more than (a) gives. The value t = s is enough.
6. In the remark on a growing base the list of the places that change was incomplete (powers of k that are absorbed in s^C).
7. (B.21) is used for a mesh of side s/2 and for functions that are not local fields; one sentence on this was missing.
His tests: (B.23) for s up to 64; Claim 2 and (B.26) in a finite box with W not a multiple of 1 and random gauge-invariant forms (the quotient minus 1 goes from 3.4 at s = 4 to 0.07 at s = 16 for radius 1); the identity of the tree gauge; the chessboard step in (B.27) in 24 Ising models; the sums over grids for growing k; a Monte Carlo run for N = 0 on 4x4x8x8 at beta = 200, where the covariance divided by the prediction is 0.989, 0.989 and 0.969 (error 0.02) at t = 0, 1, 2. No contradiction.
Not checked by him: (INS), (FB), (CONV) and Theorem R against the source; Theorems 1, 2 and 8 and Sections B.3 to B.9 beyond what is used here.

*Referee V* (files in `work/refV/`; asked to compare every clause of (INS) with the Lean source). Verdict: a fair reading; no clause is contradicted or unsupported. Two of the clauses need a short step that is mine: real parts of the r_i, and the mixed derivative as the mean of two ordered ones. One reference was wrong: for reference levels 0 the bounds (FB) do not come from the structure `Jewel`, whose reference levels are >= 1, but from the theorem `genuine` for every `Run`. Corrected; I looked up the lemmas that he names. He found no `sorry` and no axiom under `YM/` by a text search. Not checked by him: the proofs of the lemmas; nothing was compiled.

**Round 17, on the whole file.**

*Referee W* (files in `work/refW/`; a fresh subagent, asked to read the whole file as a hostile expert, to find the first step that does not hold, to look for circular dependence and for summaries that claim more than is proved, and to compare the transcription with the Lean source once more). Verdict: no theorem fails, there is no circle in the dependence, and up to Theorem 7 there is no sentence at which he would stop. But several status labels and summaries claimed more than is proved. All points were accepted:
1. The main one. Theorem 8 and everything after it use Lemma B.0 (calendars with short periods). Its proof was "take the proof of a lemma of the release and change one thing", so the lemma was a modified external proof, and this was not in the list of inputs. Repair: the conditions on a calendar are now written out as (P1) to (P6), as part of the transcription, and the lemma has a complete proof.
2. Corollary 9.2 with the number 1/100 uses the doubling step of the brief; this was missing in the statuses.
3. "For every coupling" in the summary of Proposition 7.4 was wrong; it needs one box with Phi_+ <= 1/50.
4. "Node T4 (N4) for small s" hid that every pair (B,s) has its own sequence of couplings.
5. The summary of Theorem 8 did not say for which B, s and calendars it holds.
6. (CONV), (FB) and (INS) were called CITED, although for the calendars used here they are read off from proofs or general lemmas of the release. They now have the label READ OFF.
7. The remark after Theorem 11 combined Theorems 8 to 11 without saying that one and the same history has to carry all inputs. This is now said, with the lemmas that give it.
8. An improvement: the release normalises the rows at momentum zero (`metric_zero`). So the number w_N in Theorem 11, which "might depend on the cutoff", is 1 up to a tiny error, and the constant in (B.22) depends only on B. I checked the clause in the source; it is now part of (R2).
9. Small points: the interval for beta_34 in Corollary 3.2 shrinks with the cutoff, which the summary did not say; "uniform in the base" for base sides >= 4sm only; two textbook facts were not named; a second place in the release that can raise the least period (not on the way that is used); three meanings of the letter K; two stale sentences.
His tests: he derived five steps again (Lemma 7.3 with Step 5, Step 3 of Section 5.3, Lemma B.8 with B.3 to B.6, Lemma B.10 with Steps 1 to 3 of Theorem 9, (B.21) with its use in Theorem 11), and all of them passed; the numbers 13, 57 and 244 in Theorem 1 (12.76, 56.40, 243.65) and FF(t) for s = 16 with his own programs; Theorem R, (CONV), (FB) and (INS) clause by clause against the Lean statements; Z.minLength = 0 on the three routes that are used.
Not checked by him: nothing was compiled; the proofs inside the release and the cited papers; the draft of row 2453; my scripts were not run again; the claims about the literature in Sections 6 and 8.

**Round 18, on the passages that were changed after Round 17.**

*Referee X* (files in `work/refX/`; a fresh subagent, asked to compare the conditions (P1) to (P6), Lemma B.0, the normalisation of the rows, the constant H_0^{-4} in (B.22) and the claim "one and the same history" with the Lean source, and to look at the new status labels). Verdict: no mathematical error. He checked every line of Lemma B.0, derived the constant in (B.22) again (action, covariance, the factor 2 from Wick's formula, the factor tau_0^{-2} in `exponentialEntry`), and confirmed that `metric_zero` is R_0^T R_0 and that it is demanded for every N, period and level. Accepted and repaired:
1. The way to one history that carries all inputs was incomplete: `rodB` needs a `Muse.Plato`, which `freakFare` does not give; it is put together in the proof of `factorShip`, and `squad` needs the `Bandage` and the nest. Remark 1 of B.14 now has the whole chain.
2. The last sentence of the note on (CONV) sent the reader to the final theorem of the release for "the histories of B.1". That theorem chooses its own periods. Corrected.
3. Three sentences in the summaries did not say that the remark on the least period, or (CONV), is READ OFF.
4. Small points: (P6) for integers >= 1; B has to be large in the derivation of (K3); the origin of the bound 2 H^{1/4}; one letter with two meanings.
Not checked by him: the proofs of `Tent.verses`, `offers` and `genuine`; nothing was compiled.

**Round 19, on Corollary 9.3, (F36) and Section B.15.**

*Referee Y* (files in `work/refY/`; a fresh subagent, asked to derive Theorem 12 again and to find the first step that does not hold, to read Corollary 12.1, Corollary 9.3, (F36) and the new sentences in Sections 0 and 9, and to compare `running` and the claims about the dependence on N with the Lean source). Verdict: no step in the proofs of Theorem 12, Corollary 12.1 and Corollary 9.3 fails. The first statement that does not hold was an ARGUED estimate in (F36), on which nothing depends. All points were accepted:
1. (F36) claimed k*(N) of the order (log d_N)^{1/3} from a rate in (CONV) alone. Lemma B.10 also loses the square of the truncation R, for which there is only the qualitative bound (B.18). What the tools of this file give is (log log d_N)^{2/3}.
2. (F36) said that no statement of the release compares two periods at the same bare coupling, and that a rate would have to be proved from the beginning. Both were too strong. The release has such comparisons in perturbation theory, and it has explicit rates for the Gaussian data and an abstract stability scheme.
3. Overclaims in the summaries. One cutoff is enough only for sizes k <= k*(N). "Complete for the blocked fields" hid that rotation invariance and the independence of the calendar are open. "Not trivial" means that there are states besides the vacuum, not that the theory is not Gaussian. The units are those of level zero, and the bound for Phi has to hold on the trajectories of the release. Several vacua are not excluded by Remark 3 of B.15, except for the observables used there.
4. Theorem 12 (d) uses the field `running`, which was not part of the transcription. It is now (R3).
5. Four steps in the proof of Theorem 12 were right but too short: (B.28) for all R >= R_0, the smallest eigenvalue of the covariance matrix, the trace term in Pr, and reflection positivity in finite boxes. They are now written out.
6. Small points: "has some spectrum in"; Corollary 9.2 is conditional; (FB) is needed in Remark 4 of B.15; the density of the flags; one stale reference.
His tests: K' - K for three colours, holonomies and W not diagonal on s = 2 (rank 0 or 6, trace 6.05; the bounds are 12 and 30); (B.28) and pi^2 R^4 G(R) (1.09 at R = 8, 1.02 at R = 16); part (a) for N = 0 by simulation on 6^4 at beta = 400; the chessboard step in 200 Ising tori; the bound for glued sums in (F36) (largest quotient 1.22, 4 is claimed). No contradiction. In the source he confirmed `running`, `slopeConstant` and the Casimir number 8.
Not checked by him: the transcription of Theorem R and the Lean proofs; B.2 to B.8, B.14, Section 6 and Appendix A; the exponent exp((log d_N)^{1-eps}) in (F36); Remark 4 of B.15 beyond plausibility; the claims about the literature.

---

## 8. Lines that failed or are blocked

- **(F1)** Sharpening the doubling step improves constants only (Section 1 is the cleaned form).
- **(F2)** Joint analyticity of the continuum torus partition function in the four sides follows from reflection positivity (ARGUED) and holds for gapless theories too. No use found.
- **(F3)** The four-dimensional twisted box (1,1,1) at weak coupling: isolated vacua, no logarithm (ARGUED). Gapless theories with adjoint matter share the small-box data, so small-box data alone cannot decide a gap.
- **(F4)** An environment-adapted Jensen bound for twist free energies. For the 2D O(N) model it gives the exact one-loop slope (N-2)/(2 pi) and none for N = 2 (second-order computation by hand, ARGUED), but it stalls at stiffness of order one, because the effective conductance of
  a random short-range environment stays positive. The posted O(4) paper subtracts the current covariance and goes to arbitrarily small stiffness, so in 2D it supersedes this. In 4D gauge theory my version has a quadratically divergent cost.
- **(F5)** Transfer of the 2D annulus estimate (Proposition A.3) to 4D gauge theory. Blocked (ARGUED). The estimate needs a nonabelian group of rotations that act at one site and leave the on-site weight invariant. In four-dimensional pure gauge theory the only global symmetry of this kind is the centre one-form symmetry, which is abelian.
  Rotating one layer of links by a constant colour rotation has a fixed cost per site, because the colour frame is locked to the neighbouring layers by the ultraviolet part of the curvature.
  A shift of the links, U -> e^B U, is an exact symmetry of the Haar measure too, and the sum over momenta would again give a logarithm (int d^4 p/p^4). But the plaquette background that it produces is a covariant curl, which depends on U. So the identity (A.2) does not close: the terms with one fluctuation of U and one B are of the same order as the logarithm (ARGUED).
  The record has the matching negative result for pinned cells (`library/gap-pinned-cell-gauge-max.md`, Proposition B', checked there by two models): already a pure gradient of fixed colour has a positive response, so there is no bound by the classical curl energy.
- **(F6)** Charged decay implies neutral decay? No: nonlinear O(n) models with the same symmetry have first-order transitions (van Enter and Shlosman, arXiv:cond-mat/0205455), and the product test K1 of row 1053 is a counterexample on the face. A proof must use something about the specific weight in the neutral sector.
- **(F7)** A differential inequality |d Phi/d beta| <= C Phi log(1/Phi) with C free of the box size would give a crude lattice exponent c = C. Theorem T of the record tolerates it if C < (1 + p/4) c_1, c_1 = 3 pi^2/11. The trivial bound has D^4 in place of C. No proof; it is a form of the crux.
- **(F8)** The two-cutoff comparison (A1): blocked on file (rows 1586, 1596). Zero-free strip plus harmonic measure: rate 2 c_1, too large.
- **(F9)** Doubly flat corner beta_12 = beta_34 = infinity: already row 1189, and no gap is proved there, so there is nothing to unfreeze. Paired anisotropy with small mixed coupling: public (Shen, arXiv:2611.39042).
- **(F10)** Free boundary conditions in one direction, to kill the flux sectors of Section 4 without an elongated box. The free partition function is a moment <v, T^m v>, not a trace; its log-convexity cannot see near-degenerate states orthogonal to v. FAILED as a criterion.
- **(F11)** 't Hooft twist in the 12-plane for the same purpose. The trace becomes signed, and doubling turns the twist off. FAILED.
- **(F12)** Uniformity of Theorem 4 in the longitudinal continuum limit. The one-link response s_k grows like a power of log(1/a), and the bound used for the second-order term does not weigh high energies. Not a proof that it fails; the method here does not give it.
- **(F13)** From the sheet region to the isotropic theory: block the isotropic theory in the 12-plane up to length e^{(pi + delta) beta}. Numerologically attractive, since pi < 4.04, the exponent that Theorem T allows. It needs the neutral sector of strongly coupled sheets. GUESS only.
- **(F14)** An area law on the face at all beta_34 from Theorem 6. I believed this for a short time and it is wrong: rotating the edges at a layer of transverse sites moves a flux sheet to the next layer and does not remove it. A flux twist needs a colour axis that is covariantly constant on a three-dimensional set.
- **(F15)** An exact Haar-preserving shift of the spatial links along the axis of a Polyakov loop. In the isotropic theory it bounds a flux free energy by C beta N_1 M_4/N_2. It works for U(1) as well and has no logarithmic gain, so it is not selective.
- **(F16)** Integrating the specific heat: int (-e'(beta)) d beta <= 1 gives, for every t > 0 and all beta outside a set of measure t, a zero-momentum energy correlation of at most 1/t. This is not enough for Phi, which needs the difference between two box sizes.
- **(F17)** Durhuus-Frohlich slabs with arbitrary external fields: uniform decay should be false, because an abelian background leaves an XY phase (ARGUED). With a field on one side only it holds.
- **(F18)** Theorem 2 with an explicit beta_0(n) of order log n, which would be a cutoff-uniform statement on the thin torus. It needs a multiscale analysis (Balaban's class of methods). Theorem 7 shows that such an analysis on one small periodic cube is enough, and Appendix B takes it from the public construction.
  For beta >= C (log n)^p, still far above the physical trajectory, a way without a renormalisation group may exist (GUESS, not carried out): in the Landau-type gauge D* a = 0 minus the logarithm of the Faddeev-Popov determinant is convex (in the continuum form the operator is linear in a), and one could hope that the Hessian of the action is at least (1 - C delta) L_0
  as long as a is small, <= delta, in a scale-invariant norm. Then the measure would be log-concave there, and the Brascamp-Lieb inequality would give Gaussian bounds for all n. I doubt this for typical rough fields: the terms with d a are controlled by a norm of the type BMO^{-1}, but the term with a commutator [a, a] needs a separate bound on a product of two fields, which is not a convex condition.
  Missing besides: (i) that the rest of configuration space has small total weight, which is the problem of large fields at every scale; (ii) covariance bounds for plaquettes without a loss n^{C delta}. Even then the running coupling at the thin scale would tend to 0.
- **(F19)** The face at larger beta_34. For beta_34 >> xi^{-2} (xi = the correlation length of one sheet) neighbouring sheets lock at a length of order beta_34^{-1/2} < xi, and the system behaves like the four-dimensional theory with coupling beta - (1/pi) log beta_34^{-1/2} on the coarse transverse lattice (ARGUED).
  So the interval of Theorem 3 is the strong-coupling region of that theory in other variables, and going further meets the same difficulty as the isotropic problem.
- **(F20)** The twisted box with n_12 = n_34 = 1. The ratio r(L) = Z_twisted/Z_periodic behaves like (L Lambda)^{11/3} for small L, because the classical minimum of the twisted sector is a half-instanton with action pi^2 beta (ARGUED). An inequality r(2L) >= (1 + delta) r(L) as long as r is small, with any crude delta > 0,
  would bring r to order one at a finite physical size. It is selective: for U(1) r does not depend on L. It amounts to a lower bound on the difference of the mean actions of the two sectors. I found no proof. Convexity of log r in beta, if it were true, gives only L of order e^{C beta log beta}. GUESS. And r of order one at one scale is not yet a gap.
- **(F21)** A better threshold in the doubling criterion. Even the optimal threshold needs a box of size about the inverse deconfinement temperature, which is outside perturbation theory (ARGUED). So constants do not matter for the crux.
- **(F22)** A computer-assisted proof for one box. The integral has 10^4 or more dimensions, and the renormalisation group analysis that would connect it to the continuum has no explicit constants. Not attempted.
- **(F23)** SU(3) on a thin torus with twist. Doubling both thin sides keeps the twist (4 = 1 mod 3), so one could hope to double in all four directions. But a twist in a plane that contains direction i makes the trace in direction i signed, so P_i >= 0 fails. Summing over all twists restores positivity and brings the periodic sector with its zero modes back. There is also a simple reason why no doubling inequality can hold in the twisted directions: for small sizes the perturbative value of Phi there changes little from L to 2L, while a bound of the form C Phi^2 would force it down. FAILED.
- **(F24)** An exponential rate for the charged sector of the face by comparison inequalities. Given the neutral variables, the charged variable at x_0 is an O(4) spin in an external SU(2) gauge field, and I know no comparison inequality for normalised correlations of such a frustrated model. FAILED on this way. I first wrote here that superpolynomial decay is therefore the end; that was wrong twice. OpenAI's O(4) paper has the exponential rate for exactly such environments, by coarse orientations and disagreement percolation ((3.61) there), and local Ward identities do it without any inequality (Theorem 6 (c)).
  A first version of that iteration, with a fixed neighbourhood of all earlier points as the region, loses a factor n! and gives only exp(-r/(log r)^{1+kappa}); radii that grow with the age of a point remove the loss.
- **(F25)** The doubly flat corner beta_12 = beta_34 = infinity as a seed for weak coupling in all six planes (Theorem 4 has weak coupling in five). Its charged half is covered by Theorem 6. Its neutral half is open, and for the same reason as on the face: the couplings of the embedded sign and angle variables are frustrated, so there is no analogue of Lemma A.4.
- **(F26)** Reading (UV-tw) directly off the October release. It has an exact identity for the partition function, but on equal-sided periodic tori and with constants that may depend on the period. Theorems 7 and 8 are the way around this: one cube of a fixed size is enough.
- **(F27)** Long boxes (a, a, a; K a) for the isotropic criterion, in the hope that a small cross-section is enough. P_1 grows linearly in K with the coefficient E_0(2a,a,a) - 2 E_0(a,a,a) (E_0 = ground-state energy of the cross-section). It is small only if the cross-section is already larger than the correlation length (ARGUED). No gain.
- **(F28)** (UV-tw) by continuity in beta at fixed n, starting from Theorem 2. The trivial bound on the change of the gap allows a step of size about n^{-4} in beta. A better step needs the smallness of the response to one plaquette, which is itself an ultraviolet statement. FAILED.
- **(F29)** Theorem 4 uniformly in the longitudinal continuum limit, that is, at a fixed small ratio e^2/M^2 (e^2 = 4/(beta_12 a^2), M = the physical mass of the sheets), which would pass your second test in two directions. The Coulomb energy of the matter, V = (1/2) int E^2 >= 0, has a vacuum expectation that diverges like log^2 of the cutoff. That alone does no harm, because extensive constants cancel in Phi.
  With the heat-kernel action for the 12-plaquettes, log Z is convex in 1/beta_12 (Cauchy-Schwarz for Schatten norms), so the lower bound for the doubled box is free. What is missing is ONE upper bound (ARGUED: the rest of Section 4 then goes through): for a strip of fixed physical width, inf spec(H_matter + (e^2/2) V) >= E_0 + (e^2/2) <V>_0 - O((e^2/M^2)^2 M), uniformly in the cutoff.
  The soft bounds I have (Z in a gauge field is at most Z without it; the second derivative in the gauge field is at most the bare beta) lose a power of beta = O(log(1/a)). They suffice for all momenta above M beta^p. Between M and M beta^p one needs the running stiffness of the sheets in a rough gauge background, which I cannot extract from the O(4) papers.
  *A reduction (PROVED, elementary).* The dynamical problem can be replaced by a static one. Let H = exp(-(eps/2) sum_l E_l^2) be the slice operator of the heat-kernel action (E_l^2 = minus the Laplacian in the link l) and S the matter operator of (4.3). The Araki-Lieb-Thirring inequality Tr (B^{1/2} A B^{1/2})^n <= Tr B^{n/2} A^n B^{n/2} gives

    Z(n, w) = Tr_inv (H^{1/2} S H^{1/2})^n <= Tr_inv (S^{n/2} H^n S^{n/2}):

  all the noise of the gauge field may be moved to one time. If n is much larger than the correlation time of the matter, S_U^n is mu_1(U)^n times the projection on Omega_U, and what is left are expectations of exp(-(n eps/2) sum_l E_l^2) in the states F(U) Omega_U of the decoupled sheets. So the missing bound follows from this statement, which contains no dynamical gauge field:
  E exp(-(n eps/2) sum_l E_l^2) <= (1 + small) exp(-(n eps/2) sum_l E[E_l^2]) in these states, uniformly in the cutoff, for a width w of many correlation lengths and n eps w of order one (up to logarithms). By Gauss' law E_l is a matter charge plus a constant. The mean diverges like log^2 of the cutoff, the variance of (1/w) sum_l E_l^2 should be of order 1/(w M) (ARGUED).
  A proof needs an upper bound for the four-point function of the charge density at all scales, sharp up to a constant factor also at scales close to 1/M. The stiffness iteration of the O(4) paper loses a factor exp(C (beta log beta)^{1/2}) in the scale, which is too much there. Its block transformation is sharp (at every depth the running coupling is known within a factor 2), but it is carried out for the partition function without charges; one would have to repeat it with a rotated line. Not done.
- **(F30)** An area law for Wilson loops in the 12-plane for ALL beta_34, with beta_12 >= B_0(beta). It would be confinement in one plane with all six plaquette couplings as large as one likes, which is false for U(1). Expected string tension 3/(2 beta_12), because by Theorem 6 the matter at each transverse site cannot screen smooth flux beyond its own correlation length, whatever the neutral variables do (ARGUED).
  Only uniformity in the number V of transverse sites has content. For fixed V there is an area law at all couplings, for U(1) too (PROVED in one line, on a longitudinal plane without holes): multiply the links U_mu(u,x), mu = 1, 2, by a sign that depends only on (u,mu) and average, as in Step 5 of Section 2.2. This gives |E W(C)| <= tanh(beta_12 V)^{area}. (This is the bound (40) of Misumi, arXiv:2612.00849, with the same proof. Exact check with the group Z_4 and V = 2, script `work/scripts/check_fixed_T_area_law.py`.)
  A useful exact fact: let f be odd under the centre flip of the 2-links of a slice, and P_j the conditional expectation, in the vacuum measure, given everything outside a block j of the 2-axis. The flip can be done inside the block, so P_j f = 0. In the Hamiltonian setting the energy of a flux line is therefore at least the sum over the blocks of their local Poincare constants for odd functions; linear growth comes for free.
  What I could not get is a local constant that does not depend on the transverse volume. One transverse site at a time cannot work: the frozen neighbours act on the links at x_0 like an external field, the flux can end on them, and given the neighbours the loop has only a perimeter law. With all sites at once the flux can sit at any of them, and the trace bounds lose the logarithm of their number, as in (F31).
  *What a second attempt showed.* (i) Freeze all fields on the layers u_1 in N Z. The slabs between them are then independent, and |E W(R x T)| is at most the product over the T/N slabs of the norm of the map X -> E[V(0) X V(R)* | layers], V(u_2) = the line of N links at (u_2, x_0) (Durhuus and Frohlich). So it is enough to have decay of V in one slab, for all values of the layers.
  (ii) The obvious next step is to show that V(u_2) is almost Haar distributed given everything else, and to run a percolation argument on cells (block of u_2, x). This cannot be enough, because the first half is true for U(1): in a cell of N heights and 2l columns with everything outside the cell and at the other sites frozen, turning the line by an angle th costs at most C th^2 (beta_12/(N l) + beta l/N) if the angle is spread over all heights,
  so V is almost uniform when N >> beta l and N l >> beta_12 (elementary; Gaussian check in `work/scripts/check_u1_cell.py`), and weakly coupled U(1) has no area law. The reason is that functions which are odd under the centre flips at a neighbour need not be functions of its V: the flux line may break up over the heights.
  (iii) For SU(2) a break point of the flux line carries colour charge of the matter, so Theorem 6 makes it unlikely. A proof has to use this at every step, together with the response of the matter to a rough gauge field to second order in beta_12^{-1/2}: a row has about beta_12/N bonds, each with a current whose mean is of order 1/beta_12 before cancellations. I see no short way to do that. Not done; and it says nothing about the gap.
- **(F31)** The area law from one good box (Theorem 1 plus centre symmetry). At fixed transverse size it follows by doubling the directions 1 and 2 only. With growing transverse size the doubling inequality loses the Casimir energy of the whole transverse plane, and I get only an exponent of the form area/log(transverse size). Not a theorem here.
- **(F32)** The thin torus without the twist, as a seed. For small s the holonomies in the thin directions are massless at tree level. Integrating out the other modes leaves a two-dimensional SU(2) theory with two adjoint scalars, whose own mass scale is g(s)/s and which is strongly coupled at that scale (ARGUED). So there is no explicit model to compare with, and the seed itself would be a nonperturbative problem.
- **(F33)** Uniqueness of the continuum limit in Corollary 8.2: CLOSED in round 14 by Section B.12. For the record, the attempts that failed before, all of which tried to bound the trace at a length t_0 < s uniformly in N: (i) one level at a time (the crude bounds for the density of U_M are far larger than the inverse of the error of the reverse rules); (ii) the softness of the kernels alone; (iii) the transfer operators of the limit (a part of the trace at length s could escape to infinite energy); (iv) comparing the periods s and s/2 at one bare coupling (the release gives the prices of the couplings only up to b_m^{-1/10}, which is not summable);
  (v) a mean reflection defect of thin slabs on X; (vi) the local rules on a smaller box (they give only lower bounds). What was missed: the bound is not needed. It is enough that the kernel at the distance s/4 is rarely much larger than g(x) g(c), and this follows from convergence in L^1 on a product space (Step 1 of the proof of Theorem 9).
- **(F34)** A string tension on the thin twisted torus, uniform in the cutoff. REDUCED to one inequality (proved); the inequality itself is only ARGUED.
  *The reduction (PROVED, elementary).* Let a = 2^k . 8s, and let Z_+- = (Z^{10} +- Z^{11})/2 on the box (2s,2s,a,a). These are the traces of T_3^a over the flip-even and the flip-odd states; the same holds for direction 4. Put q = Z^{11}/Z^{10}, so Z_-/Z_+ = (1 - q)/(1 + q). As Tr A^2 <= (Tr A)^2 for A >= 0, doubling one side of the base replaces Z_- by at most Z_-^2. And Z_+ >= exp(f . area) on every base, by Theorem 1 (b). So on the base (2^i a, 2^j a)

    log(Z_+/Z_-) >= 2^{i+j} ( log((1+q)/(1-q)) - E ),   E = log Z_+ - f a^2 <= theta^{2^k}/39,   theta = 13 Phi_+(8s) <= 0.26.

  With i -> infinity: a flux line that winds around direction 4 has an energy of at least sig times its length, sig = (2q - E)/a^2, for the lengths 2^j a. So a string tension that is uniform in the cutoff follows from ONE bound q >= theta^{2^k}/39, for one k and all N.
  *What would give the bound (ARGUED).* The representation (R2) on the tori (2s,2s,a,a) with the twists (1,0) and (1,1), with the same constants. The release states it for periodic cubes only. Its construction is local and does not see the centre, so I expect no difficulty; but it cannot be cited. Take a level m with d_m between B^{1/4} and ka_0 B^{1/4}. Let V be a field with the twist (1,0) and |1 - V_p| <= t_m for all p (this has probability >= 1/2, as in Lemma B.1). Change it over a square of the base of side about B^{1/4} (lattice units of T_m), for all points of the thin torus,
  to a field with the twist (1,1) whose plaquettes are at most C B^{-1/2} < tau_m away from 1; this can be done skeleton by skeleton, the last step being Lemma B.7. By (R2) it costs at most ka^C H_m^2 in F_m for each of the n <= B L^C changed sites, and the phase space costs C n log B. So q >= exp(-B^{1+eps}) for all N and all a <= B^2 s, and theta^{2^k} is much smaller than this if 2^k = B^{1+2eps}.
  *Why it does not follow softly from what is proved here.* By Theorem 9 q has a limit for N -> infinity, and one only has to exclude the limit 0. In that case the limit theory on the base torus would be an equal mixture of two sectors that the flip exchanges, and the sector could be read off from the fine fields in any slab. Reflection positivity and the crude bounds (B.2), which do not depend on N, do not contradict this. Lemma B.8 does not either: its error over a distance of the order s is at least e^{-C s d_m} at level m, while the insertion of a flux by a shift of the links costs e^{-C(B + (s d_m)^2)} there, which is smaller at every level. With periodic cubes alone one would need the decoupling for EVERY good field U_m, and not only on average.
  *What it would mean.* Together with Corollary 8.3 a gap and confinement in the two large directions, in the continuum limit. It would say nothing about large s, and it is a weaker sign than it looks. For U(1) on R^2 x T^2 the area law in the large plane is true and elementary: averaging over signs, as in Step 5 of Section 2.2, gives |<W(C)>| <= tanh(beta n^2)^{area} for every group that contains -1, and the true tension of U(1) is of the order of the coupling divided by s^2, that of two-dimensional Maxwell theory. So an area law on the thin torus does not tell the two groups apart. For SU(2) with the twist the expected tension is of the order exp(-4 pi^2/g(s)^2)/s^2, from centre vortices (Tanizaki and Uensal, arXiv:2201.06166; ARGUED in the literature).
- **(F35)** Uniqueness of the local fields in Theorem 10 (NOT CARRIED OUT; an ultraviolet question that says nothing about the gap).
  *Uniqueness.* One would compare the means E[O_N(x) | U_m] at a fixed level m for different N on the thin torus. On periodic cubes the release has their convergence. To carry it over one needs Lemma B.8 with a weight: the decoupling of far regions for the unbounded functions G_j = E[O_N(x) | U_j], whose size on fields with flags grows like a power of d_j. The error eps_j of Lemma B.8 is far smaller than any power of 1/d_j at late levels, but the flags themselves are not that rare. So one needs first moments of |G_j| from the polymer expansion with absolute values. I expect two or three pages.
  *Nontriviality* was the second half of this entry until round 15; for tr F^2 it is now Theorem 11. What I had missed: I took it for granted that the coefficient of tr F^2 is fixed at a late level, because the calendar of the release starts at stage 4 and the normalisation needs a stage >= 7. But the calendar may start at stage 7. Then the field can be normalised at level zero, where the law on the thin torus is explicit.
- **(F36)** Two cutoffs with a rate (round 19). NOT CARRIED OUT; blocked by an ultraviolet estimate that does not exist, and of limited value for the crux.
  *Aim.* Corollary 9.3 with an explicit k*(N): then ONE bound Phi <= 1/200 at one coupling, in a box whose physical size may grow with the inverse lattice spacing, would give the gap for all large cutoffs. This is what Theorem T of the record wants to do; its premise (A1) is the comparison of two cutoffs.
  *What a rate on the one small cube X would give (ARGUED).* Suppose (CONV) held with d_TV <= C(B,s) d_N^{-kappa} for the laws of U_m for N and all N' > N. Lemma B.10 loses a factor exp(C L k^3) (the traces of the cross-section) and the square of the number R at which the kernel is truncated. A rate in (CONV) says nothing about R, which comes from the qualitative bound (B.18). The crude bounds (B.2) give log R of the order exp(C (L k^3)^{1/2}), and with that only k*(N) of the order (log log d_N)^{2/3}. (An earlier version claimed (log d_N)^{1/3}. For this R would have to be polynomial in exp(L k^3), for instance by a uniform bound for the trace at the length s/4, and the attempts at such a bound failed, see (F33). Found by referee Y.) A better transfer to large boxes seems possible: work at a level M = N^sig, 0 < sig < 1, with the pair (U_M, zeta); average over the seeds zeta cell by cell; and treat the dependence on U_M by a reflection trick without probability: if a sum of local terms that respects the symmetries is at most de in absolute value on ALL good fields of the box that has the side s in one direction, then it is at most 4 k de on all good fields of the box with the side ks (glue the halves of the arcs to their mirror images, as in the identity (B.15)). This needs a decoupling of far regions in the renormalisation step which holds for every good field U_M, not only on average, and an expansion in clusters of flags. I expect that it would give k*(N) = exp((log d_N)^{1-eps}) for every eps > 0.
  *A mistake of mine on the way.* I first thought that at a level M = eta N there are no flags on the whole box, so that no clusters are needed. This is false: H_M = exp((log log b_M)^2) grows more slowly than every power of b_M, so the density of the flags, which should be of the order exp(-c H_M^2) (Lemma B.1 gives the upper bound exp(-H_M^{1/6})), is far larger than d_M^{-4}.
  *What stops it.* The release proves that its one-step maps converge for N -> infinity and gives no rate: the statements on the dependence on N in `FullVolume/Glide`, `FullVolume/Auvi`, `FullVolume/Artes` and `FullVolume/Train` that I found are limits. Explicit are the contraction factors for two histories with the SAME one-step maps, the cutoff rate of the Gaussian covariance (`Dtail_bound` in `Extension/UV/FreeTail.lean`), and an abstract scheme for the stability of a flow with conditions at both ends (`Extension/UV/Tail.lean`; referee Y found no use of its final theorem elsewhere). What is missing is a rate for the one-step maps at finite N against their limits. Finite tori are compared with the infinite lattice in perturbation theory (`full` in `Integration/WilsonConditionalTaylorBulkLimit.lean`, a limit at every order, without a rate; `move` in `Further/PHYSICAL_PERIOD_LIMIT_F933/Paintings.lean`, the one-loop response of one step, with an exponential rate). A nonperturbative comparison of the densities of two periods at the same bare coupling I did not find. (An earlier version said that nothing at all is there. Corrected after referee Y.)
  *Why it would not reach the crux.* Even k*(N) = d_N^kappa would only relax the crux to a bound exp((1 + kappa) c beta) for the correlation length, c the exponent of asymptotic freedom. No upper bound of any kind for the correlation length is known at large beta. A rate makes the target larger; it does not give a way to hit it.

---

## 9. What is weak, and what I could not check

1. **The mass gap is not proved, and the isotropic crux is where it was.** No estimate here bounds Phi for the isotropic theory at a fixed physical size. What is proved about the isotropic theory in large volumes is convergence (Theorem 9) and the easy half of the expected law, an upper bound for the gap (Theorem 12); neither says anything against a massless theory. Every gap proved here is in a corner of coupling space or on a thin torus. No argument here connects such a corner to the isotropic continuum limit.
2. **Theorem 2** holds only for beta >= C(eta) n^44. The running coupling at the thin scale then goes to 0, so it is a statement about nearly free fields. C(eta) is not computed. A gap on the thin torus is no evidence for four large directions (Pin(2), Remark 3 of Section 2.3). For fixed n, part (b) overlaps with Misumi's paper, of which I read the statements only.
3. **Theorems 3 and 4** live where the coarse transverse lattice is effectively at strong coupling, although the bare couplings are large. The transverse correlation length on the face is below 1.5 lattice steps there. In d = 4 the coupling beta_34 must be tiny. The constants n_0, lambda_0 and B_0 exist, but Appendix A gives them only with absurd sizes; useful sizes need the unrefereed bound (H).
   Nothing is uniform in the longitudinal continuum limit, except Corollary 3.2, which is conditional.
4. **Appendix A** follows a posted, unrefereed OpenAI paper. I derived it again, and a referee derived it a third time and tested the identities numerically. All of us are language models of the same family, so this is not the same as an independent human check.
5. **Corollary 3.2** depends on the proof of Theorem 9.2 of the long O(4) paper. I read parts of that paper and did not verify its stiffness iteration.
6. **Theorems 7 and 8.** Theorem 7 is an implication, and Theorem 8 provides its hypotheses from Theorem R, which I transcribed by reading the Lean source of the release, together with the conditions (P1) to (P6) on a calendar. No machine checks this transcription, and the release itself was not compiled here. The calendars used here are those of Lemma B.0; its proof is written out in B.1. That the least period in the list of requests can be 0 is READ OFF from the source and is not part of a statement of the release. The constants B_0, B_1 are not computed. The thin side is small in physical units, so this gap says nothing about four large directions. The continuum limit of Corollaries 8.2, 8.3 and 8.4 is one for the blocked fields. It uses one more clause of the transcription (the blocking kernels of different N differ only in the couplings), which I read in the source. Uniqueness (Theorem 9) uses in addition (CONV), the convergence on one periodic cube; the release states it for its own calendars, and for the ones used here it is READ OFF. Theorem 10 on the renormalised local fields uses (FB), the bounds of the release at separated points on periodic cubes, which I also transcribed from the source; like (CONV) the release states them for its own calendars, and for the ones used here they are READ OFF. Theorem 10 gives limits along subsequences only. Theorem 11 on the two-point function of tr F^2 (for separations along a base direction) uses (INS), the exact formula for insertions at level zero, and the normalisation of the rows in (R2). (INS) is the longest single piece of transcription in this file, and it is READ OFF: it relies on the general lemmas of the release for calendars that start at stage 7, which its final theorem does not use. Rotation invariance is open.
7. **Neutral observables on the face** beyond lambda_0 are open, and Theorem 6 says nothing about them. The examples in Section 6.2 show that charged decay cannot give neutral decay without a further property of the weight. The rate in Theorem 6 (c) is explicit but far from the expected one (exp(-C beta^2) instead of exp(-c beta)), and with an enormous C: for r beta = 1 the annulus bound (a) says something only on scales N with log N of order 10^5 or more (referee H's estimate of C; an earlier referee had 10^9 with other cut-off functions).
8. **Remarks marked ARGUED** are not proofs. The main ones: other groups in Theorem 2, the size of B_0, the failure of target (17) for small T, and most of Section 8.
9. **No machine check.** Nothing here is in Lean. The textbook facts (Ginibre, Griffiths, Fortuin-Kasteleyn-Ginibre, Jentzsch, min-max, the chessboard estimate, Hoelder's inequality for traces, Poisson summation) are used as known. The numerical checks by me and by the referees test identities and constants on small systems. None of them tests the conclusions of Theorems 3, 4 or 6, whose sizes are out of reach.
10. **Novelty** was searched for only in part. I did not open the preprints zenodo 23777759, 24117822, 24117469, 18824739, 18906249, 20509758, 19456988 and hexagonmath.org 2611.00543. Of arXiv:2610.16824, arXiv:2611.04908 and arXiv:2611.01532 I read the introductions and the statements, not the proofs; of OpenAI's paper on the O(3) continuum limit only the introduction and Section 2. preprints.org 202611.1282 refused access. For what is open on your side I relied on the record (rows 862, 1053, 1077 and the rows that cite them).
   For the two-dimensional by-product in Section 6.3 my search was short; anybody who wants to use it should have it checked by a specialist first.

*If somebody continues from here,* these are the concrete open inputs, in the order in which I would try them. None of them is easy.
- Node T5 of Route T, the way from small s to all s. Given the release and what is READ OFF from its lemmas, Corollary 8.1 gives the ultraviolet input of the gap for small s, Corollaries 8.2 and 9.1 a unique continuum limit of the blocked fields, Theorem 10 limits of the local fields along subsequences, and Theorem 11 the two-point function of tr F^2 at the scale s. (Side questions: whether the limits of the local fields are unique, see (F35); and a string tension on the thin torus, which (F34) reduces to one bound for the quotient of two twisted partition functions.) Route T also has ONE sequence of couplings for all small s, while here every pair (B,s) has its own; this is a second thing that is missing. What is left for large s is the crux again, in the form of Section 5.4, item 6. (Worth doing besides: an independent check of Appendix B against the Lean source, best of all by a machine.)
- A bound for the charge density of the sheets, the static problem at the end of (F29). It would make Theorem 4 uniform in the longitudinal continuum limit at a small fixed ratio e^2/M^2, that is, it would pass your second test in two directions; the transverse lattice stays. The area law of (F30) is a neighbouring question.
- The neutral half on the face at larger beta_34 (FACE-SG). For large beta_34 it has the same difficulty as the isotropic problem (F19), but the charged half is out of the way.
- A crude bound on the correlation length of the isotropic lattice theory, exp(c beta) with c inside the tolerance of Theorem T of the record (F7, F13). Theorem T has other open premises besides, among them the comparison of two cutoffs (A1). (The bound from below, with the exponent 3 pi^2/11 of asymptotic freedom, is Theorem 12.) This is the weakest form of the crux that I know, and I have no idea how to prove it. (For the comparison of two cutoffs, Corollary 9.3 gives a version without a rate. A rate would need an ultraviolet estimate that the release does not contain, see (F36).)

---

## Appendix A. The two-dimensional input, proved

### A.0 What is proved, and whose argument it is

z_beta and Delta_beta(n) = 4 log z_beta(n,n) - log z_beta(2n,2n) are those of Section 3.1 (nearest-neighbour O(4) model on tori).

**Theorem A.** Let B > 0. There are A_0, m_0 > 0 and an integer N_B, depending only on B, such that for the O(4) model on every torus whose two sides are multiples of 5 N_B and at least 10 N_B, with
arbitrary bond strengths b_e in [0, B]:

  0 <= E[q^1_x q^1_y] <= A_0 exp(-m_0 dist(x,y)),     (A.0)

dist = the sup-distance on the torus.

Consequently sup over beta in [0, B] of Delta_beta(n) tends to 0 as n -> infinity through multiples of 10 N_B. In particular:

**(H')** *for every B > 0 and eta > 0 there is an n_0 with 0 <= Delta_beta(n_0) <= eta for all beta in [0, B].*

(H') is all that Theorems 3 and 4 need. It is weaker than the bound (H) of the O(4) paper (no rate in beta), and it does not use that paper.

*Credit.* A.2 to A.4 are the argument of OpenAI, "Exponential decay in two-dimensional classical O(n) models" (23 Sept 2026, posted, unrefereed), Sections 2 to 4. I checked it line by line and rewrote it with three changes:
a general local symmetry in place of the spin model, arbitrary pins in place of constant ones, and tori. (Lemma A.1, Proposition A.2, the test family in A.3 and Proposition A.3 correspond to Lemma 2.1, Proposition 2.2, Lemma 3.2 and Proposition 3.1 there. New, compared with that paper, are the arbitrary pins in the annulus and the on-site term rho_0.) A.5 is the case of bond energies of Section 2.2 of OpenAI, "Exact mass asymptotics for the two-dimensional O(4) lattice model"
(5 Oct 2026, posted, unrefereed), with a shorter proof. A.6 is the integration in the coupling of the O(4) paper. An independent proof of the spin decay is Ding, Huang and Yang, arXiv:2611.04908 (I did not check it).
Oshikawa, arXiv:2610.41256, already has the family inequality (A.1) with the same constant and left multiplication on S^3, and an annulus bound (Proposition D.1 there) for any subgraph and arbitrary arrays on both layers; so the arbitrary pins are not new either. The invariant on-site term rho_0 is not in his setting.

*Textbook facts used.* (G) Ginibre: for plane rotators with couplings >= 0 and no field, E cos(k.theta) >= 0 and Cov(cos(k.theta), cos(l.theta)) >= 0 for integer vectors k, l; so E cos(k.theta) is nondecreasing in every coupling.
(I) Griffiths: for Ising spins with couplings >= 0 and no field, the bond energies have means >= 0 and covariances >= 0. (F) Fortuin-Kasteleyn-Ginibre: take a product measure on a finite product of
finite chains and compact intervals, and a density with respect to it that is positive, continuous and log-supermodular. The resulting law is *associated* (increasing functions have covariance >= 0), and tilting an associated law by an increasing factor increases it stochastically.

### A.1 Two-dimensional systems with local rotations

G = SU(2); su(2) = imaginary quaternions with basis a = i/2, b = j/2, c = k/2, so [a,b] = c, [b,c] = a, [c,a] = b. (V, E) is a finite graph without self-loops, with oriented edges e = (x,y). At each x there is a compact space with a probability
measure and a smooth measure-preserving action of G. The weight is

  rho(sigma) = rho_0(sigma) exp( sum_e w_e(sigma_x, sigma_y) ),

where the w_e are smooth and (i) w_e(g sigma_x, g sigma_y) = w_e(sigma_x, sigma_y); (ii) rho_0 > 0 is bounded and does not change when ONE site is rotated, sigma_x -> g sigma_x; (iii) for 1 <= k <= 4 and g_1..g_k in {a,b,c}, or in any rotated basis {g a g*, g b g*, g c g*}, the derivative in t_1..t_k at 0 of
w_e(sigma_x, exp(t_1 g_1 + ... + t_k g_k) sigma_y) is at most bh in absolute value. A set P of sites is *pinned* (sigma_x given); the others are integrated. <.> is the normalised expectation.

*(E1)* The O(3) model: spins in S^2, G acts through SO(3) (a, b, c act as cross products with the unit vectors), w_e = b_e s_x . s_y with 0 <= b_e <= beta, rho_0 = 1, bh = beta.

*(E2)* The face model of Section 3.2 at ONE transverse site x_0, for any real lambda. V = longitudinal sites, sigma_u = all q_e(u). For an edge e at x_0 put s_e(u) = q_e(u) if e starts at x_0 and q_e(u)* if it ends there (all transverse sides are >= 2). G acts by
s_e(u) -> g s_e(u) for the 2r edges e at x_0. w_{(u,u')} = beta sum over these e of <s_e(u), s_e(u')>. rho_0 contains everything else: the bonds of the other sheets, and the transverse plaquettes, which are invariant because at fixed u the action
is a gauge transformation at (u, x_0). Here bh = r beta (k >= 1 factors of size 1/2 on 2r sheets).

For A in su(2)^E let H(A) = sum_e [w_e(sigma_x, e^{A_e} sigma_y) - w_e(sigma_x, sigma_y)] and W(A) = <e^{H(A)}>. Let X = DH(0), H_k = D^k H(0), X_g(h) = X(h g) for a scalar edge function h. By (iii) H_k(h_1 g_1, ..., h_k g_k) = sum_e J_e h_1(e)...h_k(e) with |J_e| <= bh, J_e depending
only on sigma and the generators. All these forms are extended complex multilinearly. Put R(h,h') = -D^2 W(0)(h c, h' c) = -<H_2(h c, h' c) + X_c(h) X_c(h')>, (df)(e) = f(y) - f(x), and ||.|| for the l^2 norm with counting measure.

**Lemma A.1.** Let f : V -> C vanish on P. (i) <|X_g(df)|^2> <= bh ||df||^2 for g in {a,b,c}. (ii) R(h, h*) <= bh ||h||^2 (h* = complex conjugate). (iii) R(h + df, h') = R(h, h').

*Proof.* For real f substitute sigma_x = exp(-t f(x) g) sigma'_x at the sites that are not pinned. Then w_e(sigma_x, sigma_y) = w_e(sigma'_x, exp(-t df(e) g) sigma'_y), and rho_0 does not change; so W(t (df) g) = 1 for all t. The second derivative gives
<H_2((df)g, (df)g)> + <X_g(df)^2> = 0, hence (i) for real f; for complex f add real and imaginary part. (ii) R(h,h*) = -<H_2(hc,h*c)> - <|X_c(h)|^2>. (iii) The same substitution with g = c gives W((h + t df)c) = W(hc) for real h, f; differentiate and extend. []

### A.2 The family inequality

For vertex functions put S(f,g)(e) = (1/2)(f(x)g(y) - g(x)f(y)).

**Proposition A.2.** Let f_i (i in I, finite) vanish on P, u_i = df_i, T(e,l) = sum_i u_i(e) u_i*(l), Q = sum_i S(f_i, f_i*). Then

  R(Q, Q*) <= (6 bh^2 + 4 bh^{3/2} + bh) ||T||^2 + bh sum_{i,j} min( ||f_i||_inf^2 ||u_j||^2, ||f_j||_inf^2 ||u_i||^2 ).     (A.1)

*Proof. Step 1, an identity.* Let F be a small real potential with values in span(a,b), F = 0 on P. Substituting sigma_x = e^{-F(x)} sigma'_x in W(dF) gives W(dF) = W(Bf), Bf_e = log( e^{F(x)} e^{F(y)-F(x)} e^{-F(y)} ) = (1/2)[F(x),F(y)] + O(F^3).
Take F = t_1 f_1 a + t_2 f_2 b + t_3 f_3 a + t_4 f_4 b and apply d/dt_1 ... d/dt_4 at 0. The first derivatives of Bf vanish. The mixed second derivatives are D_12 Bf = S(f_1,f_2) c, D_34 Bf = S(f_3,f_4) c, D_14 Bf = S(f_1,f_4) c, D_23 Bf = S(f_3,f_2) c, D_13 Bf = D_24 Bf = 0.
And D_1234 Bf = 0: conjugation by the quaternion i fixes a and reverses b, so it does not change the coefficient of t_1 t_2 t_3 t_4, which therefore lies in R a; conjugation by j shows that it lies in R b. The chain rule leaves
 D^4 W(df_1 a, df_2 b, df_3 a, df_4 b) = -R(S(f_1,f_2), S(f_3,f_4)) - R(S(f_1,f_4), S(f_3,f_2)).
Both sides are multilinear, so complex f are allowed. For (f_1,f_2,f_3,f_4) = (f_i, f_i*, f_j*, f_j), with S_i = S(f_i,f_i*) and S_ij = S(f_i,f_j), the right side is -R(S_i, S_j*) + R(S_ij, S_ij*). Sum over i, j:

  R(Q,Q*) = sum_{i,j} R(S_ij, S_ij*) - sum_{i,j} D^4 W(u_i a, u_i* b, u_j* a, u_j b).     (A.2)

*Step 2.* S(f,g) + (1/2) d(fg) = (1/2)(f(x)+f(y)) dg, and fg vanishes on P. By Lemma A.1 (iii), (ii), R(S_ij,S_ij*) <= bh ||f_i||_inf^2 ||u_j||^2. Since S(f,g) = -S(g,f), the same holds with i, j exchanged.

*Step 3.* D^4 e^H at 0 is the sum over the 15 set partitions of {1,2,3,4}. The four terms (X_1 X_2 + H_12)(X_3 X_4 + H_34), summed over i and j, give |sum_i (X_a(u_i) X_b(u_i*) + H_2(u_i a, u_i* b))|^2 >= 0. For the other eleven put t_e = sum_i u_i*(e) u_i. This is d of a function that
vanishes on P, so <|X_g(t_e)|^2> <= bh rho_e^2 with rho_e^2 = sum_l |T(e,l)|^2 (Lemma A.1 (i)), and the same for t_e*. After summation over i, j:
- H_13 X_2 X_4, H_14 X_2 X_3, H_23 X_1 X_4, H_24 X_1 X_3 become sum_e J_e X_g(t_e or t_e*) X_{g'}(t_e or t_e*); expectation at most bh^2 ||T||^2 each;
- H_13 H_24 and H_14 H_23 become sum_{e,l} J_e J_l |T(e,l)|^2 and sum J_e J_l T(e,l)^2; at most bh^2 ||T||^2 each;
- H_123 X_4, H_124 X_3, H_134 X_2, H_234 X_1 become sum_e J_e T(e,e) X_g(t_e or t_e*); at most bh^{3/2} sum_e T(e,e) rho_e <= bh^{3/2} ||T||^2 each;
- H_1234 becomes sum_e J_e T(e,e)^2, at most bh ||T||^2.
So the last sum in (A.2) is >= -(6 bh^2 + 4 bh^{3/2} + bh) ||T||^2. []

### A.3 A twist across an annulus costs little

**Proposition A.3.** There is C = C(bh) such that the following holds for every N >= 2. Let (V,E) be any subgraph of the nearest-neighbour graph on D_N = {x in Z^2 : N <= |x|_inf <= 2N}, P its sites with |x|_inf = N or 2N, with ARBITRARY pins eta (inner layer) and eta' (outer layer),
and let Z(eta, eta') be the integral of rho. Then Z(g eta, eta') >= (1 - C/log N) Z(eta, eta') for every g in G.

*Proof. Step 1.* Orient the edges in the positive coordinate directions. Rotate the basis so that g = e^{tau c}, |tau| <= 2 pi; (iii) holds in every rotated basis. Z(t) := Z(e^{tc} eta, eta') is positive with period 4 pi. Fix a smooth Theta : R^2 -> [0,1], equal to 1 near [-1,1]^2 and to 0 outside a compact subset of (-2,2)^2, and put h(e) = Theta(y/N) - Theta(x/N). In Z(t+s) substitute
sigma_x = exp(s Theta(x/N) c) sigma'_x at all sites, pinned ones included; then sigma' has the pins of Z(t). This gives Z(t+s) = Z(t) W_t(s h c), W_t being W for the pins (e^{tc} eta, eta'). So Z is smooth and Z''(t) = -R_t(h,h) Z(t).

*Step 2, the test family.* Let g_m = d_m Theta (m = 1,2); it has compact support in the open annulus {1 < |z|_inf < 2}. Let chi be smooth with compact support in that annulus, chi = 1 on the supports of g_1, g_2, and phi_{m,+-} = (chi +- g_m)/2, so phi_{m,+}^2 - phi_{m,-}^2 = g_m. For m = 1,2, a sign +-, and p in Z^2 with
r = |p|_inf in [1,N] and +-p_m > 0, let f(x) = r^{-3/2} phi_{m,+-}(x/N) exp(2 pi i p.x/(16N)). These functions vanish on P.

(a) sum_i S(f_i,f_i*) = -i lam hh, where hh(e) = N^{-1}[phi_{m,+}(x/N) phi_{m,+}(y/N) - phi_{m,-}(x/N) phi_{m,-}(y/N)] for e in direction m, and lam = N sum_{1<=|p|<=N, p_1>0} |p|^{-3} sin(2 pi p_1/(16N)) >= (1/2) log N.
 Indeed for one mode S(f,f*)(e) = -i r^{-3} phi(x/N) phi(y/N) sin(2 pi p_j/(16N)) on an edge in direction j; for j != m the sum over p vanishes by p_j -> -p_j; for j = m the two signs give +lam and -lam. All terms of lam are >= 0; the 2r+1 modes with p_1 = r >= |p_2| contribute at least
 N (2r+1) r^{-3} (2/pi)(pi r/(8N)) >= 1/(2r).
(b) ||h|| <= C, |h + hh| <= C/N, sum_e |h - hh| <= C/N. Indeed at the midpoint z = (x+y)/(2N) both h and hh are N^{-1} g_m(z) + O(N^{-3}), and there are O(N^2) edges.
(c) ||T||^2 <= C(1 + log N). It is enough to treat one of the four groups. On edges in direction j, r^{1/2} df_p(e) = r^{-1} e^{i kappa.x} [phi((x+e_j)/N) - phi(x/N)] + r^{-1}(e^{i kappa_j} - 1) phi((x+e_j)/N) e^{i kappa.x}, kappa = 2 pi p/(16N). The matrix (e^{i kappa.x})_{x,p}, x in (Z/16N)^2, has norm 16N
 because the frequencies are different modulo 16N. The other factors are bounded by C/N. So U = (r^{1/2} df_p(e))_{e,p} has norm <= C, and T = U diag(1/r) U^dagger has Hilbert-Schmidt norm <= C (sum_p r^{-2})^{1/2} <= C(1+log N)^{1/2}. (Restriction to a subgraph only removes rows and columns.)
(d) sum_{i,j} min(...) <= C(1+log N): ||f_i||_inf <= C r^{-3/2}, ||u_i|| <= C r^{-1/2}; for shells s <= r a pair costs at most C r^{-3} s^{-1}, there are O(rs) pairs, and sum_r sum_{s<=r} r^{-2} <= 1 + log N.

*Step 3.* Q = -i lam hh, so R_t(Q,Q*) = lam^2 R_t(hh,hh), and (A.1) gives R_t(hh,hh) <= C(1+log N)/(log N)^2 <= C'/log N. The same holds for h with another constant: if R_t(h,h) <= 0 there is nothing to prove; otherwise <X_c(h)^2> <= bh ||h||^2 <= C, and with
|X_c(hh-h)| <= bh sum|hh-h| <= C/N one gets |<X_c(hh)^2> - <X_c(h)^2>| <= C/N, and |H_2(hh c,hh c) - H_2(hc,hc)| <= bh sum|hh-h||hh+h| <= C/N^2. So Z'' >= -delta Z with delta = C/log N, for all t.
Let Z(t_0) = max Z = M. Then Z'(t_0) = 0 and Z'' >= -delta M, so Z(t) >= M(1 - delta (2 pi)^2/2) for |t - t_0| <= 2 pi, which is a full period. []

For U(1) this fails at the start: [a,b] = 0, so (A.2) says nothing about R.

### A.4 Decay of the spin correlations: proof of (A.0)

*O(3) first.* Let Gamma be a finite graph and s in (S^2)^V have density prop. to exp(sum b_e s_x.s_y), 0 <= b_e <= B. Write s = (r tau, (1-r^2)^{1/2} cos th, (1-r^2)^{1/2} sin th); under the uniform measure r in [0,1], tau = +-1 and th are independent and uniform (Archimedes). Given r, the signs form an Ising model
with couplings K_e = b_e r_x r_y and the angles a plane rotator with couplings L_e = b_e (1-r_x^2)^{1/2}(1-r_y^2)^{1/2}, independent of each other. Given the spins, open each bond with tau_x = tau_y independently with probability p_e = 1 - e^{-2K_e}; bonds with tau_x != tau_y are closed. From
e^{K tau tau'} = e^K [(1-p) + p 1{tau = tau'}]: given r and the open bonds, the signs are constant on open clusters, and independent and fair for different clusters. So E[s^1_x s^1_y] = E[r_x r_y 1{x <-> y}] <= P(x <-> y).

*(1) (r, open bonds) is associated.* The density of r is prop. to Z_Ising(K(r)) Z_rot(L(r)). For x != y, d^2 log Z/dr_x dr_y = sum_e <T_e> d^2 J_e/dr_x dr_y + sum_{e,f} Cov(T_e,T_f) (dJ_e/dr_x)(dJ_f/dr_y) >= 0 for both factors, by (I) and (G): the first derivatives of K are >= 0, those of L are <= 0, so the products are >= 0, and the
mixed derivatives of K_e, L_e are >= 0. So log-supermodularity holds in the open cube, and by continuity in the closed one; (F) applies. Given r, the bonds have weight 2^{#clusters} prod p^{open}(1-p)^{closed}, which is log-supermodular, and which increases stochastically in each p_e, hence in r. Conditional association and
monotone conditional means give association of the pair.

*(2) Pinning a set S of spins to e_1 does not decrease the probability of an increasing bond event.* Condition the free system on r_x >= 1-delta, tau_x = 1 for x in S. Given (r, bonds) the sign condition has probability 2^{-k_S}, k_S the number of clusters that meet S; k_S does not increase when a bond is opened. So the condition is a tilt by the
increasing function 1{r_x >= 1-delta on S} 2^{-k_S}. Use (1) and let delta -> 0; the limit is harmless because the opening probability of a bond, 1 - exp(-2 b_e max(s^1_x s^1_y, 0)), is a continuous function of the spins.

*(3) Crossing an annulus.* Take a subgraph of D_N, both layers pinned to e_1. Let Z(0) be its partition function and Z(pi) the one with the inner layer pinned to -e_1. Pinned spins have r = 1, so they carry no rotator coupling, and
their Ising couplings are the same in both cases. Expand all sign factors in open and closed bonds: a cluster that misses the layers contributes the same to both; a cluster that meets only one layer too; a cluster that meets both layers
contributes to Z(0) and not to Z(pi). So P(the annulus is crossed) = 1 - Z(pi)/Z(0) <= p_N := C(B)/log N by Proposition A.3 for (E1). Now let Gamma be Z^2 (a finite subgraph) or a torus with sides >= 4N+2, and take centres z whose boxes {|x - z|_inf <= 2N} are pairwise disjoint. Pin all their layers to e_1. The annuli become independent, and by (2)
P(all these annuli are crossed) <= p_N^{number of annuli}.

*(4) Counting paths.* Choose N = N_B >= 2 with alpha := 4 p_N^{1/25} < 1. Let the sides of the torus be multiples of 5N and >= 10N. Divide it into boxes z + {0..N-1}^2, z in N Z^2. If x <-> y and d = dist(x,y) > 4N, the boxes visited by an open path contain a simple nearest-neighbour coarse path of length k >= d/N - 1 from the box of x. Each of its
boxes z contains a point of the open path, at distance < N from z, and one of the end points x, y has distance > 2N from z; so the open path crosses the annulus D_N(z). At least (k+1)/25 of these z lie in one residue class modulo 5N, and their boxes of radius 2N are disjoint. There are at most 4^k coarse paths. So
P(x <-> y) <= sum_{k >= d/N - 1} 4^k p_N^{(k+1)/25} <= A_0 e^{-m_0 d}.

*O(4).* Write q = (rho s, v) with s in S^2, v = q^4, rho = (1-v^2)^{1/2}. Under the uniform measure s is uniform and independent of v. Given all v, the s form an O(3) model with strengths b_e rho_x rho_y in [0,B]. So E[q^1_x q^1_y] = E[rho_x rho_y E(s^1_x s^1_y | v)] lies in [0, A_0 e^{-m_0 d}]. This is (A.0). []

*A second proof, for every torus.* (A.0), with other constants, is also a special case of Theorem 6' (G = SU(2) = S^3, phi(g) = the coordinate q^1 of g, R = dist(x,y)). This way uses only A.1 to A.3 and Section 6.1, which does not depend on A.4 to A.6. It needs no divisibility of the sides, and for couplings of both signs with |b_e| <= B it gives |E[q^1_x q^1_y]| <= A_0 e^{-m_0 dist(x,y)}.
As it stands, Theorem 6' covers only dist(x,y) <= L_1/2 on a torus with sides L_1 <= L_2, because a larger ball is not a subgraph of Z^2. On a square torus that is everything. For larger distances on a long torus only the input (6.2) has to be supplied for r > L_1/2; the rest of Section 6.1 uses the triangle inequality and the bound 8d for the number of sites at distance d, which hold on the torus.
For N = 2^i L_1 take in Step 1 of A.3, in place of the annulus, the two strips {N <= |u_2 - k_2| <= 2N} (whole circles in direction 1) and a profile that is linear in u_2. Then ||h||^2 <= 2 . 2^{-i}, Lemma A.1 (ii) gives R_t(h,h) <= 2 bh 2^{-i}, and the maximum argument of Step 3 gives Z(g eta, eta') >= (1 - 4 pi^2 bh 2^{-i}) Z(eta, eta').
So the induction of Theorem 6 (b) goes on with the factors min(1, 4 pi^2 bh 2^{-i}); their product over i <= j is at most C 16^{-j}, and del(r) <= C r^{-4} holds for all r. (Gap found and closed by referee J.)
For b_e >= 0 the lower bound in (A.0) comes from the splitting into two rotators in A.5 and (G). (Pointed out by referee H.)

### A.5 Covariance of two bond energies

**Lemma A.4.** For the O(4) model on a finite graph with couplings J_e >= 0 and any sites x, y, z, w: |Cov(q_x.q_y, q_z.q_w)| <= 24 g^2, g = max of E[q^1_u q^1_v] over u in {x,y}, v in {z,w}.

*Proof.* Write q = (cos al cos th, cos al sin th, sin al cos ph, sin al sin ph), al in [0, pi/2]; the uniform measure is dth dph sin(2 al) d al up to a constant. Given al, th and ph are independent plane rotators with couplings J_e cos al_x cos al_y and J_e sin al_x sin al_y. As in A.4 (1), now with (G) for both factors, the law of al is associated.
Given al, E(q^1_x q^1_y | al) = (1/2) cos al_x cos al_y E(cos(th_x - th_y)) is >= 0 and decreasing in al, and E(q^3_x q^3_y | al) is >= 0 and increasing in al.
 By O(4) invariance E[q^i_x q^j_y q^k_z q^l_w] = d_1 delta_ij delta_kl + d_2 delta_ik delta_jl + d_3 delta_il delta_jk. Let C_same = Cov(q^1_x q^1_y, q^1_z q^1_w), C_diff = Cov(q^1_x q^1_y, q^3_z q^3_w). Then C_same - C_diff = d_2 + d_3 and Cov(q_x.q_y, q_z.q_w) = 4 C_same + 12 C_diff.
- d_2 = E[q^1_x q^1_z q^3_y q^3_w] = E[E(q^1_x q^1_z|al) E(q^3_y q^3_w|al)] is >= 0 and, by association (one factor decreasing, one increasing), at most E[q^1_x q^1_z] E[q^3_y q^3_w] <= g^2. In the same way 0 <= d_3 <= g^2.
- C_diff <= 0: given al the two factors are independent, and their conditional means are monotone in opposite directions.
- C_same >= 0: the conditional covariance is >= 0 by (G), since 2 cos th_x cos th_y = cos(th_x-th_y) + cos(th_x+th_y); the covariance of the conditional means is >= 0 because both are decreasing.
So 0 <= C_same <= 2g^2 and -2g^2 <= C_diff <= 0, and 4 C_same + 12 C_diff lies in [-24 g^2, 8 g^2]. []

### A.6 End of the proof of Theorem A

Let n be a multiple of 10 N_B and beta <= B. The derivative of log z_t(n,n) in t is 2n^2 e_t(n), e_t(n) = the mean energy of a bond (all bonds are equivalent on a square torus). So Delta_beta(n) = int_0^beta 8n^2 [e_t(n) - e_t(2n)] dt.
Fix a bond b_0 and a square box Q of side n/2 around it, in the torus of side n and also in the one of side 2n. Multiply the couplings of the at most 2n bonds that leave Q by s and let s go from 1 to 0. At s = 0 the expectation of the energy of b_0 is that of the free box Q in both cases. The derivative in s is t times a sum of at most 2n covariances
of bond energies at distance >= n/4 - 2, with all couplings in [0,B]. By Lemma A.4 and (A.0), |e_t(n) - e_t(2n)| <= 2 . B . 2n . 24 A_0^2 e^{-2 m_0 (n/4 - 2)}. Hence |Delta_beta(n)| <= C(B) n^3 e^{-m_0 n/2}, and Delta_beta(n) >= 0 by Lemma 1.2. []

*Where U(1) fails.* For the XY model Proposition A.3 is not available (abelian group), and (A.0) is false at large beta (Frohlich and Spencer 1981).

---

## Appendix B. Cube data for every refinement, from the public construction

Theorem 7 assumes cube data. This appendix proves that they exist for the lattice theories of OpenAI's November release, for SU(2), for every number of refinement steps. The input is the internal theorem of the release (Theorem R below, CITED; proved in Lean according to its authors, not run by me), and one remark on its source, READ OFF (the last paragraph before Theorem 8). The scheme comes from the draft in your record: describe the fine field, given the coarse one, by local rules, and write the likelihood ratio as an exact sum of local terms (its sections 62 to 65, 610, 611, 625, 631). The proofs are written anew for SU(2) and are shorter; B.10 says where they differ.

### B.1 The input and the result

*Conventions.* SU(2) is the group of unit quaternions, |1 - u|^2 = 2(1 - Re u), so Wilson's action with coupling beta is (beta/2) sum_p |1 - U_p|^2. X(u) = (u - u^{-1})/2 in su(2). Distances of sites are maximum distances. Haar measures are probability measures. (K_m is a kernel; K without index is the exponent in the bound r <= L^K in Theorem 8 and B.2 to B.9, an integer in the proofs of Corollaries 8.3 and 8.4, and the range of distances in Theorem 11.)

*Numbers.* A *calendar* consists of a number B, odd block sizes l_0, l_1, ... >= 3, integers 4 <= J_0 <= J_1 <= ... with J_{m+1} <= J_m + 1, and a list of periods. Put d_0 = 1, d_{m+1} = l_m d_m, and with a fixed constant g > 0

  b_m = B + g log d_m,   M_m = ceil(log^2 b_m),   H_m = exp((log log b_m)^2),   tau_m = H_m b_m^{-1/2}.

The block size l_m and the constants that are used at level m + 1 depend only on J_{m+1}. There are finitely many of them for each value of J: clip coefficients c_d > 16 c_l > 0, a relaxation radius r_c, a path width sg > 0 and a path bound, a support exponent c_e > 0; and there are fixed constants of the kernel, c_p > 0 among them. Let ka_m >= 10 be a number that bounds l_m, J_{m+1} + 10 and all these constants and their inverses for all values of J up to J_{m+1}. So ka_m does not decrease in m.

*Lattices.* s is a period and T_m = (Z/s d_m)^4. The site x of T_m is identified with the site l_m x of T_{m+1}, the centre of the block B(x) = l_m x + {-(l_m - 1)/2, ..., (l_m - 1)/2}^4.

**Theorem R (CITED).** Let the calendar satisfy the requests of the release; they are the conditions (P1) to (P6) below. For every N >= 0 and every period s there are a number beta^(N) > 0, positive functions D_m on the fields on T_m (0 <= m <= N) and kernels K_m (0 <= m < N) with the following properties. The couplings beta_m satisfy b_m/2 <= beta_m <= 2 b_m, beta_N = beta^(N) and beta_0 = B.

(R1) *Kernels.* Given a field U on T_{m+1}, draw for every site x of T_m independently a *frame tag* t_x from a finite set with probabilities a(t_x | U); then for every positive link e = (x,x') of T_m independently a *bond tag* t_e with probabilities a(t_e | U, t_x, t_x'); then put V_e = v_e Q_e with a function Q_e = Q_e(U, t_x, t_x', t_e) in SU(2) and independent v_e with the density n_m(v) = exp(-(1/2) beta_{m+1} c_p |1 - v|^2)/z_m. Let K_m(U,t;V) be the joint density of (t,V).
 The sets of tags, the probabilities a and the functions Q_e of this step are fixed by the calendar and by m. They are the same for all N and for all couplings, and the same local functions for all periods; only the noise density n_m contains beta_{m+1}. (These two sentences are used only in B.11 to B.15.)
 All these objects at x or e depend on U only at distance <= J_{m+1} + 4 (in units of T_m). If U undergoes a gauge transformation h, the probabilities do not change, and Q_e becomes h(x) Q_e h(x')^{-1} (values of h at the centres). The kernel sum_t K_m(U,t;V) does not change if the same permutation or reflection of the axes about a site of T_m is applied to U and V.
 *The regular case.* Let P(x) be the cube of radius (J_{m+1} + 3) l_m about x, U(y,z;o) the transporter from y to z along the path that changes the coordinates one after the other in the order o, and A_o(y) = U(x,y;o). If all A_o(y) U(y,z;o') A_o(z)^{-1} (y, z in P(x)) are closer to 1 than a fixed number, then t_x is uniformly distributed, and a *frame* h_x is defined, whatever t_x is, as the unique minimiser of sum_{y,z,o} |1 - h(y) U(y,z;o) h(z)^{-1}|^2 over the h on P(x) with h(x) = 1. For e = (x, x + mu) let Y_e(y) = h_x(y) U(y -> y + l_m mu) h_{x+mu}(y + l_m mu)^{-1}. There are weights w(y) >= 0 on P(x) with the sum 1. If the minimum of sum_y w(y) |1 - Y_e(y) u^{-1}|^2 over u is less than a fixed number, then t_e is uniformly distributed and Q_e, whatever t_e is, is the unique minimiser u. (The other cases are not needed.)

(R2) *Densities.* D_N(U) = exp(-(1/2) beta^(N) sum_p |1 - U_p|^2), and D_m(V) = int sum_t K_m(U,t;V) D_{m+1}(U) dU for m < N. For every m <= N there is a constant v_m such that D_m = exp(v_m |T_m| - F_m) g_m. All terms below are gauge invariant. A *flag* of a field is a vertex of a plaquette with |1 - U_p| > tau_m, and:
 - F_m is the average over the 384 permutations with reflections of the axes, applied to U, of

  beta_m sum_p [ cl(|1 - U_p|) + (1/2) 1_kept(p) |ell_p(U)|^2 ] + beta_m sum_x (cubic + quartic terms) + sum_x (loop terms),

 plus a sum of *regular terms* E_i(U).
 cl(c) = c_d c^2/2 for c <= tau_m and c_l tau_m c for c > tau_m. ell_p(U) = sum_i a_{p,i} Ad(U(w_i)) X(U_{p_i}), where w_i is a lattice path from the base point of p to that of the plaquette p_i, the coefficients are translation invariant, and sum_i |a_{p,i}| e^{sg |w_i|} is bounded by the path bound. The rows are normalised at momentum zero: let (R_0)_{p p'} be the sum of the a_{p,i} over the i for which p_i has the orientation p' (p, p' run through the six orientations of plaquettes); then R_0^T R_0 = (1 - c_d) . 1. (This is used only in B.14.) kept(p) means |1 - U_{p'}| <= tau_m exp(dist(p,p')/r_c) for all p'.
 The cubic, quartic and loop terms at x are sums of monomials of degree 3, 4, 2 in the transported X(U_{p'}). The sums of the absolute values of the coefficients, with the weight e^{sg(total length)}, are bounded by the path bound for the degrees 3 and 4 and by 2 H_m^{1/4} for the loop terms (the release has 2 H_m^{theta(J)} with exponents theta(J) <= 1/J, chosen before the delays, and J >= 4). Each monomial is replaced by 0 if there is a flag on its footprint.
 E_i depends on U in a support S_i that contains a site x_i, and is replaced by 0 if there is a flag in S_i. Otherwise |E_i| <= e_i, and its derivatives of order 1 and 2 with respect to link variables are bounded by e_i tau_m^{-1} and e_i tau_m^{-2}; and sum_{i: x_i = x} e_i e^{c_e nu(S_i)} <= b_m^{-11/10} for every x. nu(S) is the least number of balls of radius M_m with connected union that cover S; so the diameter of S is at most (2 M_m + 1) nu(S), and |S| <= (2 M_m + 1)^4 nu(S).
 - g_m(U) is the sum of prod_{i in f} K_i(U) over all finite sets f of labels with pairwise disjoint supports S_i, whose inventories I_i (nonempty subsets of S_i) have as union the set of all flags of U. K_i(U) depends on U in S_i and on the flags in S_i. It vanishes unless I_i is the set of the flags in S_i. |K_i| <= k_i with sum_{i: x in S_i} k_i e^{c_e nu(S_i)} <= exp(-H_m^{1/5}) for every x. So g_m(U) = 1 if there is no flag.

(R3) *The running of the coupling.* For every eps > 0 there is a number m(eps) such that |beta_m - b_m| <= eps log d_m for all N, all periods and all m with m(eps) <= m <= N. (This is used only in Theorem 12 (d) and for the exponent in Corollary 12.1.)

*(Where it is in the release:* the lemma `himalayasV` in `Extension/UV/Canon/Finish.lean` provides a history with the property `Selected` (field `choice` of `Org.Bolt`, `Org/Input.lean`). `Selected` is defined in `RG/History.lean`, the kernels in `RG/Patch.lean` and `RG/Block.lean`, the densities in `RG/PathActions.lean`, `RG/Masks.lean`, `RG/Activities.lean`, the number nu in `Lattice/Support.lean`. The normalisation of the rows is `metric_zero` in `RG/PathActions.lean`; it is a field of `PathData.Bounds`, which is demanded for every N, every period and every level. That the probabilities and Q_e behave under gauge transformations as stated follows from the definitions in `RG/Patch.lean`. That they do not depend on N or on a coupling: `op` in `RG/History.lean` has only the arguments m and the period, and of the functions `likelihood`, `prediction` and `noise` in `RG/Block.lean` only `noise` has the argument beta. (R3) is the field `running` of `Selected`.)

*The conditions on a calendar.* L = log B as in Section 5, and sig_m = log d_m (this letter only here), so b_m = B + g sig_m. The release's theorem has this order of choices.
First come J_0 >= 4, the constants for all values of J, the odd block sizes l(J) >= 3, which do not decrease in J, and four functions, the *delays* shells(J), growth(J), betaEntry(J), scaleEntry(J, .), each of which may be replaced by a larger one. Then B is chosen. It is *admissible* if B > 1, betaEntry(J_0) <= B, and x^{-1/2} exp((log log x)^2) <= 1 for all x >= B.
Then there is a list Z of requests, that is, numbers readyHere(J), functions window(J,sig) with window(J,sig)/sig -> 0 for sig -> infinity, and a number Z.minLength, such that the conclusion holds, for all N and all periods, for every calendar that satisfies Z. This means: J_0 = J_1 <= J_2 <= ..., J_{m+1} <= J_m + 1, J_m -> infinity, l_m = l(J_{m+1}), the periods s_0 < s_1 < ... are multiples of 4, and for all m and i

 (P1) betaEntry(J_{m+1}) <= b_m; and scaleEntry(J_{m+1},B) <= sig_m if J_{m+1} > J_0;
 (P2) s_i >= Z.minLength;
 (P3) with J = J_{m+1}: s_i d_m >= shells(J) (1 + M_m + M_{m+1})^{growth(J)}, s_i d_m >= 100 (M_m + 1), and s_i d_{m+1} >= 100 ((J + 3) l(J) + 1);
 (P4) for every J >= J_0 there is a k with readyHere(J) <= sig_k, window(J,sig_k) <= k, and J_i = J for all i with |i - k| <= window(J,sig_k);
 (P5) log l_m / sig_m -> 0 for m -> infinity;
 (P6) every integer c >= 1 divides s_i for infinitely many i.

*(Where it is in the release:* `Rolls`, `Delays`, `Bar`, `Wait`, `Paid` in `Price/Intent.lean`, `Calendar.Fits` in `RG/History.lean`, `AsDivisors` in `PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean`. The other fields of `Fits` concern only the numbers that are fixed before B, or follow from b_m >= B.)

*Choice of the calendar.* Take betaEntry so large that (K1) holds, and scaleEntry(J,B) >= 300 log B:

 (K1) ka_m <= log log b_m for all m.
 (K2) J_{m+1} = J_0, hence ka_m = ka_0, for all m <= m_*, where m_* is the least m with d_m >= B^{200}. (If J_{m+1} > J_0 then d_m >= B^{300}; but d_m <= ka_0 B^{200} for m <= m_*.)
 (K3) With the constant C_0 of Lemma B.0, which is fixed before B, every power of two s >= L^{C_0 + 1} is a period.

(K3) follows from the next lemma, with M' = the least integer >= C_0 L^{C_0}, if Z.minLength = 0. For then 4(M' + 1) <= L^{C_0 + 1} for large B, and a power of two s >= 4(M' + 1) is one of the numbers 4(M' + i + 1).

**Lemma B.0 (calendars; PROVED).** Fix the data that are chosen before B. There are B_1, C_0 such that for every admissible B >= B_1, every list Z of requests and every integer M' >= Z.minLength + C_0 L^{C_0} there is a calendar with the periods 4(M' + i + 1), i = 0, 1, 2, ..., that satisfies (P1) to (P6).

*Proof.* For J >= J_0 and sig >= 0 put

  bill(J,sig) = shells(J) (1 + c + c')^{growth(J)} + 100 (c + 1) + 100 ((J + 3) l(J) + 1),   c = ceil(log^2(B + g sig)),   c' = ceil(log^2(B + g (sig + log l(J)))).

 For J = J_{m+1} and sig = sig_m we have c = M_m and c' = M_{m+1}. So (P3) holds if bill(J_{m+1},sig_m) <= s_i d_m. For fixed B and J the bill grows like a power of log sig. So for every J > J_0 there is a number sig*(J) such that for all sig >= sig*(J)

  betaEntry(J) <= B + g sig,   scaleEntry(J,B) <= sig,   log l(J) <= sig/J,   bill(J,sig) <= e^{sig}.

 *The stages.* Put J_1 = J_0. If J_1, ..., J_m are chosen, then sig_0, ..., sig_m are known. Put J_{m+1} = J_m + 1 if sig_m >= sig*(J_m + 1) and the condition in (P4) for J = J_m holds with some k such that k + window(J_m,sig_k) <= m; otherwise put J_{m+1} = J_m. This sequence leaves every stage J. For suppose that J_i = J for all i >= i_0. Then i log 3 <= sig_i <= i log l(J) for these i, because the block sizes do not decrease. So window(J,sig_k) = o(k), and every large k satisfies the condition in (P4); and sig_m -> infinity. So the sequence leaves the stage J, a contradiction. Hence J_m -> infinity, and (P4) holds.
 *The conditions.* Let J = J_{m+1} > J_0. When the sequence entered the stage J, sig was at least sig*(J), and sig_m increases with m. So (P1) holds; log l_m <= sig_m/J_{m+1}, which gives (P5); and bill(J,sig_m) <= e^{sig_m} = d_m, which gives (P3).
 Let J_{m+1} = J_0. (P1) is betaEntry(J_0) <= B. The numbers shells(J_0), growth(J_0) and l(J_0) are fixed before B, and log(B + g sig) <= L + log(1 + g sig). So bill(J_0,sig) <= C_0 L^{C_0} e^{sig} for all sig >= 0, if C_0 is large. For sig = sig_m the right side is at most M' d_m <= s_i d_m. This is (P3).
 (P2) is clear. (P6): for integers c >= 1 and z >= 0 the number c (M' + z + 1) is M' + i + 1 for an i >= z. []

(The proof is that of the lemma `Wait.engine` in `Pane/Divisors.lean`, with one change. There M' is the maximum of the bills over the whole first stage, and nothing is known about its length. If one keeps the factor d_m, a power of L is enough. This is Lemma 1072 of the draft.)

*Z.minLength = 0 (READ OFF).* This is not in a statement of the release: its theorem says that Z is longer than any given list, not that Z.minLength is small. I followed all constructions of lists of requests on the way to the theorem. They copy the field `minLength` or take the maximum of two such fields. Two places in the release can raise it, `Progress/JOINT_CALENDAR/Period.lean` and `cushion` in `Push/PRICE_COMPILER/Post.lean`; neither is used on this way. So starting from a list with minLength 0 one gets Z.minLength = 0. Referees N and W followed the same way independently: `himalayasV`, `ballyUV`, `franchise`, `revolving`, `tabled`, `served`, `honoured`, and `sponsored`, `y_stead`, `y_tour`, `glide`; every step copies the field. It is a property of the proofs in the release, not of its theorem; a formal use would have to restate these lemmas with the additional conclusion.

**Theorem 8 (PROVED from Theorem R and Z.minLength = 0).** There are K, K_0, c_1, c_2, C_2 and P_0 >= 10K + 3, fixed before B, such that for every P_2 >= P_0 there is B_1 with the following property. Let B >= B_1, choose the calendar as above, and let s be a power of two with L^{P_0} <= s <= L^{P_2}. Then for EVERY N >= 0 there are cube data of side s, strength B and radius r <= L^K, with these constants, for d = d_N and beta_d = beta^(N).

**Corollary 8.1 (PROVED under the same two inputs).** Let B be large enough, and s as in Theorem 8. For the couplings beta^(N) and the refinements d_N -> infinity the conclusions of Corollary 7.1 hold: on the lattices of spacing 1/d_N, with a thin torus of side 2s and a twist, the flip-even gap is at least log(50/13)/(8s) for ALL N and all base sides >= 8s.

**Corollary 8.2 (PROVED under the same two inputs; statement and proof in B.11).** For B large enough and s as in Theorem 8 every sequence N -> infinity has a subsequence along which the lattice theories converge, on R^2 times a twisted torus of side 2s, to a theory with a Hilbert space, a Hamiltonian, a unique vacuum and a mass gap of at least log(50/13)/(8s). By Corollary 9.1 in B.12, which uses one more part of the release, the whole sequence converges and no subsequence is needed. By Corollary 8.3 the lowest excitation has the energy (1 + o(1)) pi/(2s) for B -> infinity, and by Corollary 8.4 the lowest one without centre charge has the energy (1 + o(1)) 2 pi/(2s).

*A remark on the couplings.* The histories are fixed by the coupling at level zero, beta_0 = B. So beta^(N) depends on N and also on the period s (field `reaches` of `Selected`).

*Conventions for the proofs.* N, B, s are as in Theorem 8. C, c > 0 depend only on g and P_2; ka^C stands for C ka^C. All inequalities are meant for B >= B_1. By (K1), every fixed power of ka_m and of log b_m is less than H_m^{eps}, for every eps > 0. Level n is *early* if n <= m_*, otherwise *late*. For an early level d_n <= ka_0 B^{200}, so |T_n| <= B^C, b_n <= 2B, and L^{10} <= H_n^{1/20}. For a late level d_{n-1} >= B^{200}, and log |T_n| <= C b_n, because log d_n = (b_n - B)/g.
P denotes the law of the whole *history*: U_N has the density D_N/Z, and then U_{N-1}, ..., U_0 and the tags are drawn with the kernels. So U_m has the density D_m/Z, Z = int D_m.

### B.2 Crude bounds

Let n <= N; drop the index n in b, H, tau, M, ka.

(B.1) F_n(U) >= ka^{-C} b sum_p min(|1 - U_p|^2, tau |1 - U_p|) - |T_n|;  |g_n| <= e^{|T_n|};  int e^{-F_n} g_n dU >= exp(-C |T_n| log b).
(B.2) If U and U' differ on k links, |log D_n(U) - log D_n(U')| <= C ka b k and |log g_n(U) - log g_n(U')| <= b^2 k.

*Proof.* (B.1) The average over the axes permutes the plaquettes, so the clipped terms give at least the sum on the right side. The squares are >= 0. A monomial that is not replaced by 0 has |X(U_{p'})| <= tau for all its factors, so the cubic, quartic and loop terms are at most ka^C (b tau^3 + b tau^4 + H^{1/4} tau^2) <= 1/4 per site; the regular terms are at most b^{-11/10}.
 |g_n| <= prod_i (1 + k_i) <= exp(sum_x sum_{i: x in S_i} k_i). For the third bound integrate over the fields with |1 - U_e| <= 1/b for all links: there is no flag, g_n = 1, F_n <= |T_n|, and the volume is at least (c b^{-3})^{4|T_n|}.
(B.2) For n = N every link is in 6 plaquettes. For n < N change V on k links in D_n(V) = int sum_t K_n(U,t;V) D_{n+1}(U) dU: only k factors n_n(V_e Q_e^{-1}) change, each by a factor of at most exp(4 beta_{n+1} c_p).
 The change of F_n is at most b^2 k/2. Consider one link e. The rows and monomials that contain e, or that have on their footprint a site whose flag changes, have coefficients whose absolute values add up to at most ka^C (weights e^{sg |w|}); so they contribute at most ka^C b. A test kept(p) depends only on the plaquettes at distance <= r_c log(2/tau) <= ka log b from p, because |1 - U_{p'}| <= 2; so at most (ka log b)^C tests change, and each of them costs at most ka^C b. The regular terms whose support contains a given site add up to at most sum_y b^{-11/10} exp(-c_e |x - y|/(2M + 1)) <= 1.
 As log g_n = log D_n + F_n - v_n |T_n|, the second bound follows. []

### B.3 Large plaquettes are rare

**Lemma B.1.** Let n <= N and t_n = b_n^{-1/2} H_n^{1/8}. For any k different plaquettes p_1, ..., p_k of T_n, P(|1 - (U_n)_{p_i}| > t_n for all i) <= exp(-k H_n^{1/6}).

*Proof.* Wilson's law on T_N is reflection positive for the reflections in hyperplanes through sites. The law of U_n is in general not; but U_n is produced from U_N by local kernels.
 *The cone.* In units of T_n, (U_n)_p depends on U_N and on the tags and noises of the levels between only within the distance sum_{j >= n} (J_{j+1} + 5) d_n/d_j <= 2 ka_n, because J_{j+1} <= J_{n+1} + j - n and d_j/d_n >= 3^{j-n}.
 *Boxes.* s d_n/2 is a product of factors 2 and l_j, all <= ka_n, and it is larger than 100 ka_n; so it has a divisor a with 100 ka_n <= a <= 100 ka_n^2. Cut T_n by the hyperplanes y_mu in a_mu + a Z into boxes of side a. For each plaquette at least one of the 16 choices a_mu in {0, floor(a/2)} keeps it at distance >= 5 ka_n from the cuts. So for one of these choices there are k' >= k/(100 a^4) of the given plaquettes in different boxes, each at distance >= 5 ka_n from the cuts.
 *Chessboard.* Given U_N, the events |1 - (U_n)_{p_i}| > t_n for these k' plaquettes are independent, with probabilities w_i(U_N) that depend only on the links of U_N in the box of p_i. There is an even number s d_n/a of boxes in every direction, so the chessboard estimate gives E prod w_i <= prod_i (E prod_{boxes} w_i')^{a^4/|T_n|}, where w_i' are the reflected copies of w_i. By the symmetry in (R1) (the hyperplanes pass through sites of T_n), and again by independence, E prod_{boxes} w_i' is the probability that the reflected copy of p_i in EVERY box has |1 - (U_n)_p| > t_n.
 This is a statement about U_n alone. By (B.1) its probability is at most exp(C |T_n| log b_n - ka_n^{-C} b_n t_n^2 |T_n|/a^4), and b_n t_n^2 = H_n^{1/4}. The power a^4/|T_n| of it is at most exp(C a^4 log b_n - ka_n^{-C} H_n^{1/4}) <= exp(-H_n^{1/5}). With k' >= k/(100 a^4) the lemma follows. []

### B.4 Good blocks

Fix a step from n = m + 1 to m. In B.4 to B.8, b, H, tau, ka belong to the level n = m + 1, except that ka is also a bound for ka_m; l = l_m; U is the field on T_n, V the field on T_m, t the tags of this step.

*Tree gauge.* In every block take the tree of the coordinate paths from the centre. Let N_t be the set of the positive links of T_n that are not in a tree. For every U there is exactly one h_U: T_n -> SU(2) with h_U = 1 at all centres such that U~ = h_U.U is 1 on the trees. Under dU, h_U off the centres and (U~_e), e in N_t, are independent and Haar distributed. D_n and K_m do not change if U is replaced by U~, by gauge invariance and (R1). So under P, given V, the variables h_U are independent of (U~, t) and Haar distributed. A link e in N_t from B(x) to B(x') *belongs to* x, and so do t_x and t_{(x, x+mu)}.
 Put W_e = 1 if x' = x and W_e = V_{(x,x')} if x' is a neighbour of x, and write U~_e = e^{y_e} W_e.

*Good blocks.* Let rho = b^{-1/2} H^{1/3}. The block x is good if |y_e| <= rho for all links that belong to x and |1 - V_p| <= rho for the plaquettes p of T_m with lowest corner x. If all blocks at distance <= 2 from x are good, then all plaquettes of U that start in B(x) have |1 - U_p| <= 6 rho: in U~ such a plaquette meets one, two or four blocks, and with W in place of U~ it is 1, 1 or a plaquette of V.

**Lemma B.2 (regular case).** Let 0 < del and ka^{C_1} del <= 1, C_1 a large constant. If in some gauge all links of U at distance <= J_n + 5 (units of T_m) from x are at most del away from 1, then the regular case of (R1) holds at x and for e = (x, x + mu), and in this gauge Q_e is a smooth function of the links of U with |1 - Q_e| <= ka^C del, whose derivatives up to the order 3 are at most ka^C.

*Proof.* P(x) has at most ka^C points, and all transporters in it are 1 + O(ka^C del). So the condition for the frame holds. The mean score S(h) (the average over y, z, o) is at most ka^C del^2 at h = 1, and at a minimiser the terms with z = x give |1 - h(y)| <= ka^C del. In the variables h(y) = e^{v(y)}, v(x) = 0, the Hessian of S at U = 1, v = 0 is the average of |v(y) - v(z)|^2, which is at least |P(x)|^{-2} sum |v(y)|^2, and S has bounded derivatives. So S is strictly convex in the region |v| <= ka^C del, and the implicit function theorem gives the frame as a smooth function. The same argument, with the Hessian close to 1, applies to u. []

**Lemma B.3.** For any k different sites x_1, ..., x_k of T_m: P(all blocks x_i are bad) <= exp(-k H^{1/8}).

*Proof.* Let q(x) be the cube of radius 4 ka about x in T_m. Suppose that |1 - U_p| <= t_n for all plaquettes of U in the blocks of q(x), and |1 - v_e| <= t_n for the noises of the links e of T_m at distance <= 3 from x. Then x is good. Indeed, in an axial gauge gam on the union of these blocks all links are 1 + O(ka^C t_n). By Lemma B.2 the same holds for Q_e, hence for V_e = v_e Q_e in the gauge gam (at the centres), and |1 - V_p| <= ka^C t_n <= rho. To pass from the gauge gam to the tree gauge with the values gam(x) at the centres one needs a further transformation 1 + O(ka^C t_n). So gam(x) U~_e gam(x')^{-1} = 1 + O(ka^C t_n), and gam(x) W_e gam(x')^{-1} likewise; hence |y_e| <= rho.
 Now choose k' >= ka^{-C} k of the x_i with disjoint cubes q(x_i). If all are bad, each cube contains one of at most ka^C possible witnesses, a plaquette with |1 - U_p| > t_n or a noise with |1 - v_e| > t_n. The noises are independent of U and of each other, and P(|1 - v_e| > t_n) <= ka^C b^{3/2} exp(-ka^{-C} b t_n^2) <= exp(-H^{1/5}). With Lemma B.1 the probability is at most (ka^C e^{-H^{1/6}})^{k'} <= exp(-k H^{1/8}). []

### B.5 Convexity in a good region

Let r_1 be L^8 if n is early and b^{50} if n is late. F' denotes F_n without the rows and monomials of total length > r_1 and without the regular terms whose support has a diameter > r_1. For a set Om of sites of T_m consider the variables y_e, e belonging to Om, with |y_e| <= 2 rho, and suppose that all blocks at distance <= 4 r_1 from Om that are not in Om are good, and that |1 - V_p| <= rho in this region. Let

  Psi(y) = F'(U~) + sum_e (1/2) beta_n c_p |1 - V_e Q_e(U~)^{-1}|^2 - sum_e log j(y_e),   U~_e = e^{y_e} W_e,

j = the density of the Haar measure in exponential coordinates; Q_e does not depend on the tags here, by Lemma B.2.

**Lemma B.4.** Psi is C^2 in these variables, and with lam = ka^{-C} b, Lam_1 = ka^C b, r_2 = 4 r_1:

  Hess Psi >= lam,   sum_{e'} |d_e d_{e'} Psi| <= Lam_1,   |d_e Psi| <= b,   d_e d_{e'} Psi = 0 if dist(e,e') > r_2.

The same holds if some of the variables are held fixed at values with |y_e| <= 2 rho. (Here and below distances are in units of T_m. The number r_1 in the definition of F' is in units of T_n, which are smaller, so there is room to spare.)

*Proof.* In this region all plaquettes have |1 - U_p| <= 12 rho < tau. So there are no flags, all tests kept(p) hold, and all terms are smooth.
 *Errors.* Let a = (a_e) be a variation, extended by 0. For a plaquette let (da)_p be the derivative of log U_p (transported to the base point), and for a link e of T_m let q_e(a) in su(2) be the derivative of Q_e, times Q_e^{-1}. The second derivative of (1/2)|1 - U_p|^2 is at least |(da)_p|^2 - C rho sum_{e in p} |a_e|^2, because the first derivative of this function is O(rho). In the same way the second derivative of (1/2)|1 - V_e Q_e^{-1}|^2 is at least |q_e(a)|^2 - ka^C rho |a|^2 (sum over the patch), as V_e Q_e^{-1} = 1 + O(ka^C rho).
 For the rows, (1/2)|ell_p|^2 has the second derivative |ell_p'|^2 + ell_p.ell_p'' >= -|ell_p| |ell_p''|, and |ell_p| <= ka^C rho; the sum over p is at least -ka^C rho |a|^2, by the weights e^{sg |w|}. A cubic or quartic monomial that is differentiated twice keeps a factor X(U_{p'}) = O(rho). The loop terms contribute at most ka^C H^{1/4} |a|^2, without a factor beta. For the regular terms sum_{e'} |d_e d_{e'} sum_i E_i| <= ka^C M^8 b^{-11/10} tau^{-2} <= 1. The Haar density contributes C |a|^2. Altogether

  Hess Psi [a,a] >= beta_n ( c_d sum_p |(da)_p|^2 + c_p sum_e |q_e(a)|^2 ) - (ka^C rho b + ka^C H^{1/4}) |a|^2.     (B.3)

 *Coercivity.* I claim: |a|^2 <= ka^C ( sum_p |(da)_p|^2 + sum_e |q_e(a)|^2 ). Let e belong to x in Om and end in B(x'), and let N_x be the cube of radius J_n + 7 about x in T_m. As |1 - V_p| <= rho, there is a gauge gam on the sites of N_x in which all V_e are 1 + O(ka^C rho). Use gam(y) on the whole block B(y). Then all links of U~ over N_x are 1 + O(del), del = ka^C rho, and a becomes a' = Ad(gam) a, which vanishes on the trees.
 Let d_0 be the ordinary lattice curl, and E^2 the sum of |(d_0 a')_p|^2 over the plaquettes over N_x. Summing a' along the coordinate paths from the lowest corner gives a function phi with a' = d_0 phi + r, |r| <= ka^C E. As a' = 0 on the trees, phi differs from phi(centre) by at most ka^C E on each block. So a'_e = phi(x') - phi(x) + O(ka^C E) (values at the centres; 0 for the difference if x' = x).
 If x' is a neighbour of x, let q_0 be the derivative of Q_{(x,x')} at the field 1. On a gradient d_0 phi it is phi(x') - phi(x), by the gauge covariance in (R1) (Q_e = 1 for the field 1); and |q_0(r)| <= ka^C |r|. So |a_e| <= |q_0(a')| + ka^C E. Finally d_0 a' and q_0(a') differ from (da)_p and q_e(a), in the gauge gam, by at most ka^C del |a|_x, where |a|_x is the norm of a over N_x. Square, and sum over e; every plaquette and every link occurs at most ka^C times. This gives |a|^2 <= ka^C (sum |(da)_p|^2 + sum |q_e(a)|^2 + del^2 |a|^2), and the last term is absorbed.
 With (B.3), Hess Psi >= ka^{-C} b. The other bounds follow in the same way without the signs. []

### B.6 How far an influence reaches

**Lemma B.5.** Let I be a finite set with a metric and let y = (y_i), i in I, y_i in R^3. Let Psi_1, Psi_2 be C^2 for |y_i| <= 2 rho, with Hess Psi_1 >= lam, sum_j |d_i d_j Psi_1| <= Lam_1, d_i d_j Psi_1 = 0 if dist(i,j) > r_2, and |d_i Psi_1|, |d_i Psi_2| <= G. Suppose that Psi_1 - Psi_2 depends only on the y_i with i in F, and let q be a subset of I at distance >= R from F. Let mu_1, mu_2 be the probability measures on the product of the balls |y_i| <= rho with densities proportional to e^{-Psi_1}, e^{-Psi_2}. Then the laws of (y_i), i in q, under mu_1 and mu_2 differ in total variation by at most

  20 G^2 |I|^{3/2} lam^{-1} exp(-(R - r_2) lam/(4 Lam_1 r_2)),   if this is <= 1.

*Proof.* Let psi_k be smooth convex functions of |y| on |y| < 2 rho which vanish for |y| <= rho, tend to infinity at |y| = 2 rho (so fast that the diffusions below do not reach the boundary), and with psi_k(y) -> infinity as k -> infinity for rho < |y| < 2 rho. The measures mu_i^k with the densities exp(-Psi_i - sum_j psi_k(y_j)) converge to mu_i in total variation as k -> infinity. Let Y^1, Y^2 solve

  dY^i = -grad(Psi_i + sum_j psi_k(y_j))(Y^i) dt + sqrt(2) dW

 with the SAME Brownian motion W and with initial laws mu_1^k, mu_2^k; these laws are stationary. Let De = Y^1 - Y^2, w_i = e^{al dist(i,F)} with al = lam/(4 Lam_1 r_2), and De_w = (w_i De_i). As the noise cancels, |De_w|^2 is differentiable in t. The terms from psi_k have a good sign for each i separately, since the gradient of a convex function is monotone. grad Psi_1(Y^1) - grad Psi_1(Y^2) = k De, where k is a mean of Hessians of Psi_1. So

  (1/2) d/dt |De_w|^2 <= - sum_{i,j} w_i^2 De_i.k_{ij} De_j - sum_{i in F} De_i.d_i(Psi_1 - Psi_2)(Y^2) <= -(lam - (e^{al r_2} - 1) Lam_1) |De_w|^2 + 2 G |I|^{1/2} |De_w|.

 Here w_i k_{ij} w_j^{-1} differs from k_{ij} by at most (e^{al r_2} - 1) |k_{ij}|, and w = 1 on F. As al r_2 <= 1/4, the bracket is >= lam/2. So for large t, |De_w| <= 5 G |I|^{1/2}/lam: there is a coupling of mu_1^k and mu_2^k with |y^1_i - y^2_i| <= 5 G |I|^{1/2} lam^{-1} e^{-al dist(i,F)} for all i.
 Given the y_i with i not in q, the law of (y_i), i in q, is the same for both measures. It has a density proportional to e^{-Psi_1}, and it depends only on the y_i at distance <= r_2 from q. If these are changed, the logarithm of the density changes, up to a constant, by at most 2 G sum_i |change of y_i|, so the law changes in total variation by at most twice this number, if it is <= 1/2. Insert the coupling and let k -> infinity. []

### B.7 The density as a positive product of local factors

Let eta = b^{-1/2} H^{1/2}; so t_n < 12 rho < eta < tau. A *bad point* of a field on T_n is a vertex of a plaquette with |1 - U_p| > eta. Every flag is a bad point. For late n let D = b^{40} and k_* = b^4 (rounded to integers), and let the *clusters* be the classes of bad points that are connected by steps of length <= D. T_* is the event that every cluster has at most k_* points if n is late, and that there are no bad points if n is early.

**Lemma B.6.** There are functions th_x(U) >= 0, x in T_n, which depend only on U at distance <= r_1 from x, with th_x = 1 if x is not a bad point, such that the probability law with the density proportional to D'(U) = e^{-F'(U)} prod_x th_x(U) differs from the law of U_n in total variation by at most e^{-L^5} if n is early, and by at most e^{-b^3} if n is late. For late n the functions th_x of the points of a cluster do not depend on U at distance > D from the cluster.

*Proof.* *Truncation.* |F_n - F'| <= |T_n| b ka^C exp(-r_1/(ka^C M)), and M <= C log^2 b. This is at most e^{-2 L^5} for early and e^{-b^{40}} for late n.
 *Early levels.* th_x = 1 if x is not bad, and 0 otherwise. By Lemma B.1 the probability of a bad point is at most C |T_n| e^{-H^{1/6}} <= e^{-2L^5}, and g_n = 1 without bad points.
 *Late levels, probability of T_*.* If a cluster has more than k_* points, there are k_* bad points connected by steps <= D. There are at most |T_n| (C D^4)^{2 k_*} such sets, and k_* points belong to at least k_*/4 different plaquettes, chosen in at most C^{k_*} ways. By Lemma B.1 the probability is at most exp(C b + C k_* log b - k_* H^{1/6}/4) <= e^{-k_*}.
 *Erasing a cluster.* Let U be in T_* and let C be one of its clusters. Claim: one can change U on at most b^{25} links, all at distance <= b^5 from C, such that the new field has no flag at distance <= D/2 from C and has no new flag anywhere. This is done with Lemma B.7 below. Let ro be the largest integer with eta <= c_3 ro^{-2}; so ro <= b^{1/4}, and C_3 ro^{-2} < tau. Take cubes of half-side 8 ro about the points of C, and replace two boxes at distance <= 2 by the smallest box that contains both, as long as there are such pairs. The boxes at the end have sides between 16 ro and 20 ro k_* <= b^5 (they do not wrap around T_n). Every point of C is at distance >= 8 ro from the boundary of its box, and different boxes have a distance >= 3. So the plaquettes in the boundary of a box contain no bad point. By Lemma B.7 the field can be changed inside the boxes such that all plaquettes there have |1 - U_p| <= C_3 ro^{-2} < tau.
 *Factors.* Call a label i short if (2M + 1) nu(S_i) < D/10. If K_i(U) is not zero, S_i contains a flag; if i is short, all flags in S_i belong to one cluster. For a cluster C let a_C be the sum of prod K_i over the finite sets of short labels with flags in C whose supports are disjoint and whose inventories have as union the set of flags in C (a_C = 1 if there are none). a_C depends on U only at distance <= D/5 from C. The corresponding sum of absolute values, also without the condition on the union, is at most exp(k_* e^{-H^{1/5}}) <= 2.
 Erase all clusters except C. This does not change a_C, which depends only on the flags in C and on U at distance <= D/5 from C. (There may be new bad points near the erased clusters, with eta < |1 - U_p| < tau; they are not flags and play no role here.) In the new field all flags are in C, so g_n = a_C + (terms with a long label), and these terms are at most 2 k_* exp(-c_e D/(10(2M + 1))) <= e^{-b^{35}}. If C is erased too, g_n becomes 1; by (B.2) this changes log g_n by at most b^2 b^{25}. So a_C >= e^{-b^{27}} - e^{-b^{35}} >= e^{-b^{28}}.
 *Product.* In g_n(U) sort the families by their set f of long labels. A cluster is *touched* by f if it is at distance <= D/5 from the support of a label in f. The short labels give the factor a_C for every cluster that is not touched, and a factor of absolute value <= 2 for the others. So

  | g_n(U)/prod_C a_C - 1 | <= sum_{f not empty} prod_{i in f} k_i (2 e^{b^{28}})^{h_i} <= exp( sum_{i long} k_i (2 e^{b^{28}})^{h_i} ) - 1,

 h_i = the number of clusters touched by i. Points of different clusters have a distance > D, and S_i is covered by nu(S_i) balls of radius M with connected union; walking around a spanning tree of these balls gives h_i <= 1 + C (2M + 1) nu(S_i)/D <= C (2M + 1) nu(S_i)/D for a long label. So (2 e^{b^{28}})^{h_i} <= e^{c_e nu(S_i)/2}, and the sum over the long labels is at most |T_n| exp(-c_e D/(20(2M + 1))) <= e^{-b^{35}}.
 Put th_x = a_C^{1/|C|} if x is in a cluster C with at most k_* points and a_C > 0, th_x = 0 if x is in another cluster, and th_x = 1 if x is not bad. The range is at most (k_* + 2) D <= r_1. On T_* the logarithms of D_n and D' differ by a constant and at most e^{-b^{30}}, and D' = 0 off T_*. []

**Lemma B.7 (filling).** There are constants c_3, C_3 with the following property. Let ro >= C_3 be an integer, and let Q be a box in Z^4 with all sides >= 8 ro. Let U be an SU(2) field on the links in the boundary of Q with |1 - U_p| <= c_3 ro^{-2} for all plaquettes in the boundary. Then U can be extended to the links of Q such that |1 - U_p| <= C_3 ro^{-2} for all plaquettes of Q.

*Proof.* *A gauge on the boundary.* Divide the sides of Q into intervals of integer lengths between ro and 2 ro. The boundary becomes a complex of boxes ("cells") of the dimensions 0 to 3. In the axial gauge g_c of a cell c all its links are 1 + O(ro^{-1}).
 Claim: there is a gauge transformation g of the whole boundary such that all links of g.U are 1 + O(ro^{-1}). Construct g on the cells of dimension 0, 1, 2, 3 in turn; on the cells of dimension 0 let g = 1. Let g be constructed on the boundary of a cell c of dimension 1, 2 or 3, and put u = g g_c^{-1} there. For neighbours z, z' in the boundary of c, |u(z) - u(z')| <= C/ro, since the link between them is 1 + O(ro^{-1}) in both gauges. It is enough to extend u to c with the same kind of bound. For dimension 1 use a geodesic. For the dimensions 2 and 3 the boundary of c has dimension <= 2. After scaling c to size 1, u has a bounded Lipschitz constant, so for small eps its image is covered by C eps^{-2} balls of radius C eps. Their total volume is C eps, less than the volume of S^3 if eps is small. So there is a point p of S^3 whose distance from the image is at least some eps_0 > 0, which depends only on the constants. Let ga_h, 0 <= h <= 1, move the points of S^3 minus {p} along great circles to -p: in polar coordinates about -p the angle psi becomes h psi. On the points at distance >= eps_0 from p, |ga_h(u) - ga_h(u')| <= C h |u - u'|, and |ga_h(u) - ga_{h'}(u)| <= C |h - h'|. Write a point z of c as centre + h (z_1 - centre) with z_1 in the boundary, and put u(z) = ga_h(u(z_1')), z_1' the lattice point nearest to z_1. For neighbours, h changes by O(1/ro) and h |z_1 - z_2| = O(1), in lattice units. So u changes by O(ro^{-1}). This proves the claim.
 *Extension.* Let A_e = log (g.U)_e = O(ro^{-1}). The sum of A around a plaquette in the boundary is O(ro^{-2}). Interpolate: on every unit 3-cube of the boundary let a_mu be the bilinear interpolation of the values A_e of the four links in direction mu. This is an su(2)-valued 1-form a on the boundary of Q with continuous tangential components, |a| = O(ro^{-1}) and |da| = O(ro^{-2}), and the parallel transport of a along a unit link is (g.U)_e.
 Let the sides of Q be [0, a_j], let h(y) be the distance of y in Q from the boundary, and for h <= ro let pi(y)_j = a_j (y_j - h)/(a_j - 2h). This maps the boundary of the smaller box {distance >= h} onto the boundary of Q, and pi has a Lipschitz constant C, since a_j >= 8 ro and |2 y_j - a_j| <= a_j - 2h. Let a~ = (1 - h/ro) pi^* a for h <= ro and a~ = 0 for h > ro. Then |a~| = O(ro^{-1}), |da~| = O(ro^{-2}). Define the links of the new field, in the gauge g (extended by 1), as the parallel transports of a~ along the unit links. In the boundary nothing changes. Around a unit square the holonomy is 1 + int da~ + O(ro^{-2}) = 1 + O(ro^{-2}), by Stokes' theorem. []

### B.8 Decoupling

The parameters are, for the step from n = m + 1 to m (lengths in units of T_m except r_1):

  early n:  r_1 = L^8,  R = L^{14},  w_m = L^{15},  eps_m = e^{-L^4};     late n:  r_1 = b^{50},  R = b^{60},  w_m = b^{90},  eps_m = e^{-b^2}.

*Coordinates* are the variables U~_e, e in N_t, and the tags t. The coordinate belongs to a site x of T_m as in B.4; V_e, e = (x, x + mu), belongs to x.

**Lemma B.8.** Let A be a box in T_m with sides <= 10 w_m, and let N(A) be the set of the sites at distance <= w_m from A. Let PP be any set of coordinates. Let Y consist of the V_e that belong to N(A) and of the coordinates in PP that belong to N(A). Let X_A be the family of the coordinates that belong to A and are not in PP. Let Z be the family of all V_e and all coordinates that do not belong to N(A). Then under P

  E d_TV( law(X_A | Y, Z), law(X_A | Y) ) <= eps_m.

*Proof.* The left side is d_TV of the joint law of (X_A, Y, Z) and of the law under which X_A and Z are conditionally independent given Y, with the same laws of (X_A,Y) and (Y,Z).
 *Two copies.* Let P' be the law of (U~, t, V) with D'(U~) K_m(U~,t;V) as density, D' from Lemma B.6. It differs from P by at most eps' = e^{-L^5} or e^{-b^3}. If (X,Y,Z) is replaced by a law at distance eps', the left side changes by at most 4 eps'. So we may work with P'. Given Y, let (om, om') be two independent copies of all other variables (coordinates and the V_e outside N(A)), drawn from the conditional law under P'. Let Xi(x) be the pair of the values of all coordinates belonging to x in the two copies; for x outside N(A) it contains also the pair of the V_e.
 For x in N(A) at distance >= 2 from its complement (so that the V_e in the plaquettes with lowest corner x belong to N(A)) let the *mark* of x be 1 if the block x is good in BOTH copies, and 0 otherwise. The marks are symmetric in the two copies. Let Xi_ext be the family of the Xi(x) with x outside N(A), and Xi_ext^s the same with the two copies exchanged. Consider the conditional law k(. | Y, marks, Xi_ext) of the Xi(x), x in N(A). *Claim:* if p is a bound for

  E d_TV( k(Xi_A | Y, marks, Xi_ext), k(Xi_A | Y, marks, Xi_ext^s) ),     (B.4)

 then the left side of the lemma, for P', is at most p. Indeed, draw Xi*_A from k(. | Y, marks, Xi_ext^s). As the law of the pair is symmetric, (Y, marks, Xi_ext^s, Xi*_A) has the same law as (Y, marks, Xi_ext, Xi_A). So the first copy in Xi*_A, together with the first copy in Xi_ext, which is the second copy in Xi_ext^s, has the law of (X_A of the first copy, Z of the second copy) given Y: conditionally independent. And the first copies in Xi_A and Xi_ext have the joint law. This proves the claim.
 *The separating layer.* Divide T_m into cells, boxes with sides between R and 2R; two cells have distance 1 if they touch, and so on. Call a cell *inner* if all cells at distance <= 5 are contained in N(A). An inner cell is *defective* if some block in a cell at distance <= 4 has the mark 0. Let CC be the set of all cells that can be reached from a cell that is not inner by a chain of defective cells with consecutive distances <= 2, together with all cells that are not inner. CC is a function of the marks.
 Suppose that CC contains no cell at distance <= 3 from A, and let SL be the set of the cells at distance exactly 2 from CC. The cells in SL are not defective, otherwise they would be in CC. Every factor of the density of P' depends on variables in a set of diameter < R. So, given Y, the marks and the Xi(x) in SL, the Xi(x) in the cells at distance >= 3 from CC, among them those in A, are independent of all Xi(x) in the cells at distance <= 1 from CC, among them Xi_ext.
 *Influence.* Compare the laws of Xi on SL under k(. | Y, marks, Xi_ext) and under k(. | Y, marks, Xi_ext^s). Reveal the cells of SL one after the other. Let q be the next cell, and suppose that on the cells revealed before the values are the same. Condition in addition on all Xi(x) outside the cells at distance <= 1 from q. All blocks in the cells at distance <= 4 from q are good in both copies. So in the cells at distance <= 1 from q:
 - each free variable y_e of each copy runs through the ball |y_e| <= rho, independently of the marks (some variables are fixed, by PP or because their cell was revealed);
 - there is no bad point at distance < 2R, so the factors th_x that are not 1 do not depend on the free variables, and the frame and bond tags are uniformly distributed and independent of everything (Lemma B.2);
 - so the free y_e of each copy have a density proportional to e^{-Psi}, with Psi as in Lemma B.4.
 Two different conditions outside change Psi only in the variables at distance <= r_2 from the complement of the cells at distance <= 1 from q, hence at distance >= R - r_2 from q. Lemma B.5, for the sum of the functions Psi of the two copies, bounds the change of the law of Xi on q by b^C R^C exp(-ka^{-C} R/r_1) <= eps'' := e^{-L^5} for early n (R/r_1 = L^6) and <= e^{-b^8} for late n. (By (K2) ka^C is a constant for early n.) This holds for any two conditions, so also after averaging over them. Hence the two laws of Xi on SL differ by at most |SL| eps'', and by the Markov property above so do the two laws of Xi_A.
 *Chains of defective cells.* If CC contains a cell at distance <= 3 from A, there is a chain of J >= w_m/(8R) different defective cells with consecutive distances <= 2, which starts at distance <= 2 from a cell that is not inner. Its number is at most C w_m^4 625^J for given J. Choose from the chain J' >= cJ cells whose neighbourhoods of radius 4 are disjoint. In each of these neighbourhoods some block is bad in one of the two copies. There are at most (C R^4)^{J'} choices, and at least J'/2 of the bad blocks belong to the same copy. Under the law of two copies built from P instead of P' (which costs at most 4 eps' for the whole event) each copy has the law P. So by Lemma B.3 the probability is at most sum_J C w_m^4 625^J (C R^4)^{J'} e^{-J' H^{1/8}/2} <= exp(-(w_m/R) H^{1/9}).
 Altogether p <= exp(-(w_m/R) H^{1/9}) + |N(A)| eps'' + 8 eps', which is less than eps_m/2. []

### B.9 The reverse rules, and the proof of Theorem 8

*Proof of Theorem 8.* Let K = 16 and P_0 = max(163, C_0 + 1).

**(a) The rules.** For a step from T_m to T_{m+1} divide T_m into boxes A ("large cells") with sides between 3 w_m and 6 w_m, an even number in every direction (s d_m >= 100 w_m). Colour them with 16 colours by the parities of their positions; cells of one colour have distances >= 3 w_m. Given V on T_m, draw in this order:
 1. for the colours 1, ..., 16 in turn, for every large cell A of this colour, independently, the family (U~_e), e in N_t belonging to A, from the conditional law under P *on the periodic cube of side s* given the V_e and the U~_e of the cells of former colours that belong to N(A);
 2. for the colours in turn, for every A of this colour, independently, the frame tags of A from the conditional law given the V_e, all U~_e and the frame tags of cells of former colours that belong to N(A);
 3. for every link e of T_m, independently, t_e with probability proportional to a(t_e | U~, t) n_m(V_e Q_e(U~,t)^{-1}); this is the exact conditional law;
 4. h at all sites of T_{m+1} that are not centres, independently, Haar distributed; and U = h^{-1}.U~.

**(b) Error on the cube X.** Under P the sequence U_0, (U_1, t), (U_2, t), ... is a Markov chain too. Let P'' be the law of the history if U_0 has its true law and the rest is drawn by the rules. In the step m the law of a family in 1. or 2., given everything that was drawn before, is replaced by a law that depends only on what belongs to N(A). What was drawn before outside N(A) contains the other cells of the same colour. So by Lemma B.8 (applied twice, and with the fact that averaging over a part of Z does not increase the distance) the mean error is at most eps_m for each A, and

  d_TV(P, P'') <= sum_m 2 |T_m| eps_m <= C L B^C e^{-L^4} + sum_{m >= m_*} exp(C b_{m+1} - b_{m+1}^2) <= e^{-L^3}.

**(c) Positive densities.** Consider the history on X, or on any box Lam with sides in s Z, where the rules are used with the same large cells, continued with period s. Let the reference measure be the product of the Haar measures for U_N, ..., U_0 and of the tag probabilities a(t_x | U) and a(t_e | U, t). The law P has the density Z^{-1} D_N(U_N) prod_m prod_e n_m(V_e Q_e^{-1}) > 0.
 The conditional density of the family of A in 1. is a quotient of integrals of the function D_{m+1}(U~) sum_t K_m(U~,t;V), which lies between two positive constants for given N and s; so it is a function n_A > 0, bounded from above and below. In 2. the conditional probability is prod_{x in A} a(t_x | U~) e_A with a function 0 < e_A < infinity (the rest of the density is an integral of positive functions); where one of the a(t_x | U~) vanishes, e_A is not defined and not needed, because such histories have probability 0 under all laws considered here. In 3. it is a(t_e | U~,t) n_m(V_e Q_e^{-1})/S_e with S_e = sum of the numerators. The change from U to (U~,h) preserves the Haar measure.
 Let f be the function in (e) and let QQ be the law of the history if u = U_0 has the density e^{-f_Lam}/Z*(Lam) and the rest is drawn by the rules. Then dP/dQQ = (Z*/Z) e^S with

  S = -(1/2) beta^(N) sum_p |1 - (U_N)_p|^2 + f_Lam(U_0) + sum_m [ sum_e log S_e - sum_A log n_A - sum_A log e_A ],     (B.5)

 a finite sum of finite local terms.

**(d) Seeds, locality, signs.** Every choice in the rules can be made with one uniform variable for each A (and each pass), link or site: the choice is a Borel function of this variable and of what the rule reads. Assign these variables to the site of level zero in whose cell z + [-1/2, 1/2)^4 (in units of level zero) the lowest corner of A lies, and combine the variables assigned to z, together with infinitely many unused ones, to one uniform variable zeta_z. So the history is a function of (u, zeta), and S(u, zeta) is a sum of terms phi_z(u, zeta).
 *Radius.* In one step the 32 passes read at most to the distance 32 (6 w_m + w_m) + ka <= 300 w_m, in units of T_m. In units of level zero all steps together reach to the distance sum_m 300 w_m/d_m <= 500 L^{15} + sum_{m >= m_*} 300 b_{m+1}^{90}/d_m <= L^{16}/100, since d_m >= B^{200} 3^{m - m_*} there. The terms in (B.5) add at most the same.
 *From the fine field to (u, zeta).* Given U = U_N, draw the history forwards with the kernels, using independent seeds xi. In the resulting history every value of the rules is known; for each of them draw the uniform variable from its conditional law given what the rule reads and the value that it gives; draw the unused variables anew. This is a local map (U, xi) -> (u, zeta), with radius <= L^{16}. If U has the law P, the pair (u, zeta) has the density (Z*/Z) e^{S(u,zeta)} with respect to pi = P* x dzeta: this is (S2).
 *Signs.* Here the cells of level zero are z + [-1/2,1/2)^4, z in Z^4, while Section 5 uses x + [0,1)^4. A translation of the fine lattice turns one convention into the other. Let al = (d - 1)/(2d), d = d_N, and a = (al,al,al,al). As d is odd, a is a vector of the fine lattice, and z + a runs through x + [0,1)^4 when z runs through x + [-1/2,1/2)^4 (fine sites). So the maps u, zeta of Section 5.2 are the ones constructed here, applied to the translated field U(. + a); the radius grows by less than 1. A field with a twist in the convention of Section 5 goes over into one whose signs are constant on the cells used here, and a central gauge transformation that is constant on the cells x + [0,1)^4 goes over into one that is constant on the cells z + [-1/2,1/2)^4, with the same values at the points of Z^4. (Without the translation the clause on signs in (S1) would fail as it stands, because the variables h of rule 4, at the sites of a block that is cut by the boundary of a cell x + [0,1)^4, would change. Found by referee N; an earlier version said that the difference does not matter.)
 A central gauge transformation si that is constant on the cells z + [-1/2,1/2)^4 acts on the fields of all levels, by the values of si at the sites; as all d_m are odd, every block B(x) lies in one cell, so si is constant on the blocks. By (R1) the forward kernels commute with si, with the same tags and the same noises v_e = V_e Q_e^{-1}, and U~_e becomes si(x) U~_e si(x'). For the reverse rules 1. and 2. the conditional laws are covariant under the signs si: T_m -> {1,-1}. On the family of the V_e that a rule reads, these signs act freely up to a constant sign, which acts trivially on everything. So there is a Borel fundamental domain, for instance Re V_e > 0 on the links e of a spanning tree of the graph that consists of all links belonging to N(A), the end points x + mu outside N(A) included (with a rule for Re V_e = 0). Choose the Borel functions above on the fundamental domain and extend them covariantly. In the rules 3. and 4. nothing has to be done. So zeta does not change under si, phi does not change if si is applied to u, and all this makes sense on boxes with a twist. This proves (S1), with the translations by s Z^4.

**(e) Level zero.** Let ell'_p be the rows at level 0 without the terms with |w_i| > L^8, and

  f_x(u) = B sum_p [ (c_d/2) |1 - u_p|^2 + (1/2) mean over s of |ell'_p(s_x u)|^2 ],   p = the six plaquettes with lowest corner x,

 where s runs over the 384 permutations with reflections of the axes and s_x is s about the site x. (In F_0 they are taken about the origin; as the rows are translation invariant, the sum over x is the same.) (G1) holds with c_1 = c_d/2. f_x is gauge invariant and has the range 2 L^8, and the family f commutes with the translations by Z^4.
 (G2): |1 - u_p|^2 = |log u_p|^2 + O(tau^4), X(u_p) = log u_p + O(tau^3), and transport along different paths of length <= L^8 differs by O(L^{16} tau). So f_x = (B/2) q_x + O(B ka_0^C L^{16} tau^3), beta = B, with q_x(y) = sum_p [ c_d |y_p|^2 + mean over s of |sum_i a_{p,i} (s_x y)_{p_i}|^2 ]. The symbol of W is c_d + mean of R(q)* R(q), R(q) the 6 x 6 matrix of the sums of a_{p,i} e^{iq.(shift)}; its derivatives are bounded by moments of the weights.
 W(0) commutes with the reflection of a single axis, which changes the sign of the plaquettes that contain this axis; so it is diagonal; and by the permutations of the axes it is a multiple of 1. By the normalisation of the rows in (R2) this multiple is 1 + O(e^{-L^6}); the error comes from the rows being cut at the length L^8. (The value is used only in B.14.)
 *Comparison with the true law on X.* Let G_0 be the set of the fields u on T_0 without flags. On it, F_0 = f_X + O(s^4 ka_0^C (B tau_0^3 + H_0^{1/4} tau_0^2 + B^{-11/10}) + e^{-L^7}) = f_X + O(B^{-0.4}), and g_0 = 1. By Lemma B.1 P(U_0 not in G_0) <= C s^4 exp(-H_0^{1/6}), and by (G1) P*(G_0^c) <= exp(-c_1 H_0^2 + C s^4 L); both are <= e^{-L^3}. So the density of the law of U_0 with respect to P* is 1 + O(B^{-0.4}) on G_0.

**(f) The estimate (C).** For two probability measures with the total variation distance delta, |log(dP/dP'')| > h, 0 < h < 1, has probability at most 4 delta/h under both: if the quotient is > e^h, then 1 - dP''/dP >= h/2, and so on. So with (b), |log(dP/dP'')| <= B^{-1/4}/2 except with probability 16 B^{1/4} e^{-L^3} under P and under P''. By (e) log(dP''/dQQ), which is the logarithm of the density of the law of U_0 with respect to P*, is O(B^{-0.4}) on G_0, and QQ(E) <= 2 P''(E) + P*(G_0^c) for every event E. Hence |S + log(Z*/Z)| <= B^{-1/4} except on a set of measure <= e^{-L^2} for P and for QQ. This is (C) with c_X s^4 = log Z(X) - log Z*(X).
 The case N = 0 is included; there are no steps. []

### B.10 Remarks

1. *What is needed from the release.* Existence of the histories for one period s, all N, with the bounds in (R1), (R2); and, so that s may be as small as a power of log B, the remark on Z.minLength (READ OFF). Corollary 8.2 and Lemma B.9 use in addition that the kernels of different N agree up to the couplings (third and fourth sentence of (R1); Remark 6 in B.11 says how to do without it in Corollary 8.2). Not needed, neither for Theorem 8 nor for Corollaries 8.1 and 8.2: its statements about continuum limits (one of them, (CONV), is used for uniqueness in B.12; its bounds for local fields, (FB), in B.13; and its formula for insertions, (INS), in B.14), about the running of the coupling beyond b_m/2 <= beta_m <= 2 b_m (used only in Theorem 12 (d)), and its other periods.
2. *Differences from the draft.* Only one cube occurs (Theorem 7). The coupling argument of its Theorem 183 (exploration with preassigned coins, comparison in Wasserstein distance, a variance formula for manifolds with boundary) is replaced by one separating layer of good cells, chosen as a function of the marks, and by Lemma B.5, whose proof is a synchronous coupling and uses the convexity of only one of the two functions. Lemma B.8 holds with arbitrary pins from the start, tags included; this closes the gap that auditor K found at l. 36215. The draft has the twisted boxes only for SU(n) and only in law; the equivariant choice of the rules and the seeds zeta as local functions of (U, xi) are not in it. Early and late levels are treated together. For SU(2) the filling lemma needs only that a surface does not fill S^3. Lemma B.1 is the draft's Lemma 178, Lemma B.6 its Lemma 176 and Corollaries 175, 177, Lemma B.4 its Lemma 182.
3. *What it does not do.* It says nothing about B below B_1, that is, about boxes of the size where the coupling is of order one.

### B.11 A continuum limit with a gap, along a subsequence

B and s are fixed now, and N -> infinity. The base is R^2: the directions 1, 2 form a torus of side 2s with the twist, the directions 3, 4 are infinite. Lengths are in units of level zero, so T_M has the spacing 1/d_M. Fields are lifted to the covering space as in Section 5.2.

*The states.* By Theorems 8 and 7, Phi_+ < 1/50 for the base sides 8s, for every N. So for every N the twisted tori have an infinite-base limit <.>_N on the bounded gauge-invariant local functions of U_N (Theorem 1 and Step 5 of Section 2.2). Given U_N draw U_{N-1}, ..., U_0 with the kernels K_m. Let AA^M be the set of the bounded gauge-invariant Borel functions F of finitely many links of T_M. For F in AA^m and m <= M <= N let K_{m,M}F be the conditional mean of F(U_m) given U_M, and om_N(F) = <K_{m,N}F>_N. By (R1) K_{m,M}F is gauge invariant, and it depends only on the links of U_M at distance <= c_m - c_M from the links of F, where

  c_m = sum_{j >= m} (J_{j+1} + 5)/d_j <= 2 ka_m/d_m.

By (R1) K_{m,M} depends on N only through the couplings beta_{m+1}, ..., beta_M in the noise densities. Let DD be the union over M of the groups (2/d_M) Z; it is dense in R. tau_t is the translation by t in direction 3, and th the reflection y_3 -> -y_3.

**Corollary 8.2 (PROVED from Theorem R and Z.minLength = 0).** Let B be large enough. Every sequence of numbers N has a subsequence (N_j) such that:

(a) om(F) = lim_j om_{N_j}(F) exists for every M and every F in AA^M. Under om any k links of U_M have a joint density with respect to the Haar measure between exp(-C ka_M b_M k) and exp(C ka_M b_M k).
(b) om is invariant under tau_t, t in DD, and under th, and om(th(F)* . F) >= 0 for the functions F in AA_+^M (the F in AA^M whose links lie in y_3 > c_M; any M). There are a Hilbert space HH, a self-adjoint operator H >= 0 on it, a unit vector Om with H Om = 0, and for every F in an AA_+^M a vector [F] in HH, such that [1] = Om, the [F] span a dense subspace, and om(th(F)* . tau_t G) = <[F], e^{-tH} [G]> for 0 < t in DD.
(c) H >= m_1 := log(50/13)/(8s) on the orthogonal complement of Om. So Om is the only vacuum, and there is no spectrum in (0, m_1).
(d) The theory is not trivial: HH is not C Om. More precisely H has spectrum in [m_1, C].
The same holds for direction 4.

*Proof of (a).* The proof of the first half of (B.2) uses only the form of the kernels (for U_N the form of Wilson's action). So it holds on every box with any twist, and the conditional density of k links of U_M given all the others lies between exp(-C ka_M b_M k) and exp(C ka_M b_M k). This passes to the infinite base and to the marginal law of k links. (Functions that are not gauge invariant are averaged over the gauge group first.) So for given k links the densities are bounded in L^infinity uniformly in N. Bounded sets of L^infinity, the dual of the separable space L^1, are weak-* sequentially compact, and there are countably many finite sets of links. A diagonal sequence gives (a). Choose it such that also beta_m converges for every m; this is possible, as b_m/2 <= beta_m <= 2 b_m.
 Then for F in AA^m the functions K_{m,M}F of the theory N_j converge uniformly to a function K^_{m,M}F in AA^M: only finitely many noise densities are involved, and they converge in L^1. So

  om(F) = om(K^_{m,M}F),   m <= M.     (B.6)

 In this sense F and K^_{m,M}F are the same observable, seen on two levels.

*Proof of (b).* *Translations.* The composition of the reflections of axis 3 about two neighbouring sites of T_m is the translation by 2/d_m. By (R1) K_j commutes with it for all j >= m, since d_j/d_m is an integer. <.>_N is invariant under it. For F in AA^m and t in (2/d_M) Z, M >= m, let tau_t F be the function tau_t K^_{m,M}F in AA^M. Then om(tau_t F) = om(F).
 *Reflection.* K_{m,M} and K^_{m,M} map AA_+^m to AA_+^M, because c_m - (c_m - c_M) = c_M; and for F in AA_+^M the function K_{M,N}F depends only on links in y_3 > 0. Let F, G be in AA_+^M. Given U_N, the values of th(F)* and of G are made from the tags and noises at different places, on every level, so they are independent. The plane y_3 = 0 contains sites of all lattices T_j; so by the symmetry in (R1) the conditional mean of th(F)* is th(K_{M,N}F)*. Hence

  om_N(th(F)* . G) = < th(K_{M,N}F)* . K_{M,N}G >_N.     (B.7)

 On the right side stand functions of the Wilson field in y_3 > 0 and their reflections. So for t >= 0 in (2/d_M) Z we have om_N(th(F)* . tau_t F) = <psi, T_3^{t d_N} psi> with the transfer operator of direction 3, T_3 >= 0, divided by its top eigenvalue (first for a finite side M_4 and infinite M_3, then in the limit M_4 -> infinity), and this is >= 0.
 *Hilbert space.* Let AA_+ be the union of the AA_+^M. For F, G in AA_+ let <F, G> = om(th(F)* . G), both functions lifted to a common level by K^; by (B.6) and (B.7) the level does not matter. This form is >= 0; let HH_0 be the Hilbert space that it defines, [F]_0 the class of F. For t >= 0 in DD put T_t [F]_0 = [tau_t F]_0. As th tau_t = tau_{-t} th, <F, tau_t G> = <tau_t F, G>. So |[tau_t F]_0|^2 = <F, tau_{2t} F> <= |[F]_0| |[tau_{2t} F]_0|; iterate this and use |[tau_{2^n t} F]_0| <= sup |F|: |[tau_t F]_0| <= |[F]_0|. So the T_t are well-defined self-adjoint contractions with T_t T_{t'} = T_{t+t'}, and T_t >= 0 by the last paragraph.
 So T_t decreases as t grows. Let P_0 be the strong limit of T_t for t -> 0, a projection, and HH = P_0 HH_0. T_t P_0 = T_t for t > 0, since |T_t (1 - P_0) v| <= |T_eps (1 - P_0) v| -> 0 for eps -> 0. On HH the T_t, t > 0, are injective: if T_t v = 0, then T_eps v = 0 for eps = 2/d_M, M large, because T_t is a power of T_eps; so v = P_0 v = 0. Any two elements of DD are integer multiples of a third one. Therefore H = -t^{-1} log T_t does not depend on t, and T_t = e^{-tH} on HH. Put [F] = P_0 [F]_0 and Om = [1] = [1]_0.
 (HH differs from HH_0 only if some blocked fields are not continuous in time at t = 0. I do not know this, and it does not matter: correlations at positive distances are described by HH.)

*Proof of (c).* Let F be in AA_+^M and F^ = K_{M,N}F. F^ is local. If the side M_4 is so large that the links of F^ miss one column of 4-links, F^ acts in the flip-even sector (Section 2.2). So by Corollary 8.1 one has for every N and every such M_4 >= 8s, and hence in the infinite base,

  < th(F^)* . tau_t F^ >_N - |<F^>_N|^2 <= e^{-m_1 t} ( < th(F^)* . F^ >_N - |<F^>_N|^2 ),   0 <= t in (2/d_M) Z.

 With (B.7) this passes to the limit: <v, T_t v> <= e^{-m_1 t} |v|^2 for v = [F]_0 - om(F) Om. These v are dense in the orthogonal complement of Om.

*Proof of (d).* Take F = min(1, B |1 - u_p|^2), u = U_0, p a plaquette of T_0 in the plane (1,2) at the height y_3 = h, h an integer between c_0 and 2 ka_0 + 2, so F is in AA_+^0. For even t > 0

  <[F], T_t [F]> - om(F)^2 = lim_j ( the covariance of the values of F at the heights -h and h + t under <.>_{N_j} ),

 two plaquettes at distance R = 2h + t. I show that this is larger than a positive constant if R is chosen well. R, m' and then B are chosen in this order.
 *Explicit law.* Let Lam be the box with the sides (2s, 2s, 4sm', 4sm') and the twist (1,0), and let u have the law P*. By Step 2 (c) of Section 5.3 we may replace P* by the trial law there, up to o(1) in total variation. Under it B |1 - u_p|^2 = |x_p|^2 + o(1) in probability, x_p = (d_V Y)_p in R^3, Y Gaussian with covariance Q_V^{-1}. (Here beta = B, by part (e) of B.9.) Let G(R) be the Fourier coefficient at R e_3 of the entry (12,12) of d(q) Q(q)^{-1} d(q)*, on the infinite lattice. On Lam the pair (x_p, x_{p'}) is a Gaussian pair with E x_p x_p^T = E x_{p'} x_{p'}^T = G(0) 1 + O(1/s) and E x_p x_{p'}^T = G(R) 1 + O((1 + R)/s): the covariances on Lam are sums over a shifted grid of mesh pi/s or less, and the gradient of the entry is at most C(c_2, C_2)/|q|. (The signs of the vacuum V in the directions 3, 4 do not matter, and there is no rotation between two plaquettes over the same point of the thin torus.) W, and so G, may depend on B and N, but only within the bounds of (G2); all constants below depend on c_2, C_2 and ka_0 alone. In particular 1/(2 C_2) <= G(0) <= 1/(2 c_2), because the average over q of (|q^_1|^2 + |q^_2|^2)/|q^|^2 is 1/2 (q^ the lattice momentum).
 For W = w.1 this entry is w^{-1} (|q_1|^2 + |q_2|^2)/|q|^2 up to terms of higher order at q = 0. For general W write W(q) = W(0) + O(|q|), W(0) = w.1. As in Step 2 (a) the difference has Fourier coefficients O(R^{-5} (1 + log R)), and since 1/|q|^2 belongs to 1/(4 pi^2 |y|^2),

  G(R) = w^{-1} pi^{-2} R^{-4} + O(R^{-5} (1 + log R)).

 So there is an even R, which depends only on c_2, C_2 and ka_0, with G(R) >= c > 0 and R > 2h. For f(x) = min(1, |x|^2) and Gaussian vectors as above Cov(f(x_p), f(x_{p'})) = sum_{k >= 1} rho^k |f_k|^2, rho = G(R)/G(0), f_k the component of f in the k-th Hermite chaos. f is even, so only even k occur; and |f_2| is bounded from below, since G(0) stays in a compact interval. So the covariance is at least a constant c_R > 0, and for large B it is at least c_R/2 under P* on Lam.
 *True law.* The field u of the cube data is the blocked field U_0, by the construction in B.9 (c), (d) (up to the translation described there under "Signs", which does not change u on Z^4). By (5.7) and (5.8) the covariance changes by o(1) if P* is replaced by the true law on Lam with the twist (1,0), and again by o(1) if this is replaced by <.>_+. The passage from <.>_+ on Lam to <.>_N changes it by at most C Phi_+(2sm') <= C (Phi_G(2sm') + o(1)). This is the proof of Lemma 1.4 (iii) with a = (2sm', 2sm') for the boxes 2a = Lam, 4a, 8a, ...: by its part (i) and Theorem 1 (b) a change of one side costs at most C (e^{2E} - 1) <= C Phi_+(a), and the costs at 4a, 8a, ... are summable. (Part (i) needs that the two functions, read as functions of U_N, live in a slab of width at most 2sm'. The width is at most R + 4 ka_0 + 4, so this is true for large B.) By Lemma 2.1 Phi_G(2sm') is so small that the change is at most c_R/8, if m' is large. So the covariance under <.>_N is at least c_R/4, for all N.
 So <v, e^{-tH} v> >= c_R/4 for v = [F] - om(F) Om, while |v| <= 1 and t <= R. So v is not 0, and H has spectrum below t^{-1} log(4/c_R). []

**Corollary 8.3 (the size of the gap; PROVED from the same two inputs).** For every eta in (0,1) there is B_0(eta) such that for B >= B_0(eta), s as in Theorem 8 and every limit om of Corollary 8.2, the lowest point E_1 of the spectrum of H on the orthogonal complement of Om satisfies

  (1 - eta) pi/(2s) <= E_1 <= (1 + eta) pi/(2s).     (B.8)

The thin side is 2s. So for B -> infinity, that is, when the coupling at the scale of the thin torus goes to 0, the mass gap of the continuum theory is asymptotically pi divided by the thin side: the energy of one free gluon whose momentum is shifted by the twist. (Theorem R defines no physical unit, only the coupling B at level zero. In the usual language of asymptotic freedom B -> infinity means that the thin side goes to 0 in physical units.)

*Proof. From below.* By the last part of Corollary 7.1 the flip-even gap is at least (1 - eta/2) omega_{2s} for all N and all base sides >= 2s m(eta/2). As in the proof of (c) this passes to the limit; and omega_{2s} = (pi/(2s))(1 + O(s^{-2})).

*From above: the observable.* Let u = U_0, and let Gamma(x) be the holonomy of u along the closed 1-line through x, 2s links. ga(x) = Re Gamma(x) is gauge invariant and does not depend on x_1. Let V be the vacuum with the value i on the 1-links that cross y_1 in 2s Z, and +-j on the 2-links that cross y_2 in 2s Z. For u = e^a V the product Gamma(x) contains the factor i once; conjugation by i does not change the i-component; so

  ga(x) = - sum_{0 <= k < 2s} a_1^{(i)}(x + k e_1) + O( (sum_k |a_1(x + k e_1)|)^2 ),     (B.9)

 a^{(i)} the component of a along i. Transport across y_2 in 2s Z multiplies this component by -1, because j i j^{-1} = -i. So the function om_2(x_2) = sin(pi (x_2 + 1/2)/(2s)), 0 <= x_2 < 2s, is an eigenfunction of the covariant Laplacian of the direction 2; it is the real form of the momenta k_2 = +-pi/(2s). Let q = [h, h + s) x [0, s) in the base, h an integer between c_0 and 2 ka_0 + 2, and

  F = f( kap B^{1/2} sum_{y in q} sum_{x_2} om_2(x_2) ga(x_2, y) ),   f(z) = max(-1, min(1, z)),

 with a number kap > 0 that is fixed below and depends only on s, not on N. F contains only 1-links with y_3 >= h, it is gauge invariant and |F| <= 1. So F is in AA_+^0.
 *Explicit law.* Let Lam, m' and the trial law be as in the proof of (d). Under it a = Y B^{-1/2}, and by (B.9) the argument of f is -kap <phi, Y> + o(1) in probability, where phi has only the component phi_1 = om_2 1_q, along i. (The signs of V^h in the directions 3, 4 play no role.) This is a Gaussian variable. On the infinite base its covariance with its translate by t in the direction 3 is a constant times

  int d^2p e^{i p_3 t} |1^_q(p)|^2 (1/2) sum_{+-} (Q(k)^{-1})_{11},   k = (0, +-pi/(2s), p_3, p_4).

 As k_1 = 0, the unit vector e_1 is orthogonal to D(k). So for W = w.1 the entry is 1/(w lap(k)). In general W(q) = w.1 + O(|q|), Q changes by O(|k|^3), and the entry is 1/(w lap(k)) + O(1/|k|). With p = P/s one finds: the correlation of the two variables at the distance t = T s is rho(T) + o(1) for s -> infinity, uniformly for T in bounded sets and over the class of (G2), where

  rho(T) = G_0(T)/G_0(0),   G_0(T) = int d^2P e^{i P_3 T} |b(P)|^2/((pi/2)^2 + |P|^2),

 b the Fourier transform of the indicator function of the unit square. For T >= 1 the P_3-integral can be done: G_0(T) is the integral over P_4 of a positive function times e^{-T E}, E = ((pi/2)^2 + P_4^2)^{1/2}. So rho(T) >= c T^{-1/2} e^{-pi T/2} for T >= 1. On Lam the integral over p is replaced by a sum with the mesh pi/(2sm'), which changes the correlation by O(e^{-m'}) + o(1) for bounded T (Poisson summation for the main part).
 The variance is kap^2 c_s/w up to a factor 1 + o(1) + O(e^{-m'}), c_s a number that depends only on s. Fix kap = c_s^{-1/2}. (w = W(0) may depend on N; so the variance cannot be normalised to 1 with an observable that is the same for all N. Found by referee P. By the normalisation of the rows in (R2) w = 1 + O(e^{-L^6}); the proof does not need this.) Then the argument of f has the law of sig_N X + o(1), X a standard Gaussian variable, with 1/(2 C_2) <= sig_N^2 <= 2/c_2.
 *Conclusion.* Let K >= 2 be an integer and t the least even number >= Ks. The centres of the reflected square and of the square translated by t have the distance 2h + s + t <= (K + 2) s, for large B. For a pair of standard Gaussian variables X, X' with the correlation rho > 0 and sig^2 in [1/(2 C_2), 2/c_2], Cov(f(sig X), f(sig X')) >= rho f_1^2 with f_1 = E[X f(sig X)] = sig P(|X| < 1/sig) >= c. As in the proof of (d) the passages from the trial law to the true law on Lam, and from there to <.>_N, cost o(1) + C Phi_+(2sm'), and Phi_+(2sm') <= Phi_G(2sm') + o(1). Choose m' depending on K: 2m' >= K + 3, so that for large B the slab that contains the two functions has a width of at most 2sm' (this is needed for Lemma 1.4 (i)), and so large that C Phi_G(2sm') and the error O(e^{-m'}) are small compared with K^{-1/2} e^{-pi (K+2)/2}. So for B >= B_0(K) and all N, with v = [F] - om(F) Om,

  <v, e^{-tH} v> >= c K^{-1/2} e^{-pi (K+2)/2},  while  <v, e^{-tH} v> <= e^{-t E_1} |v|^2 <= e^{-t E_1}.

 Hence E_1 <= (pi/(2s)) (1 + 2/K) + (C + log K)/(K s), and this is <= (1 + eta) pi/(2s) if K is large. []
 (The proof shows (B.8) also for the flip-even gap of the lattice theories, for every N, in the infinite base; for finite base sides see Corollary 7.6 (b).)
 (Checks: (B.9), the eigenfunction, and the decay of the smeared correlation: rho(T) T^{1/2} e^{omega_{2s} s T} is 1.64, 1.68, 1.70, 1.71 at T = 2, 4, 8, 16 for s = 16; script `work/scripts/check_one_gluon.py`.)

**Corollary 8.4 (the gap without centre charge; PROVED from the same two inputs).** Let C_1 (C_2) be the flip of the 1-links (2-links) that cross y_1 = -1/2 (y_2 = -1/2) modulo 2s. On the functions F it is a symmetry of om on all levels, and it defines a unitary involution on HH that commutes with H and fixes Om; C_1 C_2 = C_2 C_1. Let HH_n be the subspace of HH where C_1 = C_2 = 1. For every eta in (0,1) there is B_0(eta) such that for B >= B_0(eta), s as in Theorem 8 and every limit om of Corollary 8.2, the lowest point E_n of the spectrum of H on the orthogonal complement of Om in HH_n satisfies

  (2 - eta) pi/(2s) <= E_n <= (2 + eta) pi/(2s).     (B.10)

*Proof. The flips.* On the covering space C_1 is the central gauge transformation with si(y) = (-1)^{floor((y_1 + 1/2)/(2s))}. si is constant on the cells z + [-1/2,1/2)^4, so on every level it acts by its values at the sites, and by (R1) the kernels commute with it, as in B.9 (d): K_{m,M}(F o C_1) = (K_{m,M}F) o C_1, and the same for K^. The states <.>_N are invariant under C_1, being limits of states with this symmetry. So om(F o C_1) = om(F). C_1 maps AA_+^M to itself and commutes with tau_t and th. Hence [F]_0 -> [F o C_1]_0 is well defined and unitary on HH_0, its square is 1, and it commutes with all T_t, so with P_0 and H; and it fixes [1]. The same for C_2. HH_n is the closure of the set of the [F] with F = F o C_1 = F o C_2, because the average over the four flips is the projection onto HH_n and maps each [F] to a vector of this kind.
*From below.* For such an F the function K_{M,N}F has the same symmetry. So in the proof of (c) of Corollary 8.2 the vector on which T_3 acts lies in the neutral flip-even sector of Section 5.5. By Corollary 7.6 (a), with eta/2 in place of eta, the decay rate is at least (2 - eta/2) omega_{2s} for all N and all base sides >= 4sm, hence in the infinite base and in the limit.
*From above.* Let Zt be the argument of f in the proof of Corollary 8.3, g(z) = min(1, z^2), and F_2 = g(Zt), in AA_+^0. C_1 changes the sign of every ga(x), because the closed 1-line through x contains exactly one of the links that C_1 flips; C_2 does not act on 1-links. So Zt is odd under C_1 and even under C_2, and F_2 is neutral. Under the trial law Zt has the law of sig_N X + o(1) as before. For two standard Gaussian variables X, X' with the correlation rho, only the even Hermite components of g(sig X) are nonzero, and

  Cov(g(sig X), g(sig X')) >= rho^2 g_2^2,   g_2 = E[g(sig X) (X^2 - 1)]/2^{1/2},

 and g_2 is a continuous function of sig which is positive for sig > 0, because g(sig x) is a nondecreasing and not constant function of x^2. So Cov >= c rho^2 for the sig that occur, and rho(T)^2 >= c T^{-1} e^{-pi T} for T >= 1. The rest is as in the proof of Corollary 8.3, with m' and then B so large that the errors are small compared with K^{-1} e^{-pi (K+2)}: for v = [F_2] - om(F_2) Om, a vector in HH_n orthogonal to Om,

  c K^{-1} e^{-pi (K+2)} <= <v, e^{-tH} v> <= e^{-t E_n},   Ks <= t <= Ks + 2.

 So E_n <= (pi/s) (1 + 2/K) + (C + log K)/(K s), which is <= (2 + eta) pi/(2s) if K is large. []
 (The proof shows (B.10) also for the neutral flip-even gap of the lattice theories, for every N, in the infinite base.)

*Comparison with a conjecture.* T. Misumi (arXiv:2612.00849, Section III C; 1 December 2026) conjectures for the continuum theory on R^2 x T^2 with the twist, L the side of the torus, "a positive gap at L Lam_YM << 1, with L m_gap -> pi and L m_n -> 2 pi as g(L) -> 0"; m_gap is the gap of the full spectrum, m_n the one of the centre-neutral sector. His theorems are for a fixed number of lattice sites in the thin directions, where he proves the corresponding limits omega_n and 2 omega_n and goes further (the glueball as a bound state). Here L = 2s, and g(L) -> 0 means B -> infinity: by perturbation theory the coupling at the thin scale is B + O(log log B) (ARGUED; it is not used).
So Corollaries 7.1, 7.6, 8.3 and 8.4 prove both limits for the lattice theories of the release, uniformly in the cutoff, and for their continuum limits. The restrictions are those of this section: Theorem R and Z.minLength = 0 are taken from the release, the continuum limit concerns the blocked fields (it exists for the whole sequence of cutoffs by Corollary 9.1, given (CONV)), and nothing is said about the bound state.

*Remarks.*
1. *What this is.* It is node T4 of your Route T for small s, for the blocked fields in place of the renormalised local fields, given the theorem of the release, here in the sense of subsequences and in B.12 for the whole sequence of cutoffs: a continuum theory with gauge group SU(2), with two infinite directions, a fixed thin torus with a twist in the others, and a positive mass gap. The observables are all gauge-invariant functions of the blocked fields U_M, on all scales. It says nothing about large s. (The form of T4 in your file gap-skeleton-max.md, node N4, speaks of the connected functions of O(f), f a test function and O the local field tr F^2. For them the decay at the rate m_1, relative to the value at a fixed distance, follows from Corollary 8.1 as in Proposition 5 (ii). Their limits, along subsequences, are the subject of B.13 and B.14.)
2. *Order of the limits.* In Theorem 1 the error in the base size depends only on Phi_+. So for the flip-even states <.>_+ the convergence of the twisted tori to the infinite base is uniform in N, and om is also the limit of the continuum limits of <.>_+ on finite tori, along a further subsequence. (For the untwisted base alone there is one more error, tanh(beta n^2)^{M_3 M_4 - |Q|} in the notation of Step 5 of Section 2.2, which goes to 0 for every N, but not uniformly by this argument.)
3. *Not proved:* invariance under rotations of the (3,4)-plane by angles other than multiples of pi/2; uniqueness of the limits of the renormalised local fields (B.13, B.14).
4. *Free energies and traces for all boxes, uniformly in N (PROVED).* For every N and every untwisted box Lam with sides in s Z, |log Z(Lam) - (c_X + b_X) v| <= C L v/s^4. Consequently log M_i(s) <= C L v_3/s^3 for every cross-section with sides in s Z and volume v_3: at most exp(sE + C L v_3/s^3) eigenvalues of the lattice Hamiltonian (minus the logarithm of the transfer operator, in physical units) lie below the energy E above the ground state, uniformly in N.
 *Proof.* Let E^(k) = log Z(Lam) - (c_X + b_X) v for the sides k_1 s, ..., k_4 s. The bound from above is in Step 4 (a). There one also finds |E^(k)| <= C L if all k_i are 1 or 2. log Z is convex in each side, so for k_1 >= 2: E^(k_1, ...) >= (k_1 - 1) E^(2, ...) - (k_1 - 2) E^(1, ...) >= -C L k_1. Then the same for k_2, k_3, k_4. The second statement is the difference of log Z(k_i = 1) and lim_k k^{-1} log Z(k_i = k). []
5. *Uniqueness* of the limit is proved in B.12, from one more part of the release, the convergence of the blocked fields on the one periodic cube X. (Until round 13 this remark called it open.)
6. *Without the clause on the kernels.* If one does not want to use the third and fourth sentence of (R1), choose the subsequence such that om_{N_j}(th(F)* . tau_t G) converges for all t >= 0 in DD and all F, G in countable sets which are dense in the L^2 spaces of finitely many links (by the density bounds in (a) om_N(|F|^2) <= C |F|^2 in L^2, with C independent of N), and build the Hilbert space from the symbols e^{-tH}[F], t > 0, F in an AA_+^M. Then (b), (c) and (d) hold with "the vectors e^{-tH}[F], t > 0, span a dense subspace" in place of "the [F] span a dense subspace", and the same is true for Corollaries 8.3 and 8.4, whose proofs use only the numbers om(th(F)* . tau_t F). (ARGUED; pointed out by referee O.)

### B.12 The limit is unique: from one cube to all boxes

Section B.11 finds limits along subsequences. This section proves: if the blocked fields converge on the one periodic cube X for the whole sequence N -> infinity, they converge on the boxes of Theorem 9 and in the infinite base. (This is not an abstract implication. The proof also uses the third and fourth sentence of (R1), the convergence of the couplings beta_m, the reverse rules of B.9 with Lemma B.8, and the trace bounds of Section 5.3.) "Unique" means that no subsequence is needed, for one fixed calendar, B and s. That different calendars or different blocking kernels lead to the same theory is not shown. The convergence on X is taken from the release:

**(CONV) (CITED for the calendars of the release, READ OFF for those used here).** Fix the calendar, s and m. For N -> infinity the coupling beta_m of the theory N converges, and the law of U_m on X, which has the density D_m/Z, converges in total variation.

*(Where it is in the release:* the structure `Winter` in `FullVolume/Glide/Vac.lean`. Its field `convergence` says: for a fixed period and a fixed level, beta_m and the functions E_i, K_i converge, in norms that contain the sums over i in (R2). Its field `paths` says: the coefficients of the rows and of the cubic, quartic and loop terms converge in the weighted sums of (R2); the paths w and the index sets do not depend on N. As T_m is finite, exp(-F_m) g_m converges uniformly. By (B.1) its integral is bounded from below by a positive number that does not depend on N. This gives (CONV). `Winter` is the field `curves` in the theorems `july` and `actualSupplies`; the second one allows any further requests on the calendar that are met by larger delays, so (K1) and (K2). For the periods of Lemma B.0 I read off from the proof (`freakFare`, `offers`) that it works for every calendar that satisfies (P1) to (P6). This is a remark on the source, of the same kind as Z.minLength = 0; the list Z that belongs to `freakFare` has minLength 0 for the same reason, which referees R and W followed through the source.
 Theorem R and (CONV) are needed for the same histories. The final statement of the release, the theorem `july` in `FullVolume/Finale/Program.lean`, gives them together: its structure `Jewel` has, for one run, the field `actual`, whose part `wilson` is the property `Selected` from which Theorem R is read, and the field `curves`, which is `Winter`. But this is a run with periods of its own choice. For the calendars of Lemma B.0 the run has to be put together from the general lemmas in the same way; Remark 1 at the end of Section B.14 says how. This is part of what is READ OFF.)

*Conventions.* B and s are fixed as in Theorem 8, and only N varies. "const" is a number that does not depend on N; it may depend on B, on s and on the boxes in question. All boxes have sides in s Z; v is the volume. P_N and Z_N(Lam) are Wilson's law and partition function on Lam for the spacing 1/d_N and the coupling beta^(N). As in B.9 the cells are z + [-1/2,1/2)^4; the hyperplanes y_i = j, j in Z, contain sites of all lattices.

**Theorem 9 (PROVED from Theorem R, Z.minLength = 0 and (CONV)).** Let B be large enough and s as in Theorem 8. Let Lam be a box without twist, or the box (2s, 2s, k_3 s, k_4 s), k_3, k_4 >= 2, with the twist (1,0) or (1,1).
(a) Z_N(Lam) Z_N(X)^{-v/s^4} converges for N -> infinity. The limit is positive if there is no twist, and for the twist (1,0).
(b) If the limit in (a) is positive, then for every m the law of U_m on Lam converges in total variation.

**Corollary 9.1 (uniqueness; PROVED from the same inputs).** For every M and every F in AA^M the limit om(F) = lim om_N(F) exists for the whole sequence N -> infinity. So Corollaries 8.2, 8.3 and 8.4 hold for this one state om, and no subsequence is needed.

**Corollary 9.2 (the isotropic theory on the same trajectory; PROVED from the same inputs and, for the number 1/100, the doubling step of the brief).** Let Phi(D; beta) be the quantity of the brief, on the untwisted torus. For every integer k >= 1 the limit Phi_inf(k) = lim_N Phi(k s d_N; beta^(N)) exists. If Phi_inf(k) < 1/100 for one k, then for all large N the lattice theories have a gap in infinite volume, bounded from below in units of level zero by a number that does not depend on N, and om_N, now for four infinite directions, converges for the whole sequence to a theory with a gap. (The gap of this theory is also bounded from above, by s^{-1/11}: Theorem 12 in B.15. The number 1/100 comes from the doubling step of the brief, Phi(2D) <= 70 Phi(D)^2, which is checked in Lean in your record and is used here as an input; with Theorem 1 alone one needs 1/1000.)

What Corollary 9.2 says about your crux: the hypothesis is the one of the brief, up to a margin. If Phi(k s d_N; beta^(N)) <= 1/100 - eps for infinitely many N, then the gap holds for all large N and not only along this sequence, and the limit is unique. It gives no way to make Phi small. An earlier version called this a weakening of the crux; referee R objected, rightly.

**Corollary 9.3 (one cutoff is enough, but not effectively; PROVED from the same inputs).** Fix the calendar, B and s. There are a number N_0 and numbers k*(N), N >= N_0, with k*(N) -> infinity for N -> infinity, such that the following holds. If Phi(k s d_N; beta^(N)) <= 1/200 for ONE N >= N_0 and ONE integer k with 1 <= k <= k*(N), then Phi_inf(k) < 1/100, and the conclusions of Corollary 9.2 hold: a gap for ALL large cutoffs, and a unique limit with a gap.

*Proof.* Let K >= 1. By Corollary 9.2 the finitely many sequences N -> Phi(k s d_N; beta^(N)), k <= K, converge. So there is a number N(K) with |Phi(k s d_N; beta^(N)) - Phi_inf(k)| <= 1/400 for all k <= K and all N >= N(K); take the N(K) increasing in K, with N(K) >= K. Put N_0 = N(1), and let k*(N) be the largest K with N(K) <= N. If 1 <= k <= k*(N), then N >= N(k*(N)), so Phi_inf(k) <= 1/200 + 1/400 < 1/100. []

How to read Corollary 9.3. The hypothesis of the brief is a bound for infinitely many cutoffs at one physical size. It implies the one of Corollary 9.3: if Phi(k s d_N; beta^(N)) <= 1/100 for infinitely many N, then by your doubling step Phi <= 0.007 at 2k and <= 0.0035 at 4k for these N, and 4k <= k*(N) for the large ones. In Corollary 9.3 one cutoff is enough, and the box may even be large in physical units, up to k*(N) s. But N_0 and k*(N) come from a convergence without a rate. For a given N nobody can say whether N >= N_0, or which k are allowed, so the corollary cannot be applied to a computation or to an estimate at one coupling. It shows what a rate would be worth, not more. (F36) in Section 8 says what is missing for a rate, and why even a good one would not reach the crux.

#### One space for all cutoffs

For a box Lam let lam be the product of the Haar measures du of the links of level zero and of the uniform measures dzeta: a product measure on the space of the pairs (u,zeta). By B.9 (c), (d), if U_N has the law P_N and the seeds xi are independent, the pair (u,zeta) made from (U_N,xi) has with respect to lam the density

  rho_N = Z_N(Lam)^{-1} e^{G_N},   G_N = S - f_Lam = sum_{x in Lam} (phi_x - f_x),     (B.11)

a sum of local terms that are the same functions on all boxes; rho_N > 0 almost everywhere. So the theories with different N live on ONE space. The large cells, the colours and the assignment of the seeds to sites do not depend on N. The variables of the steps m >= N are not used by the theory N; they are independent and uniform.

**Lemma B.9.** The Borel functions in the rules (B.9 (d)) can be chosen for all N in such a way that on the cube X
(i) rho_N converges in L^1(lam) for N -> infinity;
(ii) for every m there are local functions RR_m of (u,zeta), independent of N, such that P_N(U_m != RR_m(u,zeta)) -> 0.

*Proof. Limits of the rules.* Consider a rule of the step m: a family of coordinates of a cell in 1. or 2., or a bond tag in 3. It reads data Y and gives a value W. For N > m let mu_N(Y; dW) be the law that it uses; this is the conditional law of W given Y under P_N on X. The history up to a fixed level M arises from U_M by the kernels K_m, m < M, and these depend on N only through the densities n_m, which converge with beta_{m+1}. So by (CONV) the law of the history up to level M converges in total variation, and with it the law of (Y,W). Let mu_inf(Y; dW) be the conditional law in the limit. (By (B.2) the density of U_M on X lies between two positive numbers that do not depend on N. So the limit law has a positive density with respect to the reference measure of B.9 (c), and mu_inf(Y; .) is determined for almost all Y in the sense of this measure. On other boxes, and under lam, the data Y have a density with respect to it too; so exceptional sets do not matter there either.) Then

  E_N d_TV( mu_N(Y; .), mu_inf(Y; .) ) -> 0,     (B.12)

 E_N the mean under P_N: the left side is the distance of the law of (Y,W) under P_N and of the law under which Y has the law of the theory N and W is drawn from mu_inf(Y; .); both are close to the limit of the law of (Y,W).
 *Choice of the functions.* One uniform variable z is as good as three, (z_1,z_2,z_3). Let G_inf(Y,z) depend only on z_1 and have the law mu_inf(Y; .) for uniform z. Put G_N(Y,z) = W := G_inf(Y,z) if z_2 <= min(1, dmu_N/dmu_inf)(W), where dmu_N/dmu_inf is the density of the absolutely continuous part; otherwise let G_N(Y,z) be a value drawn with the help of z_3 from the normalised positive part of mu_N - mu_inf. Then G_N(Y,z) has the law mu_N(Y; .) for uniform z, and it differs from G_inf(Y,z) at most on a set of z of measure d_TV(mu_N(Y; .), mu_inf(Y; .)). As mu_N and mu_inf are covariant under the signs of B.9 (d), all this can be done on the fundamental domain of the Y and extended. The variables h in 4. are used in the same way for all N.
 In B.9 (d) the variable z of a rule is drawn, given the history, from the conditional law kap_N(Y,W; dz) of z given G_N(Y,z) = W, for all rules independently. So under P_N the pair (Y,z) of a rule has a uniform z that is independent of Y.
 *(ii)* Let RR_m be the field of level m which the rules produce from (u,zeta) with the functions G_inf. If G_N(Y,z) = G_inf(Y,z) for all rules of the steps < m, then U_m = RR_m. There are finitely many of these rules on X, and for each of them the probability of the contrary is at most the left side of (B.12).
 *(i)* For M < N let P_N^[M] be the law of (u,zeta) if the history up to level M and the variables z of the steps m < M have the same law as under P_N, and the variables of the steps m >= M are independent of them and uniform. In other words, the history is drawn from its true law up to level M, and by the rules afterwards. Given the history, the variables z have the same conditional law under P_N and P_N^[M]. So by the estimate in B.9 (b), d_TV(P_N, P_N^[M]) <= e_M := sum_{m >= M} 2 |T_m| eps_m on X; e_M does not depend on N and tends to 0 for M -> infinity.
 For fixed M the law P_N^[M] consists of the law of the history up to level M, which converges in total variation, of the kernels kap_N(Y,W; dz) for finitely many rules, and of uniform variables. And E_N d_TV(kap_N(Y,W; .), kap_inf(Y,W; .)) -> 0. For this mean is the distance of the laws of (Y,W,z) in which (Y,W) has the law of the theory N and z is drawn from kap_N and from kap_inf. The first one is the law of (Y, G_N(Y,z), z), z uniform. The law of (Y, G_inf(Y,z), z) is at the distance <= E_N d_TV(mu_N(Y; .), mu_inf(Y; .)) from each of the two. So P_N^[M] converges in total variation for N -> infinity, and limsup d_TV(P_N, P_N') <= 2 e_M for N, N' -> infinity and every M. []

#### The soft transfer

In this part N is fixed. Let i be a direction and Lam_0 a box with the side s in direction i; its cross-section may carry a twist. The states x (links and seeds of a slice y_i = j), T, the kernels K_n of T^n, M_i(s) and sig are as in Step 1 of Section 5.3. Lam_k is the box with the side ks in direction i, k >= 2, the same cross-section and the closing sig; sig is 1 or a product of flips. P_s and P_ks are the laws of the links and seeds in the two boxes, which we call loops, and M = M_i(s), M^sig = M_i^sig(ks). Put g(x) = K_s(x,x)^{1/2}. Then int g^2 dx = M, g(sig x) = g(x), and K_n(x,y) <= g(x) g(y) for n >= s, by the Cauchy-Schwarz inequality.

A *rule* of range w consists of functions o_j, j in Z, of a loop; o_j depends only on the loop at the times at distance <= w from j. Let ta be the translation by s/2 in direction i and th the reflection at y_i = 0. We assume

  o_{j+s/2}(ta om) = o_j(om),   o_{-j}(th om) = o_j(om),   o_j(sig om) = o_j(om),     (B.13)

and w <= s/8. O_s and O_ks are the sums of the o_j over one period of the loop.

**Lemma B.10 (soft transfer).** Let R >= 1, 0 < la < 1, and suppose that

  P_s(|O_s| > de) <= eps   and   P_s( K_{s/4}(x_0, x_{s/4}) > R g(x_0) g(x_{s/4}) ) <= eta,

x_j the state at the time j. Then

  P_ks(|O_ks| > 9 k de) <= (6k/M^sig) [ M eps^{1/2} + 2 la M^2 + 4 M eta^{1/2} + 4 R^2 la^{-2} M^{5/2} eps^{1/2} ].     (B.14)

(So if M and 1/M^sig stay bounded, eta can be made small by the choice of R, and eps and de tend to 0, then O_ks tends to 0 in probability. The groups play no role.)

*Proof.* Put t = s/2 and h = s/4. *Cuts.* Cut a loop of length ks at the times 0, t, 2t, ... into 2k arcs A_m of length t, with the end states x_m and x_{m+1}, x_{2k} = sig x_0. The o_j at distance <= w from a cut depend only on the two halves, of length h, of the arcs that leave this cut. Let J(p,q) be their sum, p and q the two halves, read away from the cut. By (B.13), J(p,q) = J(q,p), and J is the same function at all cuts, also at the last one, where sig enters. The sum in(A) of the other o_j of an arc A is the same function for all arcs, and does not change if A is reversed. For two arcs A, A' with the same ends let S(A,A') be the sum O_s of the loop of length s formed by them. So S(A,A') = in(A) + in(A') + J(p,p') + J(q,q'), with the halves p, p' at one end and q, q' at the other. For four halves that leave the same state put

  mix(p_1,p_2;p_3,p_4) = J(p_1,p_3) - J(p_1,p_4) - J(p_2,p_3) + J(p_2,p_4).

*An identity.* Given the x_m, draw for every m two more arcs B_m, C_m with the ends of A_m, such that A_m, B_m, C_m are independent and have the same conditional law. Let H_m = (1/2) [S(A_m,B_m) + S(A_m,C_m) - S(B_m,C_m)]. The terms in(B_m), in(C_m) cancel. At a cut let p, p', p'' be the halves of A, B, C on one side and q, q', q'' those on the other side. Then O_ks - sum_m H_m is the sum over the 2k cuts of

  J(p,q) - (1/2) [J(p,p') + J(p,p'') - J(p',p'')] - (1/2) [J(q,q') + J(q,q'') - J(q',q'')]
   = (1/2) [ mix(p,q'';q,p') + mix(p,q';q,p'') + mix(p',q';p'',q'') ],     (B.15)

 by the symmetry of J. So if the 6k sums S(A_m,B_m), S(A_m,C_m), S(B_m,C_m) are at most de and the 6k numbers mix are at most 2 de in absolute value, then |O_ks| <= 2k (3/2) de + 2k . 3 de = 9 k de.
 *The sums S.* The proof of Lemma 7.2 gives for every function 0 <= a(x,y) <= 1

  E_ks[a(x_m,x_{m+1})] <= (M/M^sig) (E_s[a(x_0,x_t)])^{1/2}.     (B.16)

 Take for a(x,y) the conditional probability that |S(A,A')| > de for two independent arcs with the ends x, y. On the cube its mean is P_s(|O_s| > de) <= eps. So each of the sums S exceeds de with probability at most (M/M^sig) eps^{1/2}.
 *The numbers mix.* Let x be the state at a cut, and y, z the states at the two neighbouring cuts. As k >= 2, the density of (z,x,y) is at most K_t(z,x) K_t(x,y) g(y) g(z)/M^sig.
 - The event K_t(x,y) < la g(x) g(y) has a probability of at most (la/M^sig) int int int K_t(z,x) g(z) g(x) g(y)^2 <= la M^2/M^sig, since T <= 1. The same holds for z.
 - In each of the three numbers mix in (B.15) two of the four halves lead towards y and two towards z. Let c_1, ..., c_4 be the states at their ends, at the distance h from x. The event K_h(x,c_j) > R g(x) g(c_j) has a probability of at most (M/M^sig) eta^{1/2}, by (B.16) with its conditional probability given the two ends of the arc.
 - Off these events the density of (x,c_1,...,c_4) is at most

  (M^sig la^2)^{-1} g(x)^{-2} prod_j K_h^R(x,c_j) . K_t(c_a,c_b) K_t(c_a',c_b'),   K_h^R(x,c) = K_h(x,c) 1{K_h(x,c) <= R g(x) g(c)},

  where a, b are the indices of the halves that lead towards y and a', b' the others. Indeed two arcs from x to y with the midpoints c_a, c_b have, given x and y, the density prod K_h(x,c_j) K_h(c_j,y)/K_t(x,y)^2; one has g(y)/K_t(x,y) <= 1/(la g(x)); and int K_h(c_a,y) K_h(y,c_b) dy = K_t(c_a,c_b). In the same way for z.
 - Given x and the c_j the halves are independent, and the half from x to c_j has the law of a path of length h with these ends.
 *Four bridges.* Let W(x,c) = g(x)^{-2} prod_{j=1..4} K_h^R(x,c_j), c = (c_1,...,c_4), and let nu be the measure on the (x,c,x') with the density W(x,c) W(x',c), together with independent paths, given these states, from x to the c_j and from the c_j to x'. They form four arcs A_1, ..., A_4 from x to x'. As K_h^R(x,c) <= R g(x) g(c) and int g^2 = M, int K_h^R(x,c) K_h^R(x',c) dc <= R^2 M g(x) g(x'). So for i in {1,2}, j in {3,4} the image of nu under the map to the loop (A_i,A_j) is at most R^4 M^3 P_s. In S(A_1,A_3) - S(A_1,A_4) - S(A_2,A_3) + S(A_2,A_4) the terms in(A_j) cancel. What remains is mix_x + mix_{x'}, where mix_x = mix(p_1,p_2;p_3,p_4) for the four halves at x, and mix_{x'} is the same function of the halves at x'. Hence nu(|mix_x + mix_{x'}| > 4 de) <= 4 R^4 M^3 eps.
 Given c, the parts of the picture at x and at x' are independent under nu and have the same law. Let Psi_+(c) (Psi_-(c)) be the integral over x of W(x,c) times the conditional probability, given x and c, of mix_x > 2 de (mix_x < -2 de). Then

  int Psi_+(c)^2 dc = nu(mix_x > 2 de and mix_{x'} > 2 de) <= 4 R^4 M^3 eps,

 and the same for Psi_-.
 *End.* By the last two paragraphs and the Cauchy-Schwarz inequality, where int K_t(c_a,c_b)^2 K_t(c_a',c_b')^2 dc = M^2,

  P(|mix| > 2 de) <= 2 la M^2/M^sig + 4 (M/M^sig) eta^{1/2} + (M^sig la^2)^{-1} . 2 . 2 R^2 M^{3/2} eps^{1/2} . M

 for each of the 6k numbers mix. Add the 6k sums S. []

#### Proof of Theorem 9

Call a box *good* if rho_N converges in L^1(lam) on it. X is good by Lemma B.9.

**Claim.** Let Lam_0 be a good box with the side s in direction i and with sup_N M_i(s) < infinity, and let Lam_k arise from it as above. If M_i^sig(ks) is bounded from below by a positive number for all large N, then Lam_k is good, and

  log( Z_N'(Lam_k)/Z_N(Lam_k) ) - k log( Z_N'(Lam_0)/Z_N(Lam_0) ) -> 0   for N, N' -> infinity.     (B.17)

*Step 1 (the kernel at the distance s/4).* For every eta > 0 there are R and N_1 such that the second hypothesis of Lemma B.10 holds for all N >= N_1. Proof: let x, c be the links of U_N in the slices y_i = 0 and y_i = s/4 of Lam_0. They are functions of (u,zeta) in the slabs |y_i| <= L^{16} and |y_i - s/4| <= L^{16} (B.9 (d)), which are disjoint. Let P_12 be the law of (u,zeta) in both slabs and P_1, P_2 its marginals. By assumption P_12 converges in total variation, to a law P_12^inf that has a density with respect to lam. lam is a product measure, so P_12^inf has a density with respect to P_1^inf x P_2^inf, too. Hence there are R_1 and N_1 such that for N >= N_1 and all events E

  P_12(E) <= R_1 (P_1 x P_2)(E) + eta.     (B.18)

 (Choose R_1 such that this density exceeds R_1 with P_12^inf-probability <= eta/2, and then N_1.) (B.18) is inherited by the law of (x,c) and its marginals. With respect to the product of its marginals the law of (x,c) has the density q = M K_{s/4}(x,c) K_{3s/4}(x,c)/(g(x)^2 g(c)^2). For E = {q > 2 R_1} (B.18) gives P(E) <= P(E)/2 + eta, so P(q > 2 R_1) <= 2 eta. Further, P(K_{3s/4}(x,c) < eta g(x) g(c)) <= (eta/M) int int K_{s/4} g g <= eta. Off these two events K_{s/4}(x,c) <= (2 R_1/eta) g(x) g(c), as M >= 1. The seeds of the slices are independent of everything, and the kernels do not depend on them. So the hypothesis holds with R = 2 R_1/eta and with 3 eta in place of eta.

*Step 2 (two cutoffs).* Let D = G_N' - G_N. By (B.11) this is on every box a sum of local terms, and on Lam_0 rho_N'/rho_N = e^{D} Z_N(Lam_0)/Z_N'(Lam_0). Let t_* = d_TV(rho_N, rho_N') on Lam_0 and de = t_*^{1/2} (any small number if t_* = 0); t_* -> 0, so de < 1 for large N, N'. By the first remark in B.9 (f), under P_N |D - log(Z_N'(Lam_0)/Z_N(Lam_0))| <= de except with probability 4 de.
 Regard D as a function of (U_N, xi). P_N is invariant under ta and th, on Lam_0 and on Lam_k. (The twists of the cross-section are not affected by ta and th, and sig commutes with them.) Let D~ be the mean of D, D o ta, D o th, D o ta th. If D = sum_x d_x, then D~ = sum_x d~_x, where d~_x is the mean of d_{gx}(g .) over g in {1, ta, th, ta th}; as the family d commutes with the translation by s, d~_{gx}(g om) = d~_x(om) for all g in the group generated by ta and th. Let o_j be the sum of the d~_x over the x with x_i = j, minus s^{-1} log(Z_N'(Lam_0)/Z_N(Lam_0)). This is a rule in the sense of (B.13), by (S1) also for sig; its range is at most 2 L^{16} + 2 <= s/8. On Lam_0 its sum satisfies the first hypothesis of Lemma B.10 with eps = 16 de. On Lam_k its sum is D~ - kk with kk = k log(Z_N'(Lam_0)/Z_N(Lam_0)). By Lemma B.10 and Step 1 (choose first eta, then R, then la, and then N, N' large), under P_N on Lam_k

  D~ - kk -> 0 in probability for N, N' -> infinity.     (B.19)

*Step 3 (removing the mean).* On Lam_k let Y_g = exp(D o g - kk), g in {1, ta, th, ta th}. By the invariance and by (B.11), E_N Y_g = E_N Y_1 = e^{-kk} Z_N'(Lam_k)/Z_N(Lam_k) =: A. The geometric mean Y* = exp(D~ - kk) of the four Y_g is at most their arithmetic mean, and Y* -> 1 in probability. So A >= E_N min(Y*,1) -> 1, that is, liminf A >= 1. If N and N' are exchanged, D and kk change their signs, and A becomes 1/A. (Step 2 holds for N' in place of N, because P_N' is Wilson's law in its own variables (U_N', xi) and so is invariant under ta and th acting on these. This symmetry of both laws is needed: a lazy random walk on Z/10 and its tilt by e^{c.step} have the same law on the loops of length 8, but (B.17) fails for them at k = 2. Found by referee R.) So A -> 1. This is (B.17).
 For four numbers a, b, c, d >= 0, (a + b + c + d)/4 = (a^{1/2} - b^{1/2})^2/4 + (2 (ab)^{1/2} + c + d)/4 >= (a^{1/2} - b^{1/2})^2/4 + (abcd)^{1/4}. So the mean of (Y_g^{1/2} - Y_g'^{1/2})^2 is at most 4 (A - E_N min(Y*,1)) -> 0 for all g, g'. As the product of the Y_g tends to 1 in probability, Y_1 -> 1 in probability. As Y_1 >= 0 and E_N Y_1 -> 1, it follows that E_N |Y_1 - 1| -> 0. On Lam_k rho_N'/rho_N = Y_1/A. So int |rho_N' - rho_N| dlam -> 0, and Lam_k is good. []

*Step 4 (the boxes).* *No twist.* Extend X in one direction after the other, with sig = 1. M_i^sig(ks) >= 1, and M_i(s) <= const by Remark 4 of B.11. So by the Claim all these boxes are good, and log Z_N(Lam) - (v/s^4) log Z_N(X) is a Cauchy sequence.
 *Bounds for the twist (1,0).* |log Z_N^{10}(2s,2s,k_3 s,k_4 s) - (c_X + b_X) v| <= const for all k_3, k_4 >= 1 (c_X and b_X may depend on N, the latter through h_0). From above this is Remark 4, since Z^{10} <= Z^{00}. From below it is Step 3 with Step 2 (b) of Section 5.3 if k_3, k_4 <= 2; and in general it follows because log Z^{10} is convex in k_3 and in k_4, as in Remark 4.
 *Twist (1,0).* Take Lam_0 = (s,2s,k_3 s,k_4 s) without twist, i = 1, k = 2 and sig = the flip of the 2-links. Here M_1^sig(2s) >= Z_N^{10}(Lam)/Z_N^{00}(Lam) >= const > 0. So Lam is good, and with (B.17) and the untwisted case (a) follows, with a positive limit. This holds for all k_3, k_4 >= 1.
 *Twist (1,1).* Take Lam_0 = (2s,2s,k_3 s,s) with the twist (1,0), i = 4, k = k_4 and sig = the flip of the 3-links. M_4(s) <= Z_N(Lam_0)^2/Z_N^{10}(2s,2s,k_3 s,2s) <= const. Let q_N = Z_N^{11}(Lam)/Z_N^{10}(Lam) = M_4^sig(k_4 s)/M_4(k_4 s), a number in (0,1], and q* = limsup q_N. If q* = 0, the limit in (a) is 0. Let q* > 0. For the N with q_N >= q*/2, M_4^sig(k_4 s) >= q*/2, and (B.19) and the first half of Step 3, which use only P_N, give: Z_N'^{11}(Lam)/Z_N^{11}(Lam) >= (1 - o(1)) e^{kk} if N -> infinity in this set and N' -> infinity. By (B.17) for sig = 1, with the same Lam_0 and so with the same kk, Z_N'^{10}(Lam)/Z_N^{10}(Lam) = (1 + o(1)) e^{kk}. So q_N' >= (1 - o(1)) q_N, hence liminf q_N' >= q*. So q_N converges to q* > 0. This proves (a), and M_4^sig(k_4 s) >= q*/2 for all large N, so that Lam is good.

*Step 5 (the fields U_m).* On a good box Lam that was reached in Step 4 let e be a link of T_m. The event U_m(e) != RR_m(u,zeta)(e) depends on the links and seeds near e, and it is the same event on all boxes, because both fields are covariant under the central gauge transformations of B.9 (d). By Lemma B.9 its probability tends to 0 on X, hence also on Lam: use (5.2) once for each extended direction. So the laws of U_m and of RR_m(u,zeta) on Lam have the same limit, and the second one converges in total variation, because rho_N does. This is (b). []

*Proof of Corollary 9.1.* Let F be in AA^M, Lam_j = (2s,2s,2^j s,2^j s), and let a_N(j) be the mean of F(U_M) in the state <.>_+ on Lam_j. This is (Z^{10} E^{10}[F] + Z^{11} E^{11}[F])/(Z^{10} + Z^{11}), so by Theorem 9 a_N(j) converges for N -> infinity. (If Z^{11}/Z^{10} -> 0 the second term drops out.) By Theorem 7, Phi_+ < 1/50 for the base sides 8s and all N. The conditional mean of F(U_M) given U_N is K_{M,N}F, which lives in a slab whose width does not depend on N. So, if j is so large that 2^j s is at least 8s and larger than this width, the proof of Lemma 1.4 (iii) gives |a_N(j) - om_N(F)| <= const th_1^{2^j} with th_1 < 1 and const independent of N. Hence om_N(F) is a Cauchy sequence. In the proof of Corollary 8.2 one may now take N_j = j; the couplings beta_m converge by (CONV). []

*Proof of Corollary 9.2.* By Theorem 9 (a), log Z_N((ks)^4) - k^4 log Z_N(X) converges to a number ze(k), and in Phi = 16 log Z_N((ks)^4) - log Z_N((2ks)^4) the terms with log Z_N(X) cancel. So Phi_inf(k) = 16 ze(k) - ze(2k). Let Phi_inf(k) < 1/100. For N >= N_0 Phi(k s d_N; beta^(N)) <= c < 1/100, and by the doubling step of the brief Phi is below 1/1000 at 2^j k for a j that does not depend on N. Now use Theorem 1 with D = 4 and a = (2^j k s d_N, ...): the gap is at least (2^j k s)^{-1} log(1/0.26) for all N >= N_0, and the convergence to the infinite volume is uniform in N. The rest is as in Corollary 9.1. []

*Remarks.*
1. *Credit.* The transfer of a sum of local terms from a short loop to a long one by four bridges and a mixed difference is due to the draft (its Theorems 313 and 316 and Lemma 1113), and until round 12 this file used it for Theorem 7. There it needs traces at a length well below s, that is a second, smaller cube at the same bare coupling, and an analytic continuation in the length. Lemma B.10 needs only the cube X: the end states of the bridges are taken at the distance s/4 instead of s/2, and the kernel is truncated at R g g. That the truncation costs little is (B.18). It is available because two cutoffs are compared under the true law of one of them, on one space with a product measure, where the densities converge in L^1. The draft has no uniqueness statement; it works with ultralimits.
2. *What was thought to be needed.* Until round 13 Remark 5 of B.11 said that one would need a bound, uniform in N, for the trace at a length t_0 < s, and (F33) in Section 8 lists six attempts at this. (B.18) replaces such a bound.
3. *Qualitative.* The proof gives no rate. With rates in (CONV) and in (B.18) it would give one. The release has none, see (F36) in Section 8.
4. *U(1).* Lemma B.10 holds for every group. Theorem 9 is about convergence, not about a gap, and its statement does not refer to the group; but the proof given here is for SU(2), because it uses the trace bounds of Section 5.3 and with them the lower bound for Z^{10}. The gap in Corollary 9.1 comes from Theorem 7, which fails for U(1) at Step 2 (b).
5. *Checks.* The estimates in the proof of Lemma B.10 (the four bridges, the densities, the junctions, and the final bound for k = 2; the terms with la and eta not one by one) on random finite chains with a flip, with rules that are a coboundary plus rare terms (script `work/scripts/check_soft_transfer.c`): 58 800 inequalities, no violation. The identity (B.15) with the closing sig on 400 random loops, to 3e-15 (script `work/scripts/check_junction_identity.py`). Referee R tested (B.14) for k = 2, 3, 4 in 15 000 cases, (B.16) in 300 000 (it is attained) and the four bridges in 4.9 million, without a violation. The final bound (B.14) loses so much that no such test says anything about its constants.

### B.13 The renormalised local fields

So far the observables are functions of the blocked fields. Node N4 of your file gap-skeleton-max.md asks for the local fields O(f), O = tr F^2. The release constructs renormalised local fields on the periodic cubes and bounds their correlation functions at separated points. Here these bounds are carried over to the thin twisted torus. The result is the statement of N4, limits along subsequences and exponential decay that is uniform in the cutoff, for the fields and the trajectories of the release in place of those of your file; see Remark 1.

**(FB) (CITED for the calendars of the release, READ OFF for those used here).** For every d >= 0 there are a finite-dimensional complex vector space C_d (the gauge-invariant local polynomials of weight <= d in the curvature and its covariant derivatives) with a conjugation and an action of the permutations and reflections of the axes, numbers r_d and R_d, and for N >= r_d, v in C_d and x in T_N a function O_N^v(x) of the field U_N on X, such that:
(i) O_N^v(x) is a continuous function of the links at distance <= R_d steps of the fine lattice from x. It is gauge invariant, linear in v, and covariant under translations, under the permutations and reflections of the axes and under complex conjugation.
(ii) For all v_1, ..., v_n, every finite list of difference quotients of the lattice T_N with respect to the points and every r > 0 there are numbers C and N_1 such that for N >= N_1 these difference quotients of E_X[O_N^{v_1}(x_1) ... O_N^{v_n}(x_n)], in units of level zero, are at most C in absolute value for all points x_i of T_N whose mutual distances on X are at least r.

*(Where it is in the release:* `Family.O` in `Source/Construction.lean` with the lemmas `localO`, `continuousO`, `invariant`, `linearO`, `translation`, `rotated`, `reality`. (ii) is the statement `FixedBounds` in `FullVolume/Discrete.lean`. It is proved for every `Run` (`FullVolume/Cross.lean`) by the theorem `genuine` in `FullVolume/Literal.lean`. A run contains a history as in Theorem R, and of the reference levels r_d it asks only that d + 3 <= J_{r_d} (field `accepts`). The numbers C and N_1 do not depend on the period. (For the runs of the final theorem of the release it is also the field `deployed` of the structure `Jewel` in `FullVolume/Finale/Program.lean`; there all r_d are at least 1.) For the periods of Lemma B.0 the remark made at (CONV) applies. tr F^2 is among the v of weight 4. The normalisation of O_N^v, a linear map of C_d, depends on N and on the period. On all boxes we use the functions that belong to the period s.)

By (i) O_N^v(x) is also a function of the fields on every other box, with or without a twist: apply it to the lifted field. It does not change if the hyperplanes that carry the signs of a twist are moved, because that is a central gauge transformation. A *local field* is an O_N^v(x) or a difference quotient of it (in units of level zero) with respect to x.

**Theorem 10 (PROVED from Theorem R, Z.minLength = 0 and (FB)).** Let B be large enough, s as in Theorem 8, and m_1 = log(50/13)/(8s). For points x_1, ..., x_n of R^2 x T^2_{2s} let S_N(x_1,...,x_n) be the value of the state <.>_N of Section B.11 on the product of the O_N^{v_i}, taken at the points of the fine lattice next to the x_i.
(a) For every r > 0 the functions S_N and their difference quotients of every order are bounded on the set of the points with mutual distances >= r, uniformly in N >= N_1, N_1 = N_1(r,v_1,...,v_n, order).
(b) Every sequence N -> infinity has a subsequence along which, for all n and v_1, ..., v_n, S_N converges on the set of the n-tuples of different points, locally uniformly with all difference quotients, to a smooth function S. S is invariant under all translations of R^2 x T^2_{2s}.
(c) The subsequence can be chosen such that there are a Hilbert space HH^ that contains the space HH of Corollary 8.2, a self-adjoint operator H^ >= 0 on HH^ whose restriction to HH is H, and for every product F of local fields at different points in y_3 > 0 a vector [F] in HH^ with <[F], e^{-tH^} [G]> = S(th(F)* . ta_t G) for t >= 0. On the orthogonal complement of Om we have H^ >= m_1. So

  | S(th(F)* . ta_t G) - S(th(F)*) S(G) | <= e^{-m_1 t} |[F]| |[G]|,   t >= 0.     (B.20)

The same inequality holds for every N >= N_1(F,G) with <.>_N in place of S, for 0 <= t in (1/d_N) Z, and with a constant in place of |[F]| |[G]| that does not depend on N.
For B >= B_0(eta) one may replace m_1 by (1 - eta) pi/(2s). The same holds for direction 4.

Here S of a product of local fields means the limit of <.>_N on it, F also stands for the function on the lattice N, and ta_t is the translation by t in direction 3.

*Proof. Step 1 (one estimate for all boxes).* Let j >= 1, ell = 2/d_j and N >= j. Cut space into *cells* by the hyperplanes y_i in a_i + ell Z, i = 1, ..., 4, with a_i in (1/d_N) Z; they contain sites of T_N. On X there is an even number s/ell = s d_j/2 of cells in every direction, because 4 divides s. Let 0 < mu < 1/2. A local field is *central* if its point has a distance >= mu ell from the walls of its cell; N is taken so large that the links of a central field lie in its cell. For a central field O put

  nn(O) = ( E_X[ prod_{Q'} O^{(Q')} ] )^{(ell/s)^4},

 where Q' runs through the cells of X, and O^{(Q')} is the image of O under the reflections in the walls that carry its cell to Q', with a complex conjugation if their number is odd. The mean is >= 0 by reflection positivity. The O^{(Q')} are local fields again, by (i), with finitely many different v, and their points have mutual distances >= 2 mu ell. So by (FB) nn(O) <= kap(O) for N >= N_1(O), where kap(O) and N_1(O) depend only on v, on the order of the difference quotient, on j and on mu.
 *Claim.* There is a number C_3, which does not depend on N, such that for every box Lam = (2s, 2s, k_3 s, k_4 s) with the twist (1,0) and all central local fields O_1, ..., O_n in different cells

  | E_Lam[O_1 ... O_n] | <= prod_i C_3 nn(O_i).     (B.21)

 Let Z^{00} and Z^{10} be the partition functions of Lam without the twist and with it.
 (1) The law of the twisted box is reflection positive in the directions 3 and 4. By the chessboard estimate the left side of (B.21) is at most the product over the squares q of the mesh in the base of (E_Lam[prod_{q'} F_q^{(q')}])^{1/b}. Here F_q is the product of the O_i over q, b = k_3 k_4 (s/ell)^2 is the number of squares, and the factor is 1 if F_q = 1.
 (2) In direction 1, Z^{10} E_Lam[prod_{q'} F_q^{(q')}] is the trace of the flip of the 2-links times a product of n_1 = 2s/ell operators A_1, A_2, ..., one for every slab of the mesh. By Hoelder's inequality for traces it is at most prod_l (Tr (A_l* A_l)^{n_1/2})^{1/n_1}. These traces belong to the box Lam without the twist. There we can use the chessboard estimate in direction 2. So

  E_Lam[prod_{q'} F_q^{(q')}] <= (Z^{00}/Z^{10}) prod_Q ( E^{00}_Lam[ prod_{Q'} O_Q^{(Q')} ] )^{(ell/2s)^2},

 where Q runs through the cells over q that contain one of the O_i, O_Q is this field, and Q' runs through all cells of Lam.
 (3) If only the side ks of Lam in one direction varies, Z^{00} E^{00}_Lam[prod_{Q'} O_Q^{(Q')}] is a trace Tr P^{k s/(2 ell)} with one operator P >= 0, and this is at most (Tr P^{s/(2 ell)})^k. Use this for the four directions one after the other: the number is at most (Z(X) nn(O_Q)^{(s/ell)^4})^{4 k_3 k_4}.
 Altogether nn(O_Q) gets the exponent (1/b) (ell/2s)^2 (s/ell)^4 4 k_3 k_4 = 1. The other factors are bounded. First, log(Z(X)^{4 k_3 k_4}/Z^{00}) <= C L k_3 k_4 by Remark 4 of B.11. Second, log(Z^{00}/Z^{10}) <= C L k_3 k_4: as in that remark, log Z^{10} - (c_X + b_X) v is at least -C L for k_3, k_4 <= 2 (Steps 3 and 2 (b) of Section 5.3), at most C L k_3 k_4 because Z^{10} <= Z^{00}, and convex in k_3 and in k_4; so it is at least -C L k_3 k_4. The exponents of these two factors are at most 1/b, and there are at most n of them. This proves (B.21).

*Step 2 (proof of (a)).* Let the points have mutual distances >= r (maximum norm). Take j with 4 ell <= r and mu = 1/(4n). For large N there are a_i such that all n points are central: in every direction each point excludes a part 2 mu + O(1/(ell d_N)) of the possible values of a_i. The points lie in different cells. So (B.21) bounds the means on all large boxes Lam by a number that does not depend on Lam and N, and k_3, k_4 -> infinity gives (a). Difference quotients are included, since they are local fields.

*Step 3 (operators and words).* Fix N and M_4 in s Z and consider the cross-section (2s,2s,M_4) with the twist. Let T_t be the transfer operator of direction 3 over the length t, divided by its norm. For a function F of the links in a slab of length t let F^ be the operator that arises from T_t by inserting F.
 (i) |F^| <= sup |F|, because the kernel of F^ is bounded by sup |F| times the kernel of T_t, which is positive.
 (ii) Let the slab consist of layers of a mesh as in Step 1, and let F be a product of central local fields O_1, ..., O_n in different cells. Then |F^| <= prod_i C_3 kap(O_i) for all N >= max_i N_1(O_i) and all M_4. Indeed |F^|^{2q} <= Tr (F^* F^)^q = Tr T_{2qt} . E_Lam[...], where Lam has the side 2qt in direction 3 and [...] is the product of 2q reflected copies of F. For the q with 2qt in s Z the mean is at most (prod_i C_3 kap(O_i))^{2q} by (B.21). For q -> infinity Tr T_{2qt} tends to the multiplicity of the largest eigenvalue, a finite number.
 A *word* is a product w = w_1 ... w_k of functions that live in slabs a_i < y_3 < b_i with b_i < a_{i+1}. Each w_i is a product of local fields at different points of its slab, or a function F in some AA^M (bounded, Borel, gauge invariant) whose links satisfy a_i + c_M < y_3 < b_i - c_M. Given U_N, the functions of the second kind are independent of each other, and their conditional means K_{M,N}F are functions of U_N in the same slabs with the same bounds. <w>_N is the mean of w in the infinite base: put the conditional means in place of the F, and take the limits M_3 -> infinity, M_4 -> infinity. By (i) and (ii) |<w>_N| <= const for all large N. (For a w_i of the first kind choose a mesh so fine that its points are central, in different cells and in layers inside the slab; the transfer operators over the rest of the slab have norm 1.)

*Step 4 (proof of (b)).* Let F, F' in AA^M be functions of the same k links of T_M, and N > M. Given U_{M+1} and the tags of the step to level M, the values of U_M on these links are v_e Q_e with independent v_e, whose densities are at most e^{2 c_p beta_{M+1}} <= e^{4 c_p b_{M+1}} by (R1). The Haar measure does not change under v -> v Q_e. So for all N > M

  sup |K_{M,N}F - K_{M,N}F'| <= e^{4 c_p b_{M+1} k} int |F - F'| dHaar.     (B.21')

 For every finite set of links of T_M choose a countable set of functions in AA^M of these links that is dense among all of them in the L^1 norm of the Haar measure. By (ii), applied to difference quotients, the means <w>_N of the words with these functions have bounded difference quotients of every order with respect to the points of the local fields, locally uniformly as long as the points are different and stay in their slabs. The same holds for S_N by (a). By the theorem of Arzela and Ascoli and a diagonal argument there is a subsequence along which all these functions converge, locally uniformly with all difference quotients; by (i) and (B.21') then <w>_N converges for all words. Choose it such that also the statement (a) of Corollary 8.2 holds. <.>_N is invariant under the translations of the fine lattice (in the directions 1, 2 up to a central gauge transformation, which does not change local fields). So S is invariant under all translations.

*Step 5 (proof of (c)).* Let WW_+ be the vector space spanned by the words in y_3 > 0 and by 1. We argue as in the proof of (b) of Corollary 8.2. By (B.7), which holds for words with the same proof, <w,w'> = lim <th(w)* . w'>_N is a positive semidefinite form on WW_+.
 *Translations.* Let w be a word and 0 <= t in DD. If M' >= M, a factor F in AA^M of w may be replaced by K^_{M,M'}F: the functions K_{M,M'}F of the theories in the subsequence converge to it uniformly, so by (i) this changes the means of all words that contain w only by o(1); and w stays a word with the same slabs, because the links of K^_{M,M'}F are at distance <= c_M - c_{M'} from those of F. Do this for all factors of this kind, with one M' such that t is in (2/d_{M'}) Z, and then translate by t. The result is again a word; call it ta_t w. (K^_{M,M'}F need not be continuous if F is: the mean of a blocked link jumps where the kernel goes over from its regular case to the others. So words with continuous factors only would not be enough. Found by referee S.)
 The ta_t, 0 <= t in DD, act on the completion HH_0^ of WW_+ as self-adjoint contractions T_t >= 0 (the sequence |[ta_{2^n t} w]_0|, n = 1, 2, ..., is bounded by Step 3); and P_0, HH^ = P_0 HH_0^, H^ and Om arise as there. If F and G are products of local fields, S(th(F)* . ta_t G) is continuous in t >= 0, because the points of th(F) and ta_t G are different. So |T_t [F]_0 - [F]_0| -> 0 for t -> 0, the class of F does not change under P_0, and the formula in (c) holds for all real t >= 0.
 The functions F in AA_+ are words, and on them the form and the translations are those of Corollary 8.2. So HH_0 is the closed subspace of HH_0^ spanned by them. It is invariant under the T_t and so under P_0. Hence HH is contained in HH^, and H^ is H on it.
 Let w be in WW_+. Lift all its factors of the second kind to one level M, as above; this does not change [w]_0, and now ta_t w is the translate of w for the multiples t of 2/d_M, also with the conditional means of a finite N put in. For large N the function w, with these means, is a bounded, local, gauge-invariant function of U_N. So the proof of (c) of Corollary 8.2 applies to it (it is flip-even once M_4 is large) and gives <th(w)* . ta_t w>_N - |<w>_N|^2 <= e^{-m_1 t} (<th(w)* . w>_N - |<w>_N|^2) for all large N and all multiples t >= 0 of 2/d_M; for products of local fields multiples of 1/d_N are allowed. In the limit <v, T_t v> <= e^{-m_1 t} |v|^2 for v = [w]_0 - <[1]_0,[w]_0> [1]_0 and these t. By the spectral theorem the multiples of one step are enough to conclude that H^ >= m_1 on the orthogonal complement of Om. (B.20) follows by the Cauchy-Schwarz inequality; for finite N likewise, with (a) for the norms. For (1 - eta) pi/(2s) use the last part of Corollary 7.1 in place of Corollary 8.1. []

*Remarks.*
1. *What this is.* Theorem 10 is node N4 with two changes. The fields are the renormalised fields of the release and not the plain sums O(f) = sum_p f(x_p) a_p(U) of your file. And the couplings are those of the trajectories of the release, which depend on s (a power of two in the range of Theorem 8), and not one sequence for all s <= s_0. For test functions f_i with disjoint supports the correlation functions of the smeared renormalised fields have limits along subsequences. If the supports fall into two groups whose heights y_3 (or y_4) are separated by a gap D, then the truncated function of the two groups is at most const e^{-m_1 D}, uniformly in the cutoff. (FB) says nothing about the factor and the remainder by which a plain sum differs from the renormalised field. So for the plain sums only the decay relative to the value at a fixed distance is known (Proposition 5 (ii) with Corollary 8.1).
2. *What is not shown.* The limits S may depend on the subsequence, unlike those for the blocked fields (Corollary 9.1). They depend on the normalisation of the fields, which is made on the cube of side s. It is not shown that HH^ = HH, and not that S is invariant under rotations by other angles than multiples of pi/2. S is defined only at different points, and there is no bound on its growth in n; so this is not a full set of Osterwalder-Schrader axioms. And Theorem 10 alone does not say that the local fields are not constants, that is, that the left side of (B.20) is not always zero. (HH^ is not C Om, by Corollary 8.2 (d); but this comes from the blocked fields.) For tr F^2 this is shown in B.14. See (F35) in Section 8 for the question of uniqueness.
3. *U(1).* The proof is for SU(2) from Step 1 on, because C_3 contains the lower bound for Z^{10} from Section 5.3. For U(1) a flux through the thin plane costs an amount of the order B k_3 k_4, so that log(Z^{00}/Z^{10}) <= C L k_3 k_4 is false. (B.21) would survive with a larger C_3, e^{CB}; it is an upper bound and gives no gap. The gap in Step 5 comes from Theorem 7, which fails for U(1) at Step 2 (b).

### B.14 The two-point function of tr F^2

Theorem 10 consists of upper bounds. For the simplest local field, O = tr F^2, this section finds the connected two-point function for separations along a direction of the base that are comparable with the thin side. Uniformly in the cutoff it is that of free gluons, times a normalisation constant that depends only on B, and up to a factor 1 + o(1) for B -> infinity. So the field is not a constant, and the lightest state that it creates has the energy (1 + o(1)) 2 pi/(2s). Three facts make this possible. At level zero the cube X is small: s is a power of log B. The law of u = U_0 on the thin torus is known up to small errors (Section 5.3, with the remark on a growing base at its end). And the release has an exact formula for the conditional mean, given U_0, of a product of local fields.

*Notation.* u = U_0 is a field on T_0. A flag of u is a vertex of a plaquette with |1 - u_p| > tau_0 = H_0 B^{-1/2}. For a function f of fields and x in T_0, f(u;x) is the value of f at the field u translated by -x. Let p = sum_{mu < nu} |F_{mu nu}|^2, an element of C_4. It is real, and invariant under the permutations and reflections of the axes. For a link e = (y, y + e_mu) put |e - x| = |y - x|. As before L = log B, lap(q) = sum_mu 4 sin^2(q_mu/2), and d(q) is the symbol of the lattice curl.

**(INS) (READ OFF: general lemmas of the release, for calendars that its final theorem does not use).** Let the first stage of the calendar be J_0 >= 7. Then one can take r_4 = 0 in (FB), that is, the fields of weight <= 4 are normalised at level zero. For this normalisation let O_N(x) = O_N^p(x). There are numbers C_5 and p_0 >= 2, fixed before B, such that for all N >= 1 and all periods there are real functions P and r_1, r_2, ... of the fields on T_0 with the following properties.
(i) If u has no flag, then E_X[O_N(x) | U_0 = u] = Theta(u;x) := tau_0^{-2} P(u;x) + sum_i r_i(u;x).
(ii) P and all r_i are gauge invariant and vanish at u = 1. P is a fixed polynomial in the matrix entries of the links at distance <= C_5 from 0; it does not depend on B, N or s. r_i depends on the links that start in a support S_i, and S_i contains 0; it is three times continuously differentiable at all fields without flags in S_i. There are numbers e_i >= 0 with sum_i e_i e^{c_e nu(S_i)} <= C_5, such that for every u without flags in S_i we have |r_i(u)| <= e_i, and the derivatives of la -> r_i(e^{la A} u) at la = 0 of the orders 1, 2, 3, and the mixed derivative of (la, la') -> r_i(e^{la A + la' A'} u) at 0, are at most e_i in absolute value, for all su(2)-valued functions A, A' of the links with |A_e|, |A'_e| <= tau_0 (1 + |e|)^{p_0}.
(iii) For an antisymmetric matrix F = (F_{mu nu}) with entries in su(2) let A^F(y,mu) = (1/2) sum_nu F_{nu mu} y_nu. (This is the integral over the link of the potential with the components (1/2) sum_nu F_{nu mu} y_nu. Its lattice curl on every plaquette in the plane (mu,nu) is F_{mu nu}.) For la -> 0, P(e^{la A^F}) = la^2 sum_{mu < nu} |F_{mu nu}|^2 + O(la^3); and r_i(e^{la A^F}) = O(la^3) if all points of S_i have a distance < s/10 from 0.
(iv) Let x_1, ..., x_n, n <= 16, be points of T_0 with mutual distances >= M_0^2. If u has no flag, then

  E_X[ O_N(x_1) ... O_N(x_n) | U_0 = u ] = sum_pi prod_{A in pi} Theta_A(u),

 where pi runs through the partitions of {1, ..., n}, Theta_A(u) = Theta(u;x_i) for A = {i}, and |Theta_A(u)| <= B^{C_5} e^{-c_e nu_A} for |A| >= 2, nu_A being the least nu(S) of a set S that contains the x_i with i in A. For a subset of the points the formula holds with the same functions Theta_A.
(v) For the same points and every u, D_0(u) |E_X[ O_N(x_1) ... O_N(x_n) | U_0 = u ]| <= exp( C_5 (L + |T_0|) + v_0 |T_0| - F_0(u) ).
(The conditional means are defined for almost all u.)

*(Where it is in the release.* The first stage and the reference levels: `Orders` and `Draft` in `PhysicalNext/UNMASKED_THROUGH_LAUNCH/Dome.lean` ask only for a first stage >= 4, and the lemma `himalayasV` used for Theorem R holds for every `Draft`; `squad_columns` in `OPE/Columns/Buy.lean` gives local fields for every choice of reference levels with d + 3 <= J_{r_d}. For the first stage 7 the lemmas `trident` (`FullVolume/Trident.lean`), `rod` (`FullVolume/Rods.lean`) and `squad` (`MergeProof/Marco.lean`), used one after the other as in `ramp` (`FullVolume/Cross.lean`), give a run with r_0 = ... = r_4 = 0; (FB) holds for it by `genuine`, and it carries Theorem R and (INS). (If the history has to carry (CONV) too, one takes the run of Remark 1 at the end of this section. The lemmas `nectar` and `Geyser.at` named below are general and apply to both.) The final theorem of the release takes the first stage 4 and reference levels >= 1; so for J_0 = 7 and r_4 = 0 one has to read its general lemmas, as for the periods of Lemma B.0. (Families with any first stage >= 4, with reference levels that are not specified, are stated in `attainable`, `FormalBulk08/Borough/Pine.lean`.) Referee V followed this chain. One insertion: `Coefficient`, `density`, `Format`, `remBound` in `Source/Insertion.lean`, `PiVanish`, `Projects` in `Source/Local.lean`, `Regular`, `supBounds`, `dirBound` in `RG/Masks.lean` (differentiability is the field `smooth` of `Regular`). The exponent p_0 is `power` = `position i` >= i for the stage i = J_0. Several insertions: `Served`, `Carton`, `Towed`, `restore` in `MergeProof/Accent.lean`, the lemma `Geyser.at` in `MergeProof/Badlands.lean`, whose hypothesis `Geyser` is supplied by `nectar` in `MergeProof/Gist.lean`; the weights are `fog` in `MergeProof/Tender.lean`, a fixed negative power of B at level zero. (v) is the lemma `steer` in `MergeProof/Newell.lean` with `punctual` in `MergeProof/Traps.lean`. In the source every r_i is set to 0 if there is a flag in S_i, and P if there is one on its footprint; on fields without flags this changes nothing. The r_i of the source are complex; as p is real and O_N^p too, one can take their real parts. The source bounds derivatives in a given order of the variables; the mixed derivative in (ii) is the mean of the two orders. (iii) is stated there for the links of the smooth connections h A(h y) and the derivatives in h up to the order 4. Since the first derivatives of P and r_i at u = 1 vanish by gauge invariance, see Step 2 (a) below, this is the same as (iii).)*

*The free two-point function.* For a colour a in {i,j,k} and an integer t >= 1 put

  ff^a_{mu nu, rho sigma}(t) = (2s)^{-2} sum_{q_1,q_2} int d^2p/(2 pi)^2 e^{-i p_3 t} [d(q) d(q)*]_{mu nu, rho sigma} / lap(q),   q = (q_1, q_2, p_3, p_4),

  FF(t) = 2 sum_a sum_{mu < nu} sum_{rho < sigma} |ff^a_{mu nu, rho sigma}(t)|^2.

p_3, p_4 run through [-pi,pi], and q_1, q_2 through the 2s numbers modulo 2 pi in (pi/s)(Z + al_1) and (pi/s)(Z + al_2), with (al_1,al_2) = (0,1/2), (1/2,0), (1/2,1/2) for a = i, j, k. So ff^a is the two-point function of the lattice curl of a free massless vector field on Z^2 x (Z/2s)^2 with the boundary conditions that the twist gives to the colour a, and FF(t) is the covariance of sum_{mu<nu} |F_{mu nu}|^2 at two points for three such fields.

**Theorem 11 (PROVED from Theorem R, Z.minLength = 0, (FB) and (INS)).** Let J_0 >= 7, let s be as in Theorem 8 (so s >= L^{40}), and let O_N(x) be normalised at level zero.
(a) For every K >= 1 there is a function eps_K(B) with the limit 0 for B -> infinity, such that for all N >= 1, all x in T_0 and all integers t with s <= t <= Ks

  Cov_N( O_N(x), O_N(x + t e_3) ) = (1 + de) H_0^{-4} FF(t),   |de| <= eps_K(B).     (B.22)

 Cov_N is the covariance under <.>_N. With T = t/s and constants c, C > 0 that do not depend on K, for B >= B_0(K),

  c s^{-8} T^{-1} e^{-pi T} <= FF(t) <= C s^{-8} T^{-1} e^{-pi T}.     (B.23)

(b) Let S be a limit as in Theorem 10 (b), (c), O(x) the limit field of the O_N(x), and G(t) = S(O(x) O(x + t e_3)) - S(O(x))^2. For large B, G(t) > 0 for all t > 0, and G(t) = int e^{-tE} drho(E) with a measure rho on [m_1, infinity). For every eta in (0,1) there is B_0(eta) such that for B >= B_0(eta) the lowest point E_O of the support of rho satisfies

  (2 - eta) pi/(2s) <= E_O <= (2 + eta) pi/(2s).     (B.24)

 For every N >= 1 the same bounds hold for the lowest energy in the two-point function of O_N under <.>_N.
Both parts hold for direction 4 too.

*Proof. Step 1 (reduction to level zero).* Let x and x' = x + t e_3 be in T_0, s <= t <= Ks. Take the mesh of Step 1 in the proof of Theorem 10 with cells of side ell = s/2 and with walls y_i in a_i + ell Z, a_i in Z, such that x and x' have a distance >= s/16 from all walls. (This is possible: in every direction each of the two points excludes a part 1/4 + O(1/s) of the values of a_i.) The walls contain sites of T_0; x and x' are in different cells; X has 16 cells. For a field u on T_0 let chi_x(u) = 1 if u has no flag at distance <= s/20 from x, chi_x(u) = 0 otherwise, and

  Th_x(u) = chi_x(u) ( tau_0^{-2} P(u;x) + sum' r_i(u;x) ),

 where sum' runs over the i for which all points of S_i have a distance < s/20 from 0. |Th_x| <= C: in an axial gauge about x the links near x are 1 + O(tau_0), and P vanishes at 1 to second order (Step 2 (a)). Th_x is a local gauge-invariant function; it is used on every box (Section B.13). Let W_x be the conditional mean of O_N(x) - Th_x(U_0), given U_N. By (R1) W_x depends only on the links of U_N at distance <= s/20 + 3 ka_0 + C_5 from x, so on links in the cell of x.
 *Claim 1.* nn(W_x) = (E_X[prod_{Q'} W_x^{(Q')}])^{1/16} <= e^{-L^2}.
 *Proof.* The walls contain sites of all lattices T_m. By the symmetry in (R1), and because the values of a history in different cells are independent, given U_N, at the distances in question, E_X[prod_{Q'} W_x^{(Q')}] is the mean of prod_{Q'} (O_N(x_{Q'}) - Th_{Q'}(U_0)); x_{Q'} and Th_{Q'} are the images of x and Th_x under the reflections. The 16 points x_{Q'} have mutual distances >= s/8 >= M_0^2.
 Let u have no flag. The generating function of the products over subsets of the 16 points is multiplied by prod_{Q'} (1 - t_{Q'} Th_{Q'}(u)) if Th_{Q'}(u) is subtracted. So by (iv) the conditional mean of prod (O_N(x_{Q'}) - Th_{Q'}(U_0)), given U_0 = u, is sum_pi prod_A Theta~_A(u), with Theta~_A = Theta_A for |A| >= 2 and Theta~_{Q'} = Theta(u;x_{Q'}) - Th_{Q'}(u). By the symmetry of the law of (U_N,U_0) the last number is the value of sum_i r_i - sum' r_i at a reflected field. In it only supports S_i occur that contain a point at distance >= s/20 from 0. Since the diameter of a set S is at most (2M_0 + 1) nu(S), all |Theta~_A(u)| are at most e^{C L - c s/M_0} <= e^{-L^3}: s >= L^{40}, and M_0 <= 2 L^2. So for these u the conditional mean is at most C e^{-L^3}.
 The fields u with a flag contribute by (v) (the Th_{Q'} are bounded) at most Z^{-1} int exp(C (L + |T_0|) + v_0 |T_0| - F_0(u)) du, the integral over these u. By (B.1), F_0(u) >= ka_0^{-C} H_0^2 - |T_0| if u has a flag, and Z = int D_0 >= exp(v_0 |T_0| - C |T_0| L). So the contribution is at most exp(C s^4 L - ka_0^{-C} H_0^2) <= e^{-H_0}, since H_0 = L^{log L} is larger than every power of L. []
 The proof of (B.21) uses of a function O_i only that it depends on the links in one cell, and of the mesh only that s/ell is an even integer; here s/ell = 2. So (B.21) holds here for all N >= 1, with C_3 <= B^C. Write O_N(x) = W_x + Th~_x, Th~_x the conditional mean of Th_x(U_0) given U_N; nn(Th~_x) <= sup |Th_x| <= C. The same for x'. Given U_N, Th_x(U_0) and Th_{x'}(U_0) are independent. So (B.21) for one and for two functions gives, with k_3, k_4 -> infinity, for B large and all N >= 1

  | Cov_N(O_N(x), O_N(x')) - Cov_N(Th_x(U_0), Th_{x'}(U_0)) | <= e^{-L}.     (B.25)

*Step 2 (the quadratic part).* For su(2)-valued functions Y, Y' of the links at distance <= s/10 from x and a function f let D^2 f[Y,Y'] be the mixed derivative of f(e^{la Y + la' Y'}; x) at la = la' = 0. Put

  q_x(Y,Y') = (1/2) D^2 P[Y,Y'] + (tau_0^2/2) sum' D^2 r_i[Y,Y'],   q_x(Y) = q_x(Y,Y).

 (The form that was called q_x in B.9 does not occur in this section.)


 (a) The first derivatives of P and r_i at u = 1 vanish: they are linear functions l(Y) with l(Ad(c) Y) = l(Y) for all c in SU(2). So the second derivative at 1 is the same along all curves with the tangent Y, and gauge invariance gives q_x(Y + D phi, Y') = q_x(Y, Y') for all su(2)-valued functions phi of the sites, and q_x(Ad(c) Y, Ad(c) Y') = q_x(Y,Y'). So there are real numbers q^_{ef} = q^_{fe} with q_x(Y,Y') = sum_{e,f} q^_{ef} <Y_e, Y'_f>.
 (b) By (iii), q_x(A^F(. - x), A^{F'}(. - x)) = sum_{mu < nu} <F_{mu nu}, F'_{mu nu}>.
 (c) Let wt(e) = (1 + |e - x|)^{p_0}. Then sum_{e,f} |q^_{ef}| wt(e) wt(f) <= C M_0^8. Indeed, let A, A' in (ii) be concentrated on one link each, with the values tau_0 wt(e) n and tau_0 wt(f) n, n a unit vector: the contribution of r_i to |q^_{ef}| is at most e_i/(2 wt(e) wt(f)). There are at most (4 |S_i|)^2 pairs (e,f), |S_i| <= (2M_0 + 1)^4 nu(S_i), and sum_i e_i nu(S_i)^2 <= C. P has finitely many links near x.
 (d) If |Y_e| <= L for all e at distance <= s/10 from x, then |q_x(Y)| <= C L^2 and H_0^2 Th_x(e^{Y B^{-1/2}}) = q_x(Y) + O(L^3/H_0). Indeed the plaquettes of e^{la Y B^{-1/2}}, 0 <= la <= 1, are at most 5 L B^{-1/2} < tau_0 away from 1, so there are no flags on the way. As |Y_e| B^{-1/2} <= (L/H_0) tau_0 wt(e), the second and third derivatives of la -> r_i(e^{la Y B^{-1/2}}) are at most e_i (L/H_0)^2 and e_i (L/H_0)^3; those of P are at most C L^2/B and C L^3 B^{-3/2}. Use Taylor's formula with H_0^2 tau_0^{-2} = B and H_0^2/B = tau_0^2.

*Step 3 (the Gaussian two-point function).* Let w_N be the number with W(0) = w_N . 1 in (G2). By part (e) of the proof of Theorem 8, w_N = 1 + O(e^{-L^6}). Let Lam be the box with the sides (2s, 2s, ks, ks) and the twist (1,0), where k = 8 . 2^j and j is the least integer with 2^j >= C_6 log s, C_6 a constant that is chosen below. So k <= C log s <= L^{1/4}, and k >= 4K + 8 for large B. Let u have the trial law of Step 2 (c) of Section 5.3, u = g.(e^{Y B^{-1/2}} V^h). Place x and x' such that the links at distance <= s/10 from the segment between them stay away from the hyperplanes that carry the values of V^h, by at least s in the directions 3 and 4. Then near x and near x' the field u is a gauge transform of e^{Y B^{-1/2}}. There the components Y^a of different colours a are independent, and for e = (y,mu) near x and e' = (y',mu') near x'

  C^a(e,e') := E[Y^a_e Y^a_{e'}] = v^{-1} sum_q (Q(q)^{-1})_{mu mu'} e^{i q (y - y')},   v = 4 k^2 s^4,

 the sum over the grid of the colour a: q_1, q_2 as in the definition of ff^a, and q_3, q_4 in (2 pi/(ks)) Z modulo 2 pi.
 *Proof of (B.23).* Let om = om(q_1,q_2,p_4) > 0 be the number with 2 cosh om - 2 = lap(q_1,q_2,p_4) (three terms). Then int dp_3/(2 pi) e^{-i p_3 t}/lap(q) = e^{-om t}/(2 sinh om) for t >= 0; the factors of d(q) d(q)* that contain p_3 are difference operators in t. So the entries of ff^a are at most C s^{-2} sum_{q_1,q_2} int dp_4 om e^{-om (t-2)}. om is at least c |(q_1,q_2,p_4)|, and its smallest values are om_* = pi/(2s) + O(s^{-3}), for a = i at q_1 = 0, q_2 = +-pi/(2s), p_4 = 0, and near them om >= om_* + c s p_4^2 for |p_4| <= 1/s. So for t >= s the sum is at most C s^{-2} T^{-1/2} e^{-pi T/2}, if T <= K and s is large. This is the upper bound. For the lower bound take the entry (12,12) of ff^i. It is (2s)^{-2} sum_{q_1,q_2} int dp_4/(2 pi) lap(q_1,q_2) e^{-om t}/(2 sinh om). All terms are positive, and those with q_1 = 0, q_2 = pi/(2s), |p_4| <= s^{-1} T^{-1/2} give c s^{-4} T^{-1/2} e^{-pi T/2}. []
 *Claim 2.* For a large constant C_6, |Cov(q_x(Y), q_{x'}(Y)) - w_N^{-2} FF(t)| <= C M_0^{16} s^{-9} log s.
 *Proof.* (1) *Curvatures.* For plaquettes pl, pl' in the planes (mu,nu), (rho,sigma) with lowest corners y, y' at distance <= s/10 from x, x' let K^a(pl,pl') = E[(dY^a)_pl (dY^a)_pl'] = v^{-1} sum_q g_{mu nu, rho sigma}(q) e^{iq(y-y')}, g = d Q^{-1} d*. Then

  | K^a(pl,pl') - w_N^{-1} ff^a_{mu nu, rho sigma}(t) | <= C (1 + |y - x| + |y' - x'|) s^{-5} log s.     (B.26)

 Consider the functions g(q) (1 - e^{i q_ka}) and g(q) - w_N^{-1} d(q) d(q)*/lap(q). Their derivatives of the orders |al| <= 5 are at most C |q|^{1 - |al|}, because W(q) = w_N . 1 + O(|q|) and |d^al Q^{-1}| <= C |q|^{-2-|al|}. So their Fourier coefficients at z in Z^4 are at most C (1 + |z|)^{-5} (1 + log(1 + |z|)), as in Step 2 (a) of Section 5.3. The mean over the grid of such a function times e^{iqz} is, by Poisson summation, a sum with phases of the coefficients at z + (2s j_1, 2s j_2, ks j_3, ks j_4), j in Z^4. For the z = y - y' in question, |z + t e_3| <= s/5, all these points have norms >= c s (1 + |j|), as s <= t <= ks/4. So the mean is at most C s^{-5} log s. By the first function we may move y to x and y' to x' in at most |y - x| + |y' - x'| steps, up to the constant 4; by the second one we may replace g by w_N^{-1} d d*/lap. It remains to compare the sum over the grid with q_3, q_4 in (2 pi/(ks)) Z and the integral over p_3, p_4. For the sum over q_3 one has the closed form (e^{-om t} + e^{-om (ks - t)})/(2 sinh om (1 - e^{-om ks})) in place of e^{-om t}/(2 sinh om), and the function of q_4 is analytic in |Im q_4| <= c/s, where Re om >= c/s. So the difference is at most s^C e^{-ck} <= s^{-5} for C_6 large.
 (2) *Tree gauge.* By Wick's formula and (a)

  Cov(q_x(Y), q_{x'}(Y)) = 2 sum_a sum_{e,f} sum_{e',f'} q^_{ef} q^'_{e'f'} C^a(e,e') C^a(f,f'),

 q^' the numbers that belong to x'. By (a) one may subtract from C^a, as a function of e and as a function of e', gradients such that the new function D^a(e,e') vanishes if e is on the tree of the coordinate paths from x, or e' on the tree of the coordinate paths from x'. Then D^a(e,e') is the sum, with signs, of K^a(pl,pl') over at most 3 |e - x| plaquettes pl at distance <= |e - x| + 1 from x and at most 3 |e' - x'| plaquettes pl' at distance <= |e' - x'| + 1 from x'; they span the loops that e and e' form with the trees. Let A^a(e,e') be the same sum with w_N^{-1} ff^a_{mu nu, rho sigma}(t) in place of K^a(pl,pl'). By (B.26) and (B.23), as p_0 >= 2,

  |D^a(e,e') - A^a(e,e')| <= C wt(e) wt'(e') s^{-5} log s,   |A^a(e,e')| <= C wt(e) wt'(e') s^{-4},


 where wt'(e') = (1 + |e' - x'|)^{p_0}. So by (c) the covariance changes by at most C M_0^{16} s^{-9} log s if D^a is replaced by A^a. On the other hand A^a(e,e') = w_N^{-1} sum_{mu<nu} sum_{rho<sigma} ff^a_{mu nu, rho sigma}(t) A^{mu nu}_e A'^{rho sigma}_{e'}, where A^{mu nu} is the 1-form A^F(. - x) with F = 1 in the plane (mu,nu) and 0 in the others, minus the gradient that makes it vanish on the tree, and A'^{rho sigma} the same at x'. By (a) and (b) sum q^_{ef} A^{mu nu}_e A^{mu' nu'}_f is 1 if (mu,nu) = (mu',nu') and 0 otherwise. So with A^a in place of C^a the right side is 2 w_N^{-2} sum_a sum |ff^a|^2 = w_N^{-2} FF(t). []
 Since M_0^{16} log s <= C L^{33} and s >= L^{40}, Claim 2, (B.23) and w_N = 1 + o(1) give Cov(q_x(Y), q_{x'}(Y)) = (1 + o(1)) FF(t) for s <= t <= Ks. Here and in Step 4 o(1) tends to 0 for B -> infinity, uniformly in N and t, for fixed K.

*Step 4 (from the trial law to the infinite base).* Note that FF(t) is at least a power of 1/L, while H_0^{-1} is smaller than every power of 1/L, and s^C B^{-c} and e^{-c L^2} are smaller than every power of 1/H_0. Let g_x = max(-L^3, min(L^3, H_0^2 Th_x)).
 *Bounded part.* Under the trial law let EE be the event that |Y_e| <= L for all e at distance <= s/10 from x or x'. The variances are at most C, so P(EE^c) <= s^C e^{-c L^2}. On EE, by (d), g_x = H_0^2 Th_x = q_x(Y) + O(L^3/H_0), and the same for x'. As E q_x(Y)^4 <= s^C, the covariance of g_x and g_{x'} under the trial law is that of q_x(Y) and q_{x'}(Y) up to C L^6/H_0, so it is (1 + o(1)) FF(t).
 By the remark on a growing base at the end of Section 5.3 the law of U_0 on Lam differs from the trial law by at most s^C B^{-1/4} in total variation, and Z^{11}(Lam) <= e^{-c L^2} Z^{10}(Lam). So under <.>_+ on Lam the covariance of g_x(U_0) and g_{x'}(U_0) is the same up to L^6 (s^C B^{-1/4} + C e^{-cL^2}). By Theorem 7 with m = 4, th := 13 Phi_+(8s) <= 0.06 for B large. Lam has the base sides 2^j . 8s. The functions g_x(U_0), g_{x'}(U_0) and their product, read as functions of U_N, live in a slab of width at most (K + 1) s <= ks/4. So by the proof of Lemma 1.4 (iii), with a = (8s, 8s), their means under <.>_+ on Lam and under <.>_N differ by at most C L^6 th^{2^{j-1}} <= s^{-10}, if C_6 is large. Altogether

  Cov_N(g_x(U_0), g_{x'}(U_0)) = (1 + o(1)) FF(t).

 *The rest.* Let X_0 >= 0 be a function of the links of U_N over a square of side ks/2 of the base, with sides on hyperplanes that contain sites of T_0. Then

  <X_0>_N <= 2 (E_Lam[X_0^4])^{1/4}.     (B.27)

 *Proof.* Let Lam_i be the box with the sides (2s, 2s, 2^i ks, 2^i ks) and the twist (1,0), Z_i its partition function, so Lam_0 = Lam. The base of Lam_i consists of 4^{i+1} squares R of side ks/2. By the chessboard estimate in the directions 3 and 4, E_{Lam_i}[X_0] is at most the 4^{-i-1}-th power of E_{Lam_i}[prod_R X_0^{(R)}]. Z_i times this mean is Tr P^{2^i} with an operator P >= 0 of direction 3, hence at most (Tr P)^{2^i}. The same in direction 4 gives E_{Lam_i}[X_0] <= (Z_0 Z_i^{-4^{-i}})^{1/4} (E_Lam[prod_R X_0^{(R)}])^{1/4} with the four squares R of Lam. By Hoelder's inequality the last mean is at most E_Lam[X_0^4]. With Z_+ = (Z^{10} + Z^{11})/2, Z^{11} <= Z^{10} and Theorem 1 (b), Z_i >= Z_+(Lam_i) >= e^{4^i b} and Z_0 <= 2 Z_+(Lam) <= 2 e^{b + 1}, b = f times the volume of the base of Lam. So the first factor is at most (2e)^{1/4} < 2. Let i -> infinity. []
 Apply this to the conditional mean X_0, given U_N, of X = |H_0^2 Th_x - g_x| (1 + |H_0^2 Th_{x'}|) + |H_0^2 Th_{x'} - g_{x'}| (1 + |H_0^2 Th_x|), a function of U_0. X <= C H_0^4, and under the trial law X = 0 on EE, for large B. So by Jensen's inequality E_Lam[X_0^4] <= E_Lam[X^4] <= C H_0^{16} (P(EE^c) + s^C B^{-1/4}), and <X_0>_N is smaller than every power of 1/H_0. So Cov_N(H_0^2 Th_x(U_0), H_0^2 Th_{x'}(U_0)) = (1 + o(1)) FF(t). With (B.25), where e^{-L} is smaller than every power of 1/H_0, this is (a). The proof for direction 4 is the same.

*Step 5 (proof of (b)).* For y with y_3 > 0 let v_y = [O(y)] - S(O(y)) Om in HH^. Then e^{-tH^} v_y = v_{y + t e_3}. Since p is real and invariant under reflections, th(O(y))* = O(th y). So by Theorem 10 (c) and the translation invariance of S

  G(t + t') = <v_y, e^{-t' H^} v_y>,   y_3 = t/2,  t > 0, t' >= 0.

 In particular G(t) = |v_y|^2. By (a) with K = 1 and (B.23), G(s) > 0 if B is large: use (a) for the N of the subsequence and let N -> infinity. So v_y is not 0 for y_3 = s/2, and then v_y is not 0 for every y_3 > 0, because v_{y + t e_3} = e^{-tH^} v_y and e^{-tH^} is injective. So G(t) > 0 for all t > 0. The spectral measures of H^ in the vectors v_y belong to one measure rho, drho(E) = e^{tE} d|1_{[0,E]}(H^) v_y|^2 for y_3 = t/2, and Theorem 10 (c) says that it lives on [m_1, infinity).
 *From below.* O_N(y) is gauge invariant and depends only on links at distance <= R_4/d_N from y. On these links the flips C_1 and C_2 of Corollary 8.4 are gauge transformations. So O_N(y) is neutral, and the proof of "From below" in Corollary 8.4 applies to it. It gives the rate (2 - eta) pi/(2s), for every N and in the limit.
 *From above.* log G is convex, and -(log G)'(t) decreases to E_O for t -> infinity. So E_O <= (log G(Ks) - log G(2Ks))/(Ks) for every integer K >= 1. Apply (a) with 2K in place of K. The factor H_0^{-4} cancels in the quotient, and by (B.23) G(Ks)/G(2Ks) <= C e^{pi K} for B >= B_0(K), C independent of K. So E_O <= (pi + C/K)/s, which is <= (2 + eta) pi/(2s) if K is large. For finite N the same argument applies to the spectral measure of T_3 in the vector of O_N(y). []

*Remarks.*
1. *What this is.* Together with Theorems 8 to 10: for SU(2) and small s there is a continuum theory on R^2 x T^2_{2s} with the twist, with a Hilbert space, a unique vacuum, a mass gap, and the local field tr F^2. This field is not a constant. Its connected two-point function, for separations along a direction of the base, is positive; at distances comparable with s it is, for every cutoff and in the limit, H_0^{-4} times that of three free gluons with shifted momenta, up to a factor 1 + o(1); and it decays at the rate (1 + o(1)) 2 pi/(2s), the energy of two gluons. This is the second limit in Misumi's conjecture (see Section B.11), L m_n -> 2 pi, for the field tr F^2 itself. All this rests on the cited theorems of the release and on what is read off from its lemmas. It says nothing about large s.
   (The inputs have to hold for one and the same history, with J_0 >= 7. They do, and this is the way in the release. (i) `freakFare` (`FullVolume/Fares/Fio.lean`) is stated for every first stage >= 4 and for support exponents >= 100, which one is free to choose; it gives the sheet, the prices, a `Bandage`, and then, for all delays and requests that are large enough, the theorem for every calendar that satisfies them. (ii) Before B is chosen, the entries betaEntry are enlarged two more times, by `Tent.quotes` and `Muse.header`; `Tent.verses` then completes a `Muse.Plato`. These steps are in the proof of `factorShip` (`FullVolume/Fares/Grand.lean`), which itself fixes the first stage 4 and takes the calendar of `Wait.engine`; one has to take the first stage 7 and the calendar of Lemma B.0 instead. (iii) `rodB` (`FullVolume/Stage/Rods.lean`) turns this into a history, and `squad` with the `Bandage` and the nest of that history gives the local fields, for every choice of reference levels with d + 3 <= J_{r_d}; so r_d = 0 for d <= 4 is allowed. This is how `meridian` (`FullVolume/Roll/Meridian.lean`) puts a run together. For the run so obtained Theorem R is the property `Selected`, (CONV) is `offers`, (FB) is `genuine`, and (INS) is `nectar` with `Geyser.at`; none of these lemmas asks for r_d >= 1, only the final structure `Jewel` does. The list Z has minLength 0 on this way too. Referees W and X followed this way; X compared the statements and hypotheses of all these lemmas, not the proofs of `Tent.verses`, `offers` and `genuine`. All this is READ OFF. The constants of Theorem R, and so those of Theorem 8, are then those of this sheet and this J_0.)
2. *The factor H_0^{-4}* comes from the normalisation at level zero, where the unit of the field strength is tau_0 = H_0 B^{-1/2} instead of B^{-1/2}.
3. *Not shown:* that the limit does not depend on the subsequence. By (B.22) any two limits of the two-point function agree, at separations between s and Ks along the base, up to a factor 1 + o(1) for B -> infinity; for a fixed B they could still differ. (Until round 23 (B.22) contained a number w_N in [c_2,C_2] that might depend on N. Referee W saw that the release normalises the rows, so that w_N = 1 up to a tiny error.) For more one would need the comparison with functions of U_m for m -> infinity in place of m = 0. At high levels fields without flags are rare, and the conditional mean of O_N, given U_m, is a quotient of two polymer sums. See (F35).
4. *U(1).* For U(1) the momenta are not shifted, and the free two-point function decays like a power of t. The proof stops before that: Steps 1 and 4 use (B.21), Theorem 7 and the trial law, which are for SU(2) with the twist.
5. *Checks* (script `work/scripts/check_two_point.js`). FF(t) s^8 T e^{pi T} is 9.12, 1.34, 0.741, 0.673 for s = 16 and T = 1, 2, 4, 8, and 8.79, 1.32, 0.735 for s = 32 and T = 1, 2, 4. For a quadratic form q with a larger support (2 x 1 rectangles), normalised as in (b), the quotient of the covariance and FF(t) tends to 1: it is 1.02, 1.005, 1.001 for s = 8, 16, 32 at T = 2 and T = 4. These are tests of Step 3 with W = 1, not of (INS).

### B.15 The isotropic theory in all volumes: an upper bound for the gap

The large boxes of B.11, B.13 and B.14 have two thin directions. This section is about boxes without a twist that are large in all four directions, the setting of the crux. It gives the easy half of the expected law. In units of level zero the gap is at most a small number, for every cutoff and in every volume. So the correlation length of the lattice theory is at least a constant times d_N, and a continuum limit on R^4 is not trivial. (As in Corollary 8.2 (d), "not trivial" means only that there are states besides the vacuum, here with energies of at most s^{-1/11}. That the theory is not Gaussian is not shown.) The reason is simple: the average of a local function of U_0 over a cube of side s/2 has the value of the free field, up to an error C/s, except with a probability e^{-c L^2}; and the chessboard estimate carries such an event from X to every volume at the price of a factor e^{CL}.

*Notation.* B and s are as in Theorem 8, and N >= 0 is arbitrary. In this section Lam is a box without twist whose sides are any multiples of s, and v is its volume. P_Lam is Wilson's law on Lam for the coupling beta^(N), together with the kernels; u = U_0; E_Lam and Cov_Lam belong to P_Lam. Let f(x) = min(1, |x|^2) for x in R^3, and for y in T_0

  F_y = min(1, B |1 - u_p|^2),   p = the plaquette with the lowest corner y in the plane (1,2).

G(R) is the number from the proof of Corollary 8.2 (d): the Fourier coefficient at R e_3 of the entry (12,12) of d(q) Q(q)^{-1} d(q)* on the infinite lattice. Let (x,x') be a centred Gaussian pair in R^3 x R^3 with E x x^T = E x' x'^T = G(0) 1 and E x x'^T = G(R) 1, and put phi_1 = E f(x) and ga(R) = Cov(f(x), f(x')). In that proof it is shown that there are R_0 and c > 0, which depend only on c_2 and C_2, with

  ga(R) >= (G(R)/G(0))^2 |f_2|^2 >= c R^{-8}   for R >= R_0.     (B.28)

(It is used there for one R only, but it holds for all of them: f is even, so only the even Hermite degrees occur in ga(R) = sum_k rho^k |f_k|^2, rho = G(R)/G(0); all their terms are >= 0; and G(R) = w^{-1} pi^{-2} R^{-4} + O(R^{-5} (1 + log R)).)

(G, phi_1 and ga may depend on N and B through W, but only within the class (G2).) In this section C, c > 0 depend only on constants that are fixed before B, and on P_2.

**Theorem 12 (PROVED from Theorem R and Z.minLength = 0).** Let B be large enough and s as in Theorem 8. For every N >= 0 and every box Lam as above:
(a) For all y in T_0 and all even R with 2 <= R <= s^{1/10}

  | E_Lam F_y - phi_1 | <= C/s,   | Cov_Lam(F_y, F_{y + R e_3}) - ga(R) | <= C R/s.     (B.29)

(b) Let la_1 > la_2 be the two largest eigenvalues of Wilson's transfer operator in some direction, for a cross-section with sides in s Z. Then d_N log(la_1/la_2) <= s^{-1/11}.
 In words: in units of level zero the gap is at most s^{-1/11}; in lattice units the correlation length of the isotropic theory is at least s^{1/11} d_N, in every volume. The same holds in infinite volume: if, for fixed N, a sequence of the laws P_Lam converges on local functions as Lam fills Z^4, then the transfer operator that belongs to the limit has some spectrum in [exp(-s^{-1/11}/d_N), 1] on the orthogonal complement of the vacuum vector.
(c) Let om be a limit of the states of the blocked fields on a sequence of boxes Lam that fill R^4, with N -> infinity, and let H be the Hamiltonian constructed from it as in Corollary 8.2 (a), (b). The lowest point of the spectrum of H on the orthogonal complement of Om is at most s^{-1/11}. In particular, if the hypothesis of Corollary 9.2 holds, the gap m of the theory on R^4 there satisfies 0 < m <= s^{-1/11}.
(d) (Uses also (R3), which is not used elsewhere.) For N -> infinity log d_N = (1/g + o(1)) beta^(N). So in every volume the correlation length of the lattice theory with the coupling beta^(N) is at least exp((1/g - o(1)) beta^(N)). For SU(2) 1/g = 3 pi^2/11, the exponent of asymptotic freedom.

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
  In momentum space K' is d(k) Q(k)^{-1} d(k)* on the grids that are shifted by the holonomies. No crossing link lies in q. So for y in Y_q the covariance of the pair (x_p, x_{p'}), p' = p + R e_3, under K' does not depend on y, and it is the one of the pair (x,x') above up to O(R/s); the diagonal blocks are G(0) 1 + O(1/s). (The difference between a sum over a grid of mesh 2 pi/s and the integral, as in the proof of Corollary 8.2 (d).) The smallest eigenvalue of the covariance matrix of (x,x') is at least 1/(4 C_2), for all R >= 1. For its eigenvalues are G(0) + G(R) and G(0) - G(R), the averages over q of (1 +- cos R q_3) g(q), g = the entry (12,12) of d Q^{-1} d*. This operator is at least 1/C_2 times the projection onto the range of d(q); so g(q) >= (|q^_1|^2 + |q^_2|^2)/(C_2 |q^|^2) >= (|q^_1|^2 + |q^_2|^2)/(16 C_2). The last expression does not depend on q_3, its average is 1/(4 C_2), and the average of 1 +- cos R q_3 over q_3 is 1.
 - *The expectation.* For two covariance matrices M, M' with M' >= c the coupling M^{1/2} X, M'^{1/2} X by one standard Gaussian vector X gives E|M^{1/2} X - M'^{1/2} X| <= C |M - M'| (Hilbert-Schmidt norms). So with xo in place of x the mean of Av is phi_1 + O(1/s) + O(n^{-1} tr(K' - K)), and the mean of Pr is phi_2 + O(R/s) + O(n^{-1} tr(K' - K)). (For K' - K >= 0 the norm of a diagonal block is at most its trace. In Pr every plaquette occurs in at most two pairs, so the traces of the blocks add up to at most 2 tr(K' - K) <= 24/c_2.)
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
 For an infinite-volume limit with N fixed, <psi, T^{t d_N} psi> is the limit of the covariances of F at the heights -h and h + t, which satisfy (a) for every Lam; the rest is the same.
 (The vector psi is gauge invariant and even under all flips, as F^ is local. So the bound holds for the gap in the flip-even sector, too.)

*Proof of (c).* The construction in Corollary 8.2 (b) needs om(th(F)* . tau_t F) >= 0. On a finite box the mean of th(F^)* . tau_t F^, F^ = K_{M,N}F in a slab that is short compared with the side k s of direction 3, is Tr(A* T^{t d_N} A T^{r}) / Tr T^{k s d_N} with an operator A and r >= 0, T = the transfer operator of direction 3; it is >= 0, and this passes to the limit. (a) holds with the same constants for all Lam and N, so it passes to the limit, too. For v = [F_y] - om(F_y) Om, y_3 = h, and t as in (b), <v, e^{-tH} v> >= (c/2) R^{-8} > 0 and |v| <= 1. So the spectral measure of H in the vector v, which is orthogonal to Om, is not 0 and has mass in [0, t^{-1} log((2/c) R^8)]. In Corollary 9.2 H has a positive lower bound on the orthogonal complement of Om. []

*Proof of (d).* b_N = B + g log d_N, and by (R3) with m = N |beta^(N) - b_N| <= eps log d_N for N >= m(eps). So beta^(N)/log d_N -> g. Insert this in (b). []
 (With the bound beta^(N) <= 2 b_N of Section B.1 alone one gets half of the exponent.)

**Corollary 12.1 (what the bound for Phi would give; PROVED as an implication, from Theorem R, Z.minLength = 0, (CONV) and the doubling step of the brief; the exponent also from (R3)).** Suppose that Phi_inf(k) < 1/100 for one k (Corollary 9.2; by Corollary 9.3 one sufficiently large cutoff is enough for this). Then there is c_k > 0 such that for all large N the gap of the lattice theory in infinite volume lies between c_k/d_N and s^{-1/11}/d_N in lattice units. So its correlation length is exp((1/g + o(1)) beta^(N)). The blocked fields have one continuum limit on R^4, with one vacuum, and it has a gap m with c_k <= m <= s^{-1/11}.

*Proof.* The lower bounds and the uniqueness are Corollary 9.2. The upper bounds are Theorem 12 (b), (c), and (d) gives the exponent. []

*Remarks.*
1. *What this is, and what it is not.* Theorem 12 is an upper bound for the gap. It holds whether there is a gap or not, and massless theories satisfy it trivially. The hard half, a bound from below, is the crux, and nothing is said about it here. What Theorem 12 changes is the last step after the crux: until round 18 Corollary 9.2 had the remark that the limit theory might be trivial, that is, that the gap might be infinite in physical units. This is now excluded.
2. *Credit.* The README of the release says of its own continuum limits on R^4 that at short distances the correlation functions approach those of the free theory; so those limits are not trivial. New here is a statement for every cutoff and every volume, with a rate in lattice units, and a short proof from one small cube. I know of no earlier proof that the correlation length of a four-dimensional nonabelian lattice gauge theory grows at least like the power of the inverse spacing that asymptotic freedom predicts, but the search was short: two web searches on 23 December 2026, which found none.
3. *Several vacua.* The chessboard estimate bounds the probability that AA (with its reflected and translated copies) happens in j given cubes by e^{-c L^2 j}. So in the infinite-volume limits the density of the cubes where it happens is at most e^{-c' L^2}, almost surely. Hence, if a limit on R^4 had several vacua, F_y would have the same mean in all of them up to C/s, and F_y F_{y + R e_3} up to C R/s, R <= s^{1/10}: these observables could not tell them apart. For other local observables one would have to repeat Steps 1 and 2 with them. (Not used.)
4. *Local fields (ARGUED).* The bound (B.21) holds for the boxes of this section with an easier proof, by Step 4 with the fields O_i in place of w. So under the hypothesis of Corollary 12.1, and with (FB), the proof of Theorem 10 should give limits of the renormalised local fields on R^4 along subsequences, with truncated functions that decay at the rate c_k.
5. *Check* (script `work/scripts/check_thm12_covariance.py`): for one colour on the tori with s = 2 and s = 3, with trivial and with general holonomies, W = 1 and W diagonal: the rank of K' - K is 0 or 3 (at most 4 is claimed), its trace is below 4/c_2, and K' is given by the momentum formula to 12 digits.
 Part (a) for N = 0, where u is the Wilson field itself and W = 1, by simulation (program `work/scripts/check_thm12_mc.c`, on periodic lattices). E F minus the free value phi_1 on the same lattice is 0.00110(1) on 8^4 and 0.00105(2) on 12^4 at beta = 60, and 0.00037(2) on 8^4 at beta = 200: a correction of the order 1/beta that does not depend on the volume. In the same three cases the covariance is, in units of 10^{-4}, 6.56(2), 6.55(2), 6.52(2) for R = 1 (free values 6.55, 6.56, 6.55) and 0.17(2), 0.16(2), 0.15(2) for R = 2 (free value 0.17); for R >= 3 the statistical error is larger than the signal. Referee Y found the same with his own program on 6^4 at beta = 400. These runs test the free-field values, not the blocking and not the chessboard step.
