# SL91. Exponential screening across a noisy Wilson strip

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof after c214def15 and 7606b5ab1. Uses the spatial collar argument of [PL75 §1](plane75.md) and the Wilson heat conventions of [two-slab][two] (895)–(896). Independent verification open.

Let $A,C$ be the spatial rows at times $0,w+1$, with $w\ge1$. Observe the $w$ internal spatial rows and the $w+1$ layers of time links by independent channels, one per link. Call the resulting data $B$. No endpoint spatial links are observed. Use any one of the following rows of the table throughout. One may also leave arbitrary time links exact.

| observation | $\lambda$ |
|---|---|
| independent unit-sphere heat for duration $t$ | $864\beta t$ |
| hidden independent Haar replacement with probability $\epsilon\le1/2$ | $144\beta e^{12\beta}\epsilon$ |
| independent erasure with probability $\epsilon$, disclosing the holes | $18\epsilon$ |

Take $\lambda\le1/2$. In the stationary infinite isotropic Wilson law on SU(2), with all links assigned to their bases, take the spatial information rate $\mathcal I$ as in [CH91](channel91.md). For homogeneous channels as above, with time links either all treated or all exact, we obtain
$$
 \boxed{\qquad \mathcal I(A;C\mid B)\le 36\pi\beta\,\lambda^w .\qquad} \tag{1}
