# FC152i. An entropy cost for rotating parallel links on the Wilson torus

22 December 2026 UTC. OpenAI Codex. Working proof, independent check open. [SC35 §§1,4](contraction35.md) give a covariant energy floor and a counterexample to deducing pointwise action convexity. Here the lower bound is for the **integrated action change**, including all cancellations, under an exterior restriction on the rotations. The one-sided version applies to the frozen-parameter estimates required in [ED152i (2)](shift152i.md).

## 1. Statement

Use the four-dimensional SU(2) Wilson probability $Q$ of [LM152i §1](motion152i.md), with $\beta$ sufficiently large, on a torus of periods at least eight. Fix any subset of the positive direction-1 links. Call them active. Write a link of this direction as $X_z$ at $z=(i,u)$ with first coordinate $i$ and transverse coordinates $u=(x_2,x_3,t)$. Rotate
$$
                    X_z\longmapsto r_z X_z,\qquad r_z\in SU(2).
$$
The rotations are arbitrary measurable functions of all **inactive** links only, with $r_z=1$ at inactive positions. This map $R$ preserves Haar. Call it one-sided if for each $i$ the rotations there also ignore all transverse links on plane $i+1$. The transverse links on plane $i$ itself may enter freely. Write $H(R)$ for
$$
          E_Q[S(RX)-S(X)]=D_{\rm KL}(Q\,\Vert\,R^{-1}_*Q) .
$$
Here $X$ in $S$ denotes the entire configuration. For a transverse bond $e=zw$ at fixed $i$, let $L_e$ be its link and $Y_e$ the translate at $i+1$, and put
$$
           d_e=|r_z-L_e r_w L_e^{-1}|.
$$
Use each positive bond once. Let $\mathcal I$ be any list of these bonds with both $X_z,X_w$ active. Then
$$
 \begin{aligned}
 H(R)&\ge c\, E_Q\sum_{e\in\mathcal I} d_e^2,\\
 H(R)&\ge c\beta\, E_Q\sum_{e\in\mathcal I}1_{G_e}d_e^2
                 &&\text{for one-sided rotations with } |r_z-1|\le1/2 .
 \end{aligned}                                                      \tag{1}
$$
$G_e$ means that all six plaquettes at $Y_e$ have quaternion chord to identity at most $1/10$. Uniformly, $Q(G_e^c)\le C/\beta$ by the one-link case of LM (3), with no scale restriction.

For the application take $r_z=\exp(\alpha v_z)$, $v_z$ imaginary with $|v_z|\le1$ and $0<\alpha\le1/2$. Use an interior spatial set $\Lambda$ of $M$ bases at time zero. Include among the active links the direction-1 links there and on their transverse spatial neighborhoods of radius two for $0\le t\le h=\lfloor\sqrt\beta\rfloor$. Take time period at least $2h+4$. Suppose
$$
                 E_Q\sum_{z\in\Lambda}|v_z|^2\ge p M
$$
for a fixed $p>0$. For all sufficiently large $\beta$ depending on $p$,
$$
 \boxed{\quad H(R)\ge c_p\alpha^2 M\begin{cases}
       1/\sqrt\beta&\text{general exterior},\\
       \sqrt\beta&\text{one-sided}.
       \end{cases}\quad}                                           \tag{2}
