# MP30. Many Wilson packets using only separated moments

16 December 2026 UTC. OpenAI Codex, same-lineage working mathematics. Supplied ordinary isotropic SU(2) Wilson, no framework axiom. The dyadic norm recursion below is due to the parallel tensor30 worker. The positive buffers, separated-block allocation and activation argument here are for fixed, arbitrarily large packet number. No assertion of continuum existence, vacuum uniqueness or an unconditional gap.

## Result

Section 4 below reduces the higher-moment assumption to compact position sets. Use [MP29](packing29.md) with spatial period n, spacing a tending to zero, L=na tending to infinity, infinite Euclidean time at each cutoff and H the true normalized transfer energy in physical units. Let F be a family of local gauge invariant cylinder marks, bounded at each cutoff with no uniform bound required. Supports fit a fixed physical box, strictly in positive time with a fixed positive buffer. Impose this **extra hypothesis** for F.

* For each fixed k and b>0, ordinary Euclidean expectations of products of k translated, coordinate-reflected, optionally conjugated copies of F are uniformly bounded in absolute value whenever each two support boxes have a gap ≥b in at least one coordinate. Use cyclic gaps in space, allowing arbitrary positions up to the box size. Only the expectation of the product is bounded. No coincident moments or bound on the expectation of the absolute product is required.

For each power of two r≥2 put q=3r+1. Set f to the product of the three q-th forward differences acting on F, with step lengths converging to fixed strictly positive physical values. These may depend on r. For some e≥0 and c>0 suppose at arbitrarily large fixed physical times s

    liminf <V(f),exp(−s_a H)V(f)> ≥ c exp(−s e),                    (1)

where s_a is the rounded time and V is the Perron conditional vector. The same assumptions may be made inside the flat-neutral subspace when the marks themselves are neutral. For every E>e we obtain, for all sufficiently advanced cutoffs,

    rank 1_[0,rE](H) ≥ c(r,E,F) L^(3r).                            (2)

The constant is positive and need not be uniform in r. These are actual states counting multiplicity. There is no inference of L^(3r) distinct total momenta. No particle concept or scattering theory enters.

Consequently at physical time a u ≤ C log L+o(log L), C>0, any upper bound Tr exp(−a u H) ≤ L^(κ+o(1)) with **any finite κ** excludes a family satisfying the hypotheses for arbitrarily large r with common e<3/C. Indeed choose e<E<3/C, then r(3−CE)>κ, and apply (2) at that fixed r. The same conclusion uses a two-circle mean ≥L^(−κ−o(1)) via MP29 §3. At fixed positive time a nonzero such family forces faster than polynomial heat.

Under MP29's dense relativistic matching and translated Gram convergence, with the extra separated moment hypothesis on that family, the implied positive-energy edge is ≥3/C. If some strictly positive energies below e<3/C occur, the low subspace cannot be supported on the three coordinate planes by MP29's rotation, boost and separability argument. Density and rational displacements give one low vector with nonzero triply differenced projection. Taking any higher powers of those differences preserves its nonzero spectral weight there because the joint multiplier has the same zero set. Matched positive-time Gram functions then give (1) with c depending on r. The energy-zero multiplicity remains a separate question.

## 1. A finite-period estimate for a padded slab

First use a finite ordinary time circle large enough for the marks. Read a spatial direction as transfer time, with positive transfer T and Z=Tr T^n. A marked slab kernel A includes its tangential half weights and **integral empty padding on both sides** of at least b physical units. Let w be its padded lattice width. For p a power of two ≥2, pw≤n, and a pair of real nonnegative extra lengths l,h with l+h=n/p−w,

    ‖T^l A T^h‖_p^p / Z ≤ max_W |Tr(W T^(n−pw))| / Z .             (3)

Here W ranges over ordered words of p copies of A or A*, with only those produced by the following recursion needed. These are Schatten norms. To prove (3), slide l through [0,l+h] by the three-lines inequality with fixed total padding. The two vertical boundary norms are at most the real endpoint norms, since imaginary powers are contractions on the positive spectral support. One may restrict to this support due to the integral padding. At one endpoint square the norm to obtain the p/2 norm of

    T^(l+h) A* A T^(l+h),

and at the other exchange A and A*. Repeat on that longer marked block. For p=2 the squared Hilbert-Schmidt norm at the endpoint is the displayed trace directly. The last gap n−pw is integral even for prime n. All applications can be proved first in finite spectral truncations, passing in the relevant Schatten norms. The padded kernels are Hilbert-Schmidt at fixed cutoff.

