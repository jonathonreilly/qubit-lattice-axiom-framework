# Text to be refereed: parts of Appendix C

(Extract. C.3, C.4 and C.5 are quoted without proof; take them as proved. C.8 is left out.)

## Setting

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

**Theorem 1 (box criterion).** Let ε(n) = max_i [2 log Z(n_i; 2n_j) - log Z(2n_i; 2n_j)], where (n_i; 2n_j) is the box with side n_i in direction i and 2n_j in the other directions j.
If ε(n) <= 1/100, then ε(2n) <= 50 ε(n)², and the theory has a volume-uniform gap from the box n with m_i = (1/n_i) log(1/(50 ε(n))). No symmetry between the directions is needed: any box shape, any couplings β_{μν} >= 0.

## Section 1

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

## Appendix C

**C.0 Statement.** The theory is the one of Section 0: d = 3 or 4, G = SU(2) (other groups in C.8), arbitrary couplings β_{μν} >= 0. <·>_N is the expectation on the torus with the sides N = (N_0,...,N_{d-1}). For a rectangle C with T links in direction μ and R links in direction ν let U_C be the ordered product of the links around C.

**Theorem 6.** Let n be a box with ε(n) <= 1/100, as in Theorem 1, and put
σ_{μν} := log(1/(50 ε(n)))/(2 n_μ n_ν) for μ ≠ ν. So σ_{μν} >= 0.34/(n_μ n_ν).
(a) Let F be a bounded local gauge invariant observable. If all sides N_μ go to infinity, in whatever way, then <F>_N converges. The limits define one state <·>_∞. It does not depend on the box n that passes the test, it is invariant under all symmetries of the lattice that preserve the couplings, and it has the gap of 1.4. The rate of convergence does not depend on the couplings: if K >= 4, N_μ >= 2^Kn_μ for all μ, |F| <= 1, and F depends only on links in 2^{K-1}n_i successive steps of each direction i, then |<F>_N - <F>_∞| <= 4^d 2^{-2^{K-1}}.
(b) *Area law.* |<½ tr U_C>_∞| <= e^{-σ_{μν}TR} for every coordinate plane (μ,ν) and all T, R >= 1. In finite volume, on the torus N = 2^kn with k >= 1, |<½ tr U_C>_N| <= 3e^{-σ_{μν}TR} for T <= N_μ/2 and R <= N_ν/2, and a twist by -1 in the plane (μ,ν) costs very little free energy: 0 <= log(Z(N)/Z^{tw}(N)) <= 0.03e^{-σ_{μν}N_μN_ν}, where Z^{tw}(N) is the partition function with this twist (C.1). On the periodic slice of this torus orthogonal to direction μ, every state with one unit of electric flux in direction ν (odd under the operator C_1 of C.1) has at least the energy σ_{μν}N_ν above the vacuum: T_μ has only eigenvalues <= λ_0e^{-σ_{μν}N_ν} on the odd functions.
(c) *Positive temperature.* Let L >= 2n_μ be an integer and give the direction μ the fixed side L. If the other sides go to infinity, in whatever way, the expectations of all bounded gauge invariant observables that are local up to winding around the direction μ converge. Let χ(x) be ½ tr of the product of the links U_μ along the closed line in direction μ through x. In the limit state, for every ν ≠ μ and R >= 1,
0 <= <χ(x)χ(x+Re_ν)> <= 2e^{-σ_{μν}LR},
and for a rectangle C with T < L links in direction μ and R links in direction ν, |<½ tr U_C>| <= 8^{T/L}e^{-σ_{μν}TR}.
(If ε(n) = 0, then σ = +∞, the expectations in (b) and (c) are 0, and Z^{tw}(N) = Z(N).)

