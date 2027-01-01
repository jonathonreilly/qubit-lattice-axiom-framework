# A bound from both ends of a Wilson strip

All quantities below are in lattice units. Use the SU(2) Wilson action
and the [large-volume pressure rate](README.md#the-large-volume-limit).
The transfer spectrum includes every excited ratio with multiplicity.

[StripGap](StripGap.lean) proves that if $\beta,q>0$ and
$\beta(q+12+1/q)\le1$, then every excited ratio is at most $q$ on
every rectangular spatial torus with all three sides at least three.
Both the gap and $d(\beta)$ are at least $-\log q$. In particular,
$0<\beta<1/14$ allows $q=\beta/(1-13\beta)<1$. The quadratic
inequality also permits the smaller positive root. For $q<1$ it
requires $\beta<1/14$ since $q+1/q>2$.

## From one integral to the pressure rate

1. Let $c_{ij}$ bound a quarter of the absolute mixed finite
   difference of the log weight under arbitrary changes at $i,j$.
   Integrating out $k$ gives the bound
   $c_{ij}+c_{ik}c_{kj}$ for the remaining distinct indices.
   [FreeSquare](FreeSquare.lean) peels off the direct error by
   monotonicity. Interpolating the two single changes and applying
   the mean value theorem twice gives a covariance, bounded by
   the product of the half ranges. The diagonal entries can
   overestimate the costs.
2. For each nonnegative vector $u$ with $cu\le b$ and $b_k\le u_k$,
   the same bound holds after deleting column $k$ and adding the
   indirect terms. [Eliminate](Eliminate.lean) carries two such
   inequalities through a finite list of integrations.
3. Strip off the two outer half weights. Induct on the length $t+1$
   of a temporal gauge strip. The cost within the last slice has row
   sums at most $\beta q$, and a last link against the entire first
   slice costs at most $\beta q^t$. One extra step brings in at most
   $12\beta$ inside the old last slice (four faces, three other links
   each), and $\beta$ to the corresponding new link. Use weights
   $(q,1,0)$ and $(q^{t+1},0,1)$ on the middle, last and first slices.
   The first middle inequality is $(\beta q+12\beta)q+\beta\le q$.
   The second is this inequality times $q^t$.
   [StripStep](StripStep.lean) obtains the new row bounds from
   the untouched last rows. The integration is product Haar.
4. Telescope over the $N$ final links. Restoring the outer factors
   leaves the log cross ratio unchanged. Exponentiate before
   integrating two gauge variables, one for each final configuration.
   [StripDecay](StripDecay.lean) gives the absolute bound
   $H=4\beta Nq^t$ on the log cross ratio of the actual cylinder $K$.
5. The product $e^{-H}K(x,1)K(1,y)/K(1,1)$ lies between
   $e^{-2H}K(x,y)$ and $K(x,y)$. The relative squared error is at
   most $4H^2$. [StripEntropy](StripEntropy.lean) bounds the normalized
   chain cost by $44H^2$ once $H\le1$. With $n=2(t+1)$ the square
   is essential. For $N\le24n^3$, $20000H^2\le e^{-rn}$ eventually
   for each $0<r<-\log q$. This covers both the test cube of side
   $2n$ and, eventually, any fixed box. Apply the pressure criterion
   on the former and the excited trace estimate on the latter.

## Algebraic check of the integration constant

This supplementary check uses a different inequality from the Lean
proof. Normalize the two exponentiated increments by constants so that
$1\le f\le X^2$ and $1\le g\le Y^2$ for $X=e^{2a},Y=e^{2b}$, with
$a=c_{ik}, b=c_{kj}$. A zero range gives equality directly. Under
the initial tilted probability put $A=E f, B=E g$. Then
$E(fg)\le A+X^2(B-1)$ since $(X^2-f)(g-1)\ge0$.
If $(A-1)/(X^2-1)\ge s=(B-1)/(Y^2-1)$, divide by $AB$ and use
$A\ge1+s(X^2-1)$. Exchange the roles if the fractions are reversed.
In either ordering the bound is

$$
\frac{1+s(X^2Y^2-1)}
 {(1+s(X^2-1))(1+s(Y^2-1))}
 \le \left(\frac{1+XY}{X+Y}\right)^2.
$$

Clearing the positive denominators gives the difference
$(X^2-1)(Y^2-1)(1-(1+XY)s)^2$. The log of the right side is
$2\log(\cosh(a+b)/\cosh(a-b))$. It vanishes at $a=0$. Its derivative in $a$ is
$2(\tanh(a+b)-\tanh(a-b))\le4b$.
This gives the same additive log cost $4ab$ before division by four.

## Scope

The [continuum extraction](Extraction.lean) requires control as
$\beta_j\to\infty$. The positive lattice range here leaves
$\limsup_j d(\beta_j)/a_j>0$ open. Even that sufficient estimate
would address only the fixed-observable scalar construction.
See the [work log](../../parts/gap--elimination.md).

## How large a spatial comparison is necessary?

Let $F(w)=\log K_{s+1}(x,w)+\log K_{t+1}(z,w)$, where $K_m$
is the gauge-averaged transfer kernel at $m$ steps. This is the
unnormalized log density of the retained slice between the ends.
Fix a valid box, $s,t\ge0$ integers, any ends $x,z$ and $\beta\ge0$.
Suppose $4c_{ij}$ bounds the mixed difference of $F$ under central
flips of distinct links $i,j$, for every $w$. Then
[bridge_row](BridgeRows.lean) gives

$$
\sum_{j\ne i} c_{ij}\ge6\beta\quad\text{for every }i.
$$

A link belongs to four faces. Partition the other links into three
sets relative to this link. Use parallel links, transverse links at
the same coordinate along its axis, and all remaining transverse
links. Each incident face has exactly one other link in each set.
Starting with the identity field, flipping one set reverses the
magnetic change at the chosen link from $8$ to $-8$.
[BandTrace](BandTrace.lean) checks the incidence even across a seam.

After extracting the half spatial factor, one cylinder contributes
at most $2\beta$ of variation at a link by integrating the last
temporal factor. Thus even if all four variations counteract the
magnetic change, $16\beta-8\beta=8\beta$ remains. Telescoping
within the set charges at least $2\beta$ to that part of the row.
Sum the three disjoint contributions.

For nonnegative $c$, [bridge_weight](BridgeRows.lean) tests a link
of minimum weight. Every strictly positive vector $u$ satisfies
$(cu)_i\ge6\beta u_i$ somewhere. In particular when $\beta\ge1/6$,
time blocking and positive weights cannot give $cu<u$ on this
retained slice with these mixed bounds. Spatial block variables,
averages over the slice, and estimates that exploit cancellation
are outside this conclusion. It gives no upper bound on the gap.

## Changing the probability law of one link

Keep the same retained slice and quantify over the same boxes, ends
and durations. Fix the exterior of link $i$ at $w$, writing $w_i=1$
as a placeholder. Its conditional density at $g$ is proportional to
$\exp F(\operatorname{rotateLink}(i,g)\,w)$ against normalized Haar
measure. Use this continuous version at every exterior configuration.

For $j\ne i$, let $c_{ij}$ dominate the change in conditional expectation
of every continuous function into $[0,1]$ when only exterior link $j$
changes. A total variation bound (supremum over events) suffices, by
integrating the superlevel probabilities. [variation_weight](LinkVariation.lean)
gives, for every $r<3$, at all sufficiently large $\beta$, uniformly over
the stated data, and for every strictly positive vector $u$,

$$
  \exists i,\qquad \sum_{j\ne i} c_{ij}u_j > r u_i.
$$

In particular this rules out weighted strict contraction by these
single-link total variation bounds at large $\beta$. It says nothing
about the gap of a sampler. Blocking the spatial variables or using
estimates averaged over exterior links changes the test.

* One test function suffices. Clip $1/2+5\operatorname{halfTrace}(g)$
  to $[0,1]$. For the identity exterior use pole $b=1$. After any
  one of the three band flips use $b=-1$. The spatial action as a
  function of $g$ is a constant plus $4L(g,b)$, where
  $L(g,b)=1-\operatorname{halfTrace}(g b^{-1})$.
  [BandTrace](BandTrace.lean) checks both orientations of each face.
* The log change from the two time factors together, going from $v$
  to $g$, is at most $\beta(1+2L(g,v))$. [TiltCost](TiltCost.lean)
  uses the squared matrix norm of $x-g+v$ before integration over
  gauges and the previous slice. If $L(g,b)\ge9/10$ and $L(v,b)<1/140$,
  use $4L(g,v)\le5L(g,b)+20L(v,b)$.
  The total log change divided by positive $\beta$ is at most
  $1-3L(g,b)/2+14L(v,b)\le-1/4$.
* Put $M_b=\int(1-140L(v,b))_+\,dv>0$. Integrating first in $g$ then
  against this bump in $v$ bounds the mean error from the desired
  endpoint value by $e^{-\beta/4}/M_b$. The error is one minus the
  test at the first pole, and the test itself at the second.
  [PolarLink](PolarLink.lean) and [PolarRows](PolarRows.lean) give
  the lower bound $3(1-e^{-\beta/4}(1/M_1+1/M_{-1}))$ on every
  unweighted row by telescoping over the three bands.

## Grouping links by their starting sites

There is also an obstruction for mixed log bounds on disjoint spatial
blocks. Use the same bridge $F$, with arbitrary ends and positive lengths.
Partition the vertices of a valid spatial box into nonempty sets. Each
block must omit a whole coordinate plane, with the axis and plane free
to depend on the block. Assign all outgoing links at a site to its
block. In particular this covers ordinary rectangular tilings with
more than one tile.

Suppose $4c_{ab}$ bounds the mixed log difference on changing blocks
$a$ and $b$, for every background. [cutCosts](BlockCut.lean) only
needs a central flip of one link in $a$ and an arbitrary change in
$b$. [BlockWeight](BlockWeight.lean) gives for all $\beta\ge0$

$$
  \sum_{b\ne a} c_{ab} \ge 2\beta
  \quad\text{for every } a.
$$

Hence at $\beta\ge1/2$ no strictly positive weights give strict
row contraction. These are blocks of the original links on the
retained slice. Integrating out spatial variables first, changing
to gauge-invariant coordinates, using overlaps or testing block
conditional probabilities would require a separate analysis.

For a given block project its sites to an axis missing a coordinate
value. [BlockExit](BlockExit.lean) gives a projected coordinate in
the block with its successor outside. Take an outgoing link $i$
in that direction at such a site. The five other links incident at
the terminal vertex all start in the missing plane. Flip these five
links, keeping $i$ fixed. Flipping all six implements a gauge change
at the terminal vertex. Consequently [StarCut](StarCut.lean) gives
the same reversal of magnetic cost as in the single-link proof.
The two cylinders again absorb at most $8\beta$ in total from
the mixed difference of $16\beta$. Telescope the five-link change
one exterior block at a time.

## Stopping the information sum before the last tree

[TreeGap](TreeGap.lean) gives a reduction that holds at every coupling,
volume and cylinder length on valid boxes. For $V$ sites, there is a
list $s$ of $2V+1$ distinct links such that for **any** list $l$

$$
  \operatorname{boundaryInfo}(\beta,t,s\mathbin{+\!+}l)
  =\operatorname{boundaryInfo}(\beta,t,s).
$$

Here $+\!+$ denotes list concatenation. Appending the remaining $V-1$
links gives a full order, so the shorter list already gives the
mutual information of the two boundaries. The estimate concerns the
ordered sum after marginalization. The original cylinder still uses
all $3V$ links per slice.

* Keep one outgoing link from every site except the corner of largest
  coordinates. At each site choose a direction whose coordinate can
  increase without wrapping. Distance to the corner decreases along
  every kept link, so they form a tree. [TreeOrder](TreeOrder.lean)
  counts the complementary list and proves the decrease.
* [LinkFrame](LinkFrame.lean) proves gauge invariance at the last end
  of the cylinder. It persists after taking the square root of an
  integral of the squared amplitude over any one link. The integration
  variable is conjugated by the gauge at its starting point, preserving
  Haar measure.
* The links already integrated can be changed arbitrarily.
  [GaugeForest](GaugeForest.lean) sets the others to the identity by
  a vertex gauge, starting at the roots. The same argument works on
  any visible forest with at most one outgoing link per site and a
  strictly decreasing natural number along each visible link.
* The remaining amplitude is constant in the final slice. This holds
  for both the cylinder and its final marginal. Further integrations
  leave them unchanged, so the [chain identity](EntropyChain.lean)
  gives the same cost after every extension of the list.

[forest_info_gap](TreeGap.lean) uses this shortened sum in
[fixed_info_gap](InfoGap.lean). It still requires an upper bound of
$\log(1807/1765)/2$ on the information on an even period $n\ge800$
with $a_j(n+4)\le T$ for a fixed $T>0$ at infinitely many cutoffs.
The tree argument supplies no such bound on the terms that remain.

## Stopping at both ends

[ForestPairs](ForestPairs.lean) applies the argument also at the first
end. Its gauge invariance survives every integration at the last end.
Let $s,l$ leave such forests at the first and last ends, respectively.
For $n=2(t+1)$, $K$ the kernel at $t+1$ steps, and $Z=\int K^2$,

$$
  \sum_{f\in s,e\in l}D_{fe}
    =\operatorname{mutualCost}(l,K)
    =\frac{Z}{2} I_n.
$$

Sum over the ordered positions using the conditional charges in
[the pair identity](README.md#summing-over-both-orders). With two
complements of trees this uses $(2V+1)^2$ charges. Only the charges
have the exact identity. The error of a particular fit can depend
on the orders and fits.

[ForestTest](ForestTest.lean) gives the sufficient test on the cube
of side $2n$ for even $n\ge4$. Use the shortened lists and any allowed
additive log fits with total squared error $\mathcal E$ as defined
in [TotalError](TotalError.lean). It suffices to obtain
$400\mathcal E\le e^{-m a_j n} Z$ at infinitely many cutoffs to
deduce a gap $m>0$ and vacuum uniqueness on the scalar extraction.
The period can depend on the cutoff. This estimate remains open.

## A product approximation with a uniform reverse bound

For each marked pair let $a$ be the current amplitude and choose
$b=\exp(h)$ where $h$ is any allowed additive log fit. The fit can
depend on the other visible links and needs no normalization. Use

$$
  D(a,b)=a^2\log(a/b)-(a^2-b^2)/2,\qquad
  P(a,b)=\max\{3(a-b)^2/2,\ a^2(\log(a/b)-1/6)\}.
$$

[The scalar estimate](TailPenalty.lean) is $D\le P\le 3D$ for
all positive $a,b$. In particular when $b$ is too large, the
log term is absent from the maximum. For the lower comparison
put $x=\sqrt{a/b}$. On $a/b\le5/4$, use $\log x\le x-1$.
Subtracting the resulting upper bound on $D$ from the first
term gives $b^2(x-1)^2(1+2x-2x^3)\ge0$. Otherwise the second
term suffices. For the reverse comparison use
$D\ge(a-b)^2/2$ and $(2a-3b)^2\ge0$.

Write $p$ for the recoupled amplitude, the product of the two
conditional marginal amplitudes with the exterior mass restored.
[PairProjection](PairProjection.lean) proves

$$
  \int D(a,b)=D_{fe}+\int D(p,b).
$$

In fact $\int a^2=\int p^2$, and $\log p-\log b$ is additive,
so its integrals against $a^2$ and $p^2$ agree. Thus
[PenaltySum](PenaltySum.lean) gives for the two forest orders
and the sum $\mathcal P$ of the integrals of $P$

$$
   Z I_n/2\le \mathcal P(H),\qquad
   \mathcal P(H_0)\le 3 Z I_n/2,
$$

where $H_0$ uses $b=p$ at each position. This comparison uses a
different error measure from the squared log test. The factor
three is independent of the coupling, volume and number of pairs.
For the scalar extraction it would suffice to find
$4\mathcal P(H)\le Z\log(1807/1765)$ on one even period $n\ge800$
with $a_j(n+4)\le T$ at infinitely many cutoffs. The upper
estimate at those cutoffs remains open.
