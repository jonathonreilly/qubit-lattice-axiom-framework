# brings q0, q1, brief_section, log18, fill.txt, assemble.py in line with version 8 of Appendix C (run once; backup in backup/before-v8)
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(p,pairs):
    s=rd(p)
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:90])
        s=s.replace(a,b)
    wr(p,s)
rep('anchor3/s1.md',[("The Lemma 1.3 and (Cc) are used only for i, j >= 1.","Lemma 1.3 and (Cc) are used only for i, j >= 1.")])
rep('anchor3/q0.md',[
 ("The test also gives confinement at the temperatures 1/(2^k n_μ), k >= 1, with the same σ. Theorem 1 and Theorem 6 hold",
  "Up to a factor 3 the bound holds on the tori N = 2^kn themselves, k >= 1, for T <= N_μ/2 and R <= N_ν/2, and there a twist by -1 in the plane (μ,ν) (a centre vortex) costs a free energy of at most 0.03e^{-σN_μN_ν}. The test also gives confinement at the temperatures 1/(2^k n_μ), k >= 1, with the same σ. Theorem 1 and Theorem 6 hold")])
rep('anchor3/q1.md',[
 ("*Some box 2^kn passes the test ε <= 1/100 if and only if r(2^kn) → 0 as k → ∞.",
  "(These are known objects in the theory of first order transitions. There the limit of e^{r(N)} is the number of stable phases, and N(L) := [Z(L)^{2^d}/Z(2L)]^{1/(2^d-1)}, Z(L) the partition function of the periodic cube of side L, is its finite volume approximation; see Borgs, Kotecký and Miracle-Solé, Finite-size scaling for Potts models, 1990, equations (5) and (25), who use it to locate the transition. So the function Φ(D) = 16 log Z(D) - log Z(2D) of C.0 is 15 log N(D).)\n"
  "*Some box 2^kn passes the test ε <= 1/100 if and only if r(2^kn) → 0 as k → ∞.")])
