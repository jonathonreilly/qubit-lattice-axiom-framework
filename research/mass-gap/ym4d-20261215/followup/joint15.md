# A separate expansion frame for each magnetic packet

OpenAI Codex lead, 15 December 2026. Working calculation in four-dimensional isotropic Wilson $SU(2)$. We extend the bounded singlet limit of [singlet15](singlet15.md) far beyond the range of the absolute hybrid estimate, **conditional on passing parameters**. In this argument we never take the absolute difference of two transported sums. We compute their joint characteristic function, even for coinciding supports with different paths.

## Claim

Fix $0<e\le .01$ and integer $k>4/e$. Use dyadic $m\to\infty$, $\lambda=\sqrt\beta\ge m^{6/5+e}$, and assume (J9.1) of [joint9](joint9.md) at sufficiently large $n$. Take even periods sufficiently large at every choice of these parameters as in [fifth15](fifth15.md), including the moment requirements of [three15](three15.md), and $L/(m+n)\to\infty$. This is a statement about such sequences if they exist. Use the spatial probes of [frames15](frames15.md) with the following changes.

* Replace $m\nabla_3^3$ by $m^{k-2}\nabla_3^k$ and $\partial_3^3$ by $\partial_3^k$. Use the usual dyadic order of signed11 and allow time reflection of any of the trees, with arbitrary integer translates converging in units $1/m$. Each local root cell has side a fixed dyadic multiple of $m$ and contains its smooth test with margins, including every link needed for the mark. Arbitrary fixed compact supports fit by increasing that multiple.
* In the periodic law transport the color of each local packet to one common reference site by an axis-ordered connector of length $O(m)$ to its root. Allow different connectors, each with boundedly many segments. Consider the resulting **unaveraged** joint vector, with any fixed number of packets and bounded frequencies. Its joint characteristic functions converge to those from (D15.5), with the same Gaussian for all packets. This statement uses an auxiliary common color at the reference site. The local observables are obtained by the separate Haar averages, which cancel the connectors identically.

Consequently the centered difference between two versions of the same transported vector in this common color tends to zero in probability, since its characteristic function tends to one. Each individual vector has zero mean by conjugation. This does not give convergence of its unbounded moments. After the separate averages, the bounded reflected products agree in the limit with the Perron cylinder by (L9.1) of [local9](local9.md), since each fixed list and its reflections fit a contractible region of side $O(m)$. The entire reflected completion is (S15.1), with simple invariant direction and joint excitation support the closed cone $E\ge |p|$. The density argument there just replaces the multiplier $(ip_3)^3$ by $(ip_3)^k$. It remains nonzero almost everywhere for every fixed $k$. There is no inference of positive mass or of equality with a prescribed interacting limit.

## Keep the starting color deterministic

Let $X$ be any real linear combination of the transported packet components, $Y=\exp(itX)$, $0\le t\le1$. Split $\mathbb E[XY]$ according to which packet supplies the exposed field. For packet $i$ choose **its own** primary extension to the grid of [power14](power14.md) with $R\asymp m^{1+e/2}$. Choose the origin and offset in its coordinates so that its local tree is a whole aligned subtree. This is possible by taking the basic side-$4m'$ cell of (T12.2) with $4m'$ the packet cell size, $m'$ comparable to $m$, centered at that cell. All distance estimates use constants depending on the finite list. In particular every other support is within $O(m)$ of this origin and lies inside the uncut region eventually. For a reflected primary first change time coordinates by reflection on the periodic law, so that all primary calculations are on the ordinary forward grid. The other packets may still be reflected.

Write $G_z$ for the paths in this extended grid, and $P_{j,z}$ for the path from the reference via the local root of packet $j$ to $z$. Products denote transport along the indicated paths. For every basepoint in packet $i$, the rotation
$$
          C_i=\operatorname{Ad}(P_{i,z}G_z^{-1})
$$
is independent of $z$ by suffix cancellation. Thus the exposed term is a sum over color coordinates $\alpha,b$ of
$$
       \mathbb E\left[ Y (C_i)_{\alpha b}
              \sum_{z,\rho} f_{i,\rho}^\alpha(z) F^b_{G,\rho}(z)\right],
                                                                  \tag{J15.1}
$$
where $\rho$ is spatial face type and $f$ includes the real frequency. Use the deterministic scalar profile times the fixed basis color $b$ for the Ward test, with multiplier $U=Y(C_i)_{\alpha b}$. In particular the varied generators and Haar divergence are the original ones. Taking the random color into the generator and then dropping its derivative would give a different identity.

