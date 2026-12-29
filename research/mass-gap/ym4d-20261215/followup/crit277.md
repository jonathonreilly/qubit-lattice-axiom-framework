# CW277. A positive cost at every fixed Wilson aspect

29 December 2026 UTC. Same-family working argument. Keep [AR276](anchor276.md)'s actual Wilson experiment, including the two independent lifts given the initial pair, the common clock and the full densities of [AB276 §3](bounded276.md). This includes the two extreme conditional projections. Use the ordinary spectrum throughout. [Finite checks](crit277.py).

**Claim.** On the selected [UV235 §3](outside235.md) inputs let $M/m\to A_0\in(0,\infty)$, $8\mid M$, $s=2M$. For every $\delta>0$ some $c_*>0$, independent of cutoff, gives
$$
        1-A\ \ge\ c_* B_*
        \quad\text{at all but at most }\delta M
        \text{ tested periods, eventually}.                         \tag{1}
$$
Here the tested periods are $8\mid j$ in $[M/2,M]$. At bounded $G_j$ the proof gives a positive **absolute** lower, allowing the constant to depend on that bound. Thus one cannot ask for $(1-A)/B_*\to0$ on a positive fraction of the periods at any fixed aspect. The constants can be very small.

## 1. The actual larger cylinders prevent a vanishing compact heat

Fix one sufficiently late UV235 stage $q$. At every depth $N\ge i_q$ and on all sufficiently large stationary spatial cylinders at that depth, UV235 (6) gives nonzero centered weight at physical energy at most $2/\ell_q$ and at least $1/\ell_q$. Use [CR141 §2](critic141.md), last row, with the actual initial ordinary excess $u_M=e^{G_M}-1$ in place of $d$ whenever $0<u_M\le1/625$. All upper bounds in that induction only improve. Before rounding the conclusion to $\gamma$ it gives
$$
 -m\log r_1(l)\ \ge\ (m/M)\,[\log(1/u_M)-3.14(1+1/M)]
                  \qquad(l\ge2M).
$$
For odd $l=2t+1$ the $3.14/t$ cost on log excess is covered by the $3.14/t$ surplus on the old rate there. Zero excess propagates exactly. This uses the positive transfer with probability Haar, both spatial halves, integrated time links, and each box's own Perron divisor. Take arbitrarily large $l$ at each fixed depth. Therefore eventually
$$
      G_j\ge G_M\ge g=\log\big(1+\min\{1/625,\exp(-3.2-4A_0/\ell_q)\}\big)>0 .  \tag{2}
$$
No local approximation on the compact cube was used. Also [OR263 (1)](orbit263.md) and AB276 imply that if $A_0<c_{\rm OR}\ell_q/2$, fewer than $M/32$ periods can pass the actual threshold $20(1-A)\le B_*$. The OR263 rate would otherwise exceed $2/\ell_q$ on those same large cylinders.

## 2. A bounded test whose sign survives all the other clock values

At one period put $G=G_j\ge g$, $0<g\le .01$. For $0<u\le\tau=10^{-8}M$ let $b=b(u)$ and $\Delta=G_{j-b}-G_j$. Suppose $b>0$, $\Delta\le g/100$. The kernel $h$ on $L^2(p)$ is positive semidefinite, with positive eigenvalues $\mu_i=r_i^{j/2}/\sqrt{Z_j}$ by [MD275 §1](motion275.md), counting all multiplicities. Truncate it to $h_0$ at $\mu_i\ge\lambda>0$. Then
$$
 \|h-h_0\|_2^2\le\lambda^{2b/j}\exp(\Delta+(b/j)G),
 \qquad |h_0|\le\lambda^{-1}.                                    \tag{3}
$$
The first inequality sums $\mu_i^{2-2b/j}$. For the second use $\sum_i\mu_i^2 e_i(z)^2=\int h(z,w)^2dp(w)=1$ almost everywhere in a real orthonormal eigenbasis and Cauchy. Choose $\lambda$ so the first norm is at most $g/100$.

For clock value $t$ write $S_t$ for the one-sheet Markov operator compressed to displays. With $a_t=(S_t\otimes S_t)h$ and $k_t=(S_t\otimes S_t)h^2$, Jensen and conservation give $a_t^2\le k_t$, $\int a_t\le e^{-G/2}$ and $\|a_t\|_2\le1$, against $p\otimes p$. For $t\le u$, [AR276 (1)](anchor276.md) yields
$$
 \int a_t h_0 \ge e^{-2\Delta}-g/100 \ge 1-3g/100 .