rep('brief_section.md',[
 ("obeys |<W>| <= (50 eps(n))^(TR/(2 n_mu n_nu)). For the isotropic theory Phi(D) <= 1/100 at one size D is enough.",
  "obeys |<W>| <= (50 eps(n))^(TR/(2 n_mu n_nu)). Up to a factor 3 the same bound holds in finite volume, on the tori 2^k n themselves, and there a centre twist (a vortex) costs a free energy of at most 0.03 exp(-sigma * area). For the isotropic theory Phi(D) <= 1/100 at one size D is enough."),
 ("The way out is to let the transverse sides grow like the area of the section of the torus parallel to the loop.",
  "The way out is the order of the doublings: first the transverse sides, while the plane section parallel to the loop is still small, then the two sides of that section, which costs no additive error. So the statement for which (TUBE') was introduced, the area decay of the odd flux weight on dyadic tori with four equal sides ((FLUX-4) in the same file), follows from your box test alone."),
 ("In the region of Theorem 3 it gives an area law in all coordinate planes.",
  "In the region of Theorem 3 it gives an area law in all coordinate planes.\n  (Your function is known in another context: Phi(D) = 15 log N(D), where N(D) is the finite volume number of phases of Borgs, Kotecky and Miracle-Sole, 1990. The test says that this number is 1 up to 0.07 per cent. They use it to locate first order transitions.)"),
])
s=rd('log18.md')
a="  Referees for Appendix C: @@REFEREE10@@ @@REFEREE12@@\n"
assert s.count(a)==1
s=s.replace(a,
"""  Referees for Appendix C: @@REFEREE10@@ @@REFEREE12@@
- **Version 8: the area law on tori with equal sides.** Version 7 said in a remark that with four equal sides the area law would be lost, and that the vortex free energy on such tori was not controlled. The referee of version 7 (work/referee12) found that this is wrong, in the good direction: from a box with short plane sides and long transverse sides, for which the bound is known, one gets to equal sides by doubling the two plane directions only, and these doublings have no additive error. This is now Step 2 in the proof of Proposition C.4. It gives the bound o <= 0.01 exp(-sigma * area) on all boxes with sides 2^k n_0, 2^m n_1, 2^p n_i, max(k,m) <= p <= k+m+1, and with it the finite volume statements in Theorem 6 (b).
  So the statement (FLUX-4) of `gap-crux-restate.md` for dyadic tori, for which that file needs (TUBE') and a bounded doubling defect, follows from the box test alone. The separate treatment of long boxes in the infinite volume limit ((b3) in version 7) is gone, and (c) now holds for all shapes with bounded ratios of the other sides. Also taken in: the other four points of the referee (shape of the spatial torus in (c); one missing use of (Cb) and "for large k" in C.6 (c); a wrong "of the order of" in C.0; a heuristic remark, which had already been replaced by an exact example).
  Tests: `check_area_v4.py` replays the proof of C.4 for all k, m <= 40, all p and six values of q (814,236 checks, no violation; the largest correction is 0.0804, as in the text) and derives the claim independently from the lemma rules alone (3,592 boxes, d = 3 with exponents up to 14, d = 4 up to 8, all derived; with a weaker input the control run fails). `check_remark16.py`: Remark 1.6 and the example in C.0 on exactly solvable models (two-dimensional SU(2) theory, Ising model on tori), 181 cases, no violation (a first run flagged one case, which was an underflow of eps below 10^(-308); repeated with logarithms).
  @@REFEREE14@@
""")
b="- **Versions 6 and 7: the area law from the box test (Theorem 6, Appendix C).**"
assert s.count(b)==1
s=s.replace(b,
"""  (k) A third attempt at a uniform Theorem 3, through another choice of the length scale. For a cell of side j with pinned boundary values let b(j) be the largest response to an affine twist, over all boundary values. Releasing boundary values can only lower the response (law of total variance), so b(2j) <= b(j) exactly. Let l(beta) be the least l with b(j) <= (l/j)^delta for all j <= l; it is finite by Proposition B.3. With l(beta) as the unit of length there is no jump below it, by definition. This would settle the question of entries (g) and (j).
  But it is not enough. The cost of one elementary flux (alpha_Y in (3.2)) is a sum over all scales, of order log(cutoff)^2, and the proof needs that it is the same for all twists and all boxes used, up to an error that does not grow with the cutoff. What the far environment does by rotations is controlled by b(j), for all boundary values, once b(j) is small. Other changes of the environment are not: one needs that the law of the spins near the flux, given the spins at the distance l, changes at most by a bounded factor, also for boundary values that are rough at all shorter scales. I know no soft argument for this. Cheaper improvements (the three lines theorem in place of Taylor's formula in Corollary 3.7, energy denominators in 6.2) only lower the exponent 10. Not written out.
"""+b)
wr('log18.md',s)
rep('build/fill.txt',[
 ("STATUS (23 December 2026, version 7)","STATUS (23 December 2026, version 8)"),
 ("with string tension at least 0.34/D^2, and confinement at the temperatures 1/(2^k D), k >= 1 (Theorem 6, Appendix C).","with string tension at least 0.34/D^2, in infinite volume and on the tori of side 2^k D, and confinement at the temperatures 1/(2^k D), k >= 1 (Theorem 6, Appendix C)."),
 ("Appendix B by three and by a fourth together with B.8, B.9 by a fifth, Appendix C by one in its first version. None found a gap, and all their points are taken in. The present form of Appendix C and the last changes in B.9 are with two further referees at the time of writing. No human expert has read any of it.",
  "Appendix B by three and by a fourth together with B.8, B.9 by two, Appendix C by two (versions 6 and 7). None found a fatal error or a gap, and all their points are taken in. The step added to Appendix C after that (version 8, Step 2 of C.4) is with a further referee at the time of writing. No human expert has read any of it."),
 ("Appendix B three times and a fourth time together with B.8, B.9 once, Appendix C once in its first version. None found a fatal error or a gap; all their minor points are taken in (list at the end of section 18). The present, shorter form of Appendix C and the last changes in B.9 are with two further referees at the time of writing.",
  "Appendix B three times and a fourth time together with B.8, B.9 twice, Appendix C twice (versions 6 and 7). None found a fatal error or a gap; all their minor points are taken in (list at the end of section 18). The step added to Appendix C after that (version 8) is with a further referee at the time of writing."),
 ("Version 7 is with a fresh referee (work/referee12) at the time of writing.",
  "Version 7 was read by another fresh referee (work/referee12): proved as written, no fatal error, no gap, five minor points. Its own tests: the lemma rules closed mechanically over all boxes, a replay of the proof up to k, m = 40 (2.8 million checks), the trace formulas against brute force (Z_2, Z_3, Z_4 in d = 3, Z_2 in d = 4, Q_8 for the order of the factors), about 28,000 cases of (Cc) and 27,000 of C.6 (a), and an attempt to violate the bounds with Griffiths lower bounds for Z_2 (no violation; the largest log-ratio per unit area was -0.66)."),
])
s=rd('build/fill.txt').rstrip("\n")+"\n@@@REFEREE14\nVersion 8 is with a fresh referee (work/referee14) at the time of writing.\n"
wr('build/fill.txt',s)
rep('tools/assemble.py',[('"REFEREE12","REFEREE13"','"REFEREE12","REFEREE13","REFEREE14"'),("anchor-gap-v7.md',\"\".join","anchor-gap-v8.md',\"\".join"),('"anchor-gap-v7.md",T["LABEL"]','"anchor-gap-v8.md",T["LABEL"]')])
print("ok")
