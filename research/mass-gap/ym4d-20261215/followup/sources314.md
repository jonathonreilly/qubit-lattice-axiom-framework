# CP314. Permuting many conditional Wilson samples at an early row

31 December 2026 UTC. Working extension of [ES314 §§2–4](short314.md) with [finite controls](sources314.py). This tests common-copy and independent-copy constructions on a fully integrated Wilson row. Continue the separate [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) source records. No inference about the validity of either number-theory proof, and no number-theory hypothesis in the Wilson argument.

## 1. Even a common comparison law cannot follow these pins

Use all the finite-circle assumptions and normalizations in ES314, including $1\le d\le a\sqrt\beta$, $\min(s,b)\ge Cd$. Write $\eta=\min(1,C\exp[-c(s/d)^3])$ with adjusted absolute constants. With $A_y$ the event that the recorded row is close to pin $y$ in that proof,
$$
       \int B_y(A_y^c)\,d\nu(y)\le\eta/4,\qquad
       \sup_z\int 1_{A_y}(z)\,d\nu(y)\le\eta/4
$$
when the untruncated exponential is below one. We use only the trivial affinity bound otherwise. Thus for **every probability law** $Q$ on a row,
$$
 \int \operatorname{Aff}(Q,B_y)^2\,d\nu(y)\le\eta.                   \tag{1}
$$
Split the defining integral on $A_y$ and its complement, then square to get $2Q(A_y)+2B_y(A_y^c)$. This allows a prescribed exceptional pin by taking $Q=B_x$, uniformly in $x$. It does not allow both pins to be chosen adaptively. In particular the true mutual information of the two circle rows is at least $-\log\eta$, by Jensen applied to relative entropy against $Q=\nu$, then to (1). In stationary time this yields $\log Z_{2d}\ge-\log\eta$ by the transition density square of [HD210b §2](density210b.md). This last short heat scale alone is not an improvement over [FT175i](finite175i.md) on its domain.

Let $h_y=\sqrt{B_y}$ in row Haar space. Give each pin $j\ge1$ **conditionally independent** row draws. Use one common $j$ throughout and put
$$
 D_j=\int |h_y^{\otimes j}\rangle\langle h_y^{\otimes j}|\,d\nu(y).
$$
These positive trace-class operators have trace one. Equation (1) gives $\|D_1\|\le\eta$ by testing a unit $g$ with $Q=|g|^2 dz$. For arbitrary $j$, $D_j\le D_1\otimes I$ since each remaining factor is an orthogonal projection. Thus **all** $\|D_j\|\le\eta$, including on entangled tests. Fresh pins at every draw would give $D_1^{\otimes j}$ and an upper $\eta^j$. That exponent is unavailable from (1) alone. For $N$ uniform labels with identical deterministic observation of the pin, $\|D_j\|=1/N$ for every $j$. Mixing a positive reset of vanishing weight approximates this at fixed $N,j$.

## 2. Sum all reassignments before selecting one

Draw $k$ independent pins from $\nu$, each with the $j$ conditional rows. A permutation $\sigma$ reassigns the **whole group** of $j$ draws per pin. Let $p$ be the faithful joint law, $p_\sigma$ its reassignment. Writing $n(\sigma)$ for the number of cycles including fixed points, direct integration gives
$$
 \operatorname{Aff}(p,p_\sigma)=
          \prod_{\text{cycles }C}\operatorname{Tr}D_j^{|C|}
             \ \le\ \eta^{k-n(\sigma)}.                              \tag{2}
$$
Each pin integration contracts the two copies of the same vector on that cycle. Holding one pin fixed changes its cycle factor to
$\langle h_y^{\otimes j},D_j^{|C|-1}h_y^{\otimes j}\rangle$
with precisely the same upper, also for a fixed point. Thus an arbitrary density change on **one** pin costs nothing in (2). A tilt by $(f(y_1)-f(y_2))^2/2$ as in ES314 costs at most a factor two by domination. The same conclusion applies to stationary survivor tilts at all waits.

Under faithful sampling the probability that **any** nonidentity reassignment ties or beats the true likelihood is at most
$$
 2\left[\prod_{i=0}^{k-1}(1+i\eta)-1\right]
 \le 2\big[\exp(k(k-1)\eta/2)-1\big] .                                \tag{3}
$$
Indeed use the square-root likelihood ratio to bound each event by its affinity. To sum the bounds insert a new label as a singleton or after any existing label. The second choice costs $\eta$ per insertion. This accounts for all permutations, including a selection made after viewing the fields. More generally twice the expected sum of these square-root ratios is bounded by four times the bracket, so the conditional assignment coins $2r/(1+r^2)$ with $r=\sqrt{p_\sigma/p}$ obey the same union estimate with the enlarged constant. Additional independent whole experiments cost another union factor per experiment. Reusing the same conditional rows does not provide independent trials.

The data requirement is $k$ independent outer draws and $jk$ conditional samples, with $jk^2$ density evaluations for a full table. Counting the permutations is not the cost of evaluating a marginalized density. Even at $j=\lceil\sqrt b\rceil$, for $k^2\eta\to0$ this procedure still exposes the original assignment with high probability. At $\beta\asymp\log m$, $s,b\asymp m$, $d\le a\sqrt\beta$, polynomially many pins and trials cannot give a constant probability of a competitive alternative. This concerns the early rows even when attached to a larger record. If a data-dependent choice of an exchange is made on a larger record, apply the same affinity union bound there, since each fixed exchange has the early marginal.

