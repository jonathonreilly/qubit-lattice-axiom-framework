# wording in Appendix A; log and brief sections. usage: fix5.py anchor3 log18.md brief_section.md ../attack.md
import sys
D,L,B,A=sys.argv[1:5]
def rep(p,pairs):
    s=open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:100])
        s=s.replace(a,b)
    open(p,"w",encoding="utf-8").write(s)
rep(D+"/q8.md",[
("In the other eleven terms j_e always stands for the coefficient j_e(...) of the block of the partition that contains the summation index e, with the matrices of that block; these are different functions of the spins, but all have |j_e| <= β, and all bounds are taken inside the expectation.",
 "In the other eleven terms the letter j_e stands for the coefficient j_e(...) of the block that is summed over e, with the matrices of that block. These are different functions of the spins, but all satisfy |j_e| <= β, and the bounds are taken inside the expectation."),
])
rep(L,[
("  - First hostile referee (fresh agent, version 1): no fatal error, no gap, ten minor points. Second hostile referee (fresh agent, version 2): no fatal error, no gap, eleven minor points. All taken into version 3.",
 "  - First hostile referee (fresh agent, version 1): no fatal error, no gap, ten minor points. Second hostile referee (fresh agent, version 2): no fatal error, no gap, eleven minor points. Third hostile referee (fresh agent, Appendix A only): no fatal error, no gap, seven minor points; it re-derived every step and tested the identities of Lemma A.4, Proposition A.5 and (A.3) to (A.5) numerically with its own scripts (work/referee3/scratch).\n"
 "    All 28 points are taken into the present text. The third referee adds that because the conclusion is so strong it would like a second expert to read Lemma A.4 and steps (iii), (v), (vi) of Proposition A.5, although it has no specific objection. I agree.\n"
 "  - After the third report I read the whole text once more, Sections 0 to 9 and Appendix A, recomputing every constant by hand. One change: the lower bound quoted for the size of K was wrong (10^58 instead of 10^52; `size_of_K.py`). It is a comment and enters no proof."),
("None of them contains Theorem 3 as far as I can see. The nLab status note of 30 November 2026 also says that the mass gap is open.",
 "None of them contains Theorem 3 as far as I can see. The nLab status note of 30 November 2026 also says that the mass gap is open.\n"
 "- **Credit found late.** That the moduli and the bonds in Wolff's representation of the O(3) model are associated, and the comparison with pinned spins, is due to Campbell and Chayes (J. Phys. A 31 (1998) L255); I read that letter and credit it in Appendix A. M. Campbell (Commun. Math. Phys. 218 (2001) 99) proves, according to its abstract, that bond energies of O(N) ferromagnets are positively correlated; I could not read the paper. That is a sign, not the upper bound of Lemma A.2, and it is not used. B. Lees, arXiv:2205.12928, on Griffiths inequalities for O(N) spins, was withdrawn by its author in March 2026 and is not used either."),
("The twist estimates in Appendix A use the bare coupling at every scale and do not give that.",
 "The twist estimates in Appendix A use the bare coupling at every scale and do not give that.\n"
 "- **What would make Theorem 3 uniform (ARGUED).** Let b(l) be the twist stiffness of the O(4) model at length l: b = beta at the lattice scale, b of order 1 at r(beta). Scale by scale, the second order effect of the gauge noise in a region of side r is of order (r^2/beta_L)^2 times the sum over l of (l/r)^2 b(l)^2. So short distances are harmless, and only the lengths within a power of beta of r(beta) matter. Any bound b(l) <= C (r/l)^(1-epsilon), uniform in beta, would do; the expected value is (1/pi) log(r/l).\n"
 "  Soft arguments do not reach it. The spectral representation of the current gives the exponent 2. The infrared bound together with the gap gives, uniformly in beta, mean square magnetisation at length l at most C(1+log(r/l))/beta, but this controls the spin two-point function and not the current, whose size it underestimates by a power of beta. The proof would have to change too: the Lieb-Thirring step in 6.1 moves all the noise of one row to a single time, and that is what makes the short distance part visible."),
])
rep(B,[
("K absolute, and the same interval of beta_T. So there is a full neighbourhood of the solvable limit, and in 4D five of the six planes (in 3D all three)\n  may be coupled as weakly as one likes, provided the couplings are very unequal.",
 "K absolute, and the same interval of beta_T. For each beta_M this contains all 0 < 1/beta_L < delta, 0 <= beta_T < delta with some delta > 0. In 4D five of the six planes (in 3D all three)\n  may be coupled as weakly as one likes, provided the couplings are very unequal."),
("The two hard steps (twist estimate, clusters) are OpenAI's, from their O(n) paper; I re-derived them line by line and wrote them out for tori.\n  The step from there to the box test is mine and short: in the O(4) model the covariance of two bond energies is at most 12 times a sum of two spin two-point functions (Lemma A.2).",
 "The two hard steps (twist estimate, clusters) are OpenAI's, from their O(n) paper, the second one building on Campbell and Chayes (1998); I re-derived them line by line and wrote them out for tori.\n  The step from there to the box test is short: in the O(4) model the covariance of two bond energies is at most 12 times a sum of two spin two-point functions (Lemma A.2, from O(4) invariance and an inequality of Dunlop, 1976). I did not find this bound in the literature."),
("No result of an unrefereed paper is used on trust.",
 "No result of an unrefereed paper is used on trust. Three fresh hostile referees (subagents; versions 1 and 2 of the main text, and Appendix A) found no fatal error and no gap; their 28 minor points are all taken in. No human expert has read it, and only the algebra of the doubling step is checked in Lean."),
("2. *Fixed physical size, constants independent of the cutoff.* Theorem 2: yes, as the longitudinal cutoff goes to zero, with r(beta_M) as the physical length. (That r(beta) is of the order of the correlation length is known only through OpenAI's O(4) paper.) Theorem 3: only up to powers of log(cutoff).",
 "2. *Fixed physical size, constants independent of the cutoff.* Theorem 2: yes, as the longitudinal cutoff goes to zero, with r(beta_M) as the unit of length (a finite-volume definition of the scale; that it is of the order of the correlation length is known only through OpenAI's O(4) paper). Theorem 3: only up to powers of log(cutoff)."),
])
rep(A,[
("STATUS (23 December 2026): no proof of the mass gap. One theorem written out in full, section 16: a volume-uniform gap for SU(2) lattice gauge theory in d = 4 with five of the six\nplaquette planes, and in d = 3 with all three planes, at arbitrarily weak coupling, provided the couplings are very unequal. Until today it was conditional on a posted, unrefereed theorem on the\ntwo-dimensional O(4) model; Appendix A now proves what is needed from it, so the theorem is unconditional. It does not reach the isotropic theory. Refereeing in progress.",
 "STATUS (23 December 2026, final for this session): no proof of the mass gap. One theorem written out in full, section 16: a volume-uniform gap for SU(2) lattice gauge theory in d = 4 with five of the six\nplaquette planes, and in d = 3 with all three planes, at arbitrarily weak coupling, provided the couplings are very unequal. Until today it was conditional on a posted, unrefereed theorem on the\ntwo-dimensional O(4) model; Appendix A now proves what is needed from it, so the theorem is unconditional. It does not reach the isotropic theory. Three fresh hostile referees (subagents) found no gap; no human expert has read it."),
])
print("ok")
