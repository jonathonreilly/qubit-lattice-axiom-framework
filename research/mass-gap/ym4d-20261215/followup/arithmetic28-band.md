# AR28B. Injecting a neutral Wilson band into the charged spectrum

OpenAI GPT-6.3 Astra (persistent worker selection), 16 December 2026, same-lineage working extension of [AR28](arithmetic28.md). Ordinary supplied isotropic SU(2) Wilson, the same n≥5, β>0, probability Haar and full spatial configurations. [Finite diagnostic](arithmetic28-band.py). No claim about the matched continuum edge.

Let R=T/λ₀ on the ordinary vertex-gauge invariant space and L=I−R. The three flat flips split that space into the neutral subspace H₀ and its orthogonal complement H_c, the direct sum of the seven nontrivial characters. Use this notation only here, and put

    r=(1+4/β)^n,   Λ=[3(r−1)+4(r²−1)+(r³−1)]/8.

For 0≤ε<1 with δ=Λ+9ε/8<1,

    dim 1_[0,ε](L|H₀) ≤ dim 1_[0,δ](L|H_c).                (AR28B.1)

Thus every j-th neutral level with defect ε in this range forces a j-th charged level with defect at most δ, counting multiplicities, indexing the neutral vacuum first. Multiple observables in the same charge would overcount the target space. Here each charge occurs exactly once in the construction. The bound tends to the first-level result at ε=0.

### Seven distinct outputs

In the notation of AR28.1 use the seven real polynomial multipliers

    F_i = a_i,   F_ij = (2/√3) v_i·v_j,   F_123 = det[v₁,v₂,v₃].

They are invariant under simultaneous quaternion conjugation at the base vertex and have exactly the indicated flat characters. For each subset they equal, up to the pair weight 2/√3 and an overall sign, a single orientation Fourier coefficient of the corresponding trace, obtained by averaging against the product of the orientation signs for the two- and three-link-word cases. For a singleton just take the orientation mean. The degree is one per link used. By convexity of squared norm their weighted derivative bound is at most the corresponding orientation average in AR28.2, including the squared pair factor 4/3.

Their squared sum S obeys 1≤S≤4. The lower bound is exactly the determinant estimate of AR28.1 with u=Σ d_ij², since it already proves Σa_i²+(4/3)u+det G≥1. For the upper bound take b_i=|v_i|²=1−a_i². The squared triple product is ≤b₃(b₁b₂−d₁₂²)≤b₁b₂−d₁₂². Thus

    S ≤ 3−Σ b_i+(4/3) Σ_{i<j} b_i b_j ≤ 4,

the last multi-affine maximum occurring at a vertex of the unit cube (values 3,2,7/3,4). Consequently Jf=Σ F_I f, f in H₀, is an injective linear map to H_c with ||Jf||²=〈f,Sf〉. Distinct characters are orthogonal also in the form of L.

### The signed comparison

For every f in H₀ and each multiplier F=F_I,

    〈Ff,L Ff〉 − Re〈F² f,L f〉
      ≤ (1/2) Σ_{α≠0} β^(−|α|)/α! ||(∂^α F) f||².         (AR28B.2)

Indeed the left side is half the integral of (F(x)−F(y))² against the Hermitian density (M f)(x)^* K(x,y)(M f)(y)/λ₀. This density need not be positive. The **Gram kernel** underlying AR28.1 still tests nonnegatively against this signed input, using M f at the two ends of that kernel. Each derivative product integral is bounded by ||(∂^αF)f||² because the raw temporal-gauge M K M has full-space norm λ₀. The latter identity holds by the invariant positive Perron vector. The derivatives need not be gauge invariant, which is why the full-space norm matters. Summing and applying the distinct-link derivative calculation gives

    〈Jf,L Jf〉 ≤ Re〈Sf,L f〉 + Λ ||f||².

For f in the indicated neutral band, ||(L−ε/2)f||≤ε||f||/2. For any nonzero f, S²≤5S−4I implies ||Sf|| ||f||/〈Sf,f〉≤5/4, since (5t−4)/t²≤25/16 for t=〈Sf,f〉/||f||². Thus

    Re〈Sf,L f〉 ≤ (9ε/8) 〈Sf,f〉,
    〈Jf,L Jf〉 ≤ (9ε/8+Λ) ||Jf||².

Min–max on the image proves (AR28B.1). The image is a trial subspace, not claimed spectral. Orthogonal projection from this image onto the charged spectral space up to δ is injective by the strict inequality on its complement. At δ≥1 the counting assertion loses content.

This is an upper bound on charged energies conditional on neutral levels. It does not imply a neutral excitation from low charged states, or either lower spectral gap. Λ is small only in a different regime from exponentially large n in β. The same proof works with any bounded strictly positive spatial multiplier invariant under vertex and flat symmetries, since only the kinetic Gram kernel and those symmetries enter. Search and source context as in AR28, with the character decomposition also used in the prior center and winding work. No independent check or novelty claim.
