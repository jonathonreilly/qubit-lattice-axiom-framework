

## Appendix B. States with a static charge, at every β_T

Theorem 2 needs β_T <= 3·10^{-5}r^{-2}. This appendix shows that on the face β_L = ∞ one half of the gap problem has no such restriction: the states that are not invariant under the transverse gauge rotations are separated from the vacuum at every β_M and every β_T, uniformly in the volume. The other half, the invariant states, stays open for larger β_T. The appendix is not used for Theorems 1 to 3.

**B.1 Statements.** On su(2) let J_k = -iσ_k/2 and |Σa_kJ_k| = |a|. So [J_1,J_2] = J_3 and cyclically, e^{2πJ_k} = -1, and e^{πJ_1}J_3e^{-πJ_1} = -J_3.

**Theorem B (two dimensions).** Let 𝒮 be a compact metric space with a continuous action of SU(2), ν ≠ 0 a finite Borel measure on 𝒮 invariant under this action, b >= 1, and w: 𝒮×𝒮 → (0,∞) continuous with
(W1) w(σ,σ') = w(σ',σ) = w(gσ,gσ') for g ∈ SU(2);
(W2) w is a positive semidefinite kernel;
(W3) for all σ, σ' the function L(A) = log w(σ,e^Aσ') - log w(σ,σ') of A ∈ su(2) is of class C⁴, and |D^kL(A)[B_1,...,B_k]| <= b|B_1|⋯|B_k| for k = 1, 2, 3, 4 and all A.
Let t = 𝒱^{1/2}𝒦𝒱^{1/2} on L²(𝒮^{n_1},ν^{⊗n_1}), where 𝒱 is the multiplication by Π_xw(σ_x,σ_{x+1}), x ∈ Z_{n_1}, and 𝒦 has the kernel Π_xw(σ_x,σ'_x). This is the transfer operator of the model with weight Π_{<xy>}w(σ_x,σ_y)Π_xν(dσ_x) on Z_{n_0}×Z_{n_1}. Let λ_0 be its largest eigenvalue.
There is a power of two s = s(b) <= exp(exp(Cb)) such that for every n_1 ∈ 2sN and every ψ that is orthogonal to all functions invariant under the simultaneous rotations (σ_x) → (gσ_x), g ∈ SU(2),
‖tψ‖ <= 4^{-1/s}λ_0‖ψ‖.

**Theorem 4 (the face β_L = ∞ with an arbitrary transverse weight).** Let d = 3 or 4, β_M > 0, 𝖽 = d-2, Y a transverse torus with all M_i >= 2, and ν ≠ 0 a finite measure on the configurations (U_ℓ) of the links of Y, invariant under the rotations U_ℓ → g_yU_ℓg_{y'}^{-1}, ℓ = (y,i), y' = y+e_i, (g_y) ∈ G^Y. Consider the model with the weight Π_{x,μ}Π_ℓw_{β_M}(U_ℓ(x+e_μ)U_ℓ(x)^{-1})Π_xν(dU(x)), x ∈ Z_{n_0}×Z_{n_1}.
There is a power of two s = s(β_M) <= exp(exp(C(1+β_M))), independent of ν and of Y, such that:
(a) for n_1 ∈ 2sN the transfer operator t in direction 0 satisfies ‖tψ‖ <= 4^{-1/s}λ_0‖ψ‖ for every ψ orthogonal to all functions that are invariant under the rotations R(h), h ∈ G^Y; the same holds in direction 1 for n_0 ∈ 2sN;
(b) for n_0, n_1 ∈ 2sN, 0 <= T <= n_0/2 and 1 <= R < M_i let P(x) be the ordered product of the R link variables on the straight line from (x,y) to (x,y+Re_i). Then |<½tr P(x)P(x+Te_0)^{-1}>| <= C·4^{-T/s}.

*What it covers.* For ν = Π_yw_{β_T}(U_{23}(y))Π_ℓdU_ℓ this is the face model of Theorem 2 with any β_T ∈ [0,∞). For ν = law of U_ℓ = φ_yφ_{y'}^{-1} with independent Haar distributed φ_y it is the case "β_T = ∞" with trivial holonomies. In that case the weight is Πw_{β_M}(φ(x+e_μ,y)φ(x+e_μ,y+e_i)^{-1}φ(x,y+e_i)φ(x,y)^{-1}) with respect to Πdφ(x,y).
Up to the inverse this is symmetric under the exchange of the planes (0,1) and (2,3), so (a) holds in all four directions, with the rotations at the sites x for the directions 2, 3. There, at large β_M, all six planes are weakly coupled or frozen.
*Meaning.* In the gauge U_0 = U_1 = 1 the remaining gauge rotations are the h ∈ G^Y, constant in x. The gauge invariant states are invariant under all of them. The other states contain static charges at some of the sites y. (b) is a Wilson loop in a mixed plane: two static charges at the distance R cost an energy that is bounded below uniformly in R, in β_T and in the volume.
*What it does not say.* Nothing about invariant states. So for β_T > 3·10^{-5}r^{-2} the existence of a gap on the face is reduced to the gauge invariant states and stays open.

**B.2 Two consequences of positivity.** Let T = Z_{n_0}×Z_{n_1}, n_μ >= 2, with edges e = (x,x+e_μ), and let E denote the expectation, P the probability in the model of Theorem B on T. For u = (u_e) ∈ SU(2)^{edges} let Z(u) = ∫Π_{e=(x,y)}w(σ_x,u_eσ_y)Π_xν(dσ_x). For A = (A_e), A_e ∈ su(2), put
L_e(A) = log w(σ_x,e^Aσ_y) - log w(σ_x,σ_y), H(A) = Σ_eL_e(A_e), X_e(A) = DL_e(0)[A], X(A) = Σ_eX_e(A_e), ‖A‖² = Σ_e|A_e|².

**Lemma B.1.** Z(u) <= Z(1) for all u. Hence E e^{H(A)} <= 1, E e^{X(A)} <= e^{b‖A‖²/2} and E e^{2H(A)} <= e^{3b‖A‖²} for all A.

*Proof.* Let R(c) be the unitary operator (R(c)ψ)(σ) = ψ(c^{-1}σ) on L²(𝒮^{n_1},ν^{⊗n_1}), c ∈ SU(2)^{n_1} acting site by site. 𝒦 >= 0 is trace class (Mercer) and commutes with every R(c). Let c_j be the twists on the edges from {x_0 = j} to {x_0 = j+1} and 𝒱_j the multiplication by the product of the weights on the edges in {x_0 = j}, with their twists.
Then Z(u) = Tr Π_j𝒱_j𝒦R(c_j) = Tr Π_jP_jR(c_j), P_j = 𝒦^{1/2}𝒱_j𝒦^{1/2} >= 0. By Hölder's inequality for traces Z(u) <= Π_j(Tr P_j^{n_0})^{1/n_0}. Here Tr P_j^{n_0} is Z(u') for a u' that is 1 on all edges in direction 0 and on the edges in direction 1 does not depend on x_0.
The same argument in direction 1 for u' gives Z(u') <= Z(1), since now the multiplication operators contain no twist. This proves the first claim, and E e^{H(A)} = Z((e^{A_e}))/Z(1). By (W3), |H(A)-X(A)| <= b‖A‖²/2. So X(A) <= H(A)+b‖A‖²/2 and 2H(A) <= X(2A)+b‖A‖². ∎

*Cells.* Let s >= 2, n_μ = sN_μ with N_μ even, Λ = Z_{N_0}×Z_{N_1}, N = |Λ|. Let Q = {0,...,s}², ∂Q its boundary, int Q its interior. For k ∈ Λ let r_k: Q → T be the map r_k(z)_μ = sk_μ+z_μ for k_μ even and r_k(z)_μ = s(k_μ+1)-z_μ for k_μ odd; C_k = r_k(Q). If a point of T is r_k(z) and r_{k'}(z'), then z = z'. So every function c on Q defines a function c* on T by c*(r_k(z)) = c(z).
Let Γ = ∪_kr_k(∂Q), the union of the lines {x_0 ∈ sZ} and {x_1 ∈ sZ}. Every edge in Γ lies in exactly two cells.

**Lemma B.2 (chessboard estimate).** Let F_k >= 0, k ∈ Λ, be bounded measurable functions on 𝒮^Q. Then E Π_kF_k(σ∘r_k) <= Π_k[E Π_{k'}F_k(σ∘r_{k'})]^{1/N}.

*Proof.* (This is the estimate of Fröhlich, Israel, Lieb and Simon 1978.) Write F_k = F_{j,l} for k = (j,l). For fixed j let B_j be the operator on L²(𝒮^{n_1},ν^{⊗n_1}) with the following kernel B_j(ω,ω'): in the strip {0,...,s}×Z_{n_1} take the product of all weights w on the edges with an end in {0 < x_0 < s}, of the square roots of the weights on the edges in {x_0 = 0} and in {x_0 = s}, and of the functions F_{j,l}(σ∘r_{(0,l)}), l ∈ Z_{N_1};
put σ = ω on {x_0 = 0}, σ = ω' on {x_0 = s} and integrate over the other spins. For odd j the strip js <= x_0 <= (j+1)s carries F_{j,l}(σ∘r_{(j,l)}), which is the reflected function; by (W1) its kernel is B_j(ω',ω). So Z(1)·E Π_kF_k(σ∘r_k) = Tr B_0B_1*B_2B_3*⋯B_{N_0-1}*. The kernels are bounded, so the B_j are Hilbert-Schmidt operators. As N_0 is even, Hölder's inequality gives
the bound Π_j(Tr(B_jB_j*)^{N_0/2})^{1/N_0}, and Tr(B_jB_j*)^{N_0/2} = Z(1)·E Π_{(j',l)}F_{j,l}(σ∘r_{(j',l)}). Apply the same argument in direction 1 to each of these expectations. ∎

