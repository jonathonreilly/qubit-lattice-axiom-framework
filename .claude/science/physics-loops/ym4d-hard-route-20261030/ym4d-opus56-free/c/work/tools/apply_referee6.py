import sys
def rep(p, pairs):
    s=open(p,encoding='utf-8').read()
    for old,new in pairs:
        assert s.count(old)==1, (p, s.count(old), old[:70])
        s=s.replace(old,new)
    open(p,'w',encoding='utf-8').write(s)
rep(sys.argv[1], [
("There is a power of two s = s(b) <= exp(Cb²) such that:\n(i) for every n_1 ∈ 2sN and every ψ",
 "There is an absolute constant C such that for every integer s >= exp(Cb²):\n(i) for every n_1 ∈ 2sN and every ψ"),
("sites x, x' and bounded functions O, O' on 𝒮 with", "sites x, x' and bounded Borel functions O, O' on 𝒮 with"),
("There is a power of two s = s(β_M) <= exp(C(1+β_M)²), independent of ν and of Y, such that:\n",
 "There is an absolute constant C such that for every integer s >= exp(C(1+β_M)²), whatever ν and Y are:\n"),
("for the directions 2, 3 with the rotations at the sites x and with M_2, M_3 ∈ 2sN.",
 "for the directions 2, 3 with the rotations at the sites x, with M_2, M_3 ∈ 2sN and n_0, n_1 >= 2."),
("*Notation.* t is the transfer operator in B.1, at the end of B.5 and in B.6, and a real parameter in B.3 and B.4.",
 "*Notation.* t is the transfer operator in B.1, at the end of B.5 and in B.6, a real parameter in B.3 and B.4, and a coordinate in the definition of Φ_α in B.5. R(·,·) with two arguments is the form of A.3, R(c) and R(h) are rotations of functions, and R in Theorem 4 (b) is a length. Functions on configurations are Borel functions."),
("Call ω ∈ 𝒮^{∂Q} good if |log 𝒵(cω)-log 𝒵(ω)| <= ε for all c ∈ 𝒫, otherwise bad.",
 "Call ω ∈ 𝒮^{∂Q} good if |log 𝒵(cω)-log 𝒵(ω)| <= ε for all c ∈ 𝒫, otherwise bad. (𝒫 is compact and 𝒵(cω) is continuous in (c,ω), so this is a closed set.)"),
("So M <= e^{ε'}+Cδ'M (compare with the vertices of the cube of side 12π\nthat contains the maximum), M <= e^{ε'}(1+Cδ').",
 "So M <= e^{ε'}+Cδ'M (compare with the vertices of the cube of side 12π\nthat contains the maximum), and M <= e^{ε'}(1+2Cδ') as Cδ' <= ½, which holds if the c in the assumption of (2) is small."),
("Let K >= 1, δK² <= 1/4 and bK² <= s. By (B.1)",
 "Let K >= 1, δK² <= 1/4 and C_0bK² <= s with a large absolute constant C_0. By (B.1)"),
("Then ‖A‖² <= CK²N/s, and by (W1) and (W3)",
 "Then ‖A‖² <= CK²N/s, so b‖A‖²/2 <= N, and by (W1) and (W3)"),
("ρ(c'*σ)/ρ(σ) >= (¼aK)^Ne^{X(A)-CN}.", "ρ(c'*σ)/ρ(σ) >= (¼aK)^Ne^{X(A)-N}."),
("Hence P(𝒟 and X(A) >= -N) <= (C/(aK))^N.", "Hence P(𝒟 and X(A) >= -N) <= (4e²/(aK))^N."),
("Take ε = ζ = 1/64 and s = s(b) the least power of two allowed in Proposition B.4.",
 "Take ε = ζ = 1/64 and any integer s allowed in Proposition B.4, that is s >= exp(Cb²)."),
("if ψ has charge M, so has O_n = Ω^{-1}ψ1{|ψ| <= nΩ}, and O_nΩ → ψ.",
 "if ψ has charge M, choose a version with ψ(e^{κJ_3}ω) = e^{iMκ/2}ψ(ω) for all κ and ω (the average (4π)^{-1}∫e^{-iMκ/2}ψ(e^{κJ_3}ω)dκ where it converges absolutely, 0 elsewhere); then O_n = Ω^{-1}ψ1{|ψ| <= nΩ} has charge M too, and O_nΩ → ψ."),
])
rep(sys.argv[2], [
("Let s = s(β_M) <= exp(C(1+β_M)²) be the number in Theorem 4.",
 "Let s >= exp(C(1+β_M)²) be an integer as in Theorem 4."),
("The constants, and so s(b), are the same.", "The constants, and so the condition on s, are the same."),
("n_0, n_1 ∈ 2sN with s = s(β_M) as above, and M_2 >= 2.", "n_0, n_1 ∈ 2sN with s as above, and M_2 >= 2."),
])
rep(sys.argv[3], [
("For every β_M > 0 there is a power of two s = s(β_M) <= exp(C(1+β_M)²), C absolute, such that for every β_T ∈ [0,∞), every transverse torus Y with all M_i >= 2 and longitudinal sides in 2sN the face model has these two properties.",
 "For every β_M > 0 there is a number s(β_M) <= exp(C(1+β_M)²), C absolute, such that for every integer s >= s(β_M), every β_T ∈ [0,∞), every transverse torus Y with all M_i >= 2 and longitudinal sides in 2sN the face model has these two properties."),
])
