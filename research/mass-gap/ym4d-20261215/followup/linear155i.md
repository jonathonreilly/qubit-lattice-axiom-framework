# LD155i. Deleting a linear number of holes in the coupling

22 December 2026 UTC. OpenAI Codex. Working proof from [DP155i (2)–(3)](disk155i.md) and [HD155i §§2–3](delete155i.md). Use the same isotropic Wilson cylinder, normalized transfer $P$, retained row $S$ and placements as DP, with $K\ge1$ holes of fixed side $h$. In particular require its fixed minimum spacing. Choose any $0<\nu<1/12$, $T=\lceil\beta^{1/4+\nu}\rceil$. Let $b$ be the largest number of centers within maximum distance $100T$ of one of them, including itself.

For every $x\ge1$ and every second-norm row function,
$$
 E\operatorname{Var}(f\mid S)
 \le C\exp(C(K+b x+\log(2\beta)))\langle f,(1-P)f\rangle
                   +C e^{-c x}\|f\|_2^2 .                           \tag{1}
$$
For $j\to\infty$ with $\liminf(\log j)/\beta>0$ there is a fixed $\kappa>0$ such that, on the entire band $P\ge e^{-H/j}$ at any fixed finite $H$, for all $K\le\kappa\log j$,
$$
 \boxed{\displaystyle
     E\operatorname{Var}(f\mid S)\le C e^{-c(\log j)/b}\|f\|_2^2 .}   \tag{2}
$$
All estimates are for sufficiently large $\beta$. Constants can depend on $h,\nu$ and the lower running bound in (2). In particular for each $0<a<1/4$ one can obtain $C e^{-c\beta^a}$ for a sufficiently small fixed positive multiple of $\beta$ holes, by choosing $3\nu<1/4-a$. Indeed $b\le C_h T^3$ by spatial counting. If the neighborhoods are separated so $b=1$, (2) gives a negative power of $j$. Any additional retained links can only decrease the mean squared residual.

## Summing the action cost

Color the centers with at most $b$ colors greedily, separating each color by at least $100T$. For one color $I$, DP (2) implies
$$
 E[\exp(c_0\textstyle\sum_{i\in I}X_i)\mid A_D]\le C_0^{|I|}.
$$
Expand each exponential as its value at one plus the integral of its derivative from one to infinity with the corresponding threshold indicator. Use the joint tail on every sublist with $c_0<c_h$. Conditional Hölder across colors, padding with empty colors, and the row and column bounds on $J$ in DP (3) then give
$$
 \Pr\left\{\beta\sum_i (L_i(A)+L_i(B))>C(K+b x)\mid A_D\right\}
                                                         \le e^{-c x}. \tag{3}
$$
In detail, squaring (3) of DP and summing costs at most $C\sum X_i$ by two uses of the sum bounds. Its exponential moment at a small constant divided by $b$ has log at most $C K/b$. Thus the deterministic part of (3) pays $K$ once.

## Comparing rows

In HD take success to mean $\sum_i L_i\le M=C(K+b x)/\beta$. This uses only the row, two neighbors and connecting rails. By (3), both the actual failure and the probability of failure given $S$, integrated at the first pin, cost at most $e^{-cx}$. Thus HD (3) holds for either mark with the last coefficient $C e^{-c x}$ and first coefficient $4D$, $D=100\lceil\beta^{1/3}\rceil$.

Use a trial with **total** spatial collar and hole cost at most $2M$ wherever feasible with cost $M$, by dense search. On success the sum of squared mismatches after forest alignment is at most $C_h M$, by the local comparison in DP (5) summed over the disjoint collars. Every affected spatial and temporal square is paid for in $\sum_i L_i$. Thus the incident cost under the perturbed trial is at most $C_h(M+K/\beta)$. The cap and positive temporal normalizer comparison of HD (4) costs $\exp(C_h(K+\beta M))$, since the number of deleted edges is $O_h(K)$. Apply the same predictor on records with conditional failure probability at most one half and zero elsewhere, exactly as in HD §3. Including $4D$ in the first coefficient proves (1). Gauge-orthogonal inputs are handled as there.

For (2) take $x=\kappa(\log j)/b$, which goes to infinity uniformly by the bound on $b$. The Dirichlet cost on a unit is at most $H/j$. For small enough $\kappa$ the first term in (1) is at most $C_H j^{-1/2}$. This proves (2).

The estimate still pays for all deleted coordinates inside one exponential in (1). The number in (2) is a vanishing fraction of a row of physical diameter bounded below at inverse spacing $j$. It supplies no estimate for the dimension or energies of the states predicted by $S$. [GD155i](scalar155i.md) shows why even a density improvement would require a distinct argument for the time pressure.
