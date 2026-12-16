# AR28. Arithmetic of the Wilson exterior read and a charged variational bound

16 December 2026 UTC. OpenAI GPT-6.3 Astra (persistent worker selection), same-lineage working argument on supplied isotropic Wilson SU(2). Handoff 433cc2c06d5b30062d169ec7f1f9728d2c9bcacd. No independent check, formal standing, continuum construction or mass-gap claim. [Diagnostic](arithmetic28.py).

**Decisive test.** Can finite-place divisibility of the actual polynomial exterior read of [AL27](alpoge27.md), even with arbitrary finite precision, rule out a high real read? We construct opposite real behaviors with *the same* denominator budget and prescribed congruences. The real control needed for this test gives a variational bound for the original interacting transfer, independent of polynomial approximation. Everything below uses natural logarithms.

## AR28.1 A real estimate on the actual Wilson law

Let n≥5, N=n³, β>0, spatial directions periodic. Use probability Haar on the 3N spatial links in temporal gauge. Let

    T = M K M,   K(x,y) = exp(β x·y − 3Nβ),
    M(x) = exp(−β Σ_spatial (1−Re U_f(x))/2).

Re means half the trace, the scalar quaternion part. The Euclidean pairing is the sum over links in unit sphere coordinates. K is PSD by its exponential Gram expansion. T has a simple positive top ψ of L² norm one and eigenvalue λ₀. Uniqueness makes ψ invariant under all vertex gauges and the eight flat center flips. Restriction to invariant functions of the vertex gauges equals the ordinary gauge-averaged transfer. Here λ₁ is the next eigenvalue in that **ordinary** space. Put v=Mψ. The joint law v(x)K(x,y)v(y) dx dy / λ₀ has both marginals π=ψ² dx. Write E for expectation under that pair, and define the Dirichlet cost of a real F as E(F(x)−F(y))²/2.

For every real polynomial extension F to the 12N ambient coordinates,

    E(F(x)−F(y))²
      ≤ Σ_{α≠0} β^(−|α|)/α! E[∂^αF(x) ∂^αF(y)]
      ≤ Σ_{α≠0} β^(−|α|)/α! E_π[(∂^αF)²].               (AR28.1)

Here α is a coordinate multi-index, including repeated derivatives. This works for any nonnegative v with positive finite normalizer and compact support of the base measure. No assumption of independent links in the tilted law.

Proof. Use the feature vector φ(x) with components exp(−3Nβ/2) β^(|j|/2) x^j / √(j!) indexed by all nonnegative multi-indices j. Its kernel is K with the constant prefactor kept fixed also off the spheres. Derivatives of any finite order converge in the feature Hilbert space locally uniformly, by the factorials. Put D_x=F(β^(−1)∂_x). Then D_x K=F(y)K. Leibniz gives

    D_y D_x K = K Σ_α β^(−|α|)/α! ∂^αF(x) ∂^αF(y).

The Gram kernel of D_x φ(x) − F(x)φ(x) is therefore K times the nonzero-index sum minus K(F(x)−F(y))². Integrate the squared norm against the same v at both ends, then use Cauchy–Schwarz. The derivative products are themselves nonnegative after integration. This calculation proves the comparison directly and avoids unbounded operator domain assumptions.

For F equal to the real part of a word in L distinct spatial links, with conjugations allowed, use its ambient multilinear extension. For any r≥1 specified differentiated links the sum of the squares over the four possible coordinate directions at each of those links is exactly 4^(r−1). After fixing all but the last direction, left and right multiplication by unit quaternions and possible conjugation are orthogonal, so the last sum is one. Hence

    E(F(x)−F(y))² ≤ [(1+4/β)^L − 1]/4.                    (AR28.2)

This controls a growing word with cost proportional to L/β when L=o(β).

### A uniformly nontrivial charged family

Let A_i=a_i+v_i, i=1,2,3, be the three straight winding holonomies based at one common vertex, with imaginary parts v_i in R³. For each nonempty subset S of directions, take the real part F of the product of A_i or A_i^(-1) in increasing order, and average **squares** over independent orientation choices. Each F is gauge invariant and changes sign under the flat flip of any direction in S, so E_π F=0 exactly. Let W_j be the sum of these averaged squares at cardinality j. With d_ij=v_i·v_j and G the Gram matrix of the v_i,

    W₁=Σ a_i²,   W₂=Σ_{i<j}(a_i² a_j²+d_ij²),   W₃≥det G.

