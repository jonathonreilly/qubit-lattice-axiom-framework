# PW78. A power of the distance to the whole exterior

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round78.md). Working proof on [QJ78](join78.md), [MA63 (2)](match63.md), [TR78](trace78.md), [ER78](range78.md) and [two-slab][two] (500), (708). Compare (695) and the improvement following (714). Independent verification open.

## 1. Reflect about the intervening plane

Use QJ78's infinite Wilson state, with full translation-invariant field $\mathcal I$. Let $A$ be the internal spatial links of radius $b\ge1$ in the time-zero plane. With $Y_R$ the full four-dimensional exterior of QJ78, $R\ge16(b+2)$ and $\beta\ge\beta_*>0$,
$$
 \boxed{\quad
      I(A;Y_R\mid\mathcal I)
          \le C_* \exp\{C_*(1+\beta)(1+b)^3\} R^{-1/128}.
 \quad}                                                           \tag{1}
$$
The constants here may depend on the lower bound. At fixed coupling, for a fixed **four-dimensional** patch of internal links $A$, the bound is $C_{\beta,A}R^{-1/128}$ for sufficiently large $R$. These are mean information estimates, with no worst-boundary assertion. They imply a TV bound with exponent $1/256$ by Pinsker. In particular a power in place of a power of a logarithm is obtained even for the full exterior. The cost of a growing region matters.

Prove the result on an ergodic component first. Write $A_i$ for the spatial record at time $i$, with common marginal $\pi$. Denote the density given $Y_R$ relative to $\pi$ by $f_i$. Use a central time interval $|i|\le R/4$. For each pair $i,i+2$ in that interval,
$$
 E\|f_i-f_{i+2}\|_{L^2(\pi)}^2
       \le C_* e^{C_*(1+\beta)(1+b)^3}R^{-1/40}.                    \tag{2}
$$
Indeed apply QJ78 (2), first line, at time $i+1$ in both orientations, decreasing the exterior list from the one of radius $\lfloor R/2\rfloor$ there to $Y_R$. The conditional laws of $A_i$ and $A_{i+2}$ given $X_{i+1}$ are **identical in the same coordinates** by (708). Compare each with its law on adding $Y_R$ to that whole plane. The four conditional densities against $\pi$ are at most $B=\exp(C\beta(1+b)^3)$ by the Gibbs rule. For any two such densities the integrated squared difference is at most $2B$ times their relative entropy by the second derivative of $x\log x$. Subtract through the common law, then project onto $Y_R$ by conditional Jensen. This proves (2). Only local readings at distance one from the conditioning plane were compared. No iteration of a transfer on a nonlocal test is being used.

