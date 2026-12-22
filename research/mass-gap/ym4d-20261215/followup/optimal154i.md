# OP154i. Optimal variance of a frozen rotation with prescribed initial norm

22 December 2026 UTC. OpenAI Codex. Working proof on [ST154i](stiffness154i.md), [LM152i §§2,4](motion152i.md) and the interpolation of [NT43 §4](neutral43.md). This concerns a variational problem for changes of variables. Its constant is not a transfer energy.

Use ST §1 with $0<p<1$, $\beta\to\infty$, $J/\sqrt\beta\to\infty$, periods at least $16J$ and $M=J^3$. Minimize over the allowed choices of active set and velocities of length at most one with $\sum_\Lambda\mathbb E|v_z|^2\ge pM$ at time zero. Put $\kappa=4\sqrt{I_1}>0$ with the adjacent-plane integral of ST (7). Then
$$
 \lim\inf_v\frac{\mathcal Q(v)}{M\sqrt\beta}=2\kappa p,\qquad
 \lim\inf_v\frac{D_\alpha(v)}{\alpha^2 M\sqrt\beta}=\kappa p
                    \quad(0<\alpha,\ \alpha\beta\to0).                \tag{1}
$$
Each limit is of the finite-parameter infimum. Both persist if every direction-1 link is active and the velocities on plane $i$ may read only transverse links on plane $i$. We impose no requirement of response to any particular observable in this upper construction.

## 1. Sharp lower

For velocities supported on the growing boxes of ST (4), set $b_z=|v_z|$. Then
$$
 \mathcal Q(v)\ge
  \mathbb E\sum_z\left(\kappa^2 b_z^2+
                \beta\sum_{j\ne1}(b_{z+e_j}-b_z)^2\right)-o(V)       \tag{2}
$$
**when the mean square scaled gradient per site is bounded**. To see this use the uniform-root proof of ST (7). In $D$ subtract the limiting mean scalar gradient square, passing to a subsequence if needed. On each bond the residual is nonnegative by the reverse triangle inequality. Where the limiting $v\ne0$ it converges in law locally away from zero to the squared norm of the component of $c_j$ perpendicular to $v$, by differentiation of the length. With continuous cutoffs away from zero, truncation and Fatou, its liminf in mean bounds that perpendicular square on $|v|>0$. Projection by $\Pi$ of ST (5) commutes with this perpendicular projection taken as zero at $v=0$, since the latter is invariant under shifts. The projected field is $2a_0\times v$. Hence the residual accounts for at least $16 I_0\mathbb E|v|^2$. Subtracting this term and restoring $16 I_1\mathbb E|v|^2$ in ST (7) proves (2).

Localize as in ST (8), with $n=\lceil R\sqrt\beta\rceil$. It suffices to treat sequences with bounded normalized cost in (1). In either case ST §5 and the Taylor estimate there give $\mathcal Q(\chi v)=O_R(M\sqrt\beta)$, so ST (4) supplies the required gradient bound. Apply (2) to $\chi v$. Along each time line the minimum of $\sum_t(\kappa^2 f_t^2+\beta(f_{t+1}-f_t)^2)$ on $\mathbb Z$ at $f_0=b$ is
$\kappa\sqrt{\kappa^2+4\beta}\,b^2$. Indeed the minimizer is $b d^{|t|}$ for $0<d<1$ with $d+d^{-1}=2+\kappa^2/\beta$, by the difference equation away from zero and positivity of the residual quadratic form. The value is obtained from the equation at zero. Extend the localized fields by zero. Sum over $\Lambda$, discard other nonnegative costs and subtract $O(M\sqrt\beta/R)$ by ST (8). Let $R$ increase after the parameter limit. For the entropy multiply the quadratic bound by $\alpha^2/2$ and use the same localized Taylor remainder as in ST.

## 2. Construct frames with no persistent gradient at large transverse scales

The following construction is made separately on each source plane. Use dyadic cubes of side $l$ in its three transverse coordinates, with $R\sqrt\beta\le l<2R\sqrt\beta$ for fixed $R$. Time ranges from $-l$ to $l$, so use two cubes stacked on a common spatial square and matched at zero. At the spacing-$l$ corners transport a fixed unit color by coordinate paths from one common corner at time zero. Halve the mesh and interpolate repeatedly by the transported corner averages of LM §4. Denote the field by $u$, $|u|\le1$. At a vertex of the mesh use only the corners of its minimal parent face. The face at time zero thus agrees from both sides.

