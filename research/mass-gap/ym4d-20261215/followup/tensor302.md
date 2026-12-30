# TH302. Recovering the ordinary Wilson heat from one list of short circles

30 December 2026 UTC. Working argument using [BK301 §§1–2](krylov301.md) and [IP292 §§1–2](pins292.md). [Rational checks](tensor302.py). Same lineage, no independent verification.

## 1. The heat and the slowest loss together

On ordinary isotropic four-dimensional pure SU(2) Wilson theory at finite periodic spatial side $s\ge4$ and $0<\beta<\infty$, use probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, both spatial half actions and integrated time links. Write $T$ for the positive invariant transfer with simple positive vacuum, $R=T/\|T\|$, $Z_t=\operatorname{Tr}R^t$ and $\rho$ for the largest centered eigenratio. Take even $B\ge2$, integer $M\ge2B$, real $q=M/B$ and $H\ge z=Z_B$. For $0<\delta\le1/4$, $0<\eta<1$ choose integers
$$
 d\ge\sqrt{q/\delta},\qquad
 r\ge 20 H^{q/(q-1)}/(\eta\delta).
$$
Take $r$ independent rows $X_i$ with density $T^B(x,x)/\operatorname{Tr}T^B$ against Haar, one per independent ordinary circle. On their common list form the two matrices at $0\le k,l\le d$
$$
 G_{ik,jl}=T^{(1+k+l)B}(X_i,X_j),\qquad
 D_{ik,jl}=T^{(2+k+l)B}(X_i,X_j).
$$
Order the generalized values of $D$ against $G$ on Gram support and divide by the largest to obtain $1=b_0\ge b_1\ge\cdots$, padding by zeros. Put $Y=\sum b_i^q$. With probability at least $1-\eta$,
$$
 \boxed{\quad (1-\delta)^2 Z_M\le Y\le Z_M/(1-\delta),\qquad
 |b_1^q-\rho^M|\le\delta .\quad}                               \tag{1}
$$
Only $O(r^2(d+1))$ distinct pinned slab integrals of width at most $(2d+2)B$ are read. Exact draws, integrations and matrix arithmetic are assumed. Repeated powers of one pin supply no further independent rows. No prescribed probe overlap is needed.

The use of all spectral thresholds together extends the two directions of BK301 to heat. At fixed tolerance and confidence this removes from the sufficient size in [IP292 (2)](pins292.md) the $\log(2r)$ and $q$ prefactors and the extra exponent from controlling an operator error before summation. Here a generalized eigenproblem is used. The fastest possible computation of the heat is a separate question.

## 2. Simultaneous thresholds

Set $A=R^B$, with positive eigenvalues $a_i$ decreasing from one, eigenvectors $\phi_i$. The unit columns $v_x=R^{B/2}(\cdot,x)/\sqrt{R^B(x,x)}$ satisfy $E[v_xv_x^*]=A/z$ by gluing. Let
$$
 S=(z/r)\sum_i v_{X_i}v_{X_i}^*,\qquad
 e_j=\|S\phi_j/a_j-\phi_j\|^2,\qquad E e_j=(z/a_j-1)/r .
$$
The last equality uses independence and idempotence of each unit projector. Write $\theta_i$ for the Ritz eigenvalues of $A$ in $W=\operatorname{span}\{A^kv_{X_i}:0\le k\le d\}$. The unnormalized columns $T^{B/2+kB}(\cdot,X_i)$ span this same space, with Gram $G$ and $T^B$ insertion $D$. Hence $b_i=\theta_i/\theta_0$. In particular $0\le\theta_i\le a_i$ by min-max. These are proof coordinates. Their unknown scalings are absent from the read.

For $0<t\le1$ write $E_t$ for the span of $a_j\ge t$ and $n_a(t)$ for its dimension. On this finite space use $U\phi_j=S\phi_j/a_j$. Let $F(x)=U_{2d}(\sqrt x)/(2d+1)$, where $U_n$ is the Chebyshev polynomial of the second kind. This is a degree-$d$ polynomial, $F\ge1$ on $[1,\infty)$ and $(1-x)F(x)^2\le(2d+1)^{-2}$ on $[0,1]$ by the hyperbolic sine and sine formulas. This time the transfer inserted in $D$ advances $B$ steps, so the extra factor $x$ of BK301 (2) is unnecessary.

Intersect the right singular subspaces on which $U-I$ has norm at most $1/2$ and
$$
      (1-A/t)_+^{1/2}F(A/t)(U-I)
