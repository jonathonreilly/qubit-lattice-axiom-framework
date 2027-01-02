def rep(p, pairs):
    s=open(p,encoding='utf-8').read()
    for old,new in pairs:
        c=s.count(old)
        assert c==1, (p,c,old[:90])
        s=s.replace(old,new)
    open(p,'w',encoding='utf-8').write(s)
rep('work/new/appB.md',[
("both have a gap, and by (5.7) they are close to each other on boxes of bounded size.",
 "both have a gap, and on boxes of bounded size each of them is close, by (5.7), to an explicit law P*. (P* contains the function W, which may depend on N. That the two limits are close to each other needs in addition that W converges, which should be part of the convergence of the data at level zero.)"),
("in place of \"the [F] span a dense subspace\". (ARGUED; pointed out by referee O.)",
 "in place of \"the [F] span a dense subspace\", and the same is true for Corollaries 8.3 and 8.4, whose proofs use only the numbers om(th(F)* . tau_t F). (ARGUED; pointed out by referee O.)"),
])
rep('work/new/sec0.md',[
("| Corollaries 8.2, 8.3 | A continuum limit with a mass gap for SU(2) on R^2 x T^2_{2s} with twist, for small s: along a subsequence of cutoffs the lattice theories converge to a theory with a Hilbert space, a Hamiltonian H >= 0, a unique vacuum, no spectrum in (0, log(50/13)/(8s)), and some spectrum above. The gap is known up to a factor that tends to 1 as the thin side 2s goes to 0: it is (1 + o(1)) pi/(2s) | PROVED in Appendix B, Section B.11, from the same two inputs. This is node T4 of Route T for small s, for the blocked fields and in the sense of subsequences; the limits of the renormalised local fields and uniqueness of the limit are OPEN |",
 "| Corollaries 8.2, 8.3 | A continuum limit with a mass gap for SU(2) on R^2 x T^2_{2s} with twist, for a thin torus that is small in physical units: along a subsequence of cutoffs the lattice theories converge to a theory with a Hilbert space, a Hamiltonian H >= 0, a unique vacuum, no spectrum in (0, log(50/13)/(8s)), and some spectrum above. The gap is known up to a factor that tends to 1 when the coupling at the thin scale goes to 0 (B -> infinity): it is (1 + o(1)) pi/(2s) | PROVED in Appendix B, Section B.11, from the same two inputs and one more clause of Theorem R, on the blocking kernels. This is node T4 of Route T for small s, for the blocked fields and in the sense of subsequences; the limits of the renormalised local fields and uniqueness of the limit are OPEN |\n| Proposition 7.4, Corollaries 7.6, 8.4 | The states without centre charge (one gluon is charged): a doubling step for the neutral sector alone, for every coupling, and with it the neutral gap (1 + o(1)) 2 pi/(2s), for all cutoffs and in the continuum limit. With Corollary 8.3 these are the two limits that Misumi (arXiv:2612.00849) conjectures for the continuum theory, L m_gap -> pi and L m_n -> 2 pi | Proposition 7.4 PROVED, elementary; Corollary 7.6 PROVED as an implication; Corollary 8.4 PROVED from the same inputs and with the same restrictions as Corollaries 8.2, 8.3 |"),
("Theorem 4 is a criterion and holds for U(1) too; what fails there is its hypothesis at large beta, that is, Corollary 4.1.",
 "Theorem 4 is a criterion and holds for U(1) too; what fails there is its hypothesis at large beta, that is, Corollary 4.1. Theorem 7 and everything that rests on it (Theorem 8 only delivers its hypotheses; Corollaries 7.1, 7.6 and 8.1 to 8.4) fail for U(1) at Step 2 (b) of Section 5.3, for the reason that stops Theorem 2: a twisted plane has no flat field, an untwisted one has a continuum of them, and the energies of the thin modes are not shifted away from 0."),
("Corollary 8.2 passes to the continuum limit there, along a subsequence.",
 "Corollaries 8.2 to 8.4 pass to the continuum limit there, along a subsequence."),
])
rep('work/new/sec9.md',[
("The continuum limit of Corollaries 8.2 and 8.3 is a limit along a subsequence, for the blocked fields.",
 "The continuum limit of Corollaries 8.2, 8.3 and 8.4 is a limit along a subsequence, for the blocked fields."),
("With Corollary 8.1 the ultraviolet part of the route is done for small s, given the release. What is left is the crux again, in the form of Section 5.4, item 6.",
 "Corollary 8.1 gives the ultraviolet input of the gap for small s, given the release, and Corollary 8.2 a continuum limit of the blocked fields; the limits of the renormalised local fields (part of T4) are open. What is left for large s is the crux again, in the form of Section 5.4, item 6."),
])
rep('work/new/sec5.md',[
("For the trajectories of the release a continuum limit with a gap exists along a subsequence, for the blocked fields (Corollary 8.2 in Section B.11,",
 "For the trajectories of the release a continuum limit with a gap exists along a subsequence, for the blocked fields (Corollary 8.2 in Section B.11, with the size of the gap in Corollaries 8.3 and 8.4,"),
])
rep('work/new/sec2.md',[
("He writes that no estimate uniform in n is claimed.",
 "He writes that no estimate uniform in n is claimed, and conjectures the limits of the full and of the centre-neutral gap in the continuum theory (Sections 5.5 and B.11 come back to this)."),
])
print('ok')
