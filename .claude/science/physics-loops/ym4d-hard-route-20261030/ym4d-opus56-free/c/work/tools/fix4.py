# third referee's minor points + credits + size of K.  usage: fix4.py anchor3
import sys
D=sys.argv[1]
def rep(fn,pairs):
    p=D+"/"+fn; s=open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(fn,s.count(a),a[:90])
        s=s.replace(a,b)
    open(p,"w",encoding="utf-8").write(s)
rep("q8.md",[
("so nothing is taken from that paper on trust. The step from there to Δ_β is Lemma A.2,",
 "so nothing is taken from that paper on trust. The cluster representation of A.5 is Wolff's (1989); that the moduli and the bonds are associated for O(3) spins, the identity (A.3) and the comparison with pinned spins are due to Campbell and Chayes, J. Phys. A 31 (1998) L255 (Lemma 2, Corollaries 1, 3 and 4). The step from there to Δ_β is Lemma A.2,"),
("(𝒱_2 <= 0 <= 𝒱_1 below is in Dunlop 1976, Theorem 1; see also Kunz-Pfister-Vuillermot 1976), and A.6,",
 "(𝒱_2 <= 0 <= 𝒱_1 below is in Dunlop 1976, Theorem 1; see also Kunz-Pfister-Vuillermot 1976; according to its abstract, Campbell 2001 proves that covariances of bond energies of O(N) ferromagnets are >= 0, while an upper bound is needed here), and A.6,"),
("For the other eleven use (A.1) and t_e := T(e,·)",
 "In the other eleven terms j_e always stands for the coefficient j_e(...) of the block of the partition that contains the summation index e, with the matrices of that block; these are different functions of the spins, but all have |j_e| <= β, and all bounds are taken inside the expectation. Use (A.1) and t_e := T(e,·)"),
])
rep("q9.md",[
("So the weight is log-supermodular (edges with π_e = 0 are closed and left out), the law of η given m is associated, and it increases stochastically\nwith every π_e, hence with m. Therefore the joint law of (m,η) is associated: for bounded increasing F, H, <F;H> = <<F;H>_m> + <<F>_m;<H>_m>, where < >_m is the conditional expectation given m, and <F>_m, <H>_m are non-decreasing in m.",
 "So the weight is log-supermodular (edges with π_e = 0 are closed and left out) and the law P_m of η given m is associated. It increases stochastically with every π_e, hence with m: for 0 < π_e <= π'_e < 1 the ratio of the two weights is increasing in η, and the case π_e = 0 follows by continuity of P_m in the π_e.\n"
 "The joint density of (m,η) is not log-supermodular, but the joint law is associated, in two stages: for bounded increasing F, H, <F;H> = <<F;H>_m> + <<F>_m;<H>_m>, where < >_m is the conditional expectation given m. The first term is >= 0. For m <= m' one has <F>_{m'} >= Σ_ηP_{m'}(η)F(m,η) >= <F>_m, so <F>_m and <H>_m are non-decreasing and the second term is >= 0 too."),
("As ε → 0 the conditioned law converges to P_B, because the weight and the opening probabilities are continuous functions of the spins.",
 "As ε → 0 the caps {m_x >= 1-ε, τ_x = 1} shrink to the point s*. The weight is a continuous function of the spins, bounded away from 0 and ∞, and the probability of 𝒜 given the spins is a polynomial in the opening probabilities, which are continuous too. So the conditioned probability of 𝒜 converges to P_B(𝒜)."),
("Let d = |x-y| > 4N (otherwise the bound exceeds 1).","Let d = |x-y| > 4N (otherwise the bound is at least 1)."),
("so ∂_t log W_t(n,n) = 2n²(e_t(n)-1), and","so ∂_t log W_t(n,n) = 2n²(e_t(n)-1). Since W_0 = 1,"),
("over the edges (x,y) that leave Λ, where |x|, |y| >= ℓ.","over the edges (x,y) that leave Λ. For them |x|, |y| >= ℓ in the distance of the torus, because ℓ+2 <= n-ℓ."),
])
rep("q7.md",[
("Appendix A gives e^{cβ} <= r(β) <= exp(C(1+β)²), the lower bound for large β, with a huge C; that r(β) is of the order of the correlation length is known only through [OA].",
 "Appendix A gives e^{cβ} <= r(β) <= exp(C(1+β)²), the lower bound for large β; the C in the upper bound is huge (it contains the factor 8^{25} of Lemma A.6). That r(β) is of the order of the correlation length is known only through [OA]."),
("The demand 10^{-3}·2^{-k/10} in 5.2 alone forces K_1 to be of order 10^{29} or more, so K >= 10^{58}. No attempt was made to find good constants.",
 "Even if every other absolute constant were 1, the demand that the first quantity in (5.1) be at most 10^{-3}·2^{-k/10} for all k would force K_1 >= 10^{26}, that is K >= 10^{52}. No attempt was made to find good constants."),
("Given [OA], this is a fixed physical length as the longitudinal cutoff is removed. In Theorem 3",
 "If r(β_M) itself is taken as the unit of length (a finite-volume definition of the scale: the size at which Δ_β first drops to 2^{-10}), Theorem 2 is a statement at one fixed physical size with constants independent of the longitudinal cutoff, and no other input is used. Given [OA], r(β_M) is of the order of the correlation length of the infinite system. In Theorem 3"),
("removing it needs control of the matter current at all scales between the cutoff and r(β_M), which neither Appendix A nor [OA] provides.",
 "removing it needs an upper bound, uniform in the cutoff, on the twist stiffness of the O(4) model at lengths somewhat below r(β_M). Appendix A does not give this and [OA] does not state it."),
])
print("ok")
