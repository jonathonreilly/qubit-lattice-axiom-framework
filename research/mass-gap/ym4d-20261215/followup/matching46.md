# MW46. Reflected packets, boundary cells and the Wilson chart

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching46. Research argument conditional on the local estimates named below at [ad926229](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/ad926229e4293bb7aefe485c945b394c352513da). No independent check or empirical input. Test §§2–4 first. They are the proposed change of chart range. Section 5 gives a separate strip estimate which also works at the old chart size.

## 1. Claims on those inputs

Use ordinary isotropic pure four-dimensional SU(2), probability Haar and action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$ with half trace, $\lambda=\sqrt\beta\to\infty$. Use even tori with shortest period $n$, or stationary time first at each even spatial side $n$. All local comparisons use embedded lifts with $n$ divided by the scale in question tending to infinity. Dyadic sides, fixed enlargements. Probability norms are outer norms, counting norms elsewhere. Write $\lesssim$, $O_{\log}$ or $C_{\log}$ for bounds allowing fixed logarithmic losses. An ordinary $C$ has no logarithmic loss.

* For fixed $0<\eta<1/100$, [TB41 (1)](tree41.md) holds for every side $l\le\lambda^{1-\eta}$, assuming the period margin at the largest side used. In the range $\lambda^{3/4}\le M\le\lambda^{1-\eta}$ the central [WB43 (6)](bccheck43.md) energy discrepancy from the symmetric reference is bounded in second norm. Fixed multiples are allowed by decreasing $\eta$.
* For fixed $0<\delta<1/100$, the signed tree and exterior comparisons [MW45 (2)](matching45.md) and [CR45 (1)](critic45.md) extend through
$$
                    r\to\infty,\qquad r\le\lambda^{5/4-\delta}.       \tag{1}
$$
For CR45 use its fixed list size and $V\ge cI$, including the actual shifted bases in the infinite projection $P=dd^*\Delta^{-1}$. Its exterior is beyond $C_*Dr$ with $D$ fixed first. The conditional variation cost in upper limit is $C D^{-2}$. This gives a matching for the indicated readings. Arbitrary singular stacks and identification of the entire physical theory are open.

## 2. Local resampling with a finite unknown

Take an open chart of dyadic side $H$ in the indicated $M$ range, allowing fixed multipliers. Use [AF41 §1](averagedframe41.md) only for chart existence and small amplitudes, [SH40 §§2,3,5,6](shield40.md) for the open inverse, density and conditional couplings, [RL40 §1](relative40.md) for the symmetric second marginal, and [WB43 §§1–3](bccheck43.md) for localizing the resampling. **Do not assume** AF41 (3)–(4) or a larger-scale tree bound here. Use $A$ for the true chart with its independent projected normals before restriction, $Y=\lambda\operatorname{Im}U_p(A)$, $Q=dA-Y$, and $V'$ for the symmetric reference on this same open cube. Write $E(v)^2=\|dv\|_{\ell^2}^2+\|d^*v\|_{\ell^2}^2$ in the open cochain complex. Take
$$
 B=1+\sup_{b,w}\|\langle w,Y\rangle\|_2
       +\sup_{b,w}\|\langle w,Q\rangle\|_2 ,
$$
where $|w|\le b^{-2}$ on internal positive faces based in any radius-$b$ ball, $1\le b\le H$, one orientation at a time, in vector norm. This is finite at each cutoff, in the true restricted marginal. It may depend on placement. Kernel inversion as in WB43 (3) gives
$$
  \|\langle f,A\rangle\|_2+\|\langle f,V'\rangle\|_2\le C B
        \qquad (|f|\le b^{-3}\text{ on such a ball}).                  \tag{2}
$$
Indeed the adjoint kernel costs $C b^{-2}$ nearby and $C b s^{-3}$ at distance $s\ge 2b$, giving the summable ratio $b/s$. Use the projected Gaussian before restriction for the divergence. The reference uses energy Poincaré.

