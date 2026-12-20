# BS113. Measuring both full swaps with unknown heat

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument, independent review open. Use [TC113 (1)–(5)](tensor113.md) with both entire rows as the blocks. Pure finite Wilson SU(2), probability Haar and the two magnetic half weights throughout. This is an alternative to the local decomposition. The assumption is independent **exact** draws in a joint ensemble of four arcs and two bits, at arbitrary specified bit fields. The number of these draws can be logarithmic in the spatial volume even for exponentially small purity. The proposal price can still be exponential.

## 1. A scalar experiment on two full seams

Put $\theta=\Delta=-\log P_B$, $0\le\theta\le L=N\log b_*$ by TC113 (5). At fields $u,v$, the four assignment weights in row order are
$$
                     1,\ e^v P_B,\ e^u P_B,\ e^{u+v}.
$$
Hence the bit $1_{X=Y}$ has log odds
$$
              \theta+w,\qquad w=\log\frac{1+e^{u+v}}{e^u+e^v}.      \tag{1}
$$
Any real $w$ is possible. Choose $u=v$ for $w\ge0$, $u=-v$ otherwise, with $|u|=\operatorname{arcosh}(e^{|w|})$. There is no need for a common continuous interpolation of the link values. A draw can use the independent prior bits and the rejection law of TC113 §3. Sampling the assignments independently **after** normalizing each conditional path law would erase the signal. In particular, an oracle for samples on the two separate ordinary periods does not by itself furnish (1).

For a general rectangle, fixing $Y=y$ instead gives the log odds of $X$ as $u+\theta_y$, where $\theta_y=\log(Q_{1y}/Q_{0y})$ and $|\theta_y|\le |I|\log b_*$. Thus two scalar experiments also give $c=\theta_1-\theta_0$. The same procedure works in the reversed order. The gain concerns individual log ratios. Adding noise from a long list of separate ratios can still be costly.

## 2. Uniform unbiased estimate

For an unknown scalar $\theta$ in an interval of length at most $2L$, a draw at offset $w$ gives a fresh Bernoulli of log odds $\theta+w$. For $0<\eta\le1$, there is an unbiased read with variance at most $\eta^2$ and expected draw count
$$
                  O\big(\log(2+L)+\eta^{-2}\big).                 \tag{2}
$$
The pilot is shared only where the conditional means are exact.

**Pilot.** While the current interval has width $h>4$, take 397 draws with offset minus its midpoint. On a majority of ones keep the upper $5/8$ of the interval, otherwise the lower $5/8$. Let $z$ be the final midpoint. Then $E e^{2|\theta-z|}\le C$ uniformly. To see this, at the first erroneous exclusion the true parameter differs from the midpoint by at least $h/8$. The conditional probability of this error is bounded by
$$
        [2\sqrt{p(1-p)}]^{397}\le\cosh(h/16)^{-397}\le e^{-3h},
$$
where $p$ is the draw probability in the risky case. For the first bound apply the exponential moment of the signed Bernoulli sum at minus half the log odds. For the last, convexity and $\log\cosh(1/4)\ge\log(1+1/32)\ge1/33$ give $\log\cosh(h/16)\ge h/132$. All later midpoints remain inside the pre-error interval, so that $|\theta-z|\le h$ on this event. Sum $e^{-h}$ over the geometrically decreasing widths above four, a bounded sum in reverse order. With no exclusion the distance is at most two. The number of stages is $O(\log(2+L))$.

**Final read.** Set $w=-z$. In separate fresh sequences of draw probability $p$ wait for the first one and the first zero, with inclusive counts $K_1,K_0$. Put $H_j=\sum_{i=1}^j 1/i$ and $H_0=0$. Return
$$
                   z+H_{K_0-1}-H_{K_1-1}.
$$
For a geometric wait $K$ of success probability $a$,
$$
    EH_{K-1}=-\log a,\qquad
    \operatorname{Var}(H_{K-1})=\sum_{j\ge1}(1-a)^j/j^2\le2.
