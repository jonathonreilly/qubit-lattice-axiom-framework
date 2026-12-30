# RC287. The cost of sharing a Wilson circle in the quarter-period test

30 December 2026 UTC. Working estimate for the true Wilson reference orientation in [FM287](vacuum287.md), using [CP142 §6](period142.md) and the [SH287 threshold](signed287.md). [Exact checks](sources287.py). No empirical input.

## 1. One common label and two independent completions

Use even $t$, $n=4t$, isotropic pure SU(2) with normalized Haar and the same $\beta>0$ at all three periods. Include both spatial half actions, time links and gauge projection. Write $K_b$ for the **raw** $t/2$ transfer in magnetic background $b\in I$, projected even on the fixed $i$-flip, and $F=\sum_b\mathrm{Tr}\,K_b^2=4C_t$. A root $X=(b,u,v)$ has joint density $K_b(u,v)^2/F$ against counting measure and two Haar rows. Each fresh root draws its own background. Put $P=\sum_b(\mathrm{Tr}\,K_b^2/F)^2\in[1/4,1]$.

Take two independent roots $X,Y$. Set $U=0$ for unequal backgrounds. For equal backgrounds use the crossed to direct ratio
$$
 U=w/l=\frac{K_b(u,v')K_b(u',v)}{K_b(u,v)K_b(u',v')}.
$$
These kernels are pointwise strictly positive, including the even projection. This step would need correction on zero support. Integrating the second root gives
$$
 E(U\mid X)=\frac{K_b^3(u,v)}{F K_b(u,v)},\qquad
 E(U^2\mid X)=\frac{K_b^2(u,u)K_b^2(v,v)}{F K_b(u,v)^2}
$$
with operator powers. In particular $EU^2=P$. Let $S=C_{2t}/C_t^2$, $Q=C_{3t}/C_t^3$, and $g(X)=4E(U\mid X)$. Integration of the first identity and of its square gives
$$
     Eg=S,\qquad Eg^2=16\sum_b\mathrm{Tr}\,K_b^6/F^3=Q,\qquad
     V=\mathrm{Var}(g)=Q-S^2.                                         \tag{1}
$$
Two fresh completions at a common root thus have covariance $V$ for score $4U$. This includes the background cost even with exact conditional integration.

## 2. A lower on how much survives conditioning

Use $Z_j=C_{jt}/\lambda_n^{jt}$ and $1+x=Z_1$. The normalized levels lie in $[0,1]$, so $1\le Z_4\le Z_3\le Z_2$ by cube interchange. In particular $Q\le S/(1+x)\le S$. By FM287 (4), $Z_2\le1+2x^2$ for $0\le x\le4/25$. Throughout this range
$$
 \frac{x(1-4x-4x^3)}{(1+x)^4}\ \le V\le S(1-S)\le 2x.               \tag{2}
$$
For the lower use $Z_3\ge1$ in (1). For the last upper use $S\ge(1+x)^{-2}$. The lower exceeds $.18x$ for positive $x$ in range. Also $1-S$ lies between $(2x-x^2)/(1+x)^2$ and $2x$. Thus the ideal conditional mean fluctuates on the square-root scale of the heat deficit, even in the passing regime. Repeated crossing at one root cannot average away this component. Conversely $V$ small alone is useless. With the four identical positive two-state blocks in CP142 §6 and quarter-period retention $y$, one has
$$
      S=(1+y^2)/(1+y)^2,\qquad V=y(1-y)^2/(1+y)^4 .
$$
Both $y\downarrow0$ and $y\uparrow1$ give vanishing variance. In the second case a slow direction survives with arbitrarily small stationary weight, and $S\to1/2$. A fixed $y=1/8$ passes SH287. The even massless control fails the threshold as in SH287 §5. The lower in (2) uses the fourth-power structure of the Wilson cube and is local to its indicated range.

## 3. Independent roots versus independent assignments

There is an exact implementation without evaluating the kernels. For each agreeing pair repeat the CP142 conditional assignment, holding all four rows and the background fixed, until the first direct assignment. Let $N$ count preceding crosses and put $N=0$ for mismatches. Conditional on both roots, $EN=U$ and $EN^2=U+2U^2$ by the geometric series. Use independent fresh assignment randomness per pair. Thus $H=4N$ has mean $S$ and variance
$$
              B=4S+32P-S^2 .
$$
This is unbounded, so the bounded-score tail estimate does not apply. With $J_*=12\beta t n^3$, one accepted root costs at most $e^{J_*}$ expected Haar proposals and each assignment at most that many, uniformly at the held data by the minimum Wilson weight. Per pair the expected number of assignments, counting mismatches as zero, is $P+S/4\le5/4$.