**Consequences.** (1) *The isotropic theory.* Let Φ(D) = 16 log Z(D,D,D,D) - log Z(2D,2D,2D,2D). (This is the function in which the problem was posed to me.) Along the path that doubles the sides one after the other,
Φ(D) = 8 d_0(D,D,D,D) + 4 d_1(2D,D,D,D) + 2 d_2(2D,2D,D,D) + d_3(2D,2D,2D,D).
All terms are >= 0, and the last one is ε(D,D,D,D). So Φ(D) <= 1/100 at one size D gives the gap, the area law with σ >= 0.34/D², in infinite volume and on the tori with four equal sides 2^kD, k >= 1, and confinement at every temperature 1/L with an integer L >= 2D. If Φ(D) <= 1/100 holds for a sequence of cutoffs a → 0 at one fixed physical size ℓ = aD, the string tension in physical units, σ/a², stays >= 0.34/ℓ². The infinite volume limit is then uniform in the cutoff, by the rate in (a). So if F_a are gauge invariant observables, |F_a| <= 1, in a region of fixed physical size, and <F_a> has a limit a → 0 on the torus of side 2^kℓ for every large k, then <F_a>_∞ has a limit too, and it is the limit k → ∞ of the limits on the tori: the limits a → 0 and volume → ∞ can be exchanged.

**C.1 The twist.** The plane is (0,1); this is no restriction, since the couplings are arbitrary and ε(n) does not depend on the names of the directions. Write a point as (x,y), x = (x_0,x_1), y ∈ Y (the transverse torus). Fix x*. Let Z^{tw}(n) be the partition function in which the weight w(U_{01}(x*,y)) is replaced by w(-U_{01}(x*,y)) for every y ∈ Y (w = w_{β_{01}}), all other weights unchanged. Then Z^{tw}(n) > 0.

*Direction 0.* Let C_1 be the operator that changes the sign of the links U_1(x_1*,y), y ∈ Y, in the slice orthogonal to direction 0: (C_1ψ)(U) = ψ(c_1U). C_1 is unitary and C_1² = 1. It commutes with the gauge rotations; with V, because each plaquette in the slice contains two or none of these links; and with K, because w_b(UU'^{-1}) does not change if both arguments change sign. So C_1 commutes with T_0. Inserted between two slices it changes the sign of the plaquettes U_{01}(x*,y), y ∈ Y, and nothing else. So Z^{tw}(n) = Tr(T_0^{n_0}C_1).
*Direction 1.* In the same way Z^{tw}(n) = Tr(T_1^{n_1}C_0), where C_0 changes the sign of the links U_0(x_0*,y), y ∈ Y, in the slice orthogonal to direction 1.
*Direction i >= 2.* The twisted plaquettes lie in the slices orthogonal to direction i, at the same places in each slice. So Z^{tw}(n) = Tr(T_i^{tw})^{n_i}, T_i^{tw} = P e^{-V'/2}K e^{-V'/2}, where V' is V with ½ tr U_p replaced by -½ tr U_p for these plaquettes. V' is gauge invariant, so T_i^{tw} >= 0 and trace class as in 1.1.

Put O(n) := ½(Z(n) - Z^{tw}(n)), o(n) := O(n)/Z(n), g(n) := log Z(n) - log Z^{tw}(n) = -log(1 - 2o(n)). By the first two formulas
(Ca) O(n) = Tr T_0^{n_0}(1 - C_1)/2 = Tr T_1^{n_1}(1 - C_0)/2 >= 0,
the trace over the states that are odd under C_1 (or C_0). So 0 <= o(n) < 1/2 and g(n) >= 0.

**Lemma C.1.** For every box n (d_i, S_i, E_i as in Section 1):
(a) o(n) <= g(n); and g(n) <= 2.2 o(n) if o(n) <= 0.08.
(b) o(n) <= S_0(n) and o(n) <= S_1(n).
(c) o(E_0n) <= o(n)² e^{d_0(n)} and o(E_1n) <= o(n)² e^{d_1(n)}.
(d) For i >= 2: g(E_i²n) <= 3 g(E_in) + d_i(n).

*Proof.* (a) -log(1-x) >= x gives even o <= g/2. And -log(1-2o)/o is increasing and is < 2.2 at o = 0.08.
(b) The eigenvector of λ_0 of T_0 is a strictly positive function and λ_0 is simple. C_1 commutes with T_0 and maps positive functions to positive functions, so the vacuum is even. The odd states have eigenvalues λ_j, j >= 1, so O(n) <= Σ_{j>=1} λ_j^{n_0} = λ_0^{n_0}S_0(n) <= Z(n)S_0(n). Direction 1 is the same with the second formula in (Ca).
(c) By (Ca) O(E_0n) = Tr T_0^{2n_0}(1-C_1)/2 is the sum of μ_j² over the eigenvalues μ_j >= 0 of T_0^{n_0} on the odd states, and O(n) = Σμ_j. So O(E_0n) <= O(n)². Divide by Z(E_0n) = Z(n)²e^{-d_0(n)}. Direction 1 is the same.
(d) Let X >= 0 be trace class and t_k = Tr X^k. By Hölder's inequality log t_k is a convex function of k. As 2k = (2/3)·k + (1/3)·4k, 3 log t_{2k} <= 2 log t_k + log t_{4k}. So
(Cb) d(2k) <= d(k) for d(k) := 2 log t_k - log t_{2k}.
Let 𝓛 = log Z, 𝓛^{tw} = log Z^{tw} and d_i^{tw}(n) = 2𝓛^{tw}(n) - 𝓛^{tw}(E_in). (Cb) for X = T_i^{tw}, 𝓛^{tw}(n) <= 𝓛(n) and 𝓛^{tw}(E_in) = 𝓛(E_in) - g(E_in) give
d_i^{tw}(E_in) <= d_i^{tw}(n) <= d_i(n) + g(E_in).
Hence g(E_i²n) = 𝓛(E_i²n) - 𝓛^{tw}(E_i²n) = 2g(E_in) - d_i(E_in) + d_i^{tw}(E_in) <= 3g(E_in) + d_i(n), as d_i(E_in) >= 0. ∎

**C.2 The steps of Theorem 1 with some sides fixed.** The proof of Theorem 1 uses only the Lemmas 1.2 and 1.3. They hold for every box. So one may keep some of the sides fixed.

**Lemma C.2.** Let 𝓓 be a set of f directions, 1 <= f <= d, and N a box with arbitrary integer sides. For i ∈ 𝓓 and a subset S of 𝓓∖{i} let N(i,S) be the box with the side N_i in direction i, 4N_j for j ∈ S, 2N_j for the other j ∈ 𝓓 and N_l for l ∉ 𝓓. Let u = u(N) := max_{i∈𝓓} d_i(N(i,∅)) <= 1/100. Then
d_i(N(i,S)) <= h_s u, s = |S|, with h_0 = 1, h_1 = 2.006, h_2 = 4.04, h_3 = 8.2.
If N' is N with all sides in the directions of 𝓓 doubled, then u(N') <= c_f u(N)² with c_1 = 0.6, c_2 = 2.42, c_3 = 10, c_4 = 50.

