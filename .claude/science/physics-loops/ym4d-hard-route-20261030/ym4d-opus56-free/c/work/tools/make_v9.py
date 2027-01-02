# Version 9 of Appendix C: limits without a condition on the ratios of the sides, every temperature 1/L with L >= 2 n_mu.
p='anchor3/s1.md'
s=open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(s.count(old),old[:90])
    s=s.replace(old,new)
def block(start,stop,new):
    global s
    assert s.count(start)==1,(s.count(start),start); i=s.index(start); j=s.index(stop,i); s=s[:i]+new+s[j:]

# --- C.0
rep("(a) Let F be a bounded local gauge invariant observable. If all sides N_μ go to infinity with bounded ratios N_μ/N_ν, then <F>_N converges.",
    "(a) Let F be a bounded local gauge invariant observable. If all sides N_μ go to infinity, in whatever way, then <F>_N converges.")
rep("(c) *Positive temperature.* Let k >= 1 and give one direction μ the fixed side L = 2^k n_μ. If the other sides go to infinity with bounded ratios, the expectations of all bounded gauge invariant observables that are local up to winding around the direction μ converge.",
    "(c) *Positive temperature.* Let L >= 2n_μ be an integer and give the direction μ the fixed side L. If the other sides go to infinity, in whatever way, the expectations of all bounded gauge invariant observables that are local up to winding around the direction μ converge.")
rep("and the confinement also holds at the temperatures 1/(2^k n_μ), k >= 1 (and at 1/L for every large even L, see C.9).",
    "and the confinement also holds at every temperature 1/L with an integer L >= 2n_μ.")
rep("The factor 2 is there because the slices in the test have the side 2n_ν, and it cannot be improved in general. Example:",
    "The factor 2 is there because the slices in the test have the side 2n_ν, and it cannot be improved in general (the number 50 can, see C.9). Example:")
rep("in infinite volume and on the tori with four equal sides 2^kD, and confinement at the temperatures 1/(2^k D), k >= 1.",
    "in infinite volume and on the tori with four equal sides 2^kD, and confinement at every temperature 1/L with an integer L >= 2D.")
rep("By (c) the test must then fail for every box n that has 2^k n_μ = L for some k >= 1 and some μ. (I have not compared the boundary conditions.)",
    "By (c) the test must then fail for every box n that has the side n_μ <= L/2 in this direction. (I have not compared the boundary conditions.)")
rep("The result holds on the tori 2^kn themselves, which have equal sides if n has.","The result holds on the tori 2^kn themselves, k >= 1, which have equal sides if n has.")

# --- C.2: one side of arbitrary length
rep("For all d directions and N = n we have u = ε(n), and this is the proof of Theorem 1.\n",
"""For all d directions and N = n we have u = ε(n), and this is the proof of Theorem 1.

*One side of arbitrary length.* Let i ≠ j, let N be a box with integer sides, and let N' be the box with a side N'_j >= N_j in direction j and otherwise the same sides. Then
(Cc) d_i(N') <= (N'_j/N_j)[d_i(N) + S_j(E_iN)] + 2S_j(N).
Indeed, let λ and λ' be the top eigenvalues of T_j on the slices of N and of E_iN. Then Z(N') <= λ^{N'_j-N_j}Z(N), Z(N) = λ^{N_j}(1+S_j(N)) and Z(E_iN') >= λ'^{N'_j}. So d_i(N') <= N'_j(2 log λ - log λ') + 2 log(1+S_j(N)), and N_j(2 log λ - log λ') = d_i(N) - 2 log(1+S_j(N)) + log(1+S_j(E_iN)) <= d_i(N) + S_j(E_iN).
""")

# --- C.3 (b): sharper numbers for p > m
rep("Then y_{m-1} <= 0.02q_{m-1}, and y_p <= 0.001q_p for p >= m.",
    "Then y_{m-1} <= 0.02q_{m-1}, y_m <= 0.001q_m, and y_p <= 3·10^{-6}q_p for p >= m+1.")
rep("So y_m <= 2.42·0.0004q_m <= 0.001q_m, and by induction y_{p+1} <= 2.42·10^{-6}q_{p+1} <= 0.001q_{p+1} for p >= m.",
    "So y_m <= 2.42·0.0004q_m <= 0.001q_m, and by induction y_{p+1} <= 2.42·10^{-6}q_{p+1} for p >= m.")

