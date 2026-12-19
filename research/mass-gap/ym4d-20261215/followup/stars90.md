# SC90. A fixed-density obstruction on the Wilson law itself

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [PT90](pairs90.md) 7d8d25296. The estimate is for actual plaquettes at fixed coupling. Independent check open.

Take one spatial plane of the ordinary tori of [EH90](erase90.md) or a local limit as in [LP90](limit90.md), $0<\beta<\infty$. Use one site for the three outgoing spatial links $X_i$. For a fixed set $D$ of missing sites condition on the entire remaining plane $\mathcal O_D$. On a torus one may include the opposite row as well. The following costs have a positive lower bound **uniform in the sizes**. They explain a failure of extending PT90 to a fixed positive density, without deciding whether the remote information vanishes.

## 1. Gauge rotations on a split star

For each vertex $v$ put
$$
              S_v=\{v,v-e_1,v-e_2,v-e_3\}.
$$
These are the four sites storing the six links touching $v$ on this plane. Split $D$ into two sets $K,D\setminus K$. Let $b(K,D)$ count vertices with $S_v\subset D$ and $S_v$ meeting both sets. Then
$$
              \boxed{I(X_K;X_{D\setminus K}\mid\mathcal O_D)
                         \ge c_\beta b(K,D),\qquad c_\beta>0.}     \tag{1}
$$
An infinite count forces infinite information. In particular a square-summability bound cannot be rescued at homogeneous positive density by an arbitrary choice of groups of uniformly bounded size.

We include the positivity input from [WP88 §3](pilot88.md). Every spatial plaquette half trace has mean at least $m_\beta>0$. Keep the temporal weight fixed and vary the spatial coefficient from zero to $\beta$ on the torus. With $V$ the sum of all spatial half traces, its mean starts at zero by flipping a single spatial link throughout its time column, which preserves every temporal plaquette. The derivative is $\operatorname{Var} V$. Choose a fixed positive fraction of the spatial links sharing no plaquette with one another, by the bounded degree of the conflict graph. Given all other links, the chosen links are independent, and the varying part of $V$ is the sum of their quaternion dot products with the four-staple sums. The conditional density of each is at least $e^{-12\beta}$ relative to Haar. Its dot product variance is at least this factor times the square of the staple sum length divided by four by minimizing deviation from a constant. The probability that the bounded list of links in these staples all lie in a fixed small neighborhood of identity is bounded below uniformly by successive use of the same Gibbs lower bound. On this event the sum length is at least two. Thus $\operatorname{Var} V$ is at least a positive constant times the number of spatial plaquettes throughout the interpolation. Integrate and use symmetry. This bound passes to the local limits by continuity.

At each counted vertex choose an incoming link from a base on the opposite side of the partition to $v$, and an outgoing link in a distinct direction. There is a spatial plaquette having both as edges. Denote its half trace by $P_v$. It is bounded by one in absolute value. From any finite list of counted vertices choose a fraction at least $1/125$ pairwise at maximum distance **greater than two**, using the periodic distance when appropriate. Take a greedy packing, deleting at most $5^3$ vertices at a step. Let $A$ be the chosen sublist. None of these plaquettes touches another chosen vertex.

Compare the actual law to the law $Q$ with the same observations but the two missing lists drawn independently given those observations. The divergence is exactly the left side of (1). Under $Q$ rotate **only the links of the first list** at any chosen vertex by a gauge transformation. This leaves $Q$ invariant. Indeed the conditional marginal of that list is invariant, by full gauge invariance at the vertex and the absence of any observed incident spatial link. Unobserved normal links were integrated out. Rotations at the selected vertices may be applied independently. Exactly one of the two edges of the chosen plaquette at that vertex is rotated. Averaging the rotation makes the corresponding half trace centered by Haar symmetry and does not affect the other tests. For real $\lambda$,
$$
           E_Q\exp\{\lambda\sum_{v\in A}P_v\}
                           \le \exp(|A|\lambda^2/2).