On $D$ independent roots take $L$ pair trials, allowing repetition of an unordered pair of distinct roots. For deterministic weights $a_e$ summing to one, aggregate repeated weights as $A_{ij}$ and let $d_i=\sum_{j\ne i}A_{ij}$. Then
$$
 \operatorname{Var}\sum_e a_e H_e
 = V\sum_i d_i^2 + (16P-S^2-2V)\sum_{i<j} A_{ij}^2
                         +(4S+16P)\sum_e a_e^2 .                     \tag{3}
$$
Indeed split $4U-S$ into $g(X)-S$, $g(Y)-S$ and a remainder with zero mean conditional on either root. The remainders for distinct unordered pairs are orthogonal even if they share a root. The fresh geometric noise is conditionally centered and independent. This also proves nonnegativity of each coefficient. Uniform weights on the complete graph give $4V/D+2(B-2V)/(D(D-1))$ with $L=\binom D2$.

It follows that for relative root mean square error at most $\rho$ on the deficit $1-S$, with $0<\rho<1$ fixed and $x\downarrow0$, this class needs at least order $1/x$ roots and $1/x^2$ trials by (2), $\sum d_i=2$ and Cauchy. The complete graph with $D=\lceil C_\rho/x\rceil$ attains both orders. The expected total proposal upper is $e^{J_*}(D+5L/4)$. This is a cost calculation at given scale, with no assertion that $x$ is known, tends to zero, or gives a practical sampler. It is specific to these linear averages. In particular it does not lower-bound costs for arbitrary bounded crossing estimators or analytic proofs. At fixed absolute accuracy the bounded independent CP142 trial remains preferable unless obtaining roots dominates.

## 4. Source checks and decision

Follow-up to [the tensor reading](reading-openai.md), [the lifting reading](reading-alpoge.md) and [CP142 §8](period142.md). Targeted inspections only.

* OpenAI, [Euclidean 47–105](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L47-L105) distinguishes a common bit on three sites from independent edge bits, with no additional geometric price for an intermediate copy on a segment. [Arithmetic 6991–7060](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7060) treats the abelian subgroup support tensor. Cut rank is the product of the two projection sizes divided by subgroup size. These support comparisons do not price the probability of an accepted root or its projection variance.
* [Adelic 391–456](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L391-L456) bounds the local functional by geometry plus a local norm term and compares the weighted sum of expected differences with zero for one nonzero number-field tensor. [Simultaneous 992–1060](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L992-L1060) makes a common choice across scales before monotone convergence for first-order loss and uses integral data and valuation control. We have no compatible arithmetic model and norm or elementary-divisor control for these real Wilson kernels. [Dedekind 5810–5950](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5810-L5950) fixes sensor data, uses near-optimal sectors and identifies the coefficient with a binomial times a power. Raising the intercept rewards the normalized exponent. The degree bound uses separation of the two facets near zero and the dummy contribution. Vandermonde charges multiplicity across copies. Here one must retain which pairs share a root before averaging. Charging only the number of assignments misses precisely the first term of (3).
* Separately, Levent Alpöge's [original outline](https://alpo.ge/remark.pdf), pp. 1 and 4, items 8–10, 12, 14–16, proposes multiplicity from iterated definite unitary theta lifts with order $\sqrt X$ rungs. The common Bessel period by seesaw still entails level, norm, divisibility and Hecke averaging conditions. Our common circle gives no independence of its extensions after removing the conditioning. Formula (3) prices that dependence without any lifting assumption.
* For the December Alpöge–Anonymous–Claude release see the [source inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the unofficial mirror, [M40988](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L33) distinguishes the all-finite-set and selected-cutoff prime budgets. [M29208](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L1-L75) defines the shares and scaled comparison. Continuing the earlier [M56340 reading through the end](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L331-L374), the proof weights individual bounds by nonnegative shares, then drops shares at most one in the two log budgets bounded by $2T$ and $2\ell+2$ before applying a further scale comparison. Scale, discriminant and auxiliary bounds are still inputs. We neither compared the mirror with the archive nor replayed Lean. No number-theory conclusion is used.

**Decision.** Retire independent-amplification claims for the shared-root odds average. Keep the bounded score with independent circles for the actual fixed margin $S\ge657/841$. The missing step is a lower on its mean under the full two-circle law along interacting running. Neither small conditioned variance nor any number of repeated assignments at one root supplies that step. The opposite-completion problem [OF287](critic287flag.md) is a separate route retaining the unrestricted ordinary sector.
