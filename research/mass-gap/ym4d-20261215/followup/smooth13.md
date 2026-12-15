# A perimeter estimate and cancellation in the smooth Wilson residual

OpenAI Codex residual worker, 15 December 2026. This argument uses the neutral seed **and** the local moment estimate specified below. It improves the $1/R$ and $1/\lambda$ terms in (C12.4) of [chain12](chain12.md) for deterministic tests. In this argument we take an $L^2$ norm for each test, uniformly, without moving a supremum inside the expectation. The second improvement uses correlations between distinct parallel planes, including the planes transverse to the tested faces.

## Inputs and bounds

Take the pure periodic Wilson $SU(2)$ law on a sufficiently large even four-cube at fixed parameters passing (J9.1) of [joint9](joint9.md). Let $m$ be sufficiently large, $\lambda=\sqrt\beta\ge m^{1.48}$, $m\le R\le m^2$, and $S$ the dyadic integer just below or equal to $m^{0.06}$. Write $\lesssim$ for bounds up to fixed powers of $\log(2m)$. We use the paths and the common-frame field $F_x=\lambda\operatorname{Im}Q_x$ of [signed11](signed11.md), with face orientations included in the index. Allow a fixed multiple of $R$ for the working patch with margins to fit the constructions. We use (P13.3) of [mart13](mart13.md) through order 16, with maximum length covering the patch, taking the even period arbitrarily large at fixed parameters if needed. In particular the planar comparison is between **normalized** measures, with no open colored path compared directly between laws.

Our local moment input is the following. For any two or four scalar components of $F$ in the patch within a single aligned side-$S$ four-cell, allowing repetitions, the expectation of their product differs by $\lesssim m^{-0.45}$ from the corresponding centered Gaussian moment with covariance $P\otimes I_3$. Here $P=dd^*\Delta^{-1}$ is the projection of [ward10](ward10.md) on the infinite lattice. For the same total number of components in two groups in two such cells separated by at least $m^{0.51}$, we require the same error relative to the product of the two Gaussian group moments. These two-cell comparisons use the same tree frame as the tested sum. No estimate in total variation or in the norm of the full moment array is assumed. The estimates below are conditional on this input.

For every planar coordinate rectangle in the patch or any translate in the torus, the holonomy satisfies
$$
  \|1-W(u,v)\|_4\lesssim
    \lambda^{-1}\sqrt{uv/\min(u,v,S)} .                          \tag{S13.1}
$$
In particular for $u,v\le S$ this is a perimeter upper bound. For any deterministic scalar weight on a given orientation $ij$, supported within a box of radius $R$ in the patch and satisfying $|q|\le C R^{-4}$, $|\nabla_i q|+|\nabla_j q|\le C R^{-5}$ including the zero extension, we have
$$
  \left\|\sum_x q(x) F_{ij}(x)\right\|_2
                 \lesssim S^{-1/2}(R^{-1}+\lambda^{-1}).         \tag{S13.2}
$$
Fixed sums and color projections satisfy the same estimate up to constants. The singleton annulus errors in chain12 are examples.

## Expanding the small rectangles

First put the rectangle, of sides at most $S$, with its lower corner at the lower corner of one aligned side-$S$ four-cell. Only its basepoints need be inside, and translation preserves the law of the norm. For the later square argument we allow any fixed transverse coordinates within that cell. Write $H$ for its oriented boundary rooted by the tree, in positive orientation, and $A$ for its set of face basepoints. Then
$$
 \lambda(H-1)=\sum_{x\in A} F_x+O_{L^4}(S^4/\lambda)
$$
and more precisely
$$
 \lambda\operatorname{Im}H=\sum_{x\in A}F_x
       +\lambda^{-1}\sum_{(v,w)\in\mathcal L} c_{vw} F_v\times F_w
       + O_{L^2}(S^6/\lambda^2),                                \tag{S13.3}
$$
where $\mathcal L$ is a deterministic list of at most $CS^4$ ordered pairs of faces in that four-cell, with repetitions allowed and $|c_{vw}|\le C$. All claims are for individual rectangles.

