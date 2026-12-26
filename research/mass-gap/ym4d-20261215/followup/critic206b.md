# CA206b. Temporal arcs after spatial observations

26 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261226-206b. Same-family exploratory critique. Use the ordinary isotropic four-dimensional Wilson SU(2) law, probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$. As in [SW205b](walls205b.md), $V=s^3$, $s\ge8$ even, $B\ge4$ even, and $D_B=2\log Z_B-\log Z_{2B}$ with the actual integrated transfer and both spatial halves. No assumption on equilibrium data.

## 1. Interrupted arcs are free

On a circle of length $t$ let $F\ge0$ depend only on the spatial fields. At each spatial site $x$ mark times $M_x$ so $F$ is invariant under gauge rotations at each unmarked vertex. The marks need not agree between sites. A site without marks can be given one dummy mark. Split each temporal column into oriented arcs from one mark to the next, including the outgoing temporal link at the start and excluding that at the end. A single mark gives one arc of length $t$.

Under the Wilson law tilted by $F$, observe **any subset** of raw temporal links. For each arc with at least one link left unobserved the displayed links are exactly independent Haar, independent also of all other displayed links. For each fully displayed arc $I$ of length $d_I\ge C(1+\beta)$, its joint conditional density given all other displayed temporal values is between
$$
       \exp(\pm C e^{-c d_I/(1+\beta)})                              \tag{1}
$$
relative to product Haar. These bounds apply under every such spatial tilt with positive finite mass. One can fix any common values or cells on the other displayed temporal links. In particular, multiplying (1) for a chosen set of arcs costs the **sum on these arcs only**, provided a partial arc is never completed and counted as free. There is no bound here on an arbitrarily short completed arc. A point constraint on spatial coordinates covered by the invariance can be taken by continuous disintegration or limits of cells.

**Proof.** Fix all temporal values off $I$. In the unnormalized density for the links $A_i$ of $I$, average over gauge changes on the spatial variables at its internal vertices, leaving both endpoint gauges equal to one, also for a single-mark circle. By Haar invariance and the assumption on $F$, only the temporal arguments on $I$ change, to $g_i A_i g_{i+1}^{-1}$ after inverting the dummy gauges if necessary. For fixed spatial fields the temporal factors on this arc are a product of translated central densities
$$
            f_i(u)\propto \exp(r_i u\cdot u_i),\qquad 0\le r_i\le6\beta,
$$
with positive normalization factors independent of the $A_i$. This is the six-staple calculation. No two such temporal links occur on the same plaquette. The first $d_I-1$ transformed arguments are independent Haar, by solving successively for the internal gauges, and their ordered product times the last argument is $A_1\cdots A_{d_I}$. Thus the averaged product of the densities is
$$
             (f_1*\cdots*f_{d_I})(A_1\cdots A_{d_I}).
$$
Integrating one missing $A_i$ sets this to one exactly. Otherwise [the complete-line proof, §2](lines205b.md) bounds its difference from one by $\sum_{n\ge1}(n+1)^2 e^{-c n d_I/(1+\beta)}$. The scalar in spin $n/2$ is $I_{n+1}(r)/I_1(r)$, bounded by the $n$th power of $I_2(r)/I_1(r)$ by the decreasing consecutive ratios. The normalized mixture over the spatial fields preserves both conclusions since integrating the whole arc yields one at every fixed spatial field. Integrating any other undisplayed links and using conditional probabilities proves (1). Freezing every spatial link *before* the gauge change would invalidate the proof.

