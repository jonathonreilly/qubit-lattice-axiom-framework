# Text to be refereed: Theorem 6 (Appendix C) and the section it rests on

## 0. Setting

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

(This file is an extract. Theorem 3 and Section 7, quoted in C.0 (2) only, are not in it; take from there that ε(a,a,M,M) satisfies 50 ε <= 2^{-k/10}/20, a² < 4Mβ_L and M < 8k.)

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

**1.6 Remark (the test in other words).** Fix n. For boxes N with sides N_μ = 2^{a_μ}n_μ, a_μ >= 0, let |N| = ΠN_μ. Since d_i(N) >= 0, log Z(N)/|N| does not increase when a side is doubled. Let -f be its infimum over all a; it is finite, because all weights are bounded below, and it is the limit when all a_μ → ∞. Put r(N) := log Z(N) + f|N| >= 0. This is the finite size correction of the free energy on the torus N. We have
r(E_iN) = 2r(N) - d_i(N) <= 2r(N).
(These are known objects in the theory of first order transitions. There the limit of e^{r(N)} is the number of stable phases, and N(L) := [Z(L)^{2^d}/Z(2L)]^{1/(2^d-1)}, Z(L) the partition function of the periodic cube of side L, is its finite volume approximation; see Borgs, Kotecký and Miracle-Solé, Finite-size scaling for Potts models, 1990, equations (5) and (25), who use it to locate the transition. So the function Φ(D) = 16 log Z(D) - log Z(2D) of C.0 is 15 log N(D).)
*Some box 2^kn passes the test ε <= 1/100 if and only if r(2^kn) → 0 as k → ∞. It is enough that r(n) <= 2^{-d}/100.*
*Proof.* ε(n) = max_i [2r(n_i; 2n_j) - r(2n)] <= 2·2^{d-1}r(n) = 2^d r(n). This gives the second statement, and with 2^kn in place of n one direction of the first. For the other direction we may assume that n itself passes. For k >= 1 double the sides of 2^kn one after the other. By 1.2 (c) and steps 1 to 4 above, applied to the box 2^{k-1}n, all numbers d_i(N) on this way are at most δ_k := 0.6(8.2 ε(2^{k-1}n))². As r(N) = ½r(E_iN) + ½d_i(N), this gives r(2^kn) <= 2^{-d}r(2^{k+1}n) + δ_k. We iterate this. Since 2^{-dl}r(2^{k+l}n) = |2^kn|·r(2^{k+l}n)/|2^{k+l}n| → 0 as l → ∞, r(2^kn) <= Σ_{l>=0}2^{-dl}δ_{k+l} <= 2δ_k → 0. ∎
So the test asks that the free energy on the torus has no finite size correction in the limit. This excludes massless theories, in which r does not go to 0, and also gapped phases with several vacua: with D vacua on the periodic slice, r → log D (for example D = 2^{d-1} for Z_2 lattice gauge theory at large β). This is only a reformulation of the hypothesis of Theorem 1, not a way to verify it.

## Appendix C. The box test also gives an area law (Theorem 6)

**C.0 Statement.** The theory is the one of Section 0: d = 3 or 4, G = SU(2) (other groups in C.8), arbitrary couplings β_{μν} >= 0. <·>_N is the expectation on the torus with the sides N = (N_0,...,N_{d-1}). For a rectangle C with T links in direction μ and R links in direction ν let U_C be the ordered product of the links around C.

**Theorem 6.** Let n be a box with ε(n) <= 1/100, as in Theorem 1, and put
σ_{μν} := log(1/(50 ε(n)))/(2 n_μ n_ν) for μ ≠ ν. So σ_{μν} >= 0.34/(n_μ n_ν).
(a) Let F be a bounded local gauge invariant observable. If all sides N_μ go to infinity with bounded ratios N_μ/N_ν, then <F>_N converges. The limits define one state <·>_∞. It does not depend on the box n that passes the test, it is invariant under all symmetries of the lattice that preserve the couplings, and it has the gap of 1.4.
(b) *Area law.* |<½ tr U_C>_∞| <= e^{-σ_{μν}TR} for every coordinate plane (μ,ν) and all T, R >= 1. In finite volume, on the torus N = 2^kn with k >= 1, |<½ tr U_C>_N| <= 3e^{-σ_{μν}TR} for T <= N_μ/2 and R <= N_ν/2, and a twist by -1 in the plane (μ,ν) costs very little free energy: 0 <= log(Z(N)/Z^{tw}(N)) <= 0.03e^{-σ_{μν}N_μN_ν}, where Z^{tw}(N) is the partition function with this twist (C.1).
(c) *Positive temperature.* Let k >= 1 and give one direction μ the fixed side L = 2^k n_μ. If the other sides go to infinity with bounded ratios, the expectations of all bounded gauge invariant observables that are local up to winding around the direction μ converge. Let χ(x) be ½ tr of the product of the links U_μ along the closed line in direction μ through x. In the limit state, for every ν ≠ μ and R >= 1,
0 <= <χ(x)χ(x+Re_ν)> <= 2e^{-σ_{μν}LR}.
(If ε(n) = 0, then σ = +∞, the expectations in (b) and (c) are 0, and Z^{tw}(N) = Z(N).)