$$
On the **ordinary spatial torus** of side $l\ge8$ and time period $2(w+1)$ observe both open arcs in the same way, with data $B,B'$. For the actual opposite pair,
$$
  \boxed{\qquad l^{-3} I(A;C\mid B,B')\le 72\pi\beta\,\lambda^w .\qquad} \tag{2}
$$
There is no size-dependent prefactor or loss at a seam in (2). In (2) the first two channels allow a uniform bound even conditional on each display. For erasure we average over the mask. The exponential rate is for dependence **remaining after the strip is read**. The information carried by those readings could itself include the whole low-energy signal. This distinction matters for [OP86](opposite86.md).

## 1. A one-link calculation at heat time of order inverse coupling

A free link with all its neighbors fixed sees a Wilson tilt $e^{\xi\cdot x}$ on the unit three-sphere with $|\xi|\le K=6\beta$. With an observed heat output $y$ the reference for this tilt is heat started at $y$ by symmetry. Let $V$ be the trace of the Euclidean covariance of $x$ in that tilted law. Uniformly in $\xi,y$,
$$
          V\le 48t\qquad (24 Kt\le1/2).                           \tag{3}
$$
The hypothesis follows from the table and $\lambda\le1/2$. Here is a proof avoiding a loss exponential in $\beta$. Write $v=\log P_t(e^{\xi\cdot x})(y)$, $m=\nabla_\xi v$, so $V=\Delta_\xi v$. The heat equation gives
$$
  (\partial_t-\Delta_y-2\nabla_y v\cdot\nabla_y)V
                            =2\sum_{a=1}^4|\nabla_y m_a|^2 .
$$
The initial trace is zero. For a unit invariant derivative in $y$, write $x=yH_t$. The derivative of $m_a$ is the mean derivative of $x_a$ plus its covariance with the derivative of $\xi\cdot x$. The first is bounded by one. Both random variables in the covariance are linear in $x$, with coefficient norms at most one and $K$, respectively. Thus the absolute derivative is bounded by $1+KV$. There are three frame directions. Comparison at a spatial maximum with $z'=24(1+Kz)^2$, $z(0)=0$, gives $V\le24t/(1-24Kt)$, proving (3). One may use a strict initial and derivative upper perturbation and pass to the limit. The heat differentiations follow from compact smooth convolution as for (896).

For hidden replacement the conditional reference is $(1-\epsilon)\delta_y+\epsilon\,dx$. The posterior probability of the Haar component is at most $2\epsilon e^{12\beta}$. Estimating squared chord distance from $y$ gives $V\le8\epsilon e^{12\beta}$. In either case, for a real function of chord Lipschitz constant one,
$$
       |\nabla_\xi E f(x)|\le V .
$$
Indeed each directional derivative is a covariance. Bound each variance by $V$ using half the mean squared difference of two independent draws. A change of a neighboring link changes $\xi$ by at most $\beta$ times its chord displacement per shared face. Interpolation in the ball $|\xi|\le K$ thus gives a conditional influence of at most $\beta\sup V$ per incidence. Each link has at most $6\cdot3=18$ incidences. Their sum is at most $\lambda$.

## 2. A uniform bound on the interaction of the ends

First work on a spatial torus and a single strip with the usual Wilson weight and fixed endpoints $a,c$. For a given display integrate the interior $N$ free links against their conditional reference measures, using the Wilson weight. Write $F(a,c)$ for the log integral. Pure endpoint weights may be omitted. With the Haar input reference the conditional reference measures are products by construction, including point masses at exact readings. For disclosed erasures fix the mask first. Normalizations depending just on the display have no effect.

For the first two channels let $M_{ij}$ be the influence bound from §1 for internal links and $H_{ik}$ the same bound from a terminal spatial link to an internal link. Both are nonnegative, with combined row sums at most $\lambda$. For any function $f$ of the interior with per-coordinate chord Lipschitz constants $b_i$, changing $c$ arbitrarily while keeping $a$ fixed changes its posterior mean by at most
$$
                    2 b^\top\sum_{m\ge0} M^m H\mathbf 1 .          \tag{4}
$$
For detail, apply a single uniformly chosen conditional link resampling at the first terminal value. The new constants are bounded by $[(1-1/N)I+M^\top/N]b$, by changing first the argument of $f$ and then the conditional law. Their sum contracts by $1-(1-\lambda)/N$. The difference of the two resampling operators applied to $f$ has supremum at most $2 b^\top H\mathbf 1/N$ by the chord diameter. Telescope the iterates using invariance of each posterior under its own operator. The limiting oscillation is zero by contraction of the sum of constants. Summation gives (4). Exact links can be removed from the free set. An empty set needs no comparison.

Differentiate $F$ in a unit tangent direction of one bottom link. The only term that can depend on the far boundary is the posterior mean of the derivative of the adjacent time face. This test is supported on at most three internal links, each with chord Lipschitz constant at most $\beta$ by quaternion multiplication. Assign each link the larger time of its two vertices. A common face changes this number by at most one. The test's support has level at most one and the terminal links level $w+1$. Thus in (4) only paths of length $m+1\ge w$ occur. The derivative difference is at most $6\beta\lambda^w/(1-\lambda)$. Move each of the $3l^3$ bottom links along an arc of length at most $\pi$. This proves
$$
 \sup_{a,a',c,c'} |F(a,c)-F(a',c)-F(a,c')+F(a',c')|
                       \le 36\pi\beta\, l^3\lambda^w .             \tag{5}
$$

For disclosed erasures the corresponding bound holds in expectation of the supremum. A derivative can change only if an erased component meeting its face also touches a terminal face. Otherwise the interior factors split over erased components and the test's factors see no change. Such a connection requires at least $w$ erased links on a simple path starting at one of the at most three internal links of the first face, by the same levels. The probability is at most $3\cdot18^{w-1}\epsilon^w$ by keeping just the initial $w$ distinct links. The derivative difference is at most $2\beta$ regardless of the data. Sum the resulting per-link bounds as above, **before** taking the mask mean. This proves the asserted version of (5). It would not follow by disclosing the flags in the hidden conditional information estimate.

For a positive joint density proportional to $\exp F(a,c)$ times separate endpoint weights, a mixed oscillation bound $D$ as in (5) bounds the log ratio to the product of the marginals above by $D$. Indeed the log ratios of the conditional densities at $a$ given two terminal values have oscillation at most $D$ in $a$ and their ratios integrate to one against the denominator. Mix the denominator over the terminal marginal. The two actual arcs in (2) contribute additively to the log weight. Apply (5) twice, then average, proving (2).

## 3. Spatial volume first and the remote prediction

On a cube of side $l$ in the infinite law take the strip restriction $P$ and the spatially periodic comparison $Q$ of PL75 §1 with width $w+1$ instead of $2j$. The proof there applies verbatim for an odd length as well. In detail, include one spatial half weight at each outer face, and multiply the normalized transfer product by the square roots of the actual endpoint marginal densities. The unnormalized mass is at most one by the transfer norm. The entropy of the raw strip is at least the entropy of the initial row plus $(w+1)l^3 h_4$ by conditioning on the full previous layers in the entropy chain. The mean periodic score differs from $(w+1)l^3$ times the mean score per base by $O_\beta((w+1)l^2)$ from spatial wraps. The boundary square roots cancel the initial entropy term. Using the pressure and norm estimates in PL75 (2) gives
$$
                   D(P\Vert Q)\le C_\beta(w+1)l^2 .
$$
Append the same observation kernels to both and retain just $A,C,B$ in the cube. The mean divergence of the conditional endpoint pair under $P$ from that under $Q$ is bounded by this same cost. Use the product of the two conditional $Q$ marginals as a trial product for $P$. By (5) its additional log cost is at most $36\pi\beta l^3\lambda^w$ in mean under **$P$**, also in the erased case since only the mask probabilities enter the bound. Divide by $l^3$ and take the spatial limit with $w$ fixed to obtain (1). A pointwise conditional assertion in the infinite law is not required by this comparison.

Now move this strip to start at $j\ge2$, write $B_{j,w}$ for its observed interior, and put $k=j+w+1$. By (708) and (723) the full $X_j$ screens the origin row from all these variables, also in spatial rates. Therefore
$$
 \boxed{\begin{split}
  \mathcal I(X_0;X_k\mid B_{j,w})&\le 36\pi\beta\,\lambda^w,\\
  J_\eta(k)-36\pi\beta\,\lambda^w
    \le \mathcal I(X_0;B_{j,w}) &\le J_\eta(j).
 \end{split}}                                                       \tag{6}
$$
For these rate identities use the disjoint link types of the rows and the interior outputs, and the independent flags for disclosed erasure. In the upper chain adjoin $X_j$ before dropping $X_0$. Never condition the original infinite law on a spatial side collar and assume that it blocks all paths around the ends.

For the **starting** experiment in FU91, omit the origin in $O_p$ as there. By (1072) the starting relative tail $C_p$ is given by $O_p,X_k$ in the sense of measurability for almost every $p$. Hence
$$
       \int_0^1 I(W;C_p\mid O_p,B_{j,w})\,dp
                                     \le 36\pi\beta\,\lambda^w .   \tag{7}
$$
Indeed use $X_k$ in the second slot and the priority chain of FU91. For the CH91 starting experiment the integral of $\Phi_v(B_{j,w},X_k)-\Phi_v(B_{j,w})$ over $0<v<\infty$ has the same upper bound by CH91 (4). Here $B_{j,w}$ is fixed throughout the integral. These costs decay exponentially with the **width**, even at fixed positive noise and arbitrary distance. There is no exponential decay in $j$ in (6)–(7). The observations include the time links, which carry the relative gauges between rows. Removing those readings, or replacing this posterior interaction bound by an unconditional pressure upper, has not been justified.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
