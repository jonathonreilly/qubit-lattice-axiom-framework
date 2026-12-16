# Comparing different local trees before reflection

OpenAI Codex lead, 15 December 2026. This working unseeded Wilson estimate compares rooted **sums** on translated and reflected trees. The purpose is to compute the entire reflected Gram matrix of bounded local marks, including the diagonal. A single common-frame calculation with two translates would only identify a cross pairing in general.

Use the isotropic four-dimensional pure $SU(2)$ law on even periodic sides $L,L,L,T_0$ with $T_0\ge L$, or take infinite time first at fixed spatial parameters. Take $\lambda=\sqrt\beta\to\infty$ and dyadic integers $m\to\infty$ with
$$
        m^2\log^2(2m)=o(\lambda),\qquad L/m^2\to\infty.           \tag{D15.1}
$$
On finite periods take $T_0\ge\log\beta$ to use the stated elementary moments. On the cylinder this condition disappears after passage to infinite time. Thus the finite-cube version needs $L\ge\log\beta$. Use only [ward10](ward10.md), [signed11](signed11.md), [stokes11](stokes11.md), and the unequal-period extensions of the rectangle and face moments in [plaquette14](plaquette14.md), including (M12.2) of [mixed12](mixed12.md). No trace seed or perimeter14 estimate is used.

## An arbitrary subrectangle in a tree cell

Use axis-ordered dyadic paths to basepoints, allowing a permutation of axes and choosing either direction in each coordinate throughout a tree. A cell is a half-open interval product of sites, and reflection maps its site set to another interval product. The root corner in a reversed axis is its last site. A rooted field $F$ at a basepoint means $\lambda$ times the imaginary part of its oriented spatial plaquette conjugated by the corresponding path product.

Consider a planar rectangle of basepoints of any spatial face type inside a four-cell of side $a\le C m$ with that tree, in the plane of the two face directions. We claim
$$
             \left\|\sum_{v\in P} F_v\right\|_2
                \le C'(a+a^{5/2}/\lambda)\le C'' a .              \tag{D15.2}
$$
The constants may depend on the fixed size multiple. For clarity, use a recursion on every nonempty intersection of the basepoint rectangle with a planar dyadic square in this cell. At side $b$ compare the imaginary boundary rooted at its **geometrically lower** corner to its up to four children. That corner and the nonempty child corners are basepoints within the same parent four-cell. The boundary cancellation of stokes11 works with unequal widths and heights by concatenating the same words, omitting empty rows or columns. The change of frame to a child's corner uses the two tree suffixes and the connecting sides. These suffixes may start at the upper time corner and may run in decreasing axes. The sum of powers $5/8$ of their segment lengths is $O(b^{5/8})$ by geometric decrease. Sorting the loop after canceling its common trunk therefore costs at most $C b^{5/4}/\lambda$ in fourth norm by (M12.2), also for reversed segments. A child boundary obeys the same bound, including a far edge just beyond the basepoint cell. The scaled quadratic error per node is at most $C b^{5/2}/\lambda$ in second norm by Hölder. There are at most $(a/b)^2$ such nodes at each dyadic size, so summing is geometric. The leading scaled boundary costs $O(a)$ in second norm by (W10.6). This proves (D15.2).

Let $f_v$ be scalar with magnitude $\le C m^{-2}$ and first and mixed planar differences $\le C m^{-3}$ and $\le C m^{-4}$ respectively. Restrict the four-cell to any axis-parallel subbox of sites. In a planar section use two successive finite summations by parts, expressing the restriction in lower rectangle indicators via mixed differences after extending by zero beyond its upper edges. The total absolute coefficient is at most $C(m^{-2}+a m^{-3}+a^2m^{-4})$. There are at most $a^2$ transverse choices. Thus on this intersection $I$
$$
              \left\|\sum_{v\in I} f_v F_v\right\|_2
                               \le C' a^3/m^2.                   \tag{D15.3}
$$
One can remove the common trunk without changing the vector norm. This argument uses no smoothness of the jump of the indicator at the subbox boundary.

## Hybrid paths

Suppose two trees $A,B$ contain the tested support in root cells of a common dyadic side $S\asymp m$, with arbitrary relative offsets and choices of axis directions. The same proof allows a tree to be extended to that size by attaching prefixes, translating the final comparison by the corresponding common rotation. For each tested site $v$ and dyadic $a\le S$, follow the path in $A$ to its side-$a$ corner, take an axis-ordered connector to the corresponding corner in $B$, and follow the remaining $B$ suffix to $v$. At $a=1$ this is $A$. At $a=S$ it is $B$ with a common connector between roots. Denote the latter's adjoint rotation by $O$. Then
$$
      \mathbb E\left|\sum_v f_v F_v^A-O\sum_v f_v F_v^B\right|
                  \le C\,m^2\log(2m)/\lambda .                   \tag{D15.4}
