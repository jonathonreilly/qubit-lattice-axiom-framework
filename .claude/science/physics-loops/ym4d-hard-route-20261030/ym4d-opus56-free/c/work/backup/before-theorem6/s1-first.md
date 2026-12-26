
## Appendix C. The box test also gives an area law (Theorem 6)

**C.0 Statement.** The theory is the one of Section 0: d = 3 or 4, G = SU(2) (other groups in C.8), arbitrary couplings β_{μν} >= 0. For a rectangle C with T links in direction μ and R links in direction ν let U_C be the ordered product of the links around C, and <·>_n the expectation on the torus Λ_n.

**Theorem 6.** Let n be a box with ε(n) <= 1/100, as in Theorem 1, and put q := 50 ε(n) <= 1/2.
(a) For every bounded local gauge invariant observable F the numbers <F>_{2^k n} converge as k → ∞. So the torus states have one limit state <·>_∞. It has the gap of 1.4.
(b) In this state every rectangular Wilson loop obeys an area law: for every coordinate plane (μ,ν), all T, R >= 1 and every integer κ >= 1,
|<½ tr U_C>_∞| <= exp(-σ TR) with σ = [2^κ log(1/q) - 4.2]/(4^{κ+1} n_μ n_ν).
With κ = 4 this gives σ >= 0.0067/(n_μ n_ν) for every q <= 1/2.
(c) Static charges are confined at the temperatures 1/(2^k n_μ), k >= 1, for each direction μ taken as time (C.7).
For other groups, for example SU(N), see C.8.

So one box that passes the test gives a mass gap and confinement of static charges together.

**Consequences.** (1) *The isotropic theory and the function Φ of the brief.* Let Φ(D) = 16 log Z(D,D,D,D) - log Z(2D,2D,2D,2D). Along the path that doubles the sides one after the other,
Φ(D) = 8 d_0(D,D,D,D) + 4 d_1(2D,D,D,D) + 2 d_2(2D,2D,D,D) + d_3(2D,2D,2D,D).
All terms are >= 0, and the last one is ε(D,D,D,D). So Φ(D) <= 1/100 at one size D gives the gap and the area law with σ >= 0.0067/D². If this holds for a sequence of cutoffs a → 0 at one fixed physical size ℓ = aD, the string tension in physical units, σ/a², stays >= 0.0067/ℓ².
(2) *The region of Theorem 3.* There 50 ε(n) <= 2^{-k/10}/20 for n = (a,a,M,M) (Section 7). So there is an area law in all six coordinate planes (three for d = 3). In the plane (0,1), κ = 1 and a² < 4Mβ_L < 32kβ_L give
σ >= (2 log 20 - 4.2 + 0.138k)/(16a²) >= 2.6·10^{-4}/β_L. This is the order of the string tension 3/(2β_L) of the two-dimensional theory with coupling β_L.
(3) *Theories without an area law.* The proof uses the group only through the central element -1 and the fact that tr is odd under it. So it holds for U(1) and Z_2 as well (with ½ tr replaced by the real part of the character). In four dimensions both have a perimeter law at large β (for U(1): Guth 1980, Fröhlich and Spencer 1982). Hence at such β the test ε(n) <= 1/100 fails for every box n, for U(1) and for Z_2. For Z_2 this is so although local observables cluster exponentially. The test sees more than a gap of local observables: it needs a unique vacuum on the torus.

