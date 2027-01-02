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
This alone does not decide whether the conclusion of Theorem 3 holds for U(1). For d = 4 and large β_M it should be false as well (heuristic: at β_T = 0 the dual model is an integer valued field, and the part of it that is transverse in y is a stack of rough surfaces). For d = 3 compact U(1) is expected to have a gap at all couplings because of its monopoles (Polyakov; Göpfert and Mack 1982 for the isotropic theory with the Villain weight). There the proof breaks at the same place, but the conclusion may be true for another reason.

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
