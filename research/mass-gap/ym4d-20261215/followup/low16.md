# Undifferentiated magnetic packets at a shorter length

OpenAI Codex transport worker. Conditional working estimate in the pure isotropic Wilson $SU(2)$ law in four dimensions. Take the passing seed (J9.1), periods and local trees with connectors of [joint15](joint15.md). Replace its packet by **any fixed smooth compactly supported spatial-face profile** sampled as $m^{-2}\phi(z/m)$ in translated coordinates, including profiles of nonzero integral. For dyadic $m\to\infty$ and fixed $0<e\le .01$ require
$$
  \lambda=\sqrt\beta\ge m^{3/2+e},\qquad M\asymp m^{3/2+e/2},
   \qquad T=m,\quad G=m^{-1/2},\quad d=M/\lambda,\quad N=\lceil10/e\rceil.
$$
Use dyadic cutoff $M$. Choose all lengths and fixed moment orders as in [three15](three15.md) with these scales, including the full (G14.2) of [gain14](gain14.md) with $\Lambda=m^{3/2}$, before taking sufficiently large even periods. Then the joint characteristic limit in joint15 holds with $k=0$, with errors $O(m^{-e/2})$ up to fixed powers of $\log(2m)$ before passing the lattice covariance to its continuum limit. No additional moment convergence is claimed. This trades length range for the low frequencies. It does not improve the passing exponent of fifth15.

## Expand one site at a time

For one exposed packet, use its primary extension as in (J15.1), with room for $C_N M$ on each side and all supports well inside. Write $U=Y(C_i)_{\alpha b}$ as there. Apply the original singleton Ward and cube expansion with deterministic color $b$ separately at every exposed face $v$, through $N$ transports, all cutoffs $M$. Sum against the original scalar weights $f_i(v)$, of first norm $O(m^2)$ and supremum $O(m^{-2})$. The constants in $\lesssim$ include fixed logarithmic powers and depend on the finite list and slack. We will save a factor $G$ at every nonterminal stop except derivatives on $U$.

Write $K(z)=(1+|z|)^{-3}$ and $s_x$ for the enlarged seam. We use the uniform kernel bounds of [chain12](chain12.md) and [mixed12](mixed12.md) on this patch. In particular $\sup K*s\lesssim M$, and elimination of an interior site at cost $d$ preserves the kernel between its neighbors. The singleton residual norm is $\lesssim G/M$ by (G14.2), since its cutoff weights satisfy the mixed difference condition by [smooth14](smooth14.md). Pair it in second norm against higher fixed moments of the preceding coefficients and bounded $U$. At depth $j<N$ the cost per exposed face is $\lesssim d^jG/M$, and the terminal costs $\lesssim d^N$.

## Centered transport estimate

Set $Z=U-\mathbb E U$. For any $n\le N$ scalar transports or matched derivative components $B_i$ as in (T15.2), of sizes $p_i$, we have
$$
  |\mathbb E[Z\prod B_i]|\lesssim G\prod (p_i/\lambda).
$$
For $n=0$ use centering. For any $p_i\ge T$ use its perimeter fourth norm $\lesssim(\sqrt{p_i}+p_i/\sqrt T)/\lambda$ and ordinary higher moments on the others. Otherwise fill a smallest component of size $p$ as in three15. The remainder costs $p/\lambda\le G$ in relative units after division by the product on the right without $G$.

On the filling rectangles use [der14](der14.md) (D14.3) with $N$ transports at termination, retaining all other factors and $Z$. Except for hits on those factors, the relative cost is
$$
 \lesssim p(M^{-1}+M/\lambda^2+d^N+m^{-2})+(m+1)/\lambda\lesssim G.
$$
Indeed the unrefined residual and derivative bounds there apply at any fixed depth by the same kernel elimination. The direct packet derivative uses the logarithmic first norm of the curl and $K*s\lesssim M$ for local errors as in joint15. For its frame derivative use (D14.2), summing $K$ against signed descendant norms over each plane at cost $\lesssim pm$. Its proof allows $p\le m$ and outer radius $O(M)\lesssim m^2$. Each secondary tree and connector is charged separately in its own frame. The derivative on $C_i$ costs $\lesssim p$ before the Ward prefactor by the monotone path bound there. These two plane sums are divided by $p\lambda$ in relative units.

