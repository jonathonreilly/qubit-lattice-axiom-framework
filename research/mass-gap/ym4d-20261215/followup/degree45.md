# DG45. What survives the simultaneous degree average on Wilson replicas

17 December 2026 UTC. Lead45, OpenAI GPT-6.3 Astra max. Working argument, with the return test probed by tkcheck45. This is a further reading beyond [TK45 §5](tensor45.md). The calculation distinguishes a one-slot average from an upper bound on the heat of all slots.

## 1. Source and missing hypotheses

In the [OpenAI simultaneous comparison text](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8691-L8726) at d8a83e95, the varying-radius theorem requires fresh independent inputs, positive integer exponents, increasing positive $C^1$ radius shares adding to the radius and a window dominating the prescribed profile on the weighted sectors. The relevant steps in that file are as follows.

* [9060–9215](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9060-L9215) fix the mesh first. At a power index $q_i$ only the common minimum of $\lfloor q_i/a_i\rfloor$ copies of the monomial can use the reduced score. The substitution at the floor uses integrality after division by the common precision element. Total degrees alone can have disjoint supports.
* [9332–9481](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9332-L9481) require simultaneous invariance after arbitrary invertible leg maps and a separate span of **all** matrix units at bounded valuation cost. The midpoint comparison uses half row weights, convexity of the Gauss value and a squared singular-value cost. Near the constrained infimum the conjugated isometries have small cost. Conjugating an extreme matrix unit after the spanning step then controls the spread around the determinant mean. [9593–9630](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9593-L9630) use divided differences and a digit placement with a root of the prime to reduce valuation losses in that spanning calculation.
* [9633–9778](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9633-L9778) average a diagonal determinant over a product basis. The weak compositions are uniform there. The copies limit precedes the rear-square and precision limits at fixed rescaling, with geometric domination, then comes the rescaling limit before mesh refinement. The exponent in the supply cancels one factor in the radial exposure. That cancellation has no automatic probabilistic counterpart.

Permuting ordinary Wilson replicas of a common transfer preserves the diagonal evolution. In a degree-one slot register these permutation matrices all preserve the constant line, as does every linear combination. They cannot produce a single matrix unit for two or more slots. More generally any linear span of intertwiners commuting with the actual evolution preserves every energy subspace. A matrix unit from the vacuum to an excitation violates this. There is no supplied valued-field action, denominator estimate or invariance under arbitrary mixing of Wilson links. We therefore test the **actual composition average** as an auxiliary randomization. No determinant inequality, arithmetic theorem or truth claim about number theory is needed.

## 2. Matching the powers at a fixed cutoff

Use [SX45 §1](six45.md), ordinary pure isotropic Wilson SU(2), half trace, Haar probability, even spatial side, stationary time first and physical $R$ at the true Perron normalization. At this cutoff let $l\ge1$ be a tick in lattice steps and $\sigma=al$. Fix a finite number of inputs with integer costs $c_i\ge1$ and supplies $d_i$ across $k$ slots. Independently for each input draw a uniform weak composition $(q_{ij})_{j=1}^k$ of $d_i$. Keep that total fixed. Set $M_j=\min_i\lfloor q_{ij}/c_i\rfloor$. For $k\ge2$ and any nonnegative integers $h_j$,
$$
 \Pr(\forall j,\ M_j\ge h_j)=
 \prod_i\frac{\binom{d_i-c_i\sum_j h_j+k-1}{k-1}}{\binom{d_i+k-1}{k-1}},       \tag{1}
$$
taking zero if a residual degree is negative. Subtract the required degrees and count. In each ratio the successive factors for deleting units are $(d_i-v)/(d_i+k-1-v)$ for $v$ starting at zero. They decrease. Hence two different slots have joint upper tails at most the product of their tails.

With $d_i/k\to D_i\in(0,\infty)$ at **fixed cutoff** and $k\to\infty$, a single $M_j$ tends in distribution to a geometric variable on nonnegative integers of mean
$$
 \mu=\left[\prod_i(1+1/D_i)^{c_i}-1\right]^{-1}
 \ \le\ \left(\sum_i c_i/D_i\right)^{-1}
 \ \le\ \frac{\sum_i D_i}{(\sum_i\sqrt{c_i})^2}.                       \tag{2}
$$
The same factor bound gives a uniform geometric tail for large $k$, and both inequalities follow by expansion and Cauchy. Proportional supplies $D_i\propto\sqrt{c_i}$ approach equality in relative terms as the common scale goes to infinity. Two equal supplies with costs one give $D^2/(1+2D)$. Making them identical random variables instead gives $D$. Freshness matters even with the same marginals.