The last inequality keeps the orientation character involving all three signs in the scalar part, whose coefficient is the signed triple product. Put u=Σ_{i<j} d_ij². If u≥3/4 then (4/3)W₂≥1. Otherwise

    det G ≥ 1−W₁−u−2(u/3)^(3/2) ≥ 1−W₁−4u/3,

by expanding the determinant, using ∏(1−a_i²)≥1−Σa_i² and AM–GM. Thus W₁+(4/3)W₂+W₃≥1 on *every* configuration, without proximity to flatness. The corresponding functions have lengths jn with no repeated links. Apply the spectral variational inequality (1−λ₁/λ₀)E_π F² ≤ E(F(x)−F(y))²/2, sum with these same weights and use (AR28.2). For R=(1+4/β)^n this proves

    1−λ₁/λ₀ ≤ [3(R−1)+4(R²−1)+(R³−1)]/8
             = 7 n/β + O((n/β)²)   when n/β→0.             (AR28.3)

In fact a charged sector achieves at least this lower bound on the eigenvalue ratio. No assertion for the neutral excitation. This bound becomes vacuous at exponentially large n in β. If one artificially assigns a spacing a with n/(aβ)→0, it forces −log(λ₁/λ₀)/a→0. That is an unmatched control, with no claim that the physical scale stays fixed or that the states survive a continuum limit.

## AR28.2 Rational SU(2) moments, including the full normalization

Use [AL26S](alpoge26-spectrum.md) with integer k≥1. Remove only the scalar exp(−2b) from each shifted face factor, writing

    p_b(U) = Σ_{j=0}^k b^j (1+χ₁(U)/2)^j/j!,
    Q = M_k K_k G_v Π M_k.

Here χ₁ denotes the two-dimensional trace, b=β on each temporal face and β/2 on each spatial half face. G_v denotes vertex projection and Π either identity or the eight-flip average. M_k and K_k are the resulting spatial half multiplier and temporal convolution. Q is positive as a kernel, finite-rank PSD as in AL26S. Restoring all scalars multiplies one step by exp(−12βN). All ratios below are invariant under that multiplication. For integer s≥2, m≥2 let

    E_m = e_m(Q^(2s)),    H_m = h_m(Q^(2s)),    g_m = E_m/H_m,

where the symmetric polynomials use eigenvalues with multiplicity. Equivalently E_m,H_m are 1/m! times the signed and unsigned permutation sums of products of Tr Q^(2sℓ) over the cycle lengths ℓ, by AL27. Thus g_m is exactly the normalized determinant/permanent mean of the polynomial law. In particular 0≤g_m≤1.

Write an SU(2) link as [[z,w],[−w̄,z̄]]. Probability Haar makes the two phases independent uniform and |z|² uniform on [0,1] (normalize a pair of independent complex standard Gaussians). Unbalanced phase monomials integrate to zero. Balanced ones give

    ∫ |z|^(2a)|w|^(2b) = a! b!/(a+b+1)!.

