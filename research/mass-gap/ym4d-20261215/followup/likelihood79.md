# EL79. The actual endpoint likelihood and the cost of sharing a future

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument under [FD79](fold79.md), [PL75 §1](plane75.md), [TS73](seam73.md) and [TR78 §3](trace78.md). No framework premise. Independent verification pending.

Consider the infinite Wilson law of FD79. For a spatial cube $D$ of side $L\ge4$, $V=L^3$, now use $X,Y,W_j$ for the **finite** records on $D$ at zero, at $j$ and on the intervening closed strip. Let $\pi$ be their single-plane marginal density, $p_j$ the density of $W_j$ and $q$ its two-end marginal. Use $P$ for the transfer on the spatial torus divided by its leading eigenvalue, $G=\log\operatorname{Tr}P^{2j}$. Define the two log likelihood ratios at the true endpoint pair by
$$
        i=\log\frac{q(X,Y)}{\pi(X)\pi(Y)},\qquad
        d=\log\frac{q(X,Y)}{P^j(X,Y)^2 e^{-G}} .
$$
The second denominator is the ordinary circle endpoint density. For $1\le k<j$, $A=W_k\setminus X$ under the true law, set
$$
                     b=\log\frac{p(A\mid X,Y)}{p(A\mid X)} .
$$
All densities use product probability Haar. None of these log ratios is assumed pointwise nonnegative.

## 1. A pointwise identity and large cubes

Let $Q_j^*$ be the periodic-in-space open reference on $[0,j]$ in leading powers with the two square-root end factors of PL75. For any integer length $j\ge1$ its mass is at most one and
$$
                        D(p_j\Vert Q_j^*)\le C\beta j L^2 .          \tag{1}
$$
Use PL75 (2) with $j$ layers. Its proof by the entropy chain and the operator norm is independent of parity. Every spatial cut costs at most a constant times $\beta$ per changed face, including in the limiting top eigenvalue comparison. The same divergence bound holds after projection. For a probability $p$ and subprobability $Q$, $p\{\log(p/Q)<-u\}\le e^{-u}$ for $u\ge0$, so the absolute first moment costs at most the divergence plus two.

On the actual pair,
$$
 i+d=G+2Z,\quad Z=\log\frac{q(X,Y)}{\sqrt{\pi(X)\pi(Y)}P^j(X,Y)},
 \quad \Pr\{-u\le Z\le C\beta j L^2\}\ge1-e^{-u}.                 \tag{2}
$$
Indeed $Z$ uses the endpoints of $Q_j^*$, giving the lower tail, while [TS73 (1)](seam73.md) gives the upper at seam cost. Only (1) is needed for $E|Z|\le C\beta j L^2+2$. Cutting and closing spatial boxes as in two-slab (748) gives $|G-Va(2j)|\le C\beta jL^2$.

For each fixed coupling and jointly translation-ergodic state, along **any** $j=o(L)$ with $j\ge2$,
$$
              E|i/V-J(j)|+E|d/V-(a(2j)-J(j))|\longrightarrow0.     \tag{3}
$$
For fixed $j$ use the lexicographic argument of TR78 §3 on the finite joint list of links per base and each single list. The variables are continuous with uniformly bounded single-base log densities at fixed $\beta,j$. For $j\to\infty$ fix $l<j$ and use the entire plane $H$ at time $l$. By (708) the log ratio $i(X;H)-i$ is a conditional log likelihood of $X$ given $H,Y$ versus given $Y$. Its absolute mean is at most $I(X;H)-I(X;Y)+2$. Divide by $V$. For the first term TR78 (6) gives mean convergence of the normalized log to $J(l)$. The second normalized information tends to $s_\eta$ by (747) and $e_L\to0$. Hence the upper limit of $E|i/V-s_\eta|$ is at most $2(J(l)-s_\eta)$. Increase $l$, and use (2) for the other claim. This covers arbitrary sequences by subsequences. There is no uniform speed in this argument.

