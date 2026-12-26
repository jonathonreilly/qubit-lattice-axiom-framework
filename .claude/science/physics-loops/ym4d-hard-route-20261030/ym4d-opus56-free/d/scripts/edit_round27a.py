base = "(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/new/"
def rd(n):
    with open(base+n, encoding="utf-8") as f: return f.read()
def wr(n,s):
    with open(base+n,"w",encoding="utf-8") as f: f.write(s)
def sub(s,old,new):
    c = s.count(old)
    assert c==1, (c, old[:90])
    return s.replace(old,new)

# ---------------- appendix B
s = rd("appB.md")
s = sub(s, "(These two sentences are used only in B.11 to B.14.)", "(These two sentences are used only in B.11 to B.15.)")
s = sub(s, "*(Where it is in the release:* the lemma `himalayasV` in",
"(R3) *The running of the coupling.* For every eps > 0 there is a number m(eps) such that |beta_m - b_m| <= eps log d_m for all N, all periods and all m with m(eps) <= m <= N. (This is used only in Theorem 12 (d) and for the exponent in Corollary 12.1.)\n\n"
"*(Where it is in the release:* the lemma `himalayasV` in")
s = sub(s, "of the functions `likelihood`, `prediction` and `noise` in `RG/Block.lean` only `noise` has the argument beta.)",
"of the functions `likelihood`, `prediction` and `noise` in `RG/Block.lean` only `noise` has the argument beta. (R3) is the field `running` of `Selected`.)")
s = sub(s, "(This theory is not trivial, and its gap is at most s^{-1/11}: Theorem 12 in B.15.",
"(The gap of this theory is also bounded from above, by s^{-1/11}: Theorem 12 in B.15.")
s = sub(s, "So the correlation length of the lattice theory is at least a constant times d_N, and a continuum limit on R^4 is not trivial.",
"So the correlation length of the lattice theory is at least a constant times d_N, and a continuum limit on R^4 is not trivial. (As in Corollary 8.2 (d), \"not trivial\" means only that there are states besides the vacuum, here with energies of at most s^{-1/11}. That the theory is not Gaussian is not shown.)")
s = sub(s, "  ga(R) >= (G(R)/G(0))^2 |f_2|^2 >= c R^{-8}   for R >= R_0.     (B.28)\n",
"  ga(R) >= (G(R)/G(0))^2 |f_2|^2 >= c R^{-8}   for R >= R_0.     (B.28)\n\n"
"(It is used there for one R only, but it holds for all of them: f is even, so only the even Hermite degrees occur in ga(R) = sum_k rho^k |f_k|^2, rho = G(R)/G(0); all their terms are >= 0; and G(R) = w^{-1} pi^{-2} R^{-4} + O(R^{-5} (1 + log R)).)\n")
s = sub(s, "then the transfer operator that belongs to the limit has spectrum in [exp(-s^{-1/11}/d_N), 1] on the orthogonal complement of the vacuum vector.",
"then the transfer operator that belongs to the limit has some spectrum in [exp(-s^{-1/11}/d_N), 1] on the orthogonal complement of the vacuum vector.")
s = sub(s, "In particular the theory on R^4 in Corollary 9.2 is not trivial, and its gap m satisfies 0 < m <= s^{-1/11}.",
"In particular, if the hypothesis of Corollary 9.2 holds, the gap m of the theory on R^4 there satisfies 0 < m <= s^{-1/11}.")
s = sub(s, "(d) (Uses also the field `running` of `Selected`, a part of Theorem R that is not used elsewhere: for every eps > 0 there is m(eps) with |beta_m - b_m| <= eps log d_m for all N >= m >= m(eps).) For N -> infinity",
"(d) (Uses also (R3), which is not used elsewhere.) For N -> infinity")
s = sub(s, "The smallest eigenvalue of the covariance matrix of (x,x') is at least a constant, for all R >= 1, because d Q^{-1} d* is at least 1/C_2 times the projection onto the range of d(q), whose entry (12,12) is (|q^_1|^2 + |q^_2|^2)/|q^|^2.",
"The smallest eigenvalue of the covariance matrix of (x,x') is at least 1/(4 C_2), for all R >= 1. For its eigenvalues are G(0) + G(R) and G(0) - G(R), the averages over q of (1 +- cos R q_3) g(q), g = the entry (12,12) of d Q^{-1} d*. This operator is at least 1/C_2 times the projection onto the range of d(q); so g(q) >= (|q^_1|^2 + |q^_2|^2)/(C_2 |q^|^2) >= (|q^_1|^2 + |q^_2|^2)/(16 C_2). The last expression does not depend on q_3, its average is 1/(4 C_2), and the average of 1 +- cos R q_3 over q_3 is 1.")
s = sub(s, "and the mean of Pr is phi_2 + O(R/s) + O(n^{-1} tr(K' - K)).",
"and the mean of Pr is phi_2 + O(R/s) + O(n^{-1} tr(K' - K)). (For K' - K >= 0 the norm of a diagonal block is at most its trace. In Pr every plaquette occurs in at most two pairs, so the traces of the blocks add up to at most 2 tr(K' - K) <= 24/c_2.)")
s = sub(s, "*Proof of (c).* (a) holds with the same constants for all Lam and N, so it passes to the limit.",
"*Proof of (c).* The construction in Corollary 8.2 (b) needs om(th(F)* . tau_t F) >= 0. On a finite box the mean of th(F^)* . tau_t F^, F^ = K_{M,N}F in a slab that is short compared with the side k s of direction 3, is Tr(A* T^{t d_N} A T^{r}) / Tr T^{k s d_N} with an operator A and r >= 0, T = the transfer operator of direction 3; it is >= 0, and this passes to the limit. (a) holds with the same constants for all Lam and N, so it passes to the limit, too.")
s = sub(s, "*Proof of (d).* b_N = B + g log d_N, and |beta^(N) - b_N| <= eps log d_N for N >= m(eps).",
"*Proof of (d).* b_N = B + g log d_N, and by (R3) with m = N |beta^(N) - b_N| <= eps log d_N for N >= m(eps).")
s = sub(s, "**Corollary 12.1 (what the bound for Phi would give; PROVED as an implication, from Theorem R, Z.minLength = 0, (CONV) and the doubling step of the brief).**",
"**Corollary 12.1 (what the bound for Phi would give; PROVED as an implication, from Theorem R, Z.minLength = 0, (CONV) and the doubling step of the brief; the exponent also from (R3)).**")
s = sub(s, "but I did not search the literature for it systematically.",
"but the search was short: two web searches on 23 December 2026, which found none.")
s = sub(s, "Hence, if a limit on R^4 had several vacua, F_y would have the same mean in all of them up to C/s, and the same for F_y F_{y + R e_3} up to C R/s: they could not be told apart at distances up to s^{1/10}. (Not used.)",
"Hence, if a limit on R^4 had several vacua, F_y would have the same mean in all of them up to C/s, and F_y F_{y + R e_3} up to C R/s, R <= s^{1/10}: these observables could not tell them apart. For other local observables one would have to repeat Steps 1 and 2 with them. (Not used.)")
s = sub(s, "So under the hypothesis of Corollary 12.1 the proof of Theorem 10 should give limits",
"So under the hypothesis of Corollary 12.1, and with (FB), the proof of Theorem 10 should give limits")
s = sub(s, "the rank of K' - K is 0 or 3 (at most 4 is claimed), its trace is below 4/c_2, and K' is given by the momentum formula to 12 digits.",
"the rank of K' - K is 0 or 3 (at most 4 is claimed), its trace is below 4/c_2, and K' is given by the momentum formula to 12 digits.\n"
" Part (a) for N = 0, where u is the Wilson field itself and W = 1, by simulation (program `work/scripts/check_thm12_mc.c`, on periodic lattices). E F minus the free value phi_1 on the same lattice is 0.00110(1) on 8^4 and 0.00105(2) on 12^4 at beta = 60, and 0.00037(2) on 8^4 at beta = 200: a correction of the order 1/beta that does not depend on the volume. In the same three cases the covariance is, in units of 10^{-4}, 6.56(2), 6.55(2), 6.52(2) for R = 1 (free values 6.55, 6.56, 6.55) and 0.17(2), 0.16(2), 0.15(2) for R = 2 (free value 0.17); for R >= 3 the statistical error is larger than the signal. Referee Y found the same with his own program on 6^4 at beta = 400. These runs test the free-field values, not the blocking and not the chessboard step.")
wr("appB.md", s)