Here is the dependence on coupling in this invocation of QJ78. At $d=1$ the sum bound on $J$, the side collar and the PL75 §1 errors in (3)–(4) there are at most absolute constants times $1+\beta$ in their respective units. This follows from the single-link Gibbs bound and counting changed faces in the pressure comparison. The resulting factor $(1+\beta)^{1/2}$ in (5) is absorbed. In (500) at $\epsilon=1/2$ the only exponential cost is $C_*(1+\beta)(1+b)^3$ in the log, using the fixed lower bound in the factorial estimate (503). All other finite densities used through QJ78 (7) cost $C\beta(1+b)^3$ in the log. In (9) the polynomial remainder before squaring is bounded by $e^{C\beta N}(C\beta N/(m+1))^{m+1}$. Its square is at most $e^{-M+C'\beta N}$ by $\log x\le x-1$ after rescaling by a fixed number. The dimension estimate has no coupling cost. These give the constants in (2), including the case where the trivial density estimate suffices.

## 2. Average the translates

Use $T=\lfloor R^{1/120}\rfloor$ and $\bar f=T^{-1}\sum_{i=0}^{T-1} f_{2i}$. By (2) and the norm triangle inequality,
$$
         E\|f_0-\bar f\|_2^2
              \le C_* e^{C_*(1+\beta)(1+b)^3}T^2 R^{-1/40}.        \tag{3}
$$
For any real centered $F\in L^2(\pi)$,
$$
 \begin{split}
 E|\langle\bar f-1,F\rangle|^2
    &\le E\left|T^{-1}\sum_{i=0}^{T-1}F(A_{2i})\right|^2\\
    &\le C(1+b)T^{-1}\|F\|_2^2 .
 \end{split}                                                       \tag{4}
$$
For the second bound sum the return estimates TR78 (5) for all pairs, using the diagonal norm itself at zero. The gauge averages in the nonzero pairs cost no change in the raw upper bound. The algebra works precisely because the exterior in (3) is held fixed for the entire average.

Project $\bar f-1$ on the span of constants and real polynomials through total degree $4m$ divided by the marginal Haar density, $m=\lceil\log R\rceil$. For $N\le C(1+b)^3$ links, its dimension is at most $C_\delta e^{\delta\log R+C_\delta N}$ for every $\delta>0$ as in QJ78 (9). The squared error is at most $C e^{-\log R+C'\beta N}$ by the same conditional Taylor approximation and the fixed marginal lower bound, also after averaging. Apply (4) to an orthonormal basis after removing constants. In (3) one has $T^2 R^{-1/40}\le R^{-1/120}$. Take $\delta<1/120-1/128$. The bound
$$
                I(A;Y_R)\le E\|f_0-1\|_2^2
$$
now gives (1). For a mixture disintegrate over $\mathcal I$ as in TR78 §3. The constants in (1) are common, and $\mathcal I$ is contained in the exterior by translating approximants. This last inclusion identifies the conditional information with the mean gain over the invariant prediction.

For a fixed spacetime patch of time width $u$ in $[0,u]$, compare it with its reflection at time $u+1$, then reflect that image at time $2u+3$. The composition translates it by $2(u+2)$ with original orientation. Each comparison through the common law as in (2) uses QJ78 (1) at fixed depth at most $u+1$ and fixed radius. QJ78 (7)–(9) there give the exponent $1/40$ since the size and dimension errors are $e^{o(M)}$. Center the exterior comparisons as before. For the average in (4) use MA63 (1) on the centered gauge average, at even stride $2(u+2)$ after enlarging $u$ to cover every side. The time marginal density is bounded by $C\|F\|_2^2$ since the three-dimensional integral of $1/\max_k\sin^2(q_k/2)$ is finite. The squared average of the distinct time characters has Haar integral $1/T$. Independent gauge averages are valid on the disjoint translated supports, with the raw diagonal term bounded separately. The polynomial step is unchanged. A fixed initial translation can be absorbed into the exterior clearance. This proves the fixed-patch assertion.

## 3. Consequences and the remaining cost

In an ergodic state the second, starting-only limit of ER78 (4) holds also for
$$
       n\to\infty,\qquad (1+\beta)(1+n)^3\le c_*\log R
$$
with sufficiently small $c_*>0$, including when the right side is only a large constant times the starting volume. Indeed (1) bounds the **total** information of the entire clean starting cube (outgoing endpoints require radius $n+1$) with the full exterior by $o(1)$. Hence for any fixed sublist in that cube and any fixed mask its gain on adding the exterior to the revealed sites is $o(1)$ by the chain rule. Pinsker and cylinder approximation give the conclusion for every fixed $p$, including both endpoints. This argument allows the unrestricted four-dimensional exterior beyond a single exponential radius. The first line of ER78 (4) still applies at all fixed larger aspect ratios.

Also, in the sparse starting masks of ER78 (5), for small $p>0$,
$$
           h(p)-k(p)\le C_\beta p^{2+1/385},\qquad
           r(p)\le C_\beta p^{3+1/385}.                            \tag{5}
$$
Use $R=\lfloor p^{-128/385}\rfloor$ in ER78 §4. The counting must be sharpened at this radius. If any component of the selected positive stars incident on a marked vertex uses three or more stars, there are three connected ones within a fixed distance touching the marked set as a group. Their probability is $O(p^3)$ by bounded degree. Otherwise each marked component is a forest of at most two stars. With no connection of two marked vertices the independent root gauge proof applies irrespective of all other components. A connection needs one of a bounded number of pairs near the origin. The event that such a pair is present and any **additional** site in $Q_R$ is selected costs $O(p^3 R^3)$. With just the pair use (1) on the fixed patch containing it and the origin star, paying $C_\beta p^2 R^{-1/128}$. The two powers balance and integration gives (5).

For the gap problem, (1) still costs exponentially in the starting spatial volume. It does not control information at fixed aspect uniformly as this volume grows. In (5) the improved exponent is at the low-reveal endpoint only. There is no upper forcing the integral on the entire unit interval to vanish, and the power in (1) is compatible with a zero lower energy edge.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
