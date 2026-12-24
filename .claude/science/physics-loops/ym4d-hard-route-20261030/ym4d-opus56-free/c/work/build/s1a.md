
## Appendix C. The box test also gives an area law (Theorem 6)

**C.0 Statement.** The theory is the one of Section 0: d = 3 or 4, G = SU(2) (other groups in C.8), arbitrary couplings β_{μν} >= 0. <·>_N is the expectation on the torus with the sides N = (N_0,...,N_{d-1}). For a rectangle C with T links in direction μ and R links in direction ν let U_C be the ordered product of the links around C.

**Theorem 6.** Let n be a box with ε(n) <= 1/100, as in Theorem 1, and put
σ_{μν} := log(1/(50 ε(n)))/(2 n_μ n_ν) for μ ≠ ν. So σ_{μν} >= 0.34/(n_μ n_ν).
(a) Let F be a bounded local gauge invariant observable. If all sides N_μ go to infinity with bounded ratios N_μ/N_ν, then <F>_N converges. The limits define one state <·>_∞. It does not depend on the box n that passes the test, it is invariant under all symmetries of the lattice that preserve the couplings, and it has the gap of 1.4.
(b) |<½ tr U_C>_∞| <= e^{-σ_{μν}TR} for every coordinate plane (μ,ν) and all T, R >= 1.
(c) *Positive temperature.* Let k >= 1 and give one direction μ the fixed side L = 2^k n_μ. The states on the tori with the other sides 2^m n_i, i ≠ μ, converge as m → ∞. Let χ(x) be ½ tr of the product of the links U_μ along the closed line in direction μ through x. In the limit state, for every ν ≠ μ and R >= 1,
0 <= <χ(x)χ(x+Re_ν)> <= 2e^{-σ_{μν}LR}.
(If ε(n) = 0, then σ = +∞ and the expectations in (b) and (c) are 0.)

So one box that passes the test gives a mass gap and confinement of static charges of half-integer spin (C.8) together, and the confinement also holds at the temperatures 1/(2^k n_μ), k >= 1.
The rates in Theorem 1 are m_i = (1/n_i) log(1/(50 ε(n))), so σ_{μν} = m_μ/(2n_ν). The factor 2 is there because the slices in the test have the side 2n_ν: a flux line around such a slice contributes about 2e^{-2σn_μn_ν} to ε(n), so for small ε(n) one should not expect more from the test (heuristic remark).

**Consequences.** (1) *The isotropic theory.* Let Φ(D) = 16 log Z(D,D,D,D) - log Z(2D,2D,2D,2D). (This is the function in which the problem was posed to me.) Along the path that doubles the sides one after the other,
Φ(D) = 8 d_0(D,D,D,D) + 4 d_1(2D,D,D,D) + 2 d_2(2D,2D,D,D) + d_3(2D,2D,2D,D).
All terms are >= 0, and the last one is ε(D,D,D,D). So Φ(D) <= 1/100 at one size D gives the gap, the area law with σ >= 0.34/D², and confinement at the temperatures 1/(2^k D), k >= 1. If Φ(D) <= 1/100 holds for a sequence of cutoffs a → 0 at one fixed physical size ℓ = aD, the string tension in physical units, σ/a², stays >= 0.34/ℓ².
(2) *The region of Theorem 3.* There 50 ε(n) <= 2^{-k/10}/20 for n = (a,a,M,M) (7.2). So there is an area law in all six coordinate planes (three for d = 3). In the plane (0,1), a² < 4Mβ_L < 32kβ_L gives σ_{01} >= (log 20 + 0.0693k)/(2a²) >= 10^{-3}/β_L. This is the order of the string tension 3/(2β_L) of the two-dimensional theory with coupling β_L.
(3) *Theories without an area law (a comment, not used).* By C.8, Theorem 6 holds for the groups Z_2 and U(1) as well. What can fail there is the hypothesis. For Z_2, d >= 3 and large β, Forsström and Viklund (arXiv:2304.08286, Theorem 1.2) prove a perimeter law with free boundary conditions, and by Griffiths' inequality a Wilson loop on a torus is at least as large as in a box with free boundary inside the torus. So at such β the test ε(n) <= 1/100 fails for every box n, although local observables cluster exponentially (cluster expansion). The test sees more than a gap of local observables: it needs a unique vacuum on the torus.
For U(1), d = 4 and large β there is a perimeter law and a massless photon (Guth 1980, Fröhlich and Spencer 1982), and with Ginibre's inequality in place of Griffiths' the test must fail in the same way. I did not check for which action and which boundary conditions these two papers prove it.
(4) *Deconfinement (a comment, not used).* According to its abstract, Borgs and Seiler (Commun. Math. Phys. 91 (1983) 329) prove that in at least three space dimensions, for a fixed side L in the time direction, there is no confinement at weak coupling. By (c) the test must then fail for every box n that has 2^k n_μ = L for some k >= 1 and some μ.