$$

Indeed compare $a$ and $2a$ on each intersection of an $A$ child cell and a $B$ child cell of side $a$. Both hybrid paths have the identical final $B$ suffix there. The preceding products are constant throughout the intersection. After dropping their common $A$ trunk their relative rotation differs from identity in second norm by $O(a/\lambda)$, by sorting the two connectors and the two parent-to-child pieces with (W10.6). Every piece has boundedly many straight segments of length $O(a)$, since the corresponding cells overlap. The change in the summed field on the intersection therefore costs $O(a^4/(m^2\lambda))$ in first norm by (D15.3) in the $B$ tree and Cauchy–Schwarz. Each cell intersects at most $2^4$ cells of the other grid at the same size. The number of pieces is $O((m/a)^4)$, including at boundary cells. Summing the costs proves (D15.4). Taking absolute values separately at every basepoint before comparing the fields would generally give the inadequate $O(m^3/\lambda)$ bound. The comparison works componentwise for any fixed finite number of weights and face types, with a **single** $O$ for each tree pair.

## Joint bounded probes

Take any fixed finite list of smooth real three-color spatial two-form tests on $\mathbb R^4$, supported in fixed compact sets, and use lattice coefficients
$$
         f_{v,ij}=m\,\nabla_3^3[\varphi_{ij}(v/m)]
$$
with unit-step spatial difference in coordinate 3. Allow linear combinations and spatial and time translations by integers converging after division by $m$, as well as time reflections. The continuum coefficients are $\partial_3^3\varphi$. For each mark all its components use **one** tree in a local cell of size $O(m)$ containing its support with the needed links. Use the real or imaginary part, or the complex value, of the bounded gauge invariant
$$
        W_m(\varphi)=\int_{SO(3)}
              \exp\left(i\sum_{v,i<j} f_{v,ij}\cdot O F_{ij}(v)\right)dO .
$$
Here the sum runs over spatial orientations only and $dO$ is probability Haar. Gauge change acts by a common conjugation at the root. Spatial curvature is unchanged in orientation by time reflection, which can reverse the path directions. The spatial difference commutes with this reflection.

For any finite product of these marks, the limiting expectation equals the same product expectation for a centered real Gaussian linear process of covariance
$$
 \int_{\mathbb R^4} \widehat f(p)^* P(p)\widehat g(p)\,
                    \frac{d^4p}{(2\pi)^4},\qquad
 P(p)=\frac{p\wedge\iota_p}{|p|^2}\otimes I_3 ,                   \tag{D15.5}
$$
where $f,g$ here denote the continuum coefficients, extended by zero in temporal components. The Fourier sign is negative. The Gaussian is shared by all marks. Only the Haar integrations are separate.

To prove this, embed the supports in one common cell of side $O(m)$ of the deterministic grid of signed11. Its seam distance estimate at the origin allows this by increasing the fixed size multiple for the finite list. Extend each smaller tree to that size with a common prefix in any dyadic ancestor, leaving its own root a descendant. This does not change its mark. The common tree may likewise be restricted to the containing cell. Apply (D15.4) separately to each mark and use invariance of Haar under the field-dependent common rotation, the Lipschitz bound on the phase, and telescoping for bounded products. The total comparison error tends to zero. In particular one need not identify a reflected tree with the original tree.

In that common frame apply (W11.9) to the **sum** of all the rotated tests. Here are the uniformities needed for this application. At fixed list length the combined test has norms $O(m^{-2})$ in supremum and $O(m^2)$ in first norm. Moving the three differences onto the Green kernel gives the same potential bound $C m^{-1}(1+|x|/m)^{-6}$ outside a sufficiently large fixed multiple of $m$, and the first-difference convolution gives $O(1/m)$ inside. Cutting at $m^2$ costs $O(1/m)$. The lattice covariance convergence uses the same Riemann sums and rapid decay as ward10 for each component. The action, cube and singleton proofs in signed11 are linear in the starting form until the multiplier derivative and use only these bounds on it, with fixed multiplicity for colors and orientations. In particular the last path term is bounded by the last convolution of (W11.3) times the total path length weighted by the first norm, $O(m^4)$, times $\lambda^{-2}$. Thus (W11.9) tends to zero by (D15.1) uniformly in the Haar rotations. Its finite-volume derivation uses (S11.1), (W10.6) and the face moments, all valid at the periods above by plaquette14 and cylinder11. At fixed parameters and fixed local marked region one can take infinite time first by Perron convergence. This proves (D15.5) also for overlapping or coinciding tests.

The [checks](frames15.py) exercise the four-dimensional intersection count and the dyadic cost. An independent field in each factor would erase the connected contractions. At growing list length there is no uniformity claimed. The real Wilson action and gauge averaging are unchanged. The [time representation](singlet15.md) describes the obstruction to a gap at these scales.