**B.3 One cell with prescribed boundary values.** Let E_Q be the set of edges of Q with an end in int Q. For ω ∈ 𝒮^{∂Q} let Z_Q(ω) = ∫Π_{e∈E_Q}w(σ_x,σ_y)Π_{x∈int Q}ν(dσ_x), σ = ω on ∂Q. Let 𝓕 be the set of real functions f ∈ C³([0,1]²) with ∂_μf = 0 where z_μ ∉ (1/10,9/10), μ = 1, 2, and ‖f‖ the C³ norm. For J ∈ su(2), |J| = 1, let (e^{fJ}ω)_x = e^{f(x/s)J}ω_x.

**Proposition B.3.** For all s >= 2, f ∈ 𝓕, J, ω ∈ 𝒮^{∂Q} and t ∈ R: (d²/dt²)Z_Q(e^{tfJ}ω) >= -C‖f‖²(1+b)²(log s)^{-1}Z_Q(e^{tfJ}ω).

*Proof.* (i) *Reduction.* Z_Q(gω) = Z_Q(ω) for constant g, so we may take J = J_3. Use the notation of A.3 for the graph (Q,E_Q), the pinned set ∂Q with the values e^{tfJ_3}ω, and L_e(A_e) in place of b_es_x·(e^{A_e}-1)s_y. (A.1) and Lemmas A.3 and A.4 hold with b in place of β, with the same proofs: these use only the invariance of ν and w, the bounds (W3) at A = 0, that the L_e are real, and the commutation relations.
Substitute σ_x → e^{τf(x/s)J_3}σ_x for x ∈ int Q. This gives Z_Q(e^{(t+τ)fJ_3}ω) = Z_Q(e^{tfJ_3}ω)𝖶(τhJ_3) with h_e = f(y/s)-f(x/s), e = (x,y) ∈ E_Q. So the second derivative is -R(h,h)Z_Q, and the claim is R(h,h) <= C‖f‖²(1+b)²/log s, for every choice of the boundary values. Let ‖f‖ = 1. Since R(h,h) <= b‖h‖² <= Cb, we may assume that s is larger than an absolute constant.
Let λ = log s. We construct a finite family (f_i) of functions vanishing on ∂Q with Q := Σ_iS(f_i,f̄_i) = -iλh on E_Q, and apply Lemma A.4.
(ii) *Squares.* Let D = (0,s)². Whitney's decomposition (Stein, Singular Integrals, VI.1) gives closed squares q with disjoint interiors and union D, whose sides j_q are powers of 2, with dist(q,∂D) between 2^{1/2}j_q and Cj_q, and smooth θ_q >= 0 with Σ_qθ_q = 1 on D, supp θ_q ⊂ (9/8)q and |∂^aθ_q| <= C_aj_q^{-|a|}; (9/8)q is the concentric square with side (9/8)j_q.
The squares (3/2)q have a distance >= j_q from ∂D and bounded overlap; if two of them intersect, their sides differ at most by an absolute factor; at most Cs/j of the q have side j. Let χ_q be smooth, χ_q = 1 on (9/8)q, supp χ_q ⊂ (5/4)q, |∂^aχ_q| <= C_aj_q^{-|a|}. Only the squares with j_q >= 8 are used. For them put
φ_{q,m,±} = ½(χ_q ± θ_q·(∂_mf)(·/s)), m = 1, 2, so that φ_{q,m,+}² - φ_{q,m,-}² = θ_q·(∂_mf)(·/s) and |∂^aφ_{q,m,±}| <= Cj_q^{-|a|}, |a| <= 2.
(iii) *The family.* Let λ_q = j_qΣ_{1<=|p|<=j_q, p_1>0}|p|^{-3}sin(2πp_1/(16j_q)); by (iii) in the proof of Proposition A.5, λ_q >= ½log j_q >= c(1+log j_q). Put 𝖺_q = λj_q/(λ_qs), κ_p = 2πp/(16j_q), and for 1 <= |p| <= j_q, ±p_m > 0,
f_{q,m,±,p}(x) = 𝖺_q^{1/2}|p|^{-3/2}φ_{q,m,±}(x)e^{iκ_p·x}.
On e = (x,x+e_i) one has S(f,f̄)_e = -i𝖺_q|p|^{-3}φ(x)φ(x+e_i)sin(2πp_i/(16j_q)). For i ≠ m the sum over p is 0 by the symmetry p_i → -p_i. For i = m the sum over p and ± is -i(λ/s)[φ_{q,m,+}(x)φ_{q,m,+}(y)-φ_{q,m,-}(x)φ_{q,m,-}(y)], and by Taylor expansion at the midpoint z_e of e this is -i(λ/s)[θ_q(z_e)(∂_mf)(z_e/s)+O(j_q^{-2})]; it vanishes if e does not meet (5/4)q.
On the other hand h_e = s^{-1}(∂_mf)(z_e/s)+O(s^{-3}) for e in direction m. Let d_e = dist(z_e,∂D). If d_e is larger than an absolute constant, all squares near z_e have sides between cd_e and Cd_e and are used. So the sum over q, m, ±, p is -iλ(h-k) with |k_e| <= Cs^{-1}min(1,d_e^{-2}). If e has an end on ∂Q, then h_e = 0 because ∂_μf = 0 near the sides, and all f_{q,m,±,p} vanish at this end; so k_e = 0.
For every e = (x,y) with k_e ≠ 0, both ends are in int Q, and we add the function f_e = (λ|k_e|)^{1/2}(δ_x+i sgn(k_e)δ_y) to the family. S(f_e,f̄_e) is -iλk_e on e and 0 on all other edges. For the whole family Q = -iλh.
(iv) *Two sums.* At most Cs edges have d_e ∈ [d,d+1), so Σ_ek_e² <= C/s and Σ_e|k_e|d_e <= C(1+log s).
*‖T‖² <= Cλ.* Let T_q be the part of T from the functions f_{q,·}, T_c the part from the f_e. As in (vi) in the proof of Proposition A.5, with N there replaced by j_q (the torus of side 16j_q contains a copy of (3/2)q), ‖T_q‖² <= C𝖺_q²(1+log j_q) <= Cλ²(j_q/s)²/(1+log j_q). T_q lives on edges that meet (5/4)q, so ‖Σ_qT_q‖² <= CΣ_q‖T_q‖² <= CΣ_j(s/j)λ²(j/s)²/(1+log j) <= Cλ²/log s = Cλ,
the sum running over the powers of two 8 <= j <= s. In the same way ‖T_c‖² <= CΣ_e(λ|k_e|)² <= Cλ²/s <= C.
*Σ_{i,j}R(S_{ij},S̄_{ij}) <= Cbλ.* By Step 2 in the proof of Lemma A.4 each term is at most b min(‖f_i‖_∞²‖df_j‖²,‖f_j‖_∞²‖df_i‖²), and it is 0 if no edge joins the supports. For f_i = f_{q,m,±,p}: ‖f_i‖_∞² <= C𝖺_q|p|^{-3}, ‖df_i‖² <= C𝖺_q|p|^{-1}. For f_e: ‖f_e‖_∞² = λ|k_e|, ‖df_e‖² <= Cλ|k_e|. Pairs from squares q, q' (equal or neighbours):
as in (v) in the proof of Proposition A.5 the sum over p, p' is at most C𝖺_q²(1+log j_q), and the sum over q was estimated above by Cλ. Pairs f_{q,m,±,p}, f_e: at most CΣ_eλ|k_e|·max_q𝖺_q, the maximum over the squares near e, where 𝖺_q <= Cλd_e/s; so at most Cλ²s^{-1}Σ_e|k_e|d_e <= C. Pairs f_e, f_{e'} (at distance <= 1): at most Cλ²Σ_ek_e² <= C.
Lemma A.4 now gives λ²R(h,h) = R(Q,Q̄) <= C(1+b)²λ. ∎