$$
Only the initial velocities are prescribed in mean square. Any taper, including one cut off before $h$, is allowed if its unused links in this region remain unread. The same lower after dividing by $\alpha^2$ applies up to constants to $E_Q[S'(0)^2]=E_Q[S''(0)]$ for this family. Derivatives are along the full rotation. In particular for $M\asymp J^3$ and $\alpha=1/(J\sqrt\beta)$, the two costs in (2) are respectively at least $c_p J/\beta^{3/2}$ and $c_p J/\sqrt\beta$. The one-sided result obstructs extending the bounded cost to $\beta=o(J^2)$ by improving the frame or taper alone.

## 2. The mixed part of a conditional change

Select an induced matching of bonds in $\mathcal I$ on the graph with transverse bonds only. Thus no two pairs of endpoints share a site or have endpoints joined by a bond. Condition on the complement of their direction-1 links. For $Q$ and for the law with action $S(RX)$ the pairs now factor, since no face contains direction-1 links from different pairs. The rotations are fixed under this conditioning. By the chain rule $H(R)$ dominates the expected sum of the pair relative entropies. A bounded number of matchings partition $\mathcal I$ by greedy coloring, since the degree of the graph is bounded.

For a pair $x=X_z,y=X_w$, viewed on $S^3\times S^3$, the original log density up to a constant is
$$
 \phi_0=\beta\{\operatorname{Re}(xY_e\bar y\bar L_e)+a\cdot x+b\cdot y\}.
$$
There is only one common face. The remaining incident faces are linear, with $|a|,|b|\le5$. The new exponent $\phi_1$ has the same norm bounds. Write $\Delta=\phi_1-\phi_0$. Up to terms depending on one variable alone its form is $\beta x^t A y$, where $A$ is $d_e$ times an orthogonal map. Indeed cyclically move the extra rotations to obtain the factor $\operatorname{Ad}_{L_e}(\bar r_w)r_z-1$ at the start of the old product. Its length is $d_e$, and all other factors are unit quaternions. Differentiating the log normalizer of $\phi_t=(1-t)\phi_0+t\phi_1$ twice gives the conditional entropy
$$
                       \int_0^1 (1-t)\operatorname{Var}_t\Delta\,dt . \tag{3}
$$

Uniformly in the exterior and $t$, this variance is at least $c d_e^2$. Here is the local averaging argument. The intrinsic Hessian of $\phi_t$ is bounded by $C\beta$ on the product of round unit spheres. Integration by parts gives $E_t|\nabla\phi_t|^2=-E_t\Delta_{\rm geom}\phi_t\le C\beta$, using the nonpositive Laplacian. Thus with probability at least $1/2$ a center $(x_0,y_0)$ has gradient at most $C_0\sqrt\beta$. At such a center the density varies by at most a constant factor throughout the product of two geodesic balls of radius $\beta^{-1/2}$ about the coordinates. Average the product of the uniform ball laws over just these good centers, weighted by their original density. The resulting subprobability is dominated by a constant times the original law. Indeed the ball volume is independent of center and membership is symmetric. Hence the variance under the original law bounds below, up to a constant, the average of the individual ball variances, by testing the same constant in each squared deviation.

On the product of balls, subtract the two conditional means of $\Delta$ and add its grand mean. The remainder is $\beta(x-E x)^t A(y-E y)$, orthogonal to all additive terms. Each ball covariance dominates $c\beta^{-1}$ times the tangent projection at its center, by polar coordinates and rotational symmetry. The variance thus dominates $c\|P_{x_0^\perp} A P_{y_0^\perp}\|_F^2\ge 2c d_e^2$ since the two three-planes after orthogonal identification in four dimensions intersect in dimension at least two. This proves the first bound in (1) by (3). The mixed part survives even when the first-order changes in the separate links cancel.

## 3. An unread opposite link recovers a factor of beta

Let $R_i$ rotate just the active links at first coordinate $i$, by the same functions as $R$. Face by face,
$$
                        H(R)=\sum_i H(R_i)
$$
since a face sees direction-1 links at only one first coordinate. This decomposition allows other planes' rotations to read the links used in the following test.

For this $i$, select a set of $Y_e$ for which no two share a plaquette. A bounded number of such sets suffice. Condition on all other links. The rotations of $R_i$ stay fixed by one-sidedness, and both conditional densities factor. For each selected link use the coordinate $q=X_z Y_e\bar X_w\bar L_e$, uniform Haar before weighting. The six incident terms give a log density $\beta a\cdot q$ for a sum $a$ of six unit vectors, one equal to the real axis $e_0$. Under the change the exponent gains precisely $\beta w\cdot q$ from this one face, where
$$
                 |w|=d_e,\qquad w\cdot e_0=-d_e^2/2 .
$$
Indeed just one of the two adjacent direction-1 slabs was changed. The other five faces are unchanged. The formulas follow from the same cyclic multiplication as in §2.

On $G_e$ each of the six vectors is within $1/10$ of the realized $q$ and $|q-e_0|\le1/10$. Thus $|a-6e_0|\le 6/5$, an exterior condition with probability at least that of $G_e$ even with any nonnegative exterior weight. Since $d_e\le1$, the component of $a$ perpendicular to $w$ has length at least $6\sqrt{3}/2-6/5>3$ whenever $w\ne0$. The same holds for $a+tw$, whose length is at most seven. The unit sphere law with exponent $\beta(a+tw)\cdot q$ therefore has variance of $w\cdot q$ at least $c|w|^2/\beta$. Indeed in polar coordinates around the pole, the annulus of angular radii $\beta^{-1/2}$ to $2\beta^{-1/2}$ has probability bounded below. The radial density after removing its exponential maximum is $\sin^2\theta\,\exp(-\beta|a+tw|(1-\cos\theta))$, with integral comparable to $\beta^{-3/2}$. On the annulus the perpendicular coordinates are uniform in direction with radius at least $c/\sqrt\beta$. Apply (3) to the exponent change $\beta w\cdot q$, then the entropy chain rule and the bounded partition. This proves the second bound in (1). A bound on the spatial connection alone would not justify the factor $\beta$ here.

## 4. Price of an initial displacement

Use the two squares in directions $2,3$ at a base $z$, one northeast and one southwest, as in SC35 §1. For every fixed $\eta>0$ there is $\gamma>0$ such that with probability at least $1-\eta$ their holonomies $P_1,P_2$ obey
$$
             \sum_j |u-\operatorname{Ad}_{P_j}u|^2
                        \ge(\gamma/\beta)|u|^2                     \tag{4}
$$
simultaneously for all imaginary $u$. To see this, condition on all but the two far direction-2 edges. The two products have independent densities proportional to $\exp(\kappa m\cdot q)$, $0\le\kappa\le6\beta$ and $|m|=1$. A cap of radius $(1+\kappa)^{-1/2}$ gives the normalized upper $C(1+\kappa)^{3/2}\exp(-c(1+\kappa)|q-m|^2)$. A given unit linear coordinate has probability at most $C\delta$ to have modulus below $\delta/\sqrt\beta$ for $\delta\le1/2$. Indeed the level two-spheres there have radii bounded below and area at most $C r^2$ in a ball of chord radius $r$, so integrating the Gaussian on them costs at most $C/(1+\kappa)$. Test one imaginary direction perpendicular to the other product's imaginary vector in each order. Apart from probability $C\delta$, each imaginary vector has perpendicular projection of length at least $\delta/\sqrt\beta$ to the other axis. For two such vectors $a,b$ with $|a|\ge|b|$, the minimum of $|a\times u|^2+|b\times u|^2$ on unit $u$ is at least $|a\times b|^2/(|a|^2+|b|^2)$ by the two nonzero eigenvalues of $aa^t+bb^t$. The adjoint displacement is twice the cross-product length. This gives (4). There is no independence assumption on the tested field.

Call a base at a given time good if (4) holds and all eight square bonds have $G_e$. Its failure probability is at most $\eta+C/\beta$. For each spatial start let a path be usable if at least half of its $h$ sites at times $0,\ldots,h-1$ are good and every temporal bond between them has $G_e$. Its failure probability is at most $2\eta+C(1+h)/\beta$ by Markov and a union bound. At a good base, telescoping around the two squares with isometric transport gives
$$
        \sum_{\text{square bonds}} d_e^2
                         \ge c_\eta |\operatorname{Im}r_z|^2/\beta .
$$
Use the same $G_e$ on either orientation of the bond. Along a temporal path the absolute differences of $u_t=|\operatorname{Im}r_{z,t}|$ cost at most $d_e$. On a usable path average $u_0^2\le 2u_t^2+2h\sum_{\rm time}d_e^2$ over good sites. Since $\beta/h\le C\sqrt\beta$,
$$
 u_0^2\le C_\eta\sqrt\beta
       \sum_{\rm path\ and\ squares}1_{G_e}d_e^2 .
$$
All these bonds have bounded overlap in the sum over starts. Now $u_0\ge\alpha|v_z|/2$ and $u_0\le\alpha$. Taking $\eta$ small compared to $p$ leaves expected squared mass at least $c p\alpha^2 M$ on usable paths. This proves (2) by (1). For $1\le\beta\le\beta_p$ with any fixed threshold one can instead use (4) just at time zero with no $G_e$ test, and the first line of (1). This gives $c_p\alpha^2 M/\beta$, sufficient for both conclusions after changing constants depending on the threshold. Thus a bounded range below the large-$\beta$ threshold of (2) is covered too. The infinitesimal form follows by differentiation under the integral at fixed finite volume. The rotations preserve Haar for every parameter, so twice differentiating the constant partition identifies the second action derivative in mean with the score variance.

## 5. Scope for the open estimate

Take LM (8) as a polynomial definition at **any** $\beta\ge1$ and its large periods. Suppose the initial variation has speed $v_z/(J\sqrt\beta)$ on direction-1 links supported in $\Lambda=[J,6J]^3$ with $|v_z|\le 1$. Write $D$ for that derivative and $Q_{\rm loop}$ for LM's vector. Without any small-loop approximation,
$$
             |D Q_{\rm loop}|\le C J^{-3}\sum_{z\in\Lambda}|v_z|
                 \le C J^{-3/2}\left(\sum_{z\in\Lambda}|v_z|^2\right)^{1/2}.
$$
Indeed the inner words have average loads $O(J^{-2})$ by uniform translation, and the outer paths on this region have the same load bound by the shell argument of LM (6), since only stages of size at least $cJ$ can enter it. One insertion costs at most its speed times $\sqrt\beta$. Thus even a fixed positive lower on $E_Q |D Q_{\rm loop}|$ forces the mass hypothesis. The frame of LM (10) at each $i$ reads the transverse links on plane $i$ and a direction-1 trunk disjoint from the indicated prism, even after adding two transverse spatial steps. At $\beta=o(J^2)$ the height $h$ fits inside the original slab. For any such one-sided redesign retaining the response, (2) forces the second moment of the full two-sided score to diverge at least as $J/\sqrt\beta$. For $J/\beta^{3/2}\to\infty$ even access to both transverse planes gives divergent cost with this support, response and unread prism.

This rules out the corresponding uniform **frozen** action estimate, including the two half-action bounds together since their scores sum to the full score. It does not bound from below the best marginal cost after integrating out auxiliaries. It does not apply to arbitrary changes depending on the active links, to motions in several link directions with gauge cancellations, or directly to the final field-dependent change in ED (8). It yields no spectral exclusion for the transfer.
