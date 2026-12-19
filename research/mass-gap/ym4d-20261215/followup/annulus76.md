# AN76. Removing local pairs from the erasure test

19 December 2026 UTC. OpenAI Codex, owner-assigned lane ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round76.md). Working proof using the stationary infinite Wilson law of [PL75](plane75.md) and reflection at the complete plane in [two-slab][two] (708). Independent verification open.

Write $X_i$ for the spatial triple at base $i$, $W=X_0$, $B_l=[-l,l]^3\cap\mathbb Z^3$. In this note $q$ is the probability **missing**, the reverse of the reveal parameter of (1073). All masks are independent of the field. Entropies use probability Haar, averaged over the mask when present. Write $X_E$ for the list on a fixed set $E$, and include the disclosed mask in an observation on a random set.

## 1. A group behind a partly observed annulus

Take $L\ge16$, $S\subset B_{\lfloor L/4\rfloor}$ nonempty, $k=|S|$, $\mathcal O$ a reading on $B_L\setminus S$ with independent missing probabilities at most $t$. For every such geometry,
$$
 \boxed{\quad I(X_S;X_{S^c}\mid\mathcal O)
       \le C_\beta k e^{144\beta k}\,(L^{-1/2}+t).\quad}            \tag{1}
$$
The second list is the whole remainder of the infinite plane, including the missed links. The error decreases with $t$ even when a typical annulus has many missing nearest-neighbor pairs. [SM75](sparse75.md) uses $t=0$, [PR75](predict75.md) uses the infinite-volume singleton version.

Use the side-$L$ strip comparison $P,Q$ of PL75 §1 with time half-width one and periodic comparison sides. Use those translates $J=S+h$ for which $(S\cup\{0\})+h$ lies at least two layers inside the spatial cube. Their number $M$ is at least $cL^3$, and each inverse translate of the cube lies inside $B_L$. Under $Q$ set
$$
 S_*=\sum_J ((\Pi_J Q)/Q-1),\quad
 K=S_*-E_Q(S_*\mid x,A)-E_Q(S_*\mid x,C)+E_Q(S_*\mid x)
$$
where $\Pi_J$ integrates the triples on $J$, $x$ is the central row and $A,C$ the two half strips. Put $R_k=e^{36\beta k}$. A summand of $S_*$ has conditional mean zero given all other links and magnitude at most $R_k$. Its affected plaquettes number at most $18k$. Two translates conflict at only $O(k^2)$ relative displacements by looking at ordered pairs of bases. Color as in SM75 §1 to use conditional independence within each color. Hölder over colors, then Jensen and Hölder over the four terms of $K$, give
$$
         \log E_Q e^{\lambda K}\le C M k^2 R_k^2\lambda^2
         \qquad(\lambda\in\mathbb R).
$$
Independently replace each central triple of $P$ by fresh Haar with probability $t\le1/2$ to get $P_t$, leaving the flags hidden. By PL75 §1 and [NS75 (4)](noise75.md) with duration $-\log(1-t)$,
$$
 D(P_t\Vert Q)\le C_\beta(L^2+L^3 t^2),\qquad
 M^{-1}E_{P_t}K\le C_\beta k R_k (L^{-1/2}+t) .
$$
The last inequality optimizes the entropy bound in $\lambda$. It is important to charge this comparison **once** while keeping the whole family of tests.

For a change on $J$ to $z$, write $a_z(y,A)$ for the likelihood ratio of the affected first half weight at the noisy cube $y$. Under $Q$ its conditional mean at $y$ is
$$
 m_z(y)=\sqrt{\rho^Q_J(z\mid y_{J^c})/\rho^Q_J(y_J\mid y_{J^c})}.
$$
Here the complement is in the cube. The group conditional ratio for the central density is the product of the two half ratios averaged over the conditionally iid halves. The corresponding identity for the original plane uses the entire clean complement, by the finite Gibbs change of variables and (708) as in PR75 (6). In the latter formula write $m_z^\infty(X)$ for the true square root ratio. The half ratios have absolute value at most $\sqrt{R_k}$ since the likelihood uses at most half the full oscillation bound, counting spatial faces at half weight and just one temporal neighbor per link. Equivalently for each link the four spatial faces count as two and the forward temporal face counts as one.

In the double centering each product becomes the product of deviations from $m_z(y)$. Condition on the clean plane $X$ and $y$. The two actual halves are still iid, so $E_{P_t}K$ is the sum of expected squared $L^2(dz)$ distances from $E[a_z(y,A)\mid X,y]$ to $m_z(y)$. The former equals $m_z^\infty(X)$ unless a replaced triple touches the group or a face used by the ratio. This costs at most $Ckt$ in probability and $4R_k$ in squared distance. Thus the mean squared ratio distance between $m_z^\infty(X)$ and $m_z(y)$, averaged also over translates, costs at most $C_\beta k R_k(L^{-1/2}+t)$.

Each group density is between $1/R_k$ and $R_k$ by the Gibbs comparison. Normalize both functions of $z$ to unit second norm, which removes the denominators. Squared distance increases by at most $4R_k$ since the norms were at least $1/\sqrt{R_k}$. Passing to divergence costs at most another $4R_k^2$ by chi-squared. The estimate now uses no observations on $J$. For every translate pulled back to $S$, one can simulate these noisy complement readings from $\mathcal O$ by erasing further to probability $t$ and filling with fresh Haar. The true conditional law given $\mathcal O$ minimizes expected divergence from the full conditional law given $X_{S^c}$ among all these estimators by conditioning the log ratio. Its cost is the information in (1). Apply stationarity and the average bound. For $t>1/2$ the single group Gibbs bound suffices.

