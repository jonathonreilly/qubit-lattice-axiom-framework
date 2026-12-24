# Insert Section B.12 (uniqueness) and bring every other passage up to date.
def sub(p, pairs):
    s=open(p,encoding='utf-8').read()
    for old,new in pairs:
        assert s.count(old)==1, (p, s.count(old), old[:90])
        s=s.replace(old,new)
    open(p,'w',encoding='utf-8').write(s)
def cut(p, start, end, new):   # replace the text from start (inclusive) to end (exclusive)
    s=open(p,encoding='utf-8').read()
    assert s.count(start)==1, (p,'start',s.count(start)); i=s.index(start); j=s.index(end,i+len(start)); assert j>i
    open(p,'w',encoding='utf-8').write(s[:i]+new+s[j:])
b=open('work/scripts/b12.txt',encoding='utf-8').read().rstrip('\n')
def r(old,new):
    global b
    assert b.count(old)==1,(b.count(old),old[:80]); b=b.replace(old,new)
r("Then G_N(Y,z) has the law mu_N(Y; .) for uniform z, and it differs from G_inf(Y,z) for a set of z of measure d_TV(mu_N(Y; .), mu_inf(Y; .)).",
  "Then G_N(Y,z) has the law mu_N(Y; .) for uniform z, and it differs from G_inf(Y,z) at most on a set of z of measure d_TV(mu_N(Y; .), mu_inf(Y; .)).")
r("and for each of them the probability of the contrary is the left side of (B.12).",
  "and for each of them the probability of the contrary is at most the left side of (B.12).")
r("In other words, the history is drawn from its true law up to level M, and by the rules afterwards. By the estimate in B.9 (b), d_TV(P_N, P_N^[M]) <= e_M := sum_{m >= M} 2 |T_m| eps_m on X; e_M does not depend on N and tends to 0 for M -> infinity.",
  "In other words, the history is drawn from its true law up to level M, and by the rules afterwards. Given the history, the variables z have the same conditional law under P_N and P_N^[M]. So by the estimate in B.9 (b), d_TV(P_N, P_N^[M]) <= e_M := sum_{m >= M} 2 |T_m| eps_m on X; e_M does not depend on N and tends to 0 for M -> infinity.")
r("If inf_N M_i^sig(ks) > 0, then Lam_k is good, and","If M_i^sig(ks) is bounded from below by a positive number for all large N, then Lam_k is good, and")
r("The event U_m(e) != RR_m(u,zeta)(e) depends on the links and seeds near e, and it is the same event on all boxes.",
  "The event U_m(e) != RR_m(u,zeta)(e) depends on the links and seeds near e, and it is the same event on all boxes, because both fields are covariant under the central gauge transformations of B.9 (d).")
r("That the truncation costs little is (B.18), and this is where the idea of B.12 lies: two cutoffs are compared under the true law of one of them, on one space with a product measure, and there convergence in L^1 is enough.",
  "That the truncation costs little is (B.18). It is available because two cutoffs are compared under the true law of one of them, on one space with a product measure, where the densities converge in L^1.")