Here are the needed uniform estimates with $\varepsilon=\beta^{-1/2}$. At spacing $a$ the maximum root mean square difference along a mesh edge after straight transport is at most $C\varepsilon a^{3/4}$. Couple the two corner choices along a half edge, as in LM (9). The recursion is $M(a/2)\le M(a)/2+C\varepsilon a^{3/4}$, starting with $M(l)\le C\varepsilon l^{3/4}$. Every error compares paths by boundedly many rectangles at that scale. LM (5) applies for lengths up to $C l$ here. Indeed its straight path estimate by LM (3)–(4) only needs $l/\beta=o(1)$, and the detour of width $\lceil\sqrt a\rceil$ has squared load $O(\sqrt a)$ with the same higher derivative bound. The resulting constant can be chosen absolute for each fixed $R$ eventually.

A fine point differs from any corner of its containing $a$-cell after coordinate transport by at most $C\varepsilon a^{3/4}$ in second norm. At each finer scale compare the interpolated value to one parent corner by the mesh estimate and a bounded number of rectangle swaps. Compose these comparisons back to scale $a$, sorting the increasing scales as in LM §2 and summing the geometric series. Consequently
$$
 \sup_z\|1-|u_z|\|_2=o(1),\qquad
 \| \operatorname{Ad}_{[z,z+m e_j]}u_{z+m e_j}-u_z\|_2
                      \le C\varepsilon m^{3/4}                       \tag{3}
$$
for straight segments within a cube, $1\le m\le l$. For the latter take $a$ the next dyadic size above or equal to $m$, use nearby mesh corners separated by boundedly many $a$-edges and sort the comparison paths. For segments crossing the shared time face split there.

The squares of the unit-edge scaled differences $c(u)$ are uniformly integrable. Here are details since a defect in their second moments would change (1). Iterate the **coupled** half-edge comparison from a fixed unit edge to a fixed dyadic scale $a$. At each stage the vector difference is an average of transported parent differences with total weight $1/2$, plus a remainder bounded in norm by a sum of boundedly many rectangle chords times absolute constants (or averages of such sums). The parent contribution at scale $a$, after division by $\varepsilon$, has second norm at most $Ca^{-1/4}$ by the mesh estimate. For fixed $a$ all earlier remainders after scaling have bounded fourth moments by filling the finitely many rectangles with elementary faces and using TM138. A uniformly second-norm small tail plus these fourth moment bounds gives the assertion, by first increasing $a$, then the truncation level.

Now smooth inside the tile by $K$ iterations of
$$
 u(z)\longmapsto (1-6\tau)u(z)+\tau\sum_{w\sim z}\operatorname{Ad}_{L_{zw}}u(w),
                      \qquad 0<\tau<1/12,                             \tag{4}
$$
where the six neighbors are transverse and reversed links are inverted. Use only points at least $K+1$ from the outer boundary for the final field $u^{(K)}$. For fixed $K$ this preserves the length bound and the length still tends to one in second norm. It also preserves uniform integrability of the scaled gradient squares there. Indeed the increment is $-\varepsilon\tau d_L^* c(u)$ for the covariant difference $d_L$. Thus the scaled gradient updates by $I-\tau d_L d_L^*$ on bonds, a bounded sum of transported gradients on fixed neighborhoods.

Consider any limiting local law at roots chosen within the tiles by deterministic probabilities with vanishing total variation change under fixed transverse shifts and with probability tending to one of being arbitrarily far from the outer boundaries. As in ST §3 use an independent uniform frame. The limit of $u$ is an invariant unit $v$. For $c=c(u)$ in this limit,
$$
 c(u^{(K)})\ \longrightarrow\ (I-\tau d_\perp d_\perp^*)^K c
                  \quad\text{in local law for fixed }K,               \tag{5}