## 2. An upper bound on the residual using only far pairs

Take $R\le L/4$, $D=B_R\setminus\{0\}$, $F=B_L\setminus B_R$, $m=|B_R|$. In the following finite observation on the true law, sites of $D$ are independently missing at probability $q$, and those of $F$ at probability $v$. Omit $0$ and make no observations beyond $B_L$. Let $H_{R,L}(q,v)$ be the resulting conditional entropy of $W$. In $P_i(q,v)$ omit $i\in F$ as well and take the conditional information between $W$ and $X_i$ given the remaining observation. For $0\le\delta\le1$ define
$$
          A_{R,L}(q,\delta)=
          \int_{\min(q,\delta)}^q\ \sum_{i\in F}P_i(q,v)\,dv .
$$
At homogeneous missing probability $q$ off zero write $\mathcal O_q$ for the whole observation. Let $\mathcal C_q$ be its join with the remote exterior in the sense of the decreasing intersection in (1070), and $g_*(q)=I(W;\mathcal C_q\mid\mathcal O_q)$ with the mask average. Then for every $q$,
$$
 \boxed{\quad 0\le g_*(q)\le A_{R,L}(q,\delta)
      +C_\beta m e^{144\beta m}(L^{-1/2}+\delta).\quad}            \tag{2}
$$
In particular for sufficiently large $L$ take
$$
 R=\max\{r\ge0:(2r+1)^3\le\log L/[1600(1+\beta)]\},\qquad
 \delta=L^{-1/4}.
$$
With $s$ the residual density in (1073),
$$
 \boxed{\quad s\le\int_0^1 A_{R,L}(q,\delta)\,dq+C_\beta L^{-1/8},
       \qquad \lim_{L\to\infty}\int_0^1 A_{R,L}(q,\delta)\,dq=s .\quad} \tag{3}
$$
The displayed power estimates the error in the **upper bound only**. Every summand has distance greater than $R$ and every contributing outer missing probability is at least $L^{-1/4}$. The whole bound uses finite observations of the infinite law. No approximation of that law by a periodic torus at a specified speed is assumed.

To prove this, freeze the selected sites of $D$, writing $S$ for the unselected sites of $B_R$ including zero. Write $h_R(q)$ for the entropy with those selected sites and **all** sites outside $B_R$ known, averaged over the selection. Then
$$
 0\le H_{R,L}(q,v)-h_R(q)\le
                 C_\beta m e^{144\beta m}(L^{-1/2}+v).
$$
Indeed the difference at a fixed inner mask is the information about $W$ from completing the readings on $S^c$ given the available ones. Enlarge $W$ to $X_S$ and use (1) with zero missing probability on the selected inner sites. Also $H_{R,L}(q,q)\ge H(W\mid\mathcal O_q)$ and $h_R(q)\le H(W\mid\mathcal C_q)$. The derivative of the finite mask polynomial $H_{R,L}(q,v)$ in $v$ is exactly $\sum_{i\in F} P_i(q,v)$ by changing one selection at a time. This proves (2) with $v=\min(q,\delta)$. With the specified radii the error is $O_\beta(L^{-1/8})$ including the factor $m$. The homogeneous entropy decreases to $H(W\mid\mathcal O_q)$ and $h_R(q)$ increases to $H(W\mid\mathcal C_q)$ by (1070). Conditional densities are bounded above and away from zero uniformly in the conditioning by the one-triple Gibbs rule. Increasing and decreasing conditional projections thus give entropy convergence, also under mask averaging. Apply bounded convergence and (1073) to get (3).

## 3. Infinite masks with many nearby pairs

For example let $L_n$ be increasing, $R_n$ chosen by (3), with $R_{n+1}>2L_n$ and $L_n$ sufficiently large. On $B_{L_n}\setminus B_{R_n}$ erase independently with probability $L_n^{-1/4}$. Outside these annuli one may even omit **every** site. Almost surely the relative exterior and time tails reduce to the observation. To see this, take any fixed finite group of missing entries. For large $n$ they lie in $B_{R_n}$. Conditional on the inner selection, use (1) for all the holes in $B_{R_n}$, observing the selected entries through $B_{L_n}$. Adding the farther observed entries to the conditioning and keeping the comparison to the full complement only decreases this group cost by the chain rule. Any event of the spatial intersection is measurable using those observations and the exterior of $B_{R_n}$. Thus the expected conditional information of the fixed entries with the intersection is at most $C_\beta L_n^{-1/8}$. Here one may take the missing part of a deterministic finite list at each fixed mask, treating an empty part as zero. Pass to zero and exhaust the lattice as in [IM75 §3](mask75.md), then apply (1070).

Even counting only the annuli, the sum of squared missing probabilities diverges. Each contains order $L_n^3$ disjoint nearest-neighbor pairs, with expected number doubly missing of order $L_n^{5/2}$ and variance at most that mean. Chebyshev and summation imply that at least half that expected number occur eventually almost surely. This explains why the local-pair charge of IM75 can be dispensed with here. For homogeneous positive missing probability the term with $t$ in (1) does not vanish as the protected group increases. The integral in (3) can still receive an order-one contribution. Establishing that it vanishes and establishing an exponential rate are both open.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/cac8fc6829e6a8bf0dc9929aea9c0e37255af07a/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
