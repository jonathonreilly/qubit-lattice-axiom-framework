# Text under review: Section B.9 and the marked parts of Section B.8 (with the parts of the paper they use)

## Setting (from Section 0)

**Setting.** G = SU(2) with normalized Haar measure. For b >= 0 put w_b(U) = exp(-b(1 - ½ tr U)). A box is n = (n_0,...,n_{d-1}), d = 3 or 4, n_μ >= 1,
with the periodic lattice Λ_n = Π Z/n_μ. Link variables U_μ(x) ∈ G, plaquettes U_{μν}(x) = U_μ(x) U_ν(x+e_μ) U_μ(x+e_ν)^{-1} U_ν(x)^{-1}. (For a side 1 or 2 the
lattice is the formal torus: links are labelled by (x,μ).) Couplings depend on the plane only:

- β_L on the plane (0,1) ("longitudinal"),
- β_M on the planes (0,i), (1,i), i >= 2 ("mixed": four planes for d = 4, two for d = 3),
- β_T on the plane (2,3) (d = 4 only).

Z(n) = ∫ Π_{x, μ<ν} w_{β_{μν}}(U_{μν}(x)) dU. The isotropic Wilson theory is β_L = β_M = β_T. Large β is weak coupling.


In Theorem 2 of the paper the face model (β_L = ∞) is defined by setting the links U_0, U_1 to 1: SU(2) spins U_i(x,y), i = 2, 3, x, y ∈ Z², with weight
(product of w_{β_M}(U_i(x+e_μ,y) U_i(x,y)^{-1})) times (product of w_{β_T}(U_{23}(x,y))). A link of the transverse torus Y is ℓ = (y,i), joining y to y' = y+e_i; all M_i >= 2.

## From Section 1

