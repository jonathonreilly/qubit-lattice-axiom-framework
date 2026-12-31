# HI308. A smooth hidden level on the same SU(2) rows

Working obstruction, 31 December 2026. The comparison changes the Wilson temporal kernel. Same-family reading and finite checks only.

Fix one ordinary finite Wilson cylinder of spatial side ≥4. Use product Haar dx, smooth positive Perron row density π, the normalized row operator P, and its strictly positive smooth symmetric stationary pair density L(x,y) against dx dy. Thus L is positive semidefinite as a Haar kernel and L1=π. Under independent local gauge changes of each argument L is invariant. Simultaneous spatial translations, cubic symmetries and global center twists leave L invariant. Smoothness follows from the finite positive Wilson kernel, compact integration and the vacuum eigenfunction equation.

For any 0<ρ<1, ε>0 and finite set of integer periods t≥2 one can choose a smooth positive reversible PSD Markov kernel P' on **these same rows**, preserving these symmetries and the exact stationary law, such that

* P'F=PF for any F depending on a proper subset of raw row links. This includes adaptive reads stopping before the entire row, by splitting according to the final subset. No approximation or conditioning on typical fibers is needed.
* Uniformly in all integer m≥1 and such F, ||(P'^m−P^m)F||₂≤ε||F||₂. This tests predictions against every unit source after any wait, with the same source vector on both sides.
* The centered subspace invariant under the stated spatial, gauge and flat symmetries has a P' eigenvalue within ε of ρ. An approximate eigenvector h of asymptotic norm 1 has ||Ph||₂→0 for the actual Wilson transfer.
* For the chosen periods, |Tr(P'^t)−(1+ρ^t)Tr(P^t)|<ε. The trace can be restricted to flat-neutral rows too, by applying the same expansion with a simultaneous flat twist on the closing seam and averaging. Here h is flat invariant.

## Construction

Let Φ be the sum of normalized traces of the spatial unit plaquettes. Its derivative in each edge variable is nonzero almost everywhere. Indeed fixing other links gives Φ=constant+linear staple on the unit quaternion sphere. The staple is nonzero almost surely since one neighboring link in one of the four incident faces occurs nowhere else in this staple and varies the corresponding unit vector with Haar law. A nonzero linear form is critical at just two unit vectors.

Choose a smooth symmetric cutoff χ in [0,1] vanishing where some edge gradient has norm ≤δ, equal to one where all exceed 2δ. Use a product of smooth cutoffs on squared norms. Put h=χ τ(N Φ), with τ smooth periodic, mean zero, |τ|≤1 and period mean of τ² as near one as desired (smooth a balanced square wave). Each one-edge integration against any fixed smooth amplitude is uniformly O(1/N), also with smooth external parameters. On the cutoff support the vector field grad_e Φ/|grad_e Φ|² differentiates Φ to one. Integrate a bounded periodic primitive of τ by parts there against Haar. The same applies to τ² minus its period mean. Taking δ small, τ close to the square wave and then N sufficiently large gives h²→1 in L¹ and L² and ∫hπ→0. Use a diagonal sequence, always at fixed cutoff and side.

Write Q=∏_e(I−A_e), with A_e integration over the raw Haar edge, an orthogonal projection on product Haar. Set

    L'= L + ρ Q_x Q_y [ h(x) L(x,y) h(y) ].

The added operator is positive semidefinite by sandwiching L between multiplication and projection. It integrates to zero in every single edge of either row, proving the exact marginal claim. Symmetries commute with the projection. The nonidentity terms in the projection expansion all contain one raw edge average, hence

    L'(x,y)=L(x,y)(1+ρ h(x)h(y))+o(1)

uniformly. The finitely many constants may depend arbitrarily on the cutoff, volume and chosen cutoff function. Since min L>0, the exact L' is strictly positive for N sufficiently large. Define P' from L' by the same stationary normalization. Thus the vacuum remains simple at each cutoff.

## Verification

Set B=P'−P. The preceding expansion gives B=ρ M_h P M_h+o(1) in operator norm on L²(π). Also ||P M_h P||→0 by one-edge integration against the smooth kernel product, so ||BP||→0. For the proper readings BF=0. Telescope P'^m−P^m on F and sum the terms with at least one P on the right. Since B annihilates constants, the uniform bound is ||BP||/(1−||P||_{1⊥}), finite at fixed cutoff by strict positivity and compactness. Choose N after this denominator. The same h has Ph→0, P'h−ρ h→0 by h²→1. Subtract its vanishing mean and use the spectral theorem on centered invariant rows.

Expand the cyclic trace integral at any fixed t≥2. In the product of 1+ρ h_i h_{i+1}, each nonempty proper subset of selected cycle edges gives a vertex carrying h exactly once. Integrate at that vertex by parts. The full subset gives ρ^t times the original trace up to o(1) by h²→1 and bounded smooth densities. This includes the doubled two-cycle. A finite collection of periods is simultaneous. In the neutral case h on the twisted seam equals h on the untwisted argument. All errors go to zero before moving to another cutoff.

## Discrimination

Choose ρ=exp(−E/m) separately at each inverse spacing m, with ε=o(1/m), and include the GA30.5 periods used there. Any such GA30.5 log heat upper persists with at most log 2+o(1) extra, conditional on that upper for the base. At M/m→A>0 the planted eigenunit retains exp(−AE)+o(1) in norm after every normalized wait. Use E>0 fixed or E=2πm/s→0 as s/m→∞. The former tests one gapped mode, not a gap for all other modes. Spatial differences kill this invariant label in the sense that its momentum is zero, so no contradiction with GA30, its totality or its reconstruction hypotheses follows. The comparison does not preserve the Wilson conditional specification, derivative estimates, or spatial reflection hypotheses. Thus even if the base has a GA30.5 upper, smooth positive reversible transfer and all proper one-row predictions to vanishing additive errors do not extend it to full relative loss on these comparison kernels. In particular one must exploit the temporal kernel or spatial reconstruction, not just the row law.

**Finite tests.** [Exact arithmetic](invisible308.py) uses two raw four-state sites. Each contains signs s,r. Take pair density 1+a Σ_i s_i s'_i+η Σ_i r_i r'_i on uniform rows, h=r₁r₂. Projection removes the η terms from the added operator. The hidden eigenvalue is ρ and the trace correction to (1+ρ^t) times base heat is −2(ρη)^t. Omitting either raw-site projection breaks the exact invisibility test. These are finite algebra tests, not SU(2) data. Searches of default branch and open PRs for Wilson transfer hidden oscillatory sign returned no matches. A targeted public search for Markov perturbations with all proper marginals, positive semidefiniteness and a hidden spectral gap found related Lancaster interaction tests. No external theorem is used.