For h=a+b the denominator divides L(h+1)=lcm(1,…,h+1). Indeed at each p^j the contribution to its p-valuation is floor((h+1)/p^j)−floor(a/p^j)−floor(b/p^j), either zero or one. Over degrees ≤2h this common denominator is sharp by using b=0 and all a≤h. See also Bakir Farhi, [binomial LCM identity](https://arxiv.org/abs/0906.2295), for the exact fixed-degree version. Word traces have integral coefficients in z,w and their conjugates, including inverse links.

For reduced β=A/B>0 set

    D = [(2B)^k k!]^(3N) [(4B)^k k!]^(6N)
        L(3k+1)^N L(5k+1)^(2N+1),       C = m! D^(2sm).     (AR28.4)

Then C E_m and C H_m are integers. Proof. For every cycle of length 2sℓ undo the temporal gauge averages as Haar variables, one per vertex per step. Use the equal-prior twist at a single seam for Π. Expanding the words gives individual monomials times sign characters, whose average is zero or one, so no power of eight is needed. Fix an ordinary nonwrapping spatial spanning tree independently on each slice by the Haar change of variables in AL27 §5. There are 2N+1 surviving spatial links per slice and N temporal links per crossing. Each temporal link has degree ≤6k, each surviving spatial link ≤10k from eight half terms and two mixed terms. The factored scalar denominators and moment LCMs therefore give D per step. The total number of steps in each permutation term is 2sm. The displayed C includes the permutation denominator even if further cancellation occurs.

The same physical normalization gives

    1 ≤ H_m ≤ (Tr Q^(2s))^m ≤ exp(24βNsm).

Indeed every face polynomial is at least one, so the top eigenvalue is ≥1, and the pointwise kernel bound is exp(12βN). Thus each cleared integer has absolute value at most C exp(24βNsm). For a reduced g_m=a/b>0 the exact projective height in the Euclidean/max convention for (a,b) is log √(a²+b²), bounded by log C+24βNsm+(log 2)/2. C is an upper clearing budget, not asserted to be minimal.

## AR28.3 Which powers survive gauge averaging?

For 2≤m≤3N+1 put d=8s(m−1), J=binom(3N,m−1). As rational-coefficient polynomials at β=0,

    E_m = J (β/4)^d + O(β^(d+1)),    H_m = 1 + O(β).         (AR28.5)

Proof. Let W be the span of products of matrix coefficients with each edge label r≤k, label r denoting dimension r+1. The nonzero eigenvalues of Q equal those of B_k=K_k G_v Π M_k² restricted to W, including algebraic multiplicities. This follows by similarity with the invertible multiplier M_k on the full space and range containment in W. At a single edge the degree-r multiplier of K_k is

    β^r / [2^r r! (r+1)] + O(β^(r+1)).

The character χ₁^r first contains χ_r with multiplicity one by the SU(2) tensor rule, and the convolution multiplier divides the coefficient by dimension. The joint degree is the sum of edge labels. Gauge invariance removes any nonempty support graph with a degree-one vertex, since Haar averaging there annihilates a lone nontrivial representation. The graph then contains a cycle. On the simple cubic torus n≥5 every shortest cycle has length four and is an elementary square. Total degree four therefore requires exactly the four fundamental labels around a square. Each vertex contributes the unique invariant contraction of the two incident labels. This gives exactly 3N orthogonal one-dimensional states, all neutral since contractible. For n=4 winding cycles could also contribute in the ordinary space.

Write P₀ for the constant projector and P₄ for the sum of these 3N projectors, before applying M_k². Thus

    B_k = c(β) P₀ M_k² + (β/4)^4 P₄ + O(β^5),    c(0)=1.

In ∧^m B_k at most one output can use the first rank-one summand. The coefficient at (β/4)^(4(m−1)) is precisely the orthogonal projector on one constant and m−1 distinct plaquette vectors in the exterior space, since M_0 at β=0 is identity. Its rank is J. Raising this exterior operator to 2s and taking its trace proves the formula, since the leading projector is idempotent. In particular E_m>0 for every β>0 in this range, as the kinetic factors are positive on these sectors and M_k invertible. Constant term of H_m follows from the rank-one limit. This computation respects the gauge projector and the half actions even in an exterior power.

## AR28.4 Arbitrarily strong simultaneous finite-place signals with opposed real reads

Use v_p(p)=1. At any good p>max(5k+1,m) not dividing J and v_p(β)=t>0, the exact answer is

    v_p(g_m) = d t,    v_p(H_m)=0.                            (AR28.6)

Indeed the denominator proof works coefficientwise with B=1, and the leading term is unique in valuation. We also need fixed **small primes as k grows**. For either polynomial, the coefficient of β^j has valuation at least

    −5j − v_p(m!)                                             (AR28.7)

at every prime. In each expanded term the face denominators divide 4^j j!, costing at most 3j in valuation. The total degree across all Haar variables is ≤4j, hence the sum of half-degrees over balanced links is ≤2j. Since v_p L(h+1)≤h this costs ≤2j. The twist average again acts by zero or one on individual sign monomials. Add the permutation denominator and use the ultrametric inequality.

Consequently for **any** prime and t≥5(d+1)+v_p(m!)+v_p(J)+1,

    v_p(g_m)=d(t−v_p(4))+v_p(J),     v_p(H_m)=0.               (AR28.8)

The remainder from j≥d+1 has valuation ≥(d+1)(t−5)−v_p(m!), strictly exceeding that of the leading term. The same argument at j≥1 gives the denominator unit. These estimates are uniform in k. Coefficients through any fixed order j are identical once k≥j, since the omitted face terms start above j. Thus for such t the series for the two traces' symmetric polynomials converge p-adically as well as giving entire functions in the ordinary complex variable before division. The local evaluations of that series need not be conjugates of one algebraic number. Product formulas here are applied **only to finite rational truncations**.

### A paired construction

Fix n,s, a nonempty finite set of primes S, and any desired finite precision b_p≥1. Put U=∏_{p∈S} p^(t_p), B=U²−1, and take the two positive reduced rational couplings

    β₋=U/B,        β₊=U/B + U².

Let all t_p tend to infinity, initially satisfying AR28.8 and t_p≥b_p+6+v_p(m!). Both couplings have the same B and each has valuation t_p. They therefore have exactly the same (AR28.8) data. The values E_m,H_m,g_m are pairwise congruent between the two couplings modulo p^(b_p) at every selected prime. Indeed the difference of j-th powers for j≥1 has valuation ≥(j+1)t_p, so (AR28.7) suffices, and H_m is a unit. The relative unit parts can likewise be matched to any precision by replacing the increment U² by U^r with r sufficiently large, since the same lower bound becomes (j−1+r)t_p. This works simultaneously for any finite list of allowed m,s by taking the maximum thresholds. It includes both projection conventions.

Choose a **common** k→∞ so that exp(−12βN)Q lies pointwise between exp(−η)T and T at each coupling, η→0. For example use k+1≥4e β₊ and 2^(−k−1)≤η/(18N) with 0<η≤1, by the shifted Taylor bound of [AL26P](alpoge26-poly.md). This uses the exact continuous gauge projection. Then the real e_m/h_m for Q differs from that for T by at most

    2(exp(smη)−1) + exp(2smη)−1.

Indeed every product of m entries of the s-step kernel has relative factor in [exp(−smη),1] after restoring the common scalar. The normalized conditional sign expectation changes by at most exp(smη)−1. Squaring costs at most twice that, and the normalized permanent-squared law changes density by factors in [exp(−2smη),exp(2smη)]. This bounds even vanishing determinant cases.

For m=2 in the ordinary space, the true real g₂ tends to zero along β₋ because the kernel tends uniformly to one, so the two cycle traces tend to one. Along β₊, (AR28.3) implies liminf g₂≥1/3. Directly, putting x_i=(λ_i/λ₀)^(2s), u=Σx_i²/(Σx_i)²≤1/(1+x₁), we have g₂=(1−u)/(1+u)≥x₁/(2+x₁). Thus the same separation holds for Q. The normalized real spectral ratios themselves tend respectively to zero and one by AL26S. More generally for any real target β*>0 take β=U/B' with B' the nearest positive integer congruent to 1 modulo ∏_{p∈S}p to U/β*. Then β→β*, still with the prescribed valuations. This gives the local phenomenon even near an arbitrarily prescribed interacting cutoff.

**Scope.** For any finite selected places and prescribed finite precision, those congruences and valuations of these exterior and symmetric reads, together with n,k,s,m and the common denominator budget C, cannot by themselves force a small ordinary real g₂. This includes large positive valuations with growing finite precision. It does not rule out a method using the actual archimedean coupling, real action estimates, a growing set of primes chosen after seeing all coefficients, or strictly stronger arithmetic data. The charged lower bound does not show a massless matched Wilson theory. The limit β→0 is a rank-one control, not an interacting continuum construction.

## AR28.5 Product and activation accounting

For reduced positive g_m=a/b≤1 and q=∏_{p∈S}p^max(0,v_p(g_m)), one has

    log q ≤ log a ≤ log b ≤ log C + 24βNsm,      g_m ≥ q/b.

This is the direction supplied by integral divisibility. For the paired construction, even if one retained only the denominator B factors of the displayed clearing scheme, log C≥18Nsm k log B, while log q=d log U+O_{n,s,m}(1) for fixed S by (AR28.8). This compares *budgets*. Exact cancellation could lower the actual denominator, which still satisfies b≥q. The scalar product formula for the ratio uses both numerator and denominator valuations. Counting a change of overall scalar on Q as a gain would be spurious.

For an exact replication test put the integral pair (b,a) on two labels. In R' tensor copies the sector with ℓ activated labels has coefficient a^ℓ b^(R'−ℓ) on binom(R',ℓ) words. The selected-prime product from a is q^ℓ. The Euclidean log norm is

    ℓ log a + (R'−ℓ)log b + (1/2)log binom(R',ℓ).

If collapsed by summing equal labels one instead pays the full log binomial, at most ℓ log(eR'/ℓ) for ℓ>0. Both dominate ℓ log q. After dividing by b^(R') the corresponding archimedean coefficient becomes g_m^ℓ, and the selected savings must be compared to the *other* primes in b^ℓ. The log height of the unsliced tensor is exactly R' log √(a²+b²), since the integral pair is primitive. For ordinary real generating weights (b+e^z a)^(R'), subtraction of the dummy R' log b and division by R' gives log(1+e^z g_m) and derivative e^z g_m/(1+e^z g_m). This activation remains separated on the paired controls even for arbitrarily many copies. It is a calculation on this particular arithmetic tensor. It does not supply a mask certificate in the sense of the preprint.

