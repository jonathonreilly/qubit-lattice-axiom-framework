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
all positive $a,b$. In particular when $b\ge a$, the
maximum equals its quadratic term. For the lower comparison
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

## A spectral test using only squared amplitudes

For each position in the two forest orders, first integrate the
preceding links on both ends, taking a square root of the integrated
square. Call the resulting amplitude $a$. Write $H_e$ for this
operation at a final link, $F_f$ for the corresponding operation on
the first end, and set

$$
 p_{fe}=\frac{(H_e a)(F_f a)}{H_e F_f a},
 \qquad S_n=\sum_{f,e}\int (a-p_{fe})^2.
$$

Every integral uses the original product Haar measure. The erased
coordinates have mass one. The definition uses only positive
amplitudes of finite cylinders and their marginals. There is no
choice of fit, logarithmic weight or smallness assumption on a
single pair. The sum can depend on the two orders.

For a box with at least three sites along each axis let $s_n$ be
the sum of excited eigenvalue ratios raised to the power $n$.
Write $Z=Z_\beta(n;B)$ for even $n\ge4$ and $\beta>0$. Then

$$
  1-\frac{1}{\sqrt{1+s_n}}\le 8 S_n/Z,\qquad S_n/Z\le I_n.
$$

[SquareTrace](SquareTrace.lean) gives the first inequality as a
product. [SquareReverse](SquareReverse.lean) gives the second
by bounding the squared distance by twice the relative entropy
charge and summing. It follows in particular that on doubling both
time and space from period $n$ and side $2n$, the normalized sum
at the larger size is at most $128\log(1+s_n)$ at the smaller size.

### Why errors add

Let $A,B$ be two positive amplitudes and let $U=H_e A$, $V=H_e B$.
The integral of the triangular discrimination
$J(A,B)=(A^2-B^2)^2/(A^2+B^2)$ dominates $\int(A-B)^2$.
The tangent of $J$ in the **squared** variables at $(U^2,V^2)$
integrates to $\int J(U,V)$, by the defining property of marginal
densities. Its pointwise remainder is

$$
\frac{4(AV-BU)^2(AV+BU)^2}{(A^2+B^2)(U^2+V^2)^2}
\le 4(A-UB/V)^2.
$$

[SquareErase](SquareErase.lean) integrates this estimate.
[SquareOrders](SquareOrders.lean) uses it twice.

1. Set $Q$ equal to the amplitude after erasing the first list.
   This depends only on the last end. Multiply by a first-end
   factor $u$ so the amplitude $uQ$ agrees with $K$ after erasing
   the last list. The forest identity permits this choice,
   and it gives $\int(uQ)^2=Z$.
2. Erase last links from $K$ and $uQ$ together. At each step the
   comparison in the remainder reduces to $(H_e A)B/(H_e B)$
   where $A$ is the current true amplitude and $B$ is $Q$ with
   the same prefix erased. The factor $u$ cancels.
3. Bound that squared difference by its own discrimination and
   erase first links from both arguments. The factor $B/(H_e B)$
   depends only on the final end. It cancels in the new remainder,
   leaving exactly $4(a-p_{fe})^2$ by
   [ConditionalSquare](ConditionalSquare.lean). The last two
   arguments agree since erasures at opposite ends commute.
4. The two factors of four give
   $\int(K-uQ)^2\le16 S_n$ in [SquareProduct](SquareProduct.lean).
   The overlap of $K$ with this product is therefore at least
   $Z-8S_n$. The [spectral estimate](EntropySandwich.lean) bounds
   it above by $Z/\sqrt{1+s_n}$.

### The physical estimate left to prove

On the cube of side $2n$, if $700 S_n\le dZ$ with $0\le d\le1$,
then $42s_n\le d$. Indeed
$(1-2d/175)^2(1+d/42)\ge1$. Use the existing
[iteration](Sharp.lean) from an even $n\ge800$.

* [SquareGap](SquareGap.lean) uses $d=e^{-m a_j(n+4)}$. A single
  passing period at each of infinitely many calibrated cutoffs
  gives the scalar gap $m>0$ and vacuum uniqueness. It also suffices
  to take $d=1/2$ when
  $a_j(n+4)\le T$ and target $m=\log(2)/T$.
