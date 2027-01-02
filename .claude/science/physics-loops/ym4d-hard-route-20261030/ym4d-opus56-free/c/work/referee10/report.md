# Report of referee 10 (fresh subagent; Appendix C, first version, text.md)

**Verdict.** I found no fatal error and no gap. Theorem 6 follows from Appendix C as written, given Section 1. The points below are all MINOR and none touches the proof. Item 1 is the first inference that does not follow as written; it sits in a consequence, not in the theorem.

## Findings

1. **C.0 (3), "Hence at such β the test fails for every box". MINOR.**
   - The contrapositive needs a perimeter law in the torus limit state along 2^k n. The cited results give one for particular boundary conditions.
   - Repair: all couplings are >= 0, so by Griffiths (Z_2) or Ginibre (U(1)) the torus loop is at least the loop in a free box inside the torus.
   - No reference is given for Z_2, neither for the perimeter law nor for the clustering. From memory, Guth treats the Villain action, so the Wilson action rests on Fröhlich–Spencer.

2. **C.0 (3) and C.7, "uses the group only through −1 and tr odd". MINOR.**
   - The proof also uses positive definiteness of w_b, tr A⁻¹ = tr A, and unitarity of L (for ‖M‖).
   - For U(1), take p = <χ̄(0)χ(R)> in Steps 1 and 2. The proof then goes through with a prefactor below 8^{T/n_0}.

3. **C.0, "confinement of static charges". MINOR (overclaim).** This is proved only for charges odd under −1. Integer-spin charges are not covered.

4. **Theorem 6 (a), "one limit state". MINOR.** It is proved along 2^k n and (k,k;p,p) with p >= k. Two different passing boxes n, n' are not shown to give the same state.

5. **(C.2) and C.1 (d): the factor 2 is unnecessary. MINOR.**
   - log t_k is convex in k and 2k = (2/3)k + (1/3)4k, so d(2k) <= d(k).
   - Then g(E_i²n) <= 3g(E_i n) + d_i(n), and 65 in Prop. C.3 can become 16.

6. **C.3 and C.6: the constant 0.0067 comes from the choice of boxes. MINOR.**
   - Transverse exponents 2(κ+j) instead of κ+1+2j, with the same lemmas and κ = 3, give 0.052/(n_μn_ν) at q = 1/2.
   - A machine search over the same inequalities gives about 0.91 (d = 4) and 1.84 (d = 3).

7. **C.3, d = 3 is only asserted. MINOR.** It is true: G_{j+1} <= 3.1 G_j⁴ + 0.7 Q^{4^j}.

8. **C.7, SU(N). MINOR.** The sketch works, but two non-trivial sectors can now be neighbours. So p <= o^θ + o^{1−θ} + o, and o <= g/2 becomes o <= (1−1/N) max_z g_z. The constants change.

