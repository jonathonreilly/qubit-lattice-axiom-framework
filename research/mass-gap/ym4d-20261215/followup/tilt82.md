# ST82. A subextensive change of law on the long circle

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument using the local insertion construction of [CU52 §2](continuum52.md), [CP75 (3)](period75.md), [FP81 (4)](path81.md) and [two-slab][two] (708), (721)–(724), (737), (824). Independent verification open.

## 1. Four full rows under a change of law

Fix $\beta>0$ and the pure isotropic SU(2) Wilson torus with spatial side $s$, $V=s^3$, period $2B=4d$ and probability Haar. Write $U$ for the full law, $X_i$ for the spatial row at time $id$, $0\le i<4$. Use the normalized transfer $R=T/\|T\|$ with temporal links integrated, $G_n=\log\operatorname{Tr} R^n$. Take even sides and periods tending to infinity along any sequence such that
$$
               G_B/V,\quad G_{2B}/V\ \longrightarrow\ s_* ,
 \qquad s_*=\lim_{b\to\infty}\lim_{s\to\infty}G_{2b}/V .             \tag{1}
$$
In particular this includes diagonal tests of the spatial-first limit, taking the spatial side sufficiently large for each period. The symbol $s_*$ is per base, not per link.

Let $W$ be any spatially translation-invariant change of law with $D(W\Vert U)=o(V)$. For instance condition on spatially invariant events of probability $\exp[-o(V)]$. Independent observation channels may be included in both laws, using their original conditional laws under $U$. For this note take raw marginals. Along a subsequence take local weak limits $\eta_i$ about the four rows. Then

* Each $\eta_i$ is a stationary infinite Wilson Gibbs state attaining (722), $s_{\eta_i}=\lim_j J_{\eta_i}(j)=s_*$.
* For every nonempty pair of disjoint sets of row indices $A,C$,
$$
                 \boxed{\ \frac{I_W(X_A;X_C)}V\to s_* .\ }           \tag{2}
$$
* $H_W(X_i)/V\to h_{\eta_i}(X)$, the ordinary spatial entropy rate of one row in that limit.

Spatial invariance of $W$ is inexpensive when needed. Spatially average the law. Divergence cannot increase, and the entropy of any entire row list changes by at most $\log V$ since translations preserve Haar. This observation alone does not justify an average over all times of a test at specified pins.

## 2. Why the local limits are stationary

The finite Gibbs rule passes to each limit. Indeed fix a finite set of internal links and take $cV$ separated spatial translates near the tested row with a fixed collar around each. Given the complement of all the sets, the reference conditional law is a product of the usual local Gibbs kernels. The mean divergence of the trial conditional law from this product is $o(V)$ by the chain rule. It dominates the sum of the individual conditional divergences, and conditioning down to each collar containing all its incident outside links decreases each cost. Spatial invariance gives $o(1)$ on any one fixed placement. Use Pinsker and continuity of each finite Gibbs integral, enlarging the fixed collar to test arbitrary exterior cylinders. This proves the rule. The same argument includes finite groups of independently heated observations, keeping their inputs in the collar when necessary.

Time invariance needs an additional argument. Consider any bounded real continuous cylinder mark odd about a **time site or time bond**, at any fixed offset from the tested row. We may first average the mark over all vertex gauges touching its links. This commutes with reflection if the finite averaging set includes the reflected support. The Gibbs limit gives the original mean to this invariant mark. Denote the averaged mark by $G$ and scale to $|G|\le1$.

For each fixed tolerance $\epsilon>0$ take the local replacement of CU52 §2 for the odd mark, with bounded real skew-adjoint insertion of norm at most $K_\epsilon$ and path error at most $\epsilon$ in temporal gauge. Place $m\ge c_\epsilon V$ copies on a single spatial grid in a fixed-width time slab of $w=w_\epsilon$ steps, with all enlarged supports disjoint on each row. For $|a|\le1/4$ small enough the simultaneous estimate is
$$
 \log E_U e^{a\sum_b G_b}
   \le G_{2B-w}-G_{2B}
            +m\{C\epsilon |a|+C(1+K_\epsilon^2)a^2\}.               \tag{3}
$$
Here temporal gauge is used only inside the slab. The rest of the circle integrates the terminal gauge change because its transfer has the vertex projections at both ends. Within the slab $T_{\rm raw}=D C D$ uses the product crossing exponential of [PO82 §3](polynomial82.md). Its norm is the norm of $T$ because a positive top eigenfunction can be averaged over the commuting vertex action to give a nonzero invariant eigenfunction. Thus the raw unmarked steps each cost $\|T\|$.

For detail on the marked step, upper bound the exponential pointwise by the product of $1+a\widetilde G_b$ times $\exp(Cm(\epsilon|a|+a^2))$, reducing $\epsilon$ to at most one. The corrected factors are positive. CU52 moves each half to the cut with a uniform error in the path function, conjugating by the half spatial weights on the affected links. Antisymmetrization gives a skew-adjoint operator either on the cut row or between the two Gram factors of a bond. By the simultaneous product identity there, the factors on that cut cost at most $(1+a^2 K_\epsilon^2)^{m/2}$ in operator norm. The Gram factors together cost one raw step. Bound the remaining unmarked power outside the slab in trace norm, giving (3) after division by the ordinary partition function. Paying an endpoint comparison of order $\beta V$ here would spoil the argument.

For fixed $w$ the first difference on the right of (3) is $o(V)$. Indeed $G_n$ is decreasing and convex, and $G_2\le C_\beta V$ by the kernel bounds and the constant trial vector. The difference is at most $wG_2/(2B-w-2)$ for large $B$. Entropy duality for $W$ and (3) with either sign bounds the absolute limiting mean of $G$ by $C\epsilon+C(1+K_\epsilon^2)|a|$. Send $a$ to zero before $\epsilon$. This gives both reflections at every fixed location. Their compositions give time stationarity. No uniform inverse in the degree of the mark has been taken.

