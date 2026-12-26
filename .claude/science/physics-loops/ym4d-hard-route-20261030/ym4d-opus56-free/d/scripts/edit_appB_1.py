import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new):
    p=os.path.join(base,f); s=open(p).read()
    assert s.count(old)==1,(f,s.count(old),old[:70])
    open(p,'w').write(s.replace(old,new))

# 1. gauge invariance of all terms
rep('appB.md',"For every m <= N there is a constant v_m such that D_m = exp(v_m |T_m| - F_m) g_m. Here a *flag* of a field",
"For every m <= N there is a constant v_m such that D_m = exp(v_m |T_m| - F_m) g_m. All terms below are gauge invariant. A *flag* of a field")
rep('appB.md'," - E_i is gauge invariant, depends on U"," - E_i depends on U") if " - E_i is gauge invariant, depends on U" in open(os.path.join(base,'appB.md')).read() else rep('appB.md'," E_i is gauge invariant, depends on U in a support S_i"," E_i depends on U in a support S_i")

# 2. choice of the calendar
old=open(os.path.join(base,'appB.md')).read()
a=old.index("*Choice of the calendar.*"); b=old.index("**Theorem 8 (PROVED from Theorem R).**")
new_cal='''*Choice of the calendar.* L = log B as in Section 5. The release's theorem has this order of choices. First the constants for all values of J, the block sizes and lower bounds ("delays") are fixed. Then, for every larger choice of the delays and for every sufficiently large B, there is a list Z of requests such that the conclusion holds for every calendar that satisfies Z, for all N and all periods. Let J_0 be the first stage; the release puts J_1 = J_0. Among the delays there are a function betaEntry(J), which has to be <= b_m whenever J_{m+1} = J, and a function scaleEntry(J,B), which has to be <= log d_m whenever J_{m+1} = J > J_0 (fields `pays`, `paysHigher` of `Paid`, `Price/Intent.lean`). Take the first one so large that (K1) holds, and the second one >= 300 log B:

 (K1) ka_m <= log log b_m for all m.
 (K2) J_{m+1} = J_0, hence ka_m = ka_0, for all m <= m_*, where m_* is the least m with d_m >= B^{200}. (For d_{m_*} <= ka_0 B^{200} < B^{300}.)
 (K3) With a constant C_0 that is fixed before B, every power of two s >= L^{C_0} is a period.

(K3) follows from the next lemma, with M' = the least integer >= C_0 L^{C_0}, if the least period Z.minLength in the list Z is 0.

**Lemma B.0 (calendars).** Fix the data that are chosen before B. There are B_1, C_0 such that for every admissible B >= B_1, every list Z of requests and every integer M' >= Z.minLength + C_0 L^{C_0} there is a calendar that satisfies Z and has the periods 4(M' + i + 1), i = 0, 1, 2, ...

*Proof.* Take the proof of `Wait.engine` (`PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean`) with one change. The least period enters it only through Z.minLength and through a volume condition on the first stage: bill(x) <= 4(M' + i + 1) e^x, where e^x = d_m is the product of the block sizes used so far. The original proof drops e^x and takes for M' the maximum of the bills over the whole first stage, whose length is not known. Keep e^x. By `Price/Length.lean`, bill(x) = shells (1 + c + c')^{growth} + 100(c + 1) + const with c = ceil(log^2(B + g x)) and c' the same number at x + log l, l the first block size; shells, growth, const and l are fixed before B. As log(B + g x) <= L + log(1 + g x), bill(x) <= C_0 L^{C_0} e^x for all x >= 0. Nothing else changes. []

(This is Lemma 1072 of the draft. One thing is read off from the source and not from a statement: the theorem of the release says that Z is longer than any given list, not that Z.minLength is small. I followed all constructions of lists of requests on the way to the theorem. They copy the field `minLength` or take the maximum of two such fields; the one place that raises it, `Progress/JOINT_CALENDAR/Period.lean`, is not on this way. So starting from a list with minLength 0 one gets Z.minLength = 0.)

'''
s=old[:a]+new_cal+old[b:]
# 3. remove the old lemma from B.9
a=s.index("**Lemma (calendars).**"); b=s.index("*Proof of Theorem 8.* The number m_*")
s=s[:a]+s[b:]
s=s.replace("*Proof of Theorem 8.* The number m_* depends only on B and the first block size, so (K2) and (K3) follow from the lemma, with m_1 = m_* + 1. Let K = 16.","*Proof of Theorem 8.* Let K = 16 and P_0 = max(163, C_0).")
open(os.path.join(base,'appB.md'),'w').write(s)

# 4. symmetries about x
rep('appB.md',"(1/2) mean over the 384 symmetries of |ell'_p|^2 (applied to u) ],   p = the six plaquettes with lowest corner x.",
"(1/2) mean over s of |ell'_p(s_x u)|^2 ],   p = the six plaquettes with lowest corner x,")
rep('appB.md'," (G1) holds with c_1 = c_d/2. f_x is gauge invariant and has the range 2 L^8.",
" where s runs over the 384 permutations with reflections of the axes and s_x is s about the site x. (In F_0 they are taken about the origin; as the rows are translation invariant, the sum over x is the same.) (G1) holds with c_1 = c_d/2. f_x is gauge invariant and has the range 2 L^8, and the family f commutes with the translations by Z^4.")
rep('appB.md',"with q_x(y) = sum_p [ c_d |y_p|^2 + mean |sum_i a_{p,i} y_{p_i}|^2 ].",
"with q_x(y) = sum_p [ c_d |y_p|^2 + mean over s of |sum_i a_{p,i} (s_x y)_{p_i}|^2 ].")
# 5. cells
rep('appB.md'," *Signs.* A central gauge transformation si that is constant on the cells z + [-1/2,1/2)^4 acts",
" *Signs.* Here the cells of level zero are z + [-1/2,1/2)^4, z in Z^4, while Section 5 uses z + [0,1)^4. This makes no difference there: the signs in the boundary conditions of a twisted box then sit on the links that cross a hyperplane y_j in l_j Z - 1/2 instead of l_j Z, which is a change by a central gauge transformation, and the flips do the same. A central gauge transformation si that is constant on the cells z + [-1/2,1/2)^4 acts")
# 6. status in Theorem 8
rep('appB.md',"**Theorem 8 (PROVED from Theorem R).** There are K,","**Theorem 8 (PROVED from Theorem R and Z.minLength = 0).** There are K,")
rep('appB.md',"**Corollary 8.1 (PROVED from Theorem R).**","**Corollary 8.1 (PROVED under the same two inputs).**")
