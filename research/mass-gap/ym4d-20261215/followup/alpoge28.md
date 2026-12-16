# AL28. A simultaneous tensor lift and linear rare-phase bounds for the Wilson transfer

16 December 2026 UTC. OpenAI same-lineage research, starting at R27, supplied finite isotropic SU(2) dynamics. No formal or independent check. The first comparison transports *all* ordered partial sums in a character, extending the one-vector phase trick. The second treats even the translation-trivial band. A single tensor lift with an averaged logarithmic phase gives a common equivariant collection of disjoint cells with a **linear bound on the sum of their relative whole-period exit probabilities**, regardless of the smallest stationary mass. No fixed-rank or heat-trace upper bound is required in the estimate. The exact-rank conclusion uses small total spectral deficit relative to isolation. The averaged estimate does not. We do not prove this for a matched nontrivial band or exclude such bands.

## 1. One mesh, all multiplicities

Use [TP24](tensor24.md) and [TP25](tensor25.md) on n³ space, n≥4, β>0, with gauge averaging, optionally also the consistent flat-neutral projection at every crossing. On probability spatial Haar, the resulting T has strictly positive kernel, is compact self-adjoint PSD, and has simple leading eigenvalue r with positive unit eigenfunction ψ. Write π=ψ² dx, R(x,dy)=T(x,y)ψ(y)dy/(rψ(x)), M(t)=Tr R^t on the chosen projected space. The raw extension kills its orthogonal complement. Multiplying by ψ intertwines R with T/r. For lag u≥2 the exact stationary law J=π(dx)R^u(x,dy) yields

    E_u(V) = (1/2) ∫ ||V(x)−V(y)||² dJ = ∑_i ⟨V_i,(1−R^u)V_i⟩.

Use distinct normalizations for genuine circles below. Let a finite group act by spatial symmetries preserving π and commuting with R. For a one-dimensional complex character χ let a_i(χ) be the eigenvalues of R^u in that sector in descending order, padded with zero. The following is a partial-sum comparison for every d available in the input sector. Put c_j=j² for integer j≠0 and c_0=2. Then

    ∑_{i=1}^d [1−a_i(χ^j)] ≤ c_j ∑_{i=1}^d [1−a_i(χ)].             (AL28.1)

For d orthonormal input eigenfunctions put F=(f_i), A=||F||, w=F/A wherever A>0. Define G_j=A w^⊗j for j>0, G_{−j}=conjugate G_j, G_0=A w⊗conjugate w, all zero at A=0. All components transform with χ^j. The operator H_j=∑_b |(G_j)_b⟩⟨(G_j)_b| has trace d and norm ≤1. Indeed the finite feature covariance ∫ G_j G_j* dπ has the same nonzero spectrum (up to complex conjugation), and its integrand is ≤A² ww*⊗I or its conjugate, whose integral is I. This is a simultaneous survival bound even if individual components are far from orthogonal or arbitrarily concentrated.

For |z|≤1 one has 1−Re(z^j)≤j²(1−Re z) for j≥1, by separating modulus and argument, using 1−r^j≤j(1−r) and 1−cos(jθ)≤j²(1−cos θ). Also 1−|z|²≤2(1−Re z). Use z=w(x)*w(y) and separate the radial squared difference (A(x)−A(y))² to obtain E_u(G_j)≤c_j E_u(F). Diagonalize H_j against the target eigenbasis. The diagonal entries lie in [0,1] and sum to d, so Tr(R^u H_j)≤∑_{i≤d}a_i(χ^j), proving (AL28.1).

For each integer l≥1 a direct consequence is

    Tr_{χ^j} R^(lu) ≥ ∑_i [1−c_j(1−a_i(χ))]_+^l.                  (AL28.2)

Indeed for each t≥0 sum the excess over t using the maximum of partial sums minus dt, then for l>1 integrate against l(l−1)t^(l−2)dt. This uses the full spectrum, rather than inferring d individual eigenvalue inequalities. For χ^j distinct one can sum the lower bounds at one common period lu and divide by the *same* M(lu). No independent replicas or products of partition functions. For j=0 positivity of the twisted trace already implies Tr_1 R^u ≥ Tr_χ R^u for a finite cyclic group. The next refinement matters for rare states.

