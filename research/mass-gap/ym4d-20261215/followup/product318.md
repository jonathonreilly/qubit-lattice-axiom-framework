# PR318. Direct normalized heat from the Gram of two Wilson windows

31 December 2026 UTC. Working result with [finite controls](product318.py). Continue [CW318](window318.md), [UB318](unital318.md), [CR59 §3](critic59.md) and [CP314 (1)](sources314.md). The test uses a single pair of windows. An arbitrary product comparison is allowed for the upper, even one with singular factors. An ordinary Wilson marginal gives a constructive lower without estimating a Perron function. We do not establish the absolute physical inequality.

## 1. One ordinary input

Use CW318's four-dimensional pure Wilson SU(2) conventions, probability Haar, positive-face action, both spatial half weights and integrated temporal links. Write $\pi$ for the true stationary row law, $K$ for the Markov conjugate of $R=T/\|T\|$ acting on the full invariant space, $k_i$ for its lag-$i$ density relative to $\pi$, $Z_i=\operatorname{Tr}R^i$. On the logarithmic or faster coupling range $\beta\ge a\log m$, $a>0$, use the polynomial side growth, embedding and approximation parameters of UB318, with inverse spacing $m$ and $\epsilon=m^{-2M}$ for any fixed $M>0$.

Take **one** ordinary circle of even period $b$ at side $s$, with the two opposite windows of fixed radius $w$ from UB318. Call their law $P$. Take the whole real gauge-invariant polynomial span on the two windows with the per-link degree $C\beta$ of that proof, increasing $C,w$ as needed. Let $V_-$ be the product of the two original [PC317](positive317.md) sub-Markov operations restricted to the two sets of central links. Write $h=V_-1$. For any comparison probability $Q$ on the two records use the block of [UB318 (5)](unital318.md),
$$
 C(Q)=\max_{X=X^\top}
 \left\{ c_h^\top X c_h\ \middle|\
       \begin{pmatrix}G_P&X\\X&G_Q\end{pmatrix}\succeq0\right\}.
$$
The $G$ are raw second moments and $c_h$ is the coefficient column. For the one-window marginal $\mu_p$ of an ordinary period-$p$ circle let $C_p=C(\mu_p\otimes\mu_p)$, $p\ge b$ even. In particular **$C_b$ uses only the moments of the original pair**. In a product basis the comparison Gram is the tensor square of its one-window Gram. Local gauges at disjoint windows act independently, so the tensor span is full by separate averaging. Factorization uses independent copies in the product moment.

For $u=b/2-2w$, integer $1\le r<u-w$ and $j=b-6w-2r$,
$$
 \boxed{\quad
 \frac{(1-\epsilon)^2}{\sqrt{Z_b}\,Z_p\,Z_j^{3w/r}}
       \le C_p\le \sup_{\alpha,\eta} C(\alpha\otimes\eta)
       \le\frac1{\sqrt{Z_b}} .\quad}                                    \tag{1}
$$
The supremum is over arbitrary probabilities on single windows. For that supremum the lower holds with $Z_p$ omitted and $3w/r$ replaced by $2w/r$. All periods use the same side and coupling. The optimization for any **fixed** reference is a semidefinite program. We do not assume joint convexity in the two factors.

## 2. Arbitrary references and the cost of shared labels

Average $Q$ over the gauges separately. Its Gram is unchanged. The formula in UB318 (5) integrating the quadratic minimum holds also for singular comparison Grams, since $G_P>0$ in a basis and a zero eigenvalue of the other scaled matrix gives zero in both formulas. Write $P_0$ for the central pair law and $Q'=QV_-$ for the subprobability pushed onto the central pair. In each quadratic minimum use $F=V_- f$ for the measurable central minimizer of
$$
                     P_0(f^2)+tQ'((1-f)^2).