**What is known and what is added.** That an exponentially small free energy of a vortex sheet gives the area law is due to 't Hooft (1979), Mack and Petkova (1980), Tomboulis and Yaffe (1985); the inequality is in Kanazawa, arXiv:0808.3442, Theorem 1, for SU(2). Lemma C.5 is a version of it with another prefactor, proved here to keep the text complete. Inequalities between the string tensions of Wilson, Polyakov and 't Hooft loops are in Borgs and Seiler (1983). Chatterjee (Commun. Math. Phys. 385, 2021) proves an area law from exponential decay under arbitrary boundary conditions; Durhuus and Fröhlich (1980) have a criterion of a similar kind.
In the record of the project for which this text was written there are two partial statements: the doubling of the sides of the plane of the loop (Theorem F in the file `gap-crux-restate.md`; here C.1 (c)), and a doubling of a transverse side with an additive error (Lemma TD in `gap-crux-exercise2-max.md`). The additive error is of the size e^{-m·(transverse side)}, far above e^{-σ·area} on tori of equal sides. For this reason the record calls the area law open and makes it depend on two further inequalities, called (TUBE') and (TS-theta) there.
What is added here is the remark that these inequalities are not needed. The transverse sides may grow like the area of the plane section, and then the error is as small as e^{-σ·area}; and by C.1 (d) the error is bounded by untwisted quantities. I found no statement of Theorem 6 in the literature (a handful of web searches), which proves nothing about its novelty.
An area law for the vortex free energy on tori with four equal sides is not proved here, and neither is (TUBE').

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

**Lemma C.2.** Let 𝓓 be a set of f directions, 1 <= f <= 4, and N a box with arbitrary integer sides. For i ∈ 𝓓 and a subset S of 𝓓∖{i} let N(i,S) be the box with the side N_i in direction i, 4N_j for j ∈ S, 2N_j for the other j ∈ 𝓓 and N_l for l ∉ 𝓓. Let u = u(N) := max_{i∈𝓓} d_i(N(i,∅)) <= 1/100. Then
d_i(N(i,S)) <= h_s u, s = |S|, with h_0 = 1, h_1 = 2.006, h_2 = 4.04, h_3 = 8.2.
If N' is N with all sides in the directions of 𝓓 doubled, then u(N') <= c_f u(N)² with c_1 = 0.6, c_2 = 2.42, c_3 = 10, c_4 = 50.

*Proof.* Let j ∈ S and S' = S∖{j}. Then N(i,S) = E_jN(i,S') and E_iN(i,S') = E_jN(j,S'). By 1.3 and then 1.2 (c),
d_i(N(i,S)) <= 2d_i(N(i,S')) + d_j(E_jN(j,S')) <= 2h_{s-1}u + 0.6(h_{s-1}u)².
With u <= 1/100 this gives the numbers h_s one after the other. All h_su are <= 1/10, as 1.2 (c) requires. Finally N'(i,∅) = E_iN(i,𝓓∖{i}), so u(N') <= 0.6(h_{f-1}u)² <= c_fu². ∎

For all d directions and N = n we have u = ε(n), and this is the proof of Theorem 1.

**C.3 Long boxes.** Fix a number q with 50 ε(n) <= q <= 1/2 and q > 0. Put q_p := q^{2^p}. So q_{p+1} = q_p², q_p <= 1/4 for p >= 1, and by Theorem 1
50 ε(2^p n) <= q_p for all p >= 0.
Write [a_0,a_1;a_2,a_3] (for d = 3: [a_0,a_1;a_2]) for the box with the sides 2^{a_μ}n_μ, and d_i[a], g[a], o[a] for the quantities at this box.

**Lemma C.3.** Let k >= 1.
(a) For m >= k-1 let x_m be the maximum of the numbers d_i[a] with i >= 1, a_0 = k, a_i = m and a_j = m+1 for j ∉ {0,i}. Then x_{k-1} <= 0.02q_{k-1}, and x_m <= 0.004q_m for m >= k.
(b) Let m >= k. For p >= m-1 let y_p be the maximum of d_2[k,m;p,p+1] and d_3[k,m;p+1,p] (for d = 3: y_p = d_2[k,m;p]). Then y_{m-1} <= 0.02q_{m-1}, and y_p <= 0.001q_p for p >= m.
(c) Let m >= max(1,k-1) and p >= m+1. Then d_1[k,m;p,p] <= 0.0041·4^{p-m-1}q_m if m >= k, and d_1[k,m;p,p] <= 0.0201·4^{p-m-1}q_m if m = k-1 (for d = 3 the same for d_1[k,m;p]).
The same holds with the directions 0 and 1 exchanged.