## 3. Upper bound from small conditional boxes

Here and below use differential entropy relative to product probability Haar, and use $\eta$ for the local limit at the tested row. At a side-$b$ tile of bases take a four-dimensional box consisting of all outgoing links based there at times $-b,\ldots,b$ relative to that row. Write $E_b$ for its entire raw complement and $X_b$ for the tile of spatial links at its center time. In the infinite law,
$$
  b^{-3}H_\eta(X_b\mid E_b)\longrightarrow h_\eta(X)-s_\eta .          \tag{4}
$$
Indeed $E_b$ includes the rest of the row, giving the upper bound by (737). For the lower bound tile the spatial interior by fixed side-$l$ cubes and condition additionally on the whole row off each small cube and all links beyond distance $r$ from it. This includes $E_b$ and earlier readings for the cubes away from the rim. The rim has negligible fraction as $b\to\infty$ at fixed $l,r$, and bounded entropy cost per base by finite energy. Send $r\to\infty$ by (824), then $l\to\infty$ by (737). Shifting base and endpoint conventions by a bounded margin does not affect this proof.

In the finite tori $H_W(X_i)/V$ has limit superior at most $h_\eta(X)$ by subadditivity over fixed spatial tiles and upper semicontinuity of entropy on each tile. We claim the complementary lower bound
$$
       \liminf V^{-1} H_W(X_i\mid X_{-i})\ge h_\eta(X)-s_\eta,        \tag{5}
$$
where $-i$ denotes the three other rows. At fixed $b$ pack side-$b$ boxes as above with gaps of two spatial layers between them. All other tested times are outside for large $d$. Condition on the complement of the packed boxes. Under $U$ the interiors are then independent with their individual Gibbs conditionals. Under $W$ their conditional divergence to that product, also after projection to the center tiles, is $o(V)$ in mean. The conditional entropy of the center tiles together is therefore at least the mean negative log of the product conditional density minus $o(V)$. Each log in this sum is a bounded continuous function of its tile and the finite outside shell, for fixed $b$. By spatial stationarity and local convergence its mean negative value tends to $H_\eta(X_b\mid E_b)$. For the missing row links outside the tiles use the chain rule first on those links given $X_{-i}$. Their entropy is at least $-C_\beta$ times their number minus $o(V)$ by projecting the original divergence and using the single-link density bounds under $U$. After division by $V$ let $b$ increase and use (4). This proves (5). Hence
$$
                  \limsup I_W(X_i;X_{-i})/V\le s_{\eta_i}\le s_*   \tag{6}
$$
by (722). The upper semicontinuity here follows from the variational formula for divergence against the fixed reference. No continuity of growing-box entropy under local convergence was assumed.

## 4. Saturation and the adjacent pairs

An opposite pair has density $R^B(x,z)^2 e^{-G_{2B}}$ in $U$. Put $d_n(x)=R^n(x,x)$ and $h=R^B(x,z)/\sqrt{d_B(x)d_B(z)}$. By [FP81 (4)](path81.md), $E_U(1/h)\le e^{G_B-G_{2B}}$, so $E_W[-\log h]=o(V)$ by (1) and entropy duality. Here $0<h\le1$ by Cauchy. The one-row marginal is $d_{2B}e^{-G_{2B}}$ and $d_{2B}\le d_B$ by contraction on kernel columns. Therefore the opposite-pair log likelihood against its product under $U$ is at least $G_{2B}+2\log h$. Its expectation under $W$ lower bounds the opposite-pair information under $W$ up to $o(V)$, by the chain rule and the two marginal divergence bounds. This proves saturation in (6), $s_{\eta_i}=s_*$ and tightness of both entropy bounds used in (6).

For either short pairing $A|C$ let $P$ be the product of its two ordinary short pair laws. By [IN81 §3](interval81.md) the raw four-row log likelihood $\ell=\log(U_{\rm rows}/P)$ satisfies
$E_U e^{\pm(\ell-D_B)/2}\le e^{G_B-G_{2B}}$ where $D_B=2G_B-G_{2B}$. Thus $E_W\ell=D_B+o(V)$. Each adjacent-pair marginal of $W$ has divergence $o(V)$ to its short law $p$. In fact with $m$ the corresponding long marginal,
$$
 D(W_A\Vert p)\le 2D(W_A\Vert m)+\log\int m^2/p=o(V)
$$
by entropy duality, CP75 (3) and (1). Consequently
$$
 I_W(X_A;X_C)=D(W_{\rm rows}\Vert P)
               -D(W_A\Vert p)-D(W_C\Vert p)=s_* V+o(V).             \tag{7}
$$

To see that no adjacent pair loses a positive fraction, form the sum of the four one-row entropies minus the joint entropy. Expand first in the two opposite pairs. Each internal information saturates. A third term is the information across the opposite partition. Under $U$ the two opposite rows are conditionally independent given the other two by the four-cycle factorization. Hence under $W$ their conditional information is $o(V)$ by divergence decomposition. Thus the information across the opposite partition is at least
$I_W(X_0;X_1,X_3)=I_W(X_0;X_{-0})-o(V)=s_*V+o(V)$.
Hence the sum minus the joint entropy is at least $3s_* V+o(V)$. Expanding instead across a short pairing gives the sum of its two adjacent informations plus (7). Each is bounded above by (6), so both saturate. Repeat for the other short pairing. Every nonempty disjoint pair of lists now has information at least $s_* V+o(V)$ by inclusion. For the upper bound a singleton uses (6) and a two-against-two partition uses the same entropy expansion, now with both internal pair informations known. This proves (2).

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
