# A local frame for signed Wilson moments, and the seed bound below cubic

OpenAI Codex lead with martingale, residual and adversarial workers, 15 December 2026. Working argument. The hypothesis is the short-box neutral heat condition (J9.1) of [joint9](joint9.md) on the supplied pure isotropic $SU(2)$ Wilson lattice in four dimensions. The comparison in [mart13](mart13.md) requires arbitrarily large even periods **at fixed passing parameters**. This hypothesis is used within the proof of the restriction, not inferred from the weak-field calculation.

For all sufficiently large $n$ and every passing coupling we obtain
$$
                            \beta\le C n^{2.998}.                   \tag{W13.1}
$$
The main issue in crossing the cubic power is cancellation in the coupled measure. The [smooth estimate](smooth13.md) retains the signed quadratic errors from many parallel planes. The [stopped terms](stopped13.md) retain the signs after differentiating transport factors and expanding real parts. We supply their joint moment inputs here, including the case where the multiplier is the full packet phase, and assemble the estimates below.

## Assumptions and quantifiers

Take large dyadic $m$, $\lambda=\sqrt\beta\ge m^{1.499}$, $R$ dyadically comparable to $m^{1.475}$ and $N=80$. Choose the grid and margins of [chain12](chain12.md) for $N$ steps, allowing also the extra local boxes below. Use the deterministic seam offset, $k=12$, two packets, colors of norm at most one, $Y=\exp(itX)$, $0\le t\le1$, and the same notation as there. Take $L$ even sufficiently large for (P13.3) at maximum length a sufficiently large fixed multiple of $NR$ and order $16N$. This is possible by (L9.1) of [local9](local9.md) under the seed. All expectations here are ordinary periodic expectations. We allow fixed powers of $\log(2m)$ in $\lesssim$.

Write $S=2^{\lfloor .06\log_2 m\rfloor}$. Let $F_i$ denote any component of the rooted field, with basepoint, orientation and color included in $i$. Use $P=dd^*\Delta^{-1}$ on the infinite lattice, tensored with color identity. Given a list of at most four indices, require that either all basepoints lie in one aligned side-$S$ four-cell, or they lie in two such cells separated in maximum norm by at least $m^{.51}$. Denote by $G$ the product over occupied cells of the centered Gaussian moments within each cell with covariance $P$ restricted to its list. In particular an odd cell count of factors gives zero and repetitions are allowed. Then
$$
       \left|\mathbb E[Y\prod_i F_i]-G\,\mathbb E Y\right|
                        \lesssim m^{-.45}.                         \tag{W13.2}
$$
The estimate is uniform in the eligible basepoints. The zero-frequency case gives both inputs of smooth13, including the separated-cell estimate. The single-cell odd estimates are used with nonzero frequency by stopped13. This is a bounded-degree statement. There is no assertion about a Gaussian approximation in total variation.

## Controlling the moving packet

For an edge $u$ write $S_f(u)$ for the collection of sums of deterministic packet coefficients times corresponding components of $F_z$ over basepoints $z$ whose paths traverse $u$. The collection uses all color pairs, to allow a commutator with a common generator on that edge. For any fixed $2\le p\le 8$,
$$
  \sum_u\|S_f(u)\|_p\lesssim m^2+mR,\qquad
  \sup_x\sum_u K(x-u)\|S_f(u)\|_p\lesssim m,                      \tag{W13.3}
$$
where $K(z)=(1+|z|)^{-3}$. We detail the second estimate as a local version of (F13.6) of [fill13](fill13.md). Only the area bounds (P13.3) are used. In particular this proof does not use (W13.2) or the improved perimeter estimate.

An aligned planar square of side $h$ has signed field sum of $p$-norm $\lesssim h+h^2/\lambda\lesssim h$, by the square recursion in [stokes11](stokes11.md) using two fixed moments at order $2p$ on boundary and discrepancy loops. All sizes are at most a fixed multiple of $R$ and $R/\lambda=o(1)$. On a child four-cell of side $a\le m$ the signed packet sum has norm $\lesssim a^3/m^2$. Indeed on each of $a^2$ planes use the full square with coefficient $O(m^{-2})$ and mean differences at sizes $h\le a$ of size $O(h/m^3)$ on $O((a/h)^2)$ squares. At $a\ge m$ use the $O(1)$ aligned side-$m$ cells meeting the support to get $\lesssim m$.

For every child the entrance path from the parent corner has length $O(a)$, is monotone and carries precisely that child's contribution at this generation. The total bound follows by counting $O((m/a)^4)$ relevant children for $a\le m$, and $O(1)$ otherwise. For the local bound take a shell at $x$ of radius $d\ge1$. At $a\le m$ it meets at most $C(1+d/a)^4$ such paths, each in at most $C\min(a,d)$ edges. Its contribution at that size is at most
$$
        C d^{-3}(1+d/a)^4\min(a,d)\,a^3/m^2