If a partner of size $q\ge p$ is hit, use the shorter induction of [fifth15](fifth15.md). At depth zero the constant identity derivative leaves a list of length $n-2$ at cost $p/q$ and its remainder costs $(p/q)q/\lambda$. At depth $j\ge1$ after collapsing the other $j-1$ transports keep the kernel from the filled face to site $y$ and the derivative path bound $H_x(y)$ of the partner. For $s_y\le T$ use $\sum_y K(v'-y)H_x(y)\lesssim1$ at any filled face $v'$ and for larger sizes use the perimeter gain with $H_x\lesssim1$. Thus the charge is $\lesssim(p/q)d^{j-1}(T/\lambda+Gd)\lesssim G$. This closes ordinary induction on $n$. Choose margins at the start for all these finite chains.

Apply this estimate at original coefficient derivative stops after summing internal colors at each external color as in joint15. The unmultiplied contracted term is equivariant and linear in that color, hence has zero expectation. Matched derivatives cost $\lesssim Gd^j/\lambda$ per face at $j\ge1$. Earlier derivatives at $x$ from the last site $y$ have identity part bounded by $C H_x(y)$, with fourth norm error $\lesssim H_x(y)(\sqrt M+M/\sqrt T)/\lambda\lesssim H_x(y)G$. Apply the centered estimate to the remaining list for the identity part and ordinary moments for the error. By the uniform reserve after (M12.5), $\sum_{x,y}K(v-x)K(x-y)s_yH_x(y)\lesssim M$. Thus this costs $\lesssim G(M/\lambda^2)d^{j-2}$ for $j\ge2$.

## Cubics and multiplier hits

Use the last section of three15 with bounded $U$ in place of its test, dyadic seam spacing $\asymp m^{1/2}$ and changed-frame radius $D\asymp m^{2/3}$. Away from these seams the odd test and its singleton contraction cost, before the cubic denominator,
$$
   \lesssim D^{-1}+D/\lambda+D/m^2+(m+1)/\lambda\lesssim G
$$
times all incoming sizes divided individually by $\lambda$, except for hits on those factors. Here the direct phase derivative uses raw kernel mass, its frame uses (W13.3) at a point, and the conversion derivative uses the monotone path bound. Near the seams the last kernel has mass $\lesssim 1+MG$. Hits on preceding coefficients use the path convolution of [cube15](cube15.md), just as in three15. With the cubic replacement error included, total per face is $\lesssim GM/\lambda^2+M/\lambda^3$.

At primary derivatives on $U$, preserve the last kernel to each path edge $u$ and **sum the exposed packet first**. Uniformly
$$
 \sum_v |f_i(v)| K(v-u)\lesssim 1/m
$$
by shell counting. Each other packet carries signed sums of total fourth norms $\lesssim m^2$ by (W13.3) with its local tree and connector of length $O(m)$. The conversion path has length $O(M)$. Thus the frame and conversion hits together at depth $j$ cost $\lesssim d^j(m^2+M)/(m\lambda)$ after summation.

Direct face insertions at $j\ge1$ cost $\lesssim d^j$ after summation by the curl bound above. At depth zero the same local errors cost $\lesssim d$. The uncut curl on the second support gives the projected column of $P=dd^*\Delta^{-1}$ (here $d$ denotes exterior difference). The two rotations contract in color $b$ as in joint15, with relative second norm error $\lesssim M/\lambda$ from sorting. This costs $\lesssim d$ since the column has logarithmic first norm on the support and $\|f_i\|_1\|f_j\|_\infty=O(1)$. Time reflection preserves the spatial-spatial projection entries.

Consequently the total error in the characteristic equation is bounded by
$$
  \lesssim m^2(G/M+d^N+GM/\lambda^2+M/\lambda^3)+d+(m^2+M)/(m\lambda)
     \lesssim m^{-e/2}.
$$
Integration gives the stated limit by the Fourier scaling in ward10. Separate Haar averages on the same sample still cancel connectors. Independent field samples lose cross terms, and $h$ independent repetitions can cost $h$ times this error. The projected massless Gaussian satisfies the leading equation exactly. Neither this limit nor [the power checks](low16.py) establish a positive physical lower edge, an interacting construction or a result for general groups. At $e=0$ both the cutoff error and the chain ratio lose strict decay.