$$
Use densities against $P_0+Q'$ including singular parts, setting $f$ to zero on the common null set. The minimizer can be chosen gauge invariant and bounded by one by averaging. Equivalently approximate the minimizer by continuous readings in the second norm of the sum law, then gauge average. The positive maps act pointwise on such readings by finite filling, with polynomial output by LC317 §4. Jensen with unused mass at zero and $PV_-\le P_0$ give
$$
                  C(Q)\le \operatorname{Aff}(P_0,Q').                  \tag{2}
$$
In particular no column inequality is needed under $Q$ itself. If preferred, first prove the product bound for smooth strictly positive laws, then approximate arbitrary factors weakly by such laws using the compact group. The geometric mean formula is continuous in the second Gram even at zero.

For $Q=\alpha\otimes\eta$, $Q'$ is still a product of subprobabilities. The square roots of the densities of their absolutely continuous parts against $\pi$ have second norms at most one. Call them $f,g$. Since $P_0$ has density $k_{b/2}^2/Z_b$, (2) is bounded by
$$
           \langle f,K^{b/2}g\rangle/\sqrt{Z_b}\le 1/\sqrt{Z_b}.
$$
This proves the upper for **every** product, with no Perron data needed to propose one.

More generally let $Q=\sum_i a_i\alpha_i\otimes\eta_i$ with probability weights. The square root of a sum gives
$$
 C(Q)\le \frac{\sum_i\sqrt{a_i}}{\sqrt{Z_b}} .                          \tag{3}
$$
For a tail of total mass $\xi$ one may instead omit those labels in the sum and add $\sqrt{\xi}$ outside the fraction by Cauchy. Thus the heat inferred from a lower on $C(Q)$ pays at most the square of the retained sum of roots in the numerator, and uses the square of the margin over $\sqrt\xi$ in the denominator. Under $q$ independent repetitions of the *measured* pair, use all joint polynomials in the corresponding product spans and $h^{\otimes q}$. For a product between the two **groups**, arbitrary within either group, the upper becomes $Z_b^{-q/2}$ by the norm of the tensor power. One common latent label across groups costs $\sum_i\sqrt{a_i}$ once. Redrawing it independently in each pair costs $(\sum_i\sqrt{a_i})^q$. This is an upper on the certificate for the specified comparison. A good comparison with only one shared label across all repetitions has to be constructed.

The price is real. On $N$ uniform states take the symmetric transfer $\Pi+\lambda(I-\Pi)$ as $\lambda\uparrow1$, $\Pi$ the uniform projection. With all functions and identity maps the pair law approaches the uniform diagonal, $Z_b\to N$. The uniform mixture over $N$ deterministic equal-state references attains limiting affinity one. A product gives at most $N^{-1/2}$. On Wilson itself $Q=P$ gives $C(P)=E_P h^2\ge(1-\epsilon)^2$ also for the two-window variant at the early lags $2w<d\le c\sqrt\beta$, $\min(s,b)\ge Cd$ of CP314 where every product fails exponentially. Indeed at those lags apply (2) and Cauchy on the first pin to bound the squared affinity by CP314 (1) for the second factor, normalizing a nonzero subprobability first. This tests precisely the change from independent to jointly selected data.

## 3. Lower without observing the stationary law

For a product of two stationary open windows $\sigma$ or of two ordinary $\mu_p$ windows, all central updates have the same local Wilson specification even after the normalized geometric tilt $\sqrt{P Q}/\mathcal A(P,Q)$, $\mathcal A$ denoting affinity. The differences lie only on the end rows. The lower in UB318 (6) therefore gives $C(Q)\ge(1-\epsilon)^2\mathcal A(P,Q)$.

Against $\sigma^{\otimes2}$ the density of $P$ is $k_u(x_+,y_-)k_u(y_+,x_-)/Z_b$. Reverse the direction of the second window. In two-row notation put $F(x_1,x_2)=\sqrt{k_u(x_1,x_2)}$ and $I_i=\int k_i\log k_i\,d\pi^2$. With $S=K^{2w}$,
$$
 \sqrt{Z_b}\,\mathcal A(P,\sigma^{\otimes2})
                  =\langle F,S^{\otimes2}F\rangle .
$$
The argument of CW318 now uses an **open stationary path** at times $0,w,u,u+w$, with the rows $X_1,Y_1,X_2,Y_2$ in that order. Both $X$ and $Y$ have density $F^2$. Given $Y$ draw a fresh $X'$ with the conditional law of $X$. Against the reference with the same $X$ but independent lag-$w$ moves on each row at each step, the two likelihood ratios are
$$
       \frac{k_{u-w}(Y_1,X_2)}{k_u(X_1,X_2)},\qquad
       \frac{k_{u-w}(Y_1,X'_2)}{k_u(Y_1,Y_2)} .
$$
Thus for any bounded $D>0$ bounded away from zero, Jensen under the redraw law $\mathcal B$ with test $F(X')D(X,X')/F(X)$ gives
$$
 \log\int F(x) F(x') D(x,x')\,\pi^2(dx)\, S^{\otimes2}(x,dx')
      \ge -2(I_{u-w}-I_u)+ E_{\mathcal B}\log D(X,X').               \tag{4}
$$
As in CW318 §3, $I_i-I_{i+1}$ is nonnegative, and $I_{i-1}+I_{i+1}-2I_i$ is conditional mutual information on this stationary chain. Use the same ratios there with the final return kernel removed. Jensen gives $I_i\le\log\int k_i^2\,d\pi^2=\log Z_{2i}$. Hence $\Delta=I_{u-w}-I_u\le(w/r)\log Z_j$. This proves the stationary lower by $D=1$.

For the ordinary choice set $d=p/2-w$, so $d\ge u+w$. The density of a single $\mu_p$ window against $\sigma$ is $k_{2d}(x_-,x_+)/Z_p$. The left integral in (4) now equals $\sqrt{Z_b} Z_p\,\mathcal A(P,\mu_p^{\otimes2})$ with $D(X,X')=\prod_{i=1}^2\sqrt{k_{2d}(X_i,X'_i)}$. One cannot simply replace an off-diagonal connector by one. Instead in the convolution
$$
 k_{2d}(X_i,X'_i)=\int k_d(X_i,z)k_d(X'_i,z)\,\pi(dz)
$$
apply Jensen to its logarithm drawing $z$ by the transition of lag $d-w$ from $Y_i$, independently given the recorded variables. Divide by the density of this draw. Under $\mathcal B$ both $(X_i,Y_i)$ and $(X'_i,Y_i)$ are stationary pairs at lag $w$. Consequently
$$
 E_{\mathcal B}\log k_{2d}(X_i,X'_i)
      \ge 2I_d-I_{d-w}\ge-\Delta
$$
by nonnegativity and convex decrease of $I$. Each half contributes this same lower with coefficient $1/2$. Equation (4) proves (1).

**Independent reference search.** A single finite semidefinite program also approximates the product supremum to a multiplicative factor $1+\xi$ for any $\xi>0$. In a Haar orthonormal basis on one window take a finite operator-norm $\xi$-net $B_i$ in the compact convex hull of point moment matrices. Use actual representatives in the hull. A fine record grid and a mesh of probability weights suffice by continuity and compactness. Put $D_i=(B_i+\xi I)/(1+\xi)$, still realized by probabilities. Each possible Gram obeys $B\preceq(1+\xi)D_i$ for some $i$. Thus the best grid product is within the claimed factor by tensor order, monotonicity in the comparison Gram and square-root homogeneity of the block objective. To take the maximum use nonnegative weights $\lambda_{ij}$ summing to one and separate symmetric blocks with diagonal entries $\lambda_{ij}G_P,\lambda_{ij}D_i\otimes D_j$. Sum their objectives. Each nonzero-weight block rescales to a valid comparison. Pooling the bottom blocks would instead permit any correlated distribution in the fine mesh limit. No efficient size bound or numerical stability is claimed.

## 4. Discrimination

At $p=b$, (1) gives
$$
 \tfrac12\log Z_b\le -\log C_b
 \le (\tfrac32+3w/r)\log Z_j-2\log(1-\epsilon).
$$
Thus the [GA30.5](activation30.md#limits-and-discrimination) upper on log heat at $j$ transfers to a log test on a single ordinary law at $b$, and that test implies the heat upper at $b$. For polynomial sides and $b/m\sim C_*\log(s/m)$, $s/m\to\infty$, take $r=\lfloor\sqrt b\rfloor$. Both times have the same leading scale. With the supremum in (1) the upper coefficient becomes $1/2+2w/r$. A sufficiently long ordinary reference at fixed cutoff and side also removes the extra log heat term, with no uniform bound on how long it takes.

At $s=2b$, $b/m\to B>0$, it suffices to exhibit **one** product and a symmetric feasible block with $c_h^\top Xc_h\ge .79^{1/4}$. Then $Z_b\le1/\sqrt{.79}$ and the ordinary seed holds on the inputs of [SD311](drift311.md). On [UD311](unique311.md) this supplies large-side heat and the stated stationary uniqueness consequence. For the centered norm the rate gives $\|R^{a+k}f\|\le e^{-ck/b}\|R^a f\|$ at every integer wait $a$ and increment $k$ on all larger cubes. Use stationary time, then spatial limit at fixed cutoff, then positive-delay centered Grams on a total interacting match containing the constants. Use strong continuity to remove the initial positive delay last. The required block and the total match are open.

An isolated two-state transfer with vanishing physical excitation energy gives $Z_b\to2$ even if its stationary mass tends to zero arbitrarily fast. For ratio $e^{-1/m}$ the stationary product with all functions reaches the limit $1/\sqrt{1+e^{-B}}$ at fixed width by (4). The full finite sign alphabet admits identity replacement. For the six independent real massless oscillators at the compact aspect of PS317, the best product at the centers has affinity $(1-e^{-\pi})^3<.79^{1/4}$. The bound follows by the actual normalized kernel norm as in (2). In compactified coordinates the increasing full polynomial spans converge to the same central affinity for each fixed product by bounded approximation in the sum law and the integrable upper $\min(1,t)$ in UB318 (5). In fact the bound on the limiting supremum over products follows by compactness on the closed cube. For any sequence take weakly convergent marginal subsequences, dominate by each fixed smaller span, and use continuity of UB318 (5) there, then polynomial density for the limiting product. Mass on the new boundary cannot add overlap. At growing physical side the massless heat also fails GA30.5. The logarithmic test alone still permits an extra zero-energy sector.

**Decision.** Use $C_b$ first. It uses one measured pair, preserves honest independence of the two product factors, and rules out even the best adaptively chosen product at the early Wilson lags. Aim for the compact feasible block above. A comparison passing on a sparse span needs a separate estimate on the omitted mixed terms. The early obstruction rules out proofs independent of the separation.

## 5. An easier block can be strictly weaker

There is a shortcut allowing signed one-window linear functionals $a_1,a_2$, each taking one to one, with no moment extension problem. With $b_0=a_1\otimes a_2$ in dual coordinates, if $G_P\succeq\alpha b_0 b_0^\top$ for some $\alpha>0$, then
$$
                              Z_b\le(1+\epsilon)/\alpha.                \tag{5}
$$
Use UB318's **unital** map $V$, enlarging the degree constant as there. Represent each functional on the finite span by a signed polynomial density against Haar using its invertible raw Gram. Push their product through $V$ to a signed product measure $R'$ on central pairs of total mass one. Average the two gauges independently. For every continuous $f$, average it first over those gauges, apply the Gram inequality to its image under $V$ and then use Jensen and UB318 (2). This gives
$$
    \alpha |R'(f)|^2\le(1+\epsilon)P_0(f^2).
$$
Thus $R'$ has density of squared norm $D'\le(1+\epsilon)/\alpha$ by Hilbert duality and continuous testing. Put $N=|R'|(1)\ge1$. Hölder gives $N^3\le D'\mathcal A(P_0,|R'|)^2\le D'N/Z_b$ using the product argument of (2) on $|R'|/N$. This proves (5). Fixing one functional makes the remaining test a convex quadratic minimization with one scalar equality.

This stronger hypothesis already fails for a simple positive transfer. On two signs let $P$ have diagonal entries $.4$ and off-diagonals $.1$. It is the ordinary opposite pair for the matrix with entries $\sqrt{P_{ij}}$, a positive definite matrix with positive Markov roots after top normalization. With all functions, identity replacement and uniform product reference, the geometric mean objective is $\sqrt{.9}>.79^{1/4}$. For any signed product with biases $x,y$ the least possible inverse margin in (5) is
$$
   \min_{x,y}\{25(1+x^2)(1+y^2)-60xy\}/16=3/2.
$$
Indeed this is the squared product density against $P$, and $x^2+y^2\ge2|xy|$ gives the minimum at $x=y=\sqrt{.2}$. Thus $\alpha\le2/3$ cannot supply the required $\sqrt{.79}$ even with zero error. Avoid assuming a rank-one witness for a feasible full block.

## 6. Source transfer and cost

Continue the separate [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. These are targeted source readings. No arithmetic conjecture or result is a hypothesis here.

* [OpenAI, Euclidean geometry, introduction 68–121](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L68-L121) distinguishes a shared index from independent wires and tests direct sums on two cuts. [Arithmetic tensor geometry, 458–519](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L458-L519) selects an identity block by squared error and expands a surviving minor by divisible rows. In (3) one common index costs its sum of square roots only once. Selecting just one good block of the Wilson Gram would miss directions in UB318 (5). The distribution need not be integral and carries no divisibility bound.
* [Adelic comparison, 588–678](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L588-L678) takes the outer blocks as inner seeds and groups the direct-sum words by counts, using common maps within each pattern. [Simultaneous comparison, 916–1011](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L916-L1011) uses two placements of the same contraction and the same normalized entries before halving an off-diagonal weight. In (4) the two placements keep the same $Y$ and a stationary triple with the same lag costs in both directions. Moving the extra connector into the comparison costs one further $\Delta$. In the finite product search the distinct blocks must stay separate. Pooling them invalidates the estimate already on early Wilson data.
* [OpenAI, Dedekind zeta argument, 6065–6159](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6065-L6159) chooses a clause after lowering and a facet before lowering, then uses one near-optimal sector across the selected places. In (2) the minimizer may change with $t$ but the same pushed product controls all the minima. Optimizing a different comparison separately inside each minimum would lose this argument. No product formula is available for these real norms.
* Separately [Levent Alpöge, original outline, pp. 1 and 4, items 8–10, 12, 14–16](https://alpo.ge/remark.pdf#page=4) describes iterated definite unitary theta lifts of square-root depth, multiplicity, norm and divisibility costs, and a common Bessel period for averaging over Hecke characters. Raising the trial of (4) to $q$ independent copies costs $2q\Delta$ before the reference change, at most $3q\Delta$ after it apart from the normalizations. At $q\asymp\sqrt b$ the per-copy cost is unchanged. For a fresh full trial this requires $q$ independent paths and $q$ conditionally independent redraws of pairs, with $q$ independent records per marginal for an independent reference experiment. No arithmetic division, theta lift or independence from reusing a path follows.
* For the distinct December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), the Lean readings use the unofficial Deicyde mirror at e4d4ff2f without archive comparison or replay. [M56340, 191–255](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L191-L255) checks common prime and scale restrictions and sums the logarithmic charges before the indexed bound. [M62381, 131–180](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L131-L180) uses positive power slack below a half to absorb logarithms. [M98999, 1–131](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L1-L131) uses nonnegative shares of total at most one, $0<\delta\le1/2$, and separates the tail above $Z\ge X^2$ from displacing the endpoint. In (3) a discarded tail costs its square-root mass, which can swamp a small affinity. This prevents discarding rare data on absolute error grounds. It does not furnish a tail estimate.

The matrix entries are exact expectations. Independent empirical estimates of selected entries confer no uniform accuracy on the objective, especially near a small Gram eigenvalue. No sampling rate for a relative certificate follows here. The checks concern finite reversible models and the cost of labels. Same-family arguments only.