*Proof.* (a) x_m is the number u of Lemma C.2 for 𝓓 = {1,...,d-1} and the box [k,m;m,m]. The numbers in x_{k-1} occur in ε(2^{k-1}n), so x_{k-1} <= q_{k-1}/50. By Lemma C.2 with f <= 3, 10x_{m+1} <= (10x_m)². So 10x_m <= (q_{k-1}/5)^{2^{m-k+1}} = 5^{-2^{m-k+1}}q_m.
(b) y_p is the number u of Lemma C.2 for 𝓓 = {2,...,d-1} and the box [k,m;p,p]. For p = m-1 the numbers in y_p occur in x_{m-1}, so y_{m-1} <= 0.02q_{m-1} by (a). By Lemma C.2 with f <= 2, y_{p+1} <= 2.42y_p². So y_m <= 2.42·0.0004q_m <= 0.001q_m, and by induction y_{p+1} <= 2.42·10^{-6}q_{p+1} <= 0.001q_{p+1} for p >= m.
(c) d = 4. For p = m+1 the number d_1[k,m;m+1,m+1] occurs in x_m. By 1.3 with (i,j) = (1,2) and then (1,3)
d_1[k,m;p+1,p] <= 2d_1[k,m;p,p] + d_2[k,m+1;p,p], d_1[k,m;p+1,p+1] <= 2d_1[k,m;p+1,p] + d_3[k,m+1;p+1,p].
Let y' be the numbers of (b) with m+1 in place of m; m+1 >= k, and p >= m+1. By 1.2 (c) d_2[k,m+1;p,p] <= 0.6(y'_{p-1})² <= 0.6·0.0004q_p, and d_3[k,m+1;p+1,p] <= y'_p <= 0.001q_p. So v_p := d_1[k,m;p,p] satisfies v_{p+1} <= 4v_p + 0.0015q_p, and
v_p <= 4^{p-m-1}[x_m + 0.0015 Σ_{l>=1} 4^{-l}q_{m+l}].
Since q_m <= 1/4, q_{m+l} = q_m·q_m^{2^l-1} <= 4^{-(2^l-1)}q_m, and Σ_{l>=1} 4^{-l-2^l+1} <= 0.064. So the second term in the bracket is <= 0.0001q_m, and (a) gives the claim.
d = 3: v_{p+1} <= 2v_p + y'_p, which is smaller. ∎

**C.4 Proposition (the odd part in long boxes).** For all k, m >= 1 the box B = [k,m;k+m+1,k+m+1] (for d = 3: [k,m;k+m+1]) satisfies
o(B) <= 0.01 q^{2^{k+m-1}}.
The plane section of B has the area A = 2^{k+m}n_0n_1. So for q = 50 ε(n) the bound is 0.01e^{-σ_{01}A}.

*Proof.* Induction on k+m. d = 4; for d = 3 there is one transverse step instead of two, and the errors are smaller.
*Start.* By C.1 (b), 1.2 (b) and C.3 (c), o[1,1;3,3] <= 0.54d_1[1,1;3,3] <= 0.54·0.0041·4q_1 <= 0.01q².
*Step.* Let k+m >= 3. The claim is symmetric in the directions 0 and 1, so let m >= k. Then m >= 2 and m' := m-1 >= max(1,k-1). Put p = k+m, and assume the claim for B' = [k,m';p,p].
Doubling of direction 1: by C.1 (c), o[k,m;p,p] <= o(B')²e^{d_1(B')}. By C.3 (c) (here p-m'-1 = k) d_1(B') <= 0.0041·4^kq_{m'} <= 0.0041·4^k2^{-2^k} <= 0.0041 if m' >= k, and d_1(B') <= 0.0201·4^kq_{k-1} <= 0.0201·4^k2^{-2^{k-1}} <= 0.0201·4 if m' = k-1 (then k >= 2). So d_1(B') <= 0.1 and
o[k,m;p,p] <= e^{0.1}(0.01q^{2^{k+m-2}})² <= 1.2·10^{-4}q^{2^{k+m-1}}, g[k,m;p,p] <= 2.7·10^{-4}q^{2^{k+m-1}}
by C.1 (a).
Doubling of the directions 2 and 3: let y_p be the numbers of C.3 (b). By C.1 (d) for direction 2 and then for direction 3,
g[k,m;p+1,p] <= 3g[k,m;p,p] + d_2[k,m;p-1,p] <= 3g[k,m;p,p] + y_{p-1},
g[k,m;p+1,p+1] <= 3g[k,m;p+1,p] + d_3[k,m;p+1,p-1] <= 9g[k,m;p,p] + 3y_{p-1} + 2.006y_{p-1};
the last bound is Lemma C.2 for 𝓓 = {2,3} with s = 1. Since p-1 = k+m-1 >= m, y_{p-1} <= 0.001q_{p-1} = 0.001q^{2^{k+m-1}}. So
o(B) <= g(B) <= (9·2.7·10^{-4} + 0.0051)q^{2^{k+m-1}} <= 0.01q^{2^{k+m-1}}. ∎

*Why this shape of box.* The bound that we want falls like e^{-cA}. The error in one doubling of the transverse sides is about e^{-c'·(transverse side)}. So the transverse sides have to grow like the area A. With four equal sides the error would be about e^{-c'√A}, and the area law would be lost in the first step.