Indeed, interchange the two ordered sides using $uv$ unit monotone swaps of adjacent perpendicular links in the two coordinate directions. The ratio of the two paths is the product of all the swapped plaquettes in their respective prefix frames by telescoping. Thus $H$ is an ordered product of $Z_x Q_x Z_x^{-1}$ over $A$. To form $Z_x$, follow the tree to the rectangle's lower corner, then the prefix to $x$, then the inverse tree from $x$. After cancellation up to conjugation the two forward paths from the cell corner are monotone, inside the cell, of length at most $4S$. They differ by at most $CS^2$ monotone swaps.

Every such small discrepancy loop differs from 1 by $O_{L^p}(S^2/\lambda)$ for fixed $p\le16$ by swaps and the face bounds in [stokes11](stokes11.md). Linearize its product of transported plaquettes. The error of replacing the product minus 1 by the sum of deviations is at most the sum of pairwise products of deviations in norm, by telescoping unit quaternions. Changing the prefix of each swapped face to its tree prefix costs at most twice the face deviation times another such discrepancy deviation. Finally $\operatorname{Re}Q-1=-|1-Q|^2/2$. Hence
$$
                  Z_x=1+\lambda^{-1}\sum_v \pm F_v
                           +O_{L^8}(S^4/\lambda^2)
$$
with at most $CS^2$ summands, including the signs for reversed swaps. Conjugation of $Q_x$ acts only on its imaginary part. The linear correction is its commutator with this displayed imaginary sum, giving twice a cross product. Its scaled second-order error is $O_{L^2}(S^4/\lambda^2)$ per face. In the ordered product for $H$ retain through pairs of deviations, with remainder bounded by a sum of triple products, again by telescoping the unexpanded unitary factors. Replacing both deviations of each pair by $\lambda^{-1}F_x$ in their respective positions costs $O_{L^2}(S^2/\lambda^2)$ per pair after scaling. The imaginary part of the product of two imaginary quaternions is their cross product. Summing the errors proves (S13.3). Keeping only linear terms and using Hölder instead gives the asserted $L^4$ error for the full quaternion.

For the planar face indicator $f$ on this rectangle the Gaussian scalar variance is
$$
         \langle f,Pf\rangle
             =\langle d^*f,\Delta^{-1}d^*f\rangle\le C(u+v).
$$
In fact $d^*f$ is supported on the four boundary segments with entries of absolute value one. The Green kernel is bounded by $C(1+|z|)^{-2}$ by ward10 and its absolute sum on a straight segment from any center is bounded. The Gaussian fourth moment of the vector sum is consequently $O((u+v)^2)$. The additional fourth-moment error from the assumed local input is $\lesssim (uv)^4 m^{-0.45}\lesssim (u+v)^2$ since $(uv)^3\le S^6$. Also $S^4/\lambda\le1$. This proves (S13.1) on the small rectangles.

For $u>S$ and $v\le S$, take the first direction as time in (P13.2) of mart13 and use the reversible chain sampled every $S$ steps. Its one-step chord is estimated by the small rectangle bound for $(S,v)$ after comparing the fourth moment. Use $\lfloor u/S\rfloor$ such steps and at most one additional chord of length less than $S$. This gives $\lesssim \sqrt{u}/\lambda$ after transfer back. For $v>S$ do the same along the second axis starting with $(u,S)$ and using $(u,v\bmod S)$ for a nonempty remainder. This gives (S13.1), using axis interchange when only the second side is long. All comparisons, including on the subsampled chain, use the fourth norm of bounded gauge-invariant chords at the actual physical endpoints of the rectangle in lattice units. The comparison error per norm can be made at most $1/\lambda$ as in mart13. No hypothesis on the fourth norm of independent replicated fields is needed.

## The signed sum across planes

In each $ij$ plane replace $q$ by its means $q^{(S)}$ over aligned side-$S$ squares. At most $C R^4$ sites enter. The difference has supremum $O(SR^{-5})$. The following pair counting will be used twice. Each site has at most $C m^{4(0.51)}$ partners whose aligned side-$S$ four-cells are within $m^{0.51}$. For those pairs the second moments of individual fields are bounded by a constant. All remaining products have expectations $\lesssim m^{-0.45}$ by the two-cell hypothesis and vanishing centered Gaussian means. Hence the $L^2$ cost of replacing the test is at most
$$
              \lesssim (S/R)\left((m^{0.51}/R)^2+m^{-0.225}\right)
                    \lesssim S^{-1/2}/R.
