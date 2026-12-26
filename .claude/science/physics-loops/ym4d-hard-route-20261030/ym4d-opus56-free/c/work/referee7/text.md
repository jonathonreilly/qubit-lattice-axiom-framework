# A volume-uniform gap for SU(2) lattice gauge theory with very unequal couplings, five of six planes weakly coupled

## 0. Statements

**Setting.** G = SU(2) with normalized Haar measure. For b >= 0 put w_b(U) = exp(-b(1 - ½ tr U)). A box is n = (n_0,...,n_{d-1}), d = 3 or 4, n_μ >= 1,
with the periodic lattice Λ_n = Π Z/n_μ. Link variables U_μ(x) ∈ G, plaquettes U_{μν}(x) = U_μ(x) U_ν(x+e_μ) U_μ(x+e_ν)^{-1} U_ν(x)^{-1}. (For a side 1 or 2 the
lattice is the formal torus: links are labelled by (x,μ).) Couplings depend on the plane only:

- β_L on the plane (0,1) ("longitudinal"),
- β_M on the planes (0,i), (1,i), i >= 2 ("mixed": four planes for d = 4, two for d = 3),
- β_T on the plane (2,3) (d = 4 only).

Z(n) = ∫ Π_{x, μ<ν} w_{β_{μν}}(U_{μν}(x)) dU. The isotropic Wilson theory is β_L = β_M = β_T. Large β is weak coupling.

**Gap.** For a direction i let T_i be the transfer operator (Section 1) on the periodic slice with sides (n_j)_{j≠i}, restricted to gauge invariant functions, with eigenvalues λ_0 > λ_1 >= ....
"The theory has a volume-uniform gap with rates (m_i) from the box n" means: for every k >= 1 and every i, on the slice with sides (2^k n_j)_{j≠i}, λ_1/λ_0 <= e^{-m_i}.
An eigenvalue ratio 0 counts as rate +∞. For the face model of Theorem 2, T_i is the operator of 2.1 on all functions. (If the gap comes from Theorem 1, then every limit of the torus states on the boxes 2^k n has, in each direction i, a transfer gap of at least m_i on all local gauge invariant observables, see 1.4.)

**The two-dimensional model.** For β > 0 let W_β(L,n) = ∫ Π_{bonds <xy> of Z_L × Z_n} w_β(U_x U_y^{-1}) Π dU_x. This is the two-dimensional O(4) model (= SU(2) principal chiral model) on a torus.
Let Δ_β(n) = 4 log W_β(n,n) - log W_β(2n,2n). Theorem A in Appendix A says that for every β > 0 there is an even r >= 4 with Δ_β(r) <= 2^{-10}. Let r(β) be the least such r and put 𝖡(β) = 1 + β + log r(β) < ∞. Appendix A also gives 𝖡(β) <= C(1+β)².
(A sharper statement is in OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", 23 September 2026, Theorem 3.1: log r(β) <= C(1+β); and in the proof of its Theorem 9.2 the number 2^{-10} is reached at a size of fixed physical length along their continuum trajectory, so there r(β) is of the order of the correlation length β^{-1/2}e^{πβ}.
We call this [OA]. It is a posted, unrefereed paper. It is used below only in comments, never in a proof.)

**Theorem 1 (box criterion).** Let ε(n) = max_i [2 log Z(n_i; 2n_j) - log Z(2n_i; 2n_j)], where (n_i; 2n_j) is the box with side n_i in direction i and 2n_j in the other directions j.
If ε(n) <= 1/100, then ε(2n) <= 50 ε(n)², and the theory has a volume-uniform gap from the box n with m_i = (1/n_i) log(1/(50 ε(n))). No symmetry between the directions is needed: any box shape, any couplings β_{μν} >= 0.

**Theorem 2 (the face β_L = ∞), d = 4.** The face model is defined by setting the links U_0, U_1 to 1. It consists of SU(2) spins U_i(x,y), i = 2, 3, x ∈ Z², y ∈ Z², with weight
Π w_{β_M}(U_i(x+e_μ,y) U_i(x,y)^{-1}) Π w_{β_T}(U_{23}(x,y)). For every β_M > 0 and 0 <= β_T <= 3·10^{-5} r(β_M)^{-2} it has a volume-uniform gap from the box (2r,2r,1,1), r = r(β_M), with rates >= 0.8/r in the directions 0, 1 and >= 1.6 in the directions 2, 3.
(This is a definition, not the limit β_L → ∞ of the theory on a torus. That limit keeps flat connections with holonomy, that is winding electric flux without energy, and has no gap on a finite slice.)

**Theorem 3 (large finite β_L).** There is an absolute constant K such that for every β_M > 0, every β_L >= K 𝖡(β_M)^{10} r(β_M)² and every 0 <= β_T <= 3·10^{-5} r(β_M)^{-2}
the four-dimensional theory has a volume-uniform gap, with rates >= 0.01 β_L^{-1/2} in the directions 0, 1 and >= 0.008 in the directions 2, 3. The box is (a,a,M,M) with a = 2^{k+1} r(β_M) and M the power of 2 in [4k,8k), where k is the least integer >= 1 with a² >= Mβ_L (then a² < 4Mβ_L).
For d = 3, where there is no β_T, the same holds for every β_M > 0 and every β_L >= K 𝖡(β_M)^{10} r(β_M)², from the box (a,a,M).

**Corollary (anisotropic Wilson action).** Let β_L = βξ², β_M = β and, for d = 4, β_T = β/ξ². (With transverse lattice spacing ξ times the longitudinal one, this action has an isotropic classical continuum limit.) There is an absolute constant K' such that for every β > 0 and every ξ >= K'𝖡(β)^5(1+β^{-1/2}) r(β) the theory has a volume-uniform gap, with rates >= 0.01 β^{-1/2}/ξ in the directions 0, 1 and >= 0.008 in the directions 2, 3.
So at every bare coupling β, however weak, there is a gap if the bare anisotropy ξ is large enough.
*Proof.* β_L >= K'²𝖡(β)^{10}r(β)² because β(1+β^{-1/2})² >= 1, and β_T <= K'^{-2}r(β)^{-2} because β <= 𝖡(β)^{10}. Take K'² >= max(K, 10^5). ∎

**Theorem 4 (static charges on the face β_L = ∞, every β_T).** Let d = 3 or 4. For every β_M > 0 there is a power of two s = s(β_M) <= exp(C(1+β_M)²), C absolute, such that for every β_T ∈ [0,∞), every transverse torus Y with all M_i >= 2 and longitudinal sides in 2sN the face model has these two properties.
(a) Every state in the directions 0 and 1 that is orthogonal to the functions invariant under the transverse gauge rotations h ∈ G^Y (that is, every state that contains a static charge) lies at least (log 4)/s above the vacuum. (b) A Wilson loop in a mixed plane with length T in direction 0, T at most half the side, and any width R < M_i is at most 8·4^{-T/s}.
The same is true for a frozen transverse plane, "β_T = ∞" with trivial holonomies, and for d = 4 then also with the roles of the planes (0,1) and (2,3) exchanged. Nothing is claimed about the gauge invariant states. For β_T > 3·10^{-5}r(β_M)^{-2} their gap is open.
This is a case of a statement on two-dimensional models with an SU(2) symmetry (Theorem B in Appendix B, where the precise formulations and the proofs are). The decay of charged correlations in such models is not new: D. Z. Liu posted a more general theorem with a better rate on 1 October 2026 (unrefereed; see the beginning of Appendix B). My proof is independent of his paper.

All statements are unconditional: apart from classical theorems that are named where they are used, everything is proved in this text.

For each β_M the region of Theorem 3 contains all (1/β_L, β_T) with 0 < 1/β_L < δ, 0 <= β_T < δ, for some δ(β_M) > 0. (On the face 1/β_L = 0 itself Theorem 2 applies. The rate in the directions 0, 1 in Theorem 3 goes to 0 as β_L → ∞, so no gap uniform up to the face is proved in these directions.) In d = 4 five of the six plaquette planes, and in d = 3 all three, may have a coupling β as large as one likes. But the couplings must be very unequal: β_L has to be at least of order r(β_M)², which is exponentially large in β_M,
and the transverse correlation length is at most an absolute number of lattice units (Section 9). For compact U(1) the matter fields U_i are XY models; at large β_M they have no gap (Fröhlich-Spencer), Theorem A fails, and Theorem 2 is false. Section 8 says exactly where the group enters.

**What this is not.** In Theorems 2 and 3 the plane (2,3) is strongly coupled, β_T <= 3·10^{-5} r(β_M)^{-2}. Theorem 4 has no such restriction, but it is a statement on the face only and only on states with static charges, so it is not a mass gap. The isotropic theory at weak coupling is not covered and no route to it is claimed.

**Idea of the proof of Theorem 3.** By Theorem 1 one box is enough. The box (a,a,M,M) has a much larger than r(β_M) and M of order log(a/r). Electric flux winding around the box is then suppressed by e^{-cM}.
The remaining fluctuations of the longitudinal gauge field are so weak that they act on the matter fields U_2, U_3 as a second order perturbation. It shifts the vacuum energy by an amount proportional to the volume, which cancels in the box criterion,
and all other effects are small. The shift is found from above and from below with the same constant, because the response of the matter vacuum to a small twist does not depend on the twist already present or on the length of the circle (Lemma 3.5).

## 1. Transfer operators and the box criterion

