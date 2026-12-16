# CF28D. Small-step simultaneous projected and stout updates

R28 same-lineage addendum to [CF28](coarse28.md), 16 December 2026 UTC. Its Wilson law, source record and proof dependencies apply. Here is a discrete extension of its density estimate (11) which addresses iterative mixing across longitudinal positions. One can use the resulting V for plain products or for the further single cross-section projection (1) there. A single cross-section projection after flow had no small-weight restriction. **Iteration in the present extension does require a uniform small-step assumption.**

Let one update on the finite torus send each link q to one of

    Π(q + s S),       exp(s Im(S q^(−1))) q,

where S is a bounded real linear combination of the oriented three-link staples with the same endpoints as q, built from the old field. The coefficient bound is absolute, s ≥ 0, and every link is updated simultaneously. These are SU(2) projected APE-type and exponential stout-type maps in quaternion conventions. Use spatial-only or restricted-slab staples for the corresponding support statements. Identity updates are allowed. For any finite list of such steps with 0≤s_j≤s₀, a fixed sufficiently small constant, the conclusions of CF28 hold with t replaced by sum s_j and adjusted constants. Use the same time-translation and reflection conventions across slices when invoking the spectral and reflection statements. For support and graph estimates the individual small steps may otherwise vary.

## Uniform inverse bound and its Jacobian

Take orthonormal invariant frames on each unit sphere, with left multiplication as the generating action. For a single step F, its frame Jacobian J has 3 by 3 blocks and J = I + s B. The entries B_pq and their first two frame derivatives are bounded uniformly, vanishing unless p,q and every differentiated site are in a fixed neighborhood of p. Indeed the update is a uniformly smooth function on a fixed finite local product of spheres times a small interval of s, and J(0)=I. Choose s₀ small enough that |q+sS|≥1/2 throughout, and use Taylor in s. All reference volumes here are product Haar in orthonormal frames.

Use the matrix norm given by the larger of the maximal row sum and maximal column sum of exp(d(p,q)) times the block operator norms, d as in CF28. It is submultiplicative by the triangle inequality. Thus ||B||≤C independently of volume. Taking s₀ C≤1/2 gives K=J^(−1) by a convergent Neumann series with ||K||≤1+C' s. In particular F is a local diffeomorphism with positive determinant by continuation in s. On the compact connected product of simply connected spheres this is a global diffeomorphism: its image is open and closed, proper local diffeomorphisms are coverings, and a connected covering of a simply connected space is trivial.

For a scalar h let N(h) be the maximum of the sup of its single-link first derivatives and the sup over i,j of exp(d(i,j)) times its second ordered frame derivative norm. Use the operator norm of the two directional arguments on each ordered pair. The change to intrinsic Hessian affects only the diagonal by a bounded multiple of the first-derivative norm since the invariant connections on the unit spheres have bounded coefficients. Do this conversion just at the end of the iteration.

For a=log det J we have N(a)≤Cs. In fact the first derivative in link i is tr(K D_i J) and the ordered second derivative is

    tr(K D_j D_i J − K (D_j J) K (D_i J)).

The first derivatives of J are O(s) with row and column sites both within a fixed radius of the derivative link. The second derivatives require both differentiated sites in that neighborhood. Thus the first trace and the first term of the second trace have boundedly many entries and vanish where required. For the last term the two K blocks connect a bounded neighborhood of i with one of j, at cost at most C exp(−2d(i,j)). Every trace has a bounded number of terms after localizing the differentiated blocks. There is no volume multiplier.

For G=F^(−1), the scalar chain rule gives

    N(h ∘ G) ≤ (1+C s) N(h).

Indeed use the columns of K evaluated at G for the single derivatives. In the second derivative the term with two K factors and the second derivative of h costs ≤(1+C's)² N(h) by the weighted column sums. The other term differentiates a K factor using D_v K=−K(D_v J)K and the chain rule through G. Its norm for links i,j is at most

    N(h) sum_(u,v,p,q) |K_up| |D_v J_pq| |K_qi| |K_vj|
          ≤ C s exp(−d(i,j)) N(h).

Here sum u by the column bound, use that p,q are within bounded distance of v, and charge the weight exp(d(i,j)) to the q,i and v,j columns up to a fixed factor. Ordered derivatives in invariant frames use this exact formula even though the frames do not commute.

The true new log density is (h−a) ∘ G. Consequently its N norm plus one is at most (1+Cs)(1+N(h)), enlarging C. Initially N(−βH)≤Cβ by plaquette locality. Iteration proves (11) with K = C(1+β) exp(C sum s_j). The continuous and discrete estimates are for arbitrary finite volumes at each cutoff. Combining this with CF28 §§1,3,4 yields the same all-degree erasure and stationary consequence, including growing iteration counts if the total step size satisfies that estimate. No assumption that a smeared lattice action is Wilson is made.

## Why the step restriction matters

On one isolated plaquette let θ in (0,π) be its class angle. For a single staple per link and simultaneous updates to all four edges, its new signed angle in the original plaquette frame is

    θ − 4 arg(1 + s exp(iθ))              projected,
    θ − 4 s sin θ                         exponential.

Indeed cyclically transport the plaquette to the start of each oriented edge. The forward staple times the inverse edge is the inverse of that cyclic plaquette. For a reversed edge inversion gives the same oriented update. Transporting the four correction factors to the common root gives four identical commuting rotations. The new signed angle has derivative at zero (1−3s)/(1+s) or 1−4s, respectively. For s=1/2 it is negative near zero and positive near π with an interior root mapping a nonidentity plaquette to identity. Since every flat configuration is fixed and the updated configuration is then flat, the map fails injectivity. This example uses restricted face updates. It rules out an unrestricted diffeomorphism assertion based on the update syntax alone, not every larger step in the full lattice.

[Finite diagnostic](coarse28-discrete.py) compares actual noncommuting four-edge updates against these class formulas, a large-step failure, and a weighted Neumann bound. The projected staple reference and the distinction from continuous Wilson flow are recorded in CF28 §6. The exponential map is defined directly above. All conclusions are author-side estimates. No bound at fixed physical smoothing radius or gap follows.