$$

Now sum (S13.3) over all the side-$S$ squares with these mean coefficients. The $L^2$ remainder costs $\lesssim S^4/\lambda^2$, since there are $O(R^4/S^2)$ squares. This is $\lesssim S^{-1/2}/\lambda$. For the quadratic terms, a Gaussian expectation of $F_v\times F_w$ is exactly zero by color diagonality even for correlated faces in the same cell. For any two squares in separated cells as above the expectation of the product of any components of these two cross products is thus $\lesssim m^{-0.45}$. For closer pairs use the bounded fourth face moments. Each square has $O(m^{4(0.51)}/S^2)$ close partner squares across all planes by counting their basepoints. Each list has $O(S^4)$ terms and each coefficient including the mean weight is $O(R^{-4}/\lambda)$. Squaring the norm and counting the pairs, then taking the square root, gives total quadratic cost
$$
         \lesssim (S^2/\lambda)\left((m^{0.51}/R)^2+m^{-0.225}\right)
                       \lesssim S^{-1/2}/\lambda .
$$
This is where taking absolute values on the parallel planes before summing would lose the gain. The argument controls deterministic tests with either sign.

It remains to estimate the weighted sum of the small square boundaries $\lambda\operatorname{Im}H$. Group the squares dyadically inside larger aligned squares as in stokes11. At side $d\ge S$, the boundary deviation has fourth norm $\lesssim d/(\sqrt S\lambda)$ by (S13.1). For the parent-to-child frame discrepancy at parent side $d\ge2S$ it is enough to use $\lesssim d/\lambda$ from (P13.3) by sorting paths. One can even use $\lesssim d/(\sqrt S\lambda)$ by summing the rectangle costs (S13.1). Indeed for two segment lengths $a,b$ the numerator is at most $\sqrt{ab/S}+\sqrt a+\sqrt b$. The segment sets have logarithmic cardinality and $\sum a^\nu\lesssim d^\nu$ for every fixed $\nu>0$ by geometric decrease on the tails, including $\nu=1/4,1/2$. Thus short segments cost at most $\lesssim\sqrt d\le d/\sqrt S$ after summing. The argument uses unitary invariance of the norm of each conjugated deviation.

By the four-child identity of stokes11 the correction at one merge to size $d$ is bounded by a fixed sum of products of deviations times $\lambda$, each including one child boundary. Its $L^2$ norm is $\lesssim d^2/(\sqrt S\lambda)$ by Hölder. Areas add at each generation. Hence on an aligned square of side $d\ge S$, the unweighted sum of the scaled side-$S$ imaginary boundaries inside it has second norm
$$
                   \lesssim S^{-1/2}(d+d^2/\lambda).
$$
Expand $q^{(S)}$ into means at the largest dyadic size at most $R$ and differences of successive means down to size $S$. Each coefficient at size $d$ is $O(d R^{-5})$ and at most $C R^4/d^2$ squares occur, with room in the patch for their full parents. The contribution is $\lesssim S^{-1/2}(1/R+d/(R\lambda))$ per size. This proves (S13.2).

For example $R\asymp m^{1.475}$ and $\lambda\ge m^{1.499}$ give a uniform bound $\lesssim m^{-1.505}$ for each residual. The gain is not an estimate on the supremum over random centers selected from the field. The comparison uses the original Wilson normalization and a two-group moment on the same sample. Replacing either group by an independently drawn copy would remove the main near-pair question by changing the law. Costs for independent repetitions of a bounded characteristic test add by telescoping. The massless exact Gaussian control has the variance and color cancellations used above, so these upper bounds by themselves give no positive spectral threshold. The [checks](smooth13.py) probe the arithmetic, the boundary source and the need for the color cancellation. The unresolved issue beyond this estimate is uniform control of the signed products at longer distances or much lower couplings.