$$
The first follows by summing the tail. For the second sum the increments $2H_{j-1}/j+1/j^2$ of $H_j^2$ against $(1-a)^j$. The first series gives $\log^2 a$ by integrating $-2\log(1-t)/(1-t)$ from zero to $1-a$. This is the inverse binomial method of Bas van Opheusden, Luigi Acerbi and Wei Ji Ma, [Unbiased and efficient log-likelihood estimation with inverse binomial sampling](https://doi.org/10.1371/journal.pcbi.1008483). The two signs give conditional mean $z+\log(p/(1-p))=\theta$, conditional variance at most four and conditional expected draw count $2+e^{\theta-z}+e^{z-\theta}$. Average $\lceil4/\eta^2\rceil$ fresh final reads conditional on the one pilot to prove (2). Unconditionally their errors are uncorrelated because their conditional means are constant. No lower bound on $P_B$ of order one is used.

## 3. Price of independent replications

Here is a matching lower bound **only** for a hidden positive transfer queried through the two full bits at chosen fields. Allow adaptive queries, either pin and auxiliary randomness. Reveal neither the paths nor any separate data on the transfer. For $L\ge2$ and $0<\eta\le1/8$, worst-case expected queries for absolute accuracy $\eta$ with probability at least $3/4$ on $0\le\theta\le L$ are
$$
                      \Omega\big(\log(2+L)+\eta^{-2}\big).         \tag{3}
$$
Indeed choose a fixed integer $D>e^L$, let $\Pi$ project on the constant unit vector and take $T=\Pi+t(1-\Pi)$ for $0\le t<1$. This is positive semidefinite and entrywise strictly positive. Its purity $(1+(D-1)t^{2B})/(1+(D-1)t^B)^2$ varies continuously from one towards $1/D$, realizing the entire interval. The table in §1 applies.

With maximum expected count $n$ truncate at $\lceil8n\rceil$ queries. Success remains at least $5/8$ at each input. Fixing private randomness gives at most $4^{\lceil8n\rceil}$ transcripts with padding. On a uniform grid of spacing one each transcript succeeds on at most one grid point, proving the logarithmic cost for large $L$. For the second cost take two parameters separated by $4\eta$. The log normalizer of each answer has second derivative at most $1/4$ in $\theta$, the variance of the disagreement bit. Hence the one-answer relative entropy is at most $(4\eta)^2/8$ by Taylor, also for a pin. Summing conditional relative entropies up to the truncation gives this upper times the expected count, at most $n$. The successful estimates distinguish the alternatives with event probabilities differing by at least $1/4$. The binary relative entropy is then at least $2(1/4)^2$ by its second derivative in the first probability, which is at least four. Grouping outcomes by the event decreases entropy by the log-sum inequality. This proves (3).

For $r$ independent factors, each $\theta_i\in[0,2]$, suppose a query can access only **one** factor's bits. Estimating $\sum_i\theta_i$ costs $\Theta(r^2/\eta^2)$ such queries in worst-case expectation. For the lower repeat the two-alternative test with every parameter shifted from one by $4\eta/r$. For the upper use independent (2) at standard deviation $\eta/(2\sqrt r)$ per factor and add, then Chebyshev. With one pair of bits shared across **all** factors before weighting, the joint four weights are instead those of §1 with $\theta=\sum_i\theta_i$. Equation (2) costs $O(\log(2+r)+\eta^{-2})$ whole-system draws, each containing all $r$ factors. A common field applied to independent bits does not implement this experiment.

**Decision.** Keep the joint experiment as an exact diagnostic when global assignment draws are available. The lower applies to this observation model on hidden transfers only. It gives no lower on Wilson sampling complexity. The gapped and gapless heat values in TC113 §4 enter (1) without any change of scale. Resolving a finite log ratio does not prove the uniform short or late heat estimates there. [Exact finite controls](swaps113.py) and [output](SWAPS113.txt).
