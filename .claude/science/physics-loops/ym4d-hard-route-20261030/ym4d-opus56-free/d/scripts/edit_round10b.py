import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new):
    p=os.path.join(base,f); s=open(p).read()
    assert s.count(old)==1,(f,s.count(old),old[:80])
    open(p,'w').write(s.replace(old,new))

# ---------------- Section 0
F='sec0.md'
rep(F,"""if it holds for all large cutoffs | PROVED as an implication; its input (UV-tw) is OPEN |""",
"""if it holds for all large cutoffs | PROVED as an implication; its input (UV-tw) is what Theorem 7 delivers |
| Theorem 7, Corollary 7.1 | At one fixed (small) physical size: a gap on R^2 x T^2_s with twist, with constants that do not depend on the cutoff, for ALL base sizes. The only input is a description of the lattice theory on periodic cubes of two sizes, without twist and without a long direction ("cube data") | PROVED as an implication. Statement and main ideas are due to a draft in your record (row 2453, Theorem 1130), which had no check on file; proof and hypotheses are given here in a form of their own. That the public construction delivers the cube data is claimed in that draft and is CITED here; see Section 5.4 |""")
rep(F,"""the transverse lattice stays.
3. *New input""","""the transverse lattice stays. Corollary 7.1 passes in the two large directions, given the cube data; its thin size is small in physical units.
3. *New input""")
rep(F,"""For Route T, Proposition 5 replaces "T1 + T2" by a different, finite-volume input (Section 5 says what it saves and what it asks in addition). For the isotropic crux nothing weaker than before was found.""",
"""For Route T, Proposition 5 replaces "T1 + T2" by one inequality in finite volume, and Theorem 7 replaces that inequality by data on small periodic cubes, an ultraviolet input without twist and without a long direction. For the isotropic crux nothing weaker than before was found.""")

# ---------------- Section 8
F='sec8.md'
rep(F,"""- **(F18)** Theorem 2 with an explicit beta_0(n) of order log n, which would be a cutoff-uniform statement on the thin torus. It needs a multiscale analysis (Balaban's class of methods) on a twisted torus. Not attempted.""",
"""- **(F18)** Theorem 2 with an explicit beta_0(n) of order log n, which would be a cutoff-uniform statement on the thin torus. It needs a multiscale analysis (Balaban's class of methods). Theorem 7 shows that such an analysis on small periodic cubes is enough.""")
rep(F,"""and the Hessian of the action is at least (1 - C delta) L_0
  as long as a is small, <= delta, in a scale-invariant norm. So the measure is log-concave there, and the Brascamp-Lieb inequality would give Gaussian bounds for all n. Missing: (i) that the rest of configuration space has small total weight, which is the problem of large fields at every scale; (ii) covariance bounds for plaquettes without a loss n^{C delta}.""",
"""and one could hope that the Hessian of the action is at least (1 - C delta) L_0
  as long as a is small, <= delta, in a scale-invariant norm. Then the measure would be log-concave there, and the Brascamp-Lieb inequality would give Gaussian bounds for all n. I doubt this for typical rough fields: the terms with d a are controlled by a norm of the type BMO^{-1}, but the term with a commutator [a, a] needs a separate bound on a product of two fields, which is not a convex condition.
  Missing besides: (i) that the rest of configuration space has small total weight, which is the problem of large fields at every scale; (ii) covariance bounds for plaquettes without a loss n^{C delta}.""")
rep(F,"""Summing over all twists restores positivity and brings the periodic sector with its zero modes back. FAILED.""",
"""Summing over all twists restores positivity and brings the periodic sector with its zero modes back. There is also a simple reason why no doubling inequality can hold in the twisted directions: for small sizes the perturbative value of Phi there changes little from L to 2L, while a bound of the form C Phi^2 would force it down. FAILED.""")
rep(F,"""- **(F26)** Reading (UV-tw) off the October release: see Section 5. The release has an exact identity for the partition function, but on equal-sided periodic tori and with constants that may depend on the period.""",
"""- **(F26)** Reading (UV-tw) directly off the October release. It has an exact identity for the partition function, but on equal-sided periodic tori and with constants that may depend on the period. Theorem 7 is the way around this: it needs cubes of two fixed sizes only.""")

# ---------------- Section 9
F='sec9.md'
rep(F,"""6. **(UV-tw)** is open. The statement that extensivity violations come only from wrapping polymers is ARGUED. I read only definitions in the Lean release, not proofs.""",
"""6. **Theorem 7 is an implication.** Its hypotheses (cube data, above all the concentration (C) on the periodic cube) are claimed for the public construction by a draft of more than 50 000 lines in your record that nobody has checked; Section 5.4 says how far I looked. The constant B_0 is not computed. The thin side is small in physical units, so this gap says nothing about four large directions.""")
s=open(os.path.join(base,F)).read()
i=s.index("*If somebody continues from here,*")
s=s[:i]+"""*If somebody continues from here,* these are the concrete open inputs, in the order in which I would try them. None of them is easy.
- The cube data of Section 5.2 for the public construction: check Lemma 1094 and Lemma 1126 of the draft, and what stands behind them, against the release. With them Corollary 7.1 is a gap, uniform in the cutoff, with two large directions at one fixed physical size. It does not touch the crux.
- A bound for the charge density of the sheets, the static problem at the end of (F29). It would make Theorem 4 uniform in the longitudinal continuum limit at a small fixed ratio e^2/M^2, and so give a gap at one fixed physical size with the 12-plaquettes at weak, not infinitely weak, coupling. The area law of (F30) is a neighbouring question.
- The neutral half on the face at larger beta_34 (FACE-SG). For large beta_34 it has the same difficulty as the isotropic problem (F19), but the charged half is out of the way.
- A crude bound on the correlation length of the isotropic lattice theory, exp(c beta) with c inside the tolerance of Theorem T of the record (F7, F13). Theorem T has other open premises besides, among them the comparison of two cutoffs (A1). This is the weakest form of the crux that I know, and I have no idea how to prove it.
"""
open(os.path.join(base,F),'w').write(s)

# ---------------- Section 7
F='sec7.md'
s=open(os.path.join(base,F)).read().rstrip('\n')
s+="""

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
"""
open(os.path.join(base,F),'w').write(s)
print('ok')
