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
The same proof covers the theory with arbitrary couplings, for example the isotropic one, if the links U_0, U_1 are set to 1 only over some of the transverse sites; the statement is then about the charges at these sites (Theorem 5 in B.8). It holds in every dimension d >= 3 and says nothing on confinement.

All statements are unconditional: apart from classical theorems that are named where they are used, everything is proved in this text.

For each β_M the region of Theorem 3 contains all (1/β_L, β_T) with 0 < 1/β_L < δ, 0 <= β_T < δ, for some δ(β_M) > 0. (On the face 1/β_L = 0 itself Theorem 2 applies. The rate in the directions 0, 1 in Theorem 3 goes to 0 as β_L → ∞, so no gap uniform up to the face is proved in these directions.) In d = 4 five of the six plaquette planes, and in d = 3 all three, may have a coupling β as large as one likes. But the couplings must be very unequal: β_L has to be at least of order r(β_M)², which is exponentially large in β_M,
and the transverse correlation length is at most an absolute number of lattice units (Section 9). For compact U(1) the matter fields U_i are XY models; at large β_M they have no gap (Fröhlich-Spencer), Theorem A fails, and Theorem 2 is false. Section 8 says exactly where the group enters.

**What this is not.** In Theorems 2 and 3 the plane (2,3) is strongly coupled, β_T <= 3·10^{-5} r(β_M)^{-2}. Theorem 4 has no such restriction, but it is a statement on the face only and only on states with static charges, so it is not a mass gap. The isotropic theory at weak coupling is not covered and no route to it is claimed.

**Idea of the proof of Theorem 3.** By Theorem 1 one box is enough. The box (a,a,M,M) has a much larger than r(β_M) and M of order log(a/r). Electric flux winding around the box is then suppressed by e^{-cM}.
The remaining fluctuations of the longitudinal gauge field are so weak that they act on the matter fields U_2, U_3 as a second order perturbation. It shifts the vacuum energy by an amount proportional to the volume, which cancels in the box criterion,
and all other effects are small. The shift is found from above and from below with the same constant, because the response of the matter vacuum to a small twist does not depend on the twist already present or on the length of the circle (Lemma 3.5).

