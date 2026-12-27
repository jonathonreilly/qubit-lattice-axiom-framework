# RE216. Escape of very rare cuts on the common Wilson row

27 December 2026 UTC. Working argument for the isotropic four-dimensional pure SU(2) Wilson action with probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per plaquette. This uses the arbitrary-pin estimate [AD164i (1)](adaptive164i.md), including its unverified inputs. It gives an explicit range of masses in [FC215 (1b)](cuts215.md) on which no further escape estimate is needed. There is still a potentially very large range left.

## 1. A full row, with no diameter restriction on its support

Let $P$ be the stationary transfer on spatial rows with the temporal links integrated, both spatial half weights, true Perron division and ground-state conjugation. Use an infinite time cylinder at spatial side $s$, $V=s^3$ and row law $\mu$. Take $\beta$ sufficiently large, $m\ge 32\lceil\sqrt\beta\rceil$, $s\ge4m$, all lattice lengths integral. For each fixed $0<\epsilon<1/2$, put
$$
 U=C_\epsilon V\big(\beta^{-1/2+\epsilon}+\beta^{3/2}/m\big).
$$
With $C_\epsilon$ sufficiently large, the kernel against $\mu$ satisfies
$$
 e^{-U}\le P^j(x,y)\le e^U\qquad(j\ge m) .                         \tag{1}
$$
The log cost per spatial site tends to zero along $\beta\asymp\log m$. Uniformity in $s$ here concerns that coefficient, not the whole exponential.

Partition each spatial circle into $n=\lceil s/m\rceil$ runs of vertices of lengths $h=\lfloor s/n\rfloor$ or $h+1$. In every product of runs take a central vertex, rounding coordinates down, and use a closed **four-dimensional** cube centered there at time zero of radius $R=\lfloor(h-2)/2\rfloor$. The spatial projections are disjoint and no cube touches row $m$. With $d=\lceil\sqrt\beta\rceil$, first inspect in a fixed order the groups of spatial links lying entirely in the central time sections of the concentric cubes of radius $r=R-d$. There is one group per cube. Leave every crossing link for later.

Given the previous groups, with or without specifying $X_m$, the next group's distribution is a mixture of Wilson fillings with tangential boundary data at radius $R$. This follows by conditioning on the whole exterior. The group lies in the closed inner cube, so [AD164i (1)](adaptive164i.md) with the second event unrestricted compares **any two** choices of these data within the factor
$$
       \exp\big(C_\epsilon R^3\beta^\epsilon
                          (\beta^{-1/2}+\beta/d^3)\big).
$$
The same two-sided bound holds for any two mixtures. The conditional distribution of the next group need not be the ordinary unconditional one, and no independence of the cubes is used. The total log charge is at most $C_\epsilon V\beta^{-1/2+\epsilon}$ since $n^3 R^3\le V$.

There remain at most $C V(d+1)/m$ links. Indeed $h\ge 4m/5-1$, and each run loses at most $2d+O(1)$ vertex layers plus the outgoing edges. Inspect these links one at a time. Given all others a link has Haar density proportional to $\exp(\beta z\cdot u)$ on the quaternion sphere with $|z|\le6$. For fixed $u$ the largest and smallest possible densities are $e^{\pm6\beta}/Z(6)$, with $Z(a)$ the normalizer at $|z|=a$, since $|(\log Z)'|\le\beta$. Any mixtures thus have ratio at most $e^{12\beta}$. The chain rule gives (1) at $j=m$ almost everywhere. Strict positivity, continuity and full support extend it everywhere. Markov composition gives later times. The argument also compares any two choices of a remote row with the same total charge. An upper for one small cube at typical boundary values would not suffice.

As a consequence $\log\operatorname{Tr} P^m\le U$ by the continuous positive kernel trace formula, or by composing two Hilbert–Schmidt factors. On the **whole** spectral space of $P^m$ in $[e^{-E},1]$, every unit $f$ obeys
$$
    \int_B |f|^2 d\mu\le \mu(B)\exp\big(U+2\lceil m/2\rceil E/m\big) .  \tag{2}