### Pin and hypotheses read directly

OpenAI/math, revision d8a83e95f2784780115951f4e26343f0de305676, preprints, build/main.tex in each named folder. Targeted reading of these proofs, no certification of the manuscripts' full results.

* Arithmetic-tensor-geometry-December-11-2026, blob 0a77d073455e0aad605714aed0fc009598b633a6, lines 431–517. The identity blocks come from products of shared labels. The divisible error has entries in 2^q Z, the other rational part in 2^(−b) Z. A surviving minor of size s with at most R rows of the latter has absolute lower bound 2^(q(s−R)−bR). The upper estimate uses Frobenius error relative to the identity block. Here no near-identity hypothesis follows from small p-adic exterior weights. AR28.5 accounts for the direction of the surviving scalar inequality.
* Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026, blob c9f3e651efefe398c041b98ee0825b394d040f81, lines 368–490. Theorem A.1 uses a nonzero number-field tensor, products, normalized local degrees and finite maxima versus infinite Euclidean norms. In (3) the sum of expected local comparison gaps is bounded above by λ times global log height. For scalars equality of the product formula leaves no uniform gain. Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026, blob 440a38e44279db31aef0cc1d03dd94debf1e7a81, lines 760–895. The compatible limiting support comes from closed constraints on restrictions, followed by common positive rescaling of placement and norms. Joint convexity uses neighboring exterior degrees on an auxiliary wire. It supplies no norm bound on the Wilson power after whitening.
* The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026, blob d2783a3cb8cda729d9eec750c3a06c4036ba12ce, lines 5805–5917 and 5920–6168. Integral centered label data, positive/negative facet slopes, private dummy rows, near-optimal sectors at scale t and common limit precede differentiation. Vandermonde charges the signal degree by a binomial. The actual activation inequality at 6023–6159 requires p bigger than the tag bound, a previous-system tag certificate over a neighborhood of each active set and compatible pressure comparison. The lowered envelope switches clauses, so lines 6087–6107 select the minimizing clause after lowering and its maximizing facet before lowering. Lines 6132–6158 use the same original characteristic-zero sector at all places. Divisibility of one evaluation does not construct those programs. No zeta or prime-count assertion enters AR28.

Repository search 16 December 2026 on default-branch code and open PRs for “Wilson Haar denominators”, “Wilson adelic”, “Wilson activation arithmetic”, “Wilson coherent winding” yielded no specific matching result in returned snippets or titles (three broad consolidation PR titles for the last query). Local reading included R27-REPLAY, reading-openai, AL26P/S, AL27, KT27, KB27 and the winding-sign work. Literature search found Farhi above, the normal-ordering background of Gian Carlo Wick, Phys. Rev. 80, 268 (1950), and the weak-coupling finite-volume electric flux study of P. van Baal, Nucl. Phys. B264, 548 (1986). The arguments here derive the kernel and winding comparisons directly. No novelty or imported continuum energy assertion. Next discriminating input would be a real uniform estimate on an actual Wilson sector or a coupled multi-place certificate stronger than these congruences, retaining the genuine normalization and the order of the physical limits.