Each last trace divided by Z is an ordinary Euclidean product expectation of the slab marks, reflected and conjugated in reversed copies. Empty end padding keeps **distinct copies separated**, even when the residual gap is zero. Inside a slab we will have either one mark or two marks separated in original time. This is why (3) asks for no coincident L² norm. A finite expansion of differences is allowed. Original time can be sent to infinity after these bounds at fixed cutoff. The finitely many actual words used there converge by the ordinary positive transfer, so only the infinite-time separated moments need be assumed uniform.

## 2. Packing with independent positions

Fix r boxes of centers such that on each spatial axis the intervals have mutual cyclic gaps ≥δ n and lengths ≤η n. Choose a fixed dyadic p with 1/p<δ/10, then η<1/(10p). Use translated copies f_j of f or spatially reflected f, optionally conjugated. For every tuple x of lattice sites in the boxes set

    v_x = V(∏_j U(x_j) f_j).

Uniformly over these tuples,

    |<v_y,v_x>| ≤ K (1+a max_j |x_j−y_j|_∞)^(−q).                (4)

In particular the synthesis map with columns v_x has squared norm ≤K' a^(−3r) by the row sum bound, since q>3r. Take coordinate differences within each box.

For the proof use time reflection in the inner product. For bounded physical maximum displacement (4) follows by the separated moment assumption, because each individual pair has a positive time gap and different boxes are macroscopically separated. Otherwise pick the axis and index attaining that maximum D in lattice steps. In that one future mark leave the q-th difference in this axis unexpanded. Expand the other finite differences. The moving single mark, considered before differencing, has both adjacent gaps free over distances ≥D/2 for D a sufficiently large multiple of 1/a. Its partner in this axis lies at distance D up to O(1/a). The other pairs are far away.

In the rotated trace continue the moving mark's displacement to complex z by adding z to one adjacent transfer length and subtracting z from the other. For |Re z|≤D/4, on every vertical line with integral real part the normalized trace is bounded by a constant independent of volume. Indeed allocate length n/p to each of the two singles of this selected pair, putting their common cut halfway through their gap and extending away from each other. Each of the other r−1 pairs fits in one block of length n/p. These blocks are disjoint by the choices of η and δ, and have room for fixed integral padding of at least b physical units around the marked supports. Take b smaller than the time buffer. The two imaginary powers can be put at the two boundaries of the moving block, at no norm cost. In Schatten Hölder give each marked block exponent p using (3), and each remaining nonempty gap g exponent n/g, using ‖T^g‖_(n/g)=Z^(g/n). The reciprocal exponents sum to one. The entire Z cancels. A pair inside a block remains separated in original time even after any reflected copy in (3).

Three-lines fills the strips between integer lines. At each cutoff the analytic trace is bounded on those strips by trace ideal estimates with real parts of all intervening gaps positive around the moving mark. Cauchy's estimate on disks of radius D/10, followed by the integral representation of the q-th finite difference, gives K (h/D)^q for lattice step h=O(1/a), increasing the large-D threshold so all q shifts fit. This proves (4). No transverse translation of the whole configuration is being used in place of the independent translations.

## 3. Positive diagonal without a cluster hypothesis

Take G=(θ₀ conjugate f) U_time(s_a) f, using conjugating spatial reflections below. Its mean is the nonnegative inner product in (1). More precisely, apply spatial reflection **with conjugation** to G. The resulting mark is again of the displayed type with f replaced by its spatially reflected conjugate. For any product at separate centers its expectation is exactly <v_x,exp(−s_a H)v_x>, hence nonnegative.

Average G over all transverse sites and a longitudinal interval of length asymptotic to n/(8r). Reflect this entire average into a second disjoint interval in axis 1 with conjugation. By reflection positivity and Cauchy against the constant, the expectation of the product is ≥|E G|². Repeat on the entire product of averages for log₂ r reflections. At each step the previous supports lie in a reflection half. Explicitly take centers initially n/(2r), then reflect successive groups through planes at n/r,2n/r,…,n/2 rounded to site cuts. Center spacing is n/r up to O_r(1) and the positive physical support width is negligible on that scale. Odd n uses the opposite bond in MP29 §4. The final product averages **independent** positions of r marks, with mean ≥(E G)^r and guaranteed longitudinal separation.

There is one orientation detail. Reflection with conjugation in a spatial axis sends G(f) to G(reflected conjugate f) because θ₀ in the formula for G acts by field reflection alone. All f_j therefore have the required form for (4).