So one box that passes the test gives a mass gap and confinement of static charges of half-integer spin (C.8) together, and the confinement also holds at the temperatures 1/(2^k n_μ), k >= 1 (and at 1/L for every large even L, see C.9).
The rates in Theorem 1 are m_i = (1/n_i) log(1/(50 ε(n))), so σ_{μν} = m_μ/(2n_ν). The factor 2 is there because the slices in the test have the side 2n_ν, and it cannot be improved in general. Example: if only β_{01} ≠ 0, the theory is a product of two-dimensional theories, whose partition function on a torus of area A is c^A(1 + Σ_{j>0}r_j^A) with r_j = I_{2j+1}(β_{01})/I_1(β_{01}). For the box (m,m,1,1) this gives ε = 8r_{1/2}^{2m²}(1+o(1)), so the bound σ_{01} tends to the exact string tension -log r_{1/2} as m → ∞.

**Consequences.** (1) *The isotropic theory.* Let Φ(D) = 16 log Z(D,D,D,D) - log Z(2D,2D,2D,2D). (This is the function in which the problem was posed to me.) Along the path that doubles the sides one after the other,
Φ(D) = 8 d_0(D,D,D,D) + 4 d_1(2D,D,D,D) + 2 d_2(2D,2D,D,D) + d_3(2D,2D,2D,D).
All terms are >= 0, and the last one is ε(D,D,D,D). So Φ(D) <= 1/100 at one size D gives the gap, the area law with σ >= 0.34/D², in infinite volume and on the tori with four equal sides 2^kD, and confinement at the temperatures 1/(2^k D), k >= 1. If Φ(D) <= 1/100 holds for a sequence of cutoffs a → 0 at one fixed physical size ℓ = aD, the string tension in physical units, σ/a², stays >= 0.34/ℓ².
(2) *The region of Theorem 3.* There 50 ε(n) <= 2^{-k/10}/20 for n = (a,a,M,M) (7.2). So there is an area law in all six coordinate planes (three for d = 3). In the plane (0,1), a² < 4Mβ_L < 32kβ_L gives σ_{01} >= (log 20 + 0.0693k)/(2a²) >= 10^{-3}/β_L. Up to the constant this is the string tension of the two-dimensional theory with the coupling β_L, which is about 3/(2β_L) for large β_L.
(3) *Theories without an area law (a comment, not used).* By C.8, Theorem 6 holds for the groups Z_2 and U(1) as well. What can fail there is the hypothesis. For Z_2, d >= 3 and large β, Forsström and Viklund (arXiv:2304.08286, Theorem 1.2) prove a perimeter law with free boundary conditions, and by Griffiths' inequality a Wilson loop on a torus is at least as large as in a box with free boundary inside the torus. So at such β the test ε(n) <= 1/100 fails for every box n, although local observables cluster exponentially (cluster expansion). The test sees more than a gap of local observables: it needs a unique vacuum on the torus (1.6).
For U(1), d = 4 and large β there is a perimeter law and a massless photon (Guth 1980, Fröhlich and Spencer 1982), and with Ginibre's inequality in place of Griffiths' the test must fail in the same way. I did not check for which action and which boundary conditions these two papers prove it.
(4) *Deconfinement (a comment, not used).* According to its abstract, Borgs and Seiler (Commun. Math. Phys. 91 (1983) 329) prove that in at least three space dimensions, for a fixed side L in the time direction, there is no confinement at weak coupling. By (c) the test must then fail for every box n that has 2^k n_μ = L for some k >= 1 and some μ. (I have not compared the boundary conditions.)