9. **Presentation. MINOR.**
   - Undefined for a reader: "the brief", "the record", (TUBE'), (TS-theta), Theorem F, Lemma TD, Section 7.
   - p denotes an exponent, a Polyakov correlation and a projection. T denotes an operator and a loop side.
   - q = 0 (all β = 0) needs a word.

## What I verified

**Section 1.** I checked 1.1–1.4 and all five steps of Theorem 1 by hand. The numbers are correct and correctly quoted in C.2 and C.5.

**All printed constants.** I recomputed about 45 inequalities. None fails.

**C.1.**
- By hand: all commutation claims, T_i^tw >= 0, (C.1), (a)–(d), and the step d_i^tw(n) <= d_i(n) + g(E_i n).
- By brute force over all configurations: the trace formulas, twisted and untwisted, in every direction for d = 3 and d = 4 (Z_2), and for the non-abelian group Q_8 in d = 3 (directions 0, 1, 2). They agree to 1e-9 or better.
- (a), (c), (d) and (C.2) on exact d = 3 Z_2 data, boxes up to 4×4×16, random couplings in both phases: no violation. (c) is nearly saturated (ratio 0.9997).

**C.2.**
- By hand, for all boxes: which sides are 2N_j or 4N_j, the start p = k−1, the induction, a, b ∈ {k,k+1}, the exchange 2↔3, and d = 3.
- Mechanically: a program that knows only the test, 1.2 (c) and 1.3 re-derived all 1428 claims (d = 4) and 408 claims (d = 3) for k <= 6, p <= 11 and five values of q.
- On exact models: d = 3 Z_2 at couplings that pass the test (no violation above round-off, 1e-13), and a d = 4 Gaussian field.

**C.3.**
- By hand: every index, the allowed ranges, and the powers of Q (η_{p−1} = 0.081 Q^{4^j} is right).
- The recursion run with equality for 2000 values of q, κ <= 6, j <= 6: no failure.

**C.4.**
- By hand: the order of the g_t, covariance of L, ‖M‖² = 2, both Hölder steps, and the Polyakov bound.
- With Q_8, against direct summation: the loop formula and Tr(K̂𝐏)^{n_0} = 4pZ agree to 8 digits, for T = 1, 2 in d = 2 and T = 1 in d = 3.
- 2400 exactly solvable SU(2) loops: the largest ratio of loop to final bound is 0.83. W <= (4p)^{T/n_0} is saturated at large β, so a wrong factor there would have shown.

**C.5 and C.6.** By hand: the paths, the constants 0.7 and 1.1, the order of limits, and the relabelling, which needs arbitrary β_{μν} (Theorem 1 allows them). C.5 (a) also holds on exact Z_2 data.

**C.0.** The identity for Φ(D), the numbers in (2), and 3/(2β_L) are correct.

## Attempts at a counterexample (all failed)

- **Z_2, d = 4, n = (1,1,1,1), exact.** The test passes only for β ≲ 0.0204. At the sampled couplings from 0.4407 to 3, ε lies between 2.08 and 4.75. It tends to log 8, the flux degeneracy.
- **Z_2, d = 3, n = (2,2,2), exact.** The test passes up to β ≈ 0.357; the transition is at 0.7614. At the sampled couplings above it, ε >= 1.38, tending to log 4.
- **SU(2) with only β_{01} ≠ 0** (two-dimensional theories). At the largest passing β, over six boxes, the exact σn_0n_1 is between 3.0 and 4.7, against 0.0067.
- **SU(2) at strong coupling.** To leading order (by hand) the theorem gives at most ¼ log(1/u), with u ≈ β/4. The true value is log(1/u).
- **Gauge theories with fundamental matter.** These have a gap, a unique vacuum and a perimeter law. They fail exactly where they should: C_1 no longer commutes with T_0. They are not in the class.
- **Finite temperature.** Running Theorem 1 in the other directions at fixed N_0 = 2n_0 shows that the test also gives confinement at temperature 1/(2n_0). Known deconfinement at fixed N_0 and large β therefore only forces the test to fail there. This corollary may be worth adding.

## Prior theorem

I know of no published theorem that contains Theorem 6. The closest, from memory:
- Chatterjee 2021 assumes decay for arbitrary boundary conditions.
- Mack–Petkova 1980, Tomboulis–Yaffe 1985 and Kanazawa assume the vortex free energy already decays.
- Borgs–Seiler (Commun. Math. Phys. 91, 1983) relates confinement at zero and non-zero temperature and is worth citing.

## Not checked

- The cited papers. I did no search, so "Kanazawa, Theorem 1" is unconfirmed.
- The facts taken from "Theorem 3", and everything attributed to "the record".
- Lemma C.2 in d = 4 on an interacting gauge theory. There it rests on the hand proof, the mechanical derivation and the Gaussian model.

One of my early runs broke the 1 GB memory limit: a slice operator was too large, and the system killed the process after about 8 minutes. I fixed the cause and later runs stayed small.

The code is in work/referee10/scratch.
