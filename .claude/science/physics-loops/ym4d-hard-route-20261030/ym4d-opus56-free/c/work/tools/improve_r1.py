# Replaces the change-of-measure step in Proposition B.4 by a direct argument; bound exp(exp(Cb)) -> exp(C b^2).
import io,sys
p=sys.argv[1]
s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80])
    s=s.replace(a,b)
# Theorem B, Theorem 4
rep("There is a power of two s = s(b) <= exp(exp(Cb)) such that","There is a power of two s = s(b) <= exp(Cb²) such that")
rep("There is a power of two s = s(β_M) <= exp(exp(C(1+β_M))), independent of ν and of Y, such that:","There is a power of two s = s(β_M) <= exp(C(1+β_M)²), independent of ν and of Y, such that:")
# Lemma B.1
rep("**Lemma B.1.** Z(u) <= Z(1) for all u. Hence E e^{H(A)} <= 1, E e^{X(A)} <= e^{b‖A‖²/2} and E e^{2H(A)} <= e^{3b‖A‖²} for all A.",
    "**Lemma B.1.** Z(u) <= Z(1) for all u. Hence E e^{H(A)} <= 1 and E e^{X(A)} <= e^{b‖A‖²/2} for all A.")
rep("By (W3), |H(A)-X(A)| <= b‖A‖²/2. So X(A) <= H(A)+b‖A‖²/2 and 2H(A) <= X(2A)+b‖A‖². ∎",
    "By (W3), |H(A)-X(A)| <= b‖A‖²/2, which gives the second one. ∎")
# Proposition B.4
rep("there is a constant C_{ε,ζ} such that for s >= exp(exp(C_{ε,ζ}b)), all even N_0, N_1","there is a constant C_{ε,ζ} such that for s >= exp(C_{ε,ζ}b²), all even N_0, N_1")
i=s.index("Write c^i = e^{F_iJ^{(i)}}c^{i-1}. Let a, ε_1 > 0.")
j=s.index("Fix ι, w and put Ẑ(β)")
s=s[:i]+"""Write c^i = e^{F_iJ^{(i)}}c^{i-1} and G_i(ω) = Z_Q(c^iω)/Z_Q(ω). Let a, ε_1 > 0. The elementary events for ω are the following; every choice of a side, a sign, ι, w, β, i and one of the two alternatives in (E2) counts as one event.
(E1) ±Σ_{e⊂ι'}(dη)_eX_e(J_3) >= ε_1 for a side ι' of Q, where (dη)_e = η(y_μ/s)-η(x_μ/s) for e = (x,y) in direction μ;
(E2) G_{i-1}(ω) >= ½ and v(F_i,J^{(i)};c^{i-1}ω) <= -a; or G_i(ω) >= ½ and v(-F_i,J^{(i)};c^iω) <= -a; with i ∈ {1,...,4}.
Their number is an absolute constant.
(2) *If no elementary event occurs, then ω is good,* provided a = ε_1 = cε and (1+b)²/log s and b/s are at most cε. Let δ be the largest of the numbers δ in (B.1) for the profiles used here; δ <= C(1+b)²/log s. Put q = (1-a-½δ)^{-1}, so q⁴ <= 2. Then q^{-i} <= G_i(ω) <= q^i for i = 0,...,4. Indeed, let this be true for i-1. Then G_{i-1}(ω) >= ½, and since (E2) does not occur, v(F_i,J^{(i)};c^{i-1}ω) > -a.
By (B.1), G_i(ω) >= q^{-1}G_{i-1}(ω) >= q^{-i} >= ½. So also v(-F_i,J^{(i)};c^iω) > -a, and (B.1), used from c^iω back to c^{i-1}ω, gives G_{i-1}(ω) >= q^{-1}G_i(ω). Hence |log Z_Q(c^4ω)-log Z_Q(ω)| <= ε' := 4 log q <= 8a+4δ.
"""+s[j:]
i=s.index("(5) *(E2) with c = 1.*")
j=s.index("**B.5 Orientation variables; proof of Theorem B.**")
s=s[:i]+"""(5) *(E2).* Such an event says that G(ω) := Z_Q(cω)/Z_Q(ω) >= ½ and v(F,J;cω) <= -a, with c one of the c^i and F = ±F_{i'}. Let 𝒟 be the event that this holds for ω = σ∘r_k|_{∂Q} for all k ∈ Λ. Let K >= 1, δK² <= 1/4 and bK² <= s. By (B.1) for the profile -F, on 𝒟
Z_Q(e^{-KFJ}cω) >= ½aKZ_Q(cω) >= ¼aKZ_Q(ω) for ω = σ∘r_k|_{∂Q} and all k.
c' = e^{-KFJ}c is (the restriction to ∂Q of) a function on Q, a product of at most five factors e^{F'J'}, each with F' or F'/K in a fixed finite subset of 𝓕. So c'* is defined on 𝖳, (c'*σ)∘r_k = c'(σ∘r_k), and for an edge e = (x,y) one has (c'*_x)^{-1}c'*_y = e^{A_e} with |A_e| <= CK/s. Put A_e = 0 for the edges that are not in Γ. Then ‖A‖² <= CK²N/s, and by (W1) and (W3) the product of the weights on the edges in Γ changes by the factor e^{H(A)} >= e^{X(A)-b‖A‖²/2}
when σ is replaced by c'*σ. So on 𝒟
ρ(c'*σ)/ρ(σ) >= (¼aK)^Ne^{X(A)-CN}. The expectation of the left side is 1, as ν is invariant. Hence P(𝒟 and X(A) >= -N) <= (C/(aK))^N. By Lemma B.1, P(X(A) < -N) <= exp(-κN+½bκ²‖A‖²) <= exp(-csN/(bK²)) for κ = cs/(bK²). So P_i^{1/N} <= C/(aK)+exp(-cs/(bK²)).
(6) *Choice of the constants.* Put a = ε_1 = cε as in (2). By (4) and (5), Σ_iP_i^{1/N} <= C(e^{-cε²s/b}+1/(εK)+e^{-cs/(bK²)}). First choose K = C'/(εζ), then s so large that δK² <= 1/4, that the exponentials are small and that (2) applies. The first condition reads log s >= C(1+b)²K²; it is the strongest one, and since b >= 1 it holds for s >= exp(C_{ε,ζ}b²). ∎

"""+s[j:]
# remarks
rep("The bound proved here, exp(-exp(Cβ_M)) at large β_M, is far from that.","The lower bound proved here for the charged states is of order exp(-C(1+β_M)²).")
io.open(p,'w',encoding='utf-8').write(s)
print(len(s))