*Consequence.* Let Z(t) = Z_Q(e^{tfJ}ω), v = Z'(0)/Z(0), δ = C‖f‖²(1+b)²/log s. As long as y(t) = cos(δ^{1/2}t)+vδ^{-1/2}sin(δ^{1/2}t) is positive on [0,t], Z(t) >= Z(0)y(t), because (Z'y-Zy')' = Z''y-Zy'' >= 0. In particular
(B.1) Z(K) >= ½vKZ(0) if v > 0, δK² <= 1/4; Z(1) >= (1-a-½δ)Z(0) if v >= -a, 0 <= a, a+½δ < 1.

**B.4 Most cells do not feel rotations.** *Profiles.* Fix a smooth non-decreasing η: [0,1] → [0,1] with η = 0 on [0,1/5], η = ½ on [2/5,3/5], η = 1 on [4/5,1] and η(1-t) = 1-η(t), and a smooth ψ̂: [0,1] → [0,1] with ψ̂ = 0 on [0,2/5] and on [9/10,1], ψ̂ = 1 on [3/5,4/5]. Put f̂ = 4π min(η,1-η), which is smooth.
- For β ∈ R^{{0,1}²} let θ_β(z) = Σ_Xβ_Xη_{X_1}(z_1)η_{X_2}(z_2), η_1 = η, η_0 = 1-η. On the edge of the unit square from X to X' = X+e_μ, θ_β = β_X+(β_{X'}-β_X)η(z_μ).
- For an edge ι of the unit square let τ be the coordinate along ι and n >= 0 the distance from ι. Put f_ι = f̂(τ)(1-η(n)), ψ_ι = ψ̂(τ)(1-η(n)). Let ϖ_ι be the function on the boundary of the unit square that is η(τ) on ι and 0 on the other edges; at the corner τ = 1 it jumps from 1 to 0, but e^{4πwϖ_ιJ_3} is continuous for w ∈ Z, since e^{4πJ_3} = 1.
All θ_β, f_ι, ψ_ι belong to 𝓕. On the boundary of the unit square, for w ∈ Z,
(B.2) e^{πψ_ιJ_1}e^{wf_ιJ_3}e^{-πψ_ιJ_1} = e^{4πwϖ_ιJ_3}.
Indeed on the other three edges both sides are 1. On ι: for τ <= 2/5, ψ̂ = 0 and f̂ = 4πη. For 2/5 <= τ <= 3/5, e^{wf̂J_3} = e^{2πwJ_3} = (-1)^w is central. For 3/5 <= τ <= 4/5, ψ̂ = 1 and the left side is e^{-wf̂J_3} = e^{-4πw(1-η)J_3} = e^{4πwηJ_3}. For τ >= 4/5, f̂ = 0 and η = 1.
Let 𝒫 be the set of the functions c = exp((θ_β+4πwϖ_ι)J_3), |β_X| <= 12π, w ∈ {-2,...,2}, ι an edge, on ∂Q (at x ∈ ∂Q take the value at x/s). 𝒫 is mapped to itself by the reflections of Q, because exp(4πwη(1-τ)J_3) = exp(-4πwη(τ)J_3).