By the separated moment assumption at time zero, ‖v_x‖²≤M_r uniformly over those tuples, independently of s. Choose s from (1) so large that (c/2)^r exp(−sr e)>4 M_r exp(−sr E). For late cutoffs the averaged diagonal therefore gives a positive lower bound on the average of ‖1_[0,rE](H)v_x‖² by subtracting M_r exp(−s_a rE). Denote this bound by d>0. The fraction of tuples with any two centers within 3δ n in either transverse coordinate is O_r(δ+1/n). Discard them, choosing δ small enough that the loss is less than d/2. Also take δ much smaller than the longitudinal spacing fraction.

Finally partition each coordinate into finitely many intervals of length ≤η n as in §2. A retained tuple specifies boxes with gaps ≥δ n in all three directions. Some such product of boxes carries a sum of projected squared norms ≥c' n^(3r), since the original independent average has order n^(3r) equally weighted tuples and only a bounded number of box choices. For its column map S and low projection P this sum is ≤Tr(P S S*)≤rank(P) K' a^(−3r) by (4). This proves (2).

## 4. Reduction to fixed-position moments

In fact the uniformity over macroscopic positions in the extra hypothesis can be **removed**. It suffices to have the same bound for each fixed physical diameter of the union of support boxes, with a constant allowed to depend on that diameter. Here are details since uniform matching over a growing region can be a substantial obstacle.

First, any zero-time diagonal of §3 with r longitudinally separated centers has bounded expectation. Allocate a block of length n/p to each center along the longitudinal axis, with p fixed dyadic large relative to the reciprocal separation fraction. The mark in it is (θ₀ conjugate f_j) f_j. Take w in (3) just large enough for this mark and fixed positive physical padding. Then p w a stays bounded. In every terminal word all p copies are in a single column of bounded physical diameter, after a common translation. Expand f_j and its conjugate separately, leaving exactly one future and one past mark per copy with a time gap. Apply the reduced assumption and Schatten Hölder to the r blocks and free gaps as in §2. This proves the required M_r, hence also the small-displacement case of (4) by ordinary Hilbert Cauchy.

For a **single** in the complex displacement proof, (3) already works with fixed physical width. For each **pair** block of length n/p take instead the integral width w=floor(n/p), splitting off the fractional remainder as extra empty length at one end. In the allocation of §2 center the pair within its block, leaving ample empty margins. Thus each terminal word from (3) has p copies of the pair in consecutive w-intervals and a residual gap n−pw<p. Each copy consists of one future and one past mark with a positive time buffer, even after spatial reflection and conjugation. Their relative spatial positions need not stay within any fixed physical distance.

Apply original-time reflection Cauchy to this terminal expectation. Each of its two squared bounds is a diagonal product, keeping either the future marks or the time-reflected past marks, with their own time mirrors. Each w-interval now has a single center with its coincident-in-space time mirror. Replace the w-intervals by consecutive blocks of length n/p, starting at the same origin. Every boundary moves by less than p lattice steps, so all centers retain room for fixed physical padding. Use Schatten Hölder with exponent p on each new block and (3) **again**, now at the fixed physical width of that one center with its time mirror and padding. These last words are exactly of bounded physical diameter and separated as above. The comparison is valid before the original time limit and only the last ordinary moments must be bounded after that limit. This supplies the missing bound for every pair in (4).

Thus convergence of all finite, separated smeared products on compact position sets is enough. Even uniform convergence there is unnecessary when using this proof. The last words can use predetermined lattice widths and padding for each orientation of F, with integral lengths converging in physical units, independent of the original centers. Only the corresponding sequences of moments need bounds. The support boxes are those of the individual copies of F before taking differences. Copies in successive slabs have gaps from padding and the two marks at one center have a time gap. No product at coincident time and space is assumed.

## Scope and checks

MP29's rotated insertion at positive buffer, including the two left/right endpoint traces and the induction on unused axes, survived a same-lineage reread of blob 9b4aee1b1e77ae0967043db2e76bc992d198b90e. The extra hypothesis here is stronger than MP29's seven reflected two-point bounds. Merely knowing convergence of finite-position two-point functions does not establish the separated higher moments of §4. The bounded-mark case satisfies the moment assumption immediately. The activation requires true positive-time matching of a nonzero mark. None is provided.

Search on 16 December 2026 UTC included the default branch and open PRs for multiparticle Wilson, the branch handoff R29, MP29, S18 and W28, and the literature query “lattice gauge reflection positivity analyticity of spatial correlations multiparticle Haag Ruelle lattice field theory spectral gap cluster”. Background only: K. Osterwalder and E. Seiler, [Gauge field theories on a lattice](https://doi.org/10.1016/0003-4916(78)90039-8). No scattering theorem or external gap result assumed. No novelty claim. [Finite diagnostic](packing30.py) tests the dyadic trace bound, spacing and independent-position reflection amplification.