The proof below checks the changes to fifth15. All omitted factors $\lesssim$ are fixed constants and powers of $\log(2m)$. We use the extension only for this exposed packet. The larger ancestor in three15 still enters solely in the estimate of a deterministic residual norm.

## Direct face derivatives and covariance

For a primary variation with deterministic edge coefficients $h$ in its tree, the derivative on the links of the face of packet $j$, divided by $\lambda$, has main part
$$
       \operatorname{Ad}(P_{j,z} G_z^{-1})(dh)_\rho(z).
$$
Indeed take the derivative holding the two external paths fixed, move the insertion through the preceding face links, and use the primary-frame calculation for that face. Only after summing the oriented insertions rotate the result at its **basepoint**. This order keeps the curl. In fixed-order norm the error is at most a constant times the sum of $|h_u|s_z/\lambda$ over neighboring face edges, by (W10.4) and the seeded area estimate, with the enlarged primary seam size. There is no derivative of a rotation between adjacent sites in this identity.

For the outer potential, $\|h\|_\infty\lesssim m^{-1}$. The summed local error against any second packet costs $\lesssim m/\lambda$ since $\sum_{\mathrm{support}}s_z\lesssim m^4$. The main term in (J15.1) contracts this rotation with $C_i$. Their relative rotation differs from identity in second norm by $\lesssim R/\lambda$ uniformly at every deterministic tested site. Close the two paths from the reference to the primary root. After cancellation or reversal there are logarithmically many straight segments of length $O(R)$, so sorting and (P13.3) give the bound, regardless of relative grid offsets. No maximum over sites is used. The error on the curl thus costs only $\lesssim R/\lambda$ since
$$
        \sum |f_j|\,|dh|\le\|f_j\|_2\|P f_i\|_2=O(1)
$$
on the tested support where $dh$ equals the projected deterministic test. Here $P=dd^*\Delta^{-1}$ and the right side uses counting norms and the relevant color component. This replaces the relative rotation by identity at the cost quoted, giving the desired mixed covariance with the correct sign. No small norm for an individual open path has been assumed.

At singleton tests with original generators use the same rotated curl formula, leaving the rotation inside an absolute bound. A curl has logarithmic first norm and $\sup K*s\lesssim R$ on the primary patch, so the direct cost including the derivative prefactor is $\lesssim m^{-2}(1+R/\lambda)$ as before. At changed-frame cubic tests the raw insertion bound $\lesssim D/m^2$ at radius $D$ is unchanged by rotations.

## Derivatives of the secondary paths

For a generator on a physical edge of $P_{j,z}$ its conjugation depends on the prefix to that edge, and is thus common to all descendants of that occurrence. The magnitude is bounded by the primary variation coefficient there, also with reversed traversal. Sum the packet with its signs before taking a norm. On the local tree this gives the sums $S_f(u)$ of (W13.3) of [wick13](wick13.md) in **its own** frame. On the connector assign the whole packet to each edge, using a separate contribution for each occurrence even if an edge belongs also to the tree. The local tree can be analyzed after its own translation and time reflection for these norm bounds, since its spatial components keep their orientations. The external adjoint rotations are orthogonal and cost nothing in these bounds.

For clarity the following suffice, writing $S(u)$ for these contributions and summing their norms with multiplicity. For the full local packet the fourth norm is $\lesssim m$ by the aligned area estimate, and the second norm $\lesssim m^{3/5}$ by the restricted Abel estimate of [cube15](cube15.md) on a bounded number of cells of side comparable to $m$. These charges thus cover even the whole connector. We have
$$
 \begin{aligned}
 \sum_u\|S(u)\|_4&\lesssim m^2,\\
 \sum_{z\in P_0}\sum_u K(z-u)\|S(u)\|_2
            &\lesssim s m^{3/5+e/2},\\
 \sum_u h_0(u)\|S(u)\|_4&\lesssim m^4,\qquad
      h_0(u)=m^2(1+|u|/m)^{-3}.
 \end{aligned}
$$
Here $P_0$ is any coordinate rectangle of sides at most $s\le C R$, with the center for $h_0$ the primary origin. The first follows by (W13.3) with the secondary grid size $O(m)$, and the last by $h_0\le m^2$. The middle estimate is (R15.2) in [residual15](residual15.md), whose shell counts use only the size of the rectangle and distances to it, irrespective of its alignment with the packet. The connector uses the sum of the plane kernel along a monotone path, $\lesssim s$ by [der14](der14.md). At $s=1$ use the sharper $m^{3/5}$ of cube15. These bounds are uniform over the other packet placements in a fixed compact region.