**What is known and what is added.** That a theory with a gap should confine electric or magnetic flux is a heuristic argument of 't Hooft (1979), from the duality of the fluxes on a torus. That an exponentially small free energy of a vortex sheet gives the area law is due to him, Mack and Petkova (1980), Tomboulis and Yaffe (1985); the inequality is in Kanazawa, arXiv:0808.3442, Theorem 1, for SU(2). Lemma C.5 is a version of it with another prefactor, proved here to keep the text complete. Inequalities between the string tensions of Wilson, Polyakov and 't Hooft loops are in Borgs and Seiler (1983). Chatterjee (Commun. Math. Phys. 385, 2021) proves an area law from exponential decay under arbitrary boundary conditions; Durhuus and Fröhlich (1980) have a criterion of a similar kind.
In the record of the project for which this text was written there are two partial statements: the doubling of the sides of the plane of the loop (Theorem F in the file `gap-crux-restate.md`; here C.1 (c)), and a doubling of a transverse side with an additive error (Lemma TD in `gap-crux-exercise2-max.md`). The additive error is of the size e^{-m·(transverse side)}, far above e^{-σ·area} on tori of equal sides. For this reason the record calls the area law open and makes it depend on two further inequalities, called (TUBE') and (TS-theta) there.
What is added here is the remark that these inequalities are not needed, if the sides are doubled in the right order: the transverse sides first, while the plane section is still small and the error is below e^{-σ·area}, and the sides of the plane afterwards, which costs no additive error. By C.1 (d) the error is bounded by untwisted quantities. The result holds on the tori 2^kn themselves, which have equal sides if n has. For dyadic tori this is the statement called (FLUX-4) in the record. (TUBE') itself is not proved here.
I found no statement of Theorem 6 in the literature (about ten web searches), which proves nothing about its novelty. A survey of 2026 (Zhou, Reed and Hayes, arXiv:2605.02156, Section 4) lists as an open problem to find assumptions under which exponential decay of gauge invariant correlations, centre symmetry and positivity imply an area law. Theorem 6 gives one such assumption, the box test; by 1.6 it says that the free energy on periodic lattices has no finite size correction in the limit.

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

**C.4 Proposition (the odd part).** Let k, m >= 1 and max(k,m) <= p <= k+m+1. The box B = [k,m;p,p] (for d = 3: [k,m;p]) satisfies
o(B) <= 0.01 q^{2^{k+m-1}}.
The plane section of B has the area A = 2^{k+m}n_0n_1. So for q = 50 ε(n) the bound is 0.01e^{-σ_{01}A}. The torus 2^kn, k >= 1, is the case m = p = k.

*Proof.* d = 4; for d = 3 there is one transverse step instead of two, and the errors are smaller. The claim is symmetric in the directions 0 and 1, so let m >= k.

*Step 1: p = k+m+1.* Induction on k+m. For k = m = 1, C.1 (b), 1.2 (b) and C.3 (c) give o[1,1;3,3] <= 0.54d_1[1,1;3,3] <= 0.54·0.0041·4q_1 <= 0.01q².
Let k+m >= 3. Then m >= 2 and m' := m-1 >= max(1,k-1). Put p' = k+m = k+m'+1, and assume the claim for B' = [k,m';p',p'].
Doubling of direction 1: by C.1 (c), o[k,m;p',p'] <= o(B')²e^{d_1(B')}. By C.3 (c) (here p'-m'-1 = k) d_1(B') <= 0.0041·4^kq_{m'} <= 0.0041·4^k2^{-2^k} <= 0.0041 if m' >= k, and d_1(B') <= 0.0201·4^kq_{k-1} <= 0.0201·4^k2^{-2^{k-1}} <= 0.0201·4 if m' = k-1 (then k >= 2). So d_1(B') <= 0.1 and
o[k,m;p',p'] <= e^{0.1}(0.01q^{2^{k+m-2}})² <= 1.2·10^{-4}q^{2^{k+m-1}}, g[k,m;p',p'] <= 2.7·10^{-4}q^{2^{k+m-1}}
by C.1 (a).
Doubling of the directions 2 and 3: let y_p be the numbers of C.3 (b). By C.1 (d) for direction 2 and then for direction 3,
g[k,m;p'+1,p'] <= 3g[k,m;p',p'] + d_2[k,m;p'-1,p'] <= 3g[k,m;p',p'] + y_{p'-1},
g[k,m;p'+1,p'+1] <= 3g[k,m;p'+1,p'] + d_3[k,m;p'+1,p'-1] <= 9g[k,m;p',p'] + 3y_{p'-1} + 2.006y_{p'-1};
the last bound is Lemma C.2 for 𝓓 = {2,3} with s = 1. Since p'-1 = k+m-1 >= m, y_{p'-1} <= 0.001q_{p'-1} = 0.001q^{2^{k+m-1}}. So
o(B) <= g(B) <= (9·2.7·10^{-4} + 0.0051)q^{2^{k+m-1}} <= 0.01q^{2^{k+m-1}}.

*Step 2: p <= k+m.* We start from a box with the same p for which the claim is known, and double only sides in the directions 0 and 1. The start is [k',m';p,p] with
- (k',m') = (k,p-1-k) if p >= 3 and p >= 2k. Then p >= k+2, so 1 <= m' < m and m' >= k-1.
- (k',m') = (⌊(p-1)/2⌋,⌈(p-1)/2⌉) if 3 <= p < 2k. Then 1 <= k' <= m' <= k-1.
- (k',m') = (1,1) if p <= 2.
In the first two cases k'+m'+1 = p, and Step 1 is the claim for this box. In the third case C.1 (b) and 1.2 (b) give o[1,1;1,1] <= 0.54d_0(2n) <= 0.54·0.6ε(n)² <= 0.01q² and o[1,1;2,2] <= 0.54d_1[1,1;2,2] <= 0.54x_1 <= 0.01q² (C.3 (a)).
Now double, one at a time, the one of the sides in the directions 0, 1 that has the smaller exponent (direction 1, if the exponents are equal), until the exponent in direction 0 is k. Then double the side in direction 1 until its exponent is m. Let j be the exponent of a side before it is doubled. Then the other exponent is at most j+1, j+1 <= max(k,m) <= p, and p-1-j <= j+1.
(In the first case only direction 1 is doubled, and p-1-j <= p-1-m' = k <= m'+1 <= j+1. In the second case p-1-j <= p-1-k' = m' <= k'+1 <= j+1. In the third case p-1-j <= 0.) So C.3 (c) applies: the number d in C.1 (c) for this doubling is at most
0.0201·4^{p-j-1}q_j <= 0.0201·4^{j+1}2^{-2^j} <= 0.0201·4 <= 0.1.
Let k'', m'' be the exponents before the doubling and Q = q^{2^{k''+m''-1}}. If o <= 0.01Q before, then o <= e^{0.1}(0.01Q)² <= 0.01Q² afterwards, and this is the claim for the next box. After the last doubling it is the claim for B. ∎

*Why this order.* A doubling of a transverse side has an additive error of about e^{-c·(transverse side)}, and this error must not exceed the bound e^{-σA} for the area A at that moment. So the transverse sides are doubled while the plane section is still small (Step 1). The sides of the plane can be doubled afterwards without additive error (Step 2). If one doubles all sides in turn, the errors are about e^{-c'√A}, and one gets no area law in this way.

**C.5 Lemma (Wilson loop and odd part on one torus).** Let C be a rectangle in the plane (0,1) with T links in direction 0 and R links in direction 1. For a point x let χ(x) be ½ tr of the product of the links U_0 along the closed line in direction 0 through x, and c_R := <χ(x)χ(x+Re_1)>_n. (T and R without index are the sides of the loop, T_i with an index is a transfer operator.)
(a) If 1 <= R <= n_1/2, then 0 <= c_R <= 2o(n)^{R/n_1}.
(b) If also 1 <= T < n_0, then |<½ tr U_C>_n| <= 8^{T/n_0} o(n)^{TR/(n_0n_1)}.

*Proof.* (a) Fix y and write χ(x_1) = ½ tr[U_0(0,x_1,y)U_0(1,x_1,y)···U_0(n_0-1,x_1,y)], |χ| <= 1. In direction 1, χ is a multiplication operator on functions on the slice, and c_R Z(n) = Tr(T_1^{n_1-R}χT_1^Rχ) >= 0. Exactly one link of the closed line, at x_0*, changes sign under C_0, so χC_0 = -C_0χ. Let T_± = T_1(1 ± C_0)/2. χ exchanges the even and the odd states, so
c_R Z(n) = Tr(T_+^{n_1-R}χT_-^Rχ) + Tr(T_-^{n_1-R}χT_+^Rχ).
Put θ = R/n_1. Hölder's inequality for traces, |Tr(AχBχ)| <= ‖A‖_{1/(1-θ)}‖B‖_{1/θ}, gives c_R Z(n) <= Z_+^{1-θ}O^θ + O^{1-θ}Z_+^θ with Z_+ = Tr T_+^{n_1} <= Z(n) and O = Tr T_-^{n_1} = O(n). So c_R <= o^θ + o^{1-θ} <= 2o(n)^{R/n_1}, because θ <= 1/2.
(b) *The loop as a trace.* Let 𝓗 be the space of functions on the slice orthogonal to direction 0, K̂ = e^{-V/2}Ke^{-V/2}, and (R(g)ψ)(U) = ψ(g^{-1}U) with (gU)_μ(x) = g(x)U_μ(x)g(x+e_μ)^{-1}. The link U_0(t,x) enters as the gauge rotation g_t(x) between the slices t and t+1, so Z(n) = Tr Π_t ∫dg_t K̂R(g_t) = Tr(K̂P)^{n_0}, as in 1.1.
Let L(U) = U_1(0,y)U_1(1,y)···U_1(R-1,y) in the slice. On 𝓗⊗M_2(C), the functions on the slice with values in the 2×2 matrices and the inner product tr Φ†Ψ, let (ρ(g)Φ)(U) = g(0,y)Φ(g^{-1}U)g(R,y)^{-1}. This is a unitary representation of the gauge group and commutes with K̂. 𝐏 = ∫ρ(g)dg is an orthogonal projection. Let M: 𝓗 → 𝓗⊗M_2(C), (Mψ)(U) = L(U)ψ(U). Then (M†Φ)(U) = tr[L(U)†Φ(U)] and M†M = tr L†L = 2, so ‖M‖² = 2.
Let A_0 = Π_{t<T}U_0(t,0,y) and A_R = Π_{t<T}U_0(t,R,y) in the order of increasing t. The product K̂ρ(g_0)K̂ρ(g_1)···K̂ρ(g_{T-1}) multiplies the matrix factor by g_0(0)···g_{T-1}(0) = A_0 from the left and by (g_0(R)···g_{T-1}(R))^{-1} = A_R^{-1} from the right. So M†(K̂𝐏)^TM inserts tr[L(U(0))^{-1}A_0L(U(T))A_R^{-1}] into the integral over the slices 0,...,T. This is the trace of the inverse of the loop L(U(0))A_RL(U(T))^{-1}A_0^{-1} around C, up to a cyclic permutation. In SU(2) a matrix and its inverse have the same trace. Hence
<½ tr U_C>_n = ½ Tr[(K̂P)^{n_0-T}M†(K̂𝐏)^TM]/Z(n).
In the same way Tr(K̂𝐏)^{n_0} inserts the trace of the map Φ → A_0ΦA_R^{-1} on M_2(C), now with A_0, A_R the products along the closed lines through (0,y) and (R,y). It is tr A_0·tr A_R^{-1} = 4χ(0)χ(R). So Tr(K̂𝐏)^{n_0} = 4c_R Z(n).
*The bound.* K̂P and K̂𝐏 are non-negative and trace class. Hölder's inequality with the exponents n_0/(n_0-T) and n_0/T gives
|<½ tr U_C>_n| <= ½·2·Z(n)^{1-T/n_0}(4c_R Z(n))^{T/n_0}/Z(n) = (4c_R)^{T/n_0} <= (8o(n)^{R/n_1})^{T/n_0}. ∎

**C.6 Lemma (one limit state).** Let F be a gauge invariant function of the links, |F| <= 1. In (a), (b) and (d) F may wind around the torus in the directions whose side is not changed.
(a) Let N be a box, N_i even, M >= N_i an integer, and let F depend only on links in N_i/2 successive steps of direction i. Let N^+ and N^- be the boxes that have the side M and the side N_i/2 in direction i in place of N_i. Then |<F>_{N^+} - <F>_N| <= 4S_i(N^-).
(b) Let F depend only on links in t successive steps of each direction whose side changes. Then
(b1) |<F>_{2^{k+1}n} - <F>_{2^kn}| <= 0.7q_{k-1} for k >= 1 with 2^kn_j >= 2t for all j;
(b2) |<F>_{[k,m+1;m+1,m+1]} - <F>_{[k,m;m,m]}| <= 0.4q_{m-1} for m >= k >= 1 with 2^mn_j >= 2t for j >= 1.
(c) Let F be local and c >= 0 an integer. The supremum of |<F>_N - <F>_{2^kn}| over all boxes N with integer sides 2^kn_μ <= N_μ <= 2^{k+c}n_μ goes to 0 as k → ∞.
(d) Let k >= 1 be fixed, c >= 0 an integer, and let F depend only on links in t successive steps of each direction i >= 1. The supremum of |<F>_N - <F>_{[k,m;m,m]}| over all boxes N with N_0 = 2^kn_0 and integer sides 2^mn_i <= N_i <= 2^{m+c}n_i, i >= 1, goes to 0 as m → ∞.

*Proof.* (a) The three boxes have the same transfer operator T_i. Let t = N_i/2 and m ∈ {N_i,M}. As in 1.4, <F> = Tr(AT_i^{m-t})/Tr T_i^m with ‖A‖ <= λ_0^t. Let f = <Ω,AΩ>λ_0^{-t}, |f| <= 1, and s = S_i(N^-) = Σ_{j>=1}(λ_j/λ_0)^{N_i/2}. Since m-t >= N_i/2, λ_0^{-m}Tr(AT_i^{m-t}) = f + r with |r| <= s, and λ_0^{-m}Tr T_i^m = 1 + s' with 0 <= s' <= s. So <F> = (f+r)/(1+s') differs from f by |r - fs'|/(1+s') <= 2s, for both values of m.
(b) By (a) and 1.2 (b) one doubling of direction i costs at most 4·0.54·d_i(N^-). In (b1) double the directions 0,...,d-1 one after the other. In the s-th step (s = 0,1,...) the box N^- is the box N(i,S) of Lemma C.2 for the d directions, the box 2^{k-1}n and |S| = s. So the sum of the errors is at most 4·0.54·(1+2.006+4.04+8.2)ε(2^{k-1}n) <= 33q_{k-1}/50. In (b2) it is in the same way at most 4·0.54·(1+2.006+4.04)x_{m-1} <= 15.3·0.02q_{m-1}, with x_{m-1} from C.3 (a). (For d = 3 there is one term less in each sum.)
(c) *Dyadic sides.* Let K >= 0, let e be exponents with e_i = K and e_j >= K+1 for j ≠ i, and s = Σ_{j≠i}(e_j-K-1). We show: if 2.06^sε(2^Kn) <= 1/10, then d_i[e] <= 2.06^sε(2^Kn). For s = 0 this is the definition of ε. If e_j >= K+2, let e' be e with e_j lowered by 1. By 1.3 d_i[e] <= 2d_i[e'] + d_j(E_i[e']). In the box E_i[e'] all exponents are >= K+1. Lower the one in direction j to K; the box so obtained belongs to the direction j and has a number s at least one smaller than e. The two sides in direction j differ by at least one doubling, so by (Cb), 1.2 (c) and induction d_j(E_i[e']) <= 0.6(2.06^{s-1}ε(2^Kn))², and d_i[e] <= (2+0.06)·2.06^{s-1}ε(2^Kn).
*Other sides.* Let i ≠ j, let N be a box and N' the box with the side N'_j >= N_j in direction j. Let λ and λ' be the top eigenvalues of T_j on the slices of N and of E_iN. Then Z(N') <= λ^{N'_j-N_j}Z(N), Z(N) = λ^{N_j}(1+S_j(N)) and Z(E_iN') >= λ'^{N'_j}. So d_i(N') <= N'_j(2 log λ - log λ') + 2 log(1+S_j(N)), and N_j(2 log λ - log λ') = d_i(N) - 2 log(1+S_j(N)) + log(1+S_j(E_iN)). Hence
(Cc) d_i(N') <= (N'_j/N_j)[d_i(N) + S_j(E_iN)] + 2S_j(N).
Let A_l(k,c) be the supremum of d_i(N) over all i and all boxes N for which in at most l directions j ≠ i the side is an arbitrary integer in [2^{k-1}n_j,2^{k+c}n_j], and all other sides are 2^en with integers k-1 <= e <= k+c. By the first part with K = k-2 and (Cb), A_0(k,c) <= 2.06^{3(c+1)}ε(2^{k-2}n) for large k. So A_0(k,c) → 0 as k → ∞, for every c. For l+1 arbitrary sides apply (Cc) to one of them, with N_j = 2^{k-1}n_j. By 1.2 (b), A_{l+1}(k,c) <= 2^{c+1}·1.54A_l(k,c+1) + 1.08A_l(k,c+1) <= 2^{c+3}A_l(k,c+1), as soon as A_l(k,c+1) <= 1/10. So A_l(k,c) → 0 as k → ∞ for l = 0,...,d-1 and every c.
*The states.* Go from 2^kn to N by changing the sides one after the other. By (a), with M = N_i and 2^kn_i in place of N_i, each step costs at most 4·0.54·A_{d-1}(k,c), for all k with 2^{k-1}n_μ >= t, where t is the extension of F.
(d) This is the proof of (c) for the directions 1,...,d-1 alone, with the fixed side N_0 = 2^kn_0. In place of ε(2^Kn) one has the number x_K of C.3 (a), K >= k-1. By definition it is the maximum of the numbers d_i[a] with i >= 1, a_0 = k, a_i = K and a_j = K+1 for j ∉ {0,i}, and it tends to 0 as K → ∞. Lemma 1.3 and (Cc) are used only for i, j >= 1. ∎

**C.7 Proof of Theorem 6.** (a) By (b1) the numbers <F>_{2^kn} form a Cauchy sequence. Let <F>_∞ be the limit. Now let N^{(r)}, r = 1,2,..., be boxes with N^{(r)}_μ → ∞ and N^{(r)}_μ <= ρN^{(r)}_ν for all μ, ν. Let k(r) be the largest k with 2^kn_μ <= N^{(r)}_μ for all μ. Then k(r) → ∞, and N^{(r)}_ν < 2^{k(r)+1}n_ν for some ν. So N^{(r)}_μ <= ρ2^{k(r)+1}n_ν <= 2^{k(r)+c}n_μ for all μ, with c independent of r, and <F>_{N^{(r)}} → <F>_∞ by (c) of C.6. This description of the limit does not use n, so every box that passes the test gives the same state. If θ is a symmetry of the lattice that preserves the couplings, then <F∘θ>_N is the expectation of F on the torus with permuted sides, so the limit is invariant. The gap is 1.4.
(b) Let (μ,ν) = (0,1) and N = 2^kn, k >= 1. By C.4 with m = p = k, o(N) <= 0.01q^{2^{2k-1}}, and 2^{2k-1} = N_0N_1/(2n_0n_1). So C.1 (a) gives log(Z(N)/Z^{tw}(N)) = g(N) <= 2.2o(N) <= 0.03q^{N_0N_1/(2n_0n_1)}, and C.5 (b) gives
|<½ tr U_C>_N| <= 8^{T/N_0}o(N)^{TR/(N_0N_1)} <= 8^{T/N_0}q^{TR/(2n_0n_1)} for T < N_0 and R <= N_1/2.
If ε(n) > 0 take q = 50 ε(n). If ε(n) = 0, every q ∈ (0,1/2] is allowed, so the left sides are 0. For T <= N_0/2 the prefactor is at most 8^{1/2} < 3. This is the statement in finite volume. For k → ∞ the prefactor tends to 1, and <½ tr U_C>_N → <½ tr U_C>_∞ by (b1), because ½ tr U_C is a local gauge invariant observable.
(c) Let (μ,ν) = (0,1), and let F be a bounded gauge invariant function of links that lie in a bounded region up to translations in direction 0. By (b2) <F>_{[k,m;m,m]} converges as m → ∞, and by (d) of C.6 every sequence of boxes with N_0 = 2^kn_0 whose other sides go to infinity with bounded ratios has the same limit (as in (a)). For m >= k and 2^mn_1 >= 2R, C.5 (a) and C.4 for the box [k,m;m,m] give
0 <= <χ(x)χ(x+Re_1)> <= 2q^{2^{k+m-1}R/(2^mn_1)} = 2q^{2^{k-1}R/n_1}.
For q = 50 ε(n) this is 2e^{-σ_{01}LR} with L = 2^kn_0. ∎

**C.8 Other groups and other charges.** Let G be a compact group, z ∈ G a central element of finite order N >= 2, and π an irreducible unitary representation of G with π(z) = ζ·1, ζ ≠ 1; δ := dim π. Let the weights w_{μν} > 0 be continuous class functions with w(U) = w(U^{-1}) and non-negative coefficients in the characters, for example exp(b Re χ_1) with b >= 0 and a character χ_1. (Examples: G = SU(N), z = e^{2πi/N} and the defining representation; G = SU(2), z = -1 and a half-integer spin; G = U(1), z = -1 and charge 1; G = Z_2.)
*Then Theorem 1 holds, and Theorem 6 holds with the same σ_{μν} for δ^{-1} tr π(U_C) in place of ½ tr U_C in (b), and in (c) for <χ(x)χ(x+Re_ν)^*> with χ = δ^{-1} tr π(·) and the prefactor 3 in place of 2.*
*Changes in the proof.* Theorem 1 and C.2, C.3, C.6 use only 1.5 and gauge invariance.
C.1: now C_1 multiplies the links U_1(x_1*,y) by z. It is unitary, C_1^N = 1, and it commutes with T_0 as before. For l mod N let Z^{(l)} > 0 be the partition function with w(z^lU_{01}(x*,y)) in place of w(U_{01}(x*,y)). It equals Tr(T_0^{n_0}C_1^{±l}), and with C_0 defined in the same way it equals Tr(T_1^{n_1}C_0^{∓l}); the signs depend on the orientation and play no role. For ω^N = 1 let Z_ω >= 0 be the trace of T_0^{n_0} over the functions with C_1ψ = ωψ. So Z^{(l)} = Σ_ωω^{±l}Z_ω, and this is real. Put
O = Σ_{ω≠1}Z_ω = N^{-1}Σ_l(Z - Z^{(l)}), o = O/Z, g = max_l log(Z/Z^{(l)}) >= 0.
By the second formula for O direction 1 gives the same number. In Lemma C.1 (a) 1 - Z^{(l)}/Z = Σ_ω(1 - Re ω^l)Z_ω/Z <= 2o, so again g <= 2.2o for o <= 0.08; and o = N^{-1}Σ_l(1 - Z^{(l)}/Z) <= 1 - e^{-g} <= g. (b) and (c) are the same, with "odd" replaced by "C_1 ≠ 1". (d) holds for each l, because the changed weights are real and positive and Z^{(l)} <= Z; so it holds for g. Hence Proposition C.4 holds with the same numbers.
C.5: c_R = <χ(x)χ(x+Re_1)^*>. χ maps the functions with C_0 = ω to those with C_0 = ζ'ω, where ζ' ≠ 1 is ζ or its inverse. The two terms in which one of the two sectors is C_0 = 1 give o^{1-θ} + o^θ as before. The other terms are at most Σ_ωO_{ζ'ω}^{1-θ}O_ω^θ <= O, again by Hölder's inequality; O_ω is the trace of T_1^{n_1} over the sector ω ≠ 1. So 0 <= c_R <= 3o^{R/n_1}. In (b) M acts by π(L), M†M = δ, Tr(K̂𝐏)^{n_0} = δ²c_RZ, M†(K̂𝐏)^TM inserts the complex conjugate of tr π(U_C), and |<δ^{-1}tr π(U_C)>| <= (3δ²)^{T/n_0}o^{TR/(n_0n_1)}. The prefactor tends to 1 as before; in the finite volume statement (T <= N_μ/2) it is at most 2δ in place of 3, and Z^{tw} stands for any of the Z^{(l)}. ∎
If π is trivial on the centre, there is no such statement, and none is expected: a static charge in the adjoint representation is screened.

**C.9 What this does not give.** Theorem 6 says nothing on the question when the box test holds. For the isotropic theory at weak coupling that question is as open as before; only the consequences of the test are larger. The group enters only through the test and through its centre (C.8).
(c) is stated for the sides L = 2^kn_μ. It holds for every sufficiently large even L, with some σ(L) > 0 in place of σ: S_i(N) decreases in N_i and d_i <= 2S_i, so the proof of C.6 (c) shows that ε(n') → 0 as k → ∞, uniformly in the boxes n' with integer sides 2^kn_i <= n'_i <= 2^{k+1}n_i. So one can apply (c), with k = 1, to such a box n' with n'_μ = L/2.
