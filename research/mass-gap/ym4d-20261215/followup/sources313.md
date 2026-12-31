# Replication at fixed endpoints for AH313

31 December 2026 UTC. Continue [the OpenAI record](reading-openai.md), [the separate Alpöge record](reading-alpoge.md) and [PC312's source tests](sources312.md). Targeted readings. No arithmetic implication for the physics is assumed.

## A sufficient test from repeated conditional assignments

In [AH313](holes313.md) draw two independent outer rows $x,y$ with the period-$b$ diagonal law. Given both, use independent midpoint laws
$$
 B_x(z)=T^{b/2}(x,z)^2/T^b(x,x),\qquad B_y(w)=T^{b/2}(y,w)^2/T^b(y,y)
$$
relative to Haar. Accept with probability
$$
 U=\frac{2\sqrt{AB}}{A+B},\qquad A=B_x(z)B_y(w),\quad B=B_x(w)B_y(z).
$$
The two unknown diagonal factors cancel. Symmetrizing in $z,w$ gives
$$
 E(U\mid x,y)=\int\sqrt{AB}=c(x,y)^2.
$$
This is [L29 §1](lift29.md) with the two initial rows **kept**. Use fresh conditional midpoints and coins $j$ times at just those pins. With $P_j$ the unconditional probability of all rejections,
$$
 P_j=E(1-c^2)^j,\qquad H_{1/\sqrt j}\le P_j .                         \tag{1}
$$
Indeed $1-(1-c^2)^j\le\min(1,jc^2)\le\sqrt j\,c$. Thus one fixed $j$ with
$$
 P_j\le \frac{2\sqrt j}{(1+\sqrt j)^2}-\epsilon
$$
suffices for AH313 (1) and, with its aspect cost (5), for the compact test. At $j=1$ this asks for purity over one half. Larger $j$ can use a much smaller one-shot success probability. For example take the reset comparison of AH313 with constant off-diagonal $c=1/3$ and $j=16$. Then $P_j\le(8/9)^{16}<.16<8/25$ while the one-shot success tends to $1/9$. If one redraws both pins each time one instead gets $(1-E c^2)^j$. With a collapsing balanced bit this tends to $2^{-j}$ while $P_j\to1/2$ for every fixed $j$. This false test already accepts at $j=4$.

There is a closer one-sided test at **any** $\tau$. For $j$ such trials let $X$ be the proportion of acceptances. Then
$$
 H_\tau\le E(1-\sqrt X/\tau)_+\le H_\tau+1/(\tau\sqrt j).            \tag{2}
$$
Use convexity for the first bound. Given $p=c^2>0$,
$E|\sqrt X-\sqrt p|\le E|X-p|/\sqrt p\le 1/\sqrt j$, and $p=0$ is immediate. In particular $j\ge 4/(\tau^2\epsilon^2)$ pays at most half a margin $\epsilon$. Each outer read in (1) or (2) costs two independent initial rows, $2j$ conditional midpoint draws and $j$ assignments evaluating four half-period kernels apiece. For additive tolerance $u>0$ and failure probability $\delta$, $\lceil1/(4\delta u^2)\rceil$ independent outer reads suffice by the variance bound. This does not bound the cost of exact conditional draws or marginalized kernels. Choosing $j$ on those same data would need simultaneous error control.

On [PC312 (2)](positive312.md), assume $b/2$ is above the list's slab width and every true kernel at $b/2$ is replaced with log error at most $\xi=e^{-12x_{\rm PC}}$. Under **true samples**, $\log(A/B)$ changes by at most $8\xi$. The derivative in that variable of $U=1/\cosh(\log(A/B)/2)$ has absolute value at most $1/2$, so either statistic changes in expectation by at most $4j\xi$, by coupling the coins. The stored data still require their exterior evaluations. Alternatively using PC312 at $b$ for all three entries of $c$ costs $2\xi$ in log. The soft statistic changes by at most $2\xi$, being 1-Lipschitz in $\log c$. Tilting both independent outer rows by the estimated diagonal costs at most $e^{4\xi}-1$ more in expectation. Thus a single positive short rule suffices with $o(1)$ error at fixed aspect under the estimates there. An average taken separately inside each label cannot bound (1).

**Actual Wilson obstruction to using a microscopic assignment.** If both conditional midpoint draws are replaced by whole bridges and only the two closing rows are reassigned, this changes the statistic. For the unprojected temporal-gauge pair [JC254 (1)](join254.md) gives affinity at most $e^{CN}(1+\beta/4)^{-3(V-1)/2}$ between the two full closing laws. In particular even an exact decision on those closings has vanishing common probability on the stated scaling. The comparison of the projected and unprojected heats there does not transfer the assignment affinity. The open estimate concerns the **marginalized** Wilson kernels in (1), with $b/m$ fixed and $s/b=2q$ from AH313. A sum over many characters of one fixed pair supplies neither independent draws nor that bound.

## Primary steps behind the transfer attempt

The OpenAI [Euclidean introduction 68–138](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L68-L138) distinguishes copies of one bit from independent wires, and charges the tag of alternative wirings. In (1) both endpoints are shared, with fresh midpoint pairs on the remaining legs. Permitting a different endpoint pair for each leg fails on the collapsing sign. The [arithmetic estimate 456–530](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L456-L530) preserves an identity subblock by controlling the kernel of its perturbation, then compares a surviving minor to its divisibility. Here $c$ is a normalized Gram and the relevant perturbation in AH313 (4) is measured on the **two sign parts of one vector**. The rank and divisibility tests alone cannot separate even the reset examples at different rates. Clearing a common denominator changes all minor sizes and leaves $c$ unchanged.

The [adelic argument 560–675](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L560-L675) coarsens prescribed seed groups and chooses the inner accuracy after charging the fixed outer maps. In (2) the conditional trial count fixes the needed kernel precision, and all trials must respect the endpoint group. The [simultaneous comparison 926–1011](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L926-L1011) uses two bounds for normalized entries with nonnegative coefficients to halve an off-diagonal coefficient. In AH313 one may select a sign with small $L$ in (3), but if both $L$ are large, (4) must keep the subtracted intersection of the same two weights. Charging them separately as positive terms can exceed the available mass. The [Dedekind proof 6065–6187](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6065-L6187) allows a clause to change after lowering, uses a facet from before lowering, adds fresh rows and keeps the same near-optimal sector across the product comparison. Here the witness eigenfunction and pins must stay fixed through their respective comparisons. These choices borrow a method of accounting. They do not produce compatible arithmetic norms for Wilson fields.

Separately, [Levent Alpöge's original outline, p. 4 items 8–10, 12, 14–16](https://alpo.ge/remark.pdf#page=4) charges norms and levels against divisibility for square-root-depth theta lifts of definite unitary groups, describes a common Bessel period through seesaw, and proposes further averaging across characters. No lift, divisibility or integral structure is available here. At depth $j=\lceil\sqrt b\rceil$ the sufficient bound in (1) is of order $b^{-1/4}$. Obtaining $o(b^{-1/4})$ additive error by the elementary variance estimate takes super-$\sqrt b$ many independent outer trials and super-$b$ total assignments at fixed failure probability. Moreover $\tau$ then shrinks and the guaranteed rate in AH313 (1) deteriorates. Use fixed $j$ for that implication.

For the separate December Alpöge–Anonymous–Claude work consult the [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). The readings below use the unofficial Deicyde mirror at e4d4ff2f, without archive comparison or Lean replay. [M40988 1–55](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L55) separates the finite-set and truncated quartic-integral bounds. [M29208 35–81](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L35-L81) assigns zero outside the admissible primes. [M56340 192–254](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L192-L254) charges a common per-index log bound $k$ times. [M62381 140–190](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L140-L190) absorbs a logarithmic factor using $1/2-\delta>0$, and [M98999 80–158](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L80-L158) uses positivity on a subset, bounding the truncation and displacement separately. In (2) the binomial displacement and the error in the conditional kernel must both be charged. Truncating the entire low-overlap tail at zero without payment can discard the whole limiting sign.