*Good cells.* For ω ∈ 𝒮^{∂Q} let 𝒵(ω) = Z_Q(ω)Π_{e⊂∂Q}w(ω_x,ω_y)^{1/2}. The law of σ|_Γ has the density ρ(ω) = Z(1)^{-1}Π_k𝒵(ω∘r_k) with respect to ν^{⊗Γ}. Call ω ∈ 𝒮^{∂Q} good if |log 𝒵(cω)-log 𝒵(ω)| <= ε for all c ∈ 𝒫, otherwise bad. The cell C_k is good if σ∘r_k|_{∂Q} is good.

**Proposition B.4.** For all ε, ζ ∈ (0,1) there is a constant C_{ε,ζ} such that for s >= exp(exp(C_{ε,ζ}b)), all even N_0, N_1 and all 𝒦' ⊂ Λ: P(C_k is bad for all k ∈ 𝒦') <= ζ^{|𝒦'|}.

*Proof.* (1) *Elementary events.* For F ∈ 𝓕, |J| = 1 and ω ∈ 𝒮^{∂Q} let v(F,J;ω) = d/dt log Z_Q(e^{tFJ}ω) at t = 0. Let ℬ = {-24π,-12π,0,12π,24π}. For an edge ι, w ∈ {-2,...,2} and β ∈ ℬ^{{0,1}²} consider the four steps c^0 = 1, c^1 = e^{-πψ_ιJ_1}c^0, c^2 = e^{wf_ιJ_3}c^1, c^3 = e^{πψ_ιJ_1}c^2, c^4 = e^{θ_βJ_3}c^3. By (B.2), c^3 = e^{4πwϖ_ιJ_3} on ∂Q.
Write c^i = e^{F_iJ^{(i)}}c^{i-1}. Let a, ε_1 > 0. The elementary events for ω are
(E1) |Σ_{e⊂ι'}(dη)_eX_e(J_3)| >= ε_1 for one of the four sides ι' of Q, where (dη)_e = η(y_μ/s)-η(x_μ/s) for e = (x,y) in direction μ;
(E2) v(F_i,J^{(i)};c^{i-1}ω) <= -a or v(-F_i,J^{(i)};c^iω) <= -a for one of the choices of ι, w, β and i ∈ {1,...,4}.
Their number is an absolute constant.
(2) *If no elementary event occurs, then ω is good,* provided a = ε_1 = cε and (1+b)²/log s and b/s are at most cε. Let δ be the largest of the numbers δ in (B.1) for the profiles used here; δ <= C(1+b)²/log s. By (B.1), used from c^{i-1}ω to c^iω and back, |log Z_Q(c^iω)-log Z_Q(c^{i-1}ω)| <= 2a+δ. So |log Z_Q(c^4ω)-log Z_Q(ω)| <= ε' := 8a+4δ.
Fix ι, w and put Ẑ(β) = Z_Q(e^{θ_βJ_3}e^{4πwϖ_ιJ_3}ω)/Z_Q(ω), β ∈ R⁴. It lies in [e^{-ε'},e^{ε'}] at the points of ℬ⁴, and by Proposition B.3 its second derivative in every direction u satisfies ∂_u²Ẑ >= -δ'|u|²Ẑ with δ' <= C(1+b)²/log s. Let M be its maximum on the cube 𝒬 = [-24π,24π]⁴. There Ẑ+½δ'M|β|² is convex. So M <= e^{ε'}+Cδ'M (compare with the vertices of the cube of side 12π
that contains the maximum), M <= e^{ε'}(1+Cδ'). For |β_X| <= 12π choose β' ∈ ℬ⁴ with |β'_X| <= 12π and |β_X-β'_X| <= 6π; then β'' = 2β'-β ∈ 𝒬, and by convexity Ẑ(β) >= 2Ẑ(β')-Ẑ(β'')-Cδ'M >= 2e^{-ε'}-M-Cδ'M. So |log Ẑ(β)| <= C(ε'+δ').
For the edges in ∂Q and c = exp(ϑJ_3), ϑ = θ_β+4πwϖ_ι: on the side ι' the increment (dϑ)_e is a constant of modulus <= 32π times (dη)_e, up to a multiple of 4π at the corner, which does not matter. By (W3) |½Σ_{e⊂∂Q}L_e((dϑ)_eJ_3)| <= Cε_1+Cb/s. The two estimates together give |log 𝒵(cω)-log 𝒵(ω)| <= C(a+ε_1+δ+δ'+b/s) <= ε.
(3) *Reduction to the case that all cells are alike.* By Lemma B.2 with F_k the indicator of "bad" for k ∈ 𝒦' and 1 otherwise, the probability in the proposition is at most P(all cells are bad)^{|𝒦'|/N}. If all cells are bad, one elementary event occurs in each cell. Sum over all assignments of elementary events to the cells and use Lemma B.2 again: P(all cells are bad)^{1/N} <= Σ_iP_i^{1/N}, where P_i is the probability that the elementary event number i occurs for σ∘r_k|_{∂Q} for all k ∈ Λ.
(4) *(E1).* A reflection changes the sign of X_e(J), because L_{(y,x)}(A) = L_{(x,y)}(-A). So the event with the sum >= ε_1 (or <= -ε_1) in all cells implies X(A) >= ε_1N for a field A_e = g_eJ_3 on the edges of Γ with |g_e| <= C/s, ‖A‖² <= CN/s. By Lemma B.1 its probability is at most exp(-κε_1N+Cbκ²N/s) for all κ > 0. With κ = cε_1s/b this gives P_i^{1/N} <= 2exp(-cε_1²s/b).
(5) *(E2) with c = 1.* Let F ∈ 𝓕 be one of the profiles (‖F‖ <= C) and 𝒟 the event v(F,J;σ∘r_k|_{∂Q}) <= -a for all k. Let K >= 2/a, δK² <= 1/4 and bK² <= s. By (B.1) for the profile -F, Z_Q(e^{-KFJ}(σ∘r_k)) >= ½aKZ_Q(σ∘r_k) on 𝒟. Moreover (e^{-KF*J}σ)∘r_k = e^{-KFJ}(σ∘r_k), where F*(r_k(z)) = F(z/s). By (W3) the weights on the edges in Γ change by the factor exp(-K𝖡'+O(bK²N/s)), 𝖡' = Σ_{e⊂Γ}(dF*)_eX_e(J). So on 𝒟
ρ(e^{-KF*J}σ)/ρ(σ) >= (½aK)^Ne^{-K𝖡'-CN}. The expectation of the left side is 1, as ν is invariant. Hence P(𝒟 and K𝖡' <= N) <= (C/(aK))^N. By Lemma B.1, P(K𝖡' > N) <= exp(-κN/K+Cbκ²N/s) = exp(-csN/(bK²)) for κ = cs/(bK). So P(𝒟)^{1/N} <= C/(aK)+exp(-cs/(bK²)).
(6) *(E2) with c = c^i.* The c^i are restrictions of functions on [0,1]², products of at most four factors e^{FJ} with F from a finite list in 𝓕. So c* is defined on T, and |c*_x(c*_y)^{-1}-1| <= C/s for edges (x,y). The event "v(F,J;c·(σ∘r_k)) <= -a for all k" is {c*σ ∈ 𝒟}. Its probability is E[1_𝒟(σ)𝓡(σ)], 𝓡(σ) = ρ(c*^{-1}σ)/ρ(σ). By the substitution σ_x → c*_xσ_x in the interiors of the cells, 𝓡 = E[e^{H(A)} | σ|_Γ] with
e^{A_e} = c*_x(c*_y)^{-1}, |A_e| <= C/s, ‖A‖² <= CN. By Lemma B.1, E𝓡² <= E e^{2H(A)} <= e^{CbN}. So by Schwarz' inequality P_i^{1/N} <= e^{Cb}(P(𝒟)^{1/N})^{1/2}.
(7) *Choice of the constants.* Put a = ε_1 = cε as in (2). By (4) - (6), Σ_iP_i^{1/N} <= Ce^{-cε²s/b}+Ce^{Cb}(1/(εK)+e^{-cs/(bK²)})^{1/2}. First choose K = C'e^{C'b}/(εζ²), then s so large that δK² <= 1/4 and the exponentials are small. The first condition reads log s >= C(1+b)²K², and this is the strongest one. ∎

**B.5 Orientation variables; proof of Theorem B.** Let V = sZ_{N_0}×sZ_{N_1} ⊂ T be the set of coarse vertices, 𝕋 = R/4πZ, ℓ: 𝕋 → [-2π,2π) the choice of a representative, and dα the uniform probability measure on α = (α_X) ∈ 𝕋^V. Define Φ_α: Γ → SU(2) by
Φ_α(X+te_μ) = exp([α_X+η(t/s)ℓ(α_{X+se_μ}-α_X)]J_3), X ∈ V, μ = 0, 1, 0 <= t <= s.
At the vertices Φ_α(X) = e^{α_XJ_3}, so this is well defined. On the side between two neighbouring vertices X, X' it depends only on α_X, α_{X'}, and if both are shifted by the same κ ∈ 𝕋, it is multiplied by e^{κJ_3}.

