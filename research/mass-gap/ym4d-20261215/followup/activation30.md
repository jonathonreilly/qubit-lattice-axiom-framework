# Growing products on a single Wilson lattice (GA30)

16 December 2026. Supplied ordinary isotropic SU(2) at arbitrary β>0, finite periodic spatial side n and infinite time at fixed cutoff. Same-lineage working proof. This changes [MP29](packing29.md)'s sufficient bound from one on **heat** to one on its **logarithm**, with a different growth threshold and bounded local probes. The needed large-volume bound on the logarithm remains open.

## A finite inequality

Use the actual vacuum Hilbert map V from future gauge-invariant cylinders, with the ordinary positive vacuum and normalized transfer R=T/||T|| as in MP29. A real probe F of sup norm ≤1 fits inside a spatial coordinate box of widths at most w₀ links, time extent arbitrary finite. With translations U_i by one spatial step define

    G = ∏_{i=1}^3 [(I−U_i^{h_i})²/4] F,      w ≥ max(1,w₀+2 max h_i),
    M=floor(n/(10w)),      c_t=⟨V(G),R^t V(G)⟩,     Z_j=Tr R^j.

Take positive integer steps h_i,w and M≥2. Use grid points 0,10w,...,10w(M−1) along each direction. For integers u≥t≥1 and every even 2≤r≤M, with one absolute C≥1,

    Z_{2u} ≥ (M/(Cr))^(3r) c_t^(2ru/t),                              (GA30.1)
    c_t ≤ [Ce(2+log Z_{2u}/3)/M]^(3t/(2u)).                         (GA30.2)

Here e is the exponential base. The left side in the second estimate involves a single local state. The heat uses the full positive time evolution on the gauge-invariant space. The estimates also hold in the flat-neutral restriction for flat-invariant probes. All vectors used then remain in that space. No mass-gap, mixing, scale matching or spectral isolation input enters.

## Simultaneous bounds on translated insertions

Work first on an arbitrary ordinary temporal circle long enough for the probes and their time reflections, and read a spatial axis as transfer direction. Denote this unnormalized transverse transfer by D, partition by Z=Tr D^n. D is compact, PSD, with nonnegative bounded kernel by the Wilson crossing (PT20.1 without bits). A width-w slab with an arbitrary bounded mark of magnitude ≤1 gives a kernel A dominated pointwise by D^w, including half tangential weights. The mark can include many insertions on the same slab. A need not be self-adjoint.

We give the fractional padding argument from the parallel tensor lane. For any dyadic p≥2 with pw≤n and s=n/p−w,

    || A D^s ||_p ≤ Z^(1/p).                                      (GA30.3)

For p=2 use Tr(A* A D^(2s)) and pointwise domination of A* A by D^(2w), since 2s is an integer. For 2s=0 use the squared Hilbert-Schmidt integral. For larger p square the norm to get ||D^s A* A D^s||_{p/2}. It is at most ||A* A D^(2s)||_{p/2} by interpolation on the strip between all padding on either side, with equal endpoint bounds by adjoints. Indeed test against finite-rank dual contractions, imaginary powers have norm ≤1, and use the scalar three-lines inequality. Zero modes may be removed for positive powers, with support projections on strip edges. The case s=0 needs no interpolation. Induct on p with A* A and 2w. This avoids inferring arbitrary Schatten monotonicity from pointwise domination.

Take 2r spatial centers with repetition. Consider the expectation H of the product of their translated G marks, any of which may be reflected in time. In a single axis list the distinct grid positions cyclically. Positions with multiplicity ≥2 are grouped, with the whole G product in one slab. At each singleton i replace the difference in this axis by a continuous displacement z_i of the base slab, keeping the differences in the other axes. Thus A_i contains no difference in the selected axis at a singleton. All slab marks still have magnitude ≤1. The displacement is defined only through the rotated trace, replacing the empty gap following slab i by

    D^(l_i−w+z_{i+1}−z_i),

where l_i is the distance between consecutive distinct centers in links and nonsingleton shifts are zero. This gives the true expectation divided by no further factor when the trace is divided by Z and the shifts are integers 0,h,2h. Here h is the step of the chosen axis. All spatial support intervals use the same origin convention. No interpolation of physical links is assumed.

