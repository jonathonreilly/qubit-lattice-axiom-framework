# one-time edit: version 7 texts (Theorem 6 with sharp constant, one limit state; referees 10, 11 done)
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
# --- appendix C, statement (c)
p='anchor3/s1.md'; s=rd(p)
s=sub(s,"The states on the tori with the other sides 2^m n_i, i ≠ μ, converge as m → ∞. Let χ(x) be",
        "The states on the tori with the other sides 2^m n_i, i ≠ μ, converge as m → ∞, on all bounded gauge invariant observables that are local up to winding around the direction μ. Let χ(x) be")
wr(p,s)
# --- brief section
p='brief_section.md'; s=rd(p)
i=s.index("- *Theorem 6 (one box gives confinement too).*"); j=s.index("**What it rests on.**")
s=s[:i]+"""- *Theorem 6 (one box gives confinement too).* If the box test of Theorem 1 holds for one box n, at any couplings, then the periodic states have one limit when all sides grow with bounded ratios (the same limit for every box that passes), and in it every rectangular T x R Wilson loop obeys |<W>| <= (50 eps(n))^(TR/(2 n_mu n_nu)). For the isotropic theory Phi(D) <= 1/100 at one size D is enough. It gives a string tension sigma >= 0.34/D^2 next to your gap m >= 0.69/D. So if your test holds at one fixed physical size along a sequence of cutoffs, both stay positive in physical units along that sequence.
  The record calls this step open and ties it to further unproved inequalities ((TUBE') in row 697, (TS-theta) in row 878), because the error made when the transverse sides are doubled is exp(-mass * side), far above exp(-sigma * area). The way out is to let the transverse sides grow like the area of the section of the torus parallel to the loop. The test also gives confinement at the temperatures 1/(2^k D), k >= 1, with the same sigma, and the same proof works, with the same constants, for SU(N) with loops in the defining representation. This does not make the test easier to verify. It says that the area law is not a second problem next to the gap. In the region of Theorem 3 it gives an area law in all coordinate planes.

"""+s[j:]
s=sub(s,"  I do not know whether the test holds there for large beta_T; a one-loop calculation suggests a gap (section 18).",
        "  I do not know whether the test holds at any point with beta_M and beta_T both large; a one-loop calculation at beta_T = infinity suggests a gap (section 18).")
wr(p,s)
# --- log
p='log18.md'; s=rd(p)
i=s.index("- **Version 5 to version 6: the area law from the box test (Theorem 6, Appendix C).**"); j=s.index("- **A gap on the face extends to finite beta_L (Theorem 7, Section 7.4).**")
s=s[:i]+"""- **Versions 6 and 7: the area law from the box test (Theorem 6, Appendix C).** The starting point was a remark in the record. Theorem F of `gap-crux-restate.md` (row 697) doubles the sides of the plane of the loop, and Lemma TD of `gap-crux-exercise2-max.md` (row 878) doubles a transverse side with an additive error, a thermal sum of size exp(-m * side). On tori with four equal sides this error is far above exp(-sigma * area). So the record makes the area law depend on (TUBE') or (TS-theta), both open, and says that the gap alone does not control the flux. But nobody needs equal sides: Wilson loops in the infinite volume can be read off along any sequence of boxes, if the limit state is unique, and the box test makes it unique.
  With transverse sides growing like the area of the section parallel to the loop, the error is as small as the bound one wants. The error itself is bounded by untwisted quantities (Lemma C.1 (d)), so no information on the twisted partition function is needed. The inequality between Wilson loops and the vortex free energy is that of Tomboulis and Yaffe (1985) and Kanazawa (arXiv:0808.3442, Theorem 1), proved again in Lemma C.5.
  Version 6 had a tension >= 0.0067/(n_mu n_nu), worse constants for SU(N), and a separate treatment of positive temperature. Its referee (work/referee10) found no error, but remarked that log Tr X^k is convex in k (so a factor 2 in Lemma C.1 (d) was unnecessary) and that other boxes are better. Following this up gave version 7: sigma = log(1/(50 eps))/(2 n_mu n_nu), the same at positive temperature and for other groups, by one induction over all boxes with sides 2^k n_0, 2^m n_1, 2^(k+m+1) n_i. The estimates of long boxes are now the steps 1 to 5 of Theorem 1 with some sides fixed (Lemma C.2). New is also that the limit state does not depend on the box that passes (Lemma C.6 (c)); version 6 did not say this, and the referee had pointed it out.
  Tests of version 7: `check_area_v3.py` (a program that knows only the box test and the Lemmas 1.2 (c) and 1.3 derives the best bounds for all long boxes; 17,384 comparisons with Lemmas C.2, C.3, C.6 and with the induction of C.4, five values of q, d = 3 and 4: all hold, most of them with equality to three digits; with three constants lowered by 3 to 10 per cent it fails, as it should); `area_test_v2.c` and `area_test_zn_v2.c` (exact transfer matrices on small three-dimensional tori for Z_2, Z_4, the non-abelian group Q_8, Z_3 and Z_5 with random couplings: Lemma C.1 in the new form, no violation; the partition functions computed in different directions agree to 10^(-14)); `check_interp.py` (the inequality (Cc) of Lemma C.6 on exact two-dimensional models with Z_2 and Z_3 spins, 3996 cases, no violation).
  Tests of version 6 that remain valid: `area_loop_q8.c` (Q_8 on the torus (2,2,1) by brute force over 8^9 configurations: the trace formula for the Wilson loop in Lemma C.5 holds to 3*10^(-10), the two bounds hold at ten sets of couplings, the largest ratio is 0.85), `area_test.c` (for Z_2 also Lemma C.5: no violation).
  Referees for Appendix C: @@REFEREE10@@ @@REFEREE12@@
"""+s[j:]
s=sub(s,"With transverse sides growing like the area","With transverse sides growing like the area")
wr(p,s)
p='tools/assemble.py'; s=rd(p)
s=sub(s,'("REFEREE8","REFEREE10","REFEREE11")','("REFEREE8","REFEREE10","REFEREE11","REFEREE12","REFEREE13")')
s=s.replace("anchor-gap-v6.md","anchor-gap-v7.md")
wr(p,s)
print("ok")