$$
Indeed $f=P^a w$ for $a=\lceil m/2\rceil$, $\|w\|_2\le e^{aE/m}$. The squared row norm of the kernel of $P^a$ is $P^{2a}(x,x)$. No lower overlap or basis selection occurs in (2). The same reasoning works after normalizing any nonzero vector in that band after any wait. The heat upper remains extensive at fixed coupling and falls short of [GA30](activation30.md#limits-and-discrimination).

## 2. The cut that actually uses a common row

Use any event $C$ on a stationary history invariant under reversal about $m/2$, in particular an event of the finite unordered record in FC215. Set $u(x)=\Pr(C\mid X_0=x)$, $p=E u>0$. Given one true $X_0$ draw two independent histories through it. Their one-sided probability of disagreement divided by $p$ is
$$
 q=\frac{E[u(1-u)]}{p}.
$$
Then
$$
 q\ge \frac{3-\sqrt{1+8pe^U}}4\ge\frac12-pe^U .                     \tag{3}
$$
In fact reversal gives $E u^2=E[1_C(u(X_0)+u(X_m))/2]$. Cauchy gives
$$
       2(E u^2)^2\le p\big(E u^2+\langle u,P^m u\rangle\big)
                  \le p(Eu^2+e^U p^2).
$$
Solve for $E u^2/p$. In particular at $p\le e^{-U}/4$ the escape is at least $1/4$. At $p=e^{-\delta V}$ with any fixed $\delta>0$, the lower approaches $1/2$ as $s\to\infty$ at every sufficiently large $m$ on logarithmic running. The half is sharp in general. For two independent endpoints take the event that at least one belongs to a set of mass $b\downarrow0$. The escape is $(1-b)^2/(2-b)$. Without reversal the event on the first endpoint alone could have zero escape.

## 3. How many replicas a balanced test actually needs

For FC215 take $R=m$, $\alpha=1/m$, the full padding there, and $K$ from (1a). For each $C$ of mass $p\le1/2$ take the **least** $N\ge1$ for which
$$
     p_N=1-(1-p)^N\ge 1/4 .
$$
On $N$ independent pairs with a fresh common row per pair, test the event that some first record lies in $C$ versus the analogous event on the second records. The mass is in $[1/4,1/2]$ by minimality. Its escape is exactly
$$
      q_N=\frac{(1-p)^N-(1-p-pq)^N}{p_N}\le \frac43 q .             \tag{4}
$$
The numerator is at most $Npq$, while $p_N\ge Np(1-p)^{N-1}$ and $(1-p)^{N-1}>3/4$. For $p>e^{-U}/4$ we have $N\le \lceil4e^U\rceil$ by $(1-p)^N\le e^{-Np}$. Thus it suffices to bound $q_N\ge c>0$ for just these balanced union tests with $N\le\lceil4e^U\rceil$. By (3)–(4) and FC215 this gives
$$
  1-\|P^m_{\rm c}\|\ \ge\ \frac{\min(1/4,3c/4)^2}{2K}.             \tag{5}
$$
Conversely a lower $g$ on this physical loss gives $q_N\ge g/4$ for every such test. The pair operator on the records is a positive contraction. Split each copy into its constant and centered spaces. Every nonconstant tensor summand has operator norm at most $1-g/2$ by FC215 (1a), since it contains a centered factor. The variance of an indicator of mass at most half is at least half its mass. This proves the converse.

Each sample of the numerator in (4) needs $N$ independent stationary rows and $2N$ independent conditional histories, paired as specified. For known $p_N$, averaging $\lceil4/(\eta^2\zeta)\rceil$ independent such trials suffices for absolute error $\eta$ in $q_N$ with failure probability at most $\zeta$, by variance at most $1/4$ and Chebyshev. For unknown $p_N$ one can instead accept trials with a first hit and average the second misses. The expected number of trials per acceptance is at most four. These are per-test bounds conditional on exact sampling. There is no simultaneous numerical certificate. Reusing one common row for all $N$ changes the first-hit probability to $1-E(1-u)^N$, which can remain tiny. No square-root reduction in independent rows follows from making many draws at one row. Even $N$ unrestricted independent first readings have hit probability at most $Np$.

## 4. Decision and controls

This removes all masses with a fixed positive exponential rate per site in the specified iterated limits. It does **not** remove vanishing mass in general. For a control put a two-state reversible chain directly at physical steps with stationary mass $p=e^{-U/2}$ on state one and nonconstant eigenvalue $\rho=e^{-L^{-2}}$, $L=s/m$. Its kernel against stationarity is $1-\rho+\rho 1_{x=y}/\mu(y)$, so it satisfies (1) for sufficiently large $s$ at fixed $m$. Its edge vanishes. Use the unordered event that both endpoints equal one. With $a=p+(1-p)\rho$ its mass is $pa$ and $q=1-a\to0$. Equation (4) still fails the decisive lower even for the balanced replication. At fixed positive energy the corresponding test passes by the converse or the direct formula. An independent static bit also defeats (5). In a stationary Gaussian oscillator of physical frequency $\omega=2\pi/L$, use the event both endpoints are positive. The mass tends to half while $E[u(1-u)]\to0$ by convergence of the second coordinate to the first in mean square. Thus massless modes need not be rare.

**Next.** On the same true Wilson law seek a positive lower in (4) for the remaining balanced unions, with $s\to\infty$ first then $m\to\infty$. A bound for one replica cannot simply be substituted for the tensor cut. Attack the relative cost of a middle-plane exchange under the probability biased by a hit, especially when $-\log p$ has order $V/\sqrt\beta$ or smaller. Retain the independent heat and matching work. Equation (5) by itself supplies no nontrivial continuum construction. [Finite checks](rare216.py) exercise the cover, reversal, independent replication, false sample sharing and gapless controls. Independent verification is open.
