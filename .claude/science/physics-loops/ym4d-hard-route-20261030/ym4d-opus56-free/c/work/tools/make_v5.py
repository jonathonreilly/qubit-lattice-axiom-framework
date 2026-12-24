# final assembly helper: updates the STATUS paragraph of attack.md for version 5
import sys
p=sys.argv[1]
s=open(p,encoding='utf-8').read()
i=s.index("STATUS (23 December 2026): no proof of the mass gap.")
j=s.index("## 0. RESULT IN BRIEF")
new="""STATUS (23 December 2026, version 5): no proof of the mass gap. Section 16 contains, written out in full and without unproved input:
(1) a volume-uniform gap for SU(2) lattice gauge theory in d = 4 with five of the six plaquette planes, and in d = 3 with all three planes, at arbitrarily weak coupling, provided the couplings are very unequal (Theorems A, 1, 2, 3);
(2) on the face beta_L = infinity, for every beta_M and every beta_T, a lower bound on the energy of all states with static charges (Theorem 4; the two-dimensional theorem behind it was found independently and earlier by D. Z. Liu, in greater generality);
(3) the same for charges on a frozen surface in the theory with arbitrary couplings, the isotropic one included, and what this says about the vacuum wave functional in three dimensions (Theorem 5, Proposition B.5; no information on confinement).
None of this reaches the gap of the isotropic theory at weak coupling. Fresh hostile referees (subagents) found no gap in the proofs; no human expert has read them.
Everything else in this file is a log of lines examined; candidate (A), the flux-branch argument (section 7) and the one-cube recursion (section 14) turned out to be on file already.

"""
s=s[:i]+new+s[j:]
open(p,'w',encoding='utf-8').write(s)
print("status updated")
