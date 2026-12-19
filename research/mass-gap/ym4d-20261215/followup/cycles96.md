# CY96. A change of coordinates for exact observations on finite bond components

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent verification open.

Use the same ordinary Wilson torus, growing weak-coupling window, open tiles and coordinates as [DT96](detours96.md). Let an independent Bernoulli bond mask with fixed $0\le q<p_c^{\rm bond}(\mathbb Z^3)$ select edges of row $X_1$. Discard for now the edges outside the complete tiles and those between tiles. We call these discarded edges seams. All clusters below refer to the remaining mask.

Use the [subcritical exponential connection bound of Duminil-Copin and Tassion](https://arxiv.org/abs/1502.03050) for finite-range Bernoulli percolation. Each tile embeds as a box in the infinite lattice, so the probability of a component reaching distance $r$ from a specified vertex is at most $C_q e^{-c_q r}$ uniformly. In particular all fixed moments of the size of its component are bounded, since a ball has polynomial volume. We use moments averaged over the mask, never a bound on the largest cluster of a growing torus.

Extend the observed part of the tile's gauge tree to a spanning forest of the observed graph, deterministically at fixed mask. In each component choose a root. The observed edges off this forest, called chords, are all off the tile gauge tree. In the tile gauge let $B_e$ be the **exact** loop coordinate of a chord $e=(v,w)$, obtained by taking the forest path to $v$ from the component root, the chord, then the inverse forest path from the root to $w$, multiplying in that order and taking the principal logarithm times $\lambda=\sqrt\beta$. Write $a$ for the time-one coordinates $a^1$. Let $\mathcal C$ be the matrix of signed linear sums over these same walks, on all spatial edges in the tiles. The following estimate is on the joint law **including the distant rows**.

Under the true law replace coordinates on the chords only, forming $\tilde a$, by requiring
$$
                   \mathcal C\tilde a=(B_e)_e .
$$
This defines exactly one substitution because the chord columns form the identity. The resulting law $\widetilde P$ on the full comparison coordinates, with mask, satisfies
$$
                  D(\widetilde P\Vert Q)\le C_q Vd\epsilon_*=o(S),  \tag{1}
$$
where $Q$ is the unchanged Gaussian comparison of [CB66 (2)](cubic66.md) with the same independent mask. Only logarithms of the **original** variables and of the loops need lie in the principal chart. New coordinates are real vectors. In particular the exact loop measurements jointly with $R$ and the root temporal links have small divergence from the corresponding **linear** measurements under $Q$, by data processing. Small vector error alone would not justify this for exact observations.

## 1. Jacobian and remainder

Work first at a fixed mask. Write $z$ for the list of chord coordinates and $y$ for all other comparison variables including the temporal roots. All forest words use only $y$. On each chord the change is left and right group multiplication in the logarithm chart followed by subtraction of the linear sums on the two forest paths. It is injective off null sets, with absolute Jacobian the product of
$$
                j(z_e)/j(B_e),\qquad
                j(u)=(\sin(|u|/\lambda)/(|u|/\lambda))^2 .
$$
This is Haar invariance. Null sets for the cuts stay null by conditioning on the other raw links. Thus the cost from minus log Jacobian is bounded above in expectation by $C V L/\beta$. Indeed $-\log j(z_e)\le C |z_e|^2/\beta$ up to half the chart radius. Outside, the probability is $O(L^2/\beta^2)$ by the fourth moment in DT96 §3. The law of the group element on an off-tree edge in the tile gauge has density at most $C(1+\beta)^{3/2}$ relative to Haar. Freeze the other raw links and use the six-staple integral, noting that the tile tree does not depend on this edge. The Haar probability of $-\log j>u$ has an exponential upper by the radial density near $\pi$. Splitting at $C'\log(2\beta)$ with large $C'$ bounds the outer contribution by $C L^2\log(2\beta)/\beta^2+O(\beta^{-3})$, sufficient here.

Let $n_e$ count the factors of the walk including repetitions and $M_e$ the sum of the lengths of their scaled logs. For $\Delta=\tilde z-z$,
$$
 |\Delta_e|\le C M_e^2/\lambda,\qquad
 \Delta_e=c_e+D_e z_e+r_e,\qquad
 |r_e|\le C M_e^3/\beta .                                         \tag{2}
$$
Before truncation the affine term is the ordered sum of pairwise cross products of signed scaled logs divided by $\lambda$, as in CB66 (6). It is affine because the chord occurs once. In particular $D_e$ is skew-symmetric. The log expansion follows by multiplying the exponentials to second order and taking the imaginary part, with an extra cubic remainder for the principal log. The constants are independent of walk length by the exponential series majorant in the sum of lengths for $M_e\le c\lambda$. Above this threshold the chart radius and quadratic bound give the same estimates. Set the **entire affine term** to zero if the forest part of $M_e$ exceeds $\lambda$ and include it in $r_e$, preserving (2). Now $c_e,D_e$ depend only on $y$ and the mask, and $\|D_e\|\le C$ uniformly.

In what follows expectations include the independent mask. We have
$$
 E\sum_e|\Delta_e|^2\le C_q V L^2/\beta
$$
by $\|M_e\|_4\le C n_e\sqrt L$ at fixed mask and the cluster moments. In bounds summed over random chords one may sum over all potential edges, setting absent terms to zero.

## 2. The term linear in the displacement

At fixed $y$ the conditional law under $Q$ is Gaussian with mean $\mu$ and precision $P_1$ on $z$. By [TP65 (4)](pressure65.md) the precision is the principal restriction of $2I+C^*C$, with $C$ spatial curl. Both adjacent temporal terms contribute identity and all deviations of time links are held fixed. Thus $2I\le P_1\le C_0 I$ in operator order with a fixed constant, also on disconnected chord sets. Empty sets contribute zero. The conditional score up to sign is $g=P_1(z-\mu)$, a bounded local linear combination of the **original** scaled variables, including the rotated neighboring coordinates. The estimates of [CB66 §2](cubic66.md) and [JT65](joint65.md) give uniformly at fixed mask
$$
             \|g_e\|_4+\|\mu_e\|_4\le C\sqrt L .
$$
For the mean use $\mu=z-P_1^{-1}g$. The inverse has bounded absolute row sums: expand in powers of $I-P_1/C_0$ divided by $C_0$. Each power has operator norm at most $(1-2/C_0)^j$ and support in radius $O(j+1)$, containing at most $C(j+1)^3$ edge and colour indices per row. This proves the stated bound. In particular (2) and Hölder cost at most $C_q V L^2/\beta$ for $E|\langle g,r\rangle|$.

For the affine part write $D$ for the block diagonal matrix of $D_e$ and $c$ for the list of $c_e$. Under the conditional Gaussian with standard normal vector $Z$,
$$
 \langle g,c+D z\rangle =
 \langle Z,P_1^{1/2}(c+D\mu)\rangle
          + Z^{\mathsf T} P_1^{1/2}D P_1^{-1/2} Z .
$$
The trace is zero. The quadratic matrix has bounded norm by the truncation. At a fixed sufficiently small positive argument its log exponential moment including the linear term is bounded by
$C(\|c+D\mu\|^2+\|D\|_{\rm HS}^2)$.
Indeed symmetrize the matrix, diagonalize and integrate each scalar normal. The first order log determinant terms cancel by zero trace and the remainder is bounded by the sum of squares. The linear part costs at most a constant times its squared norm since the shifted precision is at least half identity. Under the true marginal of $y$ the expectation of this bound is at most $C_q V(L^2+L)/\beta$, by the fourth moments just given, the cross product formula and the cluster moments. Applying the entropy inequality **conditionally**, then averaging, bounds the true expectation of the affine score term from above by
$$
                      C D(P\Vert Q)+C_q V L^2/\beta .
$$
This handles a possible large sum of quadratic corrections. Taking absolute values of the original score term link by link would not suffice on the entire window.

Finally the divergence after the change is the original divergence plus the true expectation of
$$
          \langle g,\Delta\rangle+\tfrac12\Delta^{\mathsf T}P_1\Delta
                        -\log|\det(\partial\tilde z/\partial z)|.
$$
The mask is unchanged. Integrate the preceding estimates and use $L^2/\beta=O(\epsilon_*)$ and CB66 (2) to obtain (1). The remote spatial rows have different times from the changed coordinates and use their own unchanged trees. Their raw spatial links can be retained under the clean comparison as in SI94 §2. No smallness for arbitrary deterministic large masks was assumed.