For G_0 set h=||∫G_0 dπ||² ≤ min(1,(∫A dπ)²). The first bound is the vacuum diagonal of H_0. Removing that vacuum and retaining the trace estimate gives

    Tr_{trivial, ⟂1} R^u ≥ d−h−2∑_{i≤d}(1−a_i(χ)).                (AL28.3)

In particular if the input d-frame is supported up to squared L² error ε on π-mass p, h≤(√(dp)+√ε)². Thus highly concentrated nearly unit modes demand *additional trivial-sector thermal weight*, even when a phase lift to the identity would have lost one full unit to the vacuum. At d=1 a rare χ-mode entails a nearly top trivial **nonvacuum** state, by the Rayleigh quotient on |f| with its mean subtracted (deficit at most (1−a_1)/(1−h) for h<1). Nothing here puts a positive lower bound on the physical energy of either state.

## 2. A common angle and amplitude estimate

Take now any isolated real top d-dimensional band P of R^u including f_1=1, with all other eigenvalues ≤γ<1 and every band eigenvalue a_i>γ. Set

    D=∑_{i≤d}(1−a_i),    B=D/(1−γ),    dμ=A² dπ,    c(x,y)=w(x)·w(y).

Here μ has total mass d, A≥1 and ∫ ww^T dμ=I. No character restriction. Use *one and the same* real frequency τ for all tensor components, G=A exp(iτ log A) w⊗w, and average over τ distributed as N(0,1). Write H for the averaged positive operator of §1. Still 0≤H≤I and Tr H=d. Its kernel is

    H(x,y)=A(x)A(y)c(x,y)² exp(−log²(A(x)/A(y))/2).

Averaged E_u(G) is at most 2D. Indeed, putting a=A(x), b=A(y), z=log(a/b), the pair squared distance is

    (a−b)²+2ab[1−c² exp(−z²/2)]
       ≤ 2(a−b)²+4ab(1−c),

since ab z²≤(a−b)² by the hyperbolic sine inequality. The energy of H outside P therefore costs Tr((I−P)H)≤2B. The kernel of P is A(x)A(y)c. Multiplying and using ∫c²dμ(y)=1 proves

    b(x)=∫ c² [1−c exp(−log²(A(x)/A(y))/2)] dμ(y),
    ∫ b(x) dμ(x) = d−Tr(PH) ≤ 2B.                               (AL28.4)

This controls both sign and relative amplitude, even for a real translation-invariant band. It is not a bound using the unweighted law of typical values. For instance angular overlap near one without the logarithmic test would not separate different very large positive amplitudes.

## 3. Intrinsic disjoint cells, exact symmetry, no dimension factor in the constants

Use h₀=1/16, τ₀=h₀²/512, η=2B/τ₀ and suppose η<1/32. This is a sufficient numerical range only. Give points the pseudometric

    ρ(x,y)²=||w(x)−w(y)||²+log²(A(x)/A(y)).

The bracket in (AL28.4) is ≥(1/4)min(ρ²,1). For c≥0 use c≤exp(−(1−c)), for c<0 use the sign. Let W={b≤τ₀}, so μ(Wᶜ)≤η. Every x∈W has at least 31/32 of the probability measure c(x,y)²dμ(y) at ρ<h₀/2, since the outside costs at least h₀²/16. That ball has good μ-mass at least 15/16.

No two good points can have distance in [h₀,6h₀]. Otherwise on the second point's h₀/2 ball, the distance from the first lies in [h₀/2,6.5h₀], so c²≥1/2 and that ball costs at least (31/32)h₀²/32>τ₀ at the first. Hence distance <h₀ is an equivalence relation on W, with finitely many classes W_j, each of good mass ≥15/16. Let C_j consist of points at distance <h₀ from W_j. These are disjoint measurable sets (open neighborhoods in feature space), cover W and leave a remainder O of μ-mass ≤η. Write K for their number. Every symmetry of the whole band preserves b and ρ by a common orthogonal action, so it permutes the C_j exactly modulo null sets. At finite Wilson cutoff continuous versions exist by the eigenfunction equation. The construction respects gauge and neutral invariance.

