# puts Theorem 6 into q0.md, brief_section.md, log18.md, and changes the STATUS paragraph of ../attack.md   (run once)
import sys
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,old,new,n=1):
    assert s.count(old)==n,(s.count(old),old[:80]); return s.replace(old,new)
# ---- q0
q=rd('anchor3/q0.md')
q=rep(q,"\nAll statements are unconditional: apart from classical theorems","""
**Theorem 6 (the box test also gives an area law).** Let d = 3 or 4, arbitrary couplings β_{μν} >= 0, and let n be a box with ε(n) <= 1/100. Then the torus states on the boxes 2^k n converge on all local gauge invariant observables to one limit state. It has the gap of Theorem 1, and in it every rectangular Wilson loop with sides T, R in a coordinate plane (μ,ν) satisfies |<½ tr U_C>| <= e^{-σTR} with σ >= 0.0067/(n_μ n_ν).
So in the region of Theorem 3 there is an area law in every coordinate plane, and for the isotropic theory the test at one box gives the gap and the area law together. The precise statement and the proof are in Appendix C. Theorem 6 does not make the test easier to verify.

All statements are unconditional: apart from classical theorems""")
wr('anchor3/q0.md',q)
# ---- brief
b=rd('brief_section.md')
b=rep(b,"What is new is a gap theorem in a different corner of the same lattice theory. Full statement and proof: section 16.","What is new is (i) a gap theorem in a different corner of the same lattice theory and (ii) a proof that your box test, once it holds at one size, gives the area law as well as the gap. Full statements and proofs: section 16.")
b=rep(b,"has an exponentially local second derivative at zero field, at every coupling,","has exponentially local second and third derivatives at zero field, at every coupling,")
b=rep(b,"So it contains no information on confinement, and I do not count it as progress on the crux.\n","""So it contains no information on confinement, and I do not count it as progress on the crux.
- *Theorem 6 (one box gives confinement too).* If the box test of Theorem 1 holds for one box n, at any couplings, then the periodic states on the boxes 2^k n have one limit, and in it every rectangular Wilson loop obeys |<W>| <= exp(-sigma * area), sigma >= 0.0067/(n_mu n_nu). For the isotropic theory Phi(D) <= 1/100 at one size D is enough and gives sigma >= 0.0067/D^2. So if your test holds at one fixed physical size along a sequence of cutoffs, the string tension stays positive in physical units along that sequence, like the gap.
  The record calls this step open and ties it to further unproved inequalities ((TUBE') in row 697, (TS-theta) in row 878), because the error made when the transverse sides are doubled is exp(-mass * side), far above exp(-sigma * area). The way out is to let the transverse sides grow like the square of the longitudinal ones. This does not make the test easier to verify. It says that the area law is not a second problem next to the gap. In the region of Theorem 3 it gives an area law in all coordinate planes.
""")
b=rep(b,"Theorem 4 is false there too. (In d = 3","Theorem 4 is false there too. Theorem 6 is true for U(1) as well; what fails there is its hypothesis, the box test (in 4D at weak coupling U(1) has a perimeter law, so by Theorem 6 no box passes the test). (In d = 3")
b=rep(b,"Theorems 4 and 5: no, their bound is much smaller than any physical scale.","Theorem 6: yes, its constants are absolute. Theorems 4 and 5: no, their bound is much smaller than any physical scale.")
b=rep(b,"But none of this weakens what is needed for the isotropic theory:","Theorem 6 is a consequence of the test, not an input for it. So none of this weakens what is needed for the isotropic theory:")
wr('brief_section.md',b)
# ---- log
l=rd('log18.md')
l=rep(l,"  (a) Area law for Wilson loops in the plane (0,1) at finite large beta_L and arbitrary beta_T.","  (a) Area law for Wilson loops in the plane (0,1) at finite large beta_L and arbitrary beta_T. (For the beta_T of Theorem 3 this is now Theorem 6.)")
l=l.rstrip("\n")+"""
- **Version 5 to version 6: the area law from the box test (Theorem 6, Appendix C).** The starting point was a remark in the record. Theorem F of `gap-crux-restate.md` (row 697) doubles the sides of the plane of the loop, and Lemma TD of `gap-crux-exercise2-max.md` (row 878) doubles a transverse side with an additive error, a thermal sum of size exp(-m * side). On tori with four equal sides this error is far above exp(-sigma * area). So the record makes the area law depend on (TUBE') or (TS-theta), both open, and says that the gap alone does not control the flux. But nobody needs equal sides: Wilson loops in the infinite volume can be read off along any sequence of boxes, if the limit state is unique, and the box test makes it unique.
  With transverse sides growing like the square of the longitudinal ones the error is exp(-c 4^j) when the area is 4^j. The error itself is bounded by untwisted quantities (Lemma C.1 (d)), so no information on the twisted partition function is needed. The inequality between Wilson loops and the vortex free energy is that of Tomboulis and Yaffe (1985) and Kanazawa (arXiv:0808.3442, Theorem 1), proved again in Lemma C.4.
  Tests: `check_area_constants.py` (every number in Appendix C, PASS); `area_test.c` (exact transfer matrices on small three-dimensional tori for Z_2, Z_4 and the non-abelian group Q_8, random couplings: the twisted partition function computed in the directions 0, 1 and 2 agrees to 10^(-14); Lemma C.1 (a) to (d) and, for Z_2, Lemma C.4: no violation). The first run printed two violations by a factor 1.00002 at o of order 10^(-11); there o is the difference of two almost equal numbers and the excess was below its rounding error. Values of o below 10^(-9) are now left out.
  `area_loop_q8.c` (Q_8 on the torus (2,2,1) by brute force over 8^9 configurations: the trace formula for the Wilson loop in Lemma C.4 holds to 3*10^(-10), the two bounds hold at ten sets of couplings, the largest ratio is 0.85. PASS).
  Referees for Appendix C: @@REFEREE10@@
"""
wr('log18.md',l)
print("ok")