**1.1 Transfer operators.** Fix a direction μ. Let 𝓗 = L²(G^{links of the slice orthogonal to μ}), V(U) = Σ_{plaquettes p in the slice} β_p (1 - ½ tr U_p), and let K be the operator with kernel Π_{ν≠μ, x} w_{β_{μν}}(U_ν(x) U'_ν(x)^{-1}).
Let R(g) be the gauge rotation of functions on the slice and P = ∫ R(g) dg. The links in direction μ between two slices act as a gauge rotation of one of them, so
Z(n) = Tr T_μ^{n_μ} with T_μ = P e^{-V/2} K e^{-V/2}, and P commutes with V and K.

w_b is a class function with w_b(U) = w_b(U^{-1}); exp((b/2) tr U) is a power series in the character tr U with non-negative coefficients, so convolution with w_b is a non-negative operator (eigenvalue ∫ w_b χ_j/(2j+1) >= 0 on spin j). Hence K >= 0 and
T_μ >= 0. T_μ has a continuous, strictly positive kernel on a compact space. Since T_μ >= 0 it is trace class (Mercer), and by positivity of the kernel its top eigenvalue is simple. T_μ does not depend on n_μ.

**1.2 Lemma.** Let Z(n) = Tr T^{m} with T >= 0 trace class, m = n_i. Put d_i(n) = 2 log Z(n) - log Z(E_i n), where E_i doubles side i, and S_i(n) = Tr (T/λ_0)^m - 1.
(a) d_i(n) >= 0. (b) If d_i(n) <= 1/10, then S_i(n) <= 0.54 d_i(n). (c) If d_i(n) <= 1/10, then d_i(E_i n) <= 0.6 d_i(n)².

*Proof.* Let S = S_i(n), S' = S_i(E_i n). With x_k = (λ_k/λ_0)^m ∈ [0,1], S = Σ_{k>=1} x_k, S' = Σ_{k>=1} x_k² <= min(S, S²), and e^{d_i(n)} = (1+S)²/(1+S'). This gives (a). If S >= 1, then e^{d} >= (1+S)²/(1+S) >= 2, which contradicts d <= 1/10. So S < 1 and
e^d >= (1+S)²/(1+S²) = 1 + 2S/(1+S²) >= 1 + S, so S <= e^{0.1} - 1 < 0.106; then 2S <= (1+0.0113)(e^d - 1) <= 1.0113·1.0518 d, i.e. S <= 0.54 d. For (c), d_i(E_i n) = log[(1+S')²/(1+S'')] <= 2 log(1+S') <= 2S' <= 2S² <= 0.6 d². ∎

**1.3 Lemma.** For i ≠ j: d_i(E_j n) = 2 d_i(n) - 2 d_j(n) + d_j(E_i n) <= 2 d_i(n) + d_j(E_i n).

*Proof.* Both d_i(E_j n) - 2 d_i(n) and d_j(E_i n) - 2 d_j(n) equal -[4L(n) - 2L(E_i n) - 2L(E_j n) + L(E_iE_j n)] with L = log Z. Use d_j(n) >= 0. ∎

**Proof of Theorem 1 (d = 4; for d = 3 there is one step less).** Let ε = ε(n) <= 1/100, so d_i(n_i; 2n_j,2n_k,2n_l) <= ε for each i. Let {i,j,k,l} be all four directions.
1. d_i(2n) <= 0.6 ε² for every i (1.2 (c)).
2. By 1.3 with the box (n_i; 2n_j,2n_k,2n_l): d_i(n_i; 4n_j,2n_k,2n_l) <= 2ε + d_j(2n) <= 2ε + 0.6ε² <= 2.006 ε. This holds for every ordered pair (i,j).
3. d_i(n_i; 4n_j,4n_k,2n_l) <= 2(2.006ε) + d_k(2n_i,4n_j,2n_k,2n_l). The last term is, by 1.2 (c) in direction k and step 2, <= 0.6 (2.006ε)² <= 2.42 ε². Total <= 4.04 ε.
4. d_i(n_i; 4n_j,4n_k,4n_l) <= 2(4.04ε) + d_l(2n_i,4n_j,4n_k,2n_l) <= 8.08ε + 0.6(4.04ε)² <= 8.2 ε <= 1/10.
5. d_i(2n_i; 4n_j,4n_k,4n_l) <= 0.6 (8.2ε)² <= 50 ε².
So ε(2n) <= 50ε² <= ε/2, and by induction 50 ε(2^k n) <= (50ε)^{2^k}. By 1.2 (b) on the box (2^k n_i; 2^{k+1} n_j): (λ_1/λ_0)^{2^k n_i} <= S_i <= 0.54 ε(2^k n) <= (50ε)^{2^k}, for the slice with sides 2^{k+1} n_j, k >= 0. Take the root. ∎

**1.4 Infinite volume.** Assume ε(n) <= 1/100, as in Theorem 1. Let F, G be bounded gauge invariant observables supported in slabs of thickness t_F, t_G orthogonal to direction i, with ℓ steps of T = T_i between them. On the torus 2^k n let m = 2^k n_i. The slab with F inserted is an operator A_F whose kernel is bounded in modulus by ‖F‖_∞ times
the kernel of T^{t_F}, so ‖A_F‖ <= ‖F‖_∞ λ_0^{t_F}; the same for G. Then <FG> = Tr(A_F T^ℓ A_G T^{m'})/Tr T^m with m' = m - ℓ - t_F - t_G. Write (T/λ_0)^{m'} = p + R', p the vacuum projection. For large k, m' >= m/2, so the trace norm of R' is at most
Σ_{j>=1}(λ_j/λ_0)^{m/2} = S_i(2^{k-1}n_i; 2^k n_j) <= 0.54 ε(2^{k-1}n) -> 0 (k → ∞), and Tr T^m/λ_0^m -> 1. Hence <FG> = λ_0^{-t_F-t_G-ℓ}<Ω,A_F T^ℓ A_GΩ> + o(1), the same with F or G replaced by 1, and by the bound on λ_1/λ_0
|<FG> - <F><G>| <= ‖F‖_∞‖G‖_∞ e^{-m_iℓ} + o(1).
So every limit state clusters exponentially at rate m_i in direction i, for all local gauge invariant F, G. By reflection positivity (G the reflection of F) the reconstructed transfer operator has no spectrum in (e^{-m_i},1) on the space generated by local gauge invariant observables. ∎

**1.5 Remark.** Theorem 1 uses only this: Z(n) = Tr T_i^{n_i} for each direction i, with T_i >= 0 trace class and independent of n_i.

## 2. The face β_L = ∞ (Theorem 2)

**2.1 Positivity in all four directions.** Let Z_f(n) be the partition function of the model in Theorem 2 on the periodic box n = (n_0,n_1,n_2,n_3). In the directions 0 and 1 it is a nearest neighbour spin model, and Z_f(n) = Tr(e^{-V/2}Ke^{-V/2})^{n_0} as in 1.1 without P.
Direction 2: the slice carries the spins Φ = (U_3(x,y_3)). The spins U_2(x,y_3) =: g(x,y_3) between two slices enter through
𝔴(g) = Π_{x,μ,y_3} w_{β_M}(g(x+e_μ,y_3) g(x,y_3)^{-1}) and Π w_{β_T}(g(x,y_3) U_3'(x,y_3) g(x,y_3+1)^{-1} U_3(x,y_3)^{-1}).
So Z_f(n) = Tr T_2^{n_2}, T_2 = e^{-V_3/2} 𝒲 K_T e^{-V_3/2}, where V_3 is the β_M-energy of Φ in the slice, K_T is convolution with w_{β_T} in every U_3, and 𝒲 = ∫ 𝔴(g) R(g) dg with R(g) the rotation U_3(x,y_3) → g(x,y_3)U_3(x,y_3)g(x,y_3+1)^{-1}.
- The function (g_1,g_2) ↦ ½ tr(g_1 g_2^{-1}) on G×G equals <v,(g_1 ⊗ ḡ_2)v> with v = 2^{-1/2} Σ_a e_a⊗e_a. So it is positive definite. Products, sums with positive coefficients and exponentials of positive definite functions are positive definite, so 𝔴 is a positive definite function on the group Π_{x,y_3} G.
- For a positive definite continuous φ on a compact group and a unitary representation R, ∫ φ(g) <ψ,R(g)ψ> dg >= 0, because φ(g)<ψ,R(g)ψ> is positive definite and the integral of a positive definite function is the squared norm of an invariant component. So 𝒲 >= 0.
- K_T >= 0 commutes with every R(g), hence with 𝒲. So 𝒲K_T >= 0 and T_2 >= 0. Its kernel is continuous and strictly positive.
Direction 3 is the same. By 1.5, Theorem 1 holds for Z_f.

**2.2 The base box.** At β_T = 0 the 2 n_2 n_3 sheets (one for each transverse link) decouple: Z_f(n) = W(n_0,n_1)^{2 n_2 n_3}, W = W_{β_M}. Let r = r(β_M) and ζ_0 := 2 log W(r,2r) - log W(2r,2r). Since W(r,2r) <= W(r,r)², ζ_0 <= Δ(r) <= 2^{-10}. Applying 1.2, 1.3 to W:
2 log W(r,4r) - log W(2r,4r) <= 2ζ_0 + 0.6ζ_0², hence ζ_1 := 2 log W(2r,4r) - log W(4r,4r) <= 0.6(2.001ζ_0)² <= 2.5 ζ_0² <= 2.5·2^{-20}.
Take n = (2r,2r,1,1). At β_T = 0: in the directions 0, 1 the bracket in ε(n) is 2·2·2·ζ_1 = 8ζ_1 <= 2·10^{-5}. In the directions 2, 3 it is 0, because log Z_f is linear in n_2 and in n_3.

**2.3 Positive β_T.** Each factor w_{β_T} lies in [e^{-2β_T},1]. So log Z_f(n;0) - 2β_T|Λ_n| <= log Z_f(n;β_T) <= log Z_f(n;0), and each bracket in ε(n) grows by at most 2β_T |Λ_{2n}| = 2β_T (4r)²·4 = 128 β_T r².
For β_T r² <= 3·10^{-5}: ε(n) <= 2·10^{-5} + 3.84·10^{-3} < 1/100 and 50ε(n) < 1/5. Theorem 1 gives the rates log 5/(2r) > 0.8/r and log 5 > 1.6. ∎

**2.4 Three dimensions.** For d = 3 the face model is Z_f(n_0,n_1,n_2) = W(n_0,n_1)^{n_2}. The slice orthogonal to direction 2 carries no variables, so T_2 is the number W(n_0,n_1). For the box (2r,2r,1) the brackets are 2ζ_1 in the directions 0, 1 and 0 in direction 2.
So in both dimensions, with R := 2r and 50 ε <= 1/5, the face model satisfies the hypothesis of Theorem 1 for the box (R,R,1,1) (d = 4) or (R,R,1) (d = 3).

## 3. The matter fields with a twist

**3.0 Conventions.** Fix β = β_M > 0, r = r(β), 𝖡 = 𝖡(β) = 1+β+log r, R = 2r (even, >= 8), a_k = 2^k R, and for d = 4 also 0 <= β_T <= 3·10^{-5} r^{-2}. Let 𝖽 = d - 2 ∈ {1,2}, and let Y = Π_{i>=2} Z/M_i be the transverse torus, always with all M_i >= 2.
A link of Y is ℓ = (y,i); it joins y to y' = y+e_i ≠ y. There are 𝖽|Y| links, and every y belongs to exactly 2𝖽 different links, 𝖽 times as the left end and 𝖽 times as the right end.
W_Y(L,n) := Z_f(L,n,(M_i)) is the partition function of the face model of Section 2; it is symmetric in L and n. The letter r without an index always means r(β_M). C, c > 0 denote absolute constants, which may change from line to line.

**3.1 The untwisted system.** On the circle Z_n with sites t the variables are U_ℓ(t) ∈ G. Let K be convolution with w_β in every variable, V(U) = β Σ_{ℓ,t}(1 - ½ tr U_ℓ(t+1)U_ℓ(t)^{-1}) + β_T Σ_{t,y}(1 - ½ tr U_{23}(t,y)) (no second term for d = 3), and
t_n = K^{1/2}e^{-V}K^{1/2}. Then W_Y(L,n) = Tr t_n^L = Tr t_L^n. Let λ(n) = λ_Y(n) be the top eigenvalue of t_n and S_Y(L;n) = Tr(t_n/λ(n))^L - 1, which decreases in L.

Fix b >= 1, M = 2^b, let 𝒴 be the set of transverse tori with all M_i ∈ {M,2M}, and let s_k be the largest S_Y(L;n) with Y ∈ 𝒴 and L, n ∈ {a_k,a_{k+1},a_{k+2}}.

**Lemma 3.1.** Let k >= b. (a) s_k <= 5^{-2^k}. For d = 4 moreover:
(b) 2 log W_{(M,2M)}(a_{k+1},a_{k+1}) - log W_{(2M,2M)}(a_{k+1},a_{k+1}) <= 4^k 5^{-M}.
(c) Let M >= max(8,4k), M_3 ∈ {M,2M}, and let 1 = μ_0 > μ_1 >= ... be the eigenvalues, divided by the largest one, of the transfer operator T_2 of 2.1 on the slice with sides a_{k+1}, a_k in the directions 0, 1 (in either order) and M_3 in direction 3.
Then Σ_{i>=1} μ_i^{M/2} <= 1 and μ_1 <= 2/5.
For d = 3 the left side of (b) is 0 (with M, 2M in place of (M,2M), (2M,2M)), and T_2 is a number, so (c) holds with μ_i = 0 for i >= 1.

*Proof.* Notation as in Section 1, for the face model. By 2.2 - 2.4 and Theorem 1, ε_i := ε(2^i(R,R,1,1)) <= 5^{-2^i}/50 for i >= 0.
(a) Let i = b-1. The box 2^i(R,R,1,1) is (a_i,a_i,M/2,M/2). For Y ∈ 𝒴 its sides are 2 or 4 times M/2, so steps 2 and 3 in the proof of Theorem 1 give 𝔭_i := max_{Y∈𝒴} d_0(a_i; a_{i+1},Y) <= 4.04 ε_i <= 0.081·5^{-2^i} <= 0.017. As in 2.2, by 1.3 and 1.2 (c), for fixed Y:
d_0(a_l; 4a_l,Y) <= 2𝔭_l + 0.6𝔭_l² <= 2.02 𝔭_l, so 𝔭_{l+1} = max_Y d_0(2a_l; 4a_l,Y) <= 0.6 (2.02 𝔭_l)² <= 2.5 𝔭_l² as long as 𝔭_l <= 0.02. By induction 2.5𝔭_l <= (2.5𝔭_i)^{2^{l-i}} <= 0.21·5^{-2^l}, i.e. 𝔭_l <= 0.084·5^{-2^l} for all l >= b-1.
S_Y(L;n) decreases in L, so it is enough to take L = a_k. For n = 2a_k: S <= 0.54𝔭_k. For n = 4a_k: S <= 0.54·2.02𝔭_k. For n = a_k: S_Y(a_k;a_k) = S_Y(2a_{k-1};2a_{k-1}) <= S_Y(a_{k-1};2a_{k-1})² <= (0.54𝔭_{k-1})². All are <= 5^{-2^k}.
(b) Write D_l(M';M_3) for d_2 of the box (a_l,a_l,M',M_3). By 1.3 with i = 2 and j = 0, then j = 1,
D_{l+1}(M';M_3) <= 4D_l(M';M_3) + 2d_0(a_l; a_l,2M',M_3) + d_1(a_l; a_{l+1},2M',M_3). Since d_0(L;n,Y) = 2 log(1+S_Y(L;n)) - log(1+S_Y(2L;n)) <= 2S_Y(L;n), this is <= 4D_l(M';M_3) + 6s_l if (2M',M_3) ∈ 𝒴 and l >= b.
For M' = M, M_3 = 2M start at l = b+1: D_{b+1}(M;2M) is the bracket of the box 2^b(R,R,1,1) in direction 2, so it is <= ε_b <= 5^{-M}/50. Hence D_{k+1}(M;2M) <= 4^{k-b}[5^{-M}/50 + 6Σ_{l>b}4^{b-l}5^{-2^l}] <= 4^{k-b}[5^{-M}/50 + 2·5^{-2M}] <= 4^k5^{-M}.
(c) Take M' = M/2. By step 2 in the proof of Theorem 1, D_b(M/2;M_3) <= 2.006 ε_{b-1} <= 0.041·5^{-M/2}. So D_k(M/2;M_3) <= 4^{k-b}[0.041·5^{-M/2} + 6Σ_{l>=b}4^{b-l-1}5^{-2^l}] <= 4^{k-b}·0.05·5^{-M/2} (M >= 8), and one more step gives
d_2(M/2; a_{k+1},a_k,M_3) <= 2D_k(M/2;M_3) + 2s_k <= 0.06·4^k5^{-M/2} <= 0.06·(4/25)^k, because M >= 4k. By 1.2 (b) Σ_{i>=1}μ_i^{M/2} <= 4^k5^{-M/2} <= 1, and μ_1 <= (4^k5^{-M/2})^{2/M} = 4^{2k/M}/5 <= 2/5. For d = 3, log Z_f is linear in M_2. ∎

**3.2 Twists.** For h = (g_y)_{y∈Y} ∈ 𝔾 := G^Y let V_h be V with the bonds between t = 0 and t = 1 replaced by β(1 - ½ tr(g_yU_ℓ(1)g_{y'}^{-1}U_ℓ(0)^{-1})), ℓ = (y,i), and t_{n,h} = K^{1/2}e^{-V_h}K^{1/2}. More generally let the system live on a circle with a background A = (A_y(t)), with bonds
β(1 - ½ tr(A_y(t)U_ℓ(t+1)A_{y'}(t)^{-1}U_ℓ(t)^{-1})). A site dependent rotation U_ℓ(t) → c_y(t)U_ℓ(t)c_{y'}(t)^{-1} commutes with K, leaves tr U_{23}(t,y) invariant, and with a suitable c brings the background to a twist h with g_y conjugate to the ordered product Π_tA_y(t). Let λ_0(h;n) > λ_1(h;n) >= ... be the eigenvalues of t_{n,h}.
On L²(G^{links × Z_L}) let (R(h)ψ)(U) = ψ((g_y^{-1}U_ℓ(x)g_{y'})_{ℓ,x}), the same rotation at all sites x. It commutes with K, V and t_L. The operator e^{-V/2}Ke^{-V/2} has a strictly positive continuous kernel, so its normalized top eigenvector ω > 0 is unique and R(h)ω, again a positive top eigenvector, equals ω; the top eigenvector of t_L is a multiple of K^{1/2}e^{-V/2}ω, so R(h) fixes it too.

Reading the L×n torus in the other direction gives Tr t_{n,h}^L = Tr(t_L^nR(h)). Since |Tr(ρR(h))| <= Tr ρ for trace class ρ >= 0, and R(h) fixes the top eigenvector of t_L,

(3.1) |Tr t_{n,h}^L - λ(L)^n| <= λ(L)^nS_Y(n;L), and Tr t_{n,h}^L <= W_Y(L,n).

**Lemma 3.2.** Let k >= max(b,2), Y ∈ 𝒴, n, L ∈ {a_k,a_{k+1}}, h ∈ 𝔾, s = s_k. Then λ_0(h;n) <= λ(n), λ_0(h;n)^L >= (1-3s)λ(n)^L, Σ_{i>=1}λ_i(h;n)^L <= 4sλ(n)^L, and λ_1(h;n) <= ρλ(n) with ρ := e^{-1/R}.

*Proof.* The second part of (3.1) for L → ∞ gives λ_0(h;n) <= λ(n). Next, λ_0(h;n)^L >= Tr t_{n,h}^{2L}/Tr t_{n,h}^L. By (3.1) the numerator is at least λ(2L)^n(1-s), and λ(2L)^n = W_Y(2L,n)/(1+S_Y(n;2L)) >= λ(n)^{2L}/(1+s). The denominator is at most
W_Y(L,n) = λ(n)^L(1+S_Y(L;n)) <= λ(n)^L(1+s). So λ_0(h;n)^L >= λ(n)^L(1-s)(1+s)^{-2} >= (1-3s)λ(n)^L. The rest of the trace is at most λ(n)^L[(1+s)-(1-3s)]. Finally, with L = a_k, λ_1(h;n)/λ(n) <= (4s)^{1/a_k} <= (4·5^{-2^k})^{1/a_k} <= (e^{-2^k})^{1/a_k} = e^{-1/R}, since log 4 <= 2^k(log 5 - 1) for k >= 2. ∎

Note 1 - ρ >= 0.9/R, and |N log λ(n) - n log λ(N)| <= s_k for n, N ∈ {a_k,a_{k+1}}, because λ(n)^N(1+S_Y(N;n)) = W_Y(N,n) = W_Y(n,N) = λ(N)^n(1+S_Y(n;N)).

**3.3 The vacuum vector.** Let τ_h := t_{n,h}/λ(n), so 0 <= τ_h <= 1. Let Ω_h = Ω_h^{(n)} be the normalized top eigenvector of τ_h, p_h its projection and ℓ_h its eigenvalue. By Lemma 3.2, ℓ_h ∈ [1-3s_k,1] (since ℓ_h^{a_k} >= 1-3s_k) and ‖τ_h(1-p_h)‖ <= ρ.
Let ω_h > 0 be the normalized top eigenvector of e^{-V_h/2}Ke^{-V_h/2}. We fix the sign of Ω_h by
Ω_h = (λ(n)/λ_0(h;n))^{1/2}J_hω_h, J_h := λ(n)^{-1/2}K^{1/2}e^{-V_h/2}, J_hJ_h* = τ_h, ‖J_h‖ <= 1.
Then Ω_h is a real function, <Ω_h,Ω_{h'}> = (λ_0(h)λ_0(h'))^{-1/2}<ω_h,e^{-V_h/2}Ke^{-V_{h'}/2}ω_{h'}> > 0, and K^{1/2}Ω_h > 0. The last property fixes the sign. Rotations commute with K^{1/2} and preserve positivity, so Ω is covariant:
Ω_{chc^{-1}} = R(c)Ω_h for c ∈ 𝔾 (chc^{-1} = (c_yg_yc_y^{-1})_y). For a background A let Ω_A be the top eigenvector with K^{1/2}Ω_A > 0; it is a rotation of an Ω_h, and all overlaps <Ω_A,Ω_{A'}> are positive by the same formula.

For ξ ∈ R³ put e(ξ) = exp(iξ·σ/2) ∈ G. For X = (ξ_y)_y ∈ R^{3|Y|}, |X|² = Σ_y|ξ_y|², let D_X be the derivative of a function of h along ϑ ↦ (e(ϑξ_y)g_y)_y at ϑ = 0. (At a later point ϑ of the path the derivative is again D_X, taken at that point.)

**Lemma 3.3 (crude smoothness).** Let k >= max(b,2) and 2^k >= C(1 + log r). For Y ∈ 𝒴, n ∈ {a_k,a_{k+1}}, all h ∈ 𝔾, unit X and 1 <= j <= 5: ‖D_X^jΩ_h‖ <= C(R(1+β)|Y|^{1/2})^j.

*Proof.* The size of k ensures 3s_k <= (1-ρ)/4. Only the 𝖽|Y| twisted bonds of V_h depend on h. The j-th derivative of V_h along the path is at most βΣ_ℓ((|ξ_y|+|ξ_{y'}|)/2)^j, which is <= Cβ|Y|^{1/2} for j = 1 and <= Cβ for j >= 2.
So ∂^je^{-V_h/2} = q_je^{-V_h/2} with multiplication operators |q_j| <= Cκ^j, κ := (1+β)|Y|^{1/2}. Hence τ̂_h := λ(n)^{-1}e^{-V_h/2}Ke^{-V_h/2}, which has norm <= 1 and the spectrum of τ_h, and J_h have j-th derivatives bounded by Cκ^j in norm.
The top eigenvalue of τ̂_h lies in [1-(1-ρ)/4,1], the rest in [0,ρ], so on the circle |z-1| = (1-ρ)/2 the resolvent of τ̂_h is bounded by 4/(1-ρ) <= 5R. The projection P_h = |ω_h><ω_h| = (2πi)^{-1}∮(z-τ̂_h)^{-1}dz therefore has
‖∂^jP_h‖ <= C(Rκ)^j. Since <ω_h,ω_{h_0}> > 0, ω_h = P_hω_{h_0}/‖P_hω_{h_0}‖; differentiate at h = h_0. The same bound holds for ω_h, for λ_0(h;n)/λ(n) = <ω_h,τ̂_hω_h> >= 1/2, and so for Ω_h. ∎

**Lemma 3.4 (sharper smoothness).** Let k >= max(b,2), 2^k >= C𝖡 and |Y| <= a_k². For Y ∈ 𝒴, n ∈ {a_k,a_{k+1}}, all h ∈ 𝔾, unit X and 1 <= j <= 4: ‖D_X^jΩ_h‖ <= 𝖣^j, where 𝖣 := C((1+β) log a_k)^{1/2} >= 1.

*Proof.* Write a = a_k, X = (ξ_y), h = (g_y), h(z) = (e(zξ_y)g_y)_y for z ∈ C, and τ(z) = λ(n)^{-1}K^{1/2}e^{-V_{h(z)}}K^{1/2}, an entire operator valued function with τ(z)* = τ(z̄), and ‖τ(z)‖ <= 1 for real z. Let χ(z) = τ(z)^aΩ_h.

*Step 1: ‖χ(z)‖ <= 2 for |Im z| <= ϱ_0 := c((1+β) log a)^{-1/2}.* Since τ_hΩ_h = ℓ_hΩ_h, ‖χ(z)‖² = ℓ_h^{-2a}Φ(z̄,z) with
Φ(z_1,z_2) = <Ω_h, τ_h^a τ(z_1)^a τ(z_2)^a τ_h^a Ω_h>.
This is λ(n)^{-4a} times an integral over spins U_ℓ(t,x), t = 1,...,n (t = n is the site t = 0), x = 1,...,4a: each column x carries e^{-V} with its own twist on the bonds between t = n and t = 1, namely h(z_1) for x ∈ I_1 = {a+1,...,2a}, h(z_2) for x ∈ I_2 = {2a+1,...,3a}, and h for the other x;
neighbouring columns are joined by the kernel of K; and there is a factor K^{1/2}Ω_h > 0 at x = 1 and at x = 4a. Let f_1, f_2 be real functions on {1,...,n}×{1,...,4a} that vanish for t = 1, for x = 1 and for x = 4a, and F̃ = z_1f_1 + z_2f_2. Substitute, for ℓ from y to y',
U_ℓ(t,x) → e(-F̃(t,x)ξ_y) U_ℓ(t,x) e(F̃(t,x)ξ_{y'}).
For real z_1,z_2 this preserves Haar measure, so the integral does not change. The integrand is an entire function of (z_1,z_2) before and after, so the two integrals agree for all complex z_1,z_2. At fixed (t,x) the substitution is a gauge rotation in the transverse torus, so tr U_{23}(t,x,y) does not change, also for complex z_1,z_2.
Every other bond energy gets the form β(1 - ½ tr(e(δξ_y)Ze(-δξ_{y'})Z')), Z,Z' ∈ G, with δ = z_1δ_1 + z_2δ_2 and real δ_j:
δ_j = ∓(f_j(q)-f_j(p)) on a bond <pq> that is not twisted, and δ_j = 1_{I_j}(x) + f_j(n,x) on the twisted bonds of column x (here f_j(1,x) = 0 was used).
Let δ = u + iv with |v| <= 1 (this will hold because -1 <= f_j <= 0 below, so |δ_j| <= 1, and ϱ_0 <= ½), ξ = ξ_y, ξ' = ξ_{y'}. Put H = ξ̂·σ, H' = ξ̂'·σ, C_1 = cosh(v|ξ|/2), S_1 = sinh(v|ξ|/2), and C_2, S_2 the same with ξ'. Then e(ivξ) = C_1 - S_1H, e(-ivξ') = C_2 + S_2H', and with W_1 = Ze(-uξ'), W_2 = Z'e(uξ) ∈ G,
½ tr(e(δξ)Ze(-δξ')Z') = ½ tr((C_1-S_1H)W_1(C_2+S_2H')W_2) = C_1C_2·½tr(W_1W_2) - S_1C_2·½tr(HW_1W_2) + C_1S_2·½tr(H'W_2W_1) - S_1S_2·½tr(HW_1H'W_2).
The two middle traces are purely imaginary (½tr(Hg) = i ĝ·ξ̂ for g = g_0 + iĝ·σ ∈ G). The last trace is real and in [-1,1], because iH, iH' ∈ G. So the real part is at most ½tr(W_1W_2) + (C_1C_2-1) + |S_1S_2| = ½tr(W_1W_2) + cosh(v(|ξ|+|ξ'|)/2) - 1 <= ½tr(W_1W_2) + ½v²(|ξ_y|²+|ξ_{y'}|²), as |v|(|ξ|+|ξ'|)/2 <= 1.
Summing over ℓ, Σ_ℓ(|ξ_y|²+|ξ_{y'}|²) = 2𝖽|X|² <= 4. Hence the modulus of the transformed integrand is at most exp(2βΣ_{bonds of the (t,x) plane}v²) times the transformed integrand at (Re z_1,Re z_2), which is positive. So
|Φ(z_1,z_2)| <= exp(4β[(Im z_1)²𝓔(f_1) + (Im z_2)²𝓔(f_2)]) Φ(Re z_1,Re z_2), 𝓔(f_j) = Σ_{bonds}δ_j², and Φ(Re z_1,Re z_2) <= 1.
*Choice of f_j with 𝓔(f_j) <= C log a.* Let x_∓ = min I_j - ½, max I_j + ½. For y > 0 let Θ(x,y) ∈ (0,1) be 1/π times the angle under which the segment [x_-,x_+]×{0} is seen from (x,y), let η(x,y) = max(0, 1 - (2/a) dist((x,y),[x_-,x_+]×{0})), F = Θη, and f_j(t,x) = -F(x, n-t+½).
At t = 1 the height is n-½ >= a/2, and the columns x = 1, 4a are at distance >= a-½ >= a/2 from the segment, so f_j vanishes there. |∇Θ| <= (1/π)(1/R_+ + 1/R_-), R_± the distances to (x_±,0), which are >= ½ at all points used, and |∇η| <= 2/a on a region of area <= Ca². So the untwisted bonds contribute
<= C Σ_{½<=R_±<=Ca} R_±^{-2} + C <= C log a. On the twisted bonds, 0 <= 1 - Θ(x,½) <= (1/2π)(1/(x-x_-) + 1/(x_+-x)) for x ∈ I_j, η(x,½) >= 1-1/a there, and Θ(x,½) <= 1/(2π dist(x,{x_-,x_+})) for x ∉ I_j; the squares sum to <= C.
So ‖χ(z)‖² <= (1-3s_k)^{-2} exp(8Cβ log a (Im z)²) <= 4 if c is small.

*Step 2.* By Cauchy's formula ‖χ^{(j)}(0)‖ <= 2·j! ϱ_0^{-j}.

*Step 3: from χ to Ω.* For real z, χ(z) = χ̃(z) + E(z), χ̃(z) = ℓ_{h(z)}^a <Ω_{h(z)},Ω_h> Ω_{h(z)}, E(z) = τ_{h(z)}^a(1-p_{h(z)})Ω_h. By Lemma 3.2 ‖E(z)‖ <= 4s_k. With κ as in Lemma 3.3 and its proof (τ_h = J_hJ_h*, p_h = |Ω_h><Ω_h|), the fifth derivative of E is at most C((a+R)κ)^5 <= Ca^{15}, because 1+β <= 2^k <= a and |Y|^{1/2} <= a.
The interpolation inequality ‖E^{(j)}(0)‖ <= C(M_0^{1-j/5}M_5^{j/5} + M_0) on [-1,1] (M_i a bound for the i-th derivative) gives, for j <= 4, ‖E^{(j)}(0)‖ <= C s_k^{1/5}a^{12} <= C exp(-0.32·2^k + 12(k+log R)) <= C, since log R <= C𝖡 and 2^k >= C𝖡.
So ‖χ̃^{(j)}(0)‖ <= C ϱ_0^{-j}, while ‖χ̃(0)‖ >= 1-3s_k >= ½. Since Ω_{h(z)} = χ̃(z)/‖χ̃(z)‖, its derivatives at z = 0 are bounded by C ϱ_0^{-j}. ∎

From now on 𝖣 is this number. Note that it does not depend on h, n, Y.

**Lemma 3.5 (overlaps do not see the twist).** Let k >= max(b,2). For y ∈ Y, v ∈ G and h = (g_y) let v_yh be h with g_y replaced by vg_y. For Y ∈ 𝒴 there is a function 𝒢_Y(v), independent of h, of y and of n ∈ {a_k,a_{k+1}}, with |<Ω_h^{(n)},Ω_{v_yh}^{(n)}>² - 𝒢_Y(v)| <= 17s_k for all h, y, v, n. It depends only on the angle |v| of v.

*Proof.* Let a = a_k and 𝒳 = Tr(τ_h^aτ_{v_yh}^a). By Lemma 3.2, τ_h^a = ℓ_h^ap_h + (trace norm <= 4s_k), and the same for v_yh. So |𝒳 - ℓ_h^aℓ_{v_yh}^a<Ω_h,Ω_{v_yh}>²| <= 8s_k, and |𝒳 - <Ω_h,Ω_{v_yh}>²| <= 14s_k.
On the other hand λ(n)^{2a}𝒳 is the partition function of the torus with 2a columns x of length n, with twist h on a consecutive columns and v_yh on the other a. Reading it slice by slice in t gives Tr(t_{2a}^nR_I(v)R(h)) (or the other order), where R_I(v) is the rotation R at y by v (or v^{-1}), applied only at the a consecutive sites x of an interval I ⊂ Z_{2a}.
The rank one part of t_{2a}^n contributes λ(2a)^n𝒢_Y(v), 𝒢_Y(v) := <Ω_*,R_I(v)Ω_*>, with Ω_* the top eigenvector of the untwisted t_{2a}, because R(h) fixes Ω_*. The rest is at most λ(2a)^nS_Y(n;2a). Finally λ(2a)^n/λ(n)^{2a} = (1+S_Y(2a;n))/(1+S_Y(n;2a)).
So |𝒳 - 𝒢_Y(v)| <= 3s_k. Ω_* is invariant under translations of Y, so 𝒢_Y does not depend on y. Since R(h)Ω_* = Ω_* for all h ∈ 𝔾, 𝒢_Y(cvc^{-1}) = 𝒢_Y(v), so it depends only on |v|; in particular v and v^{-1} give the same value. ∎

**Lemma 3.6 (dependence on the transverse size, d = 4).** Let k >= b, M >= max(8,4k). Then |𝒢_{(M,2M)}(v) - 𝒢_{(2M,2M)}(v)| <= 8(2/5)^{M/2} + 4s_k for all v. (For d = 3, 𝒢_Y is the same for all M_2 >= 2, because the sheets are independent.)

*Proof.* Let n = a = a_k and let Z_Y[v] be the partition function on the torus 2a × a × Y in which, for x in an interval I of a consecutive columns, the bonds between t = 0 and t = 1 carry the twist v at the site y = 0. As above, Z_Y[v] = Tr(t_{2a}^aR_I(v)) = λ(2a)^a(𝒢_Y(v) + O(s_k)) and Z_Y[1] = λ(2a)^a(1+O(s_k)), with errors at most s_k in modulus. So
0 < Z_Y[v] <= Z_Y[1] and |Z_Y[v]/Z_Y[1] - 𝒢_Y(v)| <= 2s_k.
Now read in direction 2 with the transfer operator T_2 = e^{-V_3/2}𝒲K_Te^{-V_3/2} of 2.1, for the slice with sides 2a, a and M_3, divided by its largest eigenvalue. Let Y = (M_2,M_3). The twist sits at the layer y_2 = 0. It changes the energy of the spins U_3 in that layer (into V_3^{[v]}) and the kernels between the layers y_2 = 0, 1 and y_2 = -1, 0.
The kernel from layer 0 to layer 1 is L_v(Φ,Φ') = ∫dg Π w_{β_M}(bonds of g, twisted by v from the left at y_3 = 0) Π w_{β_T}(g(x,y_3)Φ'(x,y_3)g(x,y_3+1)^{-1}Φ(x,y_3)^{-1}), g = U_2(·,y_2=0). In the kernel from layer -1 (field Φ'') to layer 0 the variable is g̃ = U_2(·,y_2=-1), twisted by v from the right. With g̃ = g^{-1}
and w(U) = w(U^{-1}) = w(cUc^{-1}) this kernel becomes L_v(Φ,Φ''). So, up to the common normalization, Z_Y[v] = Tr(T_2^{M_2-2}A_v) with A_v = E_v*E_v >= 0, where E_v has the kernel e^{-V_3^{[v]}(Φ)/2}L_v(Φ,Φ')e^{-V_3(Φ')/2}. A_v does not depend on M_2, and A_1 = T_2².
Let |i> be the eigenvectors of T_2 and μ_i its eigenvalues, μ_0 = 1. Apply Z_Y[v] <= Z_Y[1] to the torus with M_2 = M/2 (>= 4): Σ_iμ_i^{M/2-2}<i|A_v|i> <= Tr T_2^{M/2} = Σ_iμ_i^{M/2} <= 2 by Lemma 3.1 (c). Hence for M_2 ∈ {M,2M}
Σ_{i>=1}μ_i^{M_2-2}<i|A_v|i> <= μ_1^{M_2-M/2}·2 <= 2(2/5)^{M/2}, and Σ_{i>=1}μ_i^{M_2} <= (2/5)^{M/2}. So |Z_Y[v]/Z_Y[1] - <0|A_v|0>| <= 4(2/5)^{M/2} (0 <= <0|A_v|0> <= 1, by the limit M_2 → ∞ of Z_Y[v] <= Z_Y[1]).
The number <0|A_v|0> is the same for M_2 = M and M_2 = 2M. ∎

**Corollary 3.7.** Let the assumptions of Lemmas 3.4 and 3.6 hold, and 𝖾 := C𝖣²[(2/5)^{M/2} + s_k]^{1/3}. For Y ∈ 𝒴 there is a number α_Y ∈ [0,𝖣²] such that for all h ∈ 𝔾, y ∈ Y, n ∈ {a_k,a_{k+1}}, ξ ∈ R³, with D_{ξ,y} the derivative D_X for X = ξ at y and 0 elsewhere,

(3.2) |‖D_{ξ,y}Ω_h^{(n)}‖² - α_Y|ξ|²| <= 𝖾|ξ|².

For d = 4, |α_{(M,2M)} - α_{(2M,2M)}| <= 𝖾; for d = 3, α_Y does not depend on Y. Moreover, for all h, n and X = (ξ_y) with all |ξ_y| <= 2π, and h' = (e(ξ_y)g_y)_y,

(3.3) |1 - <Ω_h,Ω_{h'}> - ½‖D_XΩ_h‖² - 𝔠_h(X)| <= 𝖣⁴|X|⁴ with 𝔠_h(X) = -(1/6)<Ω_h,D_X³Ω_h>, an odd function of X; and 0 <= 1 - <Ω_h,Ω_{h'}> <= ½𝖣²|X|².

*Proof.* Let φ(ϑ) = 1 - <Ω_h,Ω_{h(ϑ)}>, h(ϑ) = (e(ϑξ_y)g_y)_y. Since the vectors are real and normalized, φ = ½‖Ω_h - Ω_{h(ϑ)}‖² <= ½𝖣²|X|²ϑ², φ(0) = 0, φ'(0) = -<Ω,D_XΩ> = 0, φ''(0) = -<Ω,D_X²Ω> = ‖D_XΩ_h‖², φ'''(0) = 6𝔠_h(X), |φ'''(0)| <= 𝖣³|X|³ and |φ''''| <= 𝖣⁴|X|⁴ along the whole path. This is (3.3).
For X = ξ at y, |ξ| = 1: 1 - <Ω_h,Ω_{h(ϑ)}>² = 2φ - φ² = ‖D_{ξ,y}Ω_h‖²ϑ² + (error of modulus <= 𝖣³ϑ³/3 + 𝖣⁴ϑ⁴/12 + 𝖣⁴ϑ⁴/4). By Lemmas 3.5 and 3.6 the left sides for two choices of (h,y,n,ξ), and for Y = (M,2M) and (2M,2M), differ by at most ζ := C[(2/5)^{M/2} + s_k].
With ϑ = ζ^{1/3}/𝖣 (we may assume ζ <= 1) the numbers ‖D_{ξ,y}Ω_h‖² differ by at most (ζ + 2(ζ/3 + ζ/3))/ϑ² <= 3𝖣²ζ^{1/3} <= 𝖾. Let α_Y be the one with h = 1, y = 0, n = a_k, ξ = (1,0,0). For d = 3 it does not depend on Y, because the sheets are independent. ∎

## 4. The longitudinal plaquette weight

Let p = w_{β_L}/∫w_{β_L}, a probability density on G and a class function with p(v) = p(v^{-1}). Let |v| ∈ [0,2π] be the rotation angle: v = e(ξ), |ξ| = |v|. Let r_j (always with an index j = 0, ½, 1, ...) be the eigenvalue of convolution with p on spin j, r_j = ∫pχ_j/(2j+1) = I_{2j+1}(β_L)/I_1(β_L),
ϖ = ∫|v|²p dv, and p^{(n)} the n-fold convolution power, with eigenvalues r_j^n.

**Lemma 4.1.** Let n >= 1 be an integer and β_L >= β_0, where β_0 and C are absolute.
(a) ∫|v|^{2i}p <= Cβ_L^{-i}, i = 1, 2, 3; in particular ϖ <= C/β_L. (b) 1 - r_j <= j(j+1)ϖ/6.
(c) 0 < r_j <= r_{1/2}^{2j}, and r_{1/2} <= exp(-1.4/β_L).
(d) ∫|v|²p^{(n)} >= nϖ - Cn²/β_L², ∫|v|²p^{(n)} <= Cn/β_L, ∫|v|⁴p^{(n)} <= Cn²/β_L².

*Proof.* (a) With θ = |v|: ½tr v = cos(θ/2), and θ²/(2π²) <= 1 - cos(θ/2) <= θ²/8 on [0,2π]. Haar measure is π^{-1} sin²(θ/2)dθ. Laplace's method.
(b) χ_j(v)/(2j+1) is the mean of cos(mθ) over m = -j,...,j, and the mean of m² is j(j+1)/3. So 1 - χ_j/(2j+1) <= j(j+1)θ²/6.
(c) Neumann's formula I_μI_ν(x) = (2/π)∫_0^{π/2} I_{μ+ν}(2x cos φ)cos((μ-ν)φ)dφ for integers μ,ν >= 0 gives I_ν² - I_{ν-1}I_{ν+1} = (2/π)∫ I_{2ν}(2x cos φ)(1 - cos 2φ)dφ >= 0. So I_{ν+1}/I_ν decreases in ν, and r_j = Π_{ν=1}^{2j} I_{ν+1}/I_ν <= (I_2/I_1)^{2j}.
By the asymptotic expansion of I_ν, 1 - r_{1/2} = 1 - I_2/I_1 = 3/(2β_L) + O(β_L^{-2}) >= 1.4/β_L for β_L >= β_0. (Numerically β_L >= 5 is enough.) Use r <= e^{-(1-r)}.
(d) Put φ = 1 - ½tr v. θ² >= 8φ, so ∫|v|²p^{(n)} >= 8(1 - r_{1/2}^n) >= 8nx - 4n²x² with x = 1 - r_{1/2}, and 8x = ∫8(1 - cos(θ/2))p >= ϖ - ∫θ⁴p/48. Next, φ² = 1 - χ_{1/2} + ¼(1+χ_1), so with y = 1 - r_1 <= ϖ/3 and z = ∫φ²p = 2x - ¾y <= C/β_L²:
∫φ²p^{(n)} = 5/4 - 2(1-x)^n + ¾(1-y)^n <= 5/4 - 2(1-nx) + ¾(1 - ny + ½n²y²) = nz + ⅜n²y² <= Cn²/β_L². Since θ⁴ <= 4π⁴φ², the fourth moment follows, and the second by Cauchy-Schwarz. ∎

## 5. The full theory: scales and a lower bound

**5.1 Set-up.** Consider the box (n,N,(M_i)): side n in direction 0, N in direction 1, transverse torus Y, β_L finite, β_M = β, β_T as in 3.0. In direction 0 the slice variables are A_y(x) = U_1(x,y) and U_ℓ(x) = U_i(x,y), ℓ = (y,i), x ∈ Z_N. By Section 1,
Z = κ^{nN|Y|} 𝖹, κ = ∫w_{β_L}, 𝖹 = Tr_phys(𝐏𝐊e^{-V})^n,
where 𝐏 is convolution with p (Section 4) in every A_y(x), 𝐊 is convolution with w_β in every U_ℓ(x), Tr_phys is the trace over gauge invariant functions, and
V = β Σ_{ℓ,x}(1 - ½ tr(A_y(x)U_ℓ(x+1)A_{y'}(x)^{-1}U_ℓ(x)^{-1})) + β_T Σ_{x,y}(1 - ½ tr U_{23}(x,y)).
𝐏 and 𝐊 commute (different variables) and commute with gauge rotations. Put 𝐓 = 𝐊^{1/2}e^{-V}𝐊^{1/2}. It acts fibrewise over A: 𝐓(A) is the transfer operator of Section 3 on the circle Z_N with the background A, unitarily equivalent to t_{N,h(A)} by 3.2, h(A)_y conjugate to Π_xA_y(x). By cyclicity 𝖹 = Tr_phys(𝐏^{1/2}𝐓𝐏^{1/2})^n.

**5.2 Scales.** For l >= 1 let M(l) be the power of 2 in [4l,8l). In Sections 5 and 6, k and M satisfy

(S1) M = M(k), (S2) M <= a²/β_L < 4M with a := a_k, (S3) 2^k >= K_1𝖡^5,

with a large absolute constant K_1, and n, N ∈ {a,2a}, Y ∈ 𝒴 (all M_i ∈ {M,2M}). (S3) makes k large, so 2^{k-1} >= M >= max(8,4k), |Y| <= 4M² <= a², β_L > a²/(4M) is large, and the assumptions of all statements of Sections 3 and 4 hold.
Consequences: nN/β_L < 16M, n/β_L < 8M/a, ϖ <= C/β_L <= CM/a², 𝖣² = C(1+β)log a <= C𝖡²k, because log a = (k+1)log 2 + log r.

*Errors.* We write o(1) for any quantity whose modulus is at most an absolute constant times one of

(5.1) 𝖣⁴M⁶2^{-k}, 𝖣²M³(2/5)^{M/6}, 𝖣²M³5^{-2^{k-1}/3}, exp(C𝖣²M³ - c2^k), 4^k5^{-M}, M²e^{-0.9M}.

K_1 is fixed so large that all smallness conditions used in Sections 5 to 7 hold, and that each such quantity, and the sum of all error terms that occur below (a fixed finite number), is at most 10^{-3}·2^{-k/10}. This is possible: 𝖣² <= C(2^k/K_1)^{2/5}k and M < 8k, so the first is <= CK_1^{-4/5}k⁸2^{-k/5}; the second is <= Ck⁴2^{2k/5}(2/5)^{2k/3} <= Ck⁴2^{-0.48k}; in the fourth C𝖣²M³ <= Ck⁴2^{2k/5} <= (c/2)2^k;
4^k5^{-M} <= (4/625)^k; M²e^{-0.9M} <= 16k²e^{-3.6k}; and 2^k >= K_1. In particular 𝖾M³, s_k and s_{k-1} are o(1).

**Proposition 5.1 (lower bound).** log 𝖹 >= n log λ_Y(N) - ½α_Y|Y|nNϖ - o(1).

*Proof.* 𝖹 >= ‖𝐓^{1/2}𝐏𝐓^{1/2}|_phys‖^n. Take the trial vector Ψ(A,U) = Ω_A(U), the top eigenvector of 𝐓(A) fixed in 3.3. It is gauge invariant because Ω is covariant, and ‖Ψ‖ = 1 since ∫dA = 1.
𝐓^{1/2}Ψ = λ_0(h(A);N)^{1/2}Ψ. All overlaps <Ω_A,Ω_{A'}> are positive (3.3) and the kernel of 𝐏 is positive, so
<Ψ,𝐓^{1/2}𝐏𝐓^{1/2}Ψ> = ∫∫dA dA' 𝐏(A,A')(λ_0(h(A);N)λ_0(h(A');N))^{1/2}<Ω_A,Ω_{A'}> >= min_hλ_0(h;N)·<Ψ,𝐏Ψ>.
By Lemma 3.2 min_hλ_0(h;N)^n >= (1-3s_k)λ_Y(N)^n. 𝐏 is a product of commuting operators 𝐏_{x,y} ∈ [0,1], so 1 - <Ψ,𝐏Ψ> <= Σ_{x,y}<Ψ,(1-𝐏_{x,y})Ψ>, and, with v acting on the one link A_y(x) from the left,
<Ψ,(1-𝐏_{x,y})Ψ> = ∫dA∫p(v)dv [1 - <Ω_A,Ω_{(v)A}>].
The rotation of 3.2 that moves all of A_y into the link x turns this overlap into <Ω_h,Ω_{v'_yh}> with v' conjugate to v, and p is a class function. By Corollary 3.7 the integral is at most ½(α_Y+𝖾)∫|v|²p + 𝖣⁴∫|v|⁴p; the odd term 𝔠_h integrates to 0, since p(v) = p(v^{-1}). So
1 - <Ψ,𝐏Ψ> <= u := N|Y|[½(α_Y+𝖾)ϖ + C𝖣⁴β_L^{-2}] <= C(𝖣²M³/a + 𝖣⁴M⁴/a³) <= ½. For u <= ½, (1-u)^n >= exp(-nu - nu²). Here
nu = ½α_Y|Y|nNϖ + O(𝖾M³) + O(𝖣⁴M⁴/a²) and nu² <= C(𝖣⁴M⁶/a + 𝖣⁸M⁸/a⁵). All errors are o(1), since a >= 2^k. ∎

## 6. An upper bound

**Proposition 6.1.** In the regime 5.2, log 𝖹 <= n log λ_Y(N) - ½α_Y|Y|nNϖ + o(1).

**6.1 One row.** Lieb and Thirring's inequality: Tr(X^{1/2}ZX^{1/2})^n <= Tr X^{n/2}Z^nX^{n/2} for X, Z >= 0 and integers n >= 1. For matrices this is Lieb-Thirring 1976 (Araki 1990 for operators). We use it for bounded X, Z where X has an orthonormal basis of eigenvectors and X^{1/2}ZX^{1/2} is compact; both sides may be +∞ a priori.
(Reduction to matrices: let E_m ↑ 1 be finite rank projections spanned by eigenvectors of X, X_m = E_mX, and Z_l = Z^{1/2}F_lZ^{1/2} with finite rank projections F_l ↑ 1. The matrix inequality holds for X_m, Z_l, which act on a common finite dimensional space. Let l → ∞ with m fixed: X_m has finite rank and Z_l^n → Z^n strongly, so both sides converge.
Then Tr X_m^{n/2}Z^nX_m^{n/2} = Tr Z^{n/2}X_m^nZ^{n/2} <= Tr Z^{n/2}X^nZ^{n/2}, and Tr(X_m^{1/2}ZX_m^{1/2})^n = Tr(Z^{1/2}X_mZ^{1/2})^n increases to Tr(Z^{1/2}XZ^{1/2})^n, because Z^{1/2}XZ^{1/2} is compact and every eigenvalue increases to its limit.)
Take X = 𝐏 and Z = 𝐓 on the space of gauge invariant functions (𝐏 is a function of the Casimir operators of the links, which commute with gauge rotations, so it has an orthonormal basis of eigenvectors in this space; the same holds for 𝐏' on 𝓗'_inv below); 𝐏^{1/2}𝐓𝐏^{1/2} = (𝐏𝐊)^{1/2}e^{-V}(𝐏𝐊)^{1/2} is trace class because 𝐏𝐊 is. So
𝖹 <= Tr_phys(𝐏^{n/2}𝐓^n𝐏^{n/2}) =: Tr_phys(𝐏^n𝐓^n).
Write out the right side (n is even, so p^{(n/2)} is a continuous function and the trace is the integral of the kernel over the diagonal). 𝐓^n is fibrewise over A, so A is constant in time; 𝐏^n is convolution with p^{(n)} in every A_y(x); the trace over gauge invariant functions inserts one rotation g = (g_y(x)) at one time bond. So Tr_phys(𝐏^n𝐓^n) is an integral over A_y(x), g_y(x) and matter variables U_ℓ(t,x), t ∈ Z_n, x ∈ Z_N, with weights
Π_{x,y} p^{(n)}(g_y(x)A_y(x)g_y(x+1)^{-1}A_y(x)^{-1}); bonds in direction 1: w_β(A_y(x)U_ℓ(t,x+1)A_{y'}(x)^{-1}U_ℓ(t,x)^{-1}); bonds in direction 0: w_β(U_ℓ(t+1,x)U_ℓ(t,x)^{-1}), except one time bond, w_β(g_y(x)U_ℓ(1,x)g_{y'}(x)^{-1}U_ℓ(0,x)^{-1}); and w_{β_T}(U_{23}(t,x,y)).
Read it in direction 1. The variables of a column x are g(x) = (g_y(x))_y ∈ 𝔾 and the U_ℓ(·,x) ∈ G^n; the matrices A_y(x) act between the columns x and x+1 as a simultaneous rotation g_y → A_yg_yA_y^{-1}, U_ℓ → A_yU_ℓA_{y'}^{-1}. Hence, on 𝓗' = L²(𝔾) ⊗ L²(G^{links × Z_n}) and its subspace 𝓗'_inv of functions invariant under these rotations,

(6.1) 𝖹 <= Tr_inv(𝐏'^{1/2}𝐓'𝐏'^{1/2})^N = λ_Y(n)^N Tr_inv B^N, B := D^{1/2}𝐏'D^{1/2}, D := λ_Y(n)^{-1}𝐓',

where 𝐏' is convolution with p^{(n)} in every g_y and 𝐓' = 𝐊'^{1/2}e^{-V'}𝐊'^{1/2} acts fibrewise over g: D(g) = τ_g = t_{n,g}/λ_Y(n) is the operator of Section 3 on the circle Z_n with the twist g. 𝐏' commutes with 𝐊' and with the rotations. B is compact on 𝓗', because it has the same non-zero spectrum as λ_Y(n)^{-1}(𝐏'𝐊')^{1/2}e^{-V'}(𝐏'𝐊')^{1/2}, which is trace class.

**6.2 The matter vacuum.** Let P_0(g) = |Ω_g><Ω_g| with Ω_g = Ω_g^{(n)}, and Q = 1 - P_0. They are covariant, so P_0 maps 𝓗'_inv to itself, and P_0𝓗'_inv = {ψ(g)Ω_g : ψ ∈ L²(𝔾) a class function in each g_y}. By 3.3, D = Λ(g)P_0 + DQ with Λ(g) = ℓ_g ∈ (0,1], and 0 <= DQ <= ρ. Let ρ' = (1+ρ)/2 >= ½, θ_0 = ρ' - ρ = (1-ρ)/2 >= 0.45/R.

**Lemma 6.2.** Let B >= 0 be compact on 𝓗_0 ⊕ 𝓗_1 with blocks B_{ab} and B_{11} <= ρ. For every e > ρ' the number of eigenvalues of B above e is at most the number of eigenvalues above e of B_{00} + θ_0^{-1}B_{01}B_{10}.
*Proof.* Let 𝓜 be the spectral subspace of B for (e,∞). For 0 ≠ u = (u_0,u_1) ∈ 𝓜,
e(‖u_0‖²+‖u_1‖²) < <u_0,B_{00}u_0> + 2Re<u_0,B_{01}u_1> + ρ‖u_1‖² <= <u_0,B_{00}u_0> + θ_0^{-1}‖B_{10}u_0‖² + (θ_0+ρ)‖u_1‖². Since θ_0+ρ = ρ' < e, this gives <u_0,(B_{00}+θ_0^{-1}B_{01}B_{10})u_0> > e‖u_0‖², and in particular u_0 ≠ 0. So u ↦ u_0 is injective on 𝓜, and the min-max principle applies. ∎

Apply it on 𝓗'_inv with 𝓗_0 = P_0𝓗'_inv. Here B_{00} = Λ^{1/2}P_0𝐏'P_0Λ^{1/2} and ‖B_{10}u‖² = ‖(DQ)^{1/2}𝐏'Λ^{1/2}u‖² <= ‖Q𝐏'Λ^{1/2}u‖². So the relevant form at u = ψΩ is at most 𝓠(Λ^{1/2}ψ), 𝓠(ψ) := <ψΩ,𝐏'ψΩ> + θ_0^{-1}‖Q𝐏'ψΩ‖².

**6.3 The form 𝓠.** Let 𝐩(dV) be the law of V = (V_y) with independent components of density p^{(n)}, V_y = e(ξ_y), |ξ_y| <= 2π, X = (ξ_y)_y. 𝐩 is invariant under ξ_y → -ξ_y for each y separately. Let 𝐏_0 be convolution with 𝐩 on L²(𝔾). Put Γ(g,V) = <Ω_g,Ω_{Vg}> ∈ (0,1], Vg = (V_yg_y)_y, and 𝔡(g) = ∫𝐩(dV)(1 - Γ(g,V)), 𝔡_min and 𝔡_max its extrema.
Since Γ(g,V) = Γ(Vg,V^{-1}) and 𝐩 is symmetric, polarization gives
<ψΩ,𝐏'ψΩ> = ∫dg∫𝐩(dV)Γ(g,V) Re ψ̄(g)ψ(Vg) = ∫|ψ|²(1-𝔡)dg - ½∫dg∫𝐩(dV)Γ(g,V)|ψ(Vg)-ψ(g)|².
Let ϱ = 1/(5𝖣), ε_ϱ = sup{1-Γ(g,V) : |X| <= ϱ} and p_ϱ = 𝐩(|X| > ϱ). Since ½∫dg∫𝐩|ψ(Vg)-ψ(g)|² = <ψ,(1-𝐏_0)ψ> and the part of it with |X| > ϱ is at most 2p_ϱ‖ψ‖²,
<ψΩ,𝐏'ψΩ> <= (1 - 𝔡_min + 2p_ϱ)‖ψ‖² - (1-ε_ϱ)<ψ,(1-𝐏_0)ψ>.
Next, at the point g, Q𝐏'ψΩ = ψ(g)Q_g∫𝐩(dV)Ω_{Vg} + ∫𝐩(dV)(ψ(Vg)-ψ(g))Q_gΩ_{Vg}, and ‖Q_gΩ_{Vg}‖² = 1 - Γ² <= 2(1-Γ). With w := sup_g‖Q_g∫𝐩(dV)Ω_{Vg}‖ and the Cauchy-Schwarz inequality,
‖Q𝐏'ψΩ‖² <= 2w²‖ψ‖² + 8𝔡_max<ψ,(1-𝐏_0)ψ>.
Therefore

(6.2) 𝓠(ψ) <= <ψ,Fψ>, F = 1 - η - γ(1-𝐏_0), η = 𝔡_min - 2p_ϱ - 2θ_0^{-1}w², γ = 1 - ε_ϱ - 8θ_0^{-1}𝔡_max.

If 𝓠(Λ^{1/2}ψ) > e‖ψ‖² on a subspace, then <ψ_1,Fψ_1> > e‖ψ_1‖² for ψ_1 = Λ^{1/2}ψ, because Λ <= 1, and ψ ↦ Λ^{1/2}ψ is injective. So, by Lemma 6.2, the eigenvalues of B on 𝓗'_inv above ρ', in decreasing order, are bounded one by one by those of F on functions ψ that are class functions in each g_y. These are
f_j = 1 - η - γ(1-κ_j), κ_j = Π_yr_{j_y}^n, one for each j = (j_y) ∈ {0,½,1,...}^Y.

**6.4 Sizes.** By Lemma 4.1 (d) and 5.2, ∫|X|²d𝐩 = |Y|∫|v|²p^{(n)} <= CM²·n/β_L <= CM³/a, and ∫|X|⁴d𝐩 <= |Y|²∫|v|⁴p^{(n)} <= CM⁴(n/β_L)² <= CM⁶/a². With (3.3):
- ε_ϱ <= ½𝖣²ϱ² = 1/50, and 𝔡_max <= ½𝖣²∫|X|²d𝐩 <= C𝖣²M³/a.
- p_ϱ <= ϱ^{-4}∫|X|⁴d𝐩 <= C𝖣⁴M⁶/a².
- Ω_{Vg} = Ω_g + D_XΩ_g + (remainder of norm <= ½𝖣²|X|²). The term D_XΩ_g is linear in X and integrates to 0, and Q_gΩ_g = 0. So w <= ½𝖣²∫|X|²d𝐩 <= C𝖣²M³/a.
- ∫𝐩½‖D_XΩ_g‖² = ½Σ_y∫𝐩‖D_{ξ_y,y}Ω_g‖², because D_X = Σ_yD_{ξ_y,y} and the cross terms integrate to 0 (the ξ_y are independent and symmetric). 𝔠_g(X) integrates to 0. By (3.2), (3.3) and Lemma 4.1 (d),
  𝔡_min >= ½(α_Y-𝖾)|Y|∫|v|²p^{(n)} - 𝖣⁴∫|X|⁴d𝐩 >= ½α_Y|Y|nϖ - C(𝖣²M⁴/a² + 𝖾M³/a + 𝖣⁴M⁶/a²).
Hence γ >= 1 - 1/50 - C𝖣²M³R/a >= 0.95, since R/a = 2^{-k}, and
Nη >= ½α_Y|Y|nNϖ - C(𝖣⁴M⁶/a + 𝖾M³ + 𝖣⁴M⁶R/a) = ½α_Y|Y|nNϖ - o(1).
Also Nη <= N𝔡_max <= C𝖣²M³, and |η| <= C𝖣⁴M⁶2^{-k} = o(1).

**6.5 Summing the eigenvalues.** If f_j > ρ' >= ½, then γ(1-κ_j) < ½ + |η|, so κ_j >= 0.45. On [0.45,1], 1-κ >= 0.688(-log κ) (the quotient decreases in -log κ). So f_j^N <= exp(-Nη - Nγ(1-κ_j)) <= e^{-Nη}κ_j^{0.65N} <= e^{-Nη}Π_yq^{2j_y}, q := r_{1/2}^{0.65nN} <= exp(-0.65·1.4·nN/β_L) <= e^{-0.91M} (Lemma 4.1 (c), nN >= a² >= Mβ_L). Summing over all j,
Σ_{λ_i(B) > ρ'}λ_i(B)^N <= e^{-Nη}(1-q)^{-|Y|} <= e^{-Nη}(1 + CM²e^{-0.91M}).
The other eigenvalues contribute at most ρ'^{N/2}Tr_invB^{N/2}. By the Lieb-Thirring inequality again, and |Tr(τ_g^{N/2}R(c))| <= Tr τ_g^{N/2} <= W_Y(N/2,n)/λ_Y(n)^{N/2} = 1 + S_Y(N/2;n) (3.1),
Tr_invB^{N/2} = Tr_inv(𝐏'^{1/2}D𝐏'^{1/2})^{N/2} <= Tr_inv(𝐏'^{N/2}D^{N/2}) <= (1+s_{k-1})(∫∫p^{(nN/2)}(cgc^{-1}g^{-1})dcdg)^{|Y|} = (1+s_{k-1})(Σ_jr_j^{nN/2})^{|Y|} <= 2(1-e^{-0.7M})^{-|Y|} <= C.
Here N/2 ∈ {a_{k-1},a_k}, n ∈ {a_k,a_{k+1}} and k-1 >= b, so S_Y(N/2;n) <= s_{k-1}; ∫∫χ_j(cgc^{-1}g^{-1})dcdg = 1/(2j+1); r_j^{nN/2} <= (r_{1/2}^{nN/2})^{2j} <= e^{-0.7M·2j}; and |Y|e^{-0.7M} <= C.
Also ρ' = 1 - (1-ρ)/2 <= exp(-0.45/R), so ρ'^{N/2} <= exp(-0.45a/(2R)) = exp(-0.225·2^k). So
Tr_invB^N <= e^{-Nη}[1 + CM²e^{-0.91M} + C exp(C𝖣²M³ - 0.225·2^k)] <= e^{-Nη}(1+o(1)).
With (6.1), log 𝖹 <= N log λ_Y(n) - ½α_Y|Y|nNϖ + o(1), and |N log λ_Y(n) - n log λ_Y(N)| <= s_k. ∎

## 7. Proof of Theorem 3

**7.1 Choice of scales.** Let β = β_M > 0, β_L >= K𝖡^{10}r² with r = r(β), 𝖡 = 𝖡(β), K = K_1², and β_T as in the theorem. Since a_l²/M(l) → ∞, there is a least k >= 1 with a_k² >= M(k)β_L. Put M = M(k), a = a_k. Then 4^{k+1}r² = a² >= 4β_L >= 4K𝖡^{10}r², so 2^k >= K_1𝖡^5, which is (S3).
In particular k >= 2, and a_{k-1}² < M(k-1)β_L <= Mβ_L by minimality, so a² < 4Mβ_L. This is (S2).

**7.2 The box.** Take n = (a,a,M,M) for d = 4 and (a,a,M) for d = 3. By Propositions 5.1 and 6.1, for n_0, n_1 ∈ {a,2a} and Y ∈ 𝒴,
log Z(n_0,n_1,Y) = n_0n_1|Y| log κ + n_0 log λ_Y(n_1) - ½α_Y|Y|n_0n_1ϖ + o(1).
- Direction 0, Y = (2M,2M) (d = 4) or 2M (d = 3): in 2 log Z(a,2a,Y) - log Z(2a,2a,Y) all main terms cancel exactly, so this is o(1). Direction 1 is the same, because Z is symmetric under the exchange of the directions 0 and 1.
- Direction 2, d = 4: let Y = (M,2M), Y' = (2M,2M), |Y'| = 2|Y|. Then
2 log Z(2a,2a,Y) - log Z(2a,2a,Y') = 2·2a log λ_Y(2a) - 2a log λ_{Y'}(2a) + 2a²|Y'|ϖ(α_{Y'} - α_Y) + o(1).
Since 2a log λ_Y(2a) = log W_Y(2a,2a) - log(1+S_Y(2a;2a)), the first two terms are at most 2 log W_Y(2a,2a) - log W_{Y'}(2a,2a) + s_k <= 4^k5^{-M} + s_k by Lemma 3.1 (b). The third is at most CM³𝖾 by Corollary 3.7. So the bracket is o(1). Direction 3 is the same by the symmetry between the directions 2 and 3.
- Direction 2, d = 3: the same with Y = M, Y' = 2M; here the first two terms cancel up to s_k and α_Y = α_{Y'}.
So ε(n) <= 10^{-3}·2^{-k/10} by 5.2, and 50 ε(n) <= 2^{-k/10}/20.

**7.3 The rates.** Theorem 1 applies and gives m_i >= (1/n_i) log(20·2^{k/10}) >= 0.069k/n_i. In the directions i >= 2, n_i = M < 8k, so m_i >= 0.008. In the directions 0, 1, n_i = a < (4Mβ_L)^{1/2} < (32kβ_L)^{1/2}, so m_i >= 0.069k/(5.66 k^{1/2}β_L^{1/2}) >= 0.01β_L^{-1/2}. ∎

## 8. Where the group enters; the abelian case

The proofs use the group G in two places.
1. General facts for a compact group (positivity, characters, gauge covariance), the algebra of 2×2 matrices in Step 1 of Lemma 3.4, the facts on the weight p in Lemma 4.1, and that conjugacy classes of SU(2) are labelled by |v|.
2. Theorem A: an even r with Δ_β(r) <= 2^{-10}. Its proof uses that SU(2) acts on the spins by rotations that do not commute (Lemma A.4 and Proposition A.5), and correlation inequalities for O(4) and O(3) spins (Lemma A.2 and A.5).
For G = U(1) the matter fields are XY models. Item 1 has an analogue (simpler in Lemma 3.4, with other constants in Lemma 4.1); since M, and so a²/β_L, grows with k in 5.2, other constants there do no harm. **Item 2 is the step that fails, and in it the first thing that fails is Lemma A.4:** with one rotation axis all commutators vanish and there is no
estimate of the twist cost. No other argument can replace it: at large β no r with Δ_β(r) <= 2^{-10} exists, since by the criterion of 2.2 and 3.1 it would give exponential decay of all correlations in the limits of the torus states, while Fröhlich and Spencer (1981) prove a power law lower bound for the two-point function
with free boundary conditions, and by Ginibre's inequality the torus two-point function is at least as large. So for U(1) and large β_M Theorem 2 is false: at β_T = 0 the model is a product of massless XY models.

## 9. Limits of the result

- *The couplings are very unequal.* β_T <= 3·10^{-5}/r(β_M)² is exponentially small and β_L >= K𝖡(β_M)^{10}r(β_M)² exponentially large in β_M. Appendix A gives e^{cβ} <= r(β) <= exp(C(1+β)²), the lower bound for large β; the C in the upper bound is huge (it contains the factor 8^{25} of Lemma A.6). That r(β) is of the order of the correlation length is known only through [OA].
- *The constant K is astronomically large.* Even if every other absolute constant were 1, the demand that the first quantity in (5.1) be at most 10^{-3}·2^{-k/10} for all k would force K_1 >= 10^{26}, that is K >= 10^{52}. No attempt was made to find good constants.
- *Physical meaning.* In the notation of the Corollary the transverse lattice spacing is ξ longitudinal spacings, and ξ is much larger than r(β), the correlation length of the matter fields in longitudinal spacings. So the large values of β_L and β_M only say that the longitudinal lattice is fine. Measured at the scale of the transverse spacing the matter fields are
  strongly coupled, by asymptotic freedom in two dimensions. The transverse correlation length is at most an absolute number of lattice units (on the face at most 1/1.6). So no limit inside the region is a rotation invariant four-dimensional theory; at most the two longitudinal cutoffs can be removed. The way to the isotropic theory, from ξ >= ξ_0(β) down to ξ = 1 at weak β, is untouched.
  What is not a strong coupling expansion here is the gap of the matter fields themselves; it is generated dynamically and comes from Theorem A.
- On the face (Theorem 2) the seed box has side 2r(β_M) in the longitudinal directions, and the constants are absolute. If r(β_M) itself is taken as the unit of length (a finite-volume definition of the scale: the size at which Δ_β first drops to 2^{-10}), Theorem 2 is a statement at one fixed physical size with constants independent of the longitudinal cutoff, and no other input is used. Given [OA], r(β_M) is of the order of the correlation length of the infinite system. In Theorem 3 the condition on β_L contains powers of 𝖡(β_M), that is powers of the logarithm of the cutoff. So, measured in units of r(β_M), the region of Theorem 3 shrinks to the face as β_M → ∞, and the only theories with both longitudinal cutoffs removed that are covered uniformly are those on the face. The factor 𝖡^{10} comes from crude second order estimates
  and is not expected to be needed; removing it needs an upper bound, uniform in the cutoff, on the twist stiffness of the O(4) model at lengths somewhat below r(β_M). Appendix A does not give this and [OA] does not state it.
- *Volumes.* The uniformity is along the boxes 2^k·(seed box), and in every limit of those torus states.
- *The rate β_L^{-1/2} in Theorem 3.* Heuristically, on the slices of side 2a used here a state with electric flux winding once has a rate of order a/β_L, that is β_L^{-1/2} up to logarithms, so for these finite slices one cannot expect a much better bound. In infinite volume winding flux is absent and the gap is expected to be of order 1/r(β_M). Neither statement is proved here.

## Appendix A (statement only; its proof has been reviewed separately and may be taken for granted here)

**Theorem A.** There is an absolute constant C such that for every β > 0 there is an even r with 4 <= r <= exp(C(1+β)²) and Δ_β(r) <= 2^{-10}.

## Appendix B (proof of Theorem 4) is reviewed separately and is not part of this text.