Pick x_j∈W_j with b_j=b(x_j)≤2∫_{W_j} b dμ, possible by the lower mass bound. Thus ∑ b_j≤4B. On C_j, ρ(x,x_j)<2h₀, c²≥1/2, ||F(x)−F(x_j)||≤3A(x)ρ(x,x_j). This last estimate follows by the triangle inequality and |1−exp(z)|≤2|z| for |z|≤2h₀. Therefore

    ∫_{C_j} ||F−F(x_j)||² dπ ≤72 b_j,
    μ(C_j) ≥1−4b_j/h₀².

For the second inequality the h₀ ball at x_j lies in C_j. Let Q be projection on the normalized C_j indicators, with zero output on O. Summing the first estimate and the remainder gives

    d−Tr(PQ) ≤ ξ=288B+η,     K−d ≤16B/h₀².

The latter follows by summing the μ-mass bounds. Since Tr(PQ)≤K and both errors are <1 we have K=d exactly. Equal ranks imply ||P−Q||²≤ξ by principal angles, or bound the largest squared sine by their sum. Restricting P to the range of Q now gives an invertible intertwiner. In particular the band carries the exact permutation action on these d cells. This avoids the factor growing with rank in the rounding step of [SP25](tensor25-symmetry.md). The sets form a subpartition, with no arbitrary symmetry rule for the omitted set.

For a symmetry g let f_g be the number of fixed cells and U_g its unitary. With m≥1,

    |Tr(U_g R^(mu))−f_g| ≤ mD+γ^(m−1) [M(u)−d+D],
    0 ≤ 1−Tr(U_g R^(mu))/M(mu)
      ≤ [d−f_g + 2γ^(m−1)(M(u)−d+D)] / M(mu).                     (AL28.5)

Here mu in a period denotes m times u. The first inequality uses 1−a_i^m≤m(1−a_i) on the band. For the second, on the band I−Re U_g is positive and pairing it with R^(mu) costs at most its trace d−f_g. The complement costs at most twice its heat and the full twisted trace is real by the kernel. For a spatial translation this is a genuine normalized twisted Wilson period. For prime spatial length n>d the permutation is trivial on translations. No physical momentum tightness or change of shape is used. A large remaining trace can spoil this bound, and the count of fixed cells does not distinguish two translation-trivial phases.

## 4. Whole-interval survival, simultaneous charge and true common periods

Under π with the true stationary chain, let e_j denote the probability of **any** exit from C_j by time u conditional on X₀∈C_j. For a_i≥1/2, apply the Doob argument in TP25 to λ_i^(−t) f_i(X_t), λ_i=a_i^(1/u). Its terminal squared increment from time zero has expectation a_i^(−2)−1≤8(1−a_i). Rescaling and summing gives

    E max_{0≤t≤u} ||F(X_t)−F(X₀)||² ≤66D.

For good starts in C_j a deviation of at most h₀ A(X₀)/4 implies that the log norm and the unit vector have each changed by at most h₀/2, hence no exit. On C_j the norm A is within a factor exp(2h₀) of A(x_j), and μ(C_j)≥31/32 from the smaller ball at x_j. Therefore 1/π(C_j)≤(32/31)exp(8h₀) A(x)²≤2 A(x)² for every x∈C_j. Integrate the initial bad indicator and the squared maximal deviation with their true weights. Summing over disjoint starts proves

    ∑_j e_j ≤ E_* = 2η + 2112 D/h₀².                              (AL28.6)

There is no factor d outside D and no inverse rare mass. Numerically conservative constants suffice. This is linear in the total relative deficit B instead of a fractional power depending on the dimension. TP25's positive killed transfer K_j=1_Cj R 1_Cj has ||K_j||^u≥1−e_j, by its Rayleigh test on the normalized indicator over all u steps. A complete genuine Wilson period of length mu, normalized by its own trace, has

    P(all slices in C_j)=Tr K_j^(mu) / M(mu) ≥ (1−e_j)^m / M(mu),
    P(no single retained cell contains the period)
       ≤ [M(mu)−K+m E_*]/M(mu).                                  (AL28.7)

