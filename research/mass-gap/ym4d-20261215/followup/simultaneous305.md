# SA305. Simultaneous conditional predictions at every reveal

31 December 2026 UTC. Working argument using [PP305 (1)](pins305.md) and [finite controls](simultaneous305.py). No empirical input or independent verification. The bound counts a fixed source space once and lets its worst direction change after each prefix.

## 1. A cost independent of the number of reveals

Use PP305's true stationary four-dimensional pure isotropic Wilson SU(2) law, both spatial halves, probability Haar, integrated time links and actual Perron divisor. At $M/m\to A>0$, $\beta\asymp\log m$, $s\ge2M$, take the source $X$ on any $k\le m^{1/2-\alpha}$ prescribed row links, $0<\alpha<1/2$. Allow **any** prior $\pi$ on their values using the same conditional Wilson continuation from each pin. In particular prescribe any earlier portion or tilt by any normalized square on this source. Write $Y$ for the opposite dense box record of PP305 (1), or its option of separated traces. The only input here is
$$
               H^2(P_x,\nu)\le\epsilon\quad\text{for every }x,
$$
where $P_x$ is the actual law of $Y$ given $x$ and $\nu$ the unpinned law. For a dense cube of side $\ell$ take $\epsilon=C(\ell^5\beta^{-1/2}+\ell^9/\beta)$, and for $K$ separated traces take $C K\beta^{-6/5}$.

Let $F_1,\ldots,F_p$ be **any** centered real orthonormal functions of $X$ in this prior. Reveal $Y$ by any finite increasing filtration $\mathcal Y_i$ from trivial to full. At the prefix $\mathcal Y_i$ take the largest conditional correlation $c_i$ between a linear combination of the $F_j$ and the next observation, centered and normalized in the actual conditional laws. Coefficients and the new observation test may be chosen separately at every prefix. Give zero variance directions zero correlation. There is a first bad prefix $\sigma$ for which
$$
 \boxed{\quad
    \Pr(\sigma<\infty)\le16(p+1)\epsilon,\qquad
    E\sum_{i<\sigma} c_i^2\le 32p\epsilon .
 \quad}                                                          \tag{1}
$$
Only indices with an actual next reveal enter the sum. Thus even its maximum is controlled in probability when $p\epsilon\to0$. For a source with $p+1$ atoms this includes **all** source directions at all histories with no minimum atom probability.

## 2. Proof

Write $\mu=\int P_x\,\pi(dx)$ and $L(x,y)=\sqrt{dP_x/d\mu(y)}$. Positive Wilson densities ensure equivalence on the common support. By convexity and triangle inequality, $H^2(P_x,\mu)\le4\epsilon$. Set $G=(1,F_1,\ldots,F_p)$ and
$$
      Z(y)=\int |G(x)|^2 (L(x,y)-1)^2\,\pi(dx).
$$
Then $E_\mu Z\le4(p+1)\epsilon$. Stop at the first $E_\mu[Z\mid\mathcal Y_i]>1/4$. The first inequality of (1) follows by summing on disjoint stopping events. At every earlier history the analogous integral for
$L_i=(E_\mu[L^2\mid\mathcal Y_i])^{1/2}$ is at most $1/4$ by the reverse triangle inequality on the conditional fiber. The posterior is $L_i^2\,d\pi$. For every coefficient vector $a$ simultaneously,
$$
         \|L_i(a\cdot G)\|_{L^2(\pi)}
           \ge \|a\cdot G\|_{L^2(\pi)}-|a|/2=|a|/2 .
$$
Minimize over the constant coefficient to find $\operatorname{Cov}(F\mid\mathcal Y_i)\ge I/4$. This controls the normalization even when the minimizing direction depends on all previous observations.

Put $M_i=E[F\mid\mathcal Y_i]$. By projection and the conditional covariance lower,
$$
             c_i^2\le4 E[|M_{i+1}-M_i|^2\mid\mathcal Y_i]
                   \qquad (i<\sigma).
$$
For each $F_j$ and any centered unit $h(Y)$, square-root Cauchy gives
$$
   \left|\int h\,d(P_x-\nu)\right|^2
          \le2\epsilon(P_x h^2+\nu h^2).
$$
To avoid an uncontrolled $\nu h^2$, use **two independent pins** $x,x'$ of prior $\pi$ instead, subtracting the two forecasts. Their squared Hellinger distance is at most $4\epsilon$. Averaging the squared differences and dividing by two gives $\operatorname{Var}_\pi(P_X h)\le8\epsilon$. The displayed reference comparison need only be used on bounded tests. Duality now bounds $E|E[F_j\mid Y]|^2$ by $8\epsilon$. Sum the orthogonal martingale increments to get (1).

## 3. What replication buys