* At fixed $\beta>0$, [SquareRate](SquareRate.lean) shows that
  passing with $d=e^{-r(n+4)}$ at one period implies that the
  pressure rate is at least $r>0$. Conversely, every strictly
  smaller positive rate passes for all sufficiently large even
  periods and all the stated orders, using the upper estimate
  through information and [boundary decay](BoundaryBelow.lean).

The fixed-time sufficient estimate is thus $S_n/Z\le 1/1400$ on
some such orders and period with $a_j(n+4)\le T$ for a fixed $T>0$
infinitely often. This is a bound on a sum over increasing volumes
at $\beta_j\to\infty$. **It remains unproved.** The strict-rate
converse at fixed coupling gives no uniform time bound in this
limit. All scalar implications here use the existing construction
inputs and have the scope of [Extraction](Extraction.lean).

## Two copies with the same exterior

The [squared amplitude test](#a-spectral-test-using-only-squared-amplitudes)
can be reached using only bounded readings on pairs of conditional
samples. For each marked position keep the current amplitude $a$,
after the two prefixes have been erased. Given the exterior of
links $f,e$, write $a(x,y)$ for its value at the two remaining
marked links, and put

$$
 M=\int a(x,y)^2\,dx\,dy,\qquad A=a(x,y)a(x',y'),\qquad
 B=a(x,y')a(x',y).
$$

Sample the exterior with density $M/Z$ and draw two independent
pairs with density $a^2/M$ at that exterior. All densities use
normalized Haar measure. Thus the marked links are sampled jointly
in each copy. Exchange only the last link across copies. Record

$$
  R=\left(1-\frac{B}{A}\right)_+^2\in[0,1],\qquad
  W_n/Z=\sum_{f,e}\mathbb E R.
$$

[SwapSide](SwapSide.lean) and [SwapTest](SwapTest.lean) implement
the integral as $(A-B)_+^2/M$ against Haar measure, including the
exterior. The marked values in the code are Haar translates of
the current values. The unchanged first marked value is integrated
with the original slice. The two final values are obtained by
independent translates. [SwapBound](SwapBound.lean) bounds each
unnormalized charge by $Z$.

For a direct proof keep $x,y$ and the exterior fixed. As functions
of $x',y'$, the root mean squares of $A$ and $B$ are $a(x,y)\sqrt M$
and $p_{fe}(x,y)\sqrt M$. [SwapNorm](SwapNorm.lean) proves the
squared difference of these norms is at most the integrated squared
difference. [SwapPair](SwapPair.lean) evaluates both norms.
Exchanging $y,y'$ makes the two signs of $A-B$ contribute equally.
Consequently $S_n\le 2W_n$.

[SwapGap](SwapGap.lean) uses one even period $n\ge800$ on the
spatial cube of side $2n$, on infinitely many calibrated cutoffs.
It suffices to have $1400 W_n/Z\le e^{-m a_j(n+4)}$ for fixed
$m>0$, or $W_n/Z\le1/2800$ with $a_j(n+4)\le T$ for fixed $T>0$.
These imply the respective scalar gaps $m$ and $\log(2)/T$ and
vacuum uniqueness. Each summand is bounded. A bound of this size
on their **sum** is open. A rare exceptional event costs at most
its probability for its own marked pair. Those probabilities also
have to be summed.

In particular the cube has $V=(2n)^3$ sites. With both lists given
by [chordList](TreeOrder.lean) there are $(16n^3+1)^2$ positions.
If a position is chosen uniformly, the sufficient fixed-time
threshold for its mean reading is therefore

$$
    \mathbb E_{\mathrm{position}}\mathbb E R
       \le \frac{1}{2800(16n^3+1)^2}.
$$

This is an arithmetic restatement of the sum condition. It does
not require that every position have such a small contribution.

[SwapScale](SwapScale.lean) gives a constraint in the other
direction. On the rich extraction there is a finite $D>0$ such
that at all sufficiently late cutoffs, for every allowed period
and orders with $n\ge800$ and $a_j(n+4)\le T$,

$$
  e^{-DT}/1400 < W_n/Z.
$$

Indeed [the calibrated upper bound on the rate](Extraction.lean)
excludes passing the squared amplitude test at a still larger
rate. Thus the normalized sum stays bounded away from zero
at each fixed $T$. The bound allows a small positive constant
at a suitable physical time. The proof does not exhibit that time.

## Which of the two marked links have a local alternative path?

On **every** valid rectangular box there is an order with $2V-2$
positions that still have a detour on one plaquette. The only
exceptions are the final three positions. Use the same order at
both ends. There are $(2V-2)^2$ pairs with two local detours,
$6(2V-2)$ with one and nine with neither.

[FaceOrder](FaceOrder.lean) sorts the complement of the oriented
tree from [TreeOrder](TreeOrder.lean). Hold back all three edges
leaving the top vertex, where all coordinates are maximal. Remove
the other seam crossings before the interior edges. Within each
class remove the edges further from the top first, using the sum
of the coordinate differences as distance. At a marked edge
$(x,d)$ away from the top let $i$ be the tree direction at $x$.
The three other edges of the $(d,i)$ face are still visible.

* The edge in direction $i$ at $x$ is in the tree.
* The parallel edge starts one step closer to the top and has the
  same seam status.
* The other transverse edge is interior. If the marked edge is
  interior, its far endpoint is closer to the top. Otherwise the
  seam priority protects the transverse edge.

[FacePath](FacePath.lean) proves this for every prefix.
[FaceCount](FaceCount.lean) counts positions. Each final edge closes
a straight winding path because all the preceding interior links
along its line were forced into the tree. The estimates below use
only the count and the local detours.

### One-copy estimates

Put $L(x,y)=1-\tfrac12\operatorname{ReTr}(xy^{-1})$. For a marked
link $f$ let $p_f$ be $L$ of the link and the ordered three-link
transport around its detour. This equals the Wilson plaquette loss.
Set $p_f=1$ at the top. For two samples $X,X'$ with the same
remaining exterior, [FaceLoss](FaceLoss.lean) gives

$$
 L(X_f,X'_f)^2\le 8\big(p_f(X)^2+p_f(X')^2\big).