$$
Hölder with $X=|a_t h_0|$ gives $(\int X)^3\le(\int\sqrt X)^2\int X^2$. The first factor on the right is at most $\int a_t\int|h_0|\le e^{-G/2}$. Consequently
$$
 \int k_t h_0^2\ge e^{G/2}(1-3g/100)^3\ge 1+g/5.                 \tag{4}
$$
At **every** other clock value $\int(k_t-1)h_0^2\ge0$. Indeed $h_0^2$ is the pointwise square, a finite Gram kernel. The operator of kernel $k_t-1$ is $S_t(C-\Pi_1)S_t$ with $C$ of kernel $h^2$ and $\Pi_1$ projection on constants. This is positive semidefinite by the Schur square and stationarity as in [SV276 §1](survival276.md). No identification of $C$ with the transfer or commutation with $S_t$ is needed. It is essential that the two conditional lifts and updates be independent given the displays and the clock.

Average (4) and use $\int h_0^2\le1$. The reverse triangle inequality for $\sqrt k h_0$ and $h_0$ now implies
$$
    1-A\ge \tfrac12\lambda^2\big(\sqrt{1+g F(u)/5}-1\big)^2 .      \tag{5}
$$
In particular an arbitrarily short **fixed fraction** of the clock can be used without paying the contribution of the other clock values with the wrong sign.

## 3. Counting

Write $\eta=10^{-8}$. Fix a dyadic $L\ge4096$ large enough that $22\eta/L\le\delta/2$. In every high bin $y\le G<2y$, dyadic $y\ge L$, [AB276 §3](bounded276.md) forces $G_{j-b(\tau/y^2)}-G_j\ge1/10$ at a success of $20(1-A)\le B_*$. Monotonicity and disjoint intervals in each residue class as in AR276 bound the number of these successes altogether by
$$
     \eta M\sum_{y\ge L}(y^{-2}+10 y^{-1})\le 22\eta M/L .
$$
For $g\le G<L$ set $\alpha=\min\{\eta,\delta/[2(1+100L/g)]\}$ and $u=\alpha M$. The periods with $\Delta>g/100$ number at most $b(u)(1+100L/g)\le\delta M/2$ by the same count. At the rest $2b/j\ge\alpha$ eventually. Thus $\lambda=\exp(-(1+L+2\log(100/g))/\alpha)$ suffices in (3). Here $F(u)$ depends only on $\alpha/\eta$. Take the smaller of $1/20$ and (5) and use $B_*\le1$ to obtain (1). Any additional finite bound on $G$ can be absorbed by increasing $L$.

**Scope and decision.** The heat sum includes an arbitrarily rare slow eigenstate, and any extra exact static state would add a second unit. A zero transfer eigenvalue has no positive-time weight. The six massless scalar modes and the fixed-mass scalar of AR276 and AB276 fail and pass, respectively, the fixed threshold in the specified large-aspect comparison. Both can have positive deficit at each fixed aspect. Keep the fixed threshold at a sufficiently large aspect. Retire any demand for a vanishing normalized deficit on a positive density of periods. For the actual upper, bound the retained dependence of the low spectral subspace in (3) together with the discarded mass before taking a limit. Neither that upper, total interacting matching, an unselected simple vacuum nor the physical edge follows.

**Method comparison.** Read [OpenAI, Arithmetic tensor geometry, proof at lines 432–515](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L515). The identity block there loses at most the squared Frobenius error in rank, by restricting that error to the kernel. The singular weights in (3) need the earlier Wilson heat to control the discarded squared mass. The remaining finite Gram test must be bounded pointwise before (5). No divisibility or integral minor estimate is imported. The clock retains [M40988, w155627 and w873176](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L12-L16) from the [separate project](reading-alpoge.md), via AR276. On the unit interval the integrand is $4-6v+4v^2-v^3$ away from zero. Only the positive probability of a fixed short fraction enters (5). The high bins still pay the full logarithmic profile. Default-branch and open PR searches for conditional row heat trace maximal correlation, Wilson half kernel projection positive semidefinite, and Wilson opposite display Markov duality found no matches. Targeted public searches on thermal bridges, reflection positivity, Hellinger affinity and maximal correlation found no matching Wilson estimate in the returned material.