p='work/new/appB.md'
s=open(p,encoding='utf-8').read().rstrip('\n'); assert 'B.12' not in s
open(p,'w',encoding='utf-8').write(s+'\n'+b+'\n')
sub(p,[
 ("to a theory with a Hilbert space, a Hamiltonian, a unique vacuum and a mass gap of at least log(50/13)/(8s). By Corollary 8.3",
  "to a theory with a Hilbert space, a Hamiltonian, a unique vacuum and a mass gap of at least log(50/13)/(8s). By Corollary 9.1 in B.12, which uses one more part of the release, the whole sequence converges and no subsequence is needed. By Corollary 8.3"),
 ("its statements about continuum limits (they would matter for uniqueness, see the end of B.11)","its statements about continuum limits (one of them, (CONV), is used for uniqueness in B.12)"),
 ("the continuum limits are along subsequences and concern the blocked fields, and nothing is said about the bound state.",
  "the continuum limit concerns the blocked fields (it exists for the whole sequence of cutoffs by Corollary 9.1, given (CONV)), and nothing is said about the bound state."),
 ("in the sense of subsequences and given the theorem of the release:","given the theorem of the release, here in the sense of subsequences and in B.12 for the whole sequence of cutoffs:"),
 ("whose correlation functions converge at fixed volume, on periodic cubes; uniqueness (Remark 5).","whose correlation functions converge at fixed volume, on periodic cubes."),
])
cut(p,"5. *Uniqueness is OPEN.*","6. *Without the clause on the kernels.*",
"""5. *Uniqueness* of the limit is proved in B.12, from one more part of the release, the convergence of the blocked fields on the one periodic cube X. (Until round 13 this remark called it open.)
""")
sub('work/new/sec0.md',[
 ("along a subsequence of cutoffs the lattice theories converge to a theory with a Hilbert space,","the lattice theories converge (along subsequences of cutoffs, and by Theorem 9 for the whole sequence) to a theory with a Hilbert space,"),
 ("PROVED in Appendix B, Section B.11, from the same two inputs and one more clause of Theorem R, on the blocking kernels. This is node T4 of Route T for small s, for the blocked fields and in the sense of subsequences; the limits of the renormalised local fields and uniqueness of the limit are OPEN |",
  "PROVED FROM CITED THEOREM R in Appendix B, Section B.11: the same two inputs and one more clause of Theorem R, on the blocking kernels. This is node T4 of Route T for small s, for the blocked fields; the limits of the renormalised local fields are OPEN |\n| Theorem 9, Corollaries 9.1, 9.2 | From one cube to all boxes: if the blocked fields converge on ONE small periodic cube as the cutoff is removed, they converge on every untwisted torus and on every thin twisted torus, at the same bare couplings, and in the infinite base of the thin torus. So the continuum limit of Corollaries 8.2 to 8.4 is unique, and lim_N Phi exists at every fixed physical size: on these trajectories the crux is needed for one large cutoff only, not for a sequence | PROVED FROM CITED THEOREM R and (CONV), the convergence on one cube, which is part of the same release (Section B.12). It gives no bound for Phi |"),
 ("Corollary 8.4 PROVED from the same inputs and with the same restrictions as Corollaries 8.2, 8.3 |","Corollary 8.4 PROVED FROM CITED THEOREM R, with the same inputs and restrictions as Corollaries 8.2, 8.3 |"),
 ("The states without centre charge (one gluon is charged): a doubling step","The flip-even states without centre charge (one gluon is charged): a doubling step"),
 ("Theorem 4 is a criterion and holds for U(1) too; what fails there is its hypothesis at large beta, that is, Corollary 4.1.","Theorem 4 is a criterion and holds for U(1) too; what fails there is its hypothesis at large beta, that is, Corollary 4.1. Proposition 7.4 is a criterion as well; for weakly coupled U(1) its hypothesis Phi_+ <= 1/50 fails. Lemma B.10 and Theorem 9 are about convergence, not about a gap, and do not distinguish the groups."),
 ("Corollaries 8.2 to 8.4 pass to the continuum limit there, along a subsequence.","Corollaries 8.2 to 8.4 pass to the continuum limit there, and by Corollary 9.1 the limit is unique."),
 ("For the isotropic crux nothing weaker than before was found.","For the isotropic crux the only weakening is formal: on the trajectories of the release Phi has a limit at every fixed physical size, so the bound is needed for one sufficiently large cutoff instead of a sequence (Corollary 9.2). How to get the bound is as open as before."),
 ("CITED (external or from ./record, not rechecked by me), ARGUED","CITED (external or from ./record, not rechecked by me), PROVED FROM CITED THEOREM R (complete argument here, given that theorem and the remark on its source in Appendix B), ARGUED"),
])
sub('work/new/sec5.md',[
 ("For the trajectories of the release a continuum limit with a gap exists along a subsequence, for the blocked fields (Corollary 8.2 in Section B.11, with the size of the gap in Corollaries 8.3 and 8.4, PROVED from the same two inputs as Theorem 8, with one clause on the kernels that is part of Theorem R but is not used for Theorem 8); that the limit is unique is OPEN, and B.11 says what is missing.",
  "For the trajectories of the release a continuum limit with a gap exists for the blocked fields (Corollary 8.2 in Section B.11, with the size of the gap in Corollaries 8.3 and 8.4, PROVED from the same two inputs as Theorem 8, with one clause on the kernels that is part of Theorem R but is not used for Theorem 8). The limit is unique (Corollary 9.1 in Section B.12, which uses in addition that the blocked fields converge on the periodic cube, a part of the release)."),
])
cut('work/new/sec8.md',"- **(F33)** Uniqueness of the continuum limit in Corollary 8.2.","- **(F34)**",
"""- **(F33)** Uniqueness of the continuum limit in Corollary 8.2: CLOSED in round 14 by Section B.12. For the record, the attempts that failed before, all of which tried to bound the trace at a length t_0 < s uniformly in N: (i) one level at a time (the crude bounds for the density of U_M are far larger than the inverse of the error of the reverse rules); (ii) the softness of the kernels alone; (iii) the transfer operators of the limit (a part of the trace at length s could escape to infinite energy); (iv) comparing the periods s and s/2 at one bare coupling (the release gives the prices of the couplings only up to b_m^{-1/10}, which is not summable);
  (v) a mean reflection defect of thin slabs on X; (vi) the local rules on a smaller box (they give only lower bounds). What was missed: the bound is not needed. It is enough that the kernel at the distance s/4 is rarely much larger than g(x) g(c), and this follows from convergence in L^1 on a product space (Step 1 of the proof of Theorem 9).
""")
sub('work/new/sec9.md',[
 ("The continuum limit of Corollaries 8.2, 8.3 and 8.4 is a limit along a subsequence, for the blocked fields. It uses one more clause of the transcription (the blocking kernels of different N differ only in the couplings), which I read in the source. Uniqueness is open (Remark 5 in B.11), and so are rotation invariance and the connection with renormalised local fields.",
  "The continuum limit of Corollaries 8.2, 8.3 and 8.4 is one for the blocked fields. It uses one more clause of the transcription (the blocking kernels of different N differ only in the couplings), which I read in the source. Uniqueness (Theorem 9) uses in addition (CONV), the convergence on one periodic cube; the release states it for its own calendars, and for the ones used here I read it off the proof. Rotation invariance and the connection with renormalised local fields are open."),
 ("and Corollary 8.2 a continuum limit of the blocked fields; the limits of the renormalised local fields (part of T4) are open.","and Corollaries 8.2 and 9.1 a unique continuum limit of the blocked fields; the limits of the renormalised local fields (part of T4) are open."),
 (" (Worth doing besides: an independent check of Appendix B against the Lean source, best of all by a machine; and uniqueness of the continuum limit in Corollary 8.2, for which a comparison of two periods at the same bare coupling would be enough (ARGUED, Remark 5 in B.11).)",
  " (Worth doing besides: an independent check of Appendix B against the Lean source, best of all by a machine.)"),
])
print('ok')
