# one-time: minor points of referee 16, and temporal loops at positive temperature
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
s=rd('anchor3/s1.md')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# 2
rep("in infinite volume and on the tori with four equal sides 2^kD, and confinement","in infinite volume and on the tori with four equal sides 2^kD, k >= 1, and confinement")
# temporal loops: statement
rep("0 <= <χ(x)χ(x+Re_ν)> <= 2e^{-σ_{μν}LR}.\n(If ε(n) = 0,","0 <= <χ(x)χ(x+Re_ν)> <= 2e^{-σ_{μν}LR},\nand for a rectangle C with T < L links in direction μ and R links in direction ν, |<½ tr U_C>| <= 8^{T/L}e^{-σ_{μν}TR}.\n(If ε(n) = 0,")
# 3 and temporal loops: proof
rep("0 <= <χ(x)χ(x+Re_1)> <= 2(0.037X_m)^{R/(2^mn_1)} <= 2q^{LR/(2n_0n_1)}.\nFor q = 50 ε(n) the right side is 2e^{-σ_{01}LR}. ∎",
    "0 <= <χ(x)χ(x+Re_1)> <= 2(0.037X_m)^{R/(2^mn_1)} <= 2q^{LR/(2n_0n_1)}.\nFor q = 50 ε(n) the right side is 2e^{-σ_{01}LR}. In the same way C.5 (b) gives |<½ tr U_C>| <= 8^{T/L}(0.037X_m)^{TR/(L2^mn_1)} <= 8^{T/L}q^{TR/(2n_0n_1)} for T < L. If ε(n) = 0, every q ∈ (0,1/2] is allowed, and the left sides are 0. ∎")
# 4
rep("d = 3: v_{p+1} <= 2v_p + y'_p, which is smaller. ∎","d = 3: v_{p+1} <= 2v_p + y'_p <= 2v_p + 0.001q_p. So v_{m+1} <= x_m, and v_p <= 2^{p-m-1}(x_m + 0.00013q_m) for p >= m+2, which is smaller than the claim. ∎")
# 5
rep("(if only two directions are left, there are no transverse doublings in C.4)","(if only two directions are left, C.3 (b), (c) and step (ii) of C.4 are empty, and in step (i) d_1(B') is the number x_{m'} of C.3 (a))")
# 6
rep("Then u(N°) = x^L_m → 0 as m → ∞.","Then u(N°) = x^L_m → 0 as m → ∞, so for large m it is at most 4^{2-d}/100, as C.6 (b) requires.")
# 8
rep("Let 𝓓 be a set of f directions, 1 <= f <= 4, and N a box","Let 𝓓 be a set of f directions, 1 <= f <= d, and N a box")
# 9: the order of z is called h
rep("a central element of finite order N >= 2","a central element of finite order h >= 2")
rep("It is unitary, C_1^N = 1,","It is unitary, C_1^h = 1,")
rep("For l mod N let","For l mod h let")
rep("For ω^N = 1 let","For ω^h = 1 let")
rep("= N^{-1}Σ_l(Z - Z^{(l)})","= h^{-1}Σ_l(Z - Z^{(l)})")
rep("and o = N^{-1}Σ_l(1 - Z^{(l)}/Z)","and o = h^{-1}Σ_l(1 - Z^{(l)}/Z)")
# C.8: loops at positive temperature
rep("with χ = δ^{-1} tr π(·) and the prefactor 3 in place of 2.*","with χ = δ^{-1} tr π(·) and the prefactor 3 in place of 2, and (3δ²)^{T/L} in place of 8^{T/L}.*")
# C.9
rep("I have not written this out. The string tension in the remark","I have not written this out. In three dimensions Theorem 1 holds with 10 in place of 50, by Lemma C.2 with f = 3. The string tension in the remark")
s=s.rstrip('\n')+"""
*Remark (long transverse sides; from the referee of version 9).* The bound on the cost of a twist is not restricted to the tori 2^kn. Let i be a transverse direction, keep the other sides fixed, and write g(M), S_i(M) for the box with the side M in direction i. For integers M' >= 2M
g(M') <= (M'/M - 1)(g(2M) + S_i(M)).
Indeed, k ↦ log Tr(T_i^{tw})^k is convex, so log Z^{tw}(M') >= log Z^{tw}(2M) + (M'/M-2)(log Z^{tw}(2M) - log Z^{tw}(M)); and log Z(M') <= log Z(2M) + (M'-2M)log λ_0. We subtract and use log Z^{tw}(2M) >= 2M log λ_0 - g(2M) and log Z^{tw}(M) <= log Z(M) <= M log λ_0 + S_i(M). So with a longer transverse side the cost grows at most in proportion to it: per unit of transverse length it stays exponentially small in the area of the plane section.
"""
wr('anchor3/s1.md',s)
print('ok')
