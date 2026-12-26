# Manuscript: a finite-volume criterion for the two-dimensional O(4) model at every temperature

**Definitions.** G = SU(2) with normalized Haar measure, w_β(U) = exp(-β(1 - ½ tr U)) for β > 0. W_β(L,n) = ∫ Π_{bonds <xy> of Z_L × Z_n} w_β(U_xU_y^{-1}) Π dU_x is the partition function of the SU(2) principal chiral model (= O(4) model) on the torus Z_L × Z_n (periodic boundary conditions, each site has one bond in each of the two positive directions). Δ_β(n) = 4 log W_β(n,n) - log W_β(2n,2n).


## Appendix A. The two-dimensional input

**Theorem A.** There is an absolute constant C such that for every β > 0 there is an even r with 4 <= r <= exp(C(1+β)²) and Δ_β(r) <= 2^{-10}.

*Sources.* A.3 - A.5 follow OpenAI, "Exponential decay in two-dimensional classical O(n) models", 23 September 2026 (posted, unrefereed), Sections 2 - 4, which treat the spin two-point function on subgraphs of Z² with free boundary. The argument is written out here in full, with tori in place of free boundaries,
so nothing is taken from that paper on trust. The step from there to Δ_β is Lemma A.2, which rests on known correlation inequalities (the signs used in it are in Kunz-Pfister-Vuillermot 1976 and Dunlop 1976), and A.6, the integration over the coupling, which is the device of [OA], Section 3.12.

*Conventions.* The letters of this appendix are independent of the main text. (V,E) is a finite graph with one orientation e = (x,y) chosen for each edge, 0 <= b_e <= β are strengths, C are absolute constants. The O(N) model has spins q_x ∈ S^{N-1} with the probability law ∝ exp(Σ_e b_e q_x·q_y) relative to the product
of the uniform probability measures; < > is its expectation and <f;g> the covariance. With SU(2) = S³ ⊂ R⁴ one has ½tr(U_xU_y^{-1}) = q_x·q_y, so Δ_β refers to the O(4) model on the tori T_n = (Z/n)² with all b_e = β.

**A.1 Classical inequalities.**
(FKG) Let w > 0 be a continuous function on a finite product of compact intervals and finite chains, w(u∨v)w(u∧v) >= w(u)w(v) for all u, v ("log-supermodular"). Then the law with density ∝ w (relative to the product of Lebesgue and counting measures) is associated: <F;H> >= 0 for bounded increasing F, H
(Fortuin-Kasteleyn-Ginibre 1971, Preston 1974). For a cube and w of class C² in its interior it is enough that ∂_i∂_j log w >= 0 for i ≠ j. If w'/w is increasing and w is associated, then the law ∝ w' gives larger or equal expectations to increasing functions.
(Griffiths, Ginibre) For the Ising model with weight exp(ΣK_eτ_xτ_y), K_e >= 0: <τ_xτ_y> ∈ [0,1] and <τ_xτ_y;τ_uτ_v> >= 0. For the plane rotator with weight exp(ΣL_e cos(θ_x-θ_y)), L_e >= 0: <cos(θ_x±θ_y)cos(θ_u±θ_v)> >= 0, <cos(θ_x-θ_y)> >= 0 and <cos(θ_x-θ_y);cos(θ_u-θ_v)> >= 0
(Griffiths 1967, Ginibre 1970). Here x, y, u, v are any vertices. So <cos(θ_x-θ_y)> is non-decreasing in every L_e.

**A.2 Bond energies.**

**Lemma A.2.** In the O(4) model on a finite graph with strengths b_e >= 0 let G(x,y) = <q_x^1q_y^1>. Then G >= 0, and |<q_x·q_y; q_u·q_v>| <= 12(G(x,u) + G(x,v)) for all vertices x, y, u, v.