**What is known and what is added.** That an exponentially small free energy of a vortex sheet gives the area law is due to 't Hooft (1979), Mack and Petkova (1980), Tomboulis and Yaffe (1985); the inequality is in Kanazawa, arXiv:0808.3442, Theorem 1, for SU(2). Lemma C.4 is a version of it with another prefactor, proved here to keep the text complete. Chatterjee (Commun. Math. Phys. 385, 2021) proves an area law from exponential decay under arbitrary boundary conditions; Durhuus and Fröhlich (1980) have a criterion of a similar kind.
In the record, Theorem F of `gap-crux-restate.md` is the longitudinal doubling (Lemma C.1 (c)), and Lemma TD of `gap-crux-exercise2-max.md` is a transverse doubling with an additive error. The additive error is of the size e^{-m·(transverse side)}, far above e^{-σ·area} on tori of equal sides. For this reason the record calls the area law open and makes it depend on further inequalities ((TUBE'), (TS-theta)).
What is added here is the remark that these inequalities are not needed: let the transverse sides grow like the square of the longitudinal ones, so that the error is as small as e^{-σ·area}; and the bound C.1 (d) of the error by untwisted quantities. I found no statement of Theorem 6 in the literature (three searches), which proves nothing about its novelty.
(TUBE') itself, and an area law for the vortex free energy on tori with four equal sides, are not proved here.

**C.1 The twist.** The plane is (0,1); this is no restriction, since the couplings are arbitrary and ε(n) does not depend on the names of the directions. Write a point as (x,y), x = (x_0,x_1), y ∈ Y (the transverse torus). Fix x*. Let Z^{tw}(n) be the partition function in which the weight w(U_{01}(x*,y)) is replaced by w(-U_{01}(x*,y)) for every y ∈ Y (w = w_{β_{01}}), all other weights unchanged. Then Z^{tw}(n) > 0.

*Direction 0.* Let C_1 be the operator that changes the sign of the links U_1(x_1*,y), y ∈ Y, in the slice orthogonal to direction 0: (C_1ψ)(U) = ψ(c_1U). C_1 is unitary and C_1² = 1. It commutes with the gauge rotations; with V, because each plaquette in the slice contains two or none of these links; and with K, because w_b(UU'^{-1}) does not change if both arguments change sign. So C_1 commutes with T_0. Inserted between two slices it changes the sign of the plaquettes U_{01}(x*,y), y ∈ Y, and nothing else. So Z^{tw}(n) = Tr(T_0^{n_0}C_1).
*Direction 1.* In the same way Z^{tw}(n) = Tr(T_1^{n_1}C_0), where C_0 changes the sign of the links U_0(x_0*,y), y ∈ Y, in the slice orthogonal to direction 1.
*Direction i >= 2.* The twisted plaquettes lie in the slices orthogonal to direction i, at the same places in each slice. So Z^{tw}(n) = Tr(T_i^{tw})^{n_i}, T_i^{tw} = P e^{-V'/2}K e^{-V'/2}, where V' is V with ½ tr U_p replaced by -½ tr U_p for these plaquettes. V' is gauge invariant, so T_i^{tw} >= 0 and trace class as in 1.1.

Put O(n) := ½(Z(n) - Z^{tw}(n)), o(n) := O(n)/Z(n), g(n) := log Z(n) - log Z^{tw}(n) = -log(1 - 2o(n)). By the first two formulas
O(n) = Tr T_0^{n_0}(1 - C_1)/2 = Tr T_1^{n_1}(1 - C_0)/2 >= 0, (C.1)
the trace over the states that are odd under C_1 (or C_0). So 0 <= o(n) < 1/2 and g(n) >= 0.

**Lemma C.1.** For every box n (d_i, S_i, E_i as in Section 1):
(a) o(n) <= g(n)/2; and g(n) <= 2.8 o(n) if o(n) <= 1/4.
(b) o(n) <= S_0(n).
(c) o(E_0n) <= o(n)² e^{d_0(n)} and o(E_1n) <= o(n)² e^{d_1(n)}.
(d) For i >= 2: g(E_i²n) <= 4 g(E_in) + 2 d_i(n).

*Proof.* (a) -log(1-x) >= x, and -log(1-x) <= (2 log 2)x for 0 <= x <= 1/2 by convexity; 4 log 2 < 2.8.
(b) The eigenvector of λ_0 of T_0 is a strictly positive function and λ_0 is simple. C_1 commutes with T_0 and maps positive functions to positive functions, so the vacuum is even. The odd states have eigenvalues λ_j, j >= 1, so O(n) <= Σ_{j>=1} λ_j^{n_0} = λ_0^{n_0}S_0(n) <= Z(n)S_0(n).
(c) By (C.1) O(E_0n) = Tr T_0^{2n_0}(1-C_1)/2 is the sum of μ_j² over the eigenvalues μ_j >= 0 of T_0^{n_0} on the odd states, and O(n) = Σμ_j. So O(E_0n) <= O(n)². Divide by Z(E_0n) = Z(n)²e^{-d_0(n)}. Direction 1 is the same with the second formula.
(d) Let T >= 0 be trace class with top eigenvalue λ_0, and t_k = Tr T^k. Since t_{2k} <= λ_0^k t_k, t_{2k}/λ_0^{2k} <= t_k²/t_{2k}. So, with d(k) := 2 log t_k - log t_{2k},
d(2k) = 2 log(t_{2k}/λ_0^{2k}) - log(t_{4k}/λ_0^{4k}) <= 2 log(t_{2k}/λ_0^{2k}) <= 2d(k). (C.2)
Let F = log Z, F^{tw} = log Z^{tw}, d_i^{tw}(n) = 2F^{tw}(n) - F^{tw}(E_in). (C.2) for T_i^{tw}, F^{tw}(n) <= F(n) and F^{tw}(E_in) = F(E_in) - g(E_in) give
d_i^{tw}(E_in) <= 2d_i^{tw}(n) <= 2d_i(n) + 2g(E_in).
Hence g(E_i²n) = F(E_i²n) - F^{tw}(E_i²n) = 2g(E_in) - d_i(E_in) + d_i^{tw}(E_in) <= 4g(E_in) + 2d_i(n), as d_i(E_in) >= 0. ∎

**C.2 The errors in long boxes.** For integers e = (e_0,...,e_{d-1}) write d_i(e) for d_i at the box with sides 2^{e_μ}n_μ, and in the same way g(e), o(e). By the proof of Theorem 1, 50 ε(2^k n) <= q^{2^k} for k >= 0. Put η_p := 0.081 q^{2^p}; then η_p <= 0.0405 for p >= 0.

**Lemma C.2.** Let k >= 1 and a, b ∈ {k,k+1}.
(a) d = 4, p >= k-1: d_2(a,b;p,p+1) and d_3(a,b;p+1,p) are <= η_p; d_2(a,b;p,p+2) and d_3(a,b;p+2,p) are <= 2.03η_p; d_2(a,b;p+1,p+1) and d_3(a,b;p+1,p+1) are <= 0.6η_p². For d = 3, p >= k-1: d_2(a,b;p) <= η_p.
(b) p >= k: d_0(k,b;p,p) and d_1(a,k;p,p) are <= 0.025·4^{p-k}q^{2^k}. For d = 3 the same for d_0(k,b;p) and d_1(a,k;p).

*Proof.* (a) d = 4. Let p = k-1 and use the proof of Theorem 1 with the box N = 2^{k-1}n. In d_2(a,b;k-1,k) the side in direction 2 is N_2, and of the other three sides at most two are 4N_j and the rest 2N_j. So by its steps 1 to 3 it is <= 4.04 ε(N) <= (4.04/50) q^{2^{k-1}} <= η_{k-1}. The same for d_3(a,b;k,k-1).
Assume the first statement for p (all a, b). By 1.2 (c), d_2(a,b;p+1,p+1) <= 0.6η_p², and the same for d_3. By 1.3 with i = 2, j = 3, d_2(a,b;p,p+2) <= 2d_2(a,b;p,p+1) + d_3(a,b;p+1,p+1) <= 2η_p + 0.6η_p² <= 2.03η_p <= 1/10. By 1.2 (c), d_2(a,b;p+1,p+2) <= 0.6(2.03η_p)² <= 2.5η_p² = 2.5·0.081²q^{2^{p+1}} <= η_{p+1}. The same with 2 and 3 exchanged. This is the induction step.
d = 3: for p = k-1 at most two sides are 4N_j, so again d_2(a,b;k-1) <= 4.04ε(N) <= η_{k-1}; and d_2(a,b;p+1) <= 0.6η_p² <= η_{p+1} by 1.2 (c).
(b) d = 4. For p = k: with N as before, d_0(k-1,b;k,k) <= 2.006ε(N) by steps 1 and 2, so d_0(k,b;k,k) <= 0.6(2.006ε(N))² <= 2.42(q^{2^{k-1}}/50)² <= 0.001q^{2^k}. By 1.3 with (i,j) = (0,2) and then (0,3),
d_0(k,b;p+1,p) <= 2d_0(k,b;p,p) + d_2(k+1,b;p,p), d_0(k,b;p+1,p+1) <= 2d_0(k,b;p+1,p) + d_3(k+1,b;p+1,p).
For p >= k (a) gives d_2(k+1,b;p,p) <= 0.6η_{p-1}² = 0.6·0.081²q^{2^p} <= 0.05η_p and d_3(k+1,b;p+1,p) <= η_p. So v_p := d_0(k,b;p,p) satisfies v_{p+1} <= 4v_p + 1.1η_p and
v_p <= 4^{p-k}[0.001q^{2^k} + 1.1·0.081·Σ_{i>=0} 4^{-1-i}q^{2^{k+i}}].
Since q^{2^k} <= 1/4, q^{2^{k+i}} = q^{2^k}·(q^{2^k})^{2^i-1} <= q^{2^k}4^{-(2^i-1)}; and Σ_{i>=0} 4^{-1-i-(2^i-1)} <= 0.267. So v_p <= 4^{p-k}q^{2^k}[0.001 + 0.0892·0.267] <= 0.025·4^{p-k}q^{2^k}. Direction 1 is the same.
d = 3: v_{p+1} = d_0(k,b;p+1) <= 2v_p + d_2(k+1,b;p) <= 2v_p + η_p, which is smaller. ∎

**C.3 Proposition (the odd part in long boxes).** Let κ >= 1, Q := q^{2^κ} (so Q <= 1/4), and assume 65Q < 1. For j >= 0 let B_j be the box with sides 2^{κ+j}n_0, 2^{κ+j}n_1 in the plane and 2^{κ+1+2j}n_i, i >= 2, in the transverse directions. Then for all j >= 1
o(B_j) <= (1/8)(65Q)^{4^{j-1}}.

*Proof.* d = 4; for d = 3 the errors are smaller, see the end. Put G_j = g(B_j).
*Start.* B_0 has the exponents (κ,κ;κ+1,κ+1). By C.2 (b) with k = κ, p = κ+1, d_0(B_0) <= 0.1Q <= 1/10, so S_0(B_0) <= 0.054Q by 1.2 (b), o(B_0) <= 0.054Q by C.1 (b), and G_0 <= 0.16Q by C.1 (a).
*Longitudinal step.* Let k = κ+j, p = κ+1+2j, so B_j has the exponents (k,k;p,p). Double direction 0, then direction 1. By C.1 (c),
o(k+1,k+1;p,p) <= o(k+1,k;p,p)² e^{d_1(k+1,k;p,p)} <= o(k,k;p,p)⁴ e^{2d_0(k,k;p,p) + d_1(k+1,k;p,p)}.
By C.2 (b) each d in the exponent is <= 0.025·4^{p-k}q^{2^k} = 0.025·4^{j+1}Q^{2^j} <= 0.1·4^{j-2^j} <= 0.025. With o(B_j) <= G_j/2 this gives o(k+1,k+1;p,p) <= e^{0.075}G_j⁴/16 <= 0.0674 G_j⁴.
*Transverse steps.* Put k' = k+1 = κ+j+1 and let p' ∈ {p,p+1}. Then p'-1 >= κ+2j >= k'-1, so C.2 (a) applies with k' and p'-1. By C.1 (d) for direction 2 and then for direction 3,
g(k',k';p'+1,p') <= 4g(k',k';p',p') + 2d_2(k',k';p'-1,p') <= 4g(k',k';p',p') + 2η_{p'-1},
g(k',k';p'+1,p'+1) <= 4g(k',k';p'+1,p') + 2d_3(k',k';p'+1,p'-1) <= 16g(k',k';p',p') + 8η_{p'-1} + 4.06η_{p'-1}.
Two such steps lead from p to p+2 = κ+1+2(j+1), that is to B_{j+1}:
G_{j+1} <= 256 g(k',k';p,p) + 16·12.1η_{p-1} + 12.1η_p.
Here η_{p-1} = 0.081Q^{4^j} and η_p = 0.081Q^{2·4^j} <= 0.021Q^{4^j}, so the last two terms are <= 16Q^{4^j}.
*Induction.* Claim: G_j <= ¼(65Q)^{4^{j-1}} for j >= 1. For j = 0 and for every j >= 1 for which the claim holds, G_j <= 1/4, so o(k',k';p,p) <= 0.0674G_j⁴ <= 1/4 and by C.1 (a) g(k',k';p,p) <= 2.8·0.0674G_j⁴ <= 0.189G_j⁴. Hence
G_{j+1} <= 49G_j⁴ + 16Q^{4^j}.
For j = 0 this is <= 49(0.16Q)⁴ + 16Q <= 16.01Q <= ¼·65Q. For j >= 1 it is <= (65Q)^{4^j}(49/256 + 16/65^{4^j}) <= ¼(65Q)^{4^j}. This proves the claim, and o <= g/2 gives the proposition.
d = 3: one transverse direction, g(k',k';p'+1) <= 4g(k',k';p') + 2d_2(k',k';p'-1) <= 4g(k',k';p') + 2η_{p'-1}; the errors are smaller than above. ∎

*Why this shape of box.* The area of the plane section of B_j is 4^{κ+j}n_0n_1, and the bound falls like exp(-c4^j), as an area law asks. The error of one transverse doubling is about η at half the transverse side, exp(-c2^p). It is as small as exp(-c4^j) if p >= 2j. With four equal sides, p = j, it would be exp(-c2^j), and the area law would be lost in the first step.

**C.4 Lemma (Wilson loop and odd part on one torus).** Let C be a rectangle in the plane (0,1) with T links in direction 0 and R links in direction 1, 1 <= T < n_0, 1 <= R <= n_1/2. Then
|<½ tr U_C>_n| <= 8^{T/n_0} o(n)^{TR/(n_0n_1)}.

*Proof.* *Step 1, Polyakov loops.* Fix y and let χ(x_1) = ½ tr[U_0(0,x_1,y)U_0(1,x_1,y)···U_0(n_0-1,x_1,y)], |χ| <= 1, and p := <χ(0)χ(R)>_n. In direction 1, χ is a multiplication operator on functions on the slice, and p·Z(n) = Tr(T_1^{n_1-R}χT_1^Rχ) >= 0. Exactly one link of the loop, at x_0*, changes sign under C_0, so χC_0 = -C_0χ. Let T_± = T_1(1 ± C_0)/2. χ exchanges the even and the odd states, so
p·Z(n) = Tr(T_+^{n_1-R}χT_-^Rχ) + Tr(T_-^{n_1-R}χT_+^Rχ).
Put θ = R/n_1. Hölder's inequality for traces, |Tr(AχBχ)| <= ‖A‖_{1/(1-θ)}‖B‖_{1/θ}, gives p·Z(n) <= Z_+^{1-θ}O^θ + O^{1-θ}Z_+^θ with Z_+ = Tr T_+^{n_1} <= Z(n) and O = Tr T_-^{n_1} = O(n). So p <= o^θ + o^{1-θ} <= 2o(n)^{R/n_1}, because θ <= 1/2.
*Step 2, the loop as a trace.* Let 𝓗 be the space of functions on the slice orthogonal to direction 0, K̂ = e^{-V/2}Ke^{-V/2}, and (R(g)ψ)(U) = ψ(g^{-1}U) with (gU)_μ(x) = g(x)U_μ(x)g(x+e_μ)^{-1}. The link U_0(t,x) enters as the gauge rotation g_t(x) between the slices t and t+1, so Z(n) = Tr Π_t ∫dg_t K̂R(g_t) = Tr(K̂P)^{n_0}, as in 1.1.
Let L(U) = U_1(0,y)U_1(1,y)···U_1(R-1,y) in the slice. On 𝓗⊗M_2(C), the functions on the slice with values in the 2×2 matrices and the inner product tr Φ†Ψ, let (ρ(g)Φ)(U) = g(0,y)Φ(g^{-1}U)g(R,y)^{-1}. This is a unitary representation of the gauge group and commutes with K̂. 𝐏 = ∫ρ(g)dg is an orthogonal projection. Let M: 𝓗 → 𝓗⊗M_2(C), (Mψ)(U) = L(U)ψ(U). Then (M†Φ)(U) = tr[L(U)†Φ(U)] and M†M = tr L†L = 2, so ‖M‖² = 2.
Let A_0 = Π_{t<T}U_0(t,0,y) and A_R = Π_{t<T}U_0(t,R,y) in the order of increasing t. The product K̂ρ(g_0)K̂ρ(g_1)···K̂ρ(g_{T-1}) multiplies the matrix factor by g_0(0)···g_{T-1}(0) = A_0 from the left and by (g_0(R)···g_{T-1}(R))^{-1} = A_R^{-1} from the right. So M†(K̂𝐏)^TM inserts tr[L(U(0))^{-1}A_0L(U(T))A_R^{-1}] into the integral over the slices 0,...,T. This is the trace of the inverse of the loop L(U(0))A_RL(U(T))^{-1}A_0^{-1} around C, up to a cyclic permutation. In SU(2) a matrix and its inverse have the same trace. Hence
<½ tr U_C>_n = ½ Tr[(K̂P)^{n_0-T}M†(K̂𝐏)^TM]/Z(n).
In the same way Tr(K̂𝐏)^{n_0} inserts the trace of the map Φ → A_0ΦA_R^{-1} on M_2(C), now with A_0, A_R the full Polyakov loops at (0,y) and (R,y). It is tr A_0·tr A_R^{-1} = 4χ(0)χ(R). So Tr(K̂𝐏)^{n_0} = 4p·Z(n).
*Step 3.* K̂P and K̂𝐏 are non-negative and trace class. Hölder's inequality with the exponents n_0/(n_0-T) and n_0/T gives
|<½ tr U_C>_n| <= ½·2·Z(n)^{1-T/n_0}(4pZ(n))^{T/n_0}/Z(n) = (4p)^{T/n_0} <= (8o(n)^{R/n_1})^{T/n_0}. ∎

**C.5 Lemma (one limit state).** Let F be a gauge invariant function of the links in a cube with sides of t steps, |F| <= 1.
(a) If N is a box with N_j >= 2t for all j, N_i even, and N' is N with N_i replaced by N_i/2, then |<F>_N - <F>_{E_iN}| <= 4S_i(N').
(b) For k >= 1 with 2^kn_j >= 2t for all j, |<F>_{2^{k+1}n} - <F>_{2^kn}| <= 0.7q^{2^{k-1}}. For all p >= k also |<F>_{(k,k;p,p)} - <F>_{2^kn}| <= 1.1q^{2^{k-1}}, where (k,k;p,p) stands for the box with these exponents (for d = 3 it is (k,k;p)).

*Proof.* (a) N and E_iN have the same transfer operator T = T_i. As in 1.4, <F>_N = Tr(AT^{N_i-t})/Tr T^{N_i} with ‖A‖ <= λ_0^t. Let f = <Ω,AΩ>λ_0^{-t}, |f| <= 1, and s = S_i(N') = Σ_{j>=1}(λ_j/λ_0)^{N_i/2}. For m ∈ {N_i,2N_i} we have m - t >= N_i/2, so λ_0^{-m}Tr(AT^{m-t}) = f + r with |r| <= s, and λ_0^{-m}Tr T^m = 1 + s' with 0 <= s' <= s. So the expectation (f+r)/(1+s') differs from f by |r - fs'|/(1+s') <= 2s.
(b) Go from 2^kn to 2^{k+1}n by doubling the directions 0, 1, ..., d-1 one after the other. By steps 1 to 4 of the proof of Theorem 1 for the box 2^{k-1}n, the numbers d_i(N') on this way are <= ε', 2.006ε', 4.04ε', 8.2ε' with ε' = ε(2^{k-1}n) <= q^{2^{k-1}}/50. By 1.2 (b) the sum of the errors is <= 4·0.54·15.25ε' <= 0.7q^{2^{k-1}}.
From (k,k;p,p) to (k,k;p+1,p+1), p >= k, the two numbers are d_2(k,k;p-1,p) <= η_{p-1} and d_3(k,k;p+1,p-1) <= 2.03η_{p-1} (Lemma C.2 (a); for d = 3 only d_2(k,k;p-1) <= η_{p-1}). So the error is <= 4·0.54·3.03η_{p-1} <= 0.54q^{2^{p-1}}, and Σ_{p>=k}0.54q^{2^{p-1}} <= 1.1q^{2^{k-1}}. ∎

**C.6 Proof of Theorem 6.** (a) By C.5 (b) the numbers <F>_{2^kn} form a Cauchy sequence. The statement on the gap is 1.4.
(b) Take the plane as (0,1). If σ <= 0 there is nothing to prove, so let 65Q < 1 (log 65 < 4.2). ½ tr U_C is a local gauge invariant observable, |½ tr U_C| <= 1. The box B_j has the exponents (k,k;p,p) with k = κ+j and p = κ+1+2j >= k. So by C.5 (b) <½ tr U_C>_{B_j} → <½ tr U_C>_∞ as j → ∞. For large j Lemma C.4 applies to B_j and Proposition C.3 gives
|<½ tr U_C>_{B_j}| <= 8^{T/N_0}(65Q)^{4^{j-1}TR/(N_0N_1)}, N_0 = 2^{κ+j}n_0, N_0N_1 = 4^{κ+j}n_0n_1.
The exponent of 65Q is TR/(4^{κ+1}n_0n_1), and 8^{T/N_0} → 1. So |<½ tr U_C>_∞| <= exp(-TR·log(1/(65Q))/(4^{κ+1}n_0n_1)), and log(1/(65Q)) >= 2^κ log(1/q) - 4.2. For κ = 4 and q <= 1/2 this is >= (16 log 2 - 4.2)/1024 >= 0.0067. ∎

**C.7 Positive temperature.** The same hypothesis gives confinement at every temperature 1/(2^k n_0), k >= 1. *Let ε(n) <= 1/100, q = 50 ε(n), k >= 1, ν ≠ 0. Consider the tori N(m) with the sides N_0 = 2^k n_0 (fixed) and 2^m n_i for i ≠ 0, m >= k. Let χ(x) = ½ tr of the product of the U_0 along the closed line in direction 0 through x. Then for 2^m n_ν >= 2R*
0 <= <χ(x)χ(x+Re_ν)>_{N(m)} <= 2q^{R/n_ν},
*and so in every limit of these states for m → ∞.* The direction 0 can be any of the d directions.
*Proof.* Write d_i(k;e) for d_i at the box with sides 2^k n_0 and 2^{e_j}n_j, j ≠ 0, and let x_m be the maximum over i ≠ 0 of d_i(k;e) with e_i = m and e_j = m+1 for j ∉ {0,i}. By the definition of ε, x_{k-1} <= ε(2^{k-1}n) <= q^{2^{k-1}}/50. Steps 1 to 3 and 5 in the proof of Theorem 1, now only for the directions i ≠ 0 (one direction less), give x_{m+1} <= 0.6(4.04x_m)² <= 10x_m². So 10x_m <= (10x_{k-1})^{2^{m-k+1}} for m >= k-1.
For m >= k let d_ν and S_ν belong to N(m). By 1.2 (c), d_ν <= 0.6x_{m-1}², and by C.1 (b) in direction ν instead of 0 and 1.2 (b), o(N(m)) <= S_ν <= 0.33x_{m-1}² <= (10x_{m-1})² <= (10x_{k-1})^{2^{m-k+1}}; here o belongs to the plane (0,ν). By step 1 in the proof of Lemma C.4 the correlation is <= 2o^{R/(2^m n_ν)} <= 2(10x_{k-1})^{2^{1-k}R/n_ν} <= 2(q^{2^{k-1}})^{2^{1-k}R/n_ν}. ∎
For the isotropic theory: if Φ(D) <= 1/100, then static charges are confined at the temperatures 1/(2^k D), k >= 1.

**C.8 Other groups.** Let G be a compact group, z ∈ G a central element of order p >= 2, and π an irreducible unitary representation of G of dimension D with π(z) = ζ·1, ζ ≠ 1. Let the weights w_{μν} > 0 be continuous class functions with w(U) = w(U^{-1}) and non-negative coefficients in the characters, for example exp(β Re χ) with a character χ. For G = SU(N) and the defining representation take z = e^{2πi/N}, p = N. *Then Theorem 1 holds, Theorem 6 (a) holds, and |<D^{-1} tr π(U_C)>_∞| <= exp(-σTR) with σ = [2^κ log(1/q) - C_p]/(4^{κ+1}n_μn_ν) for every κ >= 1, C_p = log max(34(766p)^{1/3},10p²).* For κ large this is positive. (For p = 3 one has C_p <= 6.2, and κ = 4 gives σ >= 0.0047/(n_μn_ν).)
*Changes in the proof.* Theorem 1 and Lemma C.5 use only 1.5. Now C_1 multiplies the links U_1(x_1*,y) by z; C_1 is unitary, C_1^p = 1, and it commutes with T_0 as before. Z^{(j)} = Tr(T_0^{n_0}C_1^j) is the partition function with w(z^jU_{01}(x*,y)) in place of w(U_{01}(x*,y)), so it is > 0. In direction 1 one obtains it with z^{-j}, because the plaquette is then run through in the opposite sense and w(U) = w(U^{-1}). Since Z^{(-j)} is the complex conjugate of Z^{(j)}, the two agree. And Z^{(j)} <= Z. Let
O = Tr T_0^{n_0}(1-Π_1), Π_1 = p^{-1}Σ_jC_1^j the projection onto the functions invariant under C_1. Then O = p^{-1}Σ_{j=1}^{p-1}(Z-Z^{(j)}), and direction 1 gives the same number. Let g = max_j log(Z/Z^{(j)}), o = O/Z.
C.1: (a) becomes o <= g, and g <= (2 log 2)p·o if p·o <= 1/2, because 1-Z^{(j)}/Z <= p·o. (b) and (c) are unchanged. (d) holds for each j, so for g; the operator T_i^{(j)} is >= 0 because the changed weights are real and positive, and only Z^{(j)} <= Z is used.
C.3: G_0 <= (2 log 2)p·0.054Q <= 0.075pQ. The longitudinal step gives o <= e^{0.075}G_j⁴ and g <= 1.495pG_j⁴, so G_{j+1} <= 383pG_j⁴ + 16Q^{4^j}. Let c = (766p)^{-1/3}, A = max(34/c,10p²) and AQ < 1. Then G_j <= c(AQ)^{4^{j-1}} for j >= 1: G_1 <= 0.013p⁵Q⁴ + 16Q <= 17Q <= cAQ, as p⁵Q³ <= 1; and 383pc⁴(AQ)^{4^j} + 16Q^{4^j} <= c(AQ)^{4^j}(1/2 + 16/(cA)). The conditions p·o <= 1/2 hold, since p·0.054Q and pe^{0.075}c⁴ and pe^{0.075}G_0⁴ are <= 1/2. So o(B_j) <= c(AQ)^{4^{j-1}} for j >= 1.
C.4: χ = D^{-1}tr π(·), p = <χ(0)χ(R)^*>. χ maps the sector C_0 = ω to the sector ζ^{±1}ω. The terms in which one of the two sectors is C_0 = 1 give o^{1-θ} + o^θ as before; the others give at most Σ_ωO_{ζω}^{1-θ}O_ω^θ <= O, again by Hölder. So p <= 3o^{R/n_1}. In step 2 M acts by π(L), M†M = D, Tr(K̂𝐏)^{n_0} = D²p·Z, and |<D^{-1}tr π(U_C)>| <= (3D²)^{T/n_0}o^{TR/(n_0n_1)}. The prefactor tends to 1 as before. ∎
If the centre of G is trivial, or if π is trivial on the centre, there is no such statement, and none is expected (a static charge in the adjoint representation is screened).

**C.9 What this does not give.** Theorem 6 says nothing on the question when the box test holds. For the isotropic theory at weak coupling that question is as open as before; only the consequences of the test are larger. The number 0.0067 comes from the crude start q = 1/2 and is not meant to be sharp. The group enters only through the test (see (3) in C.0) and through its centre.