This uses the straight-side conditional independence in Sourav Chatterjee, [A probabilistic mechanism for quark confinement, Lemmas 12.2–12.3, pp. 32–33](https://arxiv.org/pdf/2006.16229#page=32). His proof conditions off one side and multiplies conditional representation means for a rectangular trace, with no repeated display. Here all spins are summed and the interior gauge average precedes conditioning. The normalized representation estimate is from [lines205b](lines205b.md), with the pointwise orbit comparison of [BC23.3–4](blocks23.md) a prior overlapping result. Searches for temporal column gauge on main and Wilson temporal gauge among open PRs found no matching record. No priority claim.

## 2. A consequence for the actual residual schedule

Start with the temporal links of SW205b, including **all short pieces** away from spatial wall sites. At such a site the unobserved part contains links since $b\ge8$. On the doubled circle the entire short list therefore has zero cost, including every bit and every repeated parent, even following full columns. On the same principle these readings can be postponed through any spatial observations for which no intervening arc is completed. The full columns have the cost in [lines205b (1)](lines205b.md).

At each of several selected times read a spatial forest, with arbitrary orientations and with edges chosen among the available walls. Root each tree and read its edges outwards. Suppose the selected times on the circle, including their other lifts, are separated by at least $d\ge C(1+\beta)$. The forests need not be the same at different times, except for repetition at the other lift. One may already have imposed arbitrary spatial observations invariant at all vertices, even observations at **every** time. More locally it suffices for the previous spatial weights to be invariant at the two fresh child vertices and throughout the open intervals of length $d$ to either side along their column. Decrease $d$ to an integer $\le B/2$ in this local version. For the next edge let $P$ denote the two-lift joint law before reading any of its bits. Then
$$
       e^{-\eta}\le \frac{dP}{du\,dv}\le e^\eta,\qquad
       \eta=C e^{-c d/(1+\beta)} .                                  \tag{2}
$$
The inequality holds for every preceding record of positive probability. If the four adjacent length-$d$ arcs at the two child vertices are all interrupted, use $\eta=0$.

Indeed mark each fresh child and the two points at distance $d$ on either side, marking everything else outside those intervals. Apply (1) to the four arcs, both with a test on the two next links and without it. Integrating out the displayed temporal values on those arcs restores independent rotations at the two fresh vertices. These rotations make the next two links product Haar even if the opposite ends have arbitrary earlier readings. Comparing numerator and denominator gives (2). Extra marks at distance $d$ may be dummy marks. For the interrupted version one can instead use unequal arcs ending at the nearest actual marks, provided the two fresh vertices are both marked in the comparison. Previously displayed temporal links are held in their true cells throughout the comparison.

Under any common subcell restriction, (2) gives a joint density between $e^{\pm2\eta}$ relative to the restricted Haar product. With $p$ the common probability for the next bit, the joint law relative to its marginal product lies between $e^{\pm6\eta}$. Thus $|v|\le (e^{6\eta}-1)\min(p,1-p)^2$ for the binary covariance, by also using the two complements. In particular $|\rho|\le C\eta$ with **no rare-bit loss**, and this persists under the actual square-root prefix weighting. Reading an entire link at once costs at most $\eta$ in absolute doubled log, since the sum of square roots of diagonal cell probabilities is between $e^{\pm\eta/2}$ regardless of partition size. The same argument works for a transported tree coordinate from a root to a new vertex. In that parametrization even paths through previously read vertices are allowed if their earlier coordinates are invariant at this vertex.

For example place selected times $d\asymp A(1+\beta)B/m$ apart, rounded down and using at most $\lfloor B/d\rfloor$ times per period on the logarithmic trajectory of SW205b §5. At large fixed $m$, this admits order $m/[A(1+\beta)]$ times as $L\to\infty$. The total doubled log cost per volume of the forests is at most $C(B/d)e^{-cd/(1+\beta)}$, and for binary absolute correlations multiply by the prescribed bit depth. This has an arbitrarily large fixed physical exponent by first choosing $A$ sufficiently large, then $m$ sufficiently large. In particular reusing spatial edges at these times can close actual spacetime cycles through fully displayed columns. Treating the graphs as forests on the spatial sites alone without the separation would give no such proof.

## 3. Endpoint kernels and all color sectors

Let $K$ be the unprojected one-step kernel in temporal gauge and $T$ the physical kernel with the time links integrated. Write $G$ for the product of the vertex gauge averages. Then $T=KG=GK$ by covariance and $K$ and $T$ have the same top, since the strictly positive Perron vector of $K$ is gauge invariant. For an open strip of $t$ steps fix any two endpoint rows $X,Y$. Allow an additional nonnegative bounded weight $F$ on the spatial history invariant under interior vertex gauges, for instance an arbitrary sequence of spatial orbit tests. Write $K_{t,F},T_{t,F}$ for the corresponding strip integrals, and assume $T_{t,F}(X,Y)>0$. The proof of (1) uses only interior gauges on this strip. Therefore
$$
 \left|\log\frac{K_{t,F}(X,Y)}{T_{t,F}(X,Y)}\right|
        \le CV e^{-ct/(1+\beta)},\qquad t\ge C(1+\beta).              \tag{3}
$$
In fact every fixed set of temporal values satisfies (3) against temporal Haar integration. Retaining only $k$ fixed columns on top of **arbitrary pins elsewhere** replaces $V$ by $k$. It is enough for $F$ to be invariant in the interiors of those $k$ columns. The positive weights, hence even rare events, need no lower bound. Integrating such inequalities for the numerator and denominator of a probability incurs two log costs. This is a two-sided comparison of positive integrals. Subtraction of nearly equal expectations can lose relative accuracy.

Here is a spin refinement for $F=1$. For a label $\mathbf n$ giving spin $n_x/2$ at each site, let $P_{\mathbf n}$ be the full isotypic projection and $D_{\mathbf n}=\prod_x(n_x+1)$. Then for $t\ge1$,
$$
 |(K^tP_{\mathbf n})(X,Y)|
  \le D_{\mathbf n}^2 e^{-c t\sum_x n_x/(1+\beta)} T^t(X,Y).          \tag{4}
$$
Indeed the ratio on the left before absolute values to $T^t(X,Y)$ is the expectation under the integrated Wilson bridge of $\prod_x(n_x+1)\chi_{n_x}(H_x)$, for temporal holonomies $H_x$. Gauging away the temporal links recursively from the bottom leaves the ordered holonomies acting on the top row. Their product Haar prior gives the central character projection, with inversion harmless by reality. Take the parity class of sites carrying at least half $\sum n_x$. Conditional on everything else, the temporal variables on that class are independent, as no plaquette contains two of them. At each selected site the same scalar estimate as in (1) bounds the conditional character mean by $(n_x+1)e^{-c n_x t/(1+\beta)}$. Use the dimension bound on the other parity and absorb one half in $c$.

Taking operator norms by positive kernel domination and then $t$th roots at fixed volume yields $\|K P_{\mathbf n}\|/\|T\|\le e^{-c\sum_x n_x/(1+\beta)}$. The kernels commute with the projections, and $K$ is positive by the exponential series for its temporal factor. For $t\ge2$ integrating the diagonal of (4) gives the same trace upper with $D_{\mathbf n}^2$ retained. Hilbert–Schmidt composition justifies this diagonal trace. Summing all charges costs at most $[\sum_{n\ge0}(n+1)^2 e^{-ct n/(1+\beta)}]^V$ times the physical trace. In particular
$$
 0\le \log\operatorname{Tr}(K/\|T\|)^t-G_t\le CV e^{-ct/(1+\beta)}
$$
for $t\ge C(1+\beta)$. [BC23 (8)–(10)](blocks23.md) already bounds the operator and trace using capped spins and a polynomial prefactor. The pointwise estimates above keep the entire spin cost, and (1)–(3) cover local, conditional and history comparisons without a free orbit assumption. Gauge invariant electric flux sectors, including those nontrivial under flat center twists, lie in $\mathbf n=0$ and have **not** been removed.

## 4. Limits of the comparison

With a fully pinned temporal field and spatial observations arbitrarily close to the new vertex the Haar estimate can fail. Prescribe identity on the temporal links and on every spatial link except the six spatial edges incident to a single vertex at one time. On these six fix the relative coordinates so all point outwards with common quaternion $u$ (invert incoming links). The change to one common frame and five relative coordinates preserves product Haar. Spatial faces are unchanged by this frame. The twelve temporal plaquettes give density proportional to $e^{12\beta\operatorname{Re}u}$. Point pins here are continuous density limits. The same concentration survives sufficiently small cells at each fixed size. This tests marginal uniformity. [The repeated sign example](sign206b.md) separately tests actual correlations.

For the normalized physical heat, a tensor product with a factor on which all vertex gauges act trivially cancels that factor exactly in the trace ratio in §3. Independent two-state factors of physical energy $E>0$ give log heat per site $\log(1+e^{-EB/m})$. With one energy at each midpoint of a uniform $V$-mesh of $(0,1)$ the log heat per site is of order $m/B$ for $1\ll B/m\ll V$, by summing the first $\lfloor Vm/B\rfloor$ terms and bounding above by a geometric series. These comparison factors lie outside Wilson theory. On the distinct massless Wilson diagonal of [TA200 §4](thermal200.md), under its chart and pressure inputs, the $B$ to $2B$ pressure difference already forces $D_B/V\gtrsim B^{-3}$. Here the long-arc condition can fail. The discarded terms in §§1–3 imply no bound on the remaining gauge-invariant heat on either calibration.

**Decision.** Remove interrupted arcs and use (2) on widely separated forests. At the remaining short cycles keep the actual weighted law. The [one-row comparison](cap206b.md) avoids the temporal pins altogether. A uniform physical upper on that covariance and nonzero total matching are open. [Diagnostics](critic206b.py) compare a direct common-gauge integral with harmonic convolution, reverse the group product as a failure control and test the interrupted arc, the pinned star and two spectral comparisons.