# --- C.4: the box [k,k;2k+2,2k+2]
rep("The plane section of B has the area A = 2^{k+m}n_0n_1.",
    "Moreover (Ce) o[k,k;2k+2,2k+2] <= 0.036 q^{2^{2k-1}} (for d = 3: o[k,k;2k+2]).\nThe plane section of B has the area A = 2^{k+m}n_0n_1.")
rep("*Proof.* d = 4; for d = 3 there is one transverse step instead of two, and the errors are smaller. The claim is symmetric",
    "*Proof.* d = 4; for d = 3 there is one transverse step instead of two, and the errors are smaller. The first claim is symmetric")
rep("(ii) *The case p = k+m+1.* Put p' = k+m. By (Cd) and C.1 (a), g[k,m;p',p'] <= 2.7·10^{-4}Q. Now double the directions 2 and 3. Let y_l be the numbers of C.3 (b). By C.1 (d) for direction 2 and then for direction 3,",
    "(ii) *The case p = k+m+1.* Let p' >= k+m, and let y_l be the numbers of C.3 (b). Double the directions 2 and 3. By C.1 (d) for direction 2 and then for direction 3,")
rep("the last bound is Lemma C.2 for 𝓓 = {2,3} with s = 1. Since p'-1 = k+m-1 >= m, y_{p'-1} <= 0.001q_{p'-1} = 0.001Q. So\no(B) <= g(B) <= (9·2.7·10^{-4} + 0.0051)Q <= 0.01Q. ∎",
"""the last bound is Lemma C.2 for 𝓓 = {2,3} with s = 1. Take p' = k+m. By (Cd) and C.1 (a), g[k,m;p',p'] <= 2.7·10^{-4}Q, and since p'-1 = k+m-1 >= m, y_{p'-1} <= 0.001q_{p'-1} = 0.001Q. So
o(B) <= g(B) <= (9·2.7·10^{-4} + 0.0051)Q <= 0.01Q.

*Proof of (Ce).* For k = 1, o[1,1;4,4] <= 0.54d_1[1,1;4,4] <= 0.54·0.0041·4²q_1 <= 0.036q². Let k >= 2 and m = k, and use (ii) twice, with p' = 2k and p' = 2k+1. Now p'-1 >= 2k-1 >= m+1, so y_{p'-1} <= 3·10^{-6}Q. The first step gives g[k,k;2k+1,2k+1] <= (9·2.7·10^{-4} + 2·10^{-5})Q <= 0.0025Q, the second one o[k,k;2k+2,2k+2] <= g[k,k;2k+2,2k+2] <= (9·0.0025 + 2·10^{-5})Q <= 0.036Q. ∎""")

