# Section B.14 (new version), the remark on a growing base in Section 5.3, cross-references. Run once, from the base folder.
import io
def rd(p): return io.open(p,encoding='utf-8').read()
def wr(p,t): io.open(p,'w',encoding='utf-8').write(t)
def edit(path, pairs):
    t=rd(path)
    for i,(a,b) in enumerate(pairs):
        n=t.count(a)
        assert n==1, (path,i,n,a[:90])
        t=t.replace(a,b)
    wr(path,t)
S0='work/new/sec0.md'; A='work/new/appB.md'; S5='work/new/sec5.md'; S8='work/new/sec8.md'; S9='work/new/sec9.md'
sec=rd('work/scripts/b14v2.txt')
for a,b in [
 ("|D^a(e,e') - A^a(e,e')| <= C wt(e) wt'(e') s^{-5} log s,   |A^a(e,e')| <= C wt(e) wt'(e') s^{-4}.",
  "|D^a(e,e') - A^a(e,e')| <= C wt(e) wt'(e') s^{-5} log s,   |A^a(e,e')| <= C wt(e) wt'(e') s^{-4},"),
 (" So by (c) the covariance changes by at most", "\n where wt'(e') = (1 + |e' - x'|)^{p_0}. So by (c) the covariance changes by at most"),
 ("consists of 4^{i+1} squares Q of side ks/2.", "consists of 4^{i+1} squares R of side ks/2."),
 ("E_{Lam_i}[prod_Q X_0^{(Q)}]. Z_i times", "E_{Lam_i}[prod_R X_0^{(R)}]. Z_i times"),
 ("(E_Lam[prod_Q X_0^{(Q)}])^{1/4} with the four squares Q of Lam.", "(E_Lam[prod_R X_0^{(R)}])^{1/4} with the four squares R of Lam."),
 ("So the second limit in Misumi's conjecture (B.11), L m_n -> 2 pi, holds for the states that tr F^2 creates.",
  "This is the second limit in Misumi's conjecture (B.11), L m_n -> 2 pi, for the field tr F^2 itself."),
 ("5. *Checks* (scripts `work/scripts/check_two_point.js`, `work/scripts/check_claim2.js`). FF(t) s^8 T e^{pi T} for s = 8, 16, 32 and T = 1, 2, 4, 8 lies between 0.67 and 10.9 and settles near 8.8, 1.32, 0.73, 0.67 for the four values of T.",
  "5. *Checks* (script `work/scripts/check_two_point.js`). FF(t) s^8 T e^{pi T} is 9.12, 1.34, 0.741, 0.673 for s = 16 and T = 1, 2, 4, 8, and 8.79, 1.32, 0.735 for s = 32 and T = 1, 2, 4."),
 ("the quotient of the covariance and FF(t) is 1 + O(1/s): 1.02, 1.005, 1.001 for s = 8, 16, 32 at T >= 2.",
  "the quotient of the covariance and FF(t) tends to 1: it is 1.02, 1.005, 1.001 for s = 8, 16, 32 at T = 2 and T = 4."),
]:
    n=sec.count(a); assert n==1,(n,a[:80]); sec=sec.replace(a,b)