*Proof.* Let j ∈ S and S' = S∖{j}. Then N(i,S) = E_jN(i,S') and E_iN(i,S') = E_jN(j,S'). By 1.3 and then 1.2 (c),
d_i(N(i,S)) <= 2d_i(N(i,S')) + d_j(E_jN(j,S')) <= 2h_{s-1}u + 0.6(h_{s-1}u)².
With u <= 1/100 this gives the numbers h_s one after the other. All h_su are <= 1/10, as 1.2 (c) requires. Finally N'(i,∅) = E_iN(i,𝓓∖{i}), so u(N') <= 0.6(h_{f-1}u)² <= c_fu². ∎

For all d directions and N = n we have u = ε(n), and this is the proof of Theorem 1.

*One side of arbitrary length.* Let i ≠ j, let N be a box with integer sides, and let N' be the box with a side N'_j >= N_j in direction j and otherwise the same sides. Then
(Cc) d_i(N') <= (N'_j/N_j)[d_i(N) + S_j(E_iN)] + 2S_j(N).
Indeed, let λ and λ' be the top eigenvalues of T_j on the slices of N and of E_iN. Then Z(N') <= λ^{N'_j-N_j}Z(N), Z(N) = λ^{N_j}(1+S_j(N)) and Z(E_iN') >= λ'^{N'_j}. So d_i(N') <= N'_j(2 log λ - log λ') + 2 log(1+S_j(N)), and N_j(2 log λ - log λ') = d_i(N) - 2 log(1+S_j(N)) + log(1+S_j(E_iN)) <= d_i(N) + S_j(E_iN).

**C.3 Long boxes.** Fix a number q with 50 ε(n) <= q <= 1/2 and q > 0. Put q_p := q^{2^p}. So q_{p+1} = q_p², q_p <= 1/4 for p >= 1, and by Theorem 1
50 ε(2^p n) <= q_p for all p >= 0.
Write [a_0,a_1;a_2,a_3] (for d = 3: [a_0,a_1;a_2]) for the box with the sides 2^{a_μ}n_μ, and d_i[a], g[a], o[a] for the quantities at this box.

**Lemma C.3.** Let k >= 1.
(a) For m >= k-1 let x_m be the maximum of the numbers d_i[a] with i >= 1, a_0 = k, a_i = m and a_j = m+1 for j ∉ {0,i}. Then x_{k-1} <= 0.02q_{k-1}, and x_m <= 0.004q_m for m >= k.
(b) Let m >= k. For p >= m-1 let y_p be the maximum of d_2[k,m;p,p+1] and d_3[k,m;p+1,p] (for d = 3: y_p = d_2[k,m;p]). Then y_{m-1} <= 0.02q_{m-1}, y_m <= 0.001q_m, and y_p <= 3·10^{-6}q_p for p >= m+1.
(c) Let m >= max(1,k-1) and p >= m+1. Then d_1[k,m;p,p] <= 0.0041·4^{p-m-1}q_m if m >= k, and d_1[k,m;p,p] <= 0.0201·4^{p-m-1}q_m if m = k-1 (for d = 3 the same for d_1[k,m;p]).
The same holds with the directions 0 and 1 exchanged.

(Proof left out.)

**C.4 Proposition (the odd part).** Let q be as in C.3, let k, m >= 1 and max(k,m) <= p <= k+m+1. The box B = [k,m;p,p] (for d = 3: [k,m;p]) satisfies
o(B) <= 0.01 q^{2^{k+m-1}}.
Moreover (Ce) o[k,k;2k+2,2k+2] <= 0.036 q^{2^{2k-1}} (for d = 3: o[k,k;2k+2]).
The plane section of B has the area A = 2^{k+m}n_0n_1. So for q = 50 ε(n) the bound is 0.01e^{-σ_{01}A}. The torus 2^kn, k >= 1, is the case m = p = k.

(Proof left out.)

**C.5 Lemma (Wilson loop and odd part on one torus).** Let C be a rectangle in the plane (0,1) with T links in direction 0 and R links in direction 1. For a point x let χ(x) be ½ tr of the product of the links U_0 along the closed line in direction 0 through x, and c_R := <χ(x)χ(x+Re_1)>_n. (T and R without index are the sides of the loop, T_i with an index is a transfer operator.)
(a) If 1 <= R <= n_1/2, then 0 <= c_R <= 2o(n)^{R/n_1}.
(b) If also 1 <= T < n_0, then |<½ tr U_C>_n| <= 8^{T/n_0} o(n)^{TR/(n_0n_1)}.

(Proof left out.)

**C.6 Lemma (one limit state).** Let F be a gauge invariant function of the links, |F| <= 1.
(a) Let N be a box, N_i even, M >= N_i an integer, and let F depend only on links in N_i/2 successive steps of direction i; it may wind around the other directions. Let N^+ and N^- be the boxes that have the side M and the side N_i/2 in direction i in place of N_i. Then |<F>_{N^+} - <F>_N| <= 4S_i(N^-).
(b) Let 𝓓 be a set of f >= 1 directions, N° a box with integer sides, u = u(N°) the number of Lemma C.2, and assume u <= 4^{1-f}/100. For k >= 0 let N^{(k)} be the box with the sides 2^kN°_i, i ∈ 𝓓, and N°_l, l ∉ 𝓓. Let N be a box with integer sides N_i >= 2N°_i for i ∈ 𝓓 and N_l = N°_l for l ∉ 𝓓. Let F depend only on links in N°_i successive steps of each direction i ∈ 𝓓; it may wind around the other directions. Then
|<F>_N - <F>_{N^{(1)}}| <= 25(4^f-1)u.
There is no upper bound on the sides of N.

*Proof.* (a) The three boxes have the same transfer operator T_i. Let t = N_i/2 and m ∈ {N_i,M}. As in 1.4, <F> = Tr(AT_i^{m-t})/Tr T_i^m with ‖A‖ <= λ_0^t. Let f = <Ω,AΩ>λ_0^{-t}, |f| <= 1, and s = S_i(N^-) = Σ_{j>=1}(λ_j/λ_0)^{N_i/2}. Since m-t >= N_i/2, λ_0^{-m}Tr(AT_i^{m-t}) = f + r with |r| <= s, and λ_0^{-m}Tr T_i^m = 1 + s' with 0 <= s' <= s. So <F> = (f+r)/(1+s') differs from f by |r - fs'|/(1+s') <= 2s, for both values of m.
(b) By induction on f, and for given f by induction on the integer k >= 1 for which the smallest of the ratios N_i/N°_i, i ∈ 𝓓, lies in [2^k,2^{k+1}).
*The case k >= 2.* By Lemma C.2 u(N^{(1)}) <= 50u² <= u/2, and N_i >= 2N^{(1)}_i for i ∈ 𝓓. So the claim holds for N^{(1)} in place of N° (there k-1 stands in place of k), and it says |<F>_N - <F>_{N^{(2)}}| <= 25(4^f-1)u/2. Now go from N^{(1)} to N^{(2)} by doubling the directions of 𝓓 one after the other. In the s-th step (s = 0,1,...) the box N^- of (a) is a box N°(i,S) of Lemma C.2 with |S| = s. So by (a) and 1.2 (b) all steps together cost at most 4·0.54·(1+2.006+4.04+8.2)u <= 33u <= 25(4^f-1)u/2.
*The case k = 1.* There is a j ∈ 𝓓 with 2N°_j <= N_j < 4N°_j. Let N* be N^{(1)} with the side N_j in direction j. By (a) with M = N_j, |<F>_{N*} - <F>_{N^{(1)}}| <= 4S_j(N°(j,∅)) <= 2.16u. If f = 1, then N* = N, and the claim is proved. Let f >= 2, 𝓓' = 𝓓∖{j}, and let N°° be N° with the side N_j in direction j. The box N^{(1)} that belongs to N°° and 𝓓' is N*. We show below that u(N°°) <= 4u. This is <= 4^{1-(f-1)}/100, so the claim for f-1 gives
|<F>_N - <F>_{N^{(1)}}| <= 2.16u + 25(4^{f-1}-1)·4u <= 25(4^f-1)u.
Let i ∈ 𝓓' and M = N°(i,∅). The number d_i that enters u(N°°) is d_i(M'), where M' is M with the side N_j in place of M_j = 2N°_j. We have d_i(M) <= u and E_iM = N^{(1)} = E_jN°(j,∅), so d_j(E_iM) <= 0.6u² by 1.2 (c). The identity in 1.3 gives 2d_j(M) = 2d_i(M) - d_i(E_jM) + d_j(E_iM) <= 2u + 0.6u². So by 1.2 (b) S_j(M) <= 0.55u and S_j(E_iM) <= 0.01u. As N_j < 2M_j, (Cc) gives
d_i(M') <= 2(u + 0.01u) + 1.1u <= 4u. ∎

**C.7 Proof of Theorem 6.** (a) Take all d directions for 𝓓 in C.6 (b) and N° = 2^{K-1}n, so that u = ε(2^{K-1}n) <= q_{K-1}/50 <= 2^{-2^{K-1}}/50. For K >= 4 this is at most 4^{1-d}/100. So if |F| <= 1 and F depends only on links in 2^{K-1}n_i successive steps of each direction i, then |<F>_N - <F>_{2^Kn}| <= 25(4^d-1)u <= ½4^d2^{-2^{K-1}} for all boxes N with N_μ >= 2^Kn_μ for all μ. The right side goes to 0 as K → ∞. So the numbers <F>_{2^Kn} form a Cauchy sequence. Let <F>_∞ be its limit. Then <F>_N → <F>_∞ when all sides of N go to infinity, in whatever way, and the rate in (a) holds, because <F>_N and <F>_∞ both differ from <F>_{2^Kn} by at most ½4^d2^{-2^{K-1}}. This description of the limit does not use n, so every box that passes the test gives the same state. If θ is a symmetry of the lattice that preserves the couplings, then <F∘θ>_N is the expectation of F on the torus with permuted sides, so the limit is invariant. The gap is 1.4.
(b) Let (μ,ν) = (0,1) and N = 2^kn, k >= 1. By C.4 with m = p = k, o(N) <= 0.01q^{2^{2k-1}}, and 2^{2k-1} = N_0N_1/(2n_0n_1). So C.1 (a) gives log(Z(N)/Z^{tw}(N)) = g(N) <= 2.2o(N) <= 0.03q^{N_0N_1/(2n_0n_1)}, and C.5 (b) gives
|<½ tr U_C>_N| <= 8^{T/N_0}o(N)^{TR/(N_0N_1)} <= 8^{T/N_0}q^{TR/(2n_0n_1)} for T < N_0 and R <= N_1/2.
If ε(n) > 0 take q = 50 ε(n). If ε(n) = 0, every q ∈ (0,1/2] is allowed, so the left sides are 0. For T <= N_0/2 the prefactor is at most 8^{1/2} < 3. This is the statement in finite volume. For the states with flux let λ_- be the largest eigenvalue of T_0 on the odd functions. By (Ca) λ_-^{N_0} <= O(N) = o(N)Z(N) = o(N)(1+S_0(N))λ_0^{N_0}, and 0.01(1+S_0(N)) <= 1. So λ_- <= λ_0q^{N_1/(2n_0n_1)}. For k → ∞ the prefactor tends to 1, and <½ tr U_C>_N → <½ tr U_C>_∞ by (a), because ½ tr U_C is a local gauge invariant observable.
(c) Let (μ,ν) = (0,1), let L >= 2n_0 be an integer and k >= 1 the integer with 2^kn_0 <= L < 2^{k+1}n_0. Write (L,b_1;b_2,b_3) (for d = 3: (L,b_1;b_2)) for the box with the side L in direction 0 and the sides 2^{b_i}n_i in the directions i >= 1. The number q is the one of C.3.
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

*Step 3. Conclusion.* Let F be a bounded gauge invariant function of links that lie in a bounded region up to translations in direction 0. Use C.6 (b) with 𝓓 = {1,...,d-1} and for N° the box with the sides L and 2^mn_i, i >= 1. Then u(N°) = x^L_m → 0 as m → ∞, so for large m it is at most 4^{2-d}/100, as C.6 (b) requires. So, as in (a), <F>_N converges when the sides N_i, i >= 1, go to infinity in whatever way. For the limit of <χ(x)χ(x+Re_1)>_N we may therefore use the boxes in (Cf). By C.5 (a), for 2^mn_1 >= 2R,
0 <= <χ(x)χ(x+Re_1)> <= 2(0.037X_m)^{R/(2^mn_1)} <= 2q^{LR/(2n_0n_1)}.
For q = 50 ε(n) the right side is 2e^{-σ_{01}LR}. In the same way C.5 (b) gives |<½ tr U_C>| <= 8^{T/L}(0.037X_m)^{TR/(L2^mn_1)} <= 8^{T/L}q^{TR/(2n_0n_1)} for T < L. If ε(n) = 0, every q ∈ (0,1/2] is allowed, and the left sides are 0. ∎

*Remark (spatial loops at positive temperature).* Keep the side L >= 2n_0 of direction 0 fixed and regard the theory as one in the d-1 directions 1,...,d-1; direction 0 is now an internal label. The lemmas of Section 1 and of this appendix hold for it, because they never use more than the transfer operators in the directions that occur (if only two directions are left, C.3 (b), (c) and step (ii) of C.4 are empty, and in step (i) d_1(B') is the number x_{m'} of C.3 (a)). By Step 1 its number ε at the box (2^kn_1,...,2^kn_{d-1}) is x^L_k <= 0.035q_k <= 1/100. So Theorem 1 and Theorem 6 (b), applied to it, say that in the state of (c) correlations decay exponentially in the directions i >= 1, and that the Wilson loops in the planes (μ,ν) with μ, ν ≠ 0 have an area law with a string tension of at least log(1/(50x^L_k))/(2·4^kn_μn_ν) >= 0.41/(4^kn_μn_ν). For the isotropic theory and L >= 2D this is >= 0.41/L².

*Remark (long transverse sides).* The bound on the cost of a twist is not restricted to the tori 2^kn. Let i be a transverse direction, keep the other sides fixed, and write g(M), S_i(M) for the box with the side M in direction i. For integers M' >= 2M
g(M') <= (M'/M - 1)(g(2M) + S_i(M)).
Indeed, k ↦ log Tr(T_i^{tw})^k is convex, so log Z^{tw}(M') >= log Z^{tw}(2M) + (M'/M-2)(log Z^{tw}(2M) - log Z^{tw}(M)); and log Z(M') <= log Z(2M) + (M'-2M)log λ_0. We subtract and use log Z^{tw}(2M) >= 2M log λ_0 - g(2M) and log Z^{tw}(M) <= log Z(M) <= M log λ_0 + S_i(M). So with a longer transverse side the cost grows at most in proportion to it: per unit of transverse length it stays exponentially small in the area of the plane section.