Thus at fixed $j$ a positive divergence rate in an ergodic state cannot be supported only on endpoint events whose true probabilities go to zero. At growing $j$ the absolute error in (3) could swamp a vanishing rate. We next prepare a quantitative lower test.

## 2. An extra piece of the actual future

Let $U$ be the strip in $D$ beyond $Y$ through time $j+n$, excluding the shared row, $n\ge1$. Sample $(X,Y,U)$ jointly from the true law. Conditional on these three records draw independent copies of the remaining interior of $W_j$. Keep the first copy. Reflect the second into a circle or stop it at $k$ as in FD79. Write $\widehat R_c,\widehat R_k$ for the resulting laws **including** $U$. In each case each piece with $X,Y,U$ has exactly its true marginal after undoing reflection. For the second open piece this means its joint law with $Y,U$ even though it stops at $k$.

Augment the references $Q_c,Q_k$ of FD79 by drawing $U$ from the true conditional given only the finite $Y$. Denote these by $\widehat Q_c,\widehat Q_k$. Put $\ell_\alpha=\log(d\widehat R_\alpha/d\widehat Q_\alpha)$, $\alpha=c,k$. Then
$$
 \boxed{\quad
 E_{\widehat R_c}|\ell_c-d|+
 E_{\widehat R_k}|\ell_k-b|\le C[1+\beta(j+n)L^2].
 \quad}                                                           \tag{4}
$$
On the open law use $A$ of the **second** copy for $b$. This log therefore has exactly its true distribution. The right side prices a joint observation that may consist of the whole extra strip. A finite $Y$ alone does not give the infinite-plane Markov property.

First, by (1) over $j+n$ steps,
$$
                  I(W_j\setminus Y;U\mid Y)\le C\beta(j+n)L^2,
$$
because the open reference factors over the two sides given $Y$. The conditional divergence to a product splits into the conditional information and two marginal costs. On the circle the conditional reference given $X,Y$ is the product of the two open bridges and the extra law given $Y$. In the chain rule for $E(\ell_c-d)$ the extra law costs $I(X;U\mid Y)$ and the two interiors cost twice the sum of
$$
 I(W_j\setminus(X,Y);U\mid X,Y),\qquad
 E D\big(p_j(\cdot\mid X,Y)\Vert Q_j^*(\cdot\mid X,Y)\big).
$$
The first two information costs with multiplicities are bounded by twice the preceding strip bound. The last displayed conditional divergence is bounded by (1). Apply the negative-tail estimate conditionally to $\ell_c-d$.

For the open comparison, the unaugmented reference factors exactly as $Q_j^* Q_k^*/\pi(X)$ in density, using a common $X$. Hence $\ell_k-b$ is the sum of
$$
 \log(p_j/Q_j^*),\qquad \log(p_k/Q_k^*),\qquad
 \log\frac{p(U\mid W_j)}{p(U\mid Y)},\qquad
 \log\frac{p(A\mid X,Y,U)}{p(A\mid X,Y)} .
$$
Each log has its true marginal law. The first two costs obey (1) and the latter two are bounded in mean by the same strip information. This proves (4).

## 3. A way to read the open increment on two pairs

For the true strip put $Z_k=X_{k,D}$. Using the same notation $i(\cdot\,;\cdot)$ for ordinary log joint-to-product density,
$$
                 i(Z_k;Y)=i(X;Y)+b-e,\qquad
                 E|e|\le C\beta jL^2+2.                            \tag{5}
$$
Indeed $i(X;Y)+b=i(W_k;Y)$. Its excess over $i(Z_k;Y)$ is a conditional log likelihood given $Z_k$. Its mean is bounded by (1) since the open reference factors at that row. This also gives $b/V=J(j-k)-J(j)+o_{L^1}(1)$ in the regime of (3), allowing fixed lag one by the same direct lexicographic proof. The calculation does not use an exact entropy chain on truncated planes.