$$
Indeed at fixed links integrate the independent rotations. Each factor is at most $\cosh\lambda$ by the chord bound for a centered variable in $[-1,1]$. Apply entropy duality at $\lambda=m_\beta$, using the actual unconditional means. This gives $|A|m_\beta^2/2$. Exhaust finite lists to obtain (1) with $c_\beta=m_\beta^2/250$. For one vertex alone one may omit the packing loss.

## 2. A positive first-order price next to the origin

Use either the single plane or both clean pins $J$ of EH90 and the conditional pair informations $c_{ij}$ there. Fix $i$, take $v=i+e_1$ and $S=S_v\setminus\{i\}$. Then
$$
 \boxed{\quad \sum_{j\in S}c_{ij}\ge c'_\beta>0,\qquad
        h_i(q)-h_i(0)\ge c'_\beta q/3\quad(0\le q\le1).\quad}      \tag{2}
$$
Thus the leading linear term subtracted in EH90 is present on the supplied law, including on sequences with arbitrarily long periods. The second inequality counts **all** lost information. It gives no lower bound of that order for the gain from a distant label.

To prove the first inequality write $R$ for all sites except $i,S$. By (1) at this star $I(J_i;J_S\mid J_R)\ge m_\beta^2/2$. For the opposite bound, at fixed remainder write $p_u(x)$ for the density of $J_i$ given $J_S=u$ and the remainder. Both these densities and the law $\nu$ of $u$ relative to product Haar have uniform positive lower and finite upper bounds depending only on $\beta$, by finite Gibbs comparison. For any subconditioning on $u$ the mean divergence of $p_u$ to its conditional mixture is comparable to the corresponding mean squared $L^2(dx)$ distance. Indeed the second derivative of $r\log r$ is bounded above and below on the common density range. Finally
$$
    \operatorname{Var}_\nu(p_u)
       \le C_\beta\sum_{j\in S} E_\nu
                 \operatorname{Var}_\nu(p_u\mid u_{S\setminus\{j\}}).
$$
The variances are in $L^2(dx)$. Transfer to product Haar by minimizing distance to a constant, apply the product variance inequality by martingale differences, then transfer each term back by minimizing over functions of the other entries. Integrating over the remainder proves $I(J_i;J_S\mid J_R)\le C_\beta\sum_{j\in S}c_{ij}$. For the second part of (2) take a maximizing $j$ in this list. When $j$ is missing, returning all other holes except $i,j$ can only decrease the entropy of $J_i$. Average over the independent mask.

## 3. No bounded grouping can make the final charge finite

On the infinite plane take homogeneous independent missing probability $p>0$ and any partition $\mathcal K$ of the missing sites chosen using the mask and independent randomness. Write $L_K=I(X_K;X_{D\setminus K}\mid\mathcal O_D)$ as in the **final** summation of PT90 §2. A vertex whose missing star meets more than one group contributes to $b(K,D)$ for at least two groups. Thus
$$
                 \sum_{K\in\mathcal K} L_K
             \ge 2c_\beta\,\#\{v:S_v\subset D
                             \text{ meets more than one group}\}. \tag{3}
$$
Suppose each group has size at most $M<\infty$. In any fully missing cube of side $M+2$ there is a row of $M+1$ consecutive sites parallel to $e_1$ whose $e_2,e_3$ predecessors all lie in the cube. Some successive pair must be in different groups. The star at the second site of that pair lies inside the cube and is split. In a disjoint grid of these cubes the events have common probability $p^{(M+2)^3}$ independently. They occur infinitely often almost surely, simultaneously for all integer bounds $M$. This proves divergence in (3) for every such grouping. On a box containing $N$ complete grid cubes the expected charge from counting only their stars in (1) is at least $2c_\beta N p^{(M+2)^3}$.

This is an obstruction to paying the absolute sum in PT90 even with groups adapted to the pattern of missing sites. It does not imply positive residual. A grouping including entire connected components of all fully missing stars may avoid every split in (3). It would still have to control the conditional dependence between components, including transmission through unobserved time layers. The homogeneous relative tail, the exponential physical rate and the continuum problem remain open.