(B.3) For all α, α' and k the function (Φ_{α'}Φ_α^{-1})∘r_k|_{∂Q} belongs to 𝒫.

Indeed, since 𝒫 is invariant under reflections, we may use the coordinates x = sk+z on C_k. Let X_1 = sk, X_2 = X_1+se_0, X_4 = X_1+se_1, X_3 = X_2+se_1. Choose lifts of α': β'_1 ∈ [0,4π), β'_2 = β'_1+ℓ(α'_{X_2}-α'_{X_1}), β'_4 = β'_1+ℓ(α'_{X_4}-α'_{X_1}), β'_3 = β'_2+ℓ(α'_{X_3}-α'_{X_2}). On the three sides used here Φ_{α'} = e^{θ_{β'}J_3}. On the side ι from X_4 to X_3,
ℓ(α'_{X_3}-α'_{X_4}) = β'_3-β'_4-4πw' with w' ∈ Z, and |4πw'| < 6π+2π, so |w'| <= 1. So Φ_{α'} = exp((θ_{β'}-4πw'ϖ_ι)J_3) on ∂C_k. The same for α with β, w. All these rotations have the same axis, so the quotient is exp((θ_{β'-β}-4π(w'-w)ϖ_ι)J_3), and |β'_X-β_X| <= 12π, |w'-w| <= 2.

*Expansion.* For fixed α the map ω → Φ_αω preserves ν^{⊗Γ}. So for bounded F on 𝒮^Γ, E F(σ|_Γ) = ∫dα∫ν^{⊗Γ}(dω)ρ(Φ_αω)F(Φ_αω). Let u_k(α,ω) = 𝒵((Φ_αω)∘r_k), which depends on α only through the four corners of C_k, and m_k(ω) = inf_αu_k(α,ω) > 0 (𝒵 is continuous and positive on a compact space; the infimum can be taken over a countable dense set, since ℓ is continuous from the right).
Expand Π_ku_k = Π_k(m_k+(u_k-m_k)) = Σ_{S⊂Λ}Π_{k∉S}m_kΠ_{k∈S}(u_k-m_k). All terms are >= 0. For S ⊂ Λ let ~ be the smallest equivalence relation on V for which the four corners of C_k are equivalent, for each k ∈ S.
Let 𝓛_j = {x_0 = sj}, O a bounded function on 𝒮^{𝓛_0} with charge M ∈ Z∖{0}, that is O(e^{κJ_3}ω) = e^{iMκ/2}O(ω), and O' any bounded function on 𝒮^{𝓛_j}, 0 < j < N_0. If in the term S no vertex on 𝓛_0 is equivalent to a vertex on 𝓛_j, then this term contributes 0 to E OO': shift α_X by κ for all X equivalent to a vertex on 𝓛_0. For k ∈ S all or none of the corners of C_k are shifted, so u_k-m_k does not change (𝒵 is invariant under constant rotations);
the m_k do not depend on α; O(Φ_αω) gets the factor e^{iMκ/2}; O'(Φ_αω) does not change. Average over κ.
Let 𝐏 be the joint law of (α,ω,S) with (α,ω) distributed with the density ρ(Φ_αω) and, given (α,ω), the events k ∈ S independent with the probabilities 1-m_k/u_k. The last paragraph says |E OO'| <= ‖O‖_∞‖O'‖_∞𝐏(some vertex on 𝓛_0 is equivalent to some vertex on 𝓛_j).
Take ε = ζ = 1/64 and s = s(b) the least power of two allowed in Proposition B.4. Under 𝐏 the configuration ω' = Φ_αω has the law of σ|_Γ. If C_k is good for ω', then u_k(α',ω) = 𝒵([(Φ_{α'}Φ_α^{-1})∘r_k](ω'∘r_k)) >= e^{-ε}u_k(α,ω) for all α' by (B.3), so 1-m_k/u_k <= ε. Hence for distinct k_1,...,k_l,
𝐏(k_1,...,k_l ∈ S) <= E Π_i(ε+1{C_{k_i} is bad}) <= Σ_{𝒦'}ε^{l-|𝒦'|}ζ^{|𝒦'|} = (ε+ζ)^l = 32^{-l}.
If a vertex on 𝓛_0 is equivalent to one on 𝓛_j, there are distinct k_1,...,k_l ∈ S such that C_{k_1} meets 𝓛_0, C_{k_l} meets 𝓛_j and successive cells have a common corner; then l >= j' := min(j,N_0-j). A cell has 8 neighbours. So
(B.4) |E OO'| <= ‖O‖_∞‖O'‖_∞Σ_{l>=j'}2N_1·8^{l-1}·32^{-l} <= N_14^{-j'}‖O‖_∞‖O'‖_∞.

*End of the proof of Theorem B.* t is trace class, t >= 0, and has a continuous strictly positive kernel. So λ_0 is simple with a continuous eigenfunction Ω > 0, ‖Ω‖ = 1, which is invariant under the simultaneous rotations. Let O be bounded with charge M ≠ 0. Take O' = Ō (complex conjugate) in (B.4), keep j and let N_0 → ∞: <OΩ,(t/λ_0)^{sj}OΩ> <= N_14^{-j}‖O‖_∞² for all j >= 1.
So the spectral measure of OΩ for t/λ_0 lives on [0,4^{-1/s}]. The functions OΩ are dense in the space of functions with charge M: if ψ has charge M, so has O_n = Ω^{-1}ψ1{|ψ| <= nΩ}, and O_nΩ → ψ. So ‖tψ‖ <= 4^{-1/s}λ_0‖ψ‖ for ψ of charge M ≠ 0. t commutes with the unitary representation of SU(2) by simultaneous rotations. On the isotypic component of spin j', C^{2j'+1}⊗𝓜, it has the form 1⊗t'.
For j' > 0 a vector v⊗ξ with v of highest weight has charge ±2j' ≠ 0, so ‖t'‖ <= 4^{-1/s}λ_0. The orthogonal complement of the invariant functions is the sum of the components with j' > 0. ∎

**B.6 Proof of Theorem 4.** Fix y ∈ Y. Let 𝒮 = G^{links of Y} with the measure ν, and let g ∈ SU(2) act by U_ℓ → gU_ℓ for the links ℓ = (y,i), U_ℓ → U_ℓg^{-1} for the links ℓ = (y-e_i,i), and trivially on the others; no link has both ends at y, because M_i >= 2. Let w(U,U') = Π_ℓw_{β_M}(U'_ℓU_ℓ^{-1}). (W1) is clear, since w_{β_M} is a class function with w_{β_M}(U) = w_{β_M}(U^{-1}), and (W2) holds because w_{β_M} is a positive definite function (2.1).
(W3): w_{β_M}(e^AU'_ℓU_ℓ^{-1}) for ℓ = (y,i) and w_{β_M}(U'_ℓe^{-A}U_ℓ^{-1}) for ℓ = (y-e_i,i) give L(A) = β_MΣ_{ℓ∋y}½tr((e^A-1)𝒱_ℓ) with 𝒱_ℓ = U'_ℓU_ℓ^{-1} ∈ SU(2) in the first case and 𝒱_ℓ = (U_ℓ^{-1}U'_ℓ)^{-1} in the second (tr V^{-1} = tr V on SU(2)). There are 2𝖽 terms, and |J_k| = 1 means the operator norm ½. So (W3) holds with b = max(1,𝖽β_M), whatever ν and Y are.
(a) For ν = the measure of Theorem 2, t is unitarily equivalent to the operator e^{-V/2}Ke^{-V/2} of 2.1. Let 𝖯_y be the projection onto the functions invariant under the rotations at y. The 𝖯_y commute with each other and with t. A vector orthogonal to the range of Π_y𝖯_y is a sum of orthogonal vectors ψ_𝒜, ∅ ≠ 𝒜 ⊂ Y, with 𝖯_yψ_𝒜 = 0 for y ∈ 𝒜 and 𝖯_yψ_𝒜 = ψ_𝒜 otherwise.
t respects this decomposition. Use Theorem B with some y ∈ 𝒜 for each ψ_𝒜. The model is symmetric in the directions 0 and 1.
(b) Place the grid of cells so that x is a coarse vertex X_0; then x+Te_0 lies on the line through X_0 in direction 0, between the vertices X_j and X_{j+1}, j = ⌊T/s⌋. ½tr PP'^{-1} = ½Σ_{a,b}P_{ab}P̄'_{ab}, and P_{ab}(x) is multiplied by e^{∓iκ/2} when g = e^{κJ_3} acts at y. In the expansion of B.5 the function O = P_{ab}(x) depends only on α_{X_0} and O' = P̄_{ab}(x+Te_0) only on α_{X_j}, α_{X_{j+1}}. So |E OO'| is at most the probability that X_0 is equivalent to X_j or X_{j+1},
which is at most Σ_{l>=j'}4·8^{l-1}·32^{-l} <= 4^{-j'} with j' >= T/s-2, by T <= n_0/2. ∎