For a cube of side $t_0(\eta)\le t\le H$ whose sufficiently large fixed enlargement is interior, there is a coupling on which, on the cube and a layer of neighbors,
$$
 A-V'=h+e,\qquad
 \|E(\widetilde W)\|_2+\sum_{j=0}^2
  t^{1+j}\big\|\|\nabla^j h\|_\infty\big\|_2\le C_\eta B,
 \qquad \|E(e)\|_2\le C_\eta H^{-c_\eta}B .                           \tag{3}
$$
Here $h$ is componentwise harmonic, $e$ is the last resampling remainder, and $\widetilde W$ cuts $A-V'$ off to this interior with transition width comparable with $t$. We need the harmonic statement only for $t$ a fixed fraction of $H$. Below the fixed $t_0(\eta)$ use the direct estimate in §3. Each cube uses its own coupling.

Here are the parameter and constant checks for (3).

1. Choose $0<\sigma<\eta/10$, chart radius $H^{1+\sigma}$, inner cutoff $H^{1+\sigma/2}$, reference maximum threshold $H^{\sigma/4}$. In AF41 §1 one can use the lower exponent $4\sigma$ in $H^{1+4\sigma}\le\lambda\le H^{10}$. Thus outside negligible sets both maxima are polylogarithmic, using logarithmic-order Poincaré as in [BC43 §2](cross43.md) on the reference. The SH40 (11)–(12) determinant and near Hessian estimates apply with relative error $O(H^{-2\sigma})$. Restoration by SH40 §5 costs negligible errors averaged in the actual marginal. All discarded terms have polynomial fixed moments. No pointwise statement about an exterior is needed.
2. In WB43 (5) the feedback coefficient $C_{\log}H/\lambda$ is now at most $H^{-2\sigma}$. Iterate the separated-row bound there $k>4/\sigma$ times with fixed fractional margins. Its terminal cost is $O(H^{-2\sigma k})$, smaller than $1/t$. The near-source square sum uses $\|P_A z\|_2\le C_{\log}H/\lambda$ as there. The row at the anchor is included, so the separated determinant bound is still $C_\eta/(t\lambda^2)$, with the trace as in [OA40 §1](annulus40.md). In the common-noise differential inequality SH40 (18), a test in the interior has counting norm at most $Ct$ in unit energy. Pairing with the full discrepancy gives a far cost at most $C_{\log}H^2/\lambda^2$. The near term uses the cutoff discrepancy in the enlarged cube. Taking second norms by Minkowski in the damped integral as in WB43 (7), the new remainder costs at most
$$
 C_\eta H^{-2\sigma}\|B_t^{\rm old}\|_2+C_\eta H^{-2\sigma},
 \quad B_t^{\rm old}=\|\nabla W\|_{\ell^2}+t^{-1}\|W\|_{\ell^2}
$$
on that enlargement, with negligible errors understood. This uses the two correct stationary marginals at each diffusion time, including the true exterior weighting.
3. In SH40 (19) the harmonic value identity at each interior point averages the **restored** discrepancy minus the remainder with coefficients $O(t^{-4})$. Apply (2) before any sum of absolute values, obtaining $C_\eta B/t$ plus $C_\eta\|E(e)\|_2/t$ in second norm. Use the identity again on an intermediate region, with $j$ differences on the Green pole before the cutoff. The annular coefficients are bounded by $C_j t^{-4-j}$ for $j\le2$ by SH40 §2 Fourier annuli. A common absolute majorant on the intermediate cube now yields the suprema in (3) with $B+\|E(e)\|_2$. In particular there is **no logarithm** on this leading term. The smaller-cube discrepancy norm therefore costs $C_\eta B+C_\eta H^{-2\sigma}\|B_t^{\rm old}\|_2$. Start independently, at cost $O_{\log}(H^2)$, and take $k$ nested triples then one final resampling. All margins are fixed fractions of $t$ depending only on $\eta$. This proves (3), for instance with $c_\eta=\sigma$. If the margins are too small in lattice units the side is bounded in terms of $\eta$.

## 3. Pay for rotations on boundary cells only

On such an interior side-$t$ tree let $R_x(A)$ be its path adjoint from its own corner. With $|w|\le t^{-2}$,
$$
 \left\|\sum_x w_x [R_x(A)Y_x(A)-(dA)_x]\right\|_2
     \lesssim_\eta (t/\lambda)B.                                     \tag{4}
