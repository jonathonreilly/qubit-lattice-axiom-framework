# EX81. Exponential tails for the information lost on a whole cube

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [RA81 (5)](ratio81.md), [TS73 (1)](seam73.md), [UP80 (2)](posterior80.md), [NS75 (1)](noise75.md) and [GF80 (2)](frames80.md). No independent check.

## 1. The actual and independent exterior experiments

Fix a finite positive coupling. Use the isotropic Wilson law and spatial cube of [SP81](splice81.md) with $V=L^3$, $B=C\beta L^2$. Let $\rho$ be the density of $x$ from the stationary infinite state $\xi$. Use two experiments.

* Draw $x,b$ jointly on this row in $\xi$, with $b$ the **entire** spatial complement. Use $p_b$ from $\xi$.
* Draw $x$ in $\xi$ but attach an **independent** $b$ with exterior law $\mu$ in a possibly different stationary state $\eta$ at that coupling. Use $p_b$ from $\eta$.

Here $p_b$ is the conditional density in the indicated state. In both experiments set
$$
                  J_b(x)=\log(p_b(x)/\rho(x)).
$$
In the first experiment $J_b(x)$ is the erasure information log ratio of (737). The sign of its mean is reversed in the second experiment.

From $x$ obtain $x'$ independently of the rest given $x$, by any one of the following changes on a prescribed set of $n$ links in the cube.

1. Independent hidden replacement by fresh Haar with probability $q\le1/2$ per link. Set $w=n(e^{12\beta}-1)^2 q^2$.
2. Independent heat of duration $t$, $2\beta t\le c_*$ as in NS75. Set $w=n\beta^2 t^2$.
3. Deterministic left rotations with the rim condition of [MV81](motion81.md). Set $w=(\beta+\beta^2)\sum_i|\theta_i|^4$.

Then in either experiment, with absolute constants,
$$
           \boxed{\quad E\exp(c|J_b(x')-J_b(x)|)
                              \le 2 e^{C(B+w)} .\quad}           \tag{1}
$$
This also controls the change of the log ratio between the **actual** and a different, independently attached, conditional density, by coupling the two tests on the same $x,x'$ and subtracting. There is no transfer trace or restriction involving a late lag in (1).

In the first experiment write $\mu_x$ for the actual posterior of $b$ given $x$ in $\xi$. Let $Y=x'$, or for replacements take $Y$ to consist of the unreplaced entries and the list of erased positions. Write $\mu^Y$ for the **actual** posterior given the observation. In these cases
$$
 \boxed{\quad E\exp\left(c'\left|\log\frac{d\mu_x}{d\mu^Y}(b)\right|\right)
                          \le C e^{C(B+w)} .\quad}                \tag{2}
$$
Thus the erasure information is stable against random loss on an extensive set at small fixed replacement probability. For example with all links eligible and fixed $\beta,\epsilon>0$, the probability that the magnitude in (2) exceeds $\epsilon qV$ is at most $\exp(-c''\epsilon q V)$ for each sufficiently small **fixed** $q>0$ and then all sufficiently large $L$. This tests the information in the whole initial exterior. [PL75](plane75.md) treats the mean loss for remote planes in the spatial and late-time limits.

## 2. One true transition

We first bound the increase and decrease separately across time. Let $y$ be the next spatial cube in the same sample of $\xi$. In the first case let $a$ be the exterior on that next plane. In the second case set $a=b$, keeping the independently drawn exterior **frozen**. We claim
$$
        E\exp\left(\pm\frac{J_b(x)-J_a(y)}2\right)\le e^{CB}.       \tag{3}
$$

For the actual pair the joint measure is bounded by
$$
      e^B f_b(x) f_a(y) P(x,y)\,dx\,dy\,\mu_\xi(db) M(b,da)
$$
by UP80 (2) for $\xi$, with $f_b=\sqrt{p_b}$ and $\mu_\xi$ the exterior law there. The operator $M$ is a contraction on $L^2(\mu_\xi)$. For the plus sign the exponential cancels $f_a(y)$ and supplies an additional $f_b(x)$. After integrating $y,a$ the upper bound is therefore
$$
        e^B E_{\xi}\left[
           \frac{P\sqrt\rho(x)}{\sqrt{\rho(x)}}\, (M1)(b)
                      \right].
$$
Each factor has second moment at most one in its own marginal by contraction. Apply Cauchy without an independence assumption. Reflection gives the other sign. In fact this argument works over $j$ steps with $jB$ in place of $B$ by composition.

For the frozen exterior, TS73 (1) for $\xi$ bounds the pair on $x,y$ by $e^{CB}\sqrt{\rho(x)\rho(y)}P(x,y)$. The plus sign leaves
$$
                 e^{CB}\int \rho(y)\, E_{\mu}
                                \frac{(P f_b)(y)}{f_b(y)}\,dy .
$$
Here $f_b$ comes from $\eta$. Use RA81 (5) at each $y$. This proves (3) in both experiments, again with the same extension to any lag.

## 3. Displace just one end

Keep $y,a$ fixed in each sample. For the first two changes, the density of the changed record $(x',b,y,a)$ relative to the old one has second moment at most $e^{C w}$. Use NS75 at exponent two on the original law of $\xi$ and project, adjoining the independent exterior unchanged in the second experiment. This projection includes no replacement flags. In the third experiment one can randomize the directions in (1) and in the displaced version of (3) by the independent vertex frames of MV81. The gauge changes preserve the two densities separately and leave both exterior records unchanged. Use GF80 at exponent two followed by projection. In this case the second moment assertion refers to the **mixture**. Equivalence on the original finite set of changed links suffices for all evaluations of densities.

By Cauchy the exponential in (3) with $x'$ substituted for $x$ and exponent halved now has mean at most $e^{C(B+w)}$. Subtract the two signed increments using the common $J_a(y)$ and apply Cauchy under the coupling. Summing the two signs gives (1), for instance with $c=1/8$.

## 4. A recalculated posterior

In the first experiment, $d\mu_x/d\mu_\xi(b)=\exp J_b(x)$. All these densities are bounded above and away from zero at fixed size. For disclosed holes, complete the observation $Y$ using independent fresh Haar at the holes to produce $x'$. The posterior of $b$ given $Y,x'$ is still $\mu^Y$, and this holds trivially for $Y=x'$ as well. Consequently
$$
 E\left[\frac{d\mu_{x'}}{d\mu^Y}(b)\ \middle|\ Y,x'\right]=1,
 \qquad E\left[\frac{d\mu^Y}{d\mu_x}(b)\ \middle|\ x,Y,x'\right]=1 .
$$
The second equality uses independence of the channel randomness given $x$. For the positive power of the ratio in (2) split it at $\mu_{x'}$, use (1), the first equality and Cauchy. For the negative power use the second equality. This proves (2). In particular, conditional Jensen bounds the same positive exponential moment for $D(\mu_x\Vert\mu^Y)$ under the experiment on $x,Y$.

The proof uses the actual posterior on the left of this last divergence. In the independent experiment (1) evaluates a change at a draw from the exterior **marginal**. Exchanging that marginal with a recalculated posterior in (2)'s conditioning argument would lose the first equality. Also the cost for repeated hidden replacements uses their cumulative probability. These estimates do not control successive information losses at the same quadratic price after a positive density has already been erased.