**1.1 Transfer operators.** Fix a direction μ. Let 𝓗 = L²(G^{links of the slice orthogonal to μ}), V(U) = Σ_{plaquettes p in the slice} β_p (1 - ½ tr U_p), and let K be the operator with kernel Π_{ν≠μ, x} w_{β_{μν}}(U_ν(x) U'_ν(x)^{-1}).
Let R(g) be the gauge rotation of functions on the slice and P = ∫ R(g) dg. The links in direction μ between two slices act as a gauge rotation of one of them, so
Z(n) = Tr T_μ^{n_μ} with T_μ = P e^{-V/2} K e^{-V/2}, and P commutes with V and K.

w_b is a class function with w_b(U) = w_b(U^{-1}); exp((b/2) tr U) is a power series in the character tr U with non-negative coefficients, so convolution with w_b is a non-negative operator (eigenvalue ∫ w_b χ_j/(2j+1) >= 0 on spin j). Hence K >= 0 and
T_μ >= 0. T_μ has a continuous, strictly positive kernel on a compact space. Since T_μ >= 0 it is trace class (Mercer), and by positivity of the kernel its top eigenvalue is simple. T_μ does not depend on n_μ.


## From Section 2

**2.1 Positivity in all four directions.** Let Z_f(n) be the partition function of the model in Theorem 2 on the periodic box n = (n_0,n_1,n_2,n_3). In the directions 0 and 1 it is a nearest neighbour spin model, and Z_f(n) = Tr(e^{-V/2}Ke^{-V/2})^{n_0} as in 1.1 without P.
Direction 2: the slice carries the spins Φ = (U_3(x,y_3)). The spins U_2(x,y_3) =: g(x,y_3) between two slices enter through
𝔴(g) = Π_{x,μ,y_3} w_{β_M}(g(x+e_μ,y_3) g(x,y_3)^{-1}) and Π w_{β_T}(g(x,y_3) U_3'(x,y_3) g(x,y_3+1)^{-1} U_3(x,y_3)^{-1}).
So Z_f(n) = Tr T_2^{n_2}, T_2 = e^{-V_3/2} 𝒲 K_T e^{-V_3/2}, where V_3 is the β_M-energy of Φ in the slice, K_T is convolution with w_{β_T} in every U_3, and 𝒲 = ∫ 𝔴(g) R(g) dg with R(g) the rotation U_3(x,y_3) → g(x,y_3)U_3(x,y_3)g(x,y_3+1)^{-1}.
- The function (g_1,g_2) ↦ ½ tr(g_1 g_2^{-1}) on G×G equals <v,(g_1 ⊗ ḡ_2)v> with v = 2^{-1/2} Σ_a e_a⊗e_a. So it is positive definite. Products, sums with positive coefficients and exponentials of positive definite functions are positive definite, so 𝔴 is a positive definite function on the group Π_{x,y_3} G.
- For a positive definite continuous φ on a compact group and a unitary representation R, ∫ φ(g) <ψ,R(g)ψ> dg >= 0, because φ(g)<ψ,R(g)ψ> is positive definite and the integral of a positive definite function is the squared norm of an invariant component. So 𝒲 >= 0.
- K_T >= 0 commutes with every R(g), hence with 𝒲. So 𝒲K_T >= 0 and T_2 >= 0. Its kernel is continuous and strictly positive.
Direction 3 is the same. By 1.5, Theorem 1 holds for Z_f.


## Appendix A. The two-dimensional input

**Theorem A.** There is an absolute constant C such that for every β > 0 there is an even r with 4 <= r <= exp(C(1+β)²) and Δ_β(r) <= 2^{-10}.

*Sources.* A.3 - A.5 follow OpenAI, "Exponential decay in two-dimensional classical O(n) models", 23 September 2026 (posted, unrefereed), Sections 2 - 4, which treat the spin two-point function on subgraphs of Z² with free boundary. The argument is written out here in full, with tori in place of free boundaries,
so nothing is taken from that paper on trust. The cluster representation of A.5 is Wolff's (1989); that the moduli and the bonds are associated for O(3) spins, the identity (A.3) and the comparison with pinned spins are due to Campbell and Chayes, J. Phys. A 31 (1998) L255 (Lemma 2, Corollaries 1, 3 and 4). The step from there to Δ_β is Lemma A.2, which combines the O(4) invariance with a known correlation inequality (𝒱_2 <= 0 <= 𝒱_1 below is in Dunlop 1976, Theorem 1; see also Kunz-Pfister-Vuillermot 1976; according to its abstract, Campbell 2001 proves that covariances of bond energies of O(N) ferromagnets are >= 0, while an upper bound is needed here), and A.6, the integration over the coupling, which is the device of [OA], Section 3.12.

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
|Σ_i(X(u_iJ_1)X(ū_iJ_2)+H_2(u_iJ_1,ū_iJ_2))|² >= 0, because the j_e are real. In the other eleven terms the letter j_e stands for the coefficient j_e(...) of the block that is summed over e, with the matrices of that block. These are different functions of the spins, but all satisfy |j_e| <= β, and the bounds are taken inside the expectation. Use (A.1) and t_e := T(e,·) = d(Σ_iu_i(e)f̄_i); the function in brackets vanishes on P, so <|X(t_eJ_k)|²> <= βρ_e² with ρ_e² = Σ_l|T(e,l)|², and the same for t̄_e. After summation over i and j:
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

(The rest of Appendix A, A.5 and A.6, is not used in Appendix B. References to Section 8 in B.7 are to the discussion of U(1), where β_T = 0 gives independent XY models.)




## Appendix B. States with a static charge, at every β_T

Theorem 2 needs β_T <= 3·10^{-5}r^{-2}. This appendix shows that on the face β_L = ∞ one half of the gap problem has no such restriction: the states that are not invariant under the transverse gauge rotations are separated from the vacuum at every β_M and every β_T, with a bound that depends only on β_M (for longitudinal sides that are multiples of a fixed length). The other half, the invariant states, stays open for larger β_T. The appendix is not used for Theorems 1 to 3.

*Priority.* The two-dimensional core of this appendix is not new. D. Z. Liu, "Exponential decay of charged correlations at all temperatures in two-dimensional lattice sigma models with non-Abelian symmetry" (Zenodo 23849842, dated 1 October 2026, unrefereed), Theorem 2.1, proves exponential decay of charged correlations for every compact connected semisimple symmetry group, for smooth interactions of either sign that may differ from edge to edge, for every finite subgraph of Z² and all boundary values, with a correlation length at most exp(4πκ_2β/Γ_K + o(β)).
That is more general than Theorem B (ii) below, and the rate is better. For the gauge model it gives Theorem 4 (b) for T <= min(n_0,n_1)/3 with log s(β_M) <= 2π𝖽β_M + o(β_M). I found the proof below before I knew his paper; the two referees of this appendix pointed it out. I give my proof because it is short and self-contained, so that Theorem 4 does not rest on an unrefereed paper, and because it gives a norm bound for the transfer operator on periodic slices (part (i) and (a)), which is not stated there.
It covers only homogeneous reflection positive models on tori. Its first half (Lemma A.4 and Proposition B.3) comes from the same source as his, OpenAI's O(n) paper; Lemma A.4 for general invariant weights and the annulus estimate for arbitrary boundary values are also in his companion paper (Zenodo 23849551). The second half is different: a chessboard estimate and an expansion with positive terms, in place of a renormalization of the stiffness and disagreement percolation.

**B.1 Statements.** On su(2) let J_k = -iσ_k/2 and |Σa_kJ_k| = |a|. So [J_1,J_2] = J_3 and cyclically, e^{2πJ_k} = -1, and e^{πJ_1}J_3e^{-πJ_1} = -J_3.

**Theorem B (two dimensions).** Let 𝒮 be a compact metric space with a continuous action of SU(2), ν ≠ 0 a finite Borel measure on 𝒮 invariant under this action, b >= 1, and w: 𝒮×𝒮 → (0,∞) continuous with
(W1) w(σ,σ') = w(σ',σ) = w(gσ,gσ') for g ∈ SU(2);
(W2) w is a positive semidefinite kernel;
(W3) for all σ, σ' the function L(A) = log w(σ,e^Aσ') - log w(σ,σ') of A ∈ su(2) is of class C⁴, and |D^kL(A)[B_1,...,B_k]| <= b|B_1|⋯|B_k| for k = 1, 2, 3, 4 and all A.
Let t = 𝒱^{1/2}𝒦𝒱^{1/2} on L²(𝒮^{n_1},ν^{⊗n_1}), where 𝒱 is the multiplication by Π_xw(σ_x,σ_{x+1}), x ∈ Z_{n_1}, and 𝒦 has the kernel Π_xw(σ_x,σ'_x). This is the transfer operator of the model with weight Π_{<xy>}w(σ_x,σ_y)Π_xν(dσ_x) on Z_{n_0}×Z_{n_1}. Let λ_0 be its largest eigenvalue.
There is an absolute constant C such that for every integer s >= exp(Cb²):
(i) for every n_1 ∈ 2sN and every ψ that is orthogonal to all functions invariant under the simultaneous rotations (σ_x) → (gσ_x), g ∈ SU(2), one has ‖tψ‖ <= 4^{-1/s}λ_0‖ψ‖;
(ii) for n_0, n_1 ∈ 2sN, sites x, x' and bounded Borel functions O, O' on 𝒮 with O(e^{κJ_3}σ) = e^{iMκ/2}O(σ) for all κ and an integer M ≠ 0, the expectation in this model satisfies |E O(σ_x)O'(σ_{x'})| <= 4·4^{-|x-x'|/s}‖O‖_∞‖O'‖_∞, where |x-x'| is the maximum distance on the torus.

**Theorem 4 (the face β_L = ∞ with an arbitrary transverse weight).** Let d = 3 or 4, β_M > 0, 𝖽 = d-2, Y a transverse torus with all M_i >= 2, and ν ≠ 0 a finite measure on the configurations (U_ℓ) of the links of Y, invariant under the rotations U_ℓ → g_yU_ℓg_{y'}^{-1}, ℓ = (y,i), y' = y+e_i, (g_y) ∈ G^Y. Consider the model with the weight Π_{x,μ}Π_ℓw_{β_M}(U_ℓ(x+e_μ)U_ℓ(x)^{-1})Π_xν(dU(x)), x ∈ Z_{n_0}×Z_{n_1}.
There is an absolute constant C such that for every integer s >= exp(C(1+β_M)²), whatever ν and Y are:
(a) for n_1 ∈ 2sN the transfer operator t in direction 0 satisfies ‖tψ‖ <= 4^{-1/s}λ_0‖ψ‖ for every ψ orthogonal to all functions that are invariant under the rotations R(h), h ∈ G^Y; the same holds in direction 1 for n_0 ∈ 2sN;
(b) for n_0, n_1 ∈ 2sN, 0 <= T <= n_0/2 and 1 <= R < M_i let 𝖫(x) be the ordered product of the R link variables on the straight line from (x,y) to (x,y+Re_i). Then |<½tr 𝖫(x)𝖫(x+Te_0)^{-1}>| <= 8·4^{-T/s}.

*What it covers.* For ν = Π_yw_{β_T}(U_{23}(y))Π_ℓdU_ℓ this is the face model of Theorem 2 with any β_T ∈ [0,∞). For ν = law of U_ℓ = φ_yφ_{y'}^{-1} with independent Haar distributed φ_y it is the case of a frozen transverse plane, "β_T = ∞", with trivial holonomies. (The limit β_T → ∞ of the first example on a finite Y is another measure; it keeps commuting holonomies. Theorem 4 covers it too.) With trivial holonomies the weight is Πw_{β_M}(φ(x+e_μ,y)φ(x+e_μ,y+e_i)^{-1}φ(x,y+e_i)φ(x,y)^{-1}) with respect to Πdφ(x,y).
For d = 4 this model is symmetric under the exchange of the planes (0,1) and (2,3), combined with φ → φ^{-1}. So there (a) holds in all four directions, for the directions 2, 3 with the rotations at the sites x, with M_2, M_3 ∈ 2sN and n_0, n_1 >= 2. At large β_M all six planes of this model are weakly coupled or frozen.
*Meaning.* In the gauge U_0 = U_1 = 1 the remaining gauge rotations are the h ∈ G^Y, constant in x. The gauge invariant states are invariant under all of them. The other states contain static charges at some of the sites y. (b) is a Wilson loop in a mixed plane: two static charges at the distance R cost an energy that is bounded below uniformly in R, in β_T and in the volume.
*What it does not say.* Nothing about invariant states. So for β_T > 3·10^{-5}r^{-2} the existence of a gap on the face is reduced to the gauge invariant states and stays open.
*Notation.* t is the transfer operator in B.1, at the end of B.5 and in B.6, a real parameter in B.3 and B.4, and a coordinate in the definition of Φ_α in B.5. R(·,·) with two arguments is the form of A.3, R(c) and R(h) are rotations of functions, and R in Theorem 4 (b) is a length. Functions on configurations are Borel functions.

**B.2 Two general inequalities.** (W2) is used only for Lemma B.1 and for t >= 0. Let 𝖳 = Z_{n_0}×Z_{n_1}, n_μ >= 2, with edges e = (x,x+e_μ), and let E denote the expectation, P the probability in the model of Theorem B on 𝖳. For u = (u_e) ∈ SU(2)^{edges} let Z(u) = ∫Π_{e=(x,y)}w(σ_x,u_eσ_y)Π_xν(dσ_x). For A = (A_e), A_e ∈ su(2), put
L_e(A) = log w(σ_x,e^Aσ_y) - log w(σ_x,σ_y), H(A) = Σ_eL_e(A_e), X_e(A) = DL_e(0)[A], X(A) = Σ_eX_e(A_e), ‖A‖² = Σ_e|A_e|².

**Lemma B.1.** Z(u) <= Z(1) for all u. Hence E e^{H(A)} <= 1 and E e^{X(A)} <= e^{b‖A‖²/2} for all A.

*Proof.* Let R(c) be the unitary operator (R(c)ψ)(σ) = ψ(c^{-1}σ) on L²(𝒮^{n_1},ν^{⊗n_1}), c ∈ SU(2)^{n_1} acting site by site. 𝒦 >= 0 is trace class (Mercer) and commutes with every R(c). Let c_j be the twists on the edges from {x_0 = j} to {x_0 = j+1} and 𝒱_j the multiplication by the product of the weights on the edges in {x_0 = j}, with their twists.
Then Z(u) = Tr Π_j𝒱_j𝒦R(c_j) = Tr Π_jP_jR(c_j), P_j = 𝒦^{1/2}𝒱_j𝒦^{1/2} >= 0. By Hölder's inequality for traces Z(u) <= Π_j(Tr P_j^{n_0})^{1/n_0}. Here Tr P_j^{n_0} is Z(u') for a u' that is 1 on all edges in direction 0 and on the edges in direction 1 does not depend on x_0.
The same argument in direction 1 for u' gives Z(u') <= Z(1), since now the multiplication operators contain no twist. This proves the first claim, and E e^{H(A)} = Z((e^{A_e}))/Z(1). By (W3), |H(A)-X(A)| <= b‖A‖²/2, which gives the second one. ∎

*Cells.* Let s >= 2, n_μ = sN_μ with N_μ even, Λ = Z_{N_0}×Z_{N_1}, N = |Λ|. Let Q = {0,...,s}², ∂Q its boundary, int Q its interior. For k ∈ Λ let r_k: Q → 𝖳 be the map r_k(z)_μ = sk_μ+z_μ for k_μ even and r_k(z)_μ = s(k_μ+1)-z_μ for k_μ odd; C_k = r_k(Q). If a point of 𝖳 is r_k(z) and also r_{k'}(z'), then z = z'. So every function c on Q defines a function c* on 𝖳 by c*(r_k(z)) = c(z).
Let Γ = ∪_kr_k(∂Q), the union of the lines {x_0 ∈ sZ} and {x_1 ∈ sZ}. Every edge in Γ lies in exactly two cells.

**Lemma B.2 (chessboard estimate).** Let F_k >= 0, k ∈ Λ, be bounded measurable functions on 𝒮^Q. Then E Π_kF_k(σ∘r_k) <= Π_k[E Π_{k'}F_k(σ∘r_{k'})]^{1/N}.

*Proof.* (This is the estimate of Fröhlich, Israel, Lieb and Simon 1978.) Write F_k = F_{j,l} for k = (j,l). For fixed j let B_j be the operator on L²(𝒮^{n_1},ν^{⊗n_1}) with the following kernel B_j(ω,ω'): in the strip {0,...,s}×Z_{n_1} take the product of all weights w on the edges with an end in {0 < x_0 < s}, of the square roots of the weights on the edges in {x_0 = 0} and in {x_0 = s}, and of the functions F_{j,l}(σ∘r_{(0,l)}), l ∈ Z_{N_1};
put σ = ω on {x_0 = 0}, σ = ω' on {x_0 = s} and integrate over the other spins. For odd j the strip js <= x_0 <= (j+1)s carries F_{j,l}(σ∘r_{(j,l)}), which is the reflected function; by (W1) its kernel is B_j(ω',ω). So Z(1)·E Π_kF_k(σ∘r_k) = Tr B_0B_1*B_2B_3*⋯B_{N_0-1}*. The kernels are bounded, so the B_j are Hilbert-Schmidt operators. As N_0 is even, Hölder's inequality gives
the bound Π_j(Tr(B_jB_j*)^{N_0/2})^{1/N_0}, and Tr(B_jB_j*)^{N_0/2} = Z(1)·E Π_{(j',l)}F_{j,l}(σ∘r_{(j',l)}). Apply the same argument in direction 1 to each of these expectations. ∎

**B.3 One cell with prescribed boundary values.** Let E_Q be the set of edges of Q with an end in int Q. For ω ∈ 𝒮^{∂Q} let Z_Q(ω) = ∫Π_{e∈E_Q}w(σ_x,σ_y)Π_{x∈int Q}ν(dσ_x), σ = ω on ∂Q. Let 𝓕 be the set of real functions f ∈ C³([0,1]²) with ∂_μf = 0 where z_μ ∉ (1/10,9/10), μ = 1, 2, and ‖f‖ the C³ norm. For J ∈ su(2), |J| = 1, let (e^{fJ}ω)_x = e^{f(x/s)J}ω_x.

**Proposition B.3.** For all s >= 2, f ∈ 𝓕, J, ω ∈ 𝒮^{∂Q} and t ∈ R: (d²/dt²)Z_Q(e^{tfJ}ω) >= -C‖f‖²(1+b)²(log s)^{-1}Z_Q(e^{tfJ}ω).

*Proof.* (i) *Reduction.* Z_Q(gω) = Z_Q(ω) for constant g, so we may take J = J_3. Use the notation of A.3 for the graph (Q,E_Q), the pinned set ∂Q with the values e^{tfJ_3}ω, and L_e(A_e) in place of b_es_x·(e^{A_e}-1)s_y. (A.1) and Lemmas A.3 and A.4 hold with b in place of β, with the same proofs: these use only the invariance of ν and w, the bounds (W3) at A = 0, that the L_e are real, and the commutation relations.
Substitute σ_x → e^{τf(x/s)J_3}σ_x for x ∈ int Q. This gives Z_Q(e^{(t+τ)fJ_3}ω) = Z_Q(e^{tfJ_3}ω)𝖶(τhJ_3) with h_e = f(y/s)-f(x/s), e = (x,y) ∈ E_Q. So the second derivative is -R(h,h)Z_Q, and the claim is R(h,h) <= C‖f‖²(1+b)²/log s, for every choice of the boundary values. Let ‖f‖ = 1. Since R(h,h) <= b‖h‖² <= Cb, we may assume that s is larger than an absolute constant.
Let λ = log s. We construct a finite family (f_i) of functions vanishing on ∂Q for which 𝖰 := Σ_iS(f_i,f̄_i) (the function called Q in Lemma A.4) equals -iλh on E_Q, and apply Lemma A.4.
(ii) *Squares.* Let D = (0,s)². Whitney's decomposition (Stein, Singular Integrals, VI.1) gives closed squares q with disjoint interiors and union D, whose sides j_q are powers of 2, with dist(q,∂D) between 2^{1/2}j_q and Cj_q, and smooth θ_q >= 0 with Σ_qθ_q = 1 on D, supp θ_q ⊂ (9/8)q and |∂^aθ_q| <= C_aj_q^{-|a|}; (9/8)q is the concentric square with side (9/8)j_q.
The squares (3/2)q have a distance >= j_q from ∂D and bounded overlap; if two of them intersect, their sides differ at most by an absolute factor; at most Cs/j of the q have side j. Let χ_q be smooth, χ_q = 1 on (9/8)q, supp χ_q ⊂ (5/4)q, |∂^aχ_q| <= C_aj_q^{-|a|}. Only the squares with j_q >= 8 are used. For them put
φ_{q,m,±} = ½(χ_q ± θ_q·(∂_mf)(·/s)), m = 1, 2, so that φ_{q,m,+}² - φ_{q,m,-}² = θ_q·(∂_mf)(·/s) and |∂^aφ_{q,m,±}| <= Cj_q^{-|a|}, |a| <= 2.
(iii) *The family.* Let λ_q = j_qΣ_{1<=|p|<=j_q, p_1>0}|p|^{-3}sin(2πp_1/(16j_q)); by (iii) in the proof of Proposition A.5, λ_q >= ½log j_q >= c(1+log j_q). Put 𝖺_q = λj_q/(λ_qs), κ_p = 2πp/(16j_q), and for 1 <= |p| <= j_q, ±p_m > 0,
f_{q,m,±,p}(x) = 𝖺_q^{1/2}|p|^{-3/2}φ_{q,m,±}(x)e^{iκ_p·x}.
On e = (x,x+e_i) one has S(f,f̄)_e = -i𝖺_q|p|^{-3}φ(x)φ(x+e_i)sin(2πp_i/(16j_q)). For i ≠ m the sum over p is 0 by the symmetry p_i → -p_i. For i = m the sum over p and ± is -i(λ/s)[φ_{q,m,+}(x)φ_{q,m,+}(y)-φ_{q,m,-}(x)φ_{q,m,-}(y)], and by Taylor expansion at the midpoint z_e of e this is -i(λ/s)[θ_q(z_e)(∂_mf)(z_e/s)+O(j_q^{-2})]; it vanishes if e does not meet (5/4)q.
On the other hand h_e = s^{-1}(∂_mf)(z_e/s)+O(s^{-3}) for e in direction m. Let d_e = dist(z_e,∂D). If d_e is larger than an absolute constant, all squares near z_e have sides between cd_e and Cd_e and are used. So the sum over q, m, ±, p is -iλ(h-k) with |k_e| <= Cs^{-1}min(1,d_e^{-2}). If e has an end on ∂Q, then h_e = 0 because ∂_μf = 0 near the sides, and all f_{q,m,±,p} vanish at this end; so k_e = 0.
For every e = (x,y) with k_e ≠ 0, both ends are in int Q, and we add the function f_e = (λ|k_e|)^{1/2}(δ_x+i sgn(k_e)δ_y) to the family. S(f_e,f̄_e) is -iλk_e on e and 0 on all other edges. For the whole family 𝖰 = -iλh.
(iv) *Two sums.* At most Cs edges have d_e ∈ [d,d+1), so Σ_ek_e² <= C/s and Σ_e|k_e|d_e <= C(1+log s).
*‖T‖² <= Cλ for the T of Lemma A.4.* Let T_q be the part of T from the functions f_{q,·}, T_c the part from the f_e. As in (vi) in the proof of Proposition A.5, with N there replaced by j_q (the torus of side 16j_q contains a copy of (3/2)q), ‖T_q‖² <= C𝖺_q²(1+log j_q) <= Cλ²(j_q/s)²/(1+log j_q). T_q lives on edges that meet (5/4)q, so ‖Σ_qT_q‖² <= CΣ_q‖T_q‖² <= CΣ_j(s/j)λ²(j/s)²/(1+log j) <= Cλ²/log s = Cλ,
the sum running over the powers of two 8 <= j <= s. In the same way ‖T_c‖² <= CΣ_e(λ|k_e|)² <= Cλ²/s <= C.
*Σ_{i,j}R(S_{ij},S̄_{ij}) <= Cbλ.* By Step 2 in the proof of Lemma A.4 each term is at most b min(‖f_i‖_∞²‖df_j‖²,‖f_j‖_∞²‖df_i‖²), and it is 0 if no edge joins the supports. For f_i = f_{q,m,±,p}: ‖f_i‖_∞² <= C𝖺_q|p|^{-3}, ‖df_i‖² <= C𝖺_q|p|^{-1}. For f_e: ‖f_e‖_∞² = λ|k_e|, ‖df_e‖² <= Cλ|k_e|. Pairs from squares q, q' (equal or neighbours):
as in (v) in the proof of Proposition A.5 the sum over p, p' is at most C𝖺_q²(1+log j_q), and the sum over q was estimated above by Cλ. Pairs f_{q,m,±,p}, f_e: at most CΣ_eλ|k_e|·max_q𝖺_q, the maximum over the squares near e, where 𝖺_q <= Cλd_e/s; so at most Cλ²s^{-1}Σ_e|k_e|d_e <= C. Pairs f_e, f_{e'} (at distance <= 1): at most Cλ²Σ_ek_e² <= C.
Lemma A.4, with its last sum estimated in this way, gives λ²R(h,h) = R(𝖰,𝖰̄) <= C(1+b)²λ. ∎