**B.7 Remarks.** *(U(1).)* For U(1) the first step that fails is Proposition B.3, through Lemma A.4 (one axis, no commutator); the other steps have analogues. The conclusion is false: for β_T = 0 and large β_M the model consists of XY models with a power law (Section 8), and the charged states have no gap.

*(What the general form gives, and earlier work.)* Theorem B applies to every two-dimensional nearest neighbour model on a torus with a non-abelian internal symmetry and weights of the type (W1) - (W3), for example to the O(n) models with n >= 3, to RP^{n-1}, n >= 3, with weight exp(β(q_x·q_y)²), and to principal chiral models of any compact simple group (use several SU(2) subgroups). For the O(n) models the decay is OpenAI's theorem (they allow different edge strengths, which reflection positivity does not).
For RP² M. Oshikawa (arXiv:2610.41256, 30 October 2026, with a Lean verification) proves the bound exp(-c log²r), also for signed couplings, by a twist estimate of the same origin, and states that exponential decay is not established. Under (W1) - (W3) the present argument gives exponential decay. I found no earlier proof of that. Orientation variables on a coarse grid are also used in [OA], Section 3.10, with a different treatment (small stiffness from a renormalization argument, disagreement percolation).
The new ingredients here are the uniformity of Proposition B.3 in the boundary values and in t, its combination with the chessboard estimate in (5), and the expansion with positive terms.

*(Invariant states.)* No argument that uses only (W1) - (W3) can control them. Van Enter and Shlosman (Phys. Rev. Lett. 89 (2002) 285702) prove first order transitions in two-dimensional O(n) models with weights exp(β((1+q_x·q_y)/2)^p), p large. These satisfy (W1) - (W3). So Theorem B holds there at every β, while at the transition the invariant sector has no volume-uniform gap. For the Wilson weight one needs more information; at β_T = 0 this is Lemma A.2, which has no analogue for β_T > 0 here.

*(Expected.)* For β_T = ∞ the one-loop flow gives a gap for all states at every β_M, of order e^{-11β_M} and nearly independent of the size of Y (ARGUED, see the log). The bound proved here, exp(-exp(Cβ_M)) at large β_M, is far from that.
