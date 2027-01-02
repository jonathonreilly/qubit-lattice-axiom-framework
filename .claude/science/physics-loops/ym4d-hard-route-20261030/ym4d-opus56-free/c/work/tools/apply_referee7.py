import sys, os
d=sys.argv[1]
def rep(name, pairs):
    p=os.path.join(d,name)
    s=open(p,encoding='utf-8').read()
    for old,new in pairs:
        assert s.count(old)==1, (name, s.count(old), old[:80])
        s=s.replace(old,new)
    open(p,'w',encoding='utf-8').write(s)
rep('q0.md', [
("But the couplings must be very unequal: β_L has to be at least of order r(β_M)², which is exponentially large in β_M,",
 "But the couplings must be very unequal: β_L has to be at least of order r(β_M)², which is exponentially large in β_M (last remark in Appendix A),"),
])
rep('q2.md', [
("Let Ω_h = Ω_h^{(n)} be the normalized top eigenvector of τ_h, p_h its projection and ℓ_h its eigenvalue.",
 "Let Ω_h = Ω_h^{(n)} be the normalized top eigenvector of τ_h, p_h its projection and ℓ_h its eigenvalue (ℓ_h with an index is always this number; ℓ alone is a link of Y)."),
])
rep('q3.md', [
("The interpolation inequality ‖E^{(j)}(0)‖ <= C(M_0^{1-j/5}M_5^{j/5} + M_0) on [-1,1] (M_i a bound for the i-th derivative) gives, for j <= 4,",
 "Let M_i be a bound for the i-th derivative on [-1,1]. For 0 < δ <= 1, Taylor's formula at the points mδ/5, |m| <= 5, gives ‖E^{(j)}(0)‖ <= C(δ^{-j}M_0 + δ^{5-j}M_5) (apply it to <v,E(z)>, ‖v‖ = 1), and δ = min(1,(M_0/M_5)^{1/5}) gives ‖E^{(j)}(0)‖ <= C(M_0^{1-j/5}M_5^{j/5} + M_0). So, for j <= 4,"),
])
rep('q5.md', [
("K_1 is fixed so large that", "In the fourth quantity C and c are the constants of 6.5, where it arises (c = 0.225); they are fixed before K_1. K_1 is fixed so large that"),
])
rep('q6.md', [
("Write out the right side (n is even, so p^{(n/2)} is a continuous function and the trace is the integral of the kernel over the diagonal).",
 "Write out the right side (n is even, so p^{(n/2)} is a convolution power, a continuous function, and the trace is the integral of the kernel over the diagonal)."),
("By the Lieb-Thirring inequality again, and |Tr(τ_g^{N/2}R(c))|",
 "By the Lieb-Thirring inequality again (N/2 is an even integer, because k >= 2), and |Tr(τ_g^{N/2}R(c))|"),
])
rep('q7.md', [
("So for U(1) and large β_M Theorem 2 is false: at β_T = 0 the model is a product of massless XY models.",
 "So for U(1) and large β_M Theorem 2 is false: at β_T = 0 the model is a product of massless XY models.\nThis alone does not decide whether the conclusion of Theorem 3 holds for U(1). For d = 4 and large β_M it should be false as well (heuristic: at β_T = 0 the dual model is an integer valued field, and the part of it that is transverse in y is a stack of rough surfaces). For d = 3 compact U(1) is expected to have a gap at all couplings because of its monopoles (Polyakov; Göpfert and Mack 1982 for the isotropic theory with the Villain weight). There the proof breaks at the same place, but the conclusion may be true for another reason."),
])
