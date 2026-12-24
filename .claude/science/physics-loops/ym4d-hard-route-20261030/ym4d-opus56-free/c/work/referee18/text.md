# Text for a short, narrow reading

Setting. d = 3 or 4, group SU(2), lattice gauge theory on a torus with the integer sides n = (n_0,...,n_{d-1}), Haar probability measure on every link, and for every plaquette p in the plane (μ,ν) the weight w_{β_{μν}}(U_p), w_b(U) = exp(-b(1 - ½ tr U)), with arbitrary β_{μν} >= 0. Z(n) is the partition function. In the box test of Theorem 1 below ε(n) := max_i d_i(n_i; 2n_j) (side n_i in direction i, 2n_j in all others).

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

*(Theorem 1: if ε(n) <= 1/100 then 50 ε(2^k n) <= (50 ε(n))^{2^k} for all k >= 0, and there is a volume-uniform gap.)*

Notation for the appendix: for a box n with ε(n) <= 1/100 put σ_{μν} := log(1/(50 ε(n)))/(2 n_μ n_ν).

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

*(The proof of Lemma C.3 is left out here. Take the lemma as given.)*

**C.4 Proposition (the odd part).** Let q be as in C.3, let k, m >= 1 and max(k,m) <= p <= k+m+1. The box B = [k,m;p,p] (for d = 3: [k,m;p]) satisfies
o(B) <= 0.01 q^{2^{k+m-1}}.
Moreover (Ce) o[k,k;2k+2,2k+2] <= 0.036 q^{2^{2k-1}} (for d = 3: o[k,k;2k+2]).
The plane section of B has the area A = 2^{k+m}n_0n_1. So for q = 50 ε(n) the bound is 0.01e^{-σ_{01}A}. The torus 2^kn, k >= 1, is the case m = p = k.

*Proof.* d = 4; for d = 3 there is one transverse step instead of two, and the errors are smaller. The first claim is symmetric in the directions 0 and 1, so let m >= k. The proof is by induction on k+m; for given k and m all p are treated together. Put Q := q^{2^{k+m-1}}, the power in the claim.

*Start: k = m = 1.* By C.1 (b), 1.2 (b), (c) and C.3 (a), (c),
o[1,1;1,1] <= 0.54d_0(2n) <= 0.54·0.6ε(n)² <= 0.01q², o[1,1;2,2] <= 0.54d_1[1,1;2,2] <= 0.54·0.004q_1 <= 0.01q², o[1,1;3,3] <= 0.54d_1[1,1;3,3] <= 0.54·0.0041·4q_1 <= 0.01q².

*Step.* Let k+m >= 3. Then m >= 2 and m' := m-1 >= max(1,k-1).