$$
The same holds without the tree. The assertion includes signed tree axes and reflected faces at their actual starting vertices, with the signed translated stencil for $dA$.

For the reference use BC43 (4)–(5) at tree side $t$ inside the side-$H$ chart. Indeed its inverse is bounded by $Ck_2$ on the whole chart. Counting norms of an energy-unit input restricted to the tree and adjacent faces cost $Ct$ by SH40 (4). Thus the same occurrence proof and logarithmic moments work, using $t/\lambda$ for the absorption. Explicitly if $S_y$ is the descendant packet including its common prefix at occurrence $y$, $b_y$ its weight second norm, then simultaneously $|S_y(V')|\lesssim b_y$ outside negligible events and
$$
                  \sum_y |u_y|b_y\lesssim t E(u).
$$
The latter is BC43 (4) with signs per occurrence. In the gradient of the reference error in (4), path insertions thus cost $O_{\log}(t/\lambda)$ in energy dual. The face derivative error costs the same by the local Taylor bound, and $R_x(V')-I$ costs this much uniformly by path length and the maximum amplitude. Center by color invariance and apply Poincaré. This argument only uses the first derivative.

To pass to $A$, telescope the path difference multiplying $Y(V')$, with earlier factors at $A$ and the entire later suffix at $V'$. This costs $C_{\log} t E(\widetilde W)/\lambda$ by the descendant bound. For the remaining face change keep $R_x(A)$. The local error $Y(A)-Y(V')-d\widetilde W$ costs $C_{\log}\|\widetilde W\|_{\ell^2}/\lambda$ in counting norm. The coefficient of $d\widetilde W$ left over costs $C_{\log} t/\lambda$ uniformly since it is $R_x(A)-I$. This proves (4) in second norm with **one** discrepancy factor. At bounded sides direct Taylor and path length suffice. The smooth extensions, negligible tails and signed stencils work as in [CR45 §2](critic45.md).

Let $T_l$ be the supremum of the true unconditioned vector second norm over all placements, positive corner trees of dyadic side at most $l$, any fixed axis order, one positive face orientation, weights bounded by the inverse square of that tree side. Faces may leave the cell. For a chart side $H=Dl$, dyadic $D\ge1$, subdivision into side-$l$ cells and removal of their common prefixes inside vector norms give a bound $D^2 T_l$ on every normalized tree piece of side at most $H$. The chart restriction multiplies this by at most two eventually. Then
$$
                B\le C(1+D^2 T_l)+C_{\log,\eta}(H/\lambda)
                                     (B+D^2 T_l).                    \tag{5}
$$
To see the absence of a volume loss, cover the support of one ball test by boundedly many side-$b'$ dyadic cells of the chart grid, $b'\asymp b$, $b'\le H$. On each such cell stop if a fixed large enlargement fits inside the chart. Otherwise subdivide and repeat, stopping also at unit sites. At every lower dyadic side $t$ only $C_\eta(b'/t)^3$ children occur since their parents touch a boundary band of width $C_\eta t$ in a box of diameter $C b'$. This count includes the stopped children.

* For $Q$, use (4) without paths on stopped cells. At unit sites use the direct local error $O_{\log}(1/\lambda)$ for internal faces. Each normalized estimate is multiplied by $C(t/b')^2$, so each level costs at most $C_{\log,\eta} b' B/\lambda$.
* For $Y$ compare on each stopped cell to its **own** rooted packet by (4) twice, with zero change at a unit site. Recombine children into parents. Each added path in the chart has $O(t)$ links so its rotation differs from identity by at most $C_{\log} t/\lambda$. Against it use the actual child packet, bounded in second norm by $2D^2 T_l$ before the weight factor. Indeed the chart packet is the raw packet rotated at its root. On exceptions use polynomial bounds. Thus the total at each level is bounded by $C_{\log,\eta}b'(B+D^2T_l)/\lambda$. The final bounded number of full cells cost $C D^2 T_l$ with an absolute constant.

Summing proves (5). A separate rotation from the top corner to *every* stopped piece would lose the factor $t$ in the recombination. Since $H/\lambda$ has power slack, (5) gives $B\le C_\eta(1+D^2T_l)$ uniformly, with $C_\eta$ independent of fixed $D$.

## 4. Absorb the unknown tree norm

Fix a dyadic upper side $R\le\lambda^{1-\eta}$ with $n/R\to\infty$. Below $\lambda^{3/4}$ use TB41 at a side comparable to $\lambda^{3/4}$ if $R$ is larger, taking subcells by translation. For a smaller $R$ one uses TB41 directly whenever $\lambda\le R^{10}$, and its elementary small-side case otherwise. For each remaining side $l\le R$, use a chart $H=Dl$ centered about the following reflected pair, with one large dyadic $D$ fixed independently of the cutoff. Allow a reduction in $\eta$ for this fixed multiplier.

Let $X$ be any packet defining $T_R$ at side $l$. Reflect the raw links about the site plane through the starting corner perpendicular to the first face axis. Write $X'=X\circ\theta$. All paths and plaquettes lie in one closed half before reflection. Given tangent links on both fixed planes the two halves are independent reflected copies by nearest-plaquette factorization. Therefore
$$
               2\|X\|_2^2\le\|X+X'\|_2^2 .                         \tag{6}
$$
Use this in the raw law **before** restriction, restoring the norm on the right up to negligible errors. In the chart both packets rotate by the same root matrix. Use (4) on each in this one chart. The reflected face based at $\theta x$ has linear stencil $-(dA)_{ij}(\theta x-e_i)$ for the reflected first axis $i$. Hence the resulting combined weights have zero total exactly, second counting norm $O(1)$ and first absolute moment $O(l^3)$ about the corner. No even-sublattice reduction or unit translation estimate is needed.

Now use one coupling (3) at a fixed central fraction of $H$, so its constants do not depend on $D$. Against $dV'$ the second norm is bounded by an absolute constant by energy Poincaré. The $de$ contribution costs $C_\eta H^{-c_\eta} B$. In $dh$ subtract its constant value at the corner. The first absolute moment and the second harmonic differences in (3) give $C_\eta D^{-3} B$. Together with (4)–(6),
$$
 \|X\|_2\le C_\eta+
       (C_\eta D^{-3}+o_{D,\eta}(1))(1+D^2 T_R).
$$
All errors are uniform for the growing sides under consideration. Take the supremum, choose $D$ so the coefficient from $C_\eta/D$ is below $1/4$, then increase the cutoff to absorb the rest. This proves the first claim, and (3),(5) at $D=1$ now supply the central bound. Without the signed reflected sum a constant curl of size $B/H^2$ would only give $D^{-2}B$, which does not close this argument.

### All internal links at the smaller scale

For $\lambda^{3/4}\le r\le\lambda^{1-\eta}$ and $n/r\to\infty$ one also gets [SH40 (2)](shield40.md). For all internal raw links $I$ of a side-$r$ cube and raw exterior $O$ avoiding the concentric side-$Dr$ cube,
$$
       \limsup \mathbb E\|\mathcal L(I\mid O)-\mathcal L(I)\|_{\rm TV}
                        \le C_\eta/D
$$
with $D$ large fixed before the cutoff limit. Indeed take $H\asymp Dr$ inside the exterior cut. In (3) couple the true restricted law to the reference as in RL40 §1, preserving both marginals conditional on $O$ by starting independently and using the two conditional kernels at each resampling. In a central cube $P$ of side $8r$ the norm $\|\nabla W\|_{\ell^2(P)}+r^{-1}\|W\|_{\ell^2(P)}$ costs $C_\eta(r/H)+o_D(1)$ in expectation by (3), $B\le C_\eta$ and SH40 (4) on $e$. In the last resampling on side $4r$, translate a fresh first conditional draw by the exterior discrepancy cut off to vanish on $I$, as in SH40 §6. The quadratic and near logarithmic gradient errors in the interior energy dual cost at most a constant times that local norm. Use the separated determinant bound of §2 for the remaining term, costing at most $C_{\log,D}H^2/\lambda^2=o_D(1)$ in expectation since the testing counting norm is $O(r)$ and the far margin is comparable to $r$. The conditional Poincaré estimate on the square root density ratio then gives this bound in variation, with negligible failures as in SH40 §6. The translated draw stays in the chart off negligible sets by the same inner cutoff test. Mixing over the paired exterior data bounds the average distance of the true central chart marginal given $O$ from the fixed central reference. Restore the restriction, project to gauge orbits, and restore raw links by independent vertex Haar rotations in $I$, which preserve $O$. The triangle inequality gives the display. This treats arbitrary internal readings in this smaller range, without a uniform conditional bound at rare exterior values.

## 5. Separate strip improvement on the original chart inputs

This argument may use either $M\asymp\lambda^{5/6-\eta}$ as in [MP45](mwcheck45.md) or $M\asymp\lambda^{1-\eta}$ on §§2–4, with $\eta$ sufficiently small and fixed. Work on the raw law. Change **only the axial coarse edges** of MW45 §3. Keep its translated cell-to-face average $K_{px}$, including its reverse leg. We claim that the resulting axial products $X_p$ obey, at $N=r/M\ge1$,
$$
         \|X_p U_{pq}-X_q\|_2\lesssim_D \sqrt N/\lambda               \tag{7}
$$
for coarse neighbors, with $U_{pq}$ the new adjoint edge. This is cancellation in the strip itself before applying Cauchy to the true packet. Individual squares still cost $1/\lambda$.

For a length-$M$ positive axis edge choose one fixed transverse companion axis per direction. In their plane use the path law of [AT43 §2](thin43.md) with width $M/2$. Start at height zero. At scales $d=1,2,\ldots,M/4$ dyadic, jump at an independent uniform column in $[d,2d)$ from height $h_d$ to $h_{2d}$, with independent heights uniform in $[0,d)$ at index $d$. Use integer choices. Mirror the first half through the midpoint to return. This law stays entirely in the closed axial slab and commutes with axial reflection followed by path reversal. If $p_z$ is the expected multiplicity of a link, $\sum p_z^2\le C\log(2M)$, since per scale $O(d^2)$ possible links each cost $O(1/d)$, by the column law for jumps and the height laws for horizontal runs. A path has $O(\log M)$ runs and length $O(M)$.

Let $L$ be the mean of the raw quaternion products, take $L/|L|$ and then its adjoint. For a globally smooth version replace division by $|L|$ by multiplication with a nonnegative smooth function of $|L|^2$ equal to $1/|L|$ above $|L|=1/2$, and at most $1/|L|$ for $0<|L|<1/2$. Use $v\mapsto qv\bar q$ for this possibly shortened quaternion $q$. Reverse edges use transpose. The smooth map is covariant at both ends, a contraction, and has bounded derivative in $L$. In arguments requiring exact unitarity one may use normalization above $1/2$ and the straight product below, an exactly equivariant measurable choice also respecting axial reflection.

In a common central chart each such edge differs from identity in second norm by $O_{\log}(1/\lambda)$. Indeed the $k_2$ kernel restricted to the plane has row sum $O(\log(2M))$. Thus the averaged quaternion derivative costs $O_{\log}(1/\lambda)$ in energy dual by the $p_z$ bound. In the reference use Poincaré for its fluctuations. Its mean is real by color symmetry and differs from one by $O_{\log}(M/\lambda^2)$ by the individual path square estimate of WB43 §4. Transfer by the derivative bound against (3), or WB43 (6) on the old inputs. Normalization has the same cost, since the distance from $1$ on $|L|<1/2$ is already bounded below. In particular changing companion on one edge costs $O_{\log}(1/\lambda)$ in the raw second norm by cancellation of the two endpoint gauges.

For the reflection calculation use the unit version. Given a strip of width one coarse edge and length $j$ along another axis, keep its longitudinal rails. Use a transverse connector with companion chosen **outside the strip axes** on each end and at intermediate cuts. Each connector is then measurable on its site plane. At the midpoint cut of a length-$2j$ strip, let $P_\pm$ be the two outer connectors transported back to the cut along the rails, both oriented across the width. Write $P_0$ for the cut connector. The two halves are independent reflected copies conditional on the tangent links on both fixed planes, because of slab confinement and the axial reversal rule. For $U=P_+-P_0$ and $V=P_--P_0$,
$$
 \mathbb E|U-V|^2=2\mathbb E|U|^2-2\mathbb E|\mathbb E(U\mid\text{cuts})|^2 .
$$
The left side is the squared chord of the double strip, by the unit rail products. The single strip has squared chord $\mathbb E|U|^2$. Start with the unit square covered by one chart. Double and concatenate the binary pieces as in [XR42 §1](cross42.md), obtaining $O_{\log}(\sqrt j/\lambda)$ in second norm. Revert only the **two end connectors** at cost $O_{\log}(1/\lambda)$ each. Commuting an added edge across the bounded number of later coordinate runs proves (7) for the unit version, including reverse by transposition.

In the enlarged lift of size $O_D(r)$ in (1), [AT43 (1)](thin43.md) in [CS43 §3](seed43.md) compares every path of one edge with its straight segment at cost $O_{\log}(\lambda^\zeta\sqrt M/\lambda)$ simultaneously, for arbitrarily small fixed $\zeta>0$. Use fixed sufficiently large order, any prescribed polynomial failure power and the union over coordinate rectangles before sorting the runs. The maximum lengths here and below are $O_D(r)=o(\beta)$ with diverging period margins. Thus $|L|>1/2$ simultaneously off that exception, the smooth version has (7) too, and the straightening price survives normalization. Derivatives always use the smooth version. This explicit separation avoids differentiating an exceptional-event indicator or assuming an inverse moment of $|L|$.

## 6. Summing the costs and returning to the actual mark

Restart $D$ as the exterior parameter of MW45. For $r\ge\lambda$ set $\zeta=\eta$, use the same $N$, and suppose a uniform true-cell **first** norm for all dyadic sides through $L_0$ with $M\le L_0\le r$. For $r<L_0$ use the previous conclusion directly. In [NS45 §2](nccheck45.md) the unit-amplitude return on the summed compact score costs, up to fixed logs and fixed $D$,
$$
 A_1=(r/L_0)^2\lambda^\eta N\sqrt M/\lambda,\qquad
 A_2=N^{5/2}(L_0/M)/\lambda,\qquad
 A_3=\lambda^\eta N^2\sqrt M/\lambda.                               \tag{8}
$$
Indeed first straighten the $O_D(N)$ coarse steps and compare the joined runs with the actual prefix at side $L_0$. The first moment gives $A_1$. At each child side $s$ following $O_D(s/M)$ grid steps costs $O_{\log,D}((s/M)\sqrt N/\lambda)$ in second norm by (7). Against this error use the true unrotated child second norm bounded by $C_{\log,D}(s/M)^4 N^{-2}$ by subdivision at $M$. Summing over children, then sides, gives $A_2$. Straightening these steps separately costs $C_{\log,D}\lambda^\eta (s/M)\sqrt M/\lambda$ with the same probability control. Against the child first norm $C_D(s/r)^2$ this sums to $A_3$. The intersections at $M$ cost $O_{\log,D}(N^2\sqrt M/\lambda)$ by WB43 (10), MP45 (1) and the connector bound. For signed faces intersect at the shifted linear base, using CR45 (3) on the actual traversal. The comparison aligns all incoming paths from a common root. No second moment of the full $L_0$-cell packet is used.

Here are the other inputs needed for the exponent change. At the new $M$, §§2–4 give central linear-form estimates and a cutoff energy discrepancy in second norm, with the same polylogarithmic maxima as before. Thus the local proofs used are as follows.

* BC43 §2 and WB43 §4 give the sharper $O_{\log}(\sqrt M/\lambda)$ **first** error for a true packet. The ordered second insertions there cost $M^{3/2}/\lambda^2\le\sqrt M/\lambda$. The original derivative in CR45 §2 has the same bound in second norm of its energy dual, using the changed suffix estimates there with a single discrepancy factor. In MP45 §§2–4 the double insertion after independent shifts costs $M/\lambda^2$ and the mean-gradient substitution costs $M^2/\lambda^3$. Both are $O(1/\lambda)$. Its averaged packet error therefore still costs $O_{\log}(1/\lambda)$. The incidence estimates are deterministic. These uses require $M/\lambda$ to have strict power slack, available here.
* [MW44 (2)](matching44.md) still has price $O_{\log}(1/\lambda)$. Its §§2–4 use the central coupling, reference estimates and open inverse bounds. The near Hessian and the rooted inverse contract at a fixed power by §2 above, and the terms $M/\lambda^2,M^2/\lambda^3$ are absorbed. The mass coefficient test in its §5 uses $\lambda/M^2=o(1)$. The $M^{-1/10}$ nonharmonic remainder needed for the substituted multiplier in its §6 is **not** used. Use [CR45 §§3,7](critic45.md) throughout with the unmodified reading as multiplier.
* On a unit patch the discrepancy of the coarse frames in one common chart costs $O_{\log,D}(\sqrt N/\lambda)$ by (7) and the one-edge bound. Multiply by the raw packet second norm before changing the suffix. Sum the differentiated hats with their signs in the **same** auxiliary field as MW45 (12), paying (8) only on the aggregate. The $O_D(N^4)$ patches with factor $1/N$ cost
$$
                     A_4=N^{7/2}/\lambda.                           \tag{9}
$$
The multiplier may be chosen by the exterior. Its derivatives are those of the unchanged actual mark. The raw coarse frame at fixed gauge parameters meets the variation on only boundedly many coarse edges plus the incoming runs. Each path there has $O_{\log}(M)$ occurrences, and $h$ or $Y_h A$ has per-link second norm $O_{\log}(M^{-1})$ in MW44 notation. The normalization has bounded derivative, so the frame price is $O_{\log}(1/\lambda)$ per patch. The projected-normal derivative holds raw edges fixed and has the same price by SH40 (8). Actual mark prefixes meet $O_{\log,D}(N)$ patches per cell. The $N^{-2}$ second norm per cell gives total prefix cost $O_{\log,D}(N^2/\lambda)$. On a listed cell the frame change from the true prefix costs $O_{\log,D}(\lambda^\eta N\sqrt M/\lambda)$ by straightening and the chart connector. The coefficient pairing costs $O_D(N^{-2})$. Summing gives $A_3$, including the smaller true suffix derivatives. Thus the remaining errors, including the raw velocity comparison CR45 (7), cost at most fixed logs times
$$
                         A_3+A_5,\qquad A_5=N^3/\lambda .
$$

For clarity, here are the maximal powers before introducing small slack. The side exponents are $p=\log_\lambda r,b=\log_\lambda M,c=\log_\lambda L_0$ ignoring dyadic rounding.

| $p,b,c$ | $A_1$ | $A_2$ | $A_3$ | $A_4$ | $A_5$ |
|---|---:|---:|---:|---:|---:|
| $47/42,5/6,1$ | $-5/84$ | $-5/42$ | $-1/84$ | $0$ | $-1/7$ |
| $23/20,1,1$ | $-1/20$ | $-5/8$ | $-1/5$ | $-19/40$ | $-11/20$ |
| $5/4,1,23/20$ | $-1/20$ | $-9/40$ | $0$ | $-1/8$ | $-1/4$ |

In rows one and three subtract $\delta$ from $p$. In every row subtract $\eta$ from $b$ and charge $\lambda^\eta$ where displayed, with $0<\eta<\delta/10$. All powers are then negative and only improve for smaller $r$. The first row is a **fallback on the old chart** independent of §§2–4. For all rows initialize with the first-moment bound through $\lambda$ from [SHL44](shell44.md), [EH44 §2](exterior44.md) and CR45 for signed cells. For the large chart apply row two first to obtain the $23/20$ first moment. Then apply row three. A single return at $L_0\asymp\lambda$ in row three would give positive power $1/4$ in $A_1$. Conversely rows two and three also work without §5 by using the old MW45 axial products and replacing $\sqrt N$ by $N$ in $A_2,A_4$. This last observation separates the two new arguments.

To specify the passage, use [SHL44 §§2–4](shell44.md) in each row. Compact potential differences are $O_D(\log(2r)/r^2)$ and $M\log r=o(r)$. For a zero-total test, the common-cutoff shell costs $C D^{-5} r^{-2}$ pointwise. The compact scalar score tested on itself with $g(s)=s/\sqrt{1+s^2}$ gives its bounded first norm by orthogonality. Use the even-base reflected sum, the signed tree change (8) and absorption at **the same side** exactly as SHL44 (6)–(8). Only then use the side-$Dr$ first moment for general arrays with shell size $C D^{-4}r^{-2}$, giving $C D^{-2}$ in upper limit. In row two the powers have room for a fixed enlargement, in rows one and three first decrease $\delta$ for this step. This proves MW45 (2). The directional velocity and exterior score bounds just obtained give CR45 (6)–(7) on the common augmented raw law. CR45 §4 applies the determinant cutoff on the original interior Jacobian, with polynomial derivatives, inverse-polynomial smoothing and only logarithmic Stein derivative loss for fixed list dimension. This proves its conditional total variation statement. For smaller $r$ use the earlier conclusions. The finite-time law passes to stationary windows at fixed cutoff by Perron convergence as in RL40 §1, with bounded exterior approximation afterwards.

## 7. Physical consequences and proposed failure tests

On the [MC35 §4](matching35.md), [RH41](rh41.md) inputs take dyadic $m=1/a$, $n/m^2\to\infty$, $b_m\to\infty$, $b_m=o(m)$, the unsmoothed mark with its bridge and $q_m=q\in(0,q_*)$ in the indicated range. At every such stationary crossing,
$$
              \liminf\beta_m/m>0,\qquad
                 \beta_m=o(m^{8/5+\epsilon})\quad(\epsilon>0).
$$
Indeed along any subsequence with $m\le\lambda^{5/4-\delta}$, fixed lists of translated and reflected packets converge to their Gaussian comparison by (1), [DC44 §3](driftcheck44.md) and the common-root change. The bounded filters give $q_m\to q_*$ as in MW45 §6, impossible at the stipulated $q$. Take $\delta$ so $2/(5/4-\delta)<8/5+\epsilon$. The lower side still uses RH41. Row one alone gives the upper power $84/47+\epsilon$.

With the further inputs of EH44, its (1)–(2) apply with $p=5/4-\delta$, including $\log Z^0_{2u}(n)\ge c_\delta(n/u)^3$ for $1\le u\le\lambda^p$, $n\ge K_\delta u$, $\lambda$ sufficiently large, on the actual Perron normalization. With the buffer, whole colors, nonsingularity and invariance of CR45 §§5–6 the reflected singlet comparison and its survivor ratio apply on (1). These exhibit soft local readings at the excluded scalings. They give neither the neutral upper bound nor vacuum simplicity nor a total nontrivial matching **at the crossing**. No singular selector or charged-sector inference follows.

The first test is to attack (5) on a ball touching an edge of the chart, keeping the full depth count and the actual packet under the restriction. A loss proportional to $\log H$ on the leading coefficient in (3) would also break (6)'s absorption at fixed $D$. For (7), a connector wandering across the cut can correlate with both halves, and using unnormalized rail products would invalidate the chord identity. The [finite controls](matching46.py) test these risks and the powers, without verifying any Wilson asymptotics.

**Next estimate.** At $r=\lambda^{5/4}$ even an ideal $M=\lambda$ leaves $N^2\sqrt M/\lambda$ of order one. Bound the sum of the true-to-averaged packet changes and the actual marked velocity errors before summing absolute cell costs. For the selected mark a variance estimate on the tree difference would suffice for the value comparison, but a discontinuous joint selector still needs the velocity or a substitute. A stronger local exclusion alone leaves the positive calibration open.

**Search and provenance.** Used the [round 46 search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), [previous handoff](sources45.md) and the local arguments above. Targeted main and open-PR searches for Wilson reflected strips and harmonic Whitney trees gave no hits. The literature search on smeared Wilson paths and site reflection led to P. V. Pobylitsa, [eq. (1.2)](https://arxiv.org/pdf/hep-th/0702123#page=1) on Constantin Bachas's rectangular inequality, and Aleksandar Mihajlovic, [§3.3, pp. 30–31, Theorem R3](https://arxiv.org/pdf/2611.11534#page=30) on free-box site factorization and [§62.4](https://arxiv.org/pdf/2611.11534#page=326) on time smoothing. The torus proof here uses two fixed planes, the original unsmoothed action and slab-confined rails. The search on four-dimensional weak-coupling chart and harmonic estimates supplied no replacement for the two absorptions. No external continuum claim is imported.
