# round 16: repairs of Appendix B after referee N. Run once.
import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
f=os.path.join(base,'appB.md')
s=open(f).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:90])
    s=s.replace(old,new)
# 5: beta^(N) = beta_N
rep("The couplings beta_m satisfy b_m/2 <= beta_m <= 2 b_m, and beta_0 = B.","The couplings beta_m satisfy b_m/2 <= beta_m <= 2 b_m, beta_N = beta^(N) and beta_0 = B.")
# 7: constants
rep(" (K3) With a constant C_0 that is fixed before B, every power of two s >= L^{C_0} is a period."," (K3) With the constant C_0 of Lemma B.0, which is fixed before B, every power of two s >= L^{C_0 + 1} is a period.")
rep("with M' = the least integer >= C_0 L^{C_0}, if the least period Z.minLength in the list Z is 0.","with M' = the least integer >= C_0 L^{C_0}, if the least period Z.minLength in the list Z is 0 (a power of two s >= 4(M' + 1) is one of the numbers 4(M' + i + 1)).")
rep("Let K = 16 and P_0 = max(163, C_0).","Let K = 16 and P_0 = max(163, C_0 + 1).")
# 2: minLength
rep("the one place that raises it, `Progress/JOINT_CALENDAR/Period.lean`, is not on this way. So starting from a list with minLength 0 one gets Z.minLength = 0.)",
"the one place that raises it, `Progress/JOINT_CALENDAR/Period.lean`, is not on this way. So starting from a list with minLength 0 one gets Z.minLength = 0. Referee N followed the same way independently: `himalayasV`, `ballyUV`, `franchise`, `revolving`, `tabled`, `served`, `honoured`, and `sponsored`, `y_stead`, `y_tour`, `glide`; every step copies the field. It is a property of the proofs in the release, not of its theorem; a formal use would have to restate these lemmas with the additional conclusion.)")
# 9, 10
rep("P(|1 - v_e| > t_n) <= C b^{3/2} exp(-ka^{-C} b t_n^2)","P(|1 - v_e| > t_n) <= ka^C b^{3/2} exp(-ka^{-C} b t_n^2)")
open(f,'w').write(s)
print('ok')