t=rd(A); assert "### B.14" not in t
t=t.rstrip("\n")+"\n"+sec.rstrip("\n")+"\n"
wr(A,t)
edit(A,[
("(This sentence is used only in B.11 to B.13.)","(This sentence is used only in B.11 to B.14.)"),
("and its bounds for local fields, (FB), in B.13)","its bounds for local fields, (FB), in B.13; and its formula for insertions, (INS), in B.14)"),
("Their limits, along subsequences, are the subject of B.13.)","Their limits, along subsequences, are the subject of B.13 and B.14.)"),
("uniqueness and nontriviality of the limits of the renormalised local fields (B.13).","uniqueness of the limits of the renormalised local fields (B.13, B.14)."),
("(HH^ is not C Om, by Corollary 8.2 (d); but this comes from the blocked fields.) See (F35) in Section 8.","(HH^ is not C Om, by Corollary 8.2 (d); but this comes from the blocked fields.) For tr F^2 this is shown in B.14. See (F35) in Section 8 for the question of uniqueness."),
])
rem="""**Remark (a growing base; PROVED, used only in B.14).** (5.7), (5.10) and the bound Z^{11}(Lam) <= e^{-c L^2} Z^{10}(Lam) hold for all integers 2 <= k <= L^{1/4}, with constants c, C that do not depend on k. Moreover the law of u = u(U, xi) on Lam with the twist (1,0) differs from the trial law of Step 2 (c) by at most s^C B^{-1/4} in total variation.
*Proof.* The proof is the same. The volumes are at most 4 k^2 s^4 <= s^5, and powers of k are absorbed in s^C. These are the places where something changes.
 - *Step 2 (a).* The first sum over the grid is v h_0 + O(k^2 s^{-1} log s). In the second one v times the sum of the heat kernels is at most C k^2 s^4 a^{-2} e^{-c s^2/a} + e^{-cs} for 1 <= a <= s^2, and at most C (1 + k^2 s^2/a) for a >= s^2; so its error is O(log s + k^2), and in (b) log Z*(Lam) = b_X v + O(L + k^2). The bound L_0 >= c s^{-2} comes from the thin plane and does not change. The errors o(1) in the first formula of (5.3) and in (c) are at most s^C B^{-1/2} + e^{-s}; this gives the last statement, with (5.7).
 - *Step 2 (f).* tau gets the factor k. Then P*(G^c) <= e^{-s} remains true.
 - *Step 3.* In the comparison of C_1 and C_0 there are now up to C k^2 momenta with |q| < C/s, each with the weight 1/v; their contribution is still O(s^{-2}).
 - *Step 4.* For the boxes and cross-sections that occur in Step 5 |log Z(Lam) - (c_X + b_X) v| <= C L k^2 and M_i(s) <= e^{C L k^2}.
 - *Step 5.* The factors B^C that come from (5.2) become e^{C L k^2}. They multiply e^{-L^2/16}, and k^2 <= L^{1/2}. A field with the twist (1,1) has a plaquette with |1 - u_p| >= c (ks)^{-2}, which is larger than tau. []

"""
t=rd(S5)
a="*Checks.* The identity (5.5), the determinant v ta^2"
assert t.count(a)==1
t=t.replace(a,rem+a)
b="Theorem 10 in Section B.13 treats the renormalised local fields, along subsequences."
assert t.count(b)==1
t=t.replace(b,b+" Theorem 11 in Section B.14 finds the two-point function of tr F^2 at distances of the order s, and with it the energy of the lightest state that this field creates.")
wr(S5,t)
edit(S0,[
("NOT shown: that the limits do not depend on the subsequence, and that these fields are not constants |",
 "NOT shown: that the limits do not depend on the subsequence |\n| Theorem 11 | The two-point function of tr F^2 on the thin twisted torus: at distances between s and Ks it is, uniformly in the cutoff, that of three free gluons whose momenta are shifted by the twist, up to a factor that tends to 1 for B -> infinity. So the limit field is not a constant, and the lightest state that it creates has the energy (1 + o(1)) 2 pi/(2s) | PROVED FROM CITED THEOREM R, with the inputs of Theorem 10 and one more, (INS): the formula of the release for the conditional mean of a product of local fields, given the field at level zero (Section B.14). It is needed for calendars that start at stage 7, which the general lemmas of the release allow but its final theorem does not use |"),
("Corollaries 7.1, 7.6 and 8.1 to 8.4, and Theorem 10) fail for U(1)","Corollaries 7.1, 7.6 and 8.1 to 8.4, and Theorems 10 and 11) fail for U(1)"),
])
edit(S9,[
("Theorem 10 gives limits along subsequences only, and it does not show that the limit fields are not constants. Rotation invariance is open.",
 "Theorem 10 gives limits along subsequences only. Theorem 11 on the two-point function of tr F^2 uses (INS), the exact formula for insertions at level zero. This is the longest single piece of transcription in this file, and it relies on the general lemmas of the release for calendars that start at stage 7, which its final theorem does not use. Rotation invariance is open."),
("and Theorem 10 limits of the local fields along subsequences. (Side questions, see (F35): whether the latter are unique and not constants.)",
 "Theorem 10 limits of the local fields along subsequences, and Theorem 11 the two-point function of tr F^2 at the scale s. (A side question, see (F35): whether the limits of the local fields are unique.)"),
])
t=rd(S8)
i=t.index("- **(F35)**"); j=t.index("  *Nontriviality.*",i)
k=t.find("\n- **(F",j)
tail="" if k<0 else t[k:]
head=t[:i]+t[i:j].replace("- **(F35)** Uniqueness and nontriviality of the local fields in Theorem 10 (NOT CARRIED OUT; both are ultraviolet questions and say nothing about the gap).",
 "- **(F35)** Uniqueness of the local fields in Theorem 10 (NOT CARRIED OUT; an ultraviolet question that says nothing about the gap).")
assert "Uniqueness of the local fields in Theorem 10 (NOT CARRIED OUT" in head
new="""  *Nontriviality* was the second half of this entry until round 15; for tr F^2 it is now Theorem 11. What I had missed: I took it for granted that the coefficient of tr F^2 is fixed at a late level, because the calendar of the release starts at stage 4 and the normalisation needs a stage >= 7. But the calendar may start at stage 7. Then the field can be normalised at level zero, where the law on the thin torus is explicit.
"""
wr(S8,(head+new).rstrip("\n")+"\n"+tail.lstrip("\n"))
print("ok")
