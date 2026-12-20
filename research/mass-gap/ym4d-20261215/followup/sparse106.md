# AC106. Conditioning a pair of spatial squares together

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic106. Same-family working extension of [AP106 §§2–5](alternative106.md), dependent on its estimates and inputs. Independent verification open. Same pure Wilson theory, isolated spatial row law, periodic sides, cost and normalization. No empirical or framework premise.

In the separate sparse-list corollary of AP106 replace $0\le\alpha<2$ by
$$
                         0\le\alpha<8/3.                            \tag{1}
$$
The allowed count stays $D\le c\beta^{1/3}$ at each crossing. The minimum distance $R_0$ from the fixed base and $c>0$ can depend on the list growth constants. This is for (1) and (11) of AP106 with their exact signed sums. The full three-dimensional list is outside this range.

## Conditional moments

Write $r_*=\lambda^{1/3}=\beta^{1/6}$ and $\eta(d)=(1+d)^{-2}+r_*^{-2}$. For each of at most two squares use one of the tests $H$ in AP106 (2). Take a cube of radius $d\le s/4$ about the first base, with $d$ and $r_*$ large. Suppose the second base, if present, is at distance at most $\min(d,r_*)/500$ in cyclic sup norm. For the tensor product $J$ of the one or two tests, with $\mathcal O$ the same exterior as there,
$$
                   \|E[J\mid\mathcal O]-EJ\|_3\le C\eta(d).         \tag{2}
$$

Here are the changes to AP106 §2. Use $r=\lfloor\min(d,r_*)/32\rfloor$ and a **common** ordered coordinate tree of side $16r$. Both marks have their own Green potentials and cutoff radius $r$. Index the components by square and color, and use the $3$- or $6$-dimensional positive semidefinite covariance
$$
             V_{ia,jb}=\delta_{ab}\langle u_i,d_0d_0^*G u_j\rangle
$$
of infinite-volume additive curls. For $X_{ia},Y_{ia},A_{ia},D_{ia}$ in AP106 notation,
$$
 \|A_{ia}\|_6\le C(r^{-1}+r^2/\lambda),\quad
 \|D_{jb}X_{ia}-V_{ia,jb}\|_6+\|D_{jb}A_{ia}\|_3
                         \le C(r^{-3}+r/\lambda).                   \tag{3}
$$
The first bound uses exactly the sixth norm angular estimate already proved for the annulus in AP106 and the elementary chord moments at fixed higher orders for the other terms. For the second, the oriented derivative at the other square is uncut there, hence gives $V_{ia,jb}$ with the raw chord and path errors of AP106 (3). The flat score Hessian has entry $\delta_{ab}\langle d_0h_i,d_0h_j\rangle$. Its error from $V_{ia,jb}$ is $O(r^{-3})$ since the uncut curl is projected, both centers are within $r/4$, and where a cutoff changes either derivative both derivatives have square sums $O(r^{-3})$ by the inverse-cube bound. In the nonlinear errors use the incident weight $w_i$ from AP106 for the differentiated score and the $j$ path sum bounded by $C$. The two-generator error costs $C(r/\lambda)\sum w_i w_j$ and the remaining terms $C\sum w_i/\lambda$. This proves (3) by the same Hölder estimates, allowing shared or identical labels.

Replace each angle by its sine as in AP106, now at third norm using the ninth angle moment. The resulting product test is even under simultaneous negation and has bounded derivatives through order three. Use the two successive Stein equations of AP106 with $L=V:\nabla^2-x\cdot\nabla$. Their displayed integral formulas apply unchanged even to singular $V$ by writing the Gaussian as a linear image of a standard normal and integrating by parts before applying that image. No inverse covariance occurs. On taking third norms the terms are bounded by a constant times
$$
       (r^{-3}+r/\lambda)(1+r^{-1}+r^2/\lambda)
                   +(r^{-1}+r^2/\lambda)^2+\lambda^{-2}
                  \le Cr^{-2}.
$$
The Gaussian reference value subtracts out by averaging. This proves (2) without any estimate uniform over pins.

## Summing separated triples

For three centered tests $A,F_{q_i},F_{q_j}$ of AP106 §3 write $l$ for the smallest and $h$ for the largest pairwise distance of their bases. In particular $h\ge R_0$. Put $H=\min(h,r_*)$ and fix $a=10^{-5}$. The norm of the expectation of their tensor product satisfies both applicable bounds
$$
               C\eta(l)^2\eta(h),\qquad
               C\eta(h)^2\quad(l\le aH).                            \tag{4}
$$
For the first, take disjoint cubes of radii one fifth of the nearest-neighbor distances rounded down. Those three distances are $l,l,\ge h/2$. Condition on the common exterior, use the plaquette separation in AP106 and (2) on the individual centered tests, then Hölder with three third norms. For bounded $l$ use the far singleton estimate and boundedness. For the second take cubes of radius $\lfloor h/8\rfloor$ at one endpoint of the closest pair and at the remaining base. The near pair satisfies (2) in its common cube. Subtract its actual tensor mean, which costs nothing against the centered third test, and apply conditional independence and Cauchy. This also treats coincident companion positions.

For $h\ge r_*$, if $l\le a r_*$ use the second bound, otherwise the first, paying at most $C D^2 r_*^{-4}\le Cc^2$ in all. For $h<r_*$ sort $1+l$ and $h$ into dyadic scales $L$ and $R$. At most $C\Lambda^2 R^\alpha L^\alpha$ ordered pairs occur for each choice of scales, by fixing which pair is closest and counting first from the base then from the chosen endpoint when needed. For $L\le\sqrt R$ the second estimate in (4) applies once $R_0$ is sufficiently large. Otherwise use the first. The cost per $R$ is at most
$$
 C\Lambda^2 R^\alpha\left(R^{-4}\sum_{L\le\sqrt R}L^\alpha+
       R^{-2}\sum_{L>\sqrt R} L^{\alpha-4}\right)
 \le C_\alpha\Lambda^2 (1+\log R)R^{3\alpha/2-4}.
$$
The dyadic tail tends to zero under (1). The mixed terms using only one companion and the two extra pair products in AP106 (5) use just sums of $\eta(d)^2$ at distance at least $R_0$, bounded by $C_\alpha\Lambda R_0^{\alpha-4}+CD r_*^{-4}$. Thus all mixed margins follow by choosing $R_0$ large, $c$ small, then $\beta$ large. The pure pair argument and the rooted logarithm are unchanged.

This takes up the pair-conditioning question in AP106 §5, using its sources and searches. The Gaussian equation is used only for an error comparison in the true isolated row. At $\alpha=8/3$ the displayed dyadic power stops decaying. No obstruction to a better estimate, complete pressure bound, matching or physical gap follows.

The default-branch search for “joint Stein sparse Wilson pair” and open PR search for “Stein sparse Wilson” returned no results. Robert Gaunt, [Lemma 3.2, proof, and (3.4)](https://arxiv.org/pdf/1507.08688#page=16), uses symmetry with a nonnegative covariance and then a second equation. The independent summands of his Lemma 3.3 are unavailable here. The joint conditional score estimates above serve that role. [Finite diagnostics](sparse106.py) and [output](SPARSE106.txt) exercise torus coincidences and the loss at the endpoint of (1).