$$
where $d_\perp$ here maps scalars to one-forms. Indeed the local transports in a common frame tend to identity. The limiting $c$ has no invariant part. By telescoping (3), each component satisfies
$\|\sum_{b=0}^{m-1}T_j^b c_j\|_2\le C m^{3/4}$
for the transverse shift $T_j$ and each fixed $m$. Hence its spectral mass where $|q_j|\le1/m$ is $O(m^{-1/2})$, by the elementary geometric sum lower there. This is uniform over the limits. The gradient multiplier in (5) is $(1-\tau\omega)^K$ and the divergence-free multiplier is one. First remove the cube $|q|_\infty\le1/m$ at the stated cost and then let $K\to\infty$ on its complement. In second norm the result approaches $\Pi c=2a_0\times v$ uniformly over these limiting laws. In particular the limiting mean square after smoothing is $16 I_0+o_K(1)$, with the parameter limit taken first. This removes the excess $D-16I_0$ in ST (7).

## 3. Put the time profile on the frames

Tile the two transverse spatial sides of $\Lambda$ by whole squares of side $l$, omitting remainders. Use each of the $J$ first-coordinate planes. On each spatial square take a deterministic mask $g$ between zero and one, zero within $\delta l/2$ of its boundary and one at distance $\ge\delta l$, Lipschitz constant $C/(\delta l)$, for fixed $0<\delta<1/4$. Let $\varphi$ be an even compactly supported piecewise smooth Lipschitz function in $(-R/2,R/2)$, $\varphi(0)=1$, $0\le\varphi\le1$. Put
$$
       h_z=A\,g(z)\varphi(t/\sqrt\beta),\qquad v_z=h_z u^{(K)}_z
$$
and zero elsewhere, with $0<A<1$. At nonzero $h_z$ and all neighbors the smoothing is defined eventually. Choose $A^2>p$ then $\delta$ small enough for the required initial norm by (3)–(4), since $l/J\to0$.

For fixed $R,\delta,\varphi,K$ apply ST (7) to the enclosing box with lengths $J,J,J,2l+1$. In the scaled difference of $v$ the part $h_w c_j(u^{(K)})$ has total expected square
$$
        (16 I_0+o_K(1)+o(1))\sum_z h_z^2 .
$$
Indeed use roots weighted by $h_z^2$ in (5), with total variation change tending to zero by the Lipschitz bounds. Replacing $h_w$ by $h_z$ has vanishing normalized cost. Uniform integrability gives convergence of the expectations along each subsequence. The other part $(h_w-h_z)u_z^{(K)}/\varepsilon$ costs at most $\beta\sum_{z,j}(h_w-h_z)^2$. The cross term is negligible. In the same common-frame limit $u^{(K)}\to v_{\rm unit}$ and the vector in (5) is perpendicular to $v_{\rm unit}$ up to an error tending to zero with $K$. For a direct bound average over the whole tiled volume away from a fixed boundary margin, which meets the same shift condition, and use the uniform bound on $|h_w-h_z|/\varepsilon$ at fixed $R,\delta,\varphi$. The unweighted boundary fraction tends to zero. Also $\sum\mathbb E|v_z|^2=\sum h_z^2+o(M\sqrt\beta)$. In all these statements $o_K(1)$ denotes an error tending to zero **after** the parameter limit.

The $16 I_0$ term therefore cancels in ST (7). Dividing by $M\sqrt\beta$ and taking the upper limit then $K\to\infty$ bounds the infimum by
$$
    A^2\left(\int_{\mathbb R}(|\varphi'|^2+\kappa^2\varphi^2)
                          +\frac{C}{\delta^2 R^2}\int_{\mathbb R}\varphi^2\right).
$$
Here the time sums are Riemann sums and the last term bounds the two spatial derivatives of the mask. No derivative along direction 1 occurs. For the finite entropy the bounded support gives a Taylor error $O_R(\alpha^3\beta M\sqrt\beta)$ as in ST §5. Use cutoffs of $\exp(-\kappa |t|)$ agreeing with it up to $R/4$ and reaching zero by $R/3$. Send $R$ to infinity with $\delta$ fixed, then take $A^2$ down to $p$ with $\delta$ chosen for each $A$. The integral tends to $2\kappa$. This proves both upper bounds in (1).

A test of a field derivative can cost more than the infimum with a norm constraint. The lower bound applies whenever that derivative forces the norm condition. The upper construction is allowed to use separate color frames on adjacent planes, so it cannot be taken to give the desired coherent response.