*Consequence.* Let Z(t) = Z_Q(e^{tfJ}ω), v = Z'(0)/Z(0), δ = C‖f‖²(1+b)²/log s. As long as y(t) = cos(δ^{1/2}t)+vδ^{-1/2}sin(δ^{1/2}t) is positive on [0,t], Z(t) >= Z(0)y(t), because (Z'y-Zy')' = Z''y-Zy'' >= 0. In particular
(B.1) Z(K) >= ½vKZ(0) if v > 0, δK² <= 1/4; Z(1) >= (1-a-½δ)Z(0) if v >= -a, 0 <= a, a+½δ < 1.

**B.4 Most cells do not feel rotations.** *Profiles.* Fix a smooth non-decreasing η: [0,1] → [0,1] with η = 0 on [0,1/5], η = ½ on [2/5,3/5], η = 1 on [4/5,1] and η(1-t) = 1-η(t), and a smooth ψ̂: [0,1] → [0,1] with ψ̂ = 0 on [0,2/5] and on [9/10,1], ψ̂ = 1 on [3/5,4/5]. Put f̂ = 4π min(η,1-η), which is smooth.
- For β ∈ R^{{0,1}²} let θ_β(z) = Σ_Xβ_Xη_{X_1}(z_1)η_{X_2}(z_2), η_1 = η, η_0 = 1-η. On the edge of the unit square from X to X' = X+e_μ, θ_β = β_X+(β_{X'}-β_X)η(z_μ).
- For an edge ι of the unit square let τ be the coordinate along ι and n >= 0 the distance from ι. Put f_ι = f̂(τ)(1-η(n)), ψ_ι = ψ̂(τ)(1-η(n)). Let ϖ_ι be the function on the boundary of the unit square that is η(τ) on ι and 0 on the other edges; at the corner τ = 1 it jumps from 1 to 0, but e^{4πwϖ_ιJ_3} is continuous for w ∈ Z, since e^{4πJ_3} = 1.
All θ_β, f_ι, ψ_ι belong to 𝓕. On the boundary of the unit square, for w ∈ Z,
(B.2) e^{πψ_ιJ_1}e^{wf_ιJ_3}e^{-πψ_ιJ_1} = e^{4πwϖ_ιJ_3}.
Indeed on the other three edges both sides are 1. On ι: for τ <= 2/5, ψ̂ = 0 and f̂ = 4πη. For 2/5 <= τ <= 3/5, e^{wf̂J_3} = e^{2πwJ_3} = (-1)^w is central. For 3/5 <= τ <= 4/5, ψ̂ = 1 and the left side is e^{-wf̂J_3} = e^{-4πw(1-η)J_3} = e^{4πwηJ_3}. For τ >= 4/5, f̂ = 0 and η = 1.
Let 𝒫 be the set of the functions c = exp((θ_β+4πwϖ_ι)J_3), |β_X| <= 12π, w ∈ {-2,...,2}, ι an edge, on ∂Q (at x ∈ ∂Q take the value at x/s). 𝒫 is mapped to itself by the reflections of Q, because exp(4πwη(1-τ)J_3) = exp(-4πwη(τ)J_3).

