# SG273. Removing the interiors of growing Wilson cells at the first crossing

29 December 2026 UTC. Same-family working proof. [Finite controls](grid273.py). Continue [RA273](radial273.md) on the ordinary [DC271](critic271.md) four-dimensional isotropic SU(2) Wilson circle, probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, integrated temporal links, spatial halves and actual Perron division. Take $8\mid M$, $s=2M$, $V=s^3$, $d=M/2$, $M/m\to A_0>0$, $\beta\asymp\log m$, in particular the [UV235](outside235.md) sequence. Set
$$
 q_*=(2\beta^{35/36}\sqrt V)^{-1},\quad t_*=\beta^{37/72}V^{-1/4},
 \qquad 0\le q\le D q_*
$$
for any fixed finite $D$. Use the centered temporal face actions $U^0_e,U^d_e$ of RA273, $B_e=U^0_e U^d_e$, $S=\sum B_e$, $K(q)=\log E e^{q S}$ and $P(q)=E\prod(1+qB_e)$. These crossing superscripts are times. Write $W=E_\beta$ for the full opposite display. The auxiliary quarter cuts in RA273 §2 use temporal gauge at each cut, carrying the second row into the first frame before the likelihood split. Equivalently use the neighboring projections on both sides. The conditional-copy assertion concerns gauge-invariant costs, without asserting that two arbitrary choices of untransported link coordinates agree.

## 1. No amplitude loss in the overlap bound

The amplitude slack in RA273 (7) can be removed. More generally let $P_\ell(q)$ restrict the distinct subsets in $P$ to those whose different edges have basepoints at periodic maximum distance **greater than** $\ell$. Include the empty set. Let $1\le\ell=o(\beta^{35/54})$ be integral. Then
$$
 0\le K(q)-\log P(q)\le C V q^2,\qquad
 0\le K(q)-\log P_\ell(q)\le C \ell^3 V q^2=o(1).                    \tag{1}
$$
In particular one may remove every subset with nearby contacts, including terms where their total degree tends to infinity.

First put $X=\sum B_e^2$, $L=16\beta^4$. Each term is at most $L$. By RA273 §4 and the chord upper on the exponential over $[0,1]$,
$$
 E e^{X/L}\le E\prod_e(1+(e-1) B_e^2/L)\le e^{C V/L}.
$$
Here $e-1$ in the coefficient denotes Euler's number minus one. Thus $\Pr(X>A V)\le e^{-cV/L}$ for a large fixed $A$. This price survives multiplication by $e^{C V q\beta^2}$ since $q\beta^6=o(1)$.

Here are details for the signed polynomial. Join incompatible edges in a graph with closed degree at most $k\le C\ell^3$. Use $k=1$ for the distinct-only polynomial. For a vertex set $F$ let $Z(F)$ be the sum of products of $x_e=qB_e$ over independent subsets of $F$. For $k\max|x_e|\le1/16$, all $Z(F)>0$ and
$$
                \left|\log Z(F)-\sum_{e\in F} x_e\right|
                    \le C k\sum_{e\in F} x_e^2.                     \tag{2}
$$
Indeed the ratio upon adding $i$ equals one plus $x_i$ times the inverse product of the ratios adding its previous neighbors to the previous nonneighbors. Inductively each previous log ratio has absolute value $\le4|x_j|$. Thus the multiplier is between $e^{-1/4}$ and $e^{1/4}$ and differs from one by at most $C\sum_{j\sim i}|x_j|$. This proves the inductive bound, and the error from $x_i$ in the log ratio is at most $C(x_i^2+\sum_{j\sim i}|x_i x_j|)$. Sum to get (2).

Average (2) over the original circle. More explicitly on $X\le AV$ use $e^{q S}\le e^{C k Vq^2} Z(F)$ for the complete vertex set. On the complement use
$$
 |e^{q S}-Z(F)|\le C k q^2 V L\,e^{C V q\beta^2}