**Countertest.** At the actual midpoint $d=b/2$, $D_1=R^b/Z_b$ by composition, so the cycle factor there is $Z_{b|C|}/Z_b^{|C|}$. For a product with one balanced bit of vanishing physical rate, this bit contributes $2^{1-|C|}$ in the limit for each fixed cycle. A bit of positive physical rate contributes a factor tending to one as $b/m$ grows after refinement. In contrast both pass the early separation control in ES314 §4. The early estimate cannot be extrapolated to decide the physical comparison. The next actual target is a **lower** on the true marginalized two-cycle at period $b/m\to B>0$, spatial side $2b$, or [GR314](gram314.md) with its larger aspect. No gap or matched construction follows.

## 3. Which primary steps were tested

The OpenAI readings use the original source tree at d8a83e95, without a reconstruction.

* The [Euclidean introduction, 68–138](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L68-L138) distinguishes a copied label from independent wires and charges a direct-sum tag for alternatives. Here the conditional replicas form **one group** at the pin. The group contributes one cycle contraction in (2). Instead of charging all $k!$ alternatives at the worst cost, (3) keeps the exact cycle count.
* [Arithmetic tensor geometry, 456–530](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L456-L530) chooses an identity block with small relative Frobenius error, then compares the order of a surviving minor with a divisibility bound for dyadic and integral errors. ES314 (2) splits derivative slots before taking the square. Its gain comes from matching a common direct slot, with $L^2$ possible repeated occurrences paid by the square of $1/L$. No integral minor property holds by that argument. Multiplying every Wilson kernel by one scalar would cancel from $B_x$.
* The [adelic comparison, 560–675](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L560-L675) prescribes seed groups and chooses the accuracy of the inner maps after the cost of the outer ones. The [simultaneous comparison, 926–1011](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L926-L1011) uses two wirings at normalized entries with nonnegative averaging weights, reducing an off-diagonal coefficient before taking a common limit. In (2) the same grouping must survive all cycles. By contrast in GR314 (3) both sign-square estimates hold at one and the same law, so either may be used on each disjoint square. There is no number field or compatible family of local heights in this Wilson argument.
* The [Dedekind application, 6065–6187](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6065-L6187) chooses a minimizing clause after lowering and an active facet before lowering, with fresh auxiliary rows while keeping the original near-optimal sector. The subsequent binomial estimate separately charges the multiplicity. Here the chosen alternative can change with the data, while the tilted survivor and the common pin law stay fixed. Equation (3) pays this change before optimizing.

Separately, [Levent Alpöge, original outline pp. 1 and 4, items 8–10, 12, 14–16](https://alpo.ge/remark.pdf#page=4), describes square-root-depth iterated theta lifts of definite unitary groups, costs in norms and levels, divisibility, a common Bessel period by seesaw and averaging across characters. We have no theta lift or corresponding divisibility. The Wilson calculations test two concrete multiplicities. A power $L\asymp\sqrt r$ of the **same** rectangle in ES314 reduces its amplitude to $1/L$ while preserving its first response, paying $rL^2/\beta$ in the higher derivatives and $L\sqrt{r/\beta}$ in displacement. Independent samples at the same pin in (2) pay $j$ draws but need not earn $j$ exponents. Neither use identifies the Wilson period with the Bessel period.

For the distinct December Alpöge–Anonymous–Claude release, the [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report, ExtendedRiemannHypothesisProvedB](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) describe the archive and target. The following source readings use the unofficial Deicyde mirror at e4d4ff2f. No comparison against the archive or independent Lean replay. Four end lines in [the prior reading](sources313.md) exceeded the lengths of their mirror files. The corrected ranges below come from reading the whole files for those modules.

* [M40988, 1–33](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L33) distinguishes the finite-prime-set and truncated quartic profile inequalities. [M29208, 1–75](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L1-L75) defines nonnegative shares, displaced and exact endpoints and the zero value outside the allowed Frobenius condition.
* [M56340, 191–255](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L191-L255) bounds a sum of $k$ logarithmic charges by a common bound times $k$ before using the size hypotheses. [M62381, 131–180](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L131-L180) pays the power of a logarithm against $x^{1/2-\delta}$. In (3) the competing cost is $2\log k$ against the exponent of $\eta$, with no gain just for sharing a pin.
* [M98999, 1–131](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L1-L131) uses nonnegativity, total share at most one, $0<\delta\le1/2$ and the displaced estimate. It handles the omitted tail at $Z\ge X^2$ separately from moving $x'$ to $X=qx$. Its two error budgets are bounded respectively by $12\log(4)x^{-\delta}$ and $24\log(4)x^{-\delta}$. These hypotheses do not provide any truncation control on low Wilson overlaps. In (1) both the fixed-target probability and the missed true pairs have to be paid.

**Decision.** Stop adding alternative wirings to an early retained row at subexponential sample size. The same calculation at the genuine midpoint calls for a lower on long-arc mixing. An unresolved requirement there is conditional mixing under the true diagonal pin law, even for a sign of vanishing stationary mass.