For each singleton let d_i=min(l_{i−1},l_i) and use |z_i|≤d_i/4. Empty gaps have real lengths ≥l_i/2−w≥4w. Take p the largest power of two ≤n/w. Reserve s=n/p−w<w from each following gap. The remaining powers with real lengths b>0 have Schatten n/b norm Z^(b/n); imaginary parts do not increase it. The reciprocals of all these exponents and one 1/p per slab sum to one, since real shifts telescope. Thus (GA30.3) and Hölder bound the normalized trace by 1 on the whole polydisc. There are at least two Hilbert-Schmidt insertions when displacements are needed. Positive real parts give operator-norm holomorphy of the gaps by the spectral theorem. With a sole occupied position simply use |H|≤1.

Return to the second differences simultaneously. At each singleton 2h≤w≤(2/5)(d_i/4), so iterated Cauchy estimates bound the mixed second derivatives on the real displacement rectangles by ∏_i 2!(8/d_i)^2. Integrating twice over [0,h] for each and dividing each by four bounds |H| by a product of inverse squared nearest distances in grid units, up to an absolute factor per point. Repeated positions have zero nearest distance and need only the trivial factor. More precisely if D_{ij} is the cyclic grid distance from label j to its nearest other label in axis i, counting duplicates,

    |H| ≤ C₀^(2r) ∏_{j=1}^{2r}(1+D_{ij})^(−2)

for each axis i, e.g. C₀=4. Grid wrap only lengthens the physical last gap. Apply the geometric mean of the three bounds to |H|². The resulting exponent per factor per axis is 4/3.

## Counting and common-period amplification

Choose all 2r labels independently on the product grid. These are independent **locations**, not independent Wilson samples. In one axis the expectation of ∏(1+D_j)^(−4/3) is ≤(C₁r/M)^r. Anchor label 1 at one of M sites, order the remaining labels cyclically in at most (2r−1)! ways and use nonnegative integer gaps summing to M. Ties can overcount. Bound each nearest factor by the sum of its two neighboring gap factors. In each of 2^(2r) terms at least r distinct gaps occur, since each gap serves at most two points. Keep exactly r and sum these freely at cost ≤4^r by integral comparison. For given values of these r gaps, the others have at most binom(M+r−1,r−1) choices. Dividing by M^(2r) gives the claim since (2r−1)!/(r−1)!≤(2r)^r and r≤M. Three independent coordinate counts give

    E_locations |H|² ≤ (Cr/M)^(3r).                               (GA30.4)

One may use C=64 C₀². These bounds survive the infinite-time limit at fixed n,β by the ordinary positive transfer. For a tuple X of r grid points let v_X=V(∏_{x∈X} G_x), counting multiplicities. Define the positive finite-rank operator B=E_X |v_X⟩⟨v_X|. Then Tr B≤1 and Tr B²≤(Cr/M)^(3r) by (GA30.4) applied to two tuples with one reflected. In the stationary ordinary law,

    Tr(B R^t) = E_field [(M^(−3) Σ_x (θ_time G_x)(τ_t G_x))^r] ≥ c_t^r.

Here τ_t shifts into the future. This is Jensen on a real scalar with even exponent. No clustering, removal of collisions or conditioning on a good environment is used. Spectral Jensen for u/t≥1 on the diagonal weights of B (pad missing mass at zero) now gives Tr(B R^u)≥c_t^(ru/t). Hilbert-Schmidt Cauchy proves GA30.1. Put X₀=M c_t^(2u/(3t))/C. Taking r=2 floor(X₀/(2e)) gives log Z_{2u}≥3(X₀/e−2), trivial also for X₀<2e. Rearrangement proves GA30.2.

## Limits and discrimination

Let a→0 and L=na→∞ in fixed units, with aw bounded above, and choose displacements converging to fixed positive physical lengths. Suppose along a matched sequence

    2au ∼ C_* log L,    log Z_{2u} ≤ L^(δ+o(1)),    0≤δ<1.         (GA30.5)

At t approaching fixed positive physical time T in the sense at→T, GA30.2 gives limsup c_t≤exp(−3(1−δ)T/C_*). A fixed uniform bound on F other than 1 only changes the prefactor quadratically. Thus any matched family of such vectors has no limiting spectral weight below 3(1−δ)/C_* after the indicated differences, by letting T tend to infinity **after** taking the limit. No convergence at growing physical time is assumed. The same exclusion holds for uniformly square-integrable raw families by clipping: if E[|F|² 1_{|F|>b}] tends uniformly to zero as b→∞, then the OS contraction and the difference norms bound the norm error uniformly. For any E below the indicated threshold, the clipped low-energy norm squared is bounded by exp(at E) c_t for that clipped probe. Take limsup in cutoffs then T→∞ at fixed b, then b→∞. This proof needs no convergence of the clipped probes themselves.