# ---------------- section 0
s = rd("sec0.md")
s = sub(s, "and a bound Phi <= 1/200 at ONE cutoff would do, if it is larger than a number N_0 that the proof does not give (Corollary 9.3)",
"and a bound Phi(k s d_N) <= 1/200 at ONE cutoff N >= N_0 would do, for a size k <= k*(N); but the proof gives neither N_0 nor k*(N) (Corollary 9.3)")
s = sub(s, "for every cutoff and in every volume the gap is at MOST a small constant in units of the physical scale (s^{-1/11}, s a power of log B)",
"for every cutoff and in every volume the gap is at MOST a small constant in units of level zero (s^{-1/11}, s a power of log B)")
s = sub(s, "Its use: the continuum limit on R^4 in Corollary 9.2 is not trivial. So if your bound for Phi holds, then the blocked fields have one continuum limit on R^4, with one vacuum and a gap that is positive and finite",
"Its use: a continuum limit on R^4 has states besides the vacuum. (That it is not Gaussian is not shown.) So if your bound for Phi holds on the trajectories of the release, at a size k s, then the blocked fields have one continuum limit on R^4, for the given calendar and kernels, with one vacuum and a gap that is positive and finite")
s = sub(s, "PROVED FROM CITED THEOREM R and the remark on the least period (Section B.15); Corollary 12.1 PROVED as an implication, with (CONV) (READ OFF) and your doubling step",
"PROVED FROM CITED THEOREM R and the remark on the least period (Section B.15), the exponent also from the clause (R3) on the running of the coupling; Corollary 12.1 PROVED as an implication, with (CONV) (READ OFF) and your doubling step")
s = sub(s, "What comes after the bound is now complete for the blocked fields: the limit on R^4 is unique, has one vacuum and is not trivial (Corollary 12.1).",
"What comes after the bound is settled for the blocked fields, for a fixed calendar and fixed kernels: the limit on R^4 is unique, has one vacuum and a finite gap (Corollary 12.1). Not settled are its rotation invariance, its independence of the calendar and the kernels, and the local fields.")
wr("sec0.md", s)

