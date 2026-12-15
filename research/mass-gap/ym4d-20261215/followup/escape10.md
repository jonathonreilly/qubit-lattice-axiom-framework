# A first crossing with only a vacuum in the local limit

OpenAI Codex local witness worker, 15 December 2026. This is an obstruction to inferring nontriviality from a first finite heat crossing, even with compact heat bounds. It is **outside** the Wilson class. It tests the proposed combination of [the neutral seed](joint9.md) and [local time reconstruction](local9.md). There is no claim about the actual large-coupling dynamics of gauge theory.

## A fixed local action with one parameter

On the periodic four-dimensional nearest-neighbor lattice use three site states $+, +^*, -$, the first two of positive sign. The weight is $e^{-\beta H}$ with fixed isotropic action
$$
       H=D+N_*/16
$$
where $D$ counts disagreeing sign bonds and $N_*$ counts decorated positive sites. The transfer in any direction has strictly positive entries and nonnegative spectrum at all finite $\beta\ge0$. Indeed the one-bond matrix on the signs has diagonal one and off-diagonal $e^{-\beta}$, the full one-bond matrix repeats its positive-sign row and column, and the remaining costs are split symmetrically on both sides of the tensor product. Take the trivial center action so the whole spectrum is neutral.

Let $V$ be the number of sites and $q=e^{-\beta/16}$. Summing out the independent decorations divides the raw partition sum by a known bulk factor $(1+q)^V$, leaving
$$
 W(\beta,h)=\sum_{\sigma\in\{+,-\}^{V}} e^{-\beta D-hN_-},
 \qquad h=\log(1+q).
$$
At spatial side $n$ let $W_t$ denote this latter partition sum at time period $t$, $\lambda=\lim_{T\to\infty}W_T^{1/T}$ and $M_t=W_t/\lambda^t$. The bulk factor cancels from $M_t$, so this is exactly the normalized trace of the original three-state transfer.

Fix any $0<\eta<1$, however small, and even $u=u_n$ with $u/n\to\eta$. For each sufficiently large $n$ there is a first $\beta_n\ge0$ with $M_u-1=1/4$. Then
$$
 h(\beta_n)u n^3\to\log4,\qquad
 \beta_n=16\log(u n^3/\log4)+o(1),\qquad
 M_{u/2}\to3/2.                                                   \tag{S10.1}
$$
At the same tunings, for **every** sequence of larger periodic cubes of side $L$ with $L/n\to\infty$, all uniformly bounded observables in two disjoint fixed physical boxes (scale $1/n$) have vanishing connected covariance. In particular every positive-time word with strictly positive physical buffer has zero centered reflected norm in the limit. The time construction is vacuum only.

## Excluding an earlier crossing

Here is the needed elementary Lee–Yang argument, included to make the uniformity in $\beta$ explicit. Regard $W$ as a polynomial in $z=e^{-h}$. It has no zero in $|z|<1$. Put separate endpoint variables on each edge and take the product of
$$
             1+b(x+y)+xy,\qquad b=e^{-\beta}.
$$
An edge factor has no zero for $|x|,|y|<1$ since $|1+bx|^2-|b+x|^2=(1-b^2)(1-|x|^2)\ge0$ (at $b=1$ it factors). Merge two variables at a site by replacing $A+Bx+Cy+D'xy$ with $A+D'w$. This preserves nonvanishing in the open polydisc. Fix the other variables there and set $x=y$. The constant term is nonzero and the product of the two roots has modulus $|A/D'|\ge1$ when $D'\ne0$. Iterating keeps exactly the monomials selecting all or none of the endpoints at each vertex. Setting every surviving site variable equal to $z$ gives $W$. Thus $W(0)=1$ as a polynomial in $z$, and its logarithm at zero has degree-$k$ Taylor coefficient of absolute size at most $V/k$ by factoring over the roots.

For $1\le k<\lfloor u/2\rfloor$, the coefficient of $z^k$ in $(\log W_t)/(tn^3)$ is identical at $t=u$ and every $t\ge u$. To verify this first keep separate variables per vertex. In the formal logarithm monomials have connected support, since restriction to a disconnected set of allowed minus spins factors over components. The boundary bonds to fixed plus sites count in this factorization. For a monomial of total degree $k$ the coefficient depends only on its multiplicities, internal graph and vertex degrees, by setting other variables to zero. Distribute its contribution equally over its support and root at one vertex. Every such support fits inside the graph ball of radius $k-1$ there. These rooted balls agree at all tested time periods, and translation invariance converts the rooted sum to the coefficient per site. This argument allows spatial winding identically at both periods.