With a dense such family, convergence of translated positive-time Gram functions and the separable relativistic reconstruction in MP29 §2, the spectral projection strictly below the threshold is supported at spatial momentum zero: use all rational displacements (second differences have the same zero set as first ones), then rotations. Boosting any strictly positive-energy vector there would give uncountably many orthogonal rays, impossible by separability. This leaves the zero-energy space. Neither uniqueness of its vacuum nor nontrivial matching follows. In particular the bounded-probe hypothesis is stronger than MP29's reflected-norm premise. A zero-energy tensor factor invisible to spatial differences is not detected.

For example **every polynomial heat bound** at this period would give δ=0, as would log heat growing polylogarithmically. For the one-particle massless control in MP29 the trace is only polynomial. It cannot realize the bounded local product, reflection and matching hypotheses together with its gapless spectrum and vacuum cyclicity. For a genuine free massless Bose control with nonzero modes 2πj/L, remove the zero oscillator. At period τ=C_* log L, the cube 0<||j||∞≤L/(12τ) contributes at least −log(1−exp(−1)) per mode to log heat. This violates GA30.5. An independent two-level sector of energy L^(−2) changes log heat by at most log 2. This again tests the missing vacuum hypothesis.

The [L29](lift29.md) bounded two-circle read p satisfies 1/Z_{2u}²≤p≤1/Z_{2u}. Thus a lower bound exp(−L^(δ+o(1))) on p suffices. The proof above spends r insertions on one common trajectory, with a factorial location cost in each axis. It is not an iid estimator of p. At p≥p₀, the bounded read has variance ≤p, so ceil(1/(ε²p₀η)) independent pairs suffice by Chebyshev for relative tolerance ε and failure probability η, assuming exact draws and exact marginalized arcs. This can still cost stretched exponentially many pairs. The logarithmic error budget in MA29 may likewise be replaced by O(L^(δ+o(1))) for transfer of GA30.5 to neutral Wilson, under its other premises.

## Attribution and prior scope

Parallel tensor and packing attempts supplied the isolated displacement mechanism, dyadic padding and product activation. Lead integrated a growing simultaneous displacement and squared Gram bound. The same-lineage adversarial reader checked padding and cyclic gap counting. Earlier [MP29](packing29.md) used a single packet. Searches of main, open PRs (Wilson transfer momentum multiplicity) and the research notes found no matching growing-product bound in the returned material. The construction is related to reflection positivity and chessboard estimates. No external chessboard theorem is assumed. No novelty or formal standing claimed.

Reused the separate source records [OpenAI](reading-openai.md), [Alpöge](reading-alpoge.md) and [MA29](marks29.md). Direct reads in openai/math at d8a83e95f2784780115951f4e26343f0de305676, under preprints in the respective build sources. Euclidean intro.tex 55–100 concerns multiple copies at one position and contraction of placements. Arithmetic main.tex 2085–2117 repeats binary wires to enforce simultaneous distances with loss O(1/j) before passing to a limiting flat. Adelic main.tex 470–505 distinguishes separate local approximants from their common height bound. Simultaneous main.tex 957–995 repeatedly balances off-diagonal weights at the midpoint. Dedekind main.tex 6069–6138 selects the minimizing clause after lowering, the maximizing facet before lowering, and one characteristic-zero sector. Here a single tuple measure and B must survive all axis comparisons. Choosing sparse tuples independently at each axis would not give GA30.4 for the activated B.

Separately read [Alpöge](https://alpo.ge/remark.pdf) p.4 items 8–10,12,14–16, iterated theta lifts, cost, multiplicity and common Bessel period. The distinct [December verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines 0–6 reports Lean checks. Continued with the unofficial Deicyde/alpoge-dec14 mirror e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92, Arithmetic/project-zeros/src/P/M24888.lean 88–112 (growth inequalities and scale choice), M77734.lean 93–112 (two witness constants and common enlarged scales). No official archive comparison or Lean replay. The added multiplicity here is paid by the actual collision count. No arithmetic result supplies GA30.5. Next obtain an actual Wilson upper bound for log heat at this aspect, or bound the trace paired only with this family in a way that controls the same low modes.