(i) *Doubling of direction 1.* Let max(k,m) <= p' <= k+m. Then max(k,m') <= p' <= k+m'+1, so the claim is known for B' = [k,m';p',p']: o(B') <= 0.01q^{2^{k+m-2}}. (For m = k this is the claim with the directions 0 and 1 exchanged.) By C.3 (c) with m' in place of m (the larger of the two constants covers both cases)
d_1(B') <= 0.0201·4^{p'-m}q_{m'} <= 0.0201·4^{m'+1}2^{-2^{m'}} <= 0.0201·4 <= 0.1,
because p'-m <= k <= m = m'+1, q_{m'} <= 2^{-2^{m'}}, and 4^l <= 2^{2^l} for l >= 1. So C.1 (c) gives
(Cd) o[k,m;p',p'] <= e^{0.1}(0.01q^{2^{k+m-2}})² <= 1.2·10^{-4}Q.
This is stronger than the claim for p = p'. So the claim holds for all p <= k+m.

(ii) *Doubling of the directions 2 and 3.* Let the sides in the directions 0 and 1 be any fixed integers, and write g(p,p') and d_i(p,p') for the quantities at the box with the sides 2^pn_2 and 2^{p'}n_3 in the directions 2 and 3. Let y_p be the maximum of d_2(p,p+1) and d_3(p+1,p). If p >= 1 and y_{p-1} <= 1/100, then
(Cg) g(p+1,p+1) <= 9g(p,p) + 5.006y_{p-1}.
Indeed, C.1 (d) for direction 2 and then for direction 3 gives
g(p+1,p) <= 3g(p,p) + d_2(p-1,p) <= 3g(p,p) + y_{p-1}, g(p+1,p+1) <= 3g(p+1,p) + d_3(p+1,p-1) <= 9g(p,p) + 3y_{p-1} + 2.006y_{p-1};
the last bound is Lemma C.2 for 𝓓 = {2,3} with s = 1. (For d = 3 there is one step: g(p+1) <= 3g(p) + y_{p-1} with y_p = d_2(p).)
*The case p = k+m+1.* Use (Cg) with k+m in place of p; the numbers y are those of C.3 (b). By (Cd) and C.1 (a), g[k,m;k+m,k+m] <= 2.7·10^{-4}Q, and since k+m-1 >= m, y_{k+m-1} <= 0.001q_{k+m-1} = 0.001Q. So
o(B) <= g(B) <= (9·2.7·10^{-4} + 0.0051)Q <= 0.01Q.

*Proof of (Ce).* For k = 1, o[1,1;4,4] <= 0.54d_1[1,1;4,4] <= 0.54·0.0041·4²q_1 <= 0.036q². Let k >= 2 and m = k, and use (Cg) twice, with p = 2k and p = 2k+1. Now p-1 >= 2k-1 >= m+1, so y_{p-1} <= 3·10^{-6}q_{p-1} <= 3·10^{-6}Q. The first step gives g[k,k;2k+1,2k+1] <= (9·2.7·10^{-4} + 2·10^{-5})Q <= 0.0025Q, the second one o[k,k;2k+2,2k+2] <= g[k,k;2k+2,2k+2] <= (9·0.0025 + 2·10^{-5})Q <= 0.036Q. ∎

**From the proof of Theorem 6 (the trivial case).** (Here q ∈ [50 ε(n),1/2] is the number of C.3.)
If ε(n) > 0 take q = 50 ε(n). If ε(n) = 0, every q ∈ (0,1/2] is allowed, so the left sides are 0. (This happens only in the trivial case. If β_{μν} > 0 for some μ ≠ ν, let φ be ½ tr of the product of the links along a closed line in direction ν and ψ = e^{V/2}φ in the slice orthogonal to μ. ψ is gauge invariant and orthogonal to all functions that are even under the operator C_1 of this plane, and <ψ,T_μψ> = <φ,Kφ> > 0. So S_μ > 0 for every box, and ε(n) > 0.)

**The remark to be checked.**
*Remark (long transverse sides; from the referees of version 9).* The bound on the cost of a twist is not restricted to the tori 2^kn. Let i be a transverse direction, keep the other sides fixed, and write g(M), S_i(M) for the box with the side M in direction i. For integers M' >= 2M
(Ch) g(M') <= (M'/M - 1)(g(2M) + log(1+S_i(M))).
Indeed, k ↦ log Tr(T_i^{tw})^k is convex, so log Z^{tw}(M') >= log Z^{tw}(2M) + (M'/M-2)(log Z^{tw}(2M) - log Z^{tw}(M)); and log Z(M') <= log Z(2M) + (M'-2M)log λ_0. We subtract and use log Z^{tw}(2M) >= 2M log λ_0 - g(2M) and log Z^{tw}(M) <= log Z(M) = M log λ_0 + log(1+S_i(M)).
Now let k, m >= 1, let the plane section have the sides 2^kn_0 and 2^mn_1, so that its area is A = 2^{k+m}n_0n_1, and put M_i = 2^{k+m}n_i for i >= 2. Then for all integers M'_i >= 2M_i the box with these sides satisfies
(Ci) log(Z/Z^{tw}) <= 0.023 e^{-σ_{01}A} Π_{i>=2} (M'_i/M_i).
So the free energy of a vortex sheet per unit of transverse volume is exponentially small in the area of the plane section, however long the transverse sides are.
*Proof.* We may assume m >= k. Let q = 50 ε(n) > 0, P = k+m and X = q^{2^{P-1}} = e^{-σ_{01}A}; so q_P <= X. By C.4 (with p = P+1) and C.1 (a), g <= 0.022X at the box with the transverse sides 2M_i. Let d = 4. By C.3 (b) S_2(M_2,2M_3) <= 0.54y_P <= 2·10^{-6}q_P. (We write only the transverse sides.) So (Ch) in direction 2 gives g(M'_2,2M_3) <= 0.0221(M'_2/M_2 - 1)X. For direction 3 we need S_3(M'_2,M_3). In general log(1+S_i) <= d_i, because d_i = 2 log(1+S_i) - log(1+S'), where S' <= S_i belongs to the doubled side. By (Cc) with i = 3, j = 2 and N = (2M_2,M_3)
d_3(M'_2,M_3) <= (M'_2/(2M_2))[d_3(2M_2,M_3) + S_2(2M_2,2M_3)] + 2S_2(2M_2,M_3).
Here d_3(2M_2,M_3) <= y_P <= 3·10^{-6}q_P. By 1.2 S_2(2M_2,2M_3) <= 0.54·0.6y_P², and since d_2(M_2,M_3) <= 0.6d_2(M_2/2,M_3)² <= 0.6y_{P-1}² <= 10^{-6}q_P, also S_2(2M_2,M_3) <= 0.54·0.6·10^{-12}q_P². So d_3(M'_2,M_3) <= 2·10^{-6}(M'_2/M_2)q_P, and (Ch) in direction 3 gives
g(M'_2,M'_3) <= (M'_3/M_3 - 1)(0.0221 + 2·10^{-6})(M'_2/M_2)X <= 0.023(M'_2/M_2)(M'_3/M_3)X.
For d = 3 the first of the two steps is the whole proof. ∎
For transverse sides shorter than 2M_i the area bound is proved only for the dyadic boxes of C.4. The factor e^{-σ_{01}A} cannot be read off from (Ch) alone: S_i(M) is small because M is long, not because A is large, and here M_i has been chosen so long that q_P <= X.