$$
has norm at most $\sqrt{\delta/q}/2$. By summing squared singular values the codimension is at most
$$
 4\left(1+\frac{q}{\delta(2d+1)^2}\right)\|U-I\|_{\rm HS}^2
 \le5\sum_{a_j\ge t} e_j .
$$
For a unit vector $u$ left over, $w=F(A/t)Uu\in W$ has norm at least $1/2$ from its component in $E_t$. Also $\langle w,(1-A/t)w\rangle\le\delta/(4q)$ since the positive part vanishes on $E_t$. The map is injective there and the Rayleigh quotient is at least $t(1-\delta/q)$. Thus for every threshold on this very same sample,
$$
 n_\theta(t(1-\delta/q))\ge n_a(t)-5\sum_{a_j\ge t}e_j.
$$
The good input subspace can vary with $t$. The output space $W$ does not. Integrate against $q t^{q-1}dt$ from zero to one, bounding the rescaled output integral by the full one. This gives
$$
 \sum_i\theta_i^q\ge (1-\delta/q)^q
                   \left(Z_M-5\sum_j a_j^q e_j\right).               \tag{2}
$$
By nonnegativity and log convexity,
$$
 E\frac{\sum a_j^q e_j}{Z_M}
 =\frac{z Z_{M-B}/Z_M-1}{r}
 \le \frac{H^{q/(q-1)}-1}{r},
 \qquad Z_{M-B}\le z^{1/(q-1)} Z_M^{(q-2)/(q-1)} .
$$
Add $e_0$ and, only if $a_1^q>\delta$, $\delta e_1$ to the random fraction. Since then $\delta/a_1\le1$, the mean of the sum is at most $3H^{q/(q-1)}/r$. By Markov the sum is strictly below $\delta/5$ except with probability at most $\eta$. At $t=1$ the dimension loss is then strictly below one, so $\theta_0^q\ge(1-\delta/q)^q\ge1-\delta$. If $a_1^q>\delta$ then $e_0+e_1<1/5$. At $t=a_1$ use just $\phi_0,\phi_1$ as domain, including in a tie. This gives $\theta_1^q\ge(1-\delta)a_1^q$. Always $b_1^q\le\min(1,a_1^q/(1-\delta))$, so its increase above $a_1^q$ is at most $\delta$. For $a_1^q\le\delta$ any decrease is already at most $\delta$. Combine with (2) to obtain (1).

## 3. A sharp obstruction for the read

Let $K$ be a positive integer, $\Pi$ the uniform vacuum projection on $K+1$ points and $A=\Pi+a(I-\Pi)$, $0<a<1$. The positive reversible root $T=\Pi+a^{1/B}(I-\Pi)$ has $z=1+Ka$. One pin and its first image put the vacuum in $W$, and each pin supplies at most one direction orthogonal to it even using arbitrarily many powers. Thus deterministically
$$
 Z_M=1+Ka^q,\qquad Y\le1+ra^q .
$$
For $a=K^{-1/q}$, $Z_M=2$, and $(z-1)^{q/(q-1)}=K$. Hence $r=o(K)$ fails (1) at every permitted fixed tolerance, even for optimized pins. For a growing discrepancy take $Ka^q=e^D<K$ and $r\le K e^{-D}$. Then $Y\le2$ while $\log Z_M\ge D$. This is a limitation of the normalized compressed trace on positive controls. It gives no Wilson sampling lower. The second level alone does not face this multiplicity cost.

For $k$ independent physical replicas the heat is $Z_M^k$. Reusing one successful approximation as $Y^k$ costs at most $-2k\log(1-\delta)$ in absolute log error and leaves its failure probability unchanged. Independent lists for all $k$ copies cost $kr$ samples and failure at most $k\eta$ by union. Neither operation turns one repeated pin into independent data.

## 4. Physical tests

At $\beta\asymp\log m$, $M/m\to A_0>0$, even $s\ge2M$, take $B\sim M/\log M$ even, $d=\lceil\sqrt{q/\delta}\rceil$. Fixed $\delta$ or $\delta\downarrow0$ with $q\delta\to\infty$ gives maximum width $o(M)$. Under [SH170i §4](heat170i.md) take $\log H=C s^3\log(1+\beta)B^{-p}$, $p>0.215$. The sufficient log count is now $(1+1/(q-1))\log H+O(\log(1/(\eta\delta)))$, still very large.