$$
by (2), $kq\beta^2=o(1)$ and the mean value bound. The expected latter cost is $o(kVq^2)$, uniformly for positive $q$ in range. Every surviving monomial expectation is nonnegative by the quarter-cut conditional squares. The expectation of $Z(F)$ is at least one and at most $P(q)\le e^{K(q)}$. This proves (1), including $q=0$ directly. It also strengthens the estimate at the end of RA273 §4 at fixed amplitude.

## 2. A sparse common record for the actual channel

Here take $\ell\to\infty$. Partition each coordinate circle into intervals with integral lengths between $\ell$ and $2\ell$. Put temporal boundaries near $M/4$ and $3M/4$ and choose the grid so that crossings $0,d$ lie in separate time cells, with horizontal rows in the interiors when $\ell\to\infty$. Such a partition can be made by centering intervals at the two crossings and distributing the remainder across each intervening arc. Keep as $\mathcal F$ all links tangent to boundary planes. This costs $O(V M/\ell)$ links, with no limit in the order of conditioning. Given $\mathcal F$, cell interiors are independent by the Wilson action. Every first temporal face depends on the frozen links and at most one cell interior. A face with an edge transverse to a boundary lies on one side of it, and faces contained in the boundary have only frozen links. The opposite crossing is conditionally independent of the first, also with its own noises. Put
$$
 a_e=E[U^0_e\mid\mathcal F],\qquad b_e=E[U^d_e\mid\mathcal F],
 \quad S_{\mathcal F}=\sum_e a_e b_e .
$$
Then
$$
             0\le K(q)-\log E e^{q S_{\mathcal F}}
                      \le C\ell^3 V q^2 .                          \tag{3}
$$
Indeed $S_{\mathcal F}=E[S\mid\mathcal F]$. Group the $B_e$ by spatial cells, assigning any frozen factors consistently to an incident cell. Each group involves at most $k=C\ell^3$ edges, and groups are independent given the grid. For a group sum $Y$, $|qY|\le4kq\beta^2=o(1)$, so $\log E[e^{qY}\mid\mathcal F]\le q E[Y\mid\mathcal F]+Cq^2 E[Y^2\mid\mathcal F]$. The sum of second moments is bounded by $k E[X\mid\mathcal F]$. The same exponential tail as in §1 holds for $E[X\mid\mathcal F]$ by Jensen. Split as before, using the conditional upper on the good set and the bound on its difference from $e^{q S_{\mathcal F}}$ on the bad set. This gives (3). In particular, repeated independent draws of the whole circle are unnecessary for the defining integral. Products of means on opposite crossings use the **same** grid.

The overlap upper may be wasteful on a rare sector. We can also approximate **the information itself**, paying an arbitrarily small fixed change in amplitude. With fresh standard real noise write $G_q=\sqrt q\,U^0+N$, $G_q^{\mathcal F}=\sqrt q\, a+N'$. For every fixed $\eta>0$,
$$
 I(G_q;W)\le I(G^{\mathcal F}_{(1+\eta)q};W)+C_\eta k V q^2,
 \qquad
 I(G_q^{\mathcal F};W)\le I(G_{(1+\eta)q};W)+C_\eta k V q^2 .          \tag{4}
$$
The noises specify the separate laws. The proof couples them.

At precision $v=(1+\eta)q$, compare the two laws conditional on $(\mathcal F,W)$. Both are products across first cells. On a group let $Z$ be the vector of centered residuals $U^0-a$ and $\widetilde Z$ an independent copy given the grid. The relative entropy to the translated Gaussian with mean $\sqrt v\,a$ is at most its chi-square divergence
$$
 E[e^{v Z\cdot\widetilde Z}\mid\mathcal F]-1
 \le C v^2 E[\|Z\|^4\mid\mathcal F].
$$
The linear term vanishes. All exponents have absolute value $O(vk\beta^2)=o(1)$. After summing the entropies and averaging, the right side is $O(v^2 k V)$ by the ordinary fourth moment of PC272 (3), Jensen and Cauchy. This uses a new independent copy **given the grid** in each conditional second moment.