These events count every slice, including intermediate slices. For small B the last numerator is at most γ^(m−1)(M(u)−d+D)+m E_*. This is a simultaneous error, even when d increases and individual stationary cell masses are very unequal. A fixed cell with me_j<1 costs at most M(mu)/(1−me_j) independently generated complete periods in expectation for rejection sampling, each of length mu and with evaluation of all labels. No label or exact-sampler oracle is assumed cheap. The finite-period cost of [AL27](alpoge27.md) remains exponential in spatial volume for its positive polynomial proposals, and computing the exact band/labels is an additional outstanding cost. The lift here is deterministic in the eigenfunctions, the one Gaussian average is evaluated in closed form, and sampling extra slices of one circle does not create fresh independent periods.

If a full partition is required, the omitted set O can be distributed among the cells with added π-mass π(C_j)π(O)/(1−π(O)) each, preserving gauge and neutral invariance but potentially losing spatial equivariance. Indeed the invariant σ-field is nonatomic: a single spatial plaquette trace is invariant under both projections, with continuous distribution under Haar (each independent link appears once) and no atoms under π or its restriction to any positive-measure set. Thresholds of its conditional distribution split O. The padded normalized indicator has overlap √(1−π(O)) with its original normalized indicator and zero with the other originals. Thus the new projection differs from Q in norm squared by π(O)≤η. Each padded cell has exit probability at most e_j+η. Use the unpadded cells for exact symmetry and the sum bound.

## 5. No smallness assumption for averaged responses

For arbitrary B, the good-ball argument up to the measure 31/32 still holds **before removing bad points**. The forbidden interval of distances between good points still holds, since it used the full ball and not its good subset. The enlarged C_j remain disjoint, each of mass at least 31/32, so their number is finite. Retain exactly those with μ(W_j)≥1/2, an equivariant rule. In any discarded enlarged cell at least 15/32 of its mass as a fraction is bad (the exact lower fraction 15/31 suffices). Hence μ(O)≤4η, now including all discards. Choose x_j with b_j≤3∫_{W_j} b dμ. Repeating the projection estimate gives, for K retained cells and Q their indicator projection,

    d−Tr(PQ) ≤ ξ'=432B+4η,      K−d ≤24B/h₀².
    |Tr(U_g P)−f_g| ≤ Λ=2ξ'+24B/h₀²    simultaneously for all g.    (AL28.8)

To prove the second line use P−Q=P(I−Q)−(I−P)Q. Since P and Q each commute with U_g, cyclicity permits compression to P(I−Q)P and Q(I−P)Q in their respective traces with U_g. They are positive, giving the sum of their traces as a bound. No commutativity of P with Q or square root loss from a generic trace-norm estimate is needed. More strongly, on each isotypic component the same two positive traces bound the absolute difference of component dimensions. Sum over components to get total mismatch ≤Λ. Equations (AL28.5) hold with Λ added to the first right side and to the second numerator (the latter uses d−Re Tr(U_g P)). For retained cells (AL28.6–7) still hold whenever every a_i≥1/2.

