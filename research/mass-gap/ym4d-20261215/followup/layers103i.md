# LA103i. Integrating a spatial interface between Wilson boxes

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof pending independent review. [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round103.md) at 28d28eaa4. Suffix i distinguishes the interface calculation from concurrent work on the side part. No framework premises.

Use the additive part of [BS99](bisection99.md), [WP99](winding99.md) and [TP65](pressure65.md), including their $L=N+1$, $c_\beta=(2\pi^2\beta^{3/2})^{-1}$ and $J=\log(2\beta)$. In this argument $K$ is dyadic, sufficiently large, $N=K^5$, $K^{11}\le\beta<(2K)^{11}$. In particular BS99's smallness condition $N J^{3/2}/\sqrt\beta\le c_0$ holds eventually. Write
$$
 \mu(p)=4\sum_{i=1}^3\sin^2(p_i/2),\quad
 \omega(p)=2\operatorname{asinh}(\sqrt{\mu(p)}/2),\quad
 I f=\pi^{-3}\int_{[0,\pi]^3} f(p)\,d^3p,\quad
 b=\log[c_\beta(2\pi)^{3/2}].
$$
The contribution per crossing link that we need is
$$
                  \sigma=b-\tfrac32 I\log(4+\mu).                 \tag{1}
$$
Here we give both Gaussian inequalities including the error. The comparison to the full nonlinear action is separate.

## 1. Geometry and variables

Tile the spatial torus by disjoint cubes with vertex labels $0,\ldots,N$ on each axis, at least four cubes per axis. At each positive spatial interface use disjoint rectangles of crossing links. Label a link by its two parallel spatial coordinates and time. On each parallel spatial axis take the blocks $[jK,(j+1)K-1]$ of vertices with $2\le j\le N/K-3$. Partition the time vertices into consecutive intervals of $l$ vertices, $K\le l<2K$ if $u\ge K$ (combine a final short piece with its predecessor), and one interval $l=u$ if $4\le u<K$. Treat each as open, even if it fills the circle. Call one product of three such intervals $P$, put $M=K^2 l$, $k=\min(K,l)$, and write $d$ for head minus tail on this open graph, $\Pi$ for projection off its gradients, $C$ for its curl. For a root vertex $o$ use $d_o$ on functions pinned there.

On each spatial cube use the positive quadratic form BS99 (4) at fixed root links. On an open time interval rotate the colour frame at successive rows so all steps on the interval become identity. Thus in this interval the face expression is ordinary additive curl up to orientation. Denote the tangential one-forms on the two sides at normal depth 0 by $A,B$ (including time), with separate frames for the two cubes. For $R_P\in SO(3)$ the seam energy is
$$
      \tfrac12\|A-R_P B+d r\|^2,\qquad r_o=0 .
$$
Integrating $r$ in Lebesgue measure with density factor $c_\beta^{M-1}$ gives
$$
  \exp\{t_P-\tfrac12\|\Pi(A-R_P B)\|^2\},\qquad
  t_P=(M-1)b-\tfrac32\log\det(d_o^*d_o).                          \tag{2}
$$
This is completion of the square in three colours. In particular any added exact gradients on either side have no effect on the result.

Here are the two inequalities, each with an absolute constant.

* At any twists there are independent Gaussian components of the box fields, one per side of each patch, independent of their joint orthogonal complement in the energy inner product. Their section coordinates vanish away from the boundary layer of spatial thickness $K+1$. Hold that complement fixed. The log integral of the product of (2) over these components is at most
$$
                       \sum_P M(\sigma+C J/k).                    \tag{3}
$$
The rotations can be any fixed choices in this integral.
* With the entire product of independent box Gaussians the log integral of the product in (2), at identity roots and rotations, is at least
$$
                       \sum_P M(\sigma-C J/k).                    \tag{4}
$$
No independence of traces on different patches under this full Gaussian is assumed.

## 2. Components supported at the boundary

Use raw tangential fields $x_m$ at depths $m=0,\ldots,K-1$ into one cube, with $x_K=0$, all normal links zero. On each layer set an edge to zero if it lies in the boundary of the patch (a coordinate transverse to that edge is an endpoint of its interval). Extend by zero everywhere else, undoing the row rotations. The curvature norm squared is exactly
$$
          \sum_{m=0}^{K-1}\{\|C x_m\|^2+\|x_m-x_{m+1}\|^2\}.        \tag{5}
$$
Indeed a tangential plaquette extending out of the patch only sees possible edges along a boundary face, all zero. This also handles the omitted time step and arbitrary winding. There is no internal plaquette across the spatial cut. Curvatures on different patches have disjoint supports by the margins and extension rule. Equation (5) is positive definite.

To put these fields in the BS99 linear section add a spatial rooted gradient at each row and the corresponding time difference of potentials on temporal edges (next potential transported by the row twist minus the present one). This preserves all internal curls and projects to the same tangential $\Pi x_0$. In fact the added potentials vanish at the spatial root at each time, so temporal root constraints are preserved. The resulting subspaces, with metric (5), are orthogonal, hence give the asserted independent components by orthogonal Gaussian decomposition.

For locality take just one component. Every spatial grid edge at spacing $K$ has zero raw sum. A tangential one at depth less than $K$ can meet the patch only at a multiple of $K$ in the other parallel spatial coordinate, hence along a zero boundary or outside. Normal ones vanish by design. The coarser segment sums are zero as well. The rooted potential assigning the BS99 representative is therefore zero through this refinement. Inside each closed spatial grid cell of side $K$ the subsequent midpoint assignments only use endpoints and raw paths in that cell. On every cell away from the first normal layer these paths are all zero, so its potentials vanish. This proves the claimed support, including the temporal correction. It is important that the section is obtained by subdivision and that the patches are aligned in both spatial directions.