On the compact geometry $s=2M$, $M$ sufficiently large and even, take $\delta<1-\sqrt{9/10}$ so the test is nonvacuous. An upper $Y\le(1-\delta)^2\,10/9$ with probability **greater** than $\eta$ implies the ordinary [OR263 (1)](orbit263.md) seed by intersection. Its stated result would then give uniform exponential contraction on every larger cube at this coupling. Alternatively $1-b_1^q\ge c_*>\delta$ with that probability on every side forces $\rho^M\le1-c_*+\delta$. This bounds the norm ratio over $M$ further steps for every nonzero centered survivor $R^h u$ at any earlier integer wait, including arbitrarily small overlap. Take stationary time first, spatial limit next, then the continuum match. Given converging means and translated positive-time Grams including constants on a total interacting match, the latter bound passes to the complement by density and gives a simple vacuum and edge at least $-\log(1-c_*+\delta)/A_0$.

Separately, at $M/m\sim C_*\log L$, physical side $L=s/m\to\infty$, a fixed-confidence upper on $\log Y$ of order $L^{\gamma+o(1)}$, $0\le\gamma<1$, on an event of probability greater than $\eta$ gives [GA30.5](activation30.md#limits-and-discrimination) by (1). Use that note's separate matching and reconstruction premises. This alone leaves zero energy. A rate $\mu/m$ per step has limiting fixed-interval loss $1-e^{-\mu A_0}$, whereas $1/m^2$ and the massless frequency $2\pi/s$ at $s/m\to\infty$ give zero limiting loss. The many-mode Bose control violates the logarithmic heat bound. A static sign doubles heat and preserves the growing-box log criterion. None of the required Wilson uppers, the interacting total match or a physical edge is proved here.

**Decision.** Test the compact upper on the common list before trying to control each excited level. The unresolved issue is suppression of the aggregated excited contribution even when each term is small. An upper on just the second level cannot deliver that heat estimate.

## 5. Method checks and limits

Default-branch and open-PR searches for Wilson Krylov heat and thermal Ritz trace returned no matches. Compare Joel A. Tropp, [Analysis of Randomized Block Krylov Methods, Part III, Theorem 2.5 and Lemma 6.1](https://tropp.caltech.edu/reports/Tro18-Analysis-Randomized-TR.pdf#page=48), Gaussian starts and low-rank errors, and the second-kind polynomial credited in BK301. Our input has the actual period-$B$ covariance. The argument only needs its two moments and the displayed elementary polynomial bounds.

**OpenAI.** Continued [the separate tensor record](reading-openai.md) at the original build sources. [Euclidean introduction 77–129](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L77-L129) separates shared wires from independent ones and exhibits the failure of a geometric mean of ranks under direct sum. [Arithmetic 435–520](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L435-L520) isolates an identity block, charges the dimension of its kernel to squared Frobenius error, then compares divisibility and singular values of a surviving minor. [The cut formula 7023–7055](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7023-L7055) counts the quotient of the two projection sizes by the code size. In §2 a squared Hilbert–Schmidt cost at every threshold replaces a single block. Neither cut rank nor a divisible minor controls real thermal weights.

[Adelic 474–505](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L474-L505) distinguishes separate local approximants from the global height bound, and [945–1004](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L945-L1004) requires control of average tile errors at the fine scale. [Simultaneous 9240–9299](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9240-L9299) pays the projection count per copy before bounding a selected degree by two score changes and taking ordered limits. [Dedekind application 5878–5945](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5878-L5945) derives the activation from the residual power in a binomial coefficient, retaining the dummy term for a single-clause change. Here the spectral weight $a_j^q$ and the loss of one power in expectation are both essential. The two sides of (1) keep one output span before integration. Choosing a different random list for each threshold would not prove (2) for any one realized list. No arithmetic height bound is available for those real pin values.

**Levent Alpöge.** Continued [the separate record](reading-alpoge.md). In [the outline](https://alpo.ge/remark.pdf), p. 3 footnote 4 qualifies the descriptions. Page 4 items 8–10, 12 and 14–16 describe iterated theta lifts at square-root length, norm and divisibility costs, a character-independent Bessel period by a seesaw and further averaging. Here $\sqrt{q/\delta}$ pays a spectral displacement of order $\delta/q$ through a polynomial on a common period. It buys no independent samples. Section 3 still fails with arbitrarily many powers at inadequate width.

**Alpöge–Anonymous–Claude, December.** [Source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), openings. In the unofficial Deicyde mirror, [M56340 25–48](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L25-L48) assembles separate inputs to the square-scale estimate. [M62381 61–113](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L61-L113) traps the displaced scale between $qx(1-x^{-\delta})$ and $qx$ and controls the shares. [M98999 30–55](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L30-L55) splits the finite sum and starts the tail bound. Here displacing a spectral threshold by an absolute $\delta/q$ independently of its size would lose small levels. The multiplicative displacement survives every term in (2). No local Lean run or archive comparison. No number-theory conclusion is used.