*Proof.* The law is invariant under O(4). So <q_x^aq_y^bq_u^cq_v^d> = Aδ_{ab}δ_{cd} + Bδ_{ac}δ_{bd} + Dδ_{ad}δ_{bc}, and with g = G(x,y)G(u,v), 𝒱_1 := <q_x^1q_y^1;q_u^1q_v^1> = A+B+D-g and 𝒱_2 := <q_x^1q_y^1;q_u^aq_v^a> = A-g for a ≠ 1. Hence <q_x·q_y;q_u·q_v> = 4𝒱_1 + 12𝒱_2 and 𝒱_1 - 𝒱_2 = B + D.
*(i) |B| <= G(x,u), |D| <= G(x,v), G >= 0.* Write q_x^1 = m_xτ_x with m_x = |q_x^1| and a sign τ_x. Given (m, q², q³, q⁴) at all sites, the signs form an Ising model with couplings b_em_xm_y >= 0. So G(x,u) = <m_xm_u<τ_xτ_u>_m> >= 0 and |B| = |<q_x^1q_y²q_u^1q_v²>| = |<m_xm_uq_y²q_v²<τ_xτ_u>_m>| <= G(x,u). The same for D = <q_x^1q_y²q_u²q_v^1>.
*(ii) 𝒱_2 <= 0 <= 𝒱_1.* Write q_x = ((1-t_x)^{1/2}z_x, t_x^{1/2}w_x) with t_x ∈ [0,1], z_x, w_x ∈ S¹. Under the uniform measure of S³ the variables t_x, z_x, w_x are independent and uniform. Given t = (t_x), z and w are independent plane rotators with strengths L_e = b_e((1-t_x)(1-t_y))^{1/2} and L'_e = b_e(t_xt_y)^{1/2}.
The law of t has the density ∝ Z_P(L(t))Z_P(L'(t)), Z_P the partition function of the rotator. This is log-supermodular: for sites x ≠ y, ∂_{t_x}∂_{t_y}log Z_P(L) = Σ_e<c_e>∂_{t_x}∂_{t_y}L_e + Σ_{e,f}<c_e;c_f>∂_{t_x}L_e∂_{t_y}L_f with c_e = cos(θ_x-θ_y). Here ∂_{t_x}L_e <= 0 and ∂_{t_y}L_f <= 0, the mixed derivative
of L_{xy} is ¼b_{xy}((1-t_x)(1-t_y))^{-1/2} >= 0, and those of the other L_e vanish; so the sum is >= 0. For L' all first derivatives are >= 0 and the mixed one is ¼b_{xy}(t_xt_y)^{-1/2} >= 0. This holds in the open cube, and the inequality for w extends to the closed cube by continuity. So the law of t is associated.
Now <q_x^1q_y^1|t> = ½φ_{xy}(t), φ_{xy} = ((1-t_x)(1-t_y))^{1/2}<z_x·z_y>_{L(t)}, is non-increasing in t, and <q_u³q_v³|t> = ½(t_ut_v)^{1/2}<w_u·w_v>_{L'(t)} is non-decreasing. Given t the two products are independent. So 𝒱_2 = <q_x^1q_y^1;q_u³q_v³> <= 0. Finally
𝒱_1 = <((1-t_x)(1-t_y)(1-t_u)(1-t_v))^{1/2}<z_x^1z_y^1;z_u^1z_v^1>_{L(t)}> + ¼<φ_{xy};φ_{uv}>. The second term is >= 0 by association. In the first, z_x^1z_y^1 = ½[cos(θ_x-θ_y) + cos(θ_x+θ_y)], and by the invariance under θ → θ + const, 4<z_x^1z_y^1;z_u^1z_v^1> = <cos(θ_x-θ_y);cos(θ_u-θ_v)> + <cos(θ_x+θ_y)cos(θ_u+θ_v)> >= 0.
By (i), (ii): -(G(x,u)+G(x,v)) <= 𝒱_2 <= 0 <= 𝒱_1 <= G(x,u)+G(x,v), which gives the claim. ∎

**A.3 Rotations about two axes.** In A.3 - A.5 the spins are s_x ∈ S² (O(3) model). Let P ⊂ V be a set of pinned vertices, where s_x is prescribed; the other spins are integrated. Let J_kv = e_k×v on R³, k = 1, 2, 3; so [J_1,J_2] = J_3 and ‖J_k‖ = 1. For an edge field A = (A_e) of antisymmetric 3×3 matrices put
H(A) = Σ_{e=(x,y)}b_es_x·(e^{A_e}-1)s_y, 𝖶(A) = <e^{H(A)}>. All derivatives are taken at A = 0 and extended to complex directions by multilinearity. Let X = DH and H_k = D^kH. For scalar edge functions v_i and g_i ∈ {J_1,J_2,J_3},

(A.1) H_k(v_1g_1,...,v_kg_k) = Σ_e j_e(g_1,...,g_k)v_1(e)⋯v_k(e), j_e(g_1,...,g_k) = (b_e/k!)Σ_π s_x·g_{π(1)}⋯g_{π(k)}s_y real, |j_e| <= β,

and the same for X with k = 1. For f: V → C let (df)_e = f_y - f_x, e = (x,y). ‖·‖ is the ℓ² norm over edges. Let R(h,k) = -D²𝖶(hJ_3,kJ_3), a symmetric complex bilinear form in edge functions.

**Lemma A.3.** Let f: V → C vanish on P, h, k: E → C. (a) <|X((df)J_k)|²> <= β‖df‖² for k = 1,2,3. (b) R(h,h̄) <= β‖h‖². (c) R(h+df,k) = R(h,k).

*Proof.* (a) For real f and real τ substitute s_x → e^{-τf_xJ_k}s_x at all vertices; nothing changes on P. Then s_x·e^{τ(df)_eJ_k}s_y becomes s_x·s_y, so 𝖶(τ(df)J_k) = 1. The second derivative at τ = 0 gives <X((df)J_k)²> = -<H_2((df)J_k,(df)J_k)> <= β‖df‖². For complex f add the bounds for the real and the imaginary part.
(b) R(h,h̄) = -<H_2(hJ_3,h̄J_3)> - <|X(hJ_3)|²>. (c) The same substitution gives 𝖶((h+df)J_3) = 𝖶(hJ_3) for real h, f; so D²𝖶(hJ_3,(df)J_3) = 0. ∎

**Lemma A.4 (fourth order inequality).** Let (f_i) be a finite family of functions V → C vanishing on P, u_i = df_i, T(e,l) = Σ_iu_i(e)ū_i(l) for e, l ∈ E, S(f,g)_e = ½(f_xg_y - g_xf_y) and Q = Σ_iS(f_i,f̄_i). Then, with ‖T‖ the Hilbert-Schmidt norm,
(A.2) R(Q,Q̄) <= (6β²+4β^{3/2}+β)‖T‖² + βΣ_{i,j}min(‖f_i‖_∞²‖df_j‖², ‖f_j‖_∞²‖df_i‖²).

*Proof. Step 1.* For small real F: V → span(J_1,J_2) vanishing on P the substitution s_x → e^{-F_x}s_x gives 𝖶(dF) = 𝖶(B(F)) with B(F)_e = log(e^{F_x}e^{F_y-F_x}e^{-F_y}) = ½[F_x,F_y] + O(F³). So the first derivative of B at 0 vanishes, and the second derivative is S(f,g)J_3 in the directions fJ_1, gJ_2 and 0 in two directions with the same J_k.
The fourth derivative in directions f_1J_1, f_2J_2, f_3J_1, f_4J_2 vanishes: conjugation with the rotation by π about e_1 fixes J_1 and changes the signs of J_2, J_3; it commutes with F ↦ B(F), and J_2 occurs twice, so this coefficient is invariant under it and lies in RJ_1; with the rotation about e_2 one sees that it lies in RJ_2. So it is 0.
Differentiate 𝖶(dF) = 𝖶(B(F)) in the directions f_iJ_1, f̄_iJ_2, f̄_jJ_1, f_jJ_2. On the right only products of two second derivatives of B survive. The pairing (12)(34) gives D²𝖶(S(f_i,f̄_i)J_3,S(f̄_j,f_j)J_3), the pairing (14)(23) gives D²𝖶(S(f_i,f_j)J_3,S(f̄_j,f̄_i)J_3), and (13)(24) gives 0.
Since S(f̄_j,f_j) is the complex conjugate of S(f_j,f̄_j), and S(f̄_j,f̄_i) = -S̄_{ij} with S_{ij} := S(f_i,f_j), summation over i, j gives
R(Q,Q̄) = Σ_{i,j}R(S_{ij},S̄_{ij}) - Σ_{i,j}D⁴𝖶(u_iJ_1,ū_iJ_2,ū_jJ_1,u_jJ_2).
*Step 2.* S(f,g) + ½d(fg) = ½(f_x+f_y)dg and S(f,g) - ½d(fg) = -½(g_x+g_y)df on e = (x,y), and fg vanishes on P. By Lemma A.3 (b), (c), R(S_{ij},S̄_{ij}) <= β min(‖f_i‖_∞²‖df_j‖²,‖f_j‖_∞²‖df_i‖²).
*Step 3.* Let A_1,...,A_4 be the four directions in D⁴𝖶. D⁴𝖶(A_1,...,A_4) is the expectation of the sum over the 15 partitions of {1,2,3,4} of the products of the H_{|block|} (H_1 = X). The four partitions that refine {12}{34} add up to (X(A_1)X(A_2)+H_2(A_1,A_2))(X(A_3)X(A_4)+H_2(A_3,A_4)). Summed over i and j this is
|Σ_i(X(u_iJ_1)X(ū_iJ_2)+H_2(u_iJ_1,ū_iJ_2))|² >= 0, because the j_e are real. For the other eleven use (A.1) and t_e := T(e,·) = d(Σ_iu_i(e)f̄_i); the function in brackets vanishes on P, so <|X(t_eJ_k)|²> <= βρ_e² with ρ_e² = Σ_l|T(e,l)|², and the same for t̄_e. After summation over i and j:
- {13}{2}{4}, {14}{2}{3}, {23}{1}{4}, {24}{1}{3} are Σ_ej_eX(t_eJ_2)X(t̄_eJ_2), Σ_ej_eX(t_eJ_2)X(t_eJ_1), Σ_ej_eX(t̄_eJ_1)X(t̄_eJ_2), Σ_ej_eX(t̄_eJ_1)X(t_eJ_1); each expectation is at most βΣ_eβρ_e² = β²‖T‖² in modulus;
- {13}{24}, {14}{23} are Σ_{e,l}j_ej_l|T(e,l)|² and Σ_{e,l}j_ej_lT(e,l)²: at most β²‖T‖² each;
- {123}{4}, {124}{3}, {134}{2}, {234}{1} are Σ_ej_eT(e,e)X(·) with the arguments t̄_eJ_2, t_eJ_1, t_eJ_2, t̄_eJ_1: at most βΣ_eT(e,e)β^{1/2}ρ_e <= β^{3/2}‖T‖² each;
- {1234} is Σ_ej_eT(e,e)²: at most β‖T‖².
So Σ_{i,j}D⁴𝖶 >= -(6β²+4β^{3/2}+β)‖T‖² (the sum is real by Step 1). ∎

**A.4 The twist on an annulus.** |·| is the maximum norm on R² and Z². For N >= 2 let D_N = {x ∈ Z²: N <= |x| <= 2N}. Let (V,E) be a finite subgraph of the nearest neighbour graph on D_N, edges e = (x,x+e_j) oriented in the positive directions, strengths in [0,β], s* = (1,0,0).
Prescribe s_x = e^{tJ_3}s* for |x| = N and s_x = s* for |x| = 2N. Let Z(t) > 0 be the partition function; it is smooth and 2π-periodic.

**Proposition A.5.** Z(t') >= (1-p_N)Z(t) for all t, t' ∈ R, with p_N = C(1+β)²/log N.

*Proof.* (i) *The boundary form.* Fix a smooth Θ: R² → [0,1] with Θ = 1 near {|z| <= 1} and compact support in {|z| < 2}, and put h_e = Θ(y/N) - Θ(x/N), e = (x,y). Let 𝖶_t, R_t be the quantities of A.3 in the law with twist t. The substitution s_x → e^{-τΘ(x/N)J_3}s_x removes the edge matrices e^{τh_eJ_3} and replaces the prescribed
value on the inner layer by e^{(t+τ)J_3}s*. So 𝖶_t(τhJ_3) = Z(t+τ)/Z(t) and R_t(h,h) = -Z''(t)/Z(t).
(ii) *Test functions.* Let g_m = ∂_mΘ (m = 1, 2), let χ be smooth with compact support in {1 < |z| < 2} and χ = 1 on the supports of g_1, g_2, and φ_{m,±} = ½(χ±g_m). Then φ_{m,+}² - φ_{m,-}² = χg_m = g_m. For m ∈ {1,2}, a sign ± and p ∈ Z² with 1 <= |p| <= N, ±p_m > 0 let
f_{m,±,p}(x) = |p|^{-3/2}φ_{m,±}(x/N)e^{iκ_p·x}, κ_p = 2πp/(16N). These functions vanish on the pinned vertices.
(iii) *Q.* On e = (x,y), y = x+e_j, the function f = f_{m,±,p} has S(f,f̄)_e = i Im(f_xf̄_y) = -i|p|^{-3}φ_{m,±}(x/N)φ_{m,±}(y/N) sin(2πp_j/(16N)). For j ≠ m the sum over p vanishes by the symmetry p_j → -p_j. For j = m the sums over the groups (m,+) and (m,-) have opposite signs. So Q = -iλ_Nh̃ with
h̃_e = N^{-1}[φ_{m,+}(x/N)φ_{m,+}(y/N) - φ_{m,-}(x/N)φ_{m,-}(y/N)] on edges in direction m, λ_N = NΣ_{1<=|p|<=N, p_1>0}|p|^{-3}sin(2πp_1/(16N)).
All terms of λ_N are positive. The 2r+1 vectors with p_1 = |p| = r contribute at least N(2r+1)r^{-3}·r/(4N) >= 1/(2r), since sin(πr/(8N)) >= r/(4N). So λ_N >= ½ log N.
(iv) *h̃ is close to h.* By Taylor expansion at the midpoint z of e/N, h_e = N^{-1}g_m(z) + O(N^{-3}) and h̃_e = N^{-1}g_m(z) + O(N^{-3}). D_N has O(N²) edges. So |h_e|+|h̃_e| <= C/N, ‖h‖²+‖h̃‖² <= C and Σ_e|h̃_e-h_e| <= C/N.
(v) *The minima in (A.2).* For |p| = r: ‖f‖_∞² <= Cr^{-3} and ‖df‖² <= CN²·r^{-3}((1+r)/N)² <= Cr^{-1}. There are O(r) functions with |p| = r. For a pair with |p| = r >= s = |p'| the minimum is at most Cr^{-3}s^{-1}, so the sum of the minima is at most CΣ_{s<=r<=N}(rs)r^{-3}s^{-1} <= C(1+log N).
(vi) *‖T‖² <= C(1+log N).* T is the sum of the contributions of the four groups. For one group let U be the matrix with columns |p|^{1/2}df_p, so that its contribution is U diag(|p|^{-1})U*. The entry of U at an edge e = (x,x+e_j) is |p|^{-1}[φ(y/N)-φ(x/N)]e^{iκ_p·x} + φ(y/N)|p|^{-1}(e^{iκ_p·e_j}-1)e^{iκ_p·x}.
D_N embeds in the torus of side 16N, on which the functions e^{iκ_p·x}, |p| <= N, are distinct characters, so the matrix (e^{iκ_p·x})_{x,p} has norm at most 16N. In the first term it is multiplied by diagonal matrices of norm <= C/N and <= 1, in the second by diagonal matrices of norm <= C and <= C/N. So ‖U‖_op <= C, and the
contribution has squared Hilbert-Schmidt norm at most C Σ_p|p|^{-2} <= C(1+log N).
(vii) By Lemma A.4, λ_N²R_t(h̃,h̃) = R_t(Q,Q̄) <= C(1+β)²(1+log N), so R_t(h̃,h̃) <= C(1+β)²/log N. If R_t(h,h) > 0, then <X(hJ_3)²>_t < -<H_2(hJ_3,hJ_3)>_t <= β‖h‖² <= Cβ, while |X((h̃-h)J_3)| <= Cβ/N by (iv). So
R_t(h,h) - R_t(h̃,h̃) = <X(h̃J_3)²-X(hJ_3)²>_t + <H_2(h̃J_3,h̃J_3)-H_2(hJ_3,hJ_3)>_t <= C(1+β)²/N. In every case -Z''(t)/Z(t) = R_t(h,h) <= δ := C(1+β)²/log N, for all t.
(viii) Let Z(t_0) be the maximum of Z. Then Z'(t_0) = 0 and Z'' >= -δZ >= -δZ(t_0), so Z(t) >= Z(t_0)(1-½δ(t-t_0)²) >= Z(t_0)(1-½π²δ) for |t-t_0| <= π, which covers a period. ∎

**A.5 Clusters and decay.** Consider the O(3) model on a finite graph without pins. Write s_x = (m_xτ_x, (1-m_x²)^{1/2}(cos θ_x, sin θ_x)), m_x ∈ [0,1], τ_x = ±1. Under the uniform measure on S² the three variables are independent and uniform. Given m = (m_x), the signs form an Ising model with K_e = b_em_xm_y and the angles a
plane rotator with L_e = b_e((1-m_x²)(1-m_y²))^{1/2}, independent of each other. The density of m is ∝ Z_I(K(m))Z_P(L(m)). It is log-supermodular as in Lemma A.2: for K all first derivatives are >= 0 and the mixed one is b_{xy} >= 0; for L all first derivatives are <= 0 and the mixed one is b_{xy}m_xm_y((1-m_x²)(1-m_y²))^{-1/2} >= 0.
So the law of m is associated.
*Bonds.* Given the spins, open every edge e = (x,y) independently with probability 1 - exp(-2b_e max(s_x^1s_y^1,0)), and let η_e = 1 if e is open, 0 otherwise. Clusters are the components of the graph of open edges; x↔y means that x, y are in one cluster. With π_e = 1-e^{-2K_e} the joint weight of (τ,η) given m is
Π_e e^{K_e}π_e^{η_e}(1-π_e)^{1-η_e}1{η_e = 0 or τ_x = τ_y}. So given (m,η) the signs are constant on clusters, independent and fair on different clusters, and

(A.3) <s_x^1s_y^1> = E[m_xm_y1{x↔y}] ∈ [0, P(x↔y)].

Given m, η has the weight ∝ Π_eπ_e^{η_e}(1-π_e)^{1-η_e}2^{k(η)}, k the number of clusters. Opening an edge changes k by -1 or 0, and this change is non-decreasing in the other edges. So the weight is log-supermodular (edges with π_e = 0 are closed and left out), the law of η given m is associated, and it increases stochastically
with every π_e, hence with m. Therefore the joint law of (m,η) is associated: for bounded increasing F, H, <F;H> = <<F;H>_m> + <<F>_m;<H>_m>, where < >_m is the conditional expectation given m, and <F>_m, <H>_m are non-decreasing in m.
*Pinning.* For B ⊂ V let P_B be the law with s_x = s* on B, the same weight and the same rule for the bonds. Then

(A.4) P(𝒜) <= P_B(𝒜) for every increasing event 𝒜 in the variables η.

Indeed, for 0 < ε < 1 condition P on {m_x >= 1-ε, τ_x = 1 for x ∈ B}. Given (m,η), τ = 1 on B has probability 2^{-k_B(η)}, k_B the number of clusters that meet B. So the law of (m,η) gets multiplied by a constant times 1{m_x >= 1-ε on B}2^{-k_B(η)}, an increasing function; by association the probability of 𝒜 does not decrease.
As ε → 0 the conditioned law converges to P_B, because the weight and the opening probabilities are continuous functions of the spins.
*One annulus.* In the situation of A.4 with t = 0 (both layers pinned to s*),

(A.5) P(an open path joins the two layers) = 1 - Z(π)/Z(0) <= p_N.

Indeed e^{πJ_3}s* = -s*. Expand the factors e^{K_eτ_xτ_y} as above, with m = 1 on the layers, and sum over the free signs. For given m, θ, η the contributions to Z(0) and Z(π) are equal if no cluster meets both layers, and otherwise the contribution to Z(π) is 0. So Z(π)/Z(0) is the probability that there is no crossing. Use Proposition A.5.

**Lemma A.6.** Let N >= 2, p_N <= 8^{-25}, and let n >= 10N be a multiple of 5N. In the O(3) model on T_n with any strengths in [0,β], P(x↔y) <= 16·2^{-|x-y|/N}, with |x-y| the maximum distance on T_n. In the O(4) model on T_n with any strengths in [0,β], 0 <= G(x,y) <= 16·2^{-|x-y|/N}.

*Proof.* O(3). Let d = |x-y| > 4N (otherwise the bound exceeds 1). Partition T_n into the boxes z+{0,...,N-1}², z ∈ NZ²/nZ². An open path from x to y visits a sequence of boxes, successive ones neighbours. Erase loops: a simple path z_0,...,z_k of neighbouring boxes from the box of x to the box of y remains, and k >= d/N - 1.
For each i the open path visits a vertex at distance < N from z_i, and x or y is at distance > 2N from z_i, since d > 4N. The distance to z_i changes by at most 1 in a step. So the open path contains a crossing of the annulus D_N(z_i) = {v: N <= |v-z_i| <= 2N} from its inner to its outer layer inside D_N(z_i).
The ball of radius 2N around z_i is isomorphic to one in Z², because 4N+1 < n. Among the k+1 different z_i at least (k+1)/25 lie in one class modulo 5N (5N divides n), and the balls of radius 2N around the points of one class are disjoint. Fix the path z_0,...,z_k and such a class. By (A.4), with B the set of all vertices on the layers of its annuli,
the probability that these annuli are all crossed is at most their probability under P_B. Under P_B the spins in the interiors {N < |v-z_i| < 2N} are independent for different i and see no other spins than the pinned ones on their own layers. So the crossings are independent, and by (A.5) the probability is at most p_N^{(k+1)/25} <= 8^{-(k+1)}.
There are at most 4^k simple paths of length k from the box of x. So P(x↔y) <= Σ_{k>=d/N-1}4^k8^{-(k+1)} <= ½·2^{-d/N}.
O(4). Write q_x = (ρ_xs_x,v_x) with v_x = q_x^4, ρ_x = (1-v_x²)^{1/2}, s_x ∈ S². Under the uniform measure on S³, s_x is uniform and independent of v_x. Given (v_x), the s_x form the O(3) model with strengths b_eρ_xρ_y ∈ [0,β]. So G(x,y) = <ρ_xρ_y<s_x^1s_y^1>_v> ∈ [0,16·2^{-|x-y|/N}] by (A.3). ∎

**A.6 Proof of Theorem A.** Let N >= 2 be the least integer with p_N <= 8^{-25}; so log N <= C(1+β)². Let n = 10Nj, j >= 1, ℓ = ⌊n/4⌋ and 0 <= t <= β. Let e_t(n) = <q_0·q_{e_1}> on T_n with all strengths t. All 2n² bonds have this mean energy, by translations and the exchange of the axes, so ∂_t log W_t(n,n) = 2n²(e_t(n)-1), and
Δ_β(n) = 8n²∫_0^β(e_t(n)-e_t(2n))dt.
Let Λ = {-ℓ,...,ℓ+1}×{-ℓ,...,ℓ}. In T_n and in T_{2n} it induces the same graph as in Z², because 2ℓ+2 <= n/2+2 < n. At most 8ℓ+6 edges leave Λ. Multiply their strengths by σ ∈ [0,1]. For σ = 0 the expectation of q_0·q_{e_1} is the one of the O(4) model on Λ, the same for T_n and T_{2n}. Its derivative in σ is the sum of
t<q_0·q_{e_1};q_x·q_y> over the edges (x,y) that leave Λ, where |x|, |y| >= ℓ. By Lemmas A.2 and A.6 (with u, v there replaced by x, y; the lemma applies to n and to 2n and to all these strengths) it is at most β(8ℓ+6)·12·32·2^{-ℓ/N} in modulus. Since ℓ >= 2.5Nj-1 and 8ℓ+6 <= 3n,
Δ_β(n) <= 8n²·β·2·β·3n·384·2·2^{-2.5j} <= Cβ²N³j³2^{-2.5j}.
For j = ⌈C(1+log N+log(1+β))⌉ this is at most 2^{-10}, and then n = 10Nj <= exp(C(1+β)²). So r = n has the stated properties. ∎

*Remark (which step uses SU(2)).* For spins in S¹, the matter fields of the U(1) theory, there is only one rotation axis. Then all commutators vanish, B(F) = 0 in Step 1 of Lemma A.4, and (iii) of Proposition A.5 has nothing to work with. The conclusion is false there: at large β the twist cost of the plane rotator does not go to zero.