Subtract the two series, multiply by $un^3$ and take the longer period to infinity. For $r=\lfloor u/2\rfloor$ this proves
$$
      0\le\log M_u\le 2un^3 z^r/(1-z).
$$
When $0\le\beta\le12\log n$, $1-z=q/(1+q)\ge n^{-3/4}/2$, so the right side tends uniformly to zero. No fixed-coupling correlation bound is needed.

## Locating the first crossing

For any box with all sides at least three, $4V$ bonds and $h\ge0$, a given disagreement set allows at most two sign configurations by connectedness. Hence
$$
 1+e^{-hV}\le W(\beta,h)
  \le 1+e^{-hV}+2\big[(1+e^{-\beta})^{4V}-1\big].
$$
Taking long time roots gives $1\le\lambda\le\exp(4n^3e^{-\beta})$. Consequently uniformly for $\beta\ge12\log n$ and $t\asymp n$,
$$
           M_t=1+e^{-htn^3}+O(tn^3e^{-\beta}).
$$
At $\beta=0$ the transfer has rank one. At fixed $n,u$ the normalized trace tends to two as $\beta\to\infty$ by the same bounds. Continuity of the finite matrix and its largest eigenvalue now gives a first crossing. The earlier exclusion places it in the uniform approximation regime, proving (S10.1) since $q/h\to1$. This also gives bounded normalized heat counts on every fixed positive rectangular shape scaled by $n$, using its own spatial volume. On the seed cube the largest excited eigenvalue $p_2$ satisfies $p_2^{u/2}\to1/2$ by
$$
     \frac{M_u-1}{M_{u/2}-1}\le p_2^{u/2}\le M_{u/2}-1 .
$$
Thus the level really has finite physical energy on that cube. The failure below cannot be attributed to an uncontrolled high-energy tail.

## Uniform disappearance of local correlations

Set $V=L^4$ and evaluate at $\beta=\beta_n$. In the reduced sign law vary $h$ and $\beta$ as **separate** parameters for the derivative estimates. By convexity of the logarithm, $W\ge1$, and $W(\beta,0)\le2(1+e^{-\beta})^{4V}$,
$$
 \mathbb P(\sigma_x=-)=\mathbb E N_-/V
 \le\frac{\log2/V+4e^{-\beta}}{h}.
$$
Similarly compare $\beta-1$ to $\beta$ at fixed $h$. For sufficiently large $n$, by translation and axis symmetry each bond has disagreement probability at most
$$
              \mathbb E D/(4V)\le \log2/(4V)+e^{1-\beta}.
$$
A connected box with at most $C n^4$ sites has all signs plus except on an event of probability at most
$$
      (\log2/V+4e^{-\beta})/h
             + C n^4(\log2/(4V)+e^{1-\beta}) .
$$
Test one site and a spanning tree. This bound tends to zero by (S10.1) for *every* $L/n\to\infty$, without an upper growth restriction. The same holds for a fixed finite union by summing the errors.

Attach independent Bernoulli decorations with probability $q/(1+q)$ at every site, ignoring them at negative sites. This couples the observed boxes to independent decorations of an all-plus configuration with vanishing total variation error. In particular two disjoint boxes of unit-bounded tests have absolute connected covariance at most six times the union error. A macroscopic box can still have random decoration counts. Such fluctuations give no positive-time reflected signal. On the smaller seed torus both nearly uniform signs had substantial thermal weight. At large volume the field selects one even though the coupling and action are unchanged.

[Diagnostics](escape10.py) check the polynomial argument on finite cycles, transfer normalization with the extra site state, and the volume estimates. A successful Wilson lower witness needs to exclude a finite-box excitation that changes free energy with spatial volume and loses all local vacuum overlap. First crossing and fixed-shape heat compactness alone do not give this. The Ising example has no nontrivial gauge group, Wilson action or claimed continuum field identification.
