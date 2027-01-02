# writes build/fill.txt for version 7 (referees 12 and 13 still at work)
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
T={}
s=rd('build/fill.txt'); order=[]
for b in s.split("@@@")[1:]:
    k,v=b.split("\n",1); T[k.strip()]=v.strip("\n"); order.append(k.strip())
T["STATUS"]="""STATUS (23 December 2026, version 7): no proof of the mass gap. Section 16 contains, written out in full and without unproved input:
(1) a volume-uniform gap for SU(2) lattice gauge theory in d = 4 with five of the six plaquette planes, and in d = 3 with all three planes, at arbitrarily weak coupling, provided the couplings are very unequal (Theorems A, 1, 2, 3); and the statement that a box test passed on the face beta_L = infinity, at any beta_M and beta_T, gives a gap for all large finite beta_L (Theorem 7);
(2) on the face beta_L = infinity, for every beta_M and every beta_T, a lower bound on the energy of all states with static charges (Theorem 4; the two-dimensional theorem behind it was found independently and earlier by D. Z. Liu, in greater generality);
(3) the same for charges on a frozen surface in the theory with arbitrary couplings, the isotropic one included, and what this says about the vacuum wave functional in three dimensions (Theorem 5, Proposition B.5; no information on confinement);
(4) a proof that the box test at one size (Phi(D) <= 1/100 for the isotropic theory, or its general form in Theorem 1) gives an area law for Wilson loops together with the gap, with string tension at least 0.34/D^2, and confinement at the temperatures 1/(2^k D), k >= 1 (Theorem 6, Appendix C). The record lists this step as open. It does not make the test easier to verify.
None of this reaches the gap of the isotropic theory at weak coupling. Fresh hostile referees (subagents) read the proofs (what they found is in sections 0 and 18); no human expert has read them.
Everything else in this file is a log of lines examined; candidate (A), the flux-branch argument (section 7) and the one-cube recursion (section 14) turned out to be on file already."""
T["LABEL"]="PROVED (complete argument written here). The main text was read line by line by three fresh hostile referees (subagents) in its versions 1, 2 and in the final version, and by a fourth together with Theorem 7; Appendix A by one, Appendix B by three and by a fourth together with B.8, B.9 by a fifth, Appendix C by one in its first version. None found a gap, and all their points are taken in. The present form of Appendix C and the last changes in B.9 are with two further referees at the time of writing. No human expert has read any of it."
T["REFEREES"]="Fresh hostile referees (subagents) read every part: the main text four times (versions 1, 2, the final one, and once more together with Theorem 7), Appendix A once, Appendix B three times and a fourth time together with B.8, B.9 once, Appendix C once in its first version. None found a fatal error or a gap; all their minor points are taken in (list at the end of section 18). The present, shorter form of Appendix C and the last changes in B.9 are with two further referees at the time of writing."
T["REFEREE10"]="version 6 was read by a fresh referee (work/referee10). No fatal error, no gap; nine minor points, all taken in. Its own tests: the trace formulas of C.1 by brute force (Z_2 in d = 3 and 4, Q_8 in d = 3), a mechanical derivation of the bounds for long boxes, 2400 exactly solvable SU(2) loops (largest ratio of loop to bound 0.83), and attempts at a counterexample with Z_2 (in d = 4 the test passes only for beta below about 0.02, in d = 3 up to about 0.36, well inside the confining phase)."
T["REFEREE11"]="a fresh referee (work/referee11) re-derived Sections 1 to 7.4. Correct as written; two minor points, both taken in (one line on the choice of k_0 in 7.4; the wording of the open question in Section 9). It searched the text for every use of the seed data and of beta_T, and tested the lemmas with finite groups, SU(2) samples and an exact Z_2 analogue; no violation."
T["REFEREE12"]="Version 7 is with a fresh referee (work/referee12) at the time of writing."
T["REFEREE13"]="The changed steps of B.9 are with a further fresh referee (work/referee13) at the time of writing."
for k in ("REFEREE12","REFEREE13"):
    if k not in order: order.append(k)
wr('build/fill.txt',"This file holds the changing text for tools/assemble.py\n"+"".join("@@@%s\n%s\n"%(k,T[k]) for k in order))
p='log18.md'; s=rd(p)
a="  - My own scripts for Appendix B: `check_appB.py`"
assert s.count(a)==1
if "@@REFEREE13@@" not in s:
    s=s.replace(a,"  - After that report I changed steps (3) and (4) of the proof of Proposition B.5 and Consequence 1. @@REFEREE13@@\n"+a)
wr(p,s)
print(order)
