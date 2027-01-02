import os
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new):
    p=os.path.join(d,f); t=open(p).read(); assert t.count(old)==1,(f,t.count(old),old[:90]); open(p,'w').write(t.replace(old,new))
F='sec5.md'
# --- cube data: (S1), (G2) ---
rep(F,"They do not change under central gauge transformations. phi and phi* commute with","They do not change under central gauge transformations (for phi: with any signs on the sites of the fine lattice; for phi*: with any signs on Z^4). phi and phi* commute with")
rep(F,"and the q_x are translates of one quadratic form >= 0 which is the identity on colours.","and the q_x are translates of one quadratic form q_x >= 0 which is the identity on colours.")
rep(F,"|d^alpha W(q)| <= C_2 for |alpha| <= 5, and W(0) is a multiple of the identity.","|d^alpha W(q)| <= C_2 for |alpha| <= 5, and W(0) is a multiple of the identity. (So 0 <= q_x(y) <= <y, W y> <= C_2 |y|^2. The condition on W(0) is used in Step 2 (a), and it cannot be dropped there: without it h has no limit at 0, and the sums over shifted grids differ by a constant of order one.)")
# --- Theorem 7 ---
rep(F,"Suppose that s is a multiple of 64, L^{P_1} <= s/32, s <= L^{P_2}, and that there are cube data of strength B and radius r <= L^K for the two sides s and s/32 (the functions for the two sides may be different).","Suppose that s is even, L^{P_1} <= s/2, s <= L^{P_2}, and that there are cube data of strength B and radius r <= L^K for the two sides s and s/2, with the same d and beta_d (the functions for the two sides may be different).")
# --- Corollary 7.1 ---
rep(F,"For every eta in (0,1) there is B_0(eta) such that for B >= B_0(eta) the gap is at least (1 - eta) omega_{2s}, that is, (1 - eta) pi/(2s) up to a relative error O(s^{-2}).","For every eta in (0,1) let m(eta) be the integer of Lemma 2.1. There is B_0(eta) such that for B >= B_0(eta) the gap is at least (1 - eta) omega_{2s} for all base sides >= 2 s m(eta), hence also in the infinite-base state; here omega_{2s} = pi/(2s) up to a relative error O(s^{-2}). (Use Theorem 7 with m = m(eta), and Theorem 1 with a = (2 s m(eta), 2 s m(eta)). For base sides between 8 s and 2 s m(eta) only the first bound is proved.)")
# --- 5.3 opening ---
rep(F,"All boxes have sides between s/32 and Cs.","All boxes have sides between s/2 and Cs.")
# --- symmetric rule ---
rep(F,"(-1 is its own inverse; only the walls have moved)","(-1 is its own inverse; only the walls have moved, also into the interior of a cell of Z^4, which is why (S1) asks for all signs on the fine lattice. For a twist z with z^2 != 1, in SU(N), one has to combine the reflections with complex conjugation)")
# --- Step 2 constants ---
rep(F,"*Proof.* The fields with f_X >= C v L contribute at most e^{-CvL}, which is negligible because b_X >= -CL. For the others |1 - u_p| <= tau with tau^2 = C v L/B.","*Proof.* The fields with f_X >= 5 v L contribute at most e^{-5vL}, which is negligible because b_X >= -(9/2) L - C. For the others |1 - u_p| <= tau with tau^2 = C v L/B.")
rep(F,"Then u = e^Y A(g) with |Y| <= C s^2 tau, Y = 0 on the tree","Then u = e^Y A(g) with |Y| <= C s^2 tau for every link, Y = 0 on the tree")
rep(F,"sup_{g^} det(H_{g^})^{-1/2} + e^{-CvL},     (5.7)","sup_{g^} det(H_{g^})^{-1/2} + e^{-5vL},     (5.7)")
# --- Step 4 ---
rep(F,"**Step 4 (upper bounds and traces).** Let s_1 be s or s/32, and let","**Step 4 (upper bounds and traces).** Let s_1 be s or s/2, and let")
rep(F,"This replaces the long chain by which the draft gets its short-time trace bound. The transfer in Step 5 needs the bound at the time s/32; this is the only use of the second cube size.","This replaces the long chain by which the draft gets its short-time trace bound. The transfer in Step 5 needs the bound at the time s/2, half of the cube; this is the only use of the second cube size. (M_i(N) decreases in N, so any second side s_2 <= s/2 with L^{P_1} <= s_2 that divides s would do as well.)")
# --- Step 5 ---
rep(F,"Here t = s/2 and s_0 = 2 floor(s/64) = s/32, so M = M_i(s/32) <= B^C by Step 4. Then","Here t = s/2, and M = M_i(s/2) <= B^C by Step 4 with s_1 = s/2. Then")
rep(F,"Each of the four steps replaces eps by at most B^C (eps^th + e^{-th s/2}) and multiplies the threshold by at most 15k. As eps <= 16 s^4 e^{-L^2} at the start and s >= L^3, the result is","Each of the four steps replaces eps by at most B^C eps^{1/28} and multiplies the threshold by at most 9k. As eps <= 16 s^4 e^{-L^2} at the start, the result is")
rep(F,"Again M = M_4(s/32) <= B^C, by Step 4 (b) for a slice with a twist.","Again M = M_4(s/2) <= B^C, by Step 4 (b) for a slice with a twist.")
# --- checks ---
rep(F,"(5.8) for one colour with random phases, W = 1 and W = 1 + alpha lap, to 10 digits.","(5.8) for one colour with random phases, W = 1 and W = 1 + alpha lap, to 10 digits. All inequalities in the proof of Proposition 7.2, the monotonicity in n among them, were tested exactly on 288 finite chains with 2 to 4 states and t = 5, 6, 9 (script `work/scripts/check_prop72_short.c`): no violation.")
# --- 5.4 ---
rep(F,"Lemma 1126 gives the invariance under central gauge transformations; sections 611 and 635 give (G1), (G2); section 624 gives the same bare coupling for the two cube sizes.","Lemma 1126 gives the invariance under central gauge transformations, for phi with all signs on the fine sites; sections 611, 625, 631 and 635 give (G1), (G2) (the function at level zero is the one before clipping, so (G1) holds for large plaquettes too); section 624 gives the same bare coupling for two cube sizes.")
rep(F,"The comparison (2309) behind it uses (524), (525) and (528) of the draft, which the auditor took on trust.","The comparison (2309) behind it uses (524), (525) and (528) of the draft, which the auditor took on trust. I compared (524) and (525) with the Lean statements that the draft cites (the lemmas `course`, `still` in `Integration/WilsonReportingAbsoluteInlet*` and `bounded` in `Integration/WilsonUniformUnmarkedTensorRows.lean`): for one fixed run of the release they say what the draft says. That their thresholds do not grow with B is again part of the re-run. The draft's proof of (528) I read again and found no error.")
rep(F,"let a central gauge transformation of level zero act on finer levels by si(x) = si(ancestor of x).","let a central gauge transformation of level zero act on finer levels by si(x) = si(ancestor of x). (For phi* this group is enough. For phi, (S1) needs all signs on the fine sites, because the symmetric rule in Step 1 moves the walls; the forward sampler has this invariance by its construction from path products, Lemma 1126 (1) of the draft.)")
rep(F,"   the separation from the construction; the trace bound from monotone densities (Step 4);","   the separation from the construction; bridges of equal length and monotonicity in place of analytic continuation in the length (Proposition 7.2), so that the second cube has half the side and not a much smaller one; the trace bound from monotone densities (Step 4);")
print('ok')