# --- C.6
block("**C.6 Lemma (one limit state).**","**C.7 Proof of Theorem 6.**",
"""**C.6 Lemma (one limit state).** Let F be a gauge invariant function of the links, |F| <= 1.
(a) Let N be a box, N_i even, M >= N_i an integer, and let F depend only on links in N_i/2 successive steps of direction i; it may wind around the other directions. Let N^+ and N^- be the boxes that have the side M and the side N_i/2 in direction i in place of N_i. Then |<F>_{N^+} - <F>_N| <= 4S_i(N^-).
(b) Let 𝓓 be a set of f >= 1 directions, N° a box with integer sides, u = u(N°) the number of Lemma C.2, and assume u <= 4^{1-f}/100. For k >= 0 let N^{(k)} be the box with the sides 2^kN°_i, i ∈ 𝓓, and N°_l, l ∉ 𝓓. Let N be a box with integer sides N_i >= 2N°_i for i ∈ 𝓓 and N_l = N°_l for l ∉ 𝓓. Let F depend only on links in N°_i successive steps of each direction i ∈ 𝓓; it may wind around the other directions. Then
|<F>_N - <F>_{N^{(1)}}| <= 25(4^f-1)u.
There is no upper bound on the sides of N.

*Proof.* (a) The three boxes have the same transfer operator T_i. Let t = N_i/2 and m ∈ {N_i,M}. As in 1.4, <F> = Tr(AT_i^{m-t})/Tr T_i^m with ‖A‖ <= λ_0^t. Let f = <Ω,AΩ>λ_0^{-t}, |f| <= 1, and s = S_i(N^-) = Σ_{j>=1}(λ_j/λ_0)^{N_i/2}. Since m-t >= N_i/2, λ_0^{-m}Tr(AT_i^{m-t}) = f + r with |r| <= s, and λ_0^{-m}Tr T_i^m = 1 + s' with 0 <= s' <= s. So <F> = (f+r)/(1+s') differs from f by |r - fs'|/(1+s') <= 2s, for both values of m.
(b) By induction on f. Put u_k = u(N^{(k)}), u_0 = u. By Lemma C.2 u_{k+1} <= 50u_k² <= u_k/2.
*Doublings.* Let k >= 1. Go from N^{(k)} to N^{(k+1)} by doubling the directions of 𝓓 one after the other. In the s-th step (s = 0,1,...) the box N^- of (a) is a box N^{(k-1)}(i,S) of Lemma C.2 with |S| = s. So by (a) and 1.2 (b) all steps together cost at most 4·0.54·(1+2.006+4.04+8.2)u_{k-1} <= 33u_{k-1}, and |<F>_{N^{(k)}} - <F>_{N^{(1)}}| <= 33(u_0+u_1+...) <= 66u for every k >= 1.
*The shortest side.* Let k >= 1 be the largest integer with 2^kN°_i <= N_i for all i ∈ 𝓓. There is a j ∈ 𝓓 with N_j < 2^{k+1}N°_j. Let N* be N^{(k)} with the side N_j in direction j. By (a) with M = N_j, |<F>_{N*} - <F>_{N^{(k)}}| <= 4S_j(N^{(k-1)}(j,∅)) <= 2.16u_{k-1} <= 2.2u. If f = 1, then N* = N, and the claim is proved.
*The other sides.* Let f >= 2, 𝓓' = 𝓓∖{j}, and let N°° be the box with the sides 2^{k-1}N°_i for i ∈ 𝓓', N_j in direction j and N°_l for l ∉ 𝓓. We apply the claim for f-1 to 𝓓', N°° and N. The box N^{(1)} that belongs to N°° is N*, and N_i >= 2N°°_i for i ∈ 𝓓'. We show that u(N°°) <= 4u. Then the claim for f-1 gives
|<F>_N - <F>_{N^{(1)}}| <= 66u + 2.2u + 25(4^{f-1}-1)·4u <= 25(4^f-1)u.
Let i ∈ 𝓓'. The number d_i in question is d_i(M'), where M' has the side 2^{k-1}N°_i in direction i, 2^kN°_l in the other directions of 𝓓', N_j in direction j, and N°_l for l ∉ 𝓓. Let M be M' with the side 2^kN°_j in direction j. So M = N^{(k-1)}(i,∅), d_i(M) <= u_{k-1} and E_iM = N^{(k)}. By 1.2 (c) d_j(E_iM) = d_j(N^{(k)}) <= 0.6u_{k-1}². The identity in 1.3 gives 2d_j(M) = 2d_i(M) - d_i(E_jM) + d_j(E_iM) <= 2u_{k-1} + 0.6u_{k-1}². So by 1.2 (b) S_j(M) <= 0.55u_{k-1} and S_j(E_iM) <= 0.01u_{k-1}. As N_j < 2·2^kN°_j, (Cc) gives
d_i(M') <= 2(u_{k-1} + 0.01u_{k-1}) + 1.1u_{k-1} <= 4u. ∎

""")