A single squared error is charged through all placements. Independent copies of the whole experiment with product prior and common error bound have product affinities, hence cost at most $t\epsilon$ for $t$ copies. The additive centered space of $p$ orthonormal tests per copy has dimension $tp$ so naive application costs order $t^2p\epsilon$. For arbitrary interleaved **coordinatewise** reveals in a fixed order, posteriors factor. A different copy cannot contribute to the next prediction and one may stop each separately, paying at most $16t(p+1)\epsilon$ for any failure and $32tp\epsilon$ in squared correlations before the first failure. Sharing a hidden source changes this argument. If instead one repeats a conditionally independent observation $t$ times at the same $x$, use $P_x^{\otimes t}$ and $\nu^{\otimes t}$, still costing at most $t\epsilon$ but on the original source space. This is a new experiment, not extra independent information on one path.

For a fixed $x$, the affinity error against $\nu$ can be sampled from the equal mixture of $P_x,\nu$ if their normalized densities are evaluable. The score $2(\sqrt p-\sqrt q)^2/(p+q)$ lies in $[0,2]$, with mean $H^2$ and variance at most $2H^2$. At the stated upper, $\lceil2\epsilon/(\eta a^2)\rceil$ independent mixture samples suffice for absolute tolerance $a$ and failure probability $\eta$ by Chebyshev. This neither evaluates the conditional densities nor certifies a supremum over $x$. Drawing the same unsigned source twice in a product of conditional expectations adds its conditional variance for equal tests.

The square sum is weaker than an angular sum. A parity sign shared only at the last reveal of a full row is invisible on every proper subset. Its retention can be $e^{-AM_0}$ with fixed $M_0>0$ or $e^{-2\pi M/s}\to1$ when $s/m\to\infty$. The latter fails uniform physical loss but passes every such partial comparison. Likewise tensoring with an extra slow sign leaves the pinned law on $Y$ unchanged. These comparisons are outside the Wilson class.

## 4. Source tests and decision

Used the saved [OpenAI reading](reading-openai.md), [Alpöge reading](reading-alpoge.md) and [CA304](channels304.md). The following are targeted primary readings and scope checks, with no audit or reliance on a number-theoretic conclusion.

* OpenAI's [Euclidean introduction 70–124](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L70-L124) distinguishes a single shared label from independent edge indices and demonstrates the direct-sum failure of averaged log ranks. Here one source space is shared by all prefixes. [Arithmetic geometry 2031–2121](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2031-L2121) assumes a modular spectral flat in the two-error theorem. The wire proof repeats each prescribed test to force vanishing individual distance losses, with a common set of probes for finitely many bounds. In (1) the common tests include the constant before any normalization. Repeating the physical law would instead incur §3's expense.
* [Adelic geometry 455–526](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L455-L526) outlines randomizing lifts of matrix entries at other embeddings and tracing separately selected approximants. [Simultaneous comparison 948–1021](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L948-L1021) uses opposite alternative entries to halve the off-diagonal coefficient after a size limit at each step, then uses common scaling to compare losses. Here summing one posterior square-root error before minimizing controls the quadratic form in all directions. The height, arithmetic divisibility and flat hypotheses are unavailable. The [Dedekind application 6070–6142](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6070-L6142) chooses the minimizing clause after lowering and its maximizing facet before lowering, and keeps a single characteristic-zero sector. In §2 the source space must be chosen first. A different *direction* may be selected after conditioning. Taking a supremum over new spaces at that step is unjustified.
* Separately reopened [Levent Alpöge's original note](https://alpo.ge/remark.pdf), p. 3 footnote 4 and p. 4 items 8–10, 12, 14–16. Its outline associates multiplicity to iterated theta lifts on totally definite unitary groups at square-root length. A common Bessel period via seesaw and additional averaging over characters require norm, level and divisibility controls. A common observable here gives the orthogonal increment sum in (1), without a free multiplicity gain.
* For the distinct December Alpöge–Anonymous–Claude project see the [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Lean readings used the **unofficial Deicyde mirror**, without tarball comparison or replay. [M40988](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L34) defines the fourth-power cutoff and its primitive. Its normalized profile in CA304 §4 is a positive mixture on a common experiment. [M62381 70–124](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L70-L124) squeezes a second scale after square-root rounding and uses Frobenius shares in $[0,1]$. [M71675 42–104](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L42-L104) imposes simultaneous size, independence and modular requirements. Averaging any deterministic bounded nonnegative weights at most one on the squared increments in (1) preserves that bound. It cannot recover the omitted final parity reveal.

**Decision.** Keep (1) for all prefixes of a single opposite box. It removes the dimension of the observing history and its number of reveals from the price at the expense of a fixed source space. Next test the true reciprocal matrix of CA304 on the source side after conditioning to remove $p$, retaining its conditional singular tail on the same histories. In particular obtain a cost tending to zero for the whole current-link space on this asymmetric strip, before trying to pay for all strips. Neither full RC304 loss nor GA30.5 follows. Nontrivial total matching, the unselected vacuum and the general-group question remain open.