## 3. Trace covariances

Work in one colour. Let $H_-$ be the covariance of $\Pi x_0$ under (5) in the patch edge space. The conditional Gaussian in (3) gives covariance $2H_-$ per colour for each difference, with independence between patches. For a Gaussian vector of covariance $H$ and arbitrary mean $m$, the integral of $\exp(-|x|^2/2)$ is $\det(I+H)^{-1/2}\exp[-m^*(I+H)^{-1}m/2]$. Thus dropping the mean gives an upper bound independent of the rotations.

For (4) use the free layers. On the full box, restrict to this patch at depths $0,\ldots,K-1$ and write $y_m$ for its projected tangential field. The curvature norm squared dominates
$$
         \sum_{m=0}^{K-1}\|C y_m\|^2+
                       \sum_{m=0}^{K-2}\|y_m-y_{m+1}\|^2 .         \tag{6}
$$
Normal edge contributions disappear on projecting off gradients. Denote the layer-zero covariance for (6) on transverse fields by $H_+$. Maximizing twice any linear test minus the squared norm gives the inverse quadratic form on the test. Hence the actual projected covariance is bounded above by $H_+$. Each individual patch difference has covariance bounded by $2H_+$ per colour, since the cubes on its sides are distinct. Block determinant submultiplicativity for a positive matrix (successive Schur complements) bounds the determinant for all patches by the product of diagonal block determinants. There is no shift in the full Gaussian. Consequently it suffices to prove
$$
     \left|t_P-\tfrac32\log\det(I+2H_\pm)-M\sigma\right|
                              \le C M J/k .                        \tag{7}
$$

## 4. Computing the two layer costs

For a positive tangential eigenvalue $\mu$ the normal chain has on-site term $\mu\sum x_m^2$ and the consecutive differences in (5) or (6). Write $q=e^{-\omega}$ and $g=(e^\omega-1)^{-1}$. Its layer-zero variances for fixed zero at the far end and for the free end respectively are
$$
        g_D=g\frac{1-q^{2K}}{1+q^{2K+1}},\qquad
        g_N=g\frac{1+q^{2K-1}}{1-q^{2K}} .                         \tag{8}
$$
Solve $(2+\mu)x_m=x_{m-1}+x_{m+1}$ with $x_K=0$ or $x_K=x_{K-1}$ and $(1+\mu)x_0-x_1=1$.

Put $M_i=K,K,l$ in the three directions. In (6) the vertex cosine and edge difference bases of TP65 §2 give frequencies $p_i=\pi j_i/M_i$, $0\le j_i<M_i$. The multiplicity on transverse edges is $(\#\{i:j_i>0\}-1)_+$. There is no constant transverse field. For each such mode use $g_N$.

For (5) first omit the projection at layer zero. On a path of $M_i$ vertices take the orthonormal interior vertex sines with zero endpoints, $p_i=\pi j_i/(M_i-1)$, $1\le j_i\le M_i-2$. Their normalized forward differences together with the constant edge vector form the edge basis. The edge constant is assigned index zero. The tensor basis with the edge factor on the direction of a one-form and interior vertex factors on the other axes spans exactly the boundary restriction in §2. Curl acts by exterior multiplication by $(2\sin(p_i/2))_i$, using the edge factors on both face directions. Thus when all three indices are positive there are two transverse components with eigenvalue $\mu(p)$ and one gradient component. With exactly one zero only the component in that direction occurs and it has eigenvalue $\mu(p)$. No other components occur. The gradients come from vertex functions zero on the patch boundary, so $\Pi$ kills them. On the remaining space the extra projection removes at most $C M/k$ dimensions in rank, because the larger gradient space adds at most the number of boundary vertices. More explicitly, for the transverse covariance $H$ before projection,
$\det(I+2\Pi H\Pi)=\det(I+2H^{1/2}\Pi H^{1/2})$.
The reduction from $2H$ is positive with rank at most $C M/k$. Its log determinant cost is at most that rank times $\log(1+2\|H\|)$ by eigenvalue interlacing. Here $\|H\|\le CK$ by (5) and telescoping to $x_K=0$. This controls the projection without assuming that the two transverse spaces coincide.

All nonzero frequencies used have $\omega\ge c/K$. Replacing either (8) by $g$ in $\log(1+2g_\cdot)$ costs at most $C e^{-c K\omega}$ per mode. Their sum is bounded by a constant, since $K\omega\ge c\sum_i j_i$. Indices on coordinate planes cost at most $CMJ/k$. The positive-index sums for both bases, normalized by $M$, now equal $2I\log(1+2g)+O(J/k)$. For detail, $1+2g=\coth(\omega/2)$, and the integrand decreases in each coordinate with at most a logarithmic singularity at zero. Cap at $C\log(2K)$ above all nonzero grid values so the integral changes by $O(K^{-2})$ using $\omega\ge c|p|$. Successive upper and lower rectangle sums differ by at most the cap times the sum of mesh widths, up to a constant. Missing endpoints and changing the normalization from $\prod_i(M_i-1)$ to $M$ also cost $O(J/k)$.

Finally $\det(d_o^*d_o)$ is the product of the nonzero free vertex eigenvalues divided by $M$, by the normalized constant kernel vector and the adjugate. The same sum argument for $\log\mu$ capped below gives $M^{-1}\log\det(d_o^*d_o)=I\log\mu+O(J/k)$. Combine the two terms using
$$
                   \log\mu+2\log\coth(\omega/2)=\log(4+\mu).
$$
This proves (7) and both inequalities. In (3) averaging rotations with a product probability law independent of the layer components is allowed. Choosing a rotation as a function of those components would require another argument.