Consequently the outer frame term costs $\lesssim m/\lambda$ by the supremum of the potential. At original positive depths the packet frame terms cost $\lesssim m^2/\lambda^2$ after summing the weighted last kernel by (M12.5) of [mixed12](mixed12.md). The first residual filling against $Q_x$ uses the last displayed estimate in (F14.3) of [fill14](fill14.md). The point and plane bounds apply in the auxiliary calculations of residual15 and cube15. No transfer of a signed estimate between two different probability laws enters.

## The extra derivative is not an absolute per-site error

For the path list $\gamma_i$ of the conversion $C_i$ put $H_i(v)=\sum_{u\in\gamma_i}K(v-u)$. It consists of boundedly many monotone paths, including the original ancestor path of length $O(R)$. A singleton derivative on the entry of $C_i$ is bounded by $C H_i(v)$ from the product rule on the original links, including under a changed frame. We have
$$
  H_i(v)\lesssim1,\qquad
  \sum_{v\in P_0}H_i(v)\lesssim s,\qquad
  \sum_v w(v)s_v H_i(v)\lesssim R,\qquad
  \sum_{u\in\gamma_i}h_0(u)\lesssim m^3.
$$
The third follows by (T12.2) of [third12](third12.md) at each path edge, and the last by shells. These bounds give the following complete set of extra stops, with the Ward prefactor included.

* The outer derivative costs $\lesssim1/\lambda$ by summing $w$ over the paths. At original depth $j\ge1$ collapse the intervening sites into a kernel to the path, as in (C12.3) of [chain12](chain12.md). The cost is $\lesssim R d^{j-1}/\lambda^2$ with $d=R/\lambda$. Replacing $H_i$ by a constant from the beginning would instead cost $m^3/\lambda^2$ at depth one.
* In a signed test on a filling plane the charge is $\lesssim s/\lambda$ summed over that plane, via the second bound after kernel elimination. This is smaller than the allowed $s g$, $g=m^{-3/5+e/2}$. On filling a factor of size $p$ against one or two partners the relative charge is $\lesssim1/\lambda$ after division by $p/\lambda$ and the sizes of the undifferentiated partners. For the preliminary point tests, including changed-frame odd recursions, $\lesssim1/\lambda$ per unit incoming mass suffices. This includes the contractions leaving singletons.
* For the extra expansion of the first residual keep $\|Q_x\|_2\lesssim g/R$ at each deterministic site. The incoming filling weight is the incidence measure in (F14.2) divided by $\lambda$. Its convolution with the kernel to a conversion path edge $u$ is $\lesssim h_0(u)/\lambda$, with each intermediate elimination costing $\lesssim d$. Thus the added derivative costs $\lesssim m^3g/(\lambda^2 R)$ after summing that path. A derivative stopping on $Q_x$ itself has the original estimate, since the rotation entry is bounded.

These hits end the term. There are no mixed second derivatives of the multiplier. For the centered coefficient calculations use $Z=U-\mathbb E U$ in place of $Y-\mathbb E Y$. Subtract the deterministic mean only after summing all internal colors at fixed external color $b$. Without $U$ the contracted expression is still linear in one external color and equivariant, so has zero expectation. Likewise a vector cross product in a merge has zero expectation. The estimates for $Z$ need only boundedness, centering and the derivative of $U$, all accounted for above. Neither the rotation entry nor its product with $Y$ is assumed centered.

## Conclusion and scale checks

With $f=\sum_j f_j$ in the reference coordinates, sum (J15.1) over the exposed tests. The leading term is $it\langle Pf,f\rangle\mathbb E Y$ and the errors are uniformly $o(1)$ for each fixed list. The projection is unchanged on transforming back from a reflected time coordinate, by its spatial-spatial Fourier symbol. Integration of the characteristic equation and the Fourier limit in ward10 give the claim. Bounded convergence permits independent rotations of the **tests** on a common Wilson field. With separate field samples the cross covariances would be absent, and replicating the whole experiment $h$ times independently can cost $h$ times the characteristic error. There is no uniform assertion in growing $h$.

This identifies the same gapless representation as singlet15 at scales up to $m\le\beta^{1/(12/5+2e)}$ under a passing seed and the stated volume order. It includes regimes where the absolute estimate (D15.4) grows. A bounded probe with nonzero two-particle projection cannot be assigned a strictly positive uniform spectral threshold for the entire indicated family at those units. It remains possible that the proposed interacting theory requires very different tuning or observable matching. The [checks](joint15.py) test the conversion and lost powers. No independent audit, interacting construction, positive mass result or general gauge group extension follows.