$$

The three detour values agree in both copies. Apply the triangle
inequality in matrix norm and square twice. At the top the claim
follows from $L\le 2$. [FaceVisible](FaceVisible.lean) shows that
the prediction error ignores the already integrated prefix.

Here is one possible way to estimate the swap sum. For each
position pair $f,e$ take scales $\alpha,\gamma$, a coefficient
$c\ge0$, and a continuous nonnegative function $w$ of the two
boundaries that ignores the two prefixes. Write $X$ for one
sample of the boundaries and $X'$ for its conditional partner.
Assume for every such pair

$$
 R\le w(X)+w(X')+c\,\alpha L(X_f,X'_f)\,\gamma L(X_e,X'_e).
$$

The last term is at most the sum on the two copies of
$4cM$, where $M(X)=(\alpha p_f(X))^2+(\gamma p_e(X))^2$.
This follows by $2uv\le u^2+v^2$ and the preceding inequalities.
Use [FaceMoment](FaceMoment.lean) and [FaceCharge](FaceCharge.lean).

Both copies have the correct marginal. [SwapShare](SwapShare.lean)
and [SwapEnvelope](SwapEnvelope.lean) prove the integral statement
with the exact normalization by the conditional mass.
[DirectCharge](DirectCharge.lean) integrates the prefixes back in.
Thus the cost of this pair is bounded by **twice** the expectation
of $w+4cM$ under the original two-boundary law $K^2/Z$.

[FaceBudget](FaceBudget.lean) sums these costs with parameters
allowed to vary by position. [FaceGap](FaceGap.lean) requires
the sum of the expectations of $w+4cM$ to be at most $1/5600$
at the same bounded physical times as the swap test. This is
a sufficient hypothesis. The geometry alone gives no small
coefficient $c$ or exceptional cost $w$.

[A uniform plaquette moment](Marked.md) controls the expectation
of $M$ for the scales β on local positions and one on the final
three. The [remaining estimate](Marked.md#return-to-two-spatial-boundaries)
concerns the coefficients and exceptional costs.

## No-Go Discipline Gate

**N1.** The only unsuccessful comparisons asserted here are the
following three. All use the original links on a single retained
slice of a gauge-averaged Wilson SU(2) bridge on any valid box,
any two positive integer durations and arbitrary fixed outer ends.
Each tries to find a nonnegative matrix satisfying the indicated uniform
bounds and positive weights making all off-diagonal weighted
row sums strictly less than the corresponding weight. In each
case the proof tests every such matrix and every strictly positive
vector. The weights may depend on the box, coupling, durations
and ends.

| Route | Attempt and result |
|---|---|
| A, ATTEMPTED | Bound mixed log changes under two central link flips by $4c_{ij}$ at every assignment. [bridge_row and bridge_weight](BridgeRows.lean#L73) give the lower ratio $6\beta$ somewhere, excluding contraction at $\beta\ge1/6$. The diagonal can be set to zero. |
| B, ATTEMPTED | Bound the effect of one exterior link on the conditional mean of every continuous test into $[0,1]$ by $c_{ij}$, uniformly in the exterior. [variation_weight](LinkVariation.lean#L20) exceeds each fixed ratio $r<3$ somewhere at all sufficiently large $\beta$. Take $r=1$. |
| C, ATTEMPTED | Replace individual links by the blocks in [site_block_weight](BlockWeight.lean#L18), each missing a plane, and use [cutCosts](BlockCut.lean#L10). A central flip against arbitrary changes in one other block gives ratio at least $2\beta$ somewhere, excluding contraction at $\beta\ge1/2$. |

**N2.** These are three inequalities, with no claim of independent
obstacles. A and C share the same bound on the two time terms.
A and B use the same partition of neighbors. The conditional
expectation in B and the log values in A have different units.

| Pair | Does the first lower bound imply the second? | Reverse implication |
|---|---|---|
| A, B | Unresolved | Unresolved |
| A, C | Unresolved for grouping links | Unresolved for the sharper single-link constant |
| B, C | Unresolved | Unresolved |

**N3.** Searched the fourteen proof files from FlatFlip through
BlockWeight and the guide for assumption phrases. Both hits for
“background” refer to a slice assignment, in [StarCut](StarCut.lean#L10)
and the block hypothesis above. They are quantified data. In
particular none of the witnesses requires an assigned positive
probability for an exact exterior configuration. B uses the
specified continuous version for every configuration. Changing
this quantifier changes the question.

**N4.** No prior negative finding is used as evidence. Each row
claim rests on the corresponding new Lean theorem in N1.
The product test in [FactorLimit](FactorLimit.lean) concerns
pointwise rank-one fits of one time step and has a different target.

**N5.** Cached standard output from the scope check on All8.
The check matches named theorem reports. The descriptions give
the author's assessment of their scope.

```
Check.log SHA256 3d12923e3bec067046052807d890856e5d9fa8ebc5c67d8c658aae516a44b58f
per_element: the flip and polar tests bound every link row of a comparison uniform over exterior assignments
per_site: each site as a singleton block is included, with the three outgoing links assigned together
per_mode: checked and not executed — the bounds concern link changes and make no assertion about individual transfer eigenmodes
per_block: the block claim uses a surjective site partition with a missing coordinate plane per block
lattice_wide: some row has the stated weighted lower bound on every valid spatial torus, for the specified comparisons only
```

**N6.** Multiplying the unnormalized density by a constant leaves
the differences and conditional laws unchanged. The tests fix
the Wilson action, its $\beta$ and the factor four for log changes.
Changing log units would rescale the criterion too. Time blocking
is already quantified. Integrating spatial links before testing
or using overlapping blocks would change the hypotheses. No
new physical axiom or claim about framework primitives is involved.

**N7.** A critic should object to comparing a worst-case exterior
with an average in the joint thermal law. Central flips can be
costly yet carry little probability. Use [the squared amplitude
sum](SquareOrders.lean) after marginalization and try to prove
$1400 S_n\le Z$ at bounded physical time. No bound on a worst-case
single-link row is needed in that argument. This is a concrete open
alternative outside A, B and C.

**N8.** Searched the 232 no-go ledgers at e5f934cd2b89, the 234
at cached main 8b11ae2bb95e and the 39 documents in each tree
matching the generic negative-claim phrases. No matches in those
sets for Dobrushin, mixed log or oscillation, conditional influence
or variation, bridge row, retained slice or the related single-link
and block comparison terms tested. The [earlier single-link
study](../../library/gap-vmf-lip.md#L194) pursues an upper
estimate. It supplies no retirement of the large-$\beta$ row
bounds proved here. Remote PR state was unavailable.