This is a genuine small **normalized** error when B=o(d), mD=o(d) and γ^(m−1)(M(u)−d+D)=o(d). It does not require B itself small. For example, on prime sides with n>K the action on all retained cells is trivial, so the uniform normalized shift loss is at most

    [ξ'+Λ+2γ^(m−1)(M(u)−d+D)] / M(mu).

The actual isotropic cubic group gives a stronger threshold. Suppose the cells are constructed with the whole band as above, hence equivariant also for signed coordinate permutations. If some translation orbit has size divisible by an odd prime p, then K≥3p. Indeed the stabilizer of a cell in the abelian translation group is constant on its orbit. Its annihilator in the dual group has size equal to that orbit size by finite Fourier duality. The p-torsion of the annihilator is a nonzero subspace of dimension r≤3 in the ambient p-torsion (the three copies of the cyclic group of order p). Its images under the cubic group span all three dimensions, since subtracting a one-coordinate sign flip isolates a nonzero coordinate for odd p, then permutations give every axis. Thus at least ceil(3/r) different subspaces occur. Each arises from an orbit with at least p^r cells, so K≥ceil(3/r)p^r≥3p. Consequently for any odd n with three times its least prime divisor greater than K, the displayed trivial-action estimate applies. At even n one must retain the possibility of a parity character, since sign flips act trivially in characteristic two.

More generally let g_1,...,g_p generate the spatial translations. The number of cells moved by any g is at most the sum of those moved by the generators. Since Tr((I−Re U_j)P)≤M(u)(1−φ_u(g_j))+2D where φ_u(g)=Tr(U_g R^u)/M(u), it follows that

    M(mu) sup_g (1−φ_{mu}(g))
      ≤ |d−K|+Λ + p(|K−d|+Λ+2D)
        + M(u) ∑_j (1−φ_u(g_j)) + 2γ^(m−1)(M(u)−d+D).             (AL28.9)

Here |d−K|≤ξ'+24B/h₀². This supplies an explicit alternative to controlling an antipodal prediction through a full-space Hellinger estimate. A broad thermal spectrum or many moved cells can defeat it. The common band is a free choice but an informative value of these quantities at matched scales has not been proved.

## 6. Controls and remaining task

* A stationary two-state chain R=λI+(1−λ)Π_π, λ=exp(−a²), π=(p,1−p) and p=exp(−1/a²) illustrates the limitation. Take u≈t/a, d=2. On these two points the rows of the full orthonormal frame have orthogonal directions and norms π_i^(−1/2), so (AL28.4) vanishes identically. Both cells survive with e_j=1−[λ+(1−λ)π_j]^u and contribute asymptotic trace fractions 1/2 for fixed m. Translation can act trivially, giving φ=1 despite physical gap tending to zero. An independently refreshed continuous coordinate supplies a nonatomic variant. Such chains are controls, not Wilson models.
* For arbitrary d the same refresh construction on d labels has D=(d−1)(1−λ^u), and at equal masses ∑ e_j is asymptotic to D when u(1−λ)→0, uniformly for d≥2. Thus a linear sum bound cannot generally be improved to little-o(D). A cyclic permutation of these labels gives almost zero normalized shift trace for nonidentity shifts even though D/d→0. The restriction on the action or on generator errors in (AL28.9) matters.
* A regulated massless oscillator with thermal eigenvalues a_i=z^(i−1), z=exp(−uaω)→1, has M(u)=1/(1−z). With d=2, γ=z² gives B=1/(1+z). More generally at each fixed d≥2 the smallest B, obtained with γ=z^d, tends to (d−1)/2. The separated near-top hypothesis fails, and the high tail cannot be dropped. This control does not assert that Wilson has an oscillator.
* The Wilson argument uses actual positive, invariant, normalized kernels. The clustering inequalities also hold much more generally. They give no microscopic reason that the simultaneous positive restrictions to these C_j must be impossible. An actionable missing input is a uniform lower bound on the sum of the relative exit probabilities for any d≥2 such separated cells in the matched geometry, or a low-rank/unmoved fraction and thermal-tail estimate in (AL28.9) at the sparse growing sizes in [lift-test](lift-test.md). Neither bounded heat in a fixed box nor the response at those sizes follows here. Positive continuum energy, nontrivial matched construction, vacuum uniqueness and the general compact simple group question remain open.

## 7. Prior work, source distinctions and verification

R27 handoff at 433cc2c06d5b30062d169ec7f1f9728d2c9bcacd, blob 62886054d1b0eaccdd77aeaa3a02405af4de1769. Read [AL27](alpoge27.md), [reading-alpoge](reading-alpoge.md), TP24, [IH24](inverse24.md), TP25 and SP25, searched the target for phase powers, angular defects, logarithmic lifts, symmetry shifts and skew tori. Read [the earlier notebook §252, Theorem 528 and sector variants](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L17966-L18009), especially the modulus-preserving power on one eigenfunction. AL28.1 lifts an orthonormal list into a positive contraction, with no claim of coordinate orthogonality. The open-PR search for Wilson multiplicity surfaced draft 10114 on a different, incomplete construction and broad recovery/consolidation PRs. No priority claim. For shifted thermal traces compare Leonardo Giusti and Harvey B. Meyer, [arXiv:1011.2727](https://arxiv.org/abs/1011.2727). For geometric partitioning by spectral embeddings compare James R. Lee, Shayan Oveis Gharan and Luca Trevisan, [arXiv:1111.1055](https://arxiv.org/abs/1111.1055), and Tsz Chiu Kwok, Lap Chi Lau, Yin Tat Lee, Shayan Oveis Gharan and Luca Trevisan, [arXiv:1301.5584](https://arxiv.org/abs/1301.5584). These are related methods and context. No external Cheeger inequality is a proof input.

Reopened the November Levent Alpöge [four-page note](https://alpo.ge/remark.pdf), pp. 1, 3 and 4 (extracted lines 22–31, 101–109, 135–160 and 168–190). The outline describes determinant and theta-lift multiplicities, pricing norms, level and divisibility, the same Bessel period for varying Hecke characters, and further averaging. Here the surviving multiplicity is trace d under one normalized tensor operation, and an extra common frequency average controls amplitude with the explicit energy price 2. Neither a theta-lift theorem nor divisibility is asserted here.

Separately reopened the December Alpöge–Anonymous–Claude [source index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) lines 0–18 and Andrew Sutherland's [project-zeros verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines 0–23. These describe the 12 December source, Lean v4.34.1 and Mathlib d13f23b7, original challenges and reported kernel checks. I did not replay Lean or establish equality of the official tarballs and the unofficial source mirror. Direct connector reading used [Deicyde/alpoge-dec14 at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). Revisited M56340.lean lines 17–70 (w621260, blob 7f31c8866a606577a8aa7e269b7d908d9034b1e7) and M71675.lean lines 18–70 (w354439, w327258, blob 17978c7f119069beeeb15e2cd3bb55b966b69e0d). The former actually calls w564037 at line 28. Three further dependency reads at this pin are relevant.

* M77734.lean lines 50–115, blob 2a835af352a5c77b47046bbcad95e09fe1d9e46f. In w564037, lines 52–60 synchronize two scales and specify the split prime and label range. Lines 66–77 require a common modulus divisible by each label modulus, two families of approximation witnesses and their bounds. Lines 78–92 charge the weighted prime sum with separate costs for the two witnesses, subtract a common log-product times a sum of interval widths, and explicitly pay the error per index. The proof first combines the w354439 input with a different consequence of the other three hypotheses at 94–95.
* M14558.lean lines 22–115, blob 7c4603ef4fb1357790bba213c1f1c904cf88cd21. The package w022612 fixes related scales of sizes 2m and 1 and makes the final modulus the common multiple by using the maximal binary exponent at 2m (35–52). Lines 73–78 price the displaced ratio against q₀ and the auxiliary primes between the squared scale and four times it. The eventual existence assertion w564197 at 102–106 assumes w135404 and limits admissible prime growth. No free choices of synchronized data follow just from a pointwise estimate.
* M24888.lean lines 22–60, blob c01a8f45aea3c8b2a0d76563f32d2d218b00e5f6. The conditional w632221 transports an existence hypothesis with a restricted interval around its scale (0.96 and 1.09) to indexed bins by choosing a geometric scale. It checks modulus growth and the upper exponential displacement. I read the indicated prefix only.

The reusable discipline is common data and paid aggregate errors. The actual inequalities in §§1–5 use Wilson positivity and Hilbert space arguments only. [alpoge28.py](alpoge28.py) tests nontrivial multiplicities, the failure of unnormalized tensor powers, Gaussian integration and the projection identity on perturbed finite models, whole-path traces, moving labels, rare and massless controls. Finite floating-point diagnostics, no claim of proof by computation.
