import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new):
    p=os.path.join(base,f); s=open(p).read()
    assert s.count(old)==1,(f,s.count(old),old[:80])
    open(p,'w').write(s.replace(old,new))
f='appB.md'
# header: two inputs
rep(f,"The only input is the internal theorem of the release (Theorem R below, CITED; proved in Lean according to its authors, not run by me).",
"The input is the internal theorem of the release (Theorem R below, CITED; proved in Lean according to its authors, not run by me), and one remark on its source (the last paragraph before Theorem 8).")
# (K2)
rep(f,"(For d_{m_*} <= ka_0 B^{200} < B^{300}.)","(If J_{m+1} > J_0 then d_m >= B^{300}; but d_m <= ka_0 B^{200} for m <= m_*.)")
# (B.2) details
rep(f,"The change of F_n is at most b^2 k/2. For the rows and monomials this follows from the weights e^{sg |w|}; a test kept(p) depends only on plaquettes at distance <= r_c log(2/tau) <= ka log b, because |1 - U_p| <= 2; and the supports of the regular terms through a given link have the weight e^{-c_e nu}. The rest is the difference. []",
"""The change of F_n is at most b^2 k/2. Consider one link e. The rows and monomials that contain e, or that have on their footprint a site whose flag changes, have coefficients whose absolute values add up to at most ka^C (weights e^{sg |w|}); so they contribute at most ka^C b. A test kept(p) depends only on the plaquettes at distance <= r_c log(2/tau) <= ka log b from p, because |1 - U_{p'}| <= 2; so at most (ka log b)^C tests change, and each of them costs at most ka^C b. The regular terms whose support contains a given site add up to at most sum_y b^{-11/10} exp(-c_e |x - y|/(2M + 1)) <= 1.
 As log g_n = log D_n + F_n - v_n |T_n|, the second bound follows. []""")
# coercivity: rename q
rep(f,"Let e belong to x in Om and end in B(x'), and let q be the cube of radius J_n + 7 about x in T_m. As |1 - V_p| <= rho, there is a gauge gam on the sites of q in which all V_e are 1 + O(ka^C rho). Use gam(x) on the whole block B(x). Then all links of U~ over q are 1 + O(del)",
"Let e belong to x in Om and end in B(x'), and let N_x be the cube of radius J_n + 7 about x in T_m. As |1 - V_p| <= rho, there is a gauge gam on the sites of N_x in which all V_e are 1 + O(ka^C rho). Use gam(y) on the whole block B(y). Then all links of U~ over N_x are 1 + O(del)")
rep(f,"E^2 the sum of |(d_0 a')_p|^2 over the plaquettes over q.","E^2 the sum of |(d_0 a')_p|^2 over the plaquettes over N_x.")
rep(f,"by at most ka^C del |a|_q, where |a|_q is the norm of a over q.","by at most ka^C del |a|_x, where |a|_x is the norm of a over N_x.")
# stray end mark
rep(f,"And the first copies in Xi_A and Xi_ext have the joint law. []","And the first copies in Xi_A and Xi_ext have the joint law. This proves the claim.")
# distance D
rep(f,"For late n the functions th_x of the points of a cluster do not depend on U at distance > D from the cluster.\n\n*Proof.* *Truncation.*",
"\n*Proof.* *Truncation.*") if False else None
# remarks
rep(f,"Early and late levels are treated together.","The draft has the twisted boxes only for SU(n) and only in law; the equivariant choice of the rules and the seeds zeta as local functions of (U, xi) are not in it. Early and late levels are treated together.")