# --- C.7
rep("**C.7 Proof of Theorem 6.** (a) By (b1) the numbers","**C.7 Proof of Theorem 6.** (a) @@A@@")
i=s.index("@@A@@"); j=s.index("(b) Let (μ,ν) = (0,1) and N = 2^kn, k >= 1.",i)
s=s[:i]+"""Take all d directions for 𝓓 in C.6 (b) and N° = 2^{K-1}n, so that u = ε(2^{K-1}n) <= q_{K-1}/50. For large K, depending on the support of F only, it says that |<F>_N - <F>_{2^Kn}| <= 25·4^d ε(2^{K-1}n) sup|F| for all boxes N with N_μ >= 2^Kn_μ for all μ. The right side goes to 0 as K → ∞. So the numbers <F>_{2^Kn} form a Cauchy sequence. Let <F>_∞ be its limit. Then <F>_N → <F>_∞ when all sides of N go to infinity, in whatever way. This description of the limit does not use n, so every box that passes the test gives the same state. If θ is a symmetry of the lattice that preserves the couplings, then <F∘θ>_N is the expectation of F on the torus with permuted sides, so the limit is invariant. The gap is 1.4.
"""+s[j:]
rep("and <½ tr U_C>_N → <½ tr U_C>_∞ by (b1), because ½ tr U_C is a local","and <½ tr U_C>_N → <½ tr U_C>_∞ by (a), because ½ tr U_C is a local")
block("(c) Let (μ,ν) = (0,1), and let F be a bounded gauge invariant function of links","**C.8 Other groups and other charges.**",
"""(c) Let (μ,ν) = (0,1), let L >= 2n_0 be an integer and k >= 1 the integer with 2^kn_0 <= L < 2^{k+1}n_0. Write (L,b_1;b_2,b_3) (for d = 3: (L,b_1;b_2)) for the box with the side L in direction 0 and the sides 2^{b_i}n_i in the directions i >= 1. The number q is the one of C.3.
*Step 1. The numbers d_i for the side L.* This is the analogue of Lemma C.3.
- For m >= k let x^L_m be the maximum of the numbers d_i(L,b), i >= 1, with b_i = m and b_j = m+1 for j ∉ {0,i}. Then x^L_m <= 0.035q_m. For m = k let N be the box with the same b and the side 2^kn_0 in direction 0, and N' the one with the side L. By (Cc) with j = 0, d_i(N') <= 2[d_i(N) + S_0(E_iN)] + 2S_0(N). Here d_i(N) <= 0.004q_k by C.3 (a), and S_0(E_iN) <= 0.54ε(2^kn) <= 0.0108q_k. By 1.2 (c) and Lemma C.2 for all directions, d_0(N) <= 0.6(4.04ε(2^{k-1}n))² <= 0.004q_k, so S_0(N) <= 0.0022q_k. The sum is <= 0.035q_k <= 1/100. By Lemma C.2 for 𝓓 = {1,...,d-1}, 10x^L_{m+1} <= (10x^L_m)². So 10x^L_m <= (0.35q_k)^{2^{m-k}} <= 0.35q_m for all m >= k.
- For m >= k+1 and p >= m-1 let y^L_p be the maximum of d_2(L,m;p,p+1) and d_3(L,m;p+1,p) (for d = 3: d_2(L,m;p)). Then y^L_{m-1} <= x^L_{m-1} <= 0.035q_{m-1}. By Lemma C.2 for 𝓓 = {2,...,d-1}, y^L_m <= 2.42·0.035²q_m <= 0.003q_m and then y^L_p <= 3·10^{-5}q_p for p >= m+1.
- For m >= k and p >= m+1, d_1(L,m;p,p) <= 0.036·4^{p-m-1}q_m. The proof is that of C.3 (c), with the numbers y^L (for m+1 in place of m) in place of y': v_{p+1} <= 4v_p + (2·0.6·0.035² + 0.003)q_p <= 4v_p + 0.0045q_p, so v_p <= 4^{p-m-1}(0.035 + 0.064·0.0045)q_m.

*Step 2. The odd part.* Put X_m := q^{2^{m-1}L/n_0}. For all m >= k
(Cf) o(L,m;k+m+2,k+m+2) <= 0.037X_m.
*The case m = k.* Let p = 2k+2 and L = (1-s)2^kn_0 + s2^{k+1}n_0, 0 <= s < 1. The boxes [k,k;p,p], (L,k;p,p) and [k+1,k;p,p] have the same transfer operator T_0. By (Ca) and Hölder's inequality M ↦ log Tr T_0^M(1-C_1)/2 is convex. Moreover Z(L,k;p,p) >= λ_0^L, Z[k,k;p,p] = λ_0^{2^kn_0}(1+S_0[k,k;p,p]), and S_0[k+1,k;p,p] <= S_0[k,k;p,p]. This gives
o(L,k;p,p) <= o[k,k;p,p]^{1-s} o[k+1,k;p,p]^s (1+S_0[k,k;p,p]).
By (Ce) and Proposition C.4 the product of the first two factors is at most 0.036q^{(1-s)2^{2k-1}+s2^{2k}} = 0.036X_k. By C.3 (c), with the directions 0 and 1 exchanged, S_0[k,k;p,p] <= 0.54·0.0041·4^{k+1}q_k <= 0.009, since 4^kq_k <= 4^k2^{-2^k} <= 1. So (Cf) holds for m = k.
*From m-1 to m, m >= k+1.* Let B' = (L,m-1;k+m+1,k+m+1). By Step 1 d_1(B') <= 0.036·4^{k+1}q_{m-1} <= 0.144. So by C.1 (c) o(L,m;k+m+1,k+m+1) <= e^{0.144}(0.037X_{m-1})² <= 0.0016X_m, and g is at most 2.2·0.0016X_m <= 0.0036X_m there. Now double the directions 2 and 3 as in (ii) of the proof of C.4, with p' = k+m+1:
o(L,m;k+m+2,k+m+2) <= g(L,m;k+m+2,k+m+2) <= 9·0.0036X_m + 5.006y^L_{k+m} <= 0.037X_m.
Here y^L_{k+m} <= 3·10^{-5}q_{k+m} because k+m >= m+1, and q_{k+m} = q^{2^{k+m}} <= X_m because L/n_0 < 2^{k+1}.

*Step 3. Conclusion.* Let F be a bounded gauge invariant function of links that lie in a bounded region up to translations in direction 0. Use C.6 (b) with 𝓓 = {1,...,d-1} and for N° the box with the sides L and 2^mn_i, i >= 1. Then u(N°) = x^L_m → 0 as m → ∞. So, as in (a), <F>_N converges when the sides N_i, i >= 1, go to infinity in whatever way. For the limit of <χ(x)χ(x+Re_1)>_N we may therefore use the boxes in (Cf). By C.5 (a), for 2^mn_1 >= 2R,
0 <= <χ(x)χ(x+Re_1)> <= 2(0.037X_m)^{R/(2^mn_1)} <= 2q^{LR/(2n_0n_1)}.
For q = 50 ε(n) the right side is 2e^{-σ_{01}LR}. ∎

*Remark (spatial loops at positive temperature).* Keep the side L >= 2n_0 of direction 0 fixed and regard the theory as one in the d-1 directions 1,...,d-1; direction 0 is now an internal label. The lemmas of Section 1 and of this appendix hold for it, because they never use more than the transfer operators in the directions that occur (if only two directions are left, there are no transverse doublings in C.4). By Step 1 its number ε at the box (2^kn_1,...,2^kn_{d-1}) is x^L_k <= 0.035q_k <= 1/100. So Theorem 1 and Theorem 6 (b), applied to it, say that in the state of (c) correlations decay exponentially in the directions i >= 1, and that the Wilson loops in the planes (μ,ν) with μ, ν ≠ 0 have an area law with a string tension of at least log(1/(50x^L_k))/(2·4^kn_μn_ν) >= 0.41/(4^kn_μn_ν). For the isotropic theory and L >= 2D this is >= 0.41/L².

""")