For comparison see Hanqing Li, [Theorem 19.5, Gaussian transport](https://lihanqing1997.github.io/notes/optimal-transport/talagrand-and-transport-inequalities/), whose smooth case uses a compactly supported gradient perturbation, log determinant and Gaussian integration by parts. We prove the needed special case of Talagrand's bound by monotone triangular rearrangement. At fixed grid first center the comparison normal. Map its independent standard coordinates one at a time by matching quantiles of the target mixture conditional on the preceding target coordinates. Let this map be $T$ and the normal input $x$. Each coordinate density is a mixture of translates of a standard normal by amounts bounded at fixed cutoff, even conditionally. Thus $T_i-x_i$ is bounded, the diagonal derivative $T_{ii}$ is positive and the construction is measurable by the positive continuous conditional densities. The conditional change of variables and one-dimensional Gaussian integration by parts give the divergence
$$
 \tfrac12 E|T-x|^2+\sum_i E[T_{ii}-1-\log T_{ii}]
                   \ge \tfrac12 E|T-x|^2 .
$$
Indeed the log diagonal derivatives are integrable by ratios of the Gaussian and the mixture density with bounded shifts. The integration by parts on finite intervals has vanishing boundary term by bounded displacement, and positivity gives convergence of the derivative integrals. This proves a coupling with averaged squared error at most $C v^2 kV$.

Given the two coupled vectors $X_1,X_2$ add independent Gaussian noise of variance $\eta$ to $X_1$ and divide by $\sqrt{1+\eta}$. Its information with $W$ is at most $I(X_2;W)+E\|X_1-X_2\|^2/(2\eta)$ by adjoining $X_2$ and using the Gaussian centered at $X_2$ as the conditional reference before division. Reverse the roles. This proves (4). We did not assign independent observation noises to the two vectors inside this proof.

Taking for example $\ell=\lfloor\beta^{3/5}\rfloor$ gives $kVq^2=O_D(\beta^{-13/90})$. By RA273 (6) the vanishing of both first strips through **every** fixed multiple of $t_*$ now requires and suffices for
$$
                     I(G^{\mathcal F}_{D q_*};W)=o(1)
                          \quad\text{for every fixed }D>0.           \tag{5}
$$
These comparisons integrate out all first-cell residuals, even with the full opposite record. They are not a bound on the grid predictions themselves. The separator is extensive and its fluctuations can be shared.

## 3. Adverse controls and decision

Here is a precise scope for the warning on a converse to RA273 (6). In its auxiliary refresh family take $N=V$ uniform labels instead of blocks. On each crossing set all $H_e=1+\mathbf1_{\{\text{label}=1\}}$. The signs are unnecessary. The scalar channel sees only that indicator. Its information with any independent-noise opposite reading tends to zero, bounded by binary entropy at $1/V$. Nevertheless no refresh and label one have probability $(1-o(1))/V$, so
$$
 K(q_*)\ge3Vq_*(1-1/V)^2-\log V+o(1)\longrightarrow\infty .
$$
The experiment has the conditional-copy property using full half-step labels, and the bounded costs satisfy the subset moment upper. There is no Wilson spatial Gibbs rule or uniform quadratic concentration assertion here. The comparison disproves a general converse from those properties alone. Even the stronger linear control in RA273 §3 allows many tiny coherent shifts. For the opposite failure mode, replacing the refresh chain by independent states makes the information vanish. A completely hidden factor still requires the full later dual test as in BW273 §2.

**Decision.** Prefer (5) if rare contributions dominate the exponential. Otherwise use (1) with $\ell=\lfloor\beta^{3/5}\rfloor$ to attack spatially separated temporal faces and (3) to test their common boundary dependence. In particular the first coefficient remains $E S=E S_{\mathcal F}$, which must be $o(\beta^{35/36}\sqrt V)$ for a vanishing overlap upper. A bound for the full retained square in DC271 and the independent physical matching and vacuum estimates remain open. No finite test supplies them.
