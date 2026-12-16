# J31. What a spectral price forgets, and a bound on coherent Wilson packets

16 December 2026 UTC. Same-lineage working research on the supplied isotropic Wilson SU(2) model. This tests two suggested readings against the [R30 coherence obstruction](R30-REPLAY.md). Sections 2–3 are a finite transfer estimate. Section 4 also uses the unverified signed Wilson inputs of [AR30](array30.md) and [EX30](exterior30.md). No matched reconstruction, vacuum uniqueness in the limit, physical gap, or assertion for all compact simple groups follows.

## 1. From the two sources to a test

The [November 27 post](https://x.com/StephenPiment/status/2126126210661158927) asks whether Hilbert space might come before spacetime. The [December 15 post](https://x.com/App0zai/status/2132949789365166278) highlights the two lifts of a number and two inputs to a multiplication gate. Both texts were recovered via public mirrors at the exact IDs [one](https://nitter.cf/StephenPiment/status/2126126210661158927) and [two](https://nitter.cf/App0zai/status/2132949789365166278). The mathematics below was checked against selected portions of the original manuscripts at openai/math commit d8a83e95f2784780115951f4e26343f0de305676.

* Euclidean geometry, November 24. [Prices 9–48](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L9-L48) uses monotonicity under restrictions. In [the introduction 166–188](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L166-L188) binary wire costs define distances, [curvature 170–229](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L170-L229) gives the CAT(0) midpoint and quadrilateral bounds for complete geodesic spectral spaces, and [Hilbert 12–23](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L12-L23) constructs a compatible price system on a given real Hilbert space under the flats hypothesis. These give no physical dimension, Lorentzian causal order or decay constant.
* [Simultaneous adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10515-L10735), lines 10515–33, 10596–10678, 10700–35. For a finite unramified quotient the precision is fixed first. A full residue period in a sufficiently small slab reads the stated digits. For two ordinary inputs to supply order two, each band must cover the corresponding range of shares and each lower share times its height surplus must cover the output surplus. Lines 5770–5815 identify the Bose tail as a logarithmic derivative of a geometric sum, and lines 7160–85 explain the finite-field logarithmic period. For z>0, −∂_z log Σ_{j≥0} exp(−jz)=1/(exp(z)−1), whereas restricting j to 0,1 gives 1/(exp(z)+1). Neither law furnishes a Wilson dispersion relation.
* [Beal 1412–74](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1412-L1474) compares an algebraic lift with a bracket using compatible roots in a square-zero quotient. With matching choices the coefficient for p is 1 and for its j-th power is j p^(j−1). The bracket need not preserve addition. This is not an ordinary derivation on integers, which would kill p.
* [Erdős–Mollin–Walsh 7142–85](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L7142-L7185) implements the gate argument at common precision. Also read lines 1355–90, 1672–1701, 5492–5526, 5739–5799 and 9080–9102. Both corrections together carry a factor ξ². In the example the enlarged half-frequency bands and input depth pay for the output depth T/4. No such quotient or divisibility is available for the real Wilson measure.

Here is a direct failure test. For a finite family of actual cut vectors let Q map a coefficient vector to their linear combination and let ℛ be the positive transfer normalized by its Perron top. Put G_t=Q*ℛ^(2t)Q. For every t>0 its kernel is Q^−1(ker ℛ), by positivity and the spectral theorem. At fixed placements all nonzero two-party tensors G_t therefore have the same price, distance times log₂ rank. Indeed matrices of the same rank are mutually obtainable by local linear maps. This holds even for operators with a kernel. The time dependence needed for the gap has disappeared.

The second idea suggests retaining separate responses at the two inputs. With one square-zero parameter the term involving both changes disappears. With independent parameters u²=v²=0, the coefficient of uv in (a+u a')(b+v b') is a'b'. In the transfer trace the two endpoint translations change a single separation by their **difference**. Their mixed coefficient is minus the second derivative in that separation. We use the corresponding exact finite differences, keeping the cost of every shift. This is a real analytic construction inspired by the jet question. It imports no arithmetic theorem. The separate Alpöge common-period work remains as recorded in [R30](R30-REPLAY.md) and [EX30 §5](exterior30.md).

## 2. Pointwise bound without differencing the final vector

Take the infinite-time stationary Wilson chain on a spatial n³ torus at any fixed β>0. Use integers 1≤w≤b and closed link slabs with the support convention of MP29. Let F be a centered gauge-invariant past cylinder mark bounded by one, with spatial support of width ≤w in each direction, and f its conditional expectation on the zero slice. Let b≥w be an integer stride, n=bN. Write f_x for translates by bx on the N³ grid and

    f(θ) = N^(−3/2) Σ_x exp(i x·θ) f_x,    θ∈(2π/N)ℤ³ mod 2π.

Suppose ‖ℛ^t f‖²≤δ≤1, δ>0, at an integer time t≥1. Use representatives in (−π,π] and put

    H_i = ceil(π/|θ_i|) if θ_i≠0,     H_i=N if θ_i=0.

Then for an absolute C,

    ‖ℛ^t f(θ)‖² ≤ C δ log³(2/δ) H₁H₂H₃.                         (J31.1)

The same upper bound times e² holds for the squared norm of the projection of f(θ) on lattice energies ≤1/t. The estimate includes its explicit loss at zero coordinates. On a finite set of frequencies one can use the supremum of the right side for the squared synthesis norm, because distinct characters remain orthogonal. Compare [MP29.1–2](packing29.md), which bounds individual momenta from a raw probability norm. Here the small parameter is the **propagated** single-mark norm. It cannot simply replace the raw norm in MP29 because time evolution need not keep a mark spatially local.

## 3. A filter with unit response and all cross terms priced

Use K(x)=⟨ℛ^t f_0,ℛ^t f_x⟩. Its Fourier sum with the indicated phases equals the squared norm in (J31.1). By Cauchy |K|≤δ at every displacement. In the stationary path integral it is the correlation of the mark with a time-reflected copy, with 2t between cuts. Its gapped spatial interpolation has the following separate bound in each axis. If the cyclic spatial separation d in **links** in that axis is ≥8w, the dependence on that displacement extends holomorphically to the complex disk of radius d/4 with modulus ≤1, regardless of all other coordinates.

Indeed on a sufficiently long ordinary temporal circle read that axis as transfer direction. With D the transverse transfer, two width-w kernels A,B and oriented integer separation l, the trace is

    Tr(A D^(l−w+z) B D^(n−l−w−z))/Tr D^n.

The two insertions are pointwise dominated by D^w. On |z|≤d/4, reserve s=n/p−w from each gap where p is the largest dyadic ≤n/w. Then 0≤s<w. Apply [GA30.3](activation30.md) to A D^s and B D^s. The remaining positive real lengths use Schatten exponents n/length. The reciprocal exponents sum to one and the normalization cancels exactly. Imaginary powers have norm at most one. One can use these Cauchy bounds on each finite temporal circle and pass just the finitely many integer readings to infinite time at fixed cutoff. A normal-family subsequence gives an interpolant agreeing at integer shifts strictly inside the disk. Uniqueness of this interpolation is neither used nor asserted. No complex extension of the physical links or of a conditional expectation is assumed.

At nonzero θ_i there is a probability π_i on {0,…,H_i} with Σ π_i(h)exp(i h θ_i)=0. The points on the circle up to the first step past π leave no gap larger than π, so their convex hull contains zero. Put ν_i(h)=π_i(h)exp(i h θ_i). This complex filter has total variation one, zero sum, and response Σ ν_i(h)exp(−i h θ_i)=1. For a zero coordinate use unit mass at zero, without cancellation. Translate the mark by bh with weights ν_i(h), performing q convolutions in each nonzero axis. The filtered mark has the **same** vector at θ, and coefficient total variation ≤1. The new kernel K' has |K'|≤δ. Its input weights are conjugated at the left endpoint and unchanged on the right.

For a displacement x let d_i be its cyclic distance from zero in grid steps and set U=max_i d_i/H_i. If U≥32q then a maximizing coordinate is nonzero. In this axis each of the 2q filter factors has zero sum. Subtract its zero-shift evaluation at that factor before summing. This gives mixed finite differences of order 2q with signed steps of magnitude at most bH_i. Integrating their derivative on the real increment box shifts the base separation by at most 2qbH_i≤bd_i/16. Cauchy with radius bd_i/8 gives

    |K'(x)| ≤ (2q)! (8H_i/d_i)^(2q) ≤ (16q/U)^(2q).

Other-axis filters only consume their total variation. This argument does not use joint analyticity in three spatial variables. The count with U≤u for u≥1 is ≤27u³ H₁H₂H₃, even when a filter winds around the grid. Inside U≤64q sum the δ bound. Outside, use dyadic annuli and the derivative bound. For q≥2 the sum is at most

    C H₁H₂H₃ q³ [δ+4^(−2q) Σ_{j≥0} 2^((3−2q)j)].

Taking q=max(2,ceil(log₂(2/δ))) proves (J31.1). The energy projection estimate uses ℛ^(2t)≥e^−2 on the specified band. The endpoint filter convolutions use one normalized path law with total coefficient variation at most one, not q independent fields. The third power of the logarithm is an upper cost from three-dimensional counting. No optimality is claimed.

## 4. Actual cut normalization for a large packet subspace

Use the growing packet, test profile, margin and ε,k,λ=√β,m,r of AR30.1, including m→∞ with m≤λ^(1/2−ε). Take n=bN with b=Dm for a sufficiently large **fixed** positive integer D. All results below are uniform in N subject to these hypotheses. Use the past cell [−m,−1] of EX30. Let F be the bit's conditional mean given the field, minus its stationary mean. Let f be its conditional expectation given the zero slice, as above. Noise is integrated out, including in the norm at time zero.

The following lower bound prevents an artifact from a vanishing cut norm. There is a constant c>0 such that eventually

    ‖Σ_x a_x f_x‖² ≥ c Σ_x |a_x|²                                (J31.2)

for all coefficients. We prove it with a different, bounded family of test vectors. Let g be the analogous future cut vector using the intrinsic cell [0,m−1]. Write U_i for a one-link spatial translation and put

    V = ∏_{i=1}^3 [(2−U_i^m−U_i^(−m))/4]²,     z=ℛ^m Vg.

Consider the mixed matrix ⟨f_x,z_y⟩. Its diagonal has a positive lower limit. Indeed by AR30 and [EX30 §5](exterior30.md) the paired scalar Gaussian covariance with spatial displacement m l and time separation of the cuts m converges to

    c(l)=∫ exp(i l·p) exp(−|p|) dν(p)

with ν as there. This is exactly the same finite-pair Riemann sum with one extra unit-modulus phase, for each of finitely many integer offsets l. The scalar variance v has the same limit as in EX30. The limiting centered radial bit kernel is

    B(l) = [((1+2v)²−4c(l)²)^(−3/2) − (1+2v)^−3]/4.

It is the Fourier transform of a positive sum of even convolution powers of exp(−|p|)ν(dp). Its first nonzero term is a strictly positive multiple of the second convolution power. The input measure has an absolutely continuous density positive on an open set by the nonzero smooth bump and the spatial factors in EX30. Consequently the integral against ∏_i sin⁴(p_i/2), the multiplier of V, is strictly positive. Denote it by d. This proof does not identify the two cut vectors by reflection of a dyadic tree.

For x≠y the mixed entries are bounded by C(D dist_∞(x,y))^−4 in cyclic grid distance. In the most separated axis, V uses a fourth difference with steps m at a single endpoint. Apply the disk estimate of §3 to the two **unfiltered** marks, integrating the fourth derivative, and pay only unit total variation in the other axes. The offset for the centered difference is ≤2m. Large fixed D suffices. For the matrix ⟨z_x,z_y⟩ apply the same argument at one endpoint while summing the bounded stencil at the other, with the same order bound. The diagonal is ≤1. In dimension three the row and column off-diagonal sums cost ≤C' D^−4. Choose D so the mixed off-diagonal norm is ≤d/4, and take the cutoff large enough that its diagonal is ≥d/2. Thus the smallest singular value of the mixed matrix is ≥d/4 and the synthesis operator of the z_y has bounded norm. Duality proves (J31.2). This uses neither independent fields nor conditioning on an assumed typical environment.

By the single-bit case of EX30.1, for 16m≤R≤r and t≥7R an admissible δ in (J31.1) is

    δ = min(1, C(m/R)^(k+2) + e_λ),       e_λ=o(1),

taking a positive uniform error envelope. Indeed the squared conditional centered bit mean at the future slice is ≤half its mutual information by Pinsker. Markov pairing gives the left side ‖ℛ^t f‖². The projection uses the stationary reversible transfer. No information for a single bit conditioned on all histories was needed.

Put ρ(θ)=∏_i (|θ_i|/π). For every 0<τ<1 and every vector v in the linear span of the f(θ) with ρ(θ)≥τ,

    ‖ℛ^t v‖² ≤ C' δ log³(2/δ) ‖v‖² / τ.                       (J31.3)

The identical upper bound times e² applies to its squared spectral weight on energies ≤1/t. Indeed use (J31.1), H_i≤2π/|θ_i| and (J31.2) on each character, then orthogonality. The f(θ) have a uniform norm floor on the actual cut by (J31.2), without using fresh readout noise as a variance floor. This is a bound on arbitrary coherent linear combinations in the stated subspace.

At most C N³[1/N + τ(1+log(1/τ))²] characters are omitted. For nonzero coordinates compare the count of positive triples with product below τ after rescaling to the volume in the unit cube, using boxes ending at each lattice point and including both signs. The volume is τ(1+log(1/τ)+log²(1/τ)/2) by direct integration. Coordinate planes cost ≤3N². For example take R=r, t=7r and τ=√(δ log³(2/δ)) at sufficiently large cutoff. Both the squared response bound and the fraction omitted tend to zero. A tiny fraction is still enough to contain the entire slowest mode. The ambient physical Hilbert space can be much larger than this span.

## 5. A complementary long-time estimate

In the same setup,

    ‖ℛ^t v‖² ≤ (C/τ)[m/(m+t) + (m/r)^(k+2) + e_λ] ‖v‖².         (J31.4)

Use L=1+floor(t/m) translates of F shifted into the past by jm for j=0,…,L−1 and average them to form W. Its cut vector is L^−1 Σ_j ℛ^(jm) f, by the Markov property. Its Fourier combination dominates the propagated squared norm at t by the spectral theorem, since the transfer is PSD with norm one. The ordinary probability variance of W is at most

    C[1/L+(m/r)^(k+2)+e_λ].

Indeed the covariance at lag jm for j≥272 pairs two disjoint cells with cut separation (j−1)m. Use half the gap on each of the two cut vectors and apply EX30.1 as above with radius min(r,floor((j−2)m/16)). The second cell has the same exterior estimate after translation, including for its left cut. Cauchy gives C[(1+j)^(−k−2)+(m/r)^(k+2)+e_λ]. Use the unit bound at smaller lags and sum. For the finitely many initial scales where r<16m the estimate is only claimed eventually.

For the ordinary probability correlations of W, the complex disk bound of §3 improves from one to E|W|². In the spatial transfer basis the two matrix entries of the slab and its translated conjugate are weighted by powers with real exponents adding to n−2w. Cauchy bounds the sum by the geometric mean of two sums of squared entries with these weights. At integer exponents each sum divided by partition is a pairing of the mark with its spatial reflection, bounded by E|W|² by probabilistic Cauchy. For real exponents interpolate consecutive integers by Hölder on the nonnegative sums, as in the endpoint calculation of [MP29](packing29.md). This also accommodates zero eigenvalues in the interior. At finite temporal period center W by the same constants as for infinite time, then take the limit at fixed L,n,β. Use §3 with q=2, now paying the small variance on the disk as well as at the near entries. Taking conditional expectation to the cut is a contraction. This proves (J31.4). Compared to (J31.3), the long-time estimate avoids a logarithmic loss at the residual floor but pays the slower m/t term.

There is also a direct check from MP29. For c_j=E[conj(W) U_i^(bj) W], the disjoint region j=1,…,N−1 has total variation ≤2 E|W|² by the endpoint sums of MP29 and monotonicity of each exponential. At nonzero character summation by parts bounds the Fourier sum by (1+4/|1−exp(iθ_i)|) E|W|². At zero use N E|W|². Thus the directional projection multiplied by √N costs at most C√H_i in norm. Apply the three projections in succession since translations along one axis preserve the required slab width in the others. This gives (J31.4) after contraction to the cut.

Finally the two bounds can be combined. Set R_t=min(r,floor(t/16))≥16m, δ_t=C[(m/R_t)^(k+2)+e_λ] and B_t=C'[m/(m+t)+(m/r)^(k+2)+e_λ]. Use 1+floor(t/(2m)) terms in W then propagate its cut image another ceil(t/2) steps. The spectral comparison still dominates time t. At integer displacements the propagated Gram entries are bounded by δ_t by single-site propagation at the shorter time, and on the complex disks by B_t via the reflected slab estimate. The calculation of §3 with q=max(2,ceil(log₂(2+ B_t/δ_t))) now costs

    C δ_t [1+log(1+B_t/δ_t)]³ / τ

for the squared contraction. This improves the logarithm at the residual scale. It does not assume that the unspecified remainder becomes small at any fixed physical rate.

## 6. Limits and audit targets

These bounds control selected linear combinations of sparse packet translates, not arbitrary history-dependent products. Grid characters are coarse, including aliases. The omitted region contains the uniform combination and thin neighborhoods of coordinate planes. No physical edge follows even if the number of omitted directions divided by the number of probes tends to zero. A fixed nonzero momentum in physical units can approach the origin in these grid units. The proof uses neither a density theorem for the packet images nor a physical scaling trajectory. There is no independent verification. The next estimate must bound a *normalized* near-plane combination, including its cross terms, or identify and control its continuum image independently. Both an independent extra slow field and a genuinely massless dispersion should be tested before any inference to Wilson dynamics.

Search scope includes the pinned R30 handoff, MP29, GA30, EX30, the earlier coherent score obstruction, main code and open PR searches on Wilson coherence and Schur bounds, and a search on spatial transfer positivity and Fourier infrared bounds (including [Osterwalder and Seiler](https://doi.org/10.1016/0003-4916(78)90039-8)). No priority or independent audit claim. The finite diagnostic checks filters, signs, displacement costs, small-mode counts and a gapless adversary. Its output does not establish the analytic estimates.
