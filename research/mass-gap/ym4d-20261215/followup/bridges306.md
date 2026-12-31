# LB306. Charging long links between previously disclosed regions

31 December 2026 UTC. Working calculation on [LP292 §3](paths292.md) and [IR306 §1](reorder306.md) with [finite controls](bridges306.py). No independent verification.

## 1. An adaptive step with no concentration term

Use the actual stationary pure isotropic four-dimensional Wilson SU(2) cylinder of LP292, probability Haar, $\beta\ge2$, spatial side $s\ge4$, both spatial halves and integrated temporal links with the true Perron divisor. Let $X$ be the complete source row, and disclose distinct raw spatial links of one target row at any lag $M\ge1$. Interleave with arbitrary questions about $X$ as in IR306. At each stage the next action can use the transcript so far. Work with any real unit $v(X)$, even after arbitrary waiting and renormalization.

Immediately before asking for a target edge $e$, the previously disclosed target edges together with $e$ form a graph. Look for a path of $n$ edges through $e$ with distinct vertices except possibly coincident ends. Each internal vertex must have degree two in this graph, excluding the repeated base vertex from this requirement. All its edges except $e$ have already been disclosed. Choose the path from the history before the answer, and pattern-match only on **disclosed** target edges. Write
$$
        r=\lceil n/19\rceil,\qquad
        \epsilon=8e^{-r/(5\beta)} .
$$
If $r\ge25\beta$, the conditional density of the new link against Haar, given the history **and the whole source row**, lies between $1-\epsilon$ and $1+\epsilon$. The same holds given the history alone. If one end is a fresh vertex, the new link is simply Haar and we can take zero cost.

For any chosen collection $\mathcal J$ of such predictable steps, with $H_i$ the history before an answer and $\Delta_i$ the corresponding change in the conditional expectation of $v$, this gives
$$
 \boxed{\quad
 E\sum_{i\in\mathcal J}|\Delta_i|^2
 \le E\left[|v(X)|^2\sum_{i\in\mathcal J}\frac{4\epsilon_i^2}{1-\epsilon_i}\right].
 \quad}                                                              \tag{1}
$$
This controls actual energy at the selected steps even when other questions have large costs. In particular it covers joining two already observed cubes along a simple path with a fresh interior. The order of the path edges may vary. Both endpoints of an edge may already have been observed even while another gap remains, so the fresh-vertex rule alone is insufficient. The fiber proof below gives Haar whenever at least one other gap remains. This assumes that no additional incidences at the internal vertices are disclosed in the meantime.

## 2. Why earlier values may be fixed even on the path

Temporarily omit all readings on the chosen path and condition on the remaining disclosed target links $D$ and on $X$. Select an independent set of at least $r$ path edges in the plaquette conflict graph by greedy removal, since each edge belongs to six faces with at most three other edges each. For the path product $U$, condition first on **all** other spacetime links except this independent set. LP292 (3) for one path bounds the density of $U$ between $1\pm\epsilon$. In detail the selected Gibbs kernels are independent normalized $\exp(h\cdot u)$ with $|h|\le6\beta$. Each degree-$a$ matrix mean has norm at most $e^{-a/(5\beta)}$ by the Bessel ratio bound there. Fixed intervening matrices and inverses do not increase it. Fourier inversion costs at most $\sum_{a\ge1}(a+1)^2 e^{-ar/(5\beta)}\le8e^{-r/(5\beta)}$. Mix back to $D,X$. This estimate **alone** would not allow one to condition on the remaining path links.

Now independently change gauges at the internal target vertices, keeping both endpoints fixed. These changes preserve $D,X$ and $U$ and act transitively on all path assignments of given product. The action on the fiber is free by recursive propagation from the first vertex. It follows that the conditional fiber law is exactly that obtained from product Haar given its product, since the compact group acts transitively and Haar averaging gives the unique invariant probability there. Thus the joint density of the raw path against product Haar is precisely the above density evaluated at $U$. With any one link missing, integration in that link gives one, by Haar invariance including under inversion. Every proper sublist therefore has product Haar law. With all others specified, the last conditional density has the claimed bound.

This argument is about the fixed graph of a realized history. The choices introduce no extra conditioning when that graph is random. For each fixed ordered list the decision to follow it is a function of already recorded answers and the source. At fixed source and disclosed values its indicator cancels from the conditional law of the new answer. Equivalently fix the independent seed and use induction on the questions. There are only finitely many possible raw edge lists at fixed side. This also explains why branching into the middle of the chosen path would invalidate the argument.

Write $p_x$ for this next density given $H_i,X=x$, and $p$ for the posterior mixture. Conditional on $H_i$ with current prior $\lambda$,
$$
 E_i|\Delta_i|^2
  =\int\frac{|\int v(x)(p_x(u)-p(u))\,d\lambda(x)|^2}{p(u)}\,du
  \le \frac{4\epsilon_i^2}{1-\epsilon_i} E_i |v|^2 .
$$
This proves (1) by summation. In contrast to using a joint bound for a fixed list of products, there is no simultaneous choice of private edges across different steps. Only the graph existing when this answer is requested matters. For the static deletion comparison see [FP251 §1](forest251.md) on a different spatial prior, and for simultaneous Wilson lists see [FR295 §1](frame295.md).

## 3. Scale and remaining obstruction

At $M/m\to A>0$, $s\ge2M$, $\beta\asymp\log m$, all steps with $r\ge 12\beta\log s$ eventually have total cost $O(s^{3-24/5})$, since at most $3s^3$ links can be requested. This includes arbitrary rare normalized states with no prior probability estimate. The bound does not price short closures. A parity row as in HP306 assigns exactly $h^2$ to the final target answer with the source parity test when target signs are disclosed first, for every length of the cycle. It violates (1) at large length both for fixed interval ratio $0<h<1$ and for $h\uparrow1$. Thus (1) actually uses Wilson dynamics, but does not yet distinguish every gapped model from every massless one.

**Decision.** Retire isolated long corridors with untouched internal vertices as the missing cost. Target the next short closures after a second path touches the first. In particular bound the total energy assigned to edges which complete adjacent plaquettes given a disclosed long line and a parallel line one step away. Product smoothing on the first line cannot be applied after its internal vertices acquire further incidences. The full fixed-interval margin, GA30.5, total interacting match and simple vacuum remain open.
