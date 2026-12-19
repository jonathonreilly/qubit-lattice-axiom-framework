# CH72. Small predictor norm does not bound the information density

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 52799cdfa. Working counterexample to an operator-only shortcut, independent verification open.

The [two-slab draft][two] gives an argument for (709)–(710) for the full Wilson plane. A possible way to attack [BP72 (2)](bridge72.md) is to move the farther end data and use that bound on arbitrary predictors. The following test isolates a difficulty with using just the operator estimate. It even permits exponential contraction on the whole centered space, ordinary time reflection positivity and strictly positive transition densities. It has no local Wilson specification.

Take the fair product law on one sign per site of the spatial three-torus of side $L\ge 2$, $n=L^3$. Let $U$ be translation by one step in any axis. We construct a stationary Markov transition $K$ commuting with every spatial translation such that
$$
 0\le K\le \exp[-2\operatorname{arsinh}(|I-U|/2)],\qquad
               \|K\|_{\mathbf 1^\perp}\le1/9 ,
 \qquad \frac1n I(X_0;X_L)\longrightarrow\log 2 .                 \tag{1}
$$
In particular $\|(I-U^s)K^j\|\le 2\cdot9^{-j}$ for **all** integer shifts $s$. The same bound for centered predictor correlations from the past to the future follows by conditioning on the two end states.

Choose $M=64n$ independent fair sign arrays for a temporary random choice of a list. For every nonempty subset $A$ of the sites the products of signs over $A$ are independent fair signs across the list. The probability that their empirical mean exceeds $1/3$ in absolute value is at most $2e^{-M/18}$. Indeed use $\cosh u\le e^{u^2/2}$ in the exponential moment with $u=1/3$ and both signs. The union bound over $2^n-1$ subsets is strictly below one. Fix a list where all these means are bounded by $1/3$ in absolute value.

From the current array multiply sitewise by a uniformly selected list entry, translated by a uniformly selected torus position. The resulting operator $P$ is symmetric, Markov and translation invariant. Products of coordinates form an orthonormal eigenbasis. Each nonconstant eigenvalue averages the bounded means over translates of its subset, so has absolute value at most $1/3$. Put
$$
             K=(1-n^{-2})P^2+n^{-2}\Pi ,
$$
with $\Pi$ fresh product resampling. This is strictly positive entrywise and positive as an operator. It gives ordinary time reflection positivity, by conditional copies for a site reflection and positivity of $K$ for a bond reflection. The right side of the operator inequality in (1) is identity on constants and at least $(\sqrt2-1)^2>1/9$ elsewhere since $|I-U|\le2$. This proves that inequality in all three directions.

From any given input, the entropy of one update is at most
$$
              \log 2+2\log(Mn)+n^{-2}n\log 2 .
$$
Reveal the resampling decision and, according to it, the two choices of index and position or the fresh array. Thus $H(X_L\mid X_0)\le O(L\log n)=o(n)$, proving the information assertion. The size of the retained alphabet matters even for a uniform spectral estimate. This example has size-dependent nonlocal transitions and uses a joint sequence of delays and sides. It says nothing about the residual in the infinite-volume Wilson law or the represented-reference likelihood estimates used after (710). It rules out inferring a subvolume information upper at these separations from (709)–(710) and the elementary plane-chain properties alone.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/6b5b0ef8c8624ecc7bcc0e0cbd2b1b68564fbc8b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#infinite-channel
