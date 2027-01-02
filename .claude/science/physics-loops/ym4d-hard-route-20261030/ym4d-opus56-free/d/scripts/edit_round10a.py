import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new):
    p=os.path.join(base,f); s=open(p).read()
    assert s.count(old)==1,(f,s.count(old),old[:80])
    open(p,'w').write(s.replace(old,new))
F='sec5.md'
rep(F,"fix P_2 >= P_1 >= P_0. For every m in 32 N and eta > 0 there is B_0 such that","fix P_2 >= P_1 >= P_0. For every integer m >= 1 and eta > 0 there is B_0 such that")
rep(F,"""Phi_G(4n') <= 0.0030 for n' >= 2 (Remark 1 in Section 2.3), and Theorem 1 (a) applies to 1/det L_0, which is the partition function of free oscillators in every direction. So Phi_G(32 n') <= 10^{-11}, and (UV-tw) holds with m = 32. With Step 4 of Section 2.2:""",
"""Phi_G(4n') <= 0.0030 for n' >= 2 (Remark 1 in Section 2.3). So (UV-tw) holds with m = 4. With Step 4 of Section 2.2:""")
rep(F,"""Then for ALL j and ALL base sides >= 64 s the flip-even gap is at least log(50/13)/(64 s), and Proposition 5 (ii) applies.""",
"""Then for ALL j and ALL base sides >= 8 s the flip-even gap is at least log(50/13)/(8 s), and Proposition 5 (ii) applies.""")
rep(F,"""**Step 5 (upper bound for the twisted boxes).** Let k be a multiple of 32, 64 <= k <= C, and Lam the box with sides (2s, 2s, ks, ks); c_X, b_X belong to the side s. Then""",
"""**Step 5 (upper bound for the twisted boxes).** Let 2 <= k <= C be an integer and Lam the box with sides (2s, 2s, ks, ks); c_X, b_X belong to the side s. Then""")
rep(F,""" *Second twist.* (5.10) holds as well for the box (2s, 2s, ks, 32s). Suppose that Z^{11}(Lam) >= eta' Z^{10}(Lam) for some eta' > 0. Apply Proposition 7.2 in direction 4 with 2t = 32s, to the transfer operator with the twist (1,2) in the slice, k/32 >= 2 in place of k, and sig = the flip of the 3-links on a hyperplane x_3 = const. Now s_0 = 2 floor(16s/32) = s and M = M_4(s) <= B^C by Step 4 (b). As Z^{10}(Lam), normalised by the largest eigenvalue, is >= 1, ze >= min(1, eta').""",
""" *Second twist.* (5.10) holds as well for the box (2s, 2s, ks, s) with twist (1,0): leave out the step in direction 4. Suppose that Z^{11}(Lam) >= eta' Z^{10}(Lam) for some eta' > 0. Apply Proposition 7.2 in direction 4 with 2t = s and this k, to the transfer operator whose slice has the sides (2s, 2s, ks) and the twist in the plane (1,2), with sig = the flip of the 3-links on a hyperplane x_3 = const. Again M = M_4(s/32) <= B^C, by Step 4 (b) for a slice with a twist. As Z^{10}(Lam), normalised by the largest eigenvalue, is >= 1, ze >= min(1, eta').""")
rep(F,"""This replaces the long chain by which the draft gets its short-time trace bound. The transfer in Step 5 needs the bound at the time s/32; this is the only use of the second cube size.""",
"""This replaces the long chain by which the draft gets its short-time trace bound. The transfer in Step 5 needs the bound at the time s/32; this is the only use of the second cube size.""")
rep(F,"""\\*Checks.* The identity""" if False else """*Checks.* The identity (5.8)""","""*Checks.* The identity (5.8)""")
print('ok')