# ---------------- section 8
s = rd("sec8.md")
s = sub(s, "Lemma B.10 loses a factor exp(C L k^3) (the traces of the cross-section), so it would give k*(N) of the order (log d_N)^{1/3}. A better transfer",
"Lemma B.10 loses a factor exp(C L k^3) (the traces of the cross-section) and the square of the number R at which the kernel is truncated. A rate in (CONV) says nothing about R, which comes from the qualitative bound (B.18). The crude bounds (B.2) give log R of the order exp(C (L k^3)^{1/2}), and with that only k*(N) of the order (log log d_N)^{2/3}. (An earlier version claimed (log d_N)^{1/3}. For this R would have to be polynomial in exp(L k^3), for instance by a uniform bound for the trace at the length s/4, and the attempts at such a bound failed, see (F33). Found by referee Y.) A better transfer")
s = sub(s, "so the density exp(-H_M^{1/6}) of the flags is far larger than d_M^{-4}.",
"so the density of the flags, which should be of the order exp(-c H_M^2) (Lemma B.1 gives the upper bound exp(-H_M^{1/6})), is far larger than d_M^{-4}.")
s = sub(s, "Explicit are only the contraction factors for two histories with the SAME one-step maps, and those for differences of the Gaussian data. No statement compares different periods at the same bare coupling either. So the rate would have to be proved from the beginning.",
"Explicit are the contraction factors for two histories with the SAME one-step maps, the cutoff rate of the Gaussian covariance (`Dtail_bound` in `Extension/UV/FreeTail.lean`), and an abstract scheme for the stability of a flow with conditions at both ends (`Extension/UV/Tail.lean`; referee Y found no use of its final theorem elsewhere). What is missing is a rate for the one-step maps at finite N against their limits. Finite tori are compared with the infinite lattice in perturbation theory (`full` in `Integration/WilsonConditionalTaylorBulkLimit.lean`, a limit at every order, without a rate; `move` in `Further/PHYSICAL_PERIOD_LIMIT_F933/Paintings.lean`, the one-loop response of one step, with an exponential rate). A nonperturbative comparison of the densities of two periods at the same bare coupling I did not find. (An earlier version said that nothing at all is there. Corrected after referee Y.)")
wr("sec8.md", s)

# ---------------- section 7
s = rd("sec7.md").rstrip("\n")
s += """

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
"""
wr("sec7.md", s)
print("ok")