*Good cells.* For ω ∈ 𝒮^{∂Q} let 𝒵(ω) = Z_Q(ω)Π_{e⊂∂Q}w(ω_x,ω_y)^{1/2}; by (W1) it is invariant under the reflections of Q. The law of σ|_Γ has the density ρ(ω) = Z(1)^{-1}Π_k𝒵(ω∘r_k) with respect to ν^{⊗Γ}. Call ω ∈ 𝒮^{∂Q} good if |log 𝒵(cω)-log 𝒵(ω)| <= ε for all c ∈ 𝒫, otherwise bad. (𝒫 is compact and 𝒵(cω) is continuous in (c,ω), so this is a closed set.) The cell C_k is good if σ∘r_k|_{∂Q} is good.

**Proposition B.4.** For all ε, ζ ∈ (0,1) there is a constant C_{ε,ζ} such that for s >= exp(C_{ε,ζ}b²), all even N_0, N_1 and all Λ' ⊂ Λ: P(C_k is bad for all k ∈ Λ') <= ζ^{|Λ'|}.

*Proof.* (1) *Elementary events.* For F ∈ 𝓕, |J| = 1 and ω ∈ 𝒮^{∂Q} let v(F,J;ω) = d/dt log Z_Q(e^{tFJ}ω) at t = 0. Let ℬ = {-24π,-12π,0,12π,24π}. For an edge ι, w ∈ {-2,...,2} and β ∈ ℬ^{{0,1}²} consider the four steps c^0 = 1, c^1 = e^{-πψ_ιJ_1}c^0, c^2 = e^{wf_ιJ_3}c^1, c^3 = e^{πψ_ιJ_1}c^2, c^4 = e^{θ_βJ_3}c^3. By (B.2), c^3 = e^{4πwϖ_ιJ_3} on ∂Q.
Write c^i = e^{F_iJ^{(i)}}c^{i-1} and G_i(ω) = Z_Q(c^iω)/Z_Q(ω). Let a, ε_1 > 0. The elementary events for ω are the following; every choice of a side, a sign, ι, w, β, i and one of the two alternatives in (E2) counts as one event.
(E1) ±Σ_{e⊂ι'}(dη)_eX_e(J_3) >= ε_1 for a side ι' of Q, where (dη)_e = η(y_μ/s)-η(x_μ/s) for e = (x,y) in direction μ;
(E2) G_{i-1}(ω) >= ½ and v(F_i,J^{(i)};c^{i-1}ω) <= -a; or G_i(ω) >= ½ and v(-F_i,J^{(i)};c^iω) <= -a; with i ∈ {1,...,4}.
Their number is an absolute constant.
(2) *If no elementary event occurs, then ω is good,* provided a = ε_1 = cε and (1+b)²/log s and b/s are at most cε. Let δ be the largest of the numbers δ in (B.1) for the profiles used here; δ <= C(1+b)²/log s. Put q = (1-a-½δ)^{-1}, so q⁴ <= 2. Then q^{-i} <= G_i(ω) <= q^i for i = 0,...,4. Indeed, let this be true for i-1. Then G_{i-1}(ω) >= ½, and since (E2) does not occur, v(F_i,J^{(i)};c^{i-1}ω) > -a.
By (B.1), G_i(ω) >= q^{-1}G_{i-1}(ω) >= q^{-i} >= ½. So also v(-F_i,J^{(i)};c^iω) > -a, and (B.1), used from c^iω back to c^{i-1}ω, gives G_{i-1}(ω) >= q^{-1}G_i(ω). Hence |log Z_Q(c^4ω)-log Z_Q(ω)| <= ε' := 4 log q <= 8a+4δ.
Fix ι, w and put Ẑ(β) = Z_Q(e^{θ_βJ_3}e^{4πwϖ_ιJ_3}ω)/Z_Q(ω), β ∈ R⁴. It lies in [e^{-ε'},e^{ε'}] at the points of ℬ⁴, and by Proposition B.3 its second derivative in every direction u satisfies ∂_u²Ẑ >= -δ'|u|²Ẑ with δ' <= C(1+b)²/log s. Let M be its maximum on the cube 𝒬 = [-24π,24π]⁴. There Ẑ+½δ'M|β|² is convex. So M <= e^{ε'}+Cδ'M (compare with the vertices of the cube of side 12π
that contains the maximum), and M <= e^{ε'}(1+2Cδ') as Cδ' <= ½, which holds if the c in the assumption of (2) is small. For |β_X| <= 12π choose β' ∈ ℬ⁴ with |β'_X| <= 12π and |β_X-β'_X| <= 6π; then β'' = 2β'-β ∈ 𝒬, and by convexity Ẑ(β) >= 2Ẑ(β')-Ẑ(β'')-Cδ'M >= 2e^{-ε'}-M-Cδ'M. So |log Ẑ(β)| <= C(ε'+δ').
For the edges in ∂Q and c = exp(ϑJ_3), ϑ = θ_β+4πwϖ_ι: on the side ι' the increment (dϑ)_e is a constant of modulus <= 32π times (dη)_e, up to a multiple of 4π at the corner, which does not matter. By (W3) |½Σ_{e⊂∂Q}L_e((dϑ)_eJ_3)| <= Cε_1+Cb/s. The two estimates together give |log 𝒵(cω)-log 𝒵(ω)| <= C(a+ε_1+δ+δ'+b/s) <= ε.
(3) *Reduction to the case that all cells are alike.* By Lemma B.2 with F_k the indicator of "bad" for k ∈ Λ' and 1 otherwise, the probability in the proposition is at most P(all cells are bad)^{|Λ'|/N}. If all cells are bad, one elementary event occurs in each cell. Sum over all assignments of elementary events to the cells and use Lemma B.2 again: P(all cells are bad)^{1/N} <= Σ_iP_i^{1/N}, where P_i is the probability that the elementary event number i occurs for σ∘r_k|_{∂Q} for all k ∈ Λ.
(4) *(E1).* A reflection changes the sign of X_e(J), because L_{(y,x)}(A) = L_{(x,y)}(-A). So the event (E1) with a fixed side and sign in all cells implies X(A) >= ε_1N for a field A_e = g_eJ_3 on the edges of Γ with |g_e| <= C/s, ‖A‖² <= CN/s. By Lemma B.1 its probability is at most exp(-κε_1N+Cbκ²N/s) for all κ > 0. With κ = cε_1s/b this gives P_i^{1/N} <= exp(-cε_1²s/b).
(5) *(E2).* Such an event says that G(ω) := Z_Q(cω)/Z_Q(ω) >= ½ and v(F,J;cω) <= -a, with c one of the c^i and F = ±F_{i'}. Let 𝒟 be the event that this holds for ω = σ∘r_k|_{∂Q} for all k ∈ Λ. Let K >= 1, δK² <= 1/4 and C_0bK² <= s with a large absolute constant C_0. By (B.1) for the profile -F, on 𝒟
Z_Q(e^{-KFJ}cω) >= ½aKZ_Q(cω) >= ¼aKZ_Q(ω) for ω = σ∘r_k|_{∂Q} and all k.
c' = e^{-KFJ}c is (the restriction to ∂Q of) a function on Q, a product of at most five factors e^{F'J'}, each with F' or F'/K in a fixed finite subset of 𝓕. So c'* is defined on 𝖳, (c'*σ)∘r_k = c'(σ∘r_k), and for an edge e = (x,y) one has (c'*_x)^{-1}c'*_y = e^{A_e} with |A_e| <= CK/s. Put A_e = 0 for the edges that are not in Γ. Then ‖A‖² <= CK²N/s, so b‖A‖²/2 <= N, and by (W1) and (W3) the product of the weights on the edges in Γ changes by the factor e^{H(A)} >= e^{X(A)-b‖A‖²/2}
when σ is replaced by c'*σ. So on 𝒟
ρ(c'*σ)/ρ(σ) >= (¼aK)^Ne^{X(A)-N}. The expectation of the left side is 1, as ν is invariant. Hence P(𝒟 and X(A) >= -N) <= (4e²/(aK))^N. By Lemma B.1, P(X(A) < -N) <= exp(-κN+½bκ²‖A‖²) <= exp(-csN/(bK²)) for κ = cs/(bK²). So P_i^{1/N} <= C/(aK)+exp(-cs/(bK²)).
(6) *Choice of the constants.* Put a = ε_1 = cε as in (2). By (4) and (5), Σ_iP_i^{1/N} <= C(e^{-cε²s/b}+1/(εK)+e^{-cs/(bK²)}). First choose K = C'/(εζ), then s so large that δK² <= 1/4, that the exponentials are small and that (2) applies. The first condition reads log s >= C(1+b)²K²; it is the strongest one, and since b >= 1 it holds for s >= exp(C_{ε,ζ}b²). ∎

**B.5 Orientation variables; proof of Theorem B.** Let V = sZ_{N_0}×sZ_{N_1} ⊂ 𝖳 be the set of coarse vertices, 𝕋 = R/4πZ, ℓ: 𝕋 → [-2π,2π) the choice of a representative, and dα the uniform probability measure on α = (α_X) ∈ 𝕋^V. Define Φ_α: Γ → SU(2) by
Φ_α(X+te_μ) = exp([α_X+η(t/s)ℓ(α_{X+se_μ}-α_X)]J_3), X ∈ V, μ = 0, 1, 0 <= t <= s.
At the vertices Φ_α(X) = e^{α_XJ_3}, so this is well defined. On the side between two neighbouring vertices X, X' it depends only on α_X, α_{X'}, and if both are shifted by the same κ ∈ 𝕋, it is multiplied by e^{κJ_3}.

(B.3) For all α, α' and k the function (Φ_{α'}Φ_α^{-1})∘r_k|_{∂Q} belongs to 𝒫.

Indeed, since 𝒫 is invariant under reflections, we may use the coordinates x = sk+z on C_k. Let X_1 = sk, X_2 = X_1+se_0, X_4 = X_1+se_1, X_3 = X_2+se_1. Choose lifts of α': β'_1 ∈ [0,4π), β'_2 = β'_1+ℓ(α'_{X_2}-α'_{X_1}), β'_4 = β'_1+ℓ(α'_{X_4}-α'_{X_1}), β'_3 = β'_2+ℓ(α'_{X_3}-α'_{X_2}). On the three sides used here Φ_{α'} = e^{θ_{β'}J_3}. On the side ι from X_4 to X_3,
ℓ(α'_{X_3}-α'_{X_4}) = β'_3-β'_4-4πw' with w' ∈ Z. So 4πw' is a sum of four terms ±ℓ(·), two with each sign, and as ℓ takes its values in [-2π,2π), |4πw'| < 8π, |w'| <= 1. So Φ_{α'} = exp((θ_{β'}-4πw'ϖ_ι)J_3) on ∂C_k. The same for α with β, w. All these rotations have the same axis, so the quotient is exp((θ_{β'-β}-4π(w'-w)ϖ_ι)J_3), and |β'_X-β_X| <= 12π, |w'-w| <= 2.

*Expansion.* For fixed α the map ω → Φ_αω preserves ν^{⊗Γ}. So for bounded F on 𝒮^Γ, E F(σ|_Γ) = ∫dα∫ν^{⊗Γ}(dω)ρ(Φ_αω)F(Φ_αω). Let u_k(α,ω) = 𝒵((Φ_αω)∘r_k), which depends on α only through the four corners of C_k, and m_k(ω) = inf_αu_k(α,ω) > 0 (𝒵 is continuous and positive on a compact space; the infimum over the α with rational α_X/π is the same, because ℓ is continuous from the right and the four differences that enter can be approached from the right at the same time; so m_k is measurable).
Expand Π_ku_k = Π_k(m_k+(u_k-m_k)) = Σ_{S⊂Λ}Π_{k∉S}m_kΠ_{k∈S}(u_k-m_k). All terms are >= 0. For S ⊂ Λ let ~ be the smallest equivalence relation on V for which the four corners of C_k are equivalent, for each k ∈ S.
Let O, O' be bounded functions on 𝒮^Γ and 𝒱, 𝒱' ⊂ V, such that O(Φ_αω) depends on α only through the α_X with X ∈ 𝒱, and O'(Φ_αω) only through the α_X with X ∈ 𝒱'. Let O have the charge M ∈ Z∖{0}, that is O(e^{κJ_3}ω) = e^{iMκ/2}O(ω). If in the term S no vertex in 𝒱 is equivalent to a vertex in 𝒱', then this term contributes 0 to E OO': shift α_X by κ for all X that are equivalent to a vertex in 𝒱. For k ∈ S all or none of the corners of C_k are shifted, so u_k-m_k does not change (𝒵 is invariant under constant rotations);
the m_k do not depend on α; O(Φ_αω) gets the factor e^{iMκ/2}; O'(Φ_αω) does not change. Average over κ.
Let 𝐏 be the joint law of (α,ω,S) with (α,ω) distributed with the density ρ(Φ_αω) and, given (α,ω), the events k ∈ S independent with the probabilities 1-m_k/u_k. The last paragraph says |E OO'| <= ‖O‖_∞‖O'‖_∞𝐏(some vertex in 𝒱 is equivalent to some vertex in 𝒱').
Take ε = ζ = 1/64 and any integer s allowed in Proposition B.4, that is s >= exp(Cb²). Under 𝐏 the configuration ω' = Φ_αω has the law of σ|_Γ. If C_k is good for ω', then u_k(α',ω) = 𝒵([(Φ_{α'}Φ_α^{-1})∘r_k](ω'∘r_k)) >= e^{-ε}u_k(α,ω) for all α' by (B.3), so 1-m_k/u_k <= ε. Hence for distinct k_1,...,k_l,
𝐏(k_1,...,k_l ∈ S) <= E Π_i(ε+1{C_{k_i} is bad}) <= Σ_{Λ'⊂{k_1,...,k_l}}ε^{l-|Λ'|}ζ^{|Λ'|} = (ε+ζ)^l = 32^{-l}.
If two different vertices X, X' are equivalent, there are distinct k_1,...,k_l ∈ S, l >= 1, such that X is a corner of C_{k_1}, X' is a corner of C_{k_l} and successive cells have a common corner. Then |X-X'| <= ls in the maximum distance on 𝖳. A vertex lies in 4 cells, and a cell has 8 neighbours. So for X ∈ V and j >= 1
(B.4) 𝐏(X is equivalent to some vertex at a distance >= js) <= Σ_{l>=j}4·8^{l-1}·32^{-l} <= 4^{-j}.

*Proof of Theorem B (ii).* By translation invariance let x = 0 ∈ V. If |x'| <= s the right side is at least ‖O‖_∞‖O'‖_∞. Let |x'| > s and x' ∈ C_{k'}. Given σ|_Γ, the spins in the interiors of different cells are independent. So E[O'(σ_{x'}) | σ|_Γ] is a function of the spins on r_{k'}(∂Q), bounded by ‖O'‖_∞. In the above take 𝒱 = {0} and for 𝒱' the corners of C_{k'}. Their distance from 0 is at least |x'|-s, hence at least js with j = ⌈|x'|/s⌉-1 >= 1. By (B.4), |E O(σ_0)O'(σ_{x'})| <= 4^{-j}‖O‖_∞‖O'‖_∞ <= 4·4^{-|x'|/s}‖O‖_∞‖O'‖_∞.

*Proof of Theorem B (i).* Let 𝓛_j = {x_0 = sj}, O a bounded function on 𝒮^{𝓛_0} with charge M ≠ 0, and O' a bounded function on 𝒮^{𝓛_j}, 0 < j < N_0. Take 𝒱 = V∩𝓛_0, which has N_1 elements, and 𝒱' = V∩𝓛_j. By (B.4), |E OO'| <= N_14^{-j'}‖O‖_∞‖O'‖_∞, j' = min(j,N_0-j).
t is trace class, t >= 0, and has a continuous strictly positive kernel. So λ_0 is simple with a continuous eigenfunction Ω > 0, ‖Ω‖ = 1, which is invariant under the simultaneous rotations. Use the last bound with Ō (of charge -M) on 𝓛_0 and with O on 𝓛_j, keep j and let N_0 → ∞: <OΩ,(t/λ_0)^{sj}OΩ> <= N_14^{-j}‖O‖_∞² for all j >= 1.
So the spectral measure of OΩ for t/λ_0 lives on [0,4^{-1/s}]. The functions OΩ are dense in the space of functions with charge M: if ψ has charge M, choose a version with ψ(e^{κJ_3}ω) = e^{iMκ/2}ψ(ω) for all κ and ω (the average (4π)^{-1}∫e^{-iMκ/2}ψ(e^{κJ_3}ω)dκ where it converges absolutely, 0 elsewhere); then O_n = Ω^{-1}ψ1{|ψ| <= nΩ} has charge M too, and O_nΩ → ψ. So ‖tψ‖ <= 4^{-1/s}λ_0‖ψ‖ for ψ of charge M ≠ 0. t commutes with the unitary representation of SU(2) by simultaneous rotations. On the isotypic component of spin j, C^{2j+1}⊗𝓜, it has the form 1⊗t'.
For j > 0 a vector v⊗ξ with v of highest weight has charge ±2j ≠ 0, so ‖t'‖ <= 4^{-1/s}λ_0. The orthogonal complement of the invariant functions is the sum of the components with j > 0. ∎

**B.6 Proof of Theorem 4.** Fix y ∈ Y. Let 𝒮 = G^{links of Y} with the measure ν, and let g ∈ SU(2) act by U_ℓ → gU_ℓ for the links ℓ = (y,i), U_ℓ → U_ℓg^{-1} for the links ℓ = (y-e_i,i), and trivially on the others; no link has both ends at y, because M_i >= 2. Let w(U,U') = Π_ℓw_{β_M}(U'_ℓU_ℓ^{-1}). (W1) is clear, since w_{β_M} is a class function with w_{β_M}(U) = w_{β_M}(U^{-1}), and (W2) holds because w_{β_M} is a positive definite function (2.1).
(W3): w_{β_M}(e^AU'_ℓU_ℓ^{-1}) for ℓ = (y,i) and w_{β_M}(U'_ℓe^{-A}U_ℓ^{-1}) for ℓ = (y-e_i,i) give L(A) = β_MΣ_{ℓ∋y}½tr((e^A-1)𝒱_ℓ) with 𝒱_ℓ = U'_ℓU_ℓ^{-1} ∈ SU(2) in the first case and 𝒱_ℓ = (U_ℓ^{-1}U'_ℓ)^{-1} in the second (tr V^{-1} = tr V on SU(2)). There are 2𝖽 terms, and |J_k| = 1 means the operator norm ½. So (W3) holds with b = max(1,𝖽β_M), whatever ν and Y are.
(a) For ν = the measure of Theorem 2, t is unitarily equivalent to the operator e^{-V/2}Ke^{-V/2} of 2.1. Let 𝖯_y be the projection onto the functions invariant under the rotations at y. The 𝖯_y commute with each other and with t. A vector orthogonal to the range of Π_y𝖯_y is a sum of orthogonal vectors ψ_𝒜, ∅ ≠ 𝒜 ⊂ Y, with 𝖯_yψ_𝒜 = 0 for y ∈ 𝒜 and 𝖯_yψ_𝒜 = ψ_𝒜 otherwise.
t respects this decomposition. Use Theorem B (i) with some y ∈ 𝒜 for each ψ_𝒜. The model is symmetric in the directions 0 and 1.
(b) ½tr 𝖫(x)𝖫(x')^{-1} = ½Σ_{m,m'=1,2}𝖫_{mm'}(x)𝖫̄_{mm'}(x'), x' = x+Te_0. 𝖫_{mm'}(x) is a function of the spin (U_ℓ(x))_ℓ, and it is multiplied by e^{∓iκ/2} when e^{κJ_3} acts at y (R < M_i, so only the first link of the line contains y). Its modulus is at most 1. The distance of x and x' is T, because T <= n_0/2. So Theorem B (ii) bounds each of the four terms by ½·4·4^{-T/s}. ∎

**B.7 Remarks.** *(U(1).)* For U(1) the first step that fails is Proposition B.3, through Lemma A.4 (one axis, no commutator). The removal of the windings by (B.2) has no analogue either, because it needs a second axis. The conclusion is false: for β_T = 0 and large β_M the model consists of XY models with a power law (Section 8), and the charged states have no gap.

*(What the general form covers.)* Theorem B applies to nearest neighbour models on tori with a weight w that is the same on all edges and satisfies (W1) - (W3) for a non-trivial action of SU(2). Examples are the O(n) models with n >= 3, the RP^{n-1} models, n >= 3, with weight exp(β(q_x·q_y)²), and the principal chiral models of any compact simple group (restrict the action to one SU(2) subgroup; it acts non-trivially in every non-trivial irreducible representation).
It says nothing on observables invariant under this SU(2), for example the pseudoscalar det(q_x,q_y,q_z) in the O(3) model. An abelian identity component is not enough (the XY model has the non-abelian symmetry group O(2)).

*(Earlier work.)* All these examples are covered by Liu's theorem, see the beginning of the appendix. For the O(n) models exponential decay was proved first by OpenAI (23 September 2026) and in another way by Ding, Huang and Yang (arXiv:2611.04908). For RP² M. Oshikawa (arXiv:2610.41256, 30 October 2026, with a Lean verification) proves the bound exp(-c log²r) at every temperature. Orientation variables on a coarse grid are also used in [OA], Section 3.10.
I have not seen elsewhere the short proof of Proposition B.3 for a square with one connected pinned boundary, its use with the chessboard estimate in step (5) of Proposition B.4, and the expansion with positive terms.

*(Invariant states.)* No argument that uses only (W1) - (W3) can control them. Van Enter and Shlosman (Phys. Rev. Lett. 89 (2002) 285702, arXiv:cond-mat/0205455) prove for the two-dimensional XY model with the weight exp(β((1+cos(φ_x-φ_y))/2)^p), p large, that at some β two different Gibbs states coexist; they differ in the probability that a bond is ordered, which is an invariant observable. They write that the extension to n components is immediate.
For n >= 3 and an integer p the weight exp(β((1+q_x·q_y)/2)^p) satisfies (W1) - (W3) (with b of order βp²), so the charged correlations decay exponentially at every β, also at such a transition. So for the invariant states one has to use more about the Wilson weight. At β_T = 0 this is Lemma A.2; I know of no substitute for β_T > 0, and I cannot exclude that there are first order transitions on the face at some β_T.

*(Expected.)* For β_T = ∞ and d = 4 the one-loop flow gives a gap for all states at every β_M, of order e^{-11β_M} and nearly independent of the size of Y (ARGUED, see Section 18). The lower bound proved here for the charged states is of order exp(-C(1+β_M)²); Liu's theorem gives e^{-4πβ_M(1+o(1))} for the correlation functions.


**B.8 Frozen surfaces in the theory with arbitrary couplings.** The proof of Theorem B allows further variables on which the rotations do not act, if the joint law is symmetric under the reflections in both directions and the operator between two slices is still >= 0. (For a fixed background Lemma B.1 is false.) This gives a statement on the lattice gauge theory of Section 0 at arbitrary couplings, for example the isotropic one. It is again a statement on static charges only.

**Theorem 5.** Let d = 3 or 4, β_M > 0, and let β_L, β_T ∈ [0,∞) be arbitrary (for example β_L = β_M = β_T). Let Y be a transverse torus with all M_i >= 2 and ∅ ≠ Y_0 ⊂ Y. Consider the theory of Section 0 on Z_{n_0}×Z_{n_1}×Y in which the links U_0(x,y), U_1(x,y) with y ∈ Y_0 are set to 1, for all x ∈ Z_{n_0}×Z_{n_1}. Let s >= exp(C(1+β_M)²) be an integer as in Theorem 4.
(a) Let n_1 ∈ 2sN. The partition function is Tr T^{n_0}, where T is the transfer operator in direction 0 as in 1.1, on the functions of the variables U_1(x_1,y), y ∉ Y_0, and U_i(x_1,y), y ∈ Y, that are invariant under the gauge rotations at the sites (x_1,y) with y ∉ Y_0. If ψ is orthogonal to all functions that are also invariant under the rotations by g ∈ G^{Y_0} (by g_y at (x_1,y), y ∈ Y_0, the same for all x_1), then ‖Tψ‖ <= 4^{-1/s}λ_0‖ψ‖.
(b) Let n_0, n_1 ∈ 2sN, 0 <= t_0 <= n_0/2, 1 <= R < M_i, and let y and y+Re_i be in Y_0. Then the Wilson loop with the corners x, x+t_0e_0 over y and over y+Re_i satisfies |<½tr 𝖫(x)𝖫(x+t_0e_0)^{-1}>| <= 8·4^{-t_0/s}, with 𝖫 as in Theorem 4.

*Proof.* Fix y ∈ Y_0. The spins are σ_x = (U_ℓ(x))_{ℓ∋y} ∈ 𝒮 := G^{2𝖽}, with the action of SU(2) from B.6. The background 𝐮 consists of all other variables: U_ℓ(x) with ℓ ∌ y, and U_0(x,y'), U_1(x,y') with y' ∉ Y_0. The total weight is
W_0(𝐮)·Π_ew_e(σ_x,σ_{x+e_μ};𝐮)·Π_xν_x^𝐮(dσ_x), e = (x,x+e_μ).
Here w_e is the product of the factors w_{β_M} of the 2𝖽 mixed plaquettes over e and the links ℓ ∋ y; ν_x^𝐮 is Haar measure on 𝒮 times the factors w_{β_T} of the transverse plaquettes at x that contain a link ℓ ∋ y (d = 4); W_0(𝐮) is the product of all other factors.
Since U_μ(x,y) = 1, w_e(gσ,gσ';𝐮) = w_e(σ,σ';𝐮), and ν_x^𝐮 is invariant. For ℓ = (y,i) the plaquette contributes β_M·½tr(e^A𝒱) to log w_e(σ_x,e^Aσ_{x+e_μ};𝐮), with 𝒱 = U_ℓ(x+e_μ)U_μ(x,y+e_i)^{-1}U_ℓ(x)^{-1} ∈ G, and similarly for ℓ = (y-e_i,i), as in B.6. So (W3) holds for all w_e(·,·;𝐮) with b = max(1,𝖽β_M).
For fixed 𝐮 this is a model as in Theorem B, with weights that depend on the edge. But (W1) and (W2) do not hold for fixed 𝐮. In place of (W1) there is a rule for the reflections θ of 𝖳: if θ also acts on the background, by U_ℓ(x) → U_ℓ(θx) and, for the links in the longitudinal directions, by moving them and inverting those whose orientation is reversed, then
(W1') w_e(σ,σ';𝐮) = w_{θe}(σ',σ;θ𝐮) if θ reverses e, w_e(σ,σ';𝐮) = w_{θe}(σ,σ';θ𝐮) if not, and W_0(θ𝐮) = W_0(𝐮), ν_{θx}^{θ𝐮} = ν_x^𝐮,
because the w_β are class functions with w_β(U) = w_β(U^{-1}). (W1') replaces (W1) at three places: in Lemma B.2 (the kernel of the reflected strip is the adjoint one), for the invariance of the cell function 𝒵 under reflections, and in step (4) of B.4 (X_e(J) changes its sign). (W2) is replaced by 𝒦' >= 0 in item 1.
E and P now refer to the joint law of (σ,𝐮). We go through the proof.
1. *Lemma B.1* holds for u = (u_e) and A = (A_e) that do not depend on 𝐮. In direction 0 one has Z(u) = Tr Π_j𝒱_j𝒦'R(c_j) with 𝒦' = P'𝒦. Here 𝒦 is convolution with w_{β_M} in all U_ℓ(x_1) and with w_{β_L} in all U_1(x_1,y'), y' ∉ Y_0; P' is the projection onto the functions invariant under the gauge rotations at the sites (x_1,y'), y' ∉ Y_0, and comes from the integration over the U_0(x,y'); R(c_j) rotates at the sites (x_1,y).
These operators commute, and 𝒦' >= 0 is trace class. The rest of the proof is unchanged, also in direction 1.
2. *Lemma B.2* holds for bounded measurable functions F_k >= 0 of all variables over the closed cell, that is of σ_x and of 𝐮 at the sites x and edges of C_k. The total weight is invariant under the reflections by (W1'). In the proof B_j acts on functions of the variables over a line {x_0 = const}, and all factors that contain only such variables are split into square roots.
3. *Cells.* Let Z_Q(ω;𝐮) = ∫Π_{e∈E_Q}w_e(σ_x,σ_y;𝐮)Π_{x∈int Q}ν_x^𝐮(dσ_x) with σ = ω on ∂Q, and 𝒵(ω;𝐮) = Z_Q(ω;𝐮)Π_{e⊂∂Q}w_e(ω_x,ω_y;𝐮)^{1/2}. Given 𝐮, σ|_Γ has a density ρ(ω|𝐮) relative to Π_{x∈Γ}ν_x^𝐮 that is proportional to the product of the numbers 𝒵 of the cells. Proposition B.3 and (B.1) hold for every 𝐮 with the same constants, because Lemmas A.3 and A.4 use only the invariance and the bounds (W3).
4. *Proposition B.4.* "Good" and the events (E1), (E2) are now properties of the pair (ω,𝐮) over the cell. Step (2) is a statement for fixed 𝐮. Steps (3), (4) use Lemmas B.2, B.1 in the present form. In step (5) c'* does not depend on 𝐮, and for every 𝐮 the integral of ρ(c'*ω|𝐮) is 1. So E[ρ(c'*σ|𝐮)/ρ(σ|𝐮)] = 1, and the rest is unchanged. The constants, and so the condition on s, are the same.
5. *B.5.* All formulas hold for fixed 𝐮; then one integrates over the law of 𝐮, and 𝐏 becomes a joint law of (𝐮,α,ω,S). The functions O, O' may depend on 𝐮. For the second one, given 𝐮 and σ|_Γ, the spins in the interiors of different cells are independent.
For (b) use (ii) with O = 𝖫_{mm'}(x), O' = 𝖫̄_{mm'}(x+t_0e_0) as in B.6. For (a) take for O, O' bounded functions of the variables over the lines that are invariant under the gauge rotations at the sites over y' ∉ Y_0. Then E OO' = Tr(T^{n_0-sj}OT^{sj}O')/Tr T^{n_0}, T has a simple largest eigenvalue with an eigenfunction Ω > 0, and the proof of (i) applies.
This gives the bound for all ψ orthogonal to the functions invariant under the rotations at the chosen y. Combine the different y ∈ Y_0 as in B.6 (a). ∎

*What it means and what it does not mean.* For d = 3 the frozen links lie in a plane, a wall with Dirichlet conditions; SU(2) acts there as a global symmetry. (There are even two such symmetries, because without transverse plaquettes U_2(x,y) → gU_2(x,y) and U_2(x,y-e_2) → U_2(x,y-e_2)g^{-1} are separate symmetries of the weight. The same proof with one link as the spin applies to each of them.) For d = 4 and Y_0 = {y} they lie on a straight line in space, for all times: a wire on which colour can move freely. Theorem 5 says that in the SU(2) theory at every coupling, isotropic and weak couplings included, charge on the wall or on the wire costs an energy that stays above (log 4)/s as the volume grows (through sides n_1 ∈ 2sN). For U(1) the proof fails at Lemma A.4, as before. (For U(1) and a single frozen site (a) is empty: a constant rotation at y is undone by gauge rotations at the other sites. For the same reason, applied to the rotation by -1, (a) with a single frozen site is a statement on integer spins only. For U(1) and two neighbouring frozen sites y, y+e_i it is false at large β_M: by Ginibre's inequality the correlation <cos(θ_x-θ_{x'})> of the link U_{(y,i)} = e^{iθ} is at least that of the XY model with coupling β_M, which has a lower bound by a power of the distance (Fröhlich-Spencer).)
The statement is not at a fixed physical size (s is much larger than the correlation length expected in the isotropic theory at large β), and it says nothing on gauge invariant states without charge. It does not show confinement either. The proof does not use d <= 4: it is the same for every d >= 3 (with 𝖽 = d-2 and Wilson weights on all transverse planes), also for d = 5, where a massless phase is expected at weak coupling. In d = 4 I expect (ARGUED, Section 18) that the energy comes from the running of the coupling along the wire, at a length where the bulk is still weakly coupled.
For the correlation functions in (b) one can also use Liu's theorem, which allows additional variables; for t_0 <= min(n_0,n_1)/3 it gives log s <= 2π𝖽β_M + o(β_M).

**Corollary (d = 3: the vacuum functional at zero field).** Let d = 3, β_M > 0, β_L ∈ [0,∞), n_0, n_1 ∈ 2sN with s as above, and M_2 >= 2. For a = (a_e), a_e ∈ SU(2), e an edge of 𝖳 = Z_{n_0}×Z_{n_1}, let Z(a) be the partition function of the theory with the links U_0, U_1 over one site y set to a. It is the kernel at (a,a) of the M_2-th power of the transfer operator T_2 of 1.1, so Z(a)/Z(1) → (Ω(a)/Ω(1))² as M_2 → ∞, where Ω > 0 is the vacuum of T_2, a function of the gauge field a on the plane.
Then for all edges e, e' that do not belong to a common plaquette and all B, B' ∈ su(2)

(B.5) |∂²log Z(a)/∂A_e[B]∂A_{e'}[B'] at A = 0| <= C(1+β_M)²4^{-|e-e'|/s}|B||B'|, a_e = e^{A_e},

and the same for 2 log Ω. Here |e-e'| is the distance of the starting points of the edges. For three different edges, not all in one plaquette, the mixed third derivative at A = 0 is at most C(1+β_M)³4^{-D/s}|B||B'||B''|, where D is the maximum over the three edges of the distance to the nearer one of the other two; if two of the three edges coincide, it is 0.

*Proof.* Let X_e(B) = DL_e(0)[B], L_e(A) = log w_e(σ_x,e^Aσ_{x+e_μ};𝐮) - log w_e(σ_x,σ_{x+e_μ};𝐮). If U_μ(x,y) = a_e, the weight on e is w_e(σ_x,a_eσ_{x+e_μ};𝐮). The plaquettes in the plane over y contribute to log Z(a) a sum of functions of the a_e of one plaquette, which drops out of (B.5). So the mixed derivative is E X_e(B)X_{e'}(B') - E X_e(B)E X_{e'}(B').
E is invariant under the rotations by g at y, and these turn X_e(B) into X_e(g^{-1}Bg) for all e at the same time. So E X_e(B) = 0, and E X_e(J_a)X_{e'}(J_b) = cδ_{ab} with c = ½E X_e(J_+)X_{e'}(J_-), J_± = J_1±iJ_2. The function X_e(J_+) has a charge M = ±2 and modulus at most 2b, b = max(1,β_M).
Choose the coarse grid such that e = (X,X+e_μ) with X ∈ V. Then X_e(J_+)(Φ_αω) depends on α only through α_X and α_{X+se_μ}. Let e' lie in the closed cell C_{k'}. The conditional expectation of X_{e'}(J_-), given 𝐮 and σ|_Γ, depends on α only through the corners of C_{k'}. The distance between one of the two vertices and one of these corners is at least |e-e'|-3s. By (B.4), |c| <= ½(2b)²·2·4^{4-|e-e'|/s}.
*Third order.* For different edges the derivative is E X_e(B)X_{e'}(B')X_{e''}(B''), as E X = 0. By the invariance E X_e(J_a)X_{e'}(J_b)X_{e''}(J_c) = tε_{abc}, and |t| = ½|E X_e(J_+)X_{e'}(J_-)X_{e''}(J_3)|. Let e be the edge that realizes D and use the last argument with O = X_e(J_+) and O' = X_{e'}(J_-)X_{e''}(J_3), a function of the spins and of 𝐮 over two closed cells. If two edges coincide, the derivative is a trilinear form in (B,B',B'') that is invariant and symmetric in two arguments; a multiple of ε_{abc} with this symmetry is 0.
*The limit.* Let k_a = T_2(·,a). Then Z(a) = <k_a,T_2^{M_2-2}k_a>, a ↦ k_a ∈ L² is infinitely differentiable, λΩ(a) = <k_a,Ω> with λ the top eigenvalue of T_2, and (T_2/λ)^{M_2-2} → |Ω><Ω| in norm. So λ^{-M_2}Z(a) and its derivatives converge to Ω(a)² and its derivatives, and the bounds pass to 2 log Ω. ∎

*Remark.* Ω is the vacuum wave functional of the three-dimensional theory with direction 2 as time. The Corollary says that to third order at zero field its logarithm is exponentially local, at every coupling, the isotropic ones included, and uniformly in the volume. For free gluons the kernel falls like a power. That the vacuum functional is local at large distances is the assumption behind the "dimensional reduction" argument for the area law in 2+1 dimensions (Greensite 1979; see the review arXiv:1503.01296).
But the argument needs it for typical fields, and at the physical scale. The Corollary gives neither. From the fourth order on the derivatives at zero field contain correlations of neutral pairs, for example of X_e(B)² and X_{e'}(B)², and are not controlled.


**B.9 Flat fields, and a bound on the trace.** The expansion of B.5 gives more than the decay of correlations. It controls all states with static charges at the same time.

**Proposition B.5.** Let the assumptions of Theorem 5 hold, n_0, n_1 ∈ 2sN, N = n_0n_1/s², m = min(n_0,n_1)/s and y ∈ Y_0. For a field a = (a_e), a_e ∈ SU(2), on the edges of 𝖳 = Z_{n_0}×Z_{n_1} let Z_y(a) be the partition function in which the links U_0, U_1 over y are set to a and those over the other sites of Y_0 to 1. Then Z_y(a) <= Z_y(1) for every a. If a is flat, that is if its product around every plaquette of 𝖳 is 1, then

(B.6) Z_y(a) >= (1 - (N/6)4^{-m})Z_y(1).

*Proof.* The weight on e is w_e(σ_x,a_eσ_{x+e_μ};𝐮), as in the proof of (B.5), and the plaquettes in the plane over y contribute factors w_{β_L} <= 1, which are 1 if a is flat. So the first claim is Lemma B.1. Let a be flat.
(1) *Reduction.* Z_y(a) does not change if a_e is replaced by c_xa_ec_{x+e_μ}^{-1}, because the ν_x^𝐮 and the w_e are invariant. So we may assume that a_e = 1 except on the edges from x_μ = n_μ-1 to x_μ = 0, where a_e = g_μ, with g_0g_1 = g_1g_0; after a common conjugation g_μ = e^{θ_μJ_3}.
Then Z_y(a) is the integral of the original weight over the configurations on the covering Z² of 𝖳 with σ_{x+n_μe_μ} = e^{θ_μJ_3}σ_x. (𝐮 is periodic, and the weights on the edges are periodic because of the invariance.)
(2) *Expansion.* For α ∈ 𝕋^V let α̂ be the function on sZ² with α̂ = α on V, understood as the set of vertices with 0 <= X_μ < n_μ, and α̂_{X+n_μe_μ} = α̂_X+θ_μ. Define Φ_α̂ on the lines of the covering by the formula of B.5. Then Φ_α̂(x+n_μe_μ) = e^{θ_μJ_3}Φ_α̂(x). Hence for periodic ω the configuration Φ_α̂ω has the periodicity required in (1), and
Z_y(a) = ∫W_0(𝐮)d𝐮∫dα∫Π_{x∈Γ}ν_x^𝐮(dω_x)Π_ku_k^θ, u_k^θ = 𝒵((Φ_α̂ω)∘r_k̂) (the argument 𝐮 is not written), with any lift k̂ of the cell k; N_0, N_1 are even, so the reflections in r_k are periodic, and by invariance the choice of the lift does not matter. u_k^θ is the same function of the four values of α̂ at the corners of k̂ as u_k is of the values of α at the corners of k. So it has the same infimum m_k, and
Π_ku_k^θ = Σ_{S⊂Λ}Π_{k∉S}m_kΠ_{k∈S}(u_k^θ-m_k) with terms >= 0.
(3) *Sets without winding.* Let Ŝ be the set of all lifts of the cells in S. Say that S winds if Ŝ contains cells k̂_1,...,k̂_{l+1}, successive ones with a common corner, such that k̂_{l+1} is a translate of k̂_1 by (p_0n_0,p_1n_1) ≠ 0. Suppose that S does not wind. Let K̂ be a connected component of Ŝ (connected through common corners). Different cells of K̂, and different corners of cells of K̂, project to different cells and vertices of 𝖳: if k̂ ∈ K̂ and its translate by p ≠ 0 are both in K̂, then S winds; and if X̂ is a corner of k̂ ∈ K̂ and its translate X̂' a corner of k̂' ∈ K̂, then k̂' and the translate of k̂ have the corner X̂' in common, and S winds again.
So every corner X of a cell in the projection of K̂ has exactly one lift X+(q_0n_0,q_1n_1) that is a corner of a cell in K̂; put q(X) = (q_0,q_1). These q(X) can be chosen for one component above every class of cells of S, and the vertices of different classes are different. Substitute α_X → α_X-q_0(X)θ_0-q_1(X)θ_1. Then the u_k^θ, k ∈ S, become the u_k, the m_k do not change, and dα is invariant. So the terms of S in Z_y(a) and in Z_y(1) are equal.
(4) *Sets with winding.* By (2) and (3), Z_y(a) >= Z_y(1)𝐏(S does not wind). If S winds, take a sequence k̂_1,...,k̂_{l+1} as in (3) with the smallest possible l. Then k̂_1,...,k̂_l project to different cells k_1,...,k_l ∈ S, since otherwise a shorter sequence would exist. One step changes each coordinate of the cell by at most 1, so l >= m. By the bound 𝐏(k_1,...,k_l ∈ S) <= 32^{-l} of B.5,
𝐏(S winds) <= Σ_{l>=m}N8^{l-1}32^{-l} = (N/6)4^{-m}. ∎

*Consequence 1 (trace).* Tr T^{n_0} restricted to the orthogonal complement of the functions invariant under G^{Y_0} is at most |Y_0|(N/6)4^{-m}Tr T^{n_0}. Indeed let 𝖯_y be the projection onto the functions invariant under the rotations at y. The 𝖯_y commute with each other and with T, so 1-Π_y𝖯_y <= Σ_y(1-𝖯_y), and Tr T^{n_0}(1-𝖯_y) = Z_y(1)-∫Z_y(a^{(g)})dg, where a^{(g)} is g on the edges in direction 0 from x_0 = n_0-1 to 0 and 1 elsewhere, a flat field.
The same proof applies to the model of Theorem 4 with every ν, with Y in place of Y_0. So on the face β_L = ∞, for every β_T, all states with static charges together contribute at most the fraction |Y|(N/6)4^{-m} to the partition function. In boxes with 4^m much larger than N|Y| the box test of Theorem 1 is there a test on the gauge invariant states alone.

*Consequence 2 (the vacuum functional in three dimensions).* Let d = 3, Y_0 = {y}, and let Ω be the vacuum of T_2 as in the Corollary of B.8. Let M_2 → ∞. Then Ω(a) <= Ω(1) for every a, and Ω(a)² >= (1-(N/6)4^{-m})Ω(1)² for every flat a. The flat fields on the torus Z_{n_0}×Z_{n_1} are the minima of the magnetic energy, the classical vacua. So on a large torus the vacuum functional takes practically the same value at all of them, at every coupling. In a small torus at weak coupling one expects the opposite: there it is concentrated near a few of them.

*U(1).* With one frozen site (B.6) is trivial for U(1), even with equality: a flat field over y is absorbed if the links U_0, U_1 over all other sites are multiplied by it. With two neighbouring frozen sites and the field a over one of them only, the ratio is a helicity modulus of a two-dimensional system; at weak coupling I expect it to stay away from 1. In the proof the bound 𝐏(k ∈ S) <= 1/32 is what fails for U(1).

