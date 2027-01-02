import os,sys
D=sys.argv[1]
fs=[f for f in sorted(os.listdir(D)) if f.startswith("q") and f.endswith(".md")]
rd=lambda f: open(D+"/"+f,encoding='utf-8').read()
def wr(f,s): open(D+"/"+f,"w",encoding='utf-8').write(s)
def sub(o,n):
    hit=[f for f in fs if o in rd(f)]
    assert len(hit)==1,(hit,o[:110]); s=rd(hit[0]); assert s.count(o)==1,(s.count(o),o[:110])
    wr(hit[0],s.replace(o,n)); print(hit[0],"ok:",o[:60])
# 1
sub("(Then every limit of the torus states on the boxes 2^k n has, in each direction i, a transfer gap of at least m_i on all local gauge invariant observables, see 1.4.)",
    "An eigenvalue ratio 0 counts as rate +∞. For the face model of Theorem 2, T_i is the operator of 2.1 on all functions. (If the gap comes from Theorem 1, then every limit of the torus states on the boxes 2^k n has, in each direction i, a transfer gap of at least m_i on all local gauge invariant observables, see 1.4.)")
sub("**1.4 Infinite volume.** Let F, G be bounded","**1.4 Infinite volume.** Assume ε(n) <= 1/100, as in Theorem 1. Let F, G be bounded")
sub("Σ_{j>=1}(λ_j/λ_0)^{m/2} = S_i(2^{k-1}n_i; 2^k n_j) -> 0 (k → ∞),","Σ_{j>=1}(λ_j/λ_0)^{m/2} = S_i(2^{k-1}n_i; 2^k n_j) <= 0.54 ε(2^{k-1}n) -> 0 (k → ∞),")
# 2
sub("and every ξ >= K'𝖡(β)^5(1+β^{-1/2}) r(β) the theory has a volume-uniform gap.\n","and every ξ >= K'𝖡(β)^5(1+β^{-1/2}) r(β) the theory has a volume-uniform gap, with rates >= 0.01 β^{-1/2}/ξ in the directions 0, 1 and >= 0.008 in the directions 2, 3.\n")
# 3
sub("The region of Theorem 3 is a full neighbourhood of the point (1/β_L, β_T) = (0,0) for each β_M. In d = 4",
    "For each β_M the region of Theorem 3 contains all (1/β_L, β_T) with 0 < 1/β_L < δ, 0 <= β_T < δ, for some δ(β_M) > 0. (On the face 1/β_L = 0 itself Theorem 2 applies. The rate in the directions 0, 1 in Theorem 3 goes to 0 as β_L → ∞, so no gap uniform up to the face is proved in these directions.) In d = 4")
# 6
sub("Let δ = u + iv, |v| <= 1, ξ = ξ_y, ξ' = ξ_{y'}.","Let δ = u + iv with |v| <= 1 (this will hold because -1 <= f_j <= 0 below, so |δ_j| <= 1, and ϱ_0 <= ½), ξ = ξ_y, ξ' = ξ_{y'}.")
# 7
sub("Let α_Y be one of them. ∎","Let α_Y be the one with h = 1, y = 0, n = a_k, ξ = (1,0,0). For d = 3 it does not depend on Y, because the sheets are independent. ∎")
# 8
sub("Take X = 𝐏 and Z = 𝐓 on the space of gauge invariant functions;","Take X = 𝐏 and Z = 𝐓 on the space of gauge invariant functions (𝐏 is a function of the Casimir operators of the links, which commute with gauge rotations, so it has an orthonormal basis of eigenvectors in this space; the same holds for 𝐏' on 𝓗'_inv below);")
# 9
sub("- *Physical meaning.* In the notation of the Corollary","- *The constant K is astronomically large.* The demand 10^{-3}·2^{-k/10} in 5.2 alone forces K_1 to be of order 10^{29} or more, so K >= 10^{58}. No attempt was made to find good constants.\n- *Physical meaning.* In the notation of the Corollary")
# 10
sub("1. General facts for a compact group (positivity, characters, gauge covariance), the facts on the weight p in Lemma 4.1, and that conjugacy classes of SU(2) are labelled by |v|.",
    "1. General facts for a compact group (positivity, characters, gauge covariance), the algebra of 2×2 matrices in Step 1 of Lemma 3.4, the facts on the weight p in Lemma 4.1, and that conjugacy classes of SU(2) are labelled by |v|.")
sub("Item 1 has an analogue, with other constants in Lemma 4.1;","Item 1 has an analogue (simpler in Lemma 3.4, with other constants in Lemma 4.1);")
# 11
sub("On the slices of side 2a used here, a state with electric flux winding once has a rate of order a/β_L, that is β_L^{-1/2} up to logarithms. So for these finite slices the bound has the right order. In infinite volume winding flux is absent and the gap is expected to be of order 1/r(β_M); this is not proved here.",
    "Heuristically, on the slices of side 2a used here a state with electric flux winding once has a rate of order a/β_L, that is β_L^{-1/2} up to logarithms, so for these finite slices one cannot expect a much better bound. In infinite volume winding flux is absent and the gap is expected to be of order 1/r(β_M). Neither statement is proved here.")
# exponential growth remark
sub("The proof in Appendix A gives only r(β) <= exp(C(1+β)²) with a huge C; that r(β) is of the order of the correlation length is known only through [OA].",
    "Appendix A gives e^{cβ} <= r(β) <= exp(C(1+β)²), the lower bound for large β, with a huge C; that r(β) is of the order of the correlation length is known only through [OA].")