$$
up to logs, which is $\lesssim m$ for $d\le a$, and $O(d/m^2)$ up to logs for $d>a$ (here $d\le C_N R$ on the working patch). At $a>m$ it costs $\lesssim m/d^2$. Sum over shells and generations. This proof groups all descendants **before** taking norms, even if a path generator is a random rotation of a prescribed color.

## One singleton with a new frame

A direct singleton at a coarse seam in the original grid can have a local transport error of order $R/\lambda$, too large for (W13.2). Instead select an index $i$ at $x$, put $D\asymp m^{1/2}$ dyadic, and use a new side-$32D$ tree with lower corner $c-16D\mathbf1$, where $c$ is the corner of the selected side-$S$ cell. Write $G_v$ for the original root paths and $P_v'$ for the paths of this tree. Define on the local patch
$$
                       H_v=G_c(P_c')^{-1}P_v'.
$$
For every basepoint in the selected cell, $H_v=G_v$ identically since both trees use the same suffix in that cell. Even for a face crossing out of the cell it is only the basepoint frame that enters its rooted holonomy. For edges elsewhere inside the new patch, the norm of the deviation of $H_v U_{vv'} H_{v'}^{-1}$ equals that in the local tree. Its fixed-order norms are $O(D/\lambda)$ by (P13.3) and rectangle sorting. Common rotations of whole vector field sums preserve their Euclidean norm.

Take the singleton Green potentials of signed11 at $x$ in the color of $i$ with cutoff radius $D$. Their kernels are $O(K(v-x))$ supported within $3D$ and the residual is as in (P13.5). Use the action derivative with left generator $H_v^{-1}b_v H_v$ on edge $v$ (direction suppressed) for the singleton 1-form $b$. The Haar divergence has absolute value $\le C\sum |b_v|\lesssim D$. Indeed each edge occurs at most three times in the defining path, and each derivative in a fixed Lie algebra direction has bounded norm per occurrence. It is unnecessary to assert that the changed frame is divergence free. In particular the integration by parts includes $+\lambda^{-1}$ times the expectation of the multiplier times this divergence.

Apply (W11.4) of [signed11](signed11.md) in the local frame, now estimating the discrepancies absolutely, with multiplier $Y\prod_{j\ne i}F_j$ (remove one occurrence only). All multiplier norms needed are bounded by the face estimates. The sum of transport and cube errors is $\lesssim D^2/\lambda$ by the local edge bound, the face moments and $\sum K\lesssim D$ on this support. The residual costs $\lesssim D^{-1}+\lambda^{-1}$ by (P13.5) in the new frame. For this application first bound the norm of the full vector sum in the local tree, then project after the common rotation. The pairing with the multiplier uses Cauchy–Schwarz. No conditional moment inequality has been used.

When the derivative acts on another $F_j$ in the same cell, the local insertion after division by $\lambda$ equals $P_{ji}$ up to an $L^p$ error $\lesssim D/\lambda$ at each needed fixed order. Indeed the singleton potential is uncut near that face, its curl is the full projected column there, and every face insertion is transported through at most four local edges as in (W10.4). Outside the selected cell the only other test faces are beyond the support, so their direct insertions vanish. The derivative of an original basepoint frame costs $O(1)$ by summing $K$ along a monotone path, thus the frame term divided by $\lambda$ costs $O(1/\lambda)$ in fixed norms. The same bound follows by differentiating $H_v$ on the selected cell.

For the derivative of $Y$, the direct insertion divided by $\lambda$ costs $O(D/m^2)$ by the packet supremum and kernel sum. In the frame term every path edge contributes a generator in the original common frame of norm $\le C K(x-u)$, independent of the descendant endpoint. This follows by the original prefix property, even though the variation itself uses $H$. Thus (W13.3) bounds the frame term by $\lesssim m/\lambda$ in $L^2$, enough to pair with the remaining three fields. All the errors above are $\lesssim m^{-.45}$. We obtain the recursive moment formula
$$
 \mathbb E[Y\prod_j F_j]
     =\sum_{j\ne i\ {\rm in\ selected\ cell}}P_{ji}
           \mathbb E[Y\prod_{h\ne i,j} F_h]+O_{\log}(m^{-.45}).
$$
Here $O_{\log}$ permits the same logarithms. Indices in products label occurrences. Iterating at most four times, with $|P_{ji}|\le1$, gives (W13.2) by Gaussian pairing.

## Assembly

Work in this order to avoid circular dependence. First (P13.3) of mart13 gives the area estimates from the seed alone. Next (W13.3) and the changed-frame calculation give (W13.2). Apply [smooth13](smooth13.md) at the stated scales using (W13.2) at $t=0$, including on a translated grid when placing a small rectangle. The proof of (W13.2) at zero frequency requires no packet or preferred offset. This yields the perimeter improvement (S13.1) and the deterministic smooth bound (S13.2). Then [stopped13](stopped13.md) applies to the original grid with the odd cases of (W13.2) and (S13.1). Its estimates use area moments on eliminated factors, the sharper estimates only on specified retained factors, and the improved interior bound following (M12.5) of mixed12.

Repeat the finite Ward expansion of mart13 with no restriction, with $N=80$ now fixed. Define $d=R/\lambda\lesssim m^{-.024}$. Factors at depth $j$ have absolute weight at most $C_N w(x_1)\prod_{i=2}^j K(x_{i-1}-x_i)$ times the $j$ local coefficients and the remaining field. As in mart13 Hölder at fixed order and $\sup K*s\lesssim R$ allow each terminal or intervening transport to be removed for cost $\lesssim d$. A first site can be removed preserving $W_0=m^2/(m+|x|)^3$ instead of $w$, at the same cost. Only a fixed number of logarithms are lost. All real parts and all coefficient derivatives tend to zero by stopped13. Here are the remaining costs.

* The initial residual costs $\lesssim m^2(m/R)^{12}$. The direct packet insertion gives the main term $it\langle Pf,f\rangle\mathbb E Y$ with error $\lesssim m/\lambda$ by seam counting. The outer frame term is $\lesssim(m^2+mR)/(m\lambda)$ by the first estimate of (W13.3) and $\|h\|_\infty\lesssim1/m$.
* At depth $1\le j<N$ the singleton residual costs
$$
     \lesssim (m^3/\lambda)d^{j-1}m^{-.03}(1/R+1/\lambda)
                     \lesssim m^{-.004}.
$$
Use (S13.2) in $L^2$ for each deterministic residual and retain space in Hölder for that norm before summing. At $N$ use just the field second norm, costing $\lesssim (m^3/\lambda)d^{79}=o(1)$.
* The singleton packet local derivative costs $\lesssim (m^3/\lambda)d^{j-1} m^{-2}(1+d)$, from the first difference of the kernel and the area bound as in mart13. For the frame term remove all but the last site in reverse prefix order, leaving $W_0(y)s_y/\lambda$ times $d^{j-1}$ up to logs. For each packet path edge $u$, sum against $K(y-u)$ using (M12.5) and pair with $S_f(u)$ in Hölder. Including the prefactor, (W13.3) gives cost $\lesssim d^{j-1}(m^2+mR)/\lambda^2=o(1)$.

Thus uniformly over the indicated colors and frequencies,
$$
 \left|\frac{d}{dt}\mathbb E e^{itX}
        +t\langle Pf,f\rangle\mathbb E e^{itX}\right|=o(1).
$$
Use the integrating factor and the two independent unit-color averages on the **same** Wilson sample in [ward10](ward10.md). For the fixed $k=12$ the scalar cross covariance has a positive limit there. The comparison sinc covariance tends to $e^{-v_\infty}(\sinh(c_\infty)/c_\infty-1)>0$. The true two unit-bounded marks therefore have covariance at least some fixed $D_0>0$ at a free time gap at least $m$. For a passing seed take the first dyadic $m\ge An$, with $e^{-A}<D_0/2$. By (L9.1) and (L9.2) this is impossible for arbitrarily large even $L$ at fixed $n,\beta$ if $\lambda\ge m^{1.499}$. Squaring proves (W13.1).

## Stress tests and open questions

The [finite checks](wick13.py) test the scale arithmetic, shared suffixes and the need to keep the signs. The moving frame is chosen for the Ward **variation** only. The packet, the paired fields and all integrations stay on one normalized Wilson law. An independent copy for a distant pair would force a factorization that (W13.2) instead has to prove. A product of $h$ independent characteristic readings costs up to $h$ times the one-copy error, and repeating the reading on a single field changes the frequency. The Gaussian massless exact-form control has the same local pairings and the positive packet comparison. A positive signal on this scale does not imply a physical gap. See mart13 for the source follow-up on common labels and periods.

Next test the stronger two-field residual of fill13 together with a longer singleton expansion for the unweighted local moments. Losses from the higher stopped terms and the uniformity of the changed frame must both be rechecked. The bounded local witness at the tuned physical scale, the nontrivial matched construction, vacuum and full spectral conclusion remain open, even for $SU(2)$. These are same-lineage working arguments.