# --- C.8
rep("*Changes in the proof.* Theorem 1 and C.2, C.3, C.6 use only 1.5 and gauge invariance.",
    "*Changes in the proof.* Theorem 1 and C.2, C.3, C.6 use only 1.5, gauge invariance and the fact that the kernels of the transfer operators are positive functions (for the bound on ‖A‖ in 1.4 and C.6 (a)).")
rep("Hence Proposition C.4 holds with the same numbers.",
    "Hence Proposition C.4 holds with the same numbers, and so do Steps 1 and 2 in C.7 (c), where the convex function is now M ↦ log Σ_{ω≠1}(trace of T_0^M over the functions with C_1ψ = ωψ).")

# --- C.9
i=s.index("(c) is stated for the sides L = 2^kn_μ."); s=s[:i]+"""The constants are not optimal. The referee of version 8 of this text (Section 18) finds with the same lemmas that σ_{μν} can be replaced by log(1/(30 ε(n)))/(2n_μn_ν) >= 0.60/(n_μn_ν) in the infinite volume statement (b), and in (c) for L = 2^kn_μ. I have not written this out. The string tension in the remark at the end of C.7 is also not optimal: at L = 2^kn_0 one expects the same σ_{μν} as at zero temperature.
"""
assert "@@" not in s and "(b1)" not in s and "(b2)" not in s and "bounded ratios" not in s
open(p,'w',encoding='utf-8').write(s); print(len(s.encode('utf-8')))

# --- q0
p='anchor3/q0.md'; s=open(p,encoding='utf-8').read()
rep("Then the torus states converge on all local gauge invariant observables to one limit state when the sides go to infinity with bounded ratios.",
    "Then the torus states converge on all local gauge invariant observables to one limit state when all sides go to infinity, in whatever way.")
rep("The test also gives confinement at the temperatures 1/(2^k n_μ), k >= 1, with the same σ.",
    "The test also gives confinement at every temperature 1/L with an integer L >= 2n_μ, with the same σ.")
open(p,'w',encoding='utf-8').write(s)