For deterministic real $w\ge0$ and $\|g\|\le1$ consider the one-slot return
$$
  f(M_j)=\langle g,e^{-wH}R^{l(1+M_j)}g\rangle .
$$
It is decreasing, in $[0,1]$. Expanding each decrease as a positive coefficient times an upper-tail indicator subtracted from the value at zero shows by (1) that distinct slot covariances are nonpositive. Thus their mean has variance at most $1/(4k)$ despite conditioning on all the totals. A bounded real read in $[-1,1]$ of the corresponding correlations, using genuinely independent Wilson realizations in different slots given the times, has variance of its mean at most $1/k$ by total covariance. For example at integer lattice waits one may use products of bounded slice functions. This costs $k$ independent fields and at most $l(k+\min_i\lfloor d_i/c_i\rfloor)$ total propagation steps apart from the waits. Repeating a field need not preserve the variance bound. At a common period $l$ a product of the independent replicas pays $k\log Z_l$ in log heat.

Summing the geometric series in one slot gives the positive operator
$$
 Q=R^l[I+\mu(I-R^l)]^{-1},\qquad
 q(x)=\frac{e^{-\sigma x}}{1+\mu(1-e^{-\sigma x})}.                    \tag{3}
$$
Equation (3) is the limit of the expected single-slot operator. Bounded spectral functions suffice, and at fixed cutoff the positive heat at $l$ dominates the trace. It would be invalid to take the geometric product law on **all** $k$ slots before taking this limit. With one input, cost one and transfer eigenvalue $0<z<1$ per tick, the product is exactly $z^{k+d_1}$. Its $k$th root tends to $z^{1+D_1}$, strictly smaller than $z/(1+D_1(1-z))$ by strict convexity. The error in replacing the product can therefore be exponential in the replica count.

## 3. What is detected and what diverges

Under the short bound $A=o(L)$ in SX45, let $T=L/A$ and $B_*=\sigma(1+\mu)$. For any fixed $0<e<1/C_*$ and **simultaneously over all** $w\ge0$,
$$
 \left|\langle g,e^{-wH}Qg\rangle-\int_{[0,e]}e^{-wx}\,d\nu_g(x)\right|
 \lesssim \max(1,B_*/T) T^{-1/4}(\log T)^{5/2}+q(e).                   \tag{4}
$$
Indeed $1-q(x)\le\min(B_*x,1)$, and above $e$ use monotonicity. For example take unit physical tick $\sigma\to1$ and $\mu\to\infty$ with $\mu=o(T^{5/4}/\log^{5/2}T)$, obtainable by choosing supplies in (2) separately at each cutoff. This detects surviving zero mass on the tested vectors even when the $n/2$ error in SX45 (7) need not vanish. It still requires a bound on the undifferenced return itself. The right side of (4) is absolute, with the wait weight retained on the low band.

For the heat of the same operator there is a severe obstruction. Without the forced tick, $[I+\mu(I-R^l)]^{-1}\succeq I/(1+\mu)$ has infinite neutral trace. Already the characters of one contractible plaquette give infinitely many independent gauge- and flat-invariant functions at fixed positive coupling, by full support. With the tick,
$$
             \operatorname{Tr}\Pi_0 Q \ \ge\ Z_l^0/(1+\mu).             \tag{5}
$$
This is the zero-extra-tick contribution. On the actual MC35 positive crossing of [VH45](visible45.md), for $l=2u$ with $\sigma\sim C_*\log L$, $C_*|\log\zeta|<3$, every $\mu$ bounded by a power of $L$ still gives divergence faster than any power of $L$ in (5). Indeed VH45 gives $\log Z_l^0\ge L^{\min(1,3-C_*|\log\zeta|)+o(1)}$ on its inputs. Even conditioning all slots to have a common long **mean** cannot substitute for removing the short histories. For a target $\operatorname{Tr}\Pi_0 Q<2$, (5) alone requires $\mu>Z_l^0/2-1$ and (2) charges the resulting supply.

A static hidden factor returns one, a massless first oscillator has $q(2\pi/L)\to1$ at bounded physical tick and mean, while a fixed gap $\Delta>0$ gives $q(x)\le q(\Delta)<1$ for $x\ge\Delta$. After increasing $\mu$ the test concerns a different physical interval. The massless Bose heat violates the short premise independently. A bound on a determinant average cannot be substituted for excluding the slowest surviving direction. The next useful step is to control the stationary long return at intermediate periods allowed by (4) under only the sublinear short assumption, with a total nontrivial match. [Finite checks](degree45.py) examine the conditional covariances, budget, product counterexample, permutation span and heat floor. See [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md) and TK45. No independent verification or empirical constraint.
