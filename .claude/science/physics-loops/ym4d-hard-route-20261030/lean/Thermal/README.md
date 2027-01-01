# Ordinary thermal pressure and the scalar decay rate

**The mass gap remains open.** The results here concern the centred
SU(2) action density on the fixed-observable extraction. They do not construct
the fields in the [full contract](../../library/cmtev-contract-r8.md).
The [pressure log](../../parts/gap--thermal.md),
[counting log](../../parts/gap--counting.md) and
[winding log](../../parts/gap--winding.md) record attempts and diagnostics.

## The large-volume limit

Use the witnesses of [su2_limit](Extraction.lean), with mesh
$a_j=L^{-K_j}$ and their calibrated $\beta_j$. Write $Z_\beta(t;2n)$
for the ordinary periodic Wilson partition function on time period $t$
and spatial cube of side $2n$. Put

$$
R_n(\beta)=\frac{Z_\beta(n;2n)^2}{Z_\beta(2n;2n)},\qquad
P_n=\log R_n.
$$

On the spatial cube of side $2n$, let $s_n$ be the sum of the $n$th
powers of all excited eigenvalue ratios to the largest ordinary
transfer eigenvalue, counting multiplicities. Define the lattice rate

$$
d_j=\sup\big(\{0\}\cup
 \{r>0:\ \exists n\ge800,\ 20164\,s_n(\beta_j)\le e^{-rn}\}\big).
$$

[Theorem calibrated_limit](Extraction.lean) gives a finite $D>0$
such that for all sufficiently late $j$,

$$
0\le d_j\le D a_j,\qquad
d_j=\lim_{n\to\infty}\frac{-\log P_n(\beta_j)}{n}.
$$

Here $P_n$ is itself a logarithm. It is strictly positive for
$n\ge800$ at these cutoffs. The limit holds even if $d_j=0$.
When $d_j>0$, the supremum of the excited eigenvalue ratios on
the same even cubes converges to $e^{-d_j}$. These are two limits
at fixed $j$. No uniform convergence in $j$ is asserted.

[Theorem best_gap](Extraction.lean) gives a gap at any positive $m$
with $\limsup_j d_j/a_j\ge m$, including equality. In quantified
form, each $0<r<m$ must have infinitely many $j$ with $d_j>r a_j$.
**Positivity of this limsup is open.** There is no claim that this
rate equals the mass in the reconstructed theory.

[LocalLimit](LocalLimit.lean) now gives the pressure limit at **every**
$\beta>0$, with $\beta$ in place of $\beta_j$ in the definition of the
rate. See [the local trial function](#a-local-trial-function) below.
The sharper ceiling $D a_j$ still uses the extraction.

### Why the limits hold

* [Propagation](Propagation.lean) passes from one finite trace estimate
  to every large even cube. On side $2n$ take a dyadic multiple $t$ of
  the starting time with $t\le n<2t$. The intermediate trace bound
  gives $71s(t;2n)\le e^{-rt}$, where $s(t;L)$ denotes the excited
  sum at time $t$ on side $L$. Each ratio is then at most $e^{-r}$.
  Extending the trace to time $n$ preserves the rate.
* [PressureLimit](PressureLimit.lean) converts this to a bound on
  $P_n$. If $d_j=0$, Jensen's inequality and $Z\le1$ give the
  polynomial bound $P_n\le96\beta_j n^4$. Conversely, exponential
  decay faster than $d_j$ along any subsequence would give a finite
  estimate above the supremum.
* [Extremum](Extremum.lean) rules out a subsequence with gaps $g>d_j$
  when $d_j>0$. Start just below $d_j$ at $r>0$. Set $t=\lceil n/2\rceil$.
  Crossing from side $2t$ to $2n$ gives $s(t;2n)\le e^{-rt}$.
  A larger gap on that cube now gives $s_n\le e^{-rt-g(n-t)}$.
  This attains $(3r+g)/4$ on a sufficiently large cube, contradicting
  the supremum for $r$ close enough to $d_j$. See
  [ratio_limit](RatioLimit.lean).

### An alternative spectral test

[Theorem sparse_gap](Extraction.lean) requires just the following
at infinitely many $j$, for a fixed $m>0$. Put $g=m a_j$. At
arbitrarily large integers $t$ on the cube of side $4t$, require
every excited ratio to be at most $e^{-g}$ and $s(t;4t)\le e^{gt/2}$.
These two bounds are simultaneous. The second permits an exponentially
growing number of effective states. [Sparse](Sparse.lean) extends
to time $2t$ to get a positive starting rate $g/8$. The spectral
limit then gives $d_j\ge g$. Conversely every $0<g<d_j$ passes
this test. There is no proof that either bound holds in the required
regime.

## What would suffice using partition functions

For one **fixed** $m>0$, it suffices that infinitely many $j$ admit
one integer $n\ge800$, with no upper bound on $a_j n$, such that

$$
R_n(\beta_j)-1 \le \frac{84}{1765}\exp[-m a_j(n+4)].
$$

[Theorem test_gap](Sharp.lean) gives the semigroup contraction at
rate $m$ on the orthogonal complement of the vacuum and uniqueness of
the vacuum for this scalar reconstruction. **Existence of such an
$m$ is unproved.** The reverse implication is also unproved.

An alternative sufficient condition is [Tail](Tail.lean). For infinitely
many $j$, there may be a different finite $C_j$ and natural $p_j$ at
each cutoff. It suffices that at arbitrarily large $n$ at that cutoff

$$
P_n(\beta_j)\le C_j n^{p_j}\exp[-m a_j n].
$$

The polynomial is absorbed separately at each cutoff at every rate
strictly below $m$. Taking the limit in the norm inequality on the
same reconstructed space recovers $m$. This keeps the order of the
two limits. An estimate at a single $n$ with an unrestricted prefactor
would carry no information.

For comparison, [ShortSteps](../ShortSteps/Application.lean) assumes
$R_n\le23/22$ at $800\le n\le A/a_j$ for infinitely many $j$, for a
fixed positive integer $A$. With precisely this premise the rate here is

$$
\frac{200\log(1848/1765)}{201 A},
$$

more than 1500 times the previous conditional lower bound
$2\log(2^{18}/5041)/(262144 A)$. See [rate_comparison](Comparison.lean).
This comparison is between guaranteed rates under the same hypothesis.
The physical mass is unknown.

[SignCheck](SignCheck.lean) separates the two kinds of estimates in the
[local sign example](../ShortSteps/Comparison.lean). Under the calibration
there, every fixed $A$ eventually fails the bounded-size test at every
allowed length. Yet for each fixed nonnegative coupling and **every**
real $r$, this model's log ratio satisfies $10082 P_n\le e^{-rn}$ for
all sufficiently large $n$. Indeed it is at most $2 x^{8n^4}$ for a
fixed $0\le x<1$. The threshold in $n$ can depend on the coupling and
the rate. This example concerns sign variables only.

## Why the rate survives

Here $r=m a_j$ is the requested rate in lattice units.

* [Neutral](Neutral.lean) bounds every excited neutral eigenvalue using
  the ordinary periodic trace. The vacuum and any one additional slot
  occur in a positive sum. The ordinary top is bounded above both by
  the neutral vacuum value and by the normalization used for the slots.
  On each large cube use [S3′](../gapchain/GapChain/TheoremS.lean#L604)
  at a dyadic multiple $t$ of the test time. A seed with
  $5041s_n\le e^{-rn}$ gives a normalized neutral slot at most $e^{-r}$
  after taking a $t$-th root.
* [Separate](Separate.lean) and [Mixed](Mixed.lean) adapt the
  [Stage3](../gapchain/GapChain/Stage3.lean#L6521) and
  [Stage3b](../gapchain/GapChain/Stage3b.lean#L567) proofs. Only the
  vacuum covariance uses the target rate. A possibly much smaller
  positive Pfaffian rate controls errors in three means. Those errors
  vanish as volume tends to infinity at fixed cutoff and fixed separation.
  [Rates](Rates.lean) then applies the odd-time argument of Stage2.
* [Sharp](Sharp.lean) uses $u=e^{-r(n+4)}$. The inverse purity test
  gives $s_n\le u/42$ since $(84/1765)(1+1/42^2)=2/42$.
  The previous [fractional step](../ShortSteps/Grow.lean#L91)
  takes $n$ to $t=\lceil6n/5\rceil$ and gives
  $(42s_t)^5\le(42s_n)^6$. The inequality $5(t+4)\le6(n+4)$
  preserves the rate through arbitrarily many steps. Apply Tail.

## What holds without an upper estimate

The nontrivial reconstruction has a finite ceiling on possible gap
rates. Consequently there **exists** $D>0$ such that for all sufficiently
late $j$ and **all** $n\ge800$,

$$
R_n(\beta_j)-1 > \frac{84}{1765}\exp[-D a_j(n+4)].
$$

[Theorem ratio_floor](Sharp.lean) does not identify $D$. In particular
no uniformly bounded physical range can have pressure tending to zero
along these cutoffs. [Envelope](Envelope.lean) also proves this directly
with the weaker constant $1/10082$ for the log ratio.

[Sublinear](Sublinear.lean) addresses a different question at finite
bare coupling. Suppose there is no single $n=3\cdot2^N$ for which
$s_n\le1/150$ throughout $(0,B]$. Then at the first
obstruction $c$ every $P_{3\cdot2^N}(c)\ge1/256$. For each $R>0$
there is $D\ge1$ such that for every $N$ and every $2\le k\le2^N/D$
there is a positive $y\in(c-R,c]$ with $P_{3\cdot2^N}(y)\le16^{-k}$
and $P_{3\cdot2^N}^{(k)}(y)>(k/(128R))^k$. This gives a one-sided
derivative criterion for a uniform lattice gap on a compact coupling
range. No physical rate follows from the compact result alone.

## Scope of the derivative obstruction

A band at $i$ means that **each** integer order $k$ from $4^{q+i}$ through
$2\cdot4^{q+i}$ has a positive derivative exceeding $(k/512)^k$ at
some positive coupling at most $\beta_j$ with pressure at most $16^{-k}$.
Here the derivative is the $k$th derivative of $P_n$ with respect to
the bare coupling. The points may differ by order. [Physical](Physical.lean) finds $B>0$
and at every sufficiently late $j$ a $q$ with
$B n\le1/a_j<16 B n$, $n=24\cdot16^q$, for which more than half
of $0\le i<q$ have this property.

**Attempted route.** Try to lose the strict majority by replacing
$q$ by $q+r$ at a fixed larger size. [Exclusion](Exclusion.lean)
proves that for every fixed integer $B>0$ and natural $r$, on any
admissible extraction with Inputs and Rich, SparseLater is false.
The quantifier is over lattice sizes and derivative bands of the whole
partition ratio. There is no assertion about local terms or individual
field modes. The formal sufficient implication in Physical therefore
cannot supply the missing upper bound here.

The proof uses the uniform pressure lower bound on bounded physical
lengths and [many_of_level](Contacts.lean). The latter needs only
$P_n\ge16^{-4^q}$, which eventually follows even at any such enlarged
size. This argument is independent of whether a scalar gap exists.
A growing shift $r_j$ can evade the bounded-size step.

[OrderScale](OrderScale.lean) treats some growing shifts. Take integers
$p\ge2$ and $q\ge448$ with $\beta_j\le 3q/2$. Use
$n=24\cdot4^{p+q}$, starting the $q$ bands at $4^{p+i}$ instead.
For a certain $D>0$, at all sufficiently late cutoffs the strict
majority holds simultaneously for every such pair satisfying
$D a_j n/4^p\le1$. Here $p$ can be arbitrarily large. Conversely,
loss of the majority with $m a_j n/4^p\le1$ at infinitely many
cutoffs would give the scalar gap at rate $m>0$. These assertions
use different quantifiers on the rate. There is no proof that this
loss ever occurs, or that a gap requires it.

## Counting excited states

On a cube of side $b$ let $N_b(E)$ count excited ratios at least
$e^{-E}$ with multiplicity. For every $\beta>0$, use [finite_rate](LocalLimit.lean)
in [counting_iff](CountRate.lean) to characterize $d>r$ for any
$r\ge0$. It suffices and is necessary to find one integer $t\ge800$
with $2r\le t^2$ and, for $C=\lceil288\beta+2\rceil$,

$$
e^{-k} N_{t+1}((k+1)/t) \le \frac{e^{-rt}}{2^{21}Ct^6}
\qquad (k=0,\ldots,Ct^3-1).
$$

The number of inequalities is finite. Proving them still requires
bounds on the Wilson spectrum. [WilsonCount](WilsonCount.lean)
controls the omitted tail by a short trace and [Aspect](Aspect.lean)
changes the three spatial sides from $t+1$ to $2t$.

Alternatively take a positive integer $s$ such that on some cube of
side $2n$, $n\ge\max(800,36s)$, one has
$1+N_{2n}(E)\le e^{sE}$ for all $E\ge0$.
[CountPhysical](CountPhysical.lean) gives $d\ge\log(2)/(2s)$.
Along the extraction with richness, $a_j s$ is bounded *below*
by a positive constant for every such choice at late cutoffs.
An **upper** bound $a_j s\le\log(2)/(2m)$ infinitely often would
prove the scalar gap at $m>0$ and uniqueness of its vacuum.
No such upper bound has been proved here.

## Direct Wilson kernel estimates

* At each $\beta>0$, [finite_ratio](WilsonGap.lean) bounds every
  excited ratio on a valid spatial box of $V$ sites by
  $(1-e^{-3\beta V})/(1+e^{-3\beta V})$. This tends to one as $V$ grows.
* For $0<\beta\le 1/80$, [strong_gap](Strong.lean) gives a gap of at
  least $\log(5/3)/3$ in lattice units on **every** periodic spatial
  cube of side at least six. Six edge matchings and Haar symmetry
  control the one-step kernel at side six. Its excited trace at time
  three is at most $1/210$. The [doubling argument](../ShortSteps/Double.lean)
  propagates the estimate. The calibrated $\beta_j$ diverge.
* For sufficiently large $\beta$, [rank_one_limit](FactorLimit.lean)
  bounds the quality of any pointwise product comparison on boxes
  with even first side at least two. If
  $rK(u,v)\le p(u)q(v)\le 2K(u,v)$ for the one-step kernel and all
  slices, with $r\ge0$, then $r\le 2e^{-\beta V/8}$.
  [calibrated_factor](Pointwise.lean) gives $r\le 2a_j^k$ at late
  cutoffs on every cube of side $2n$ for integers $n>0$, $k\ge0$
  with $3k\le n^3$. The proof compares the identity slice with
  alternating centre signs. It gives no upper bound on the gap.

## Integrating spatial links one by one

[StripGap](StripGap.lean) gives an additional range of positive lattice
gaps. For $0<\beta<1/14$, every rectangular spatial box with sides at
least three and the large-volume pressure rate have the lower bound
$\log((1-13\beta)/\beta)$. The [proof guide](Elimination.md) explains
which estimates survive the gauge average. The fourth-power estimate
below has the sharper asymptotic behavior as $\beta\to0$.

## The strong coupling coefficient

For $0<\beta\le 1/63$ put $r=3(32\beta)^4$ and $\eta=r/(1+r)$.
[FourthRate](FourthRate.lean) gives, on every cube of side $L\ge6$,

$$
0<-\log(5\eta)\le G(\beta,L)<D_\beta,\qquad
-\log(5\eta)\le d(\beta)\le D_\beta.
$$

Here $D_\beta$ is the [local ceiling](#a-local-trial-function).
In particular, with $c=\min(1/2,e^{-16}\kappa/(32\cdot24\cdot8192))$
and $C=15\cdot32^4$, the pressure rate satisfies

$$
c\beta^4\le e^{-d(\beta)}\le C\beta^4.
$$

[FourthLimit](FourthLimit.lean) gives
$d(\beta)/\log(1/\beta)\to4$ along every positive sequence tending
to zero. The volume limit in the definition of $d$ is taken first.
This coefficient is for the **strong coupling** end. The continuum
calibration goes to the other end, $\beta\to\infty$.

1. Fix both spatial slices on the cube of side six. Write $X$ for
   the sum of the 648 temporal half traces, with Haar vertex gauges.
   A sign change on one sublattice sends $X$ to $-X$.
   Distinct edges have different endpoint sets, so flipping a
   vertex in just one of them cancels the mixed second moment.
   [SixDiagonal](SixDiagonal.lean) gives $\mathbb E X^2=648\kappa$,
   independent of the slices.
2. Set $M(t)=\mathbb E\cosh(tX)$. The six matchings give
   $M(1/32)\le7$. In the [cosh series](CoshRemainder.lean), the
   terms after degree two shrink by at least the fourth power
   of the reduction in the argument. Thus
   $A\le M(\beta)\le A+2r$, where $A=1+324\kappa\beta^2$.
3. [SixRemainder](SixRemainder.lean) replaces $M(\beta)$ by the
   constant $A(1+\eta)$, with relative error at most $\eta\le1/6$.
   After restoration of the spatial factors and the action offset
   this gives a rank one comparison with the same relative error.
   [RelativeSquare](RelativeSquare.lean) bounds the squared
   Hilbert–Schmidt norm of $T$ by $(1+36\eta^2/35)\|T\|^2$.
   Remove the top slot. Each remaining ratio is at most $\eta$,
   so [FourthSeed](FourthSeed.lean) gives $s_3\le36\eta^3/35$.
4. [DyadicRate](DyadicRate.lean) retains the starting estimate
   $90s_3\le(5\eta)^3$ at every doubling. Intermediate spatial
   sizes are covered by the three successive changes of side in
   [Double](../ShortSteps/Double.lean). In the definition of
   $d$, any strictly smaller positive rate absorbs the fixed
   prefactor for sufficiently large dyadic sizes.

## Weak coupling on a fixed box

Fix a periodic spatial box $R$ with each side at least three. Write
$V$ for its number of vertices, $Z(t)$ for the ordinary partition
function with time period $t$ and $S(t)$ for the sum of the $t$th
powers of its excited eigenvalue ratios. Then
[fixed_box_limit](BoxLimit.lean) gives, for each $\varepsilon>0$,

$$
0 < \operatorname{gap}_{\mathrm{lattice}}(\beta,R) < \varepsilon
\qquad\text{for all sufficiently large }\beta .
$$

The threshold depends on $R$. Holding $R$ fixed in lattice units
while shrinking the mesh makes its physical size shrink. The result
leaves the gap in the physical large-volume limit open.

1. For any two slices, [Orbit](Orbit.lean) proves at least one of the
   eight spatial centre translates of the first is outside the gauge
   orbit of the second. Otherwise the relative gauges have trace zero
   at the origin for each distinct pair, yielding eight independent
   $2\times2$ matrices over $\mathbb C$. Compactness gives a positive
   minimum cost $\delta_R$ for at least one choice of translate.
2. For the kernel $K_t$ of $T^t$, set $A=K_t(u,v)K_t(x,y)$ and
   $B=K_t(u,y)K_t(x,v)$. A simultaneous shift of $u,v$ preserves $A$.
   [Shifted](Shifted.lean) shows that some such shift makes
   $B\le e^{-\beta\delta_R/t}$. The squared determinant integrates
   to $2(Z(2t)^2-Z(4t))$ by [Swap](Swap.lean) and
   [SpectralMass](SpectralMass.lean). Thus [Cold](Cold.lean) gives

   $$
   96 Z(4t) \le 91 Z(2t)^2 + 30 e^{-2\beta\delta_R/t}.
   $$

   For each fixed $n\ge3$, [Crossings](Crossings.lean) gives
   $P_n>\log(1+1/22)$ at sufficiently large $\beta$ and proves
   existence of all the [first crossings](../ShortSteps/Ladder.lean).
3. For $\log\beta\ge1$, [LogVolume](LogVolume.lean) gives
   $\log Z(t)\ge-352 V t\log\beta$ and
   $1+S(3)\le e^{1056 V\log\beta}$. With $C=1056V+64$,
   [Slow](Slow.lean) gives $S(2t)>1/42$ for integer $t\ge3$
   satisfying $C t^2\log\beta \le \delta_R\beta$.
   Taking $t$ large enough also to have $C\log\beta\le\varepsilon t$
   forces an individual ratio above $e^{-\varepsilon}$ by the bound
   on $S(3)$. Both conditions hold for a suitable $t$ at late $\beta$
   on each fixed box.

## Growing cubes

Here $L$ is the spatial side in lattice units. The constants below
are independent of $L,t,\beta$ and $r$. The argument gives existence
of the constants without computing them.

- [SideCost](SideCost.lean) gives $\delta=cL$ on every cube for one
  $c>0$. At a vertex take the three holonomies of straight spatial
  loops winding once. Each of the eight translates acts by the
  corresponding three signs, and a gauge transformation acts by
  simultaneous conjugation [at the basepoint](Winding.lean).
  [Holonomy](Holonomy.lean) uses compactness on this fixed space of
  triples to bound the sum of the eight costs below by $d>0$.
  Summing over basepoints gives $dL^3$. In the other direction
  [LineCost](LineCost.lean) bounds the sum by $L^2$ times the sum of
  the eight link actions. This gives $c=d/8$.
- [Growing](Growing.lean) takes $L\ge3$, $\beta>0$ and
  $\log\beta\ge1$. For $t\ge3$, it proves
  $S(2t)>1/42$ whenever $A L^2 t^2\log\beta\le\beta$.
  For $0<r\le1$, it gives the stronger spectral conclusion

  $$
  K L^8(\log\beta)^3 \le \beta r^2
  \quad\Longrightarrow\quad
  0<\operatorname{gap}_{\mathrm{lattice}}(\beta,L)<r .
  $$

  Indeed $t=\lceil1120 L^3\log\beta/r\rceil$ is long enough to
  suppress the bound on $S(3)$ and still meets the trace condition
  for $K=1121^2 A$.
- [FirstBound](FirstBound.lean) takes $L=2n$ and $t=n$ in the trace
  estimate. At $\beta=C n^4\log n$ the pressure exceeds the upper
  threshold for every size $n$ in the ladder. The first crossing
  thus obeys $\tau_k\le C n_k^4\log n_k$, regardless of later
  recrossings.

The spectral estimate gives collapse in lattice units along growing
cubes with $L^8(\log\beta)^3/\beta\to0$ as $\beta\to\infty$.
It does not reach boxes whose side is of order the inverse mesh in
the calibrated extraction. The pressure argument needs a lower
bound on the delay between crossings for the physical application.

## The first excitation and the centre shifts

For the ordinary SU(2) Wilson transfer on a spatial cube of side
$L\ge3$, write $T$ for the operator, $\lambda=\|T\|$ and
$G$ for the gap in lattice units. For some universal $K\ge1$ and
every $\beta>0$, [QuadraticGap](QuadraticGap.lean) proves

$$
0<r\le1,\qquad K L^2\le \beta r
\quad\Longrightarrow\quad
\exists i,\ \rho_i>e^{-r}
\quad\Longrightarrow\quad 0<G<r.
$$

Here $\rho_i$ runs over the excited eigenvalue ratios, including
multiplicities. In particular the gap tends to zero if
$L^2/\beta\to0$. Taking $r=1/n$ on side $2n$ yields a pressure
above $\log(1+1/22)$ for all $n\ge3$ and $\beta\ge 4 K n^3$.
Thus the [first crossings](Crossings.lean) satisfy $\tau_k<C n_k^3$
for some $C>0$. The first argument uses compactness. A second
argument below gives $K=1152$.

1. [Complement](Complement.lean) uses the enumerated positive
   slots and Parseval to bound the transfer on the orthogonal
   complement of its top vector. [Vacuum](Vacuum.lean) smooths
   the modulus of a top vector and sums over the eight centre shifts.
   The resulting $u$ is continuous, nonnegative, nonzero and
   invariant under the shifts, with $Tu\ge\lambda u$.
2. If all excited ratios are at most $q<1$, multiplication by a
   centre-odd $F$ takes $u$ into the complementary subspace.
   By [Energy](Energy.lean) the integral of $(F(x)-F(y))^2$ against
   $u(x)T(x,y)u(y)$ is at least $2(1-q)\lambda\|Fu\|_2^2$.
3. [OddTests](OddTests.lean) uses differences of minimum losses
   to a reference triple before and after a sign change. A fixed
   finite family has sum of squares bounded below at every triple.
   Each test has its own sign change. Applying these tests to the
   three winding holonomies and summing over basepoints gives a
   lower bound proportional to $L^3$. [LineTests](LineTests.lean)
   bounds the total squared change by a constant times $L^2 A$,
   where $A$ is the temporal action between the slices in any frames.
4. [WindingScale](WindingScale.lean) first proves the weaker
   estimate with $K L^2\log\beta$ for $\log\beta\ge1$ by bounding
   $-\log\lambda$. [ActionMean](ActionMean.lean) removes this loss.
   Let $M$ pair a kernel with $u$ at each end after two independent
   gauge averages and multiplication by the spatial half weights.
   Set $k=e^{-\beta A}$. For each matrix coordinate scaled by
   $\sqrt{\beta/2}$, with endpoint difference $D$,
   [GaussianShift](GaussianShift.lean) and
   [GaussianBound](GaussianBound.lean) show positivity on the kernel

   $$
   k\left[2-e^{-s^2/2}(e^{sD}+e^{-sD})\right]
   $$

   by taking the difference of translated Gram features.
   Divide the inequality by $s^2$ and let $s\downarrow0$ to obtain
   $M(D^2 k)\le M(k)$. The sum of $D^2$ over the eight real entries
   per link equals $2\beta A$, so $\beta M(A k)\le4|E|M(k)$
   for $|E|=3L^3$ edges. Combining the estimates in
   [WindingAction](WindingAction.lean) gives $\beta(1-q)\le C' L^2$.

### Explicit constants from five products

At each vertex take $W=(1,X,Y,Z,XY)$ where $X,Y,Z$ are the three
winding matrices. Use the real and imaginary parts of
$\operatorname{tr}(W_i W_j^{-1})$ for all ordered pairs $i\ne j$.
Each pair changes sign under at least one axis flip because the
two words have different parities. Put the four complex entries
of each $W_i$ in a row of a matrix $A$. Then
$\operatorname{tr}(A^*A)=10$, so Cauchy-Schwarz bounds
$\operatorname{tr}((A^*A)^2)$ below by $10^2/4$. The five diagonal
terms of the squared norm of $AA^*$ contribute 20. Thus
[FrameBound](FrameBound.lean) gives at least 5 from the tests.

[WordCost](WordCost.lean) bounds their total squared change by
480 times the sum of three link losses between triples.
[ConcreteGap](ConcreteGap.lean) applies the same action estimate
with mass $5L^3$ and cost $480L^2$. If all excited ratios are at
most $q<1$, then $\beta(1-q)\le576L^2$. In particular,

$$
r>0,\qquad 576L^2(1+r)\le\beta r
\quad\Longrightarrow\quad 0<G<r.
$$

With $L=2n$ and $r=4/n$, [ConcretePressure](ConcretePressure.lean)
gives $P_n(\beta)>\log(65/64)$ for $n\ge3$ and
$\beta\ge576 n^2(n+4)$. Hence $\tau_k<576 n_k^2(n_k+4)$.

### A linear bound in the winding length

[LinearGap](LinearGap.lean) and
[QuadraticCrossing](QuadraticCrossing.lean) improve the powers
of the side for weak coupling. On the same cubes, for $r>0$,

$$
9216 L(1+r)\le\beta r \quad\Longrightarrow\quad 0<G<r,
\qquad
\tau_k<4608 n_k(n_k+4).
$$

Thus $G$ goes to zero even along growing cubes with $L/\beta\to0$.
The crossing bound uses the high pressure test at $r=4/n$,
$L=2n$. It still leaves the delay between crossings open.

For this proof use the same five words at a **single** vertex.
The improvement is in the estimate of the mean squared change
of a path. Use eight real matrix entries per link. Write $a=\beta/2$.
For a single link with vectors $x,y$ of entries,
[LinkJet](LinkJet.lean) gives a positive Gram kernel with an extra
index for the undifferentiated feature and one for each derivative,

$$
e^{a x\cdot y}
\begin{pmatrix}
1 & x_j\\
y_i & y_i x_j + a^{-1}\delta_{ij}
\end{pmatrix}.
$$

This follows by taking differences at a displacement $h/a$ and
dividing by $h$. [ArraySlope](ArraySlope.lean) takes the uniform
limit for the mixed differences, including the diagonal correction.
No derivative of a Wilson probability measure is used.

Tensor the arrays over the distinct links of the path. A real
coordinate $F$ of the matrix product is multilinear. Use its
coefficients on the derivative indices and $-F$ on the unshifted
feature. [WordChange](WordChange.lean) and [WordGram](WordGram.lean)
expand the resulting positive kernel. Relative to the exponential
factor its value is

$$
-(F(x)-F(y))^2 +
\sum_{\sigma\ne\varnothing} a^{-|\sigma|} F(x_\sigma)F(y_\sigma).
$$

Here $\sigma$ selects a subset of links and a real coordinate
at each selected link. At those links insert the corresponding
matrix unit or its multiple by $i$. Every resulting product has
columns of Euclidean norm at most one by [MatrixCap](MatrixCap.lean).
Hence the sum is at most $(1+16/\beta)^L-1$ for a winding of length
$L$. Multiply back the positive Gram kernel of the unused links.
[PathVariance](PathVariance.lean) gives

$$
M((F(x)-F(y))^2 k)\le ((1+16/\beta)^L-1) M(k).
$$

This estimate needs identical nonnegative endpoint weights.
It does not assume independent increments along a winding.
The eight squared changes sum to four times the link loss for
the **product** matrix. The three paths therefore cost at most
$6((1+16/\beta)^L-1)M(k)$ in total loss. The five-word bound
and the complementary spectral estimate give
$1-q\le 288((1+16/\beta)^L-1)$ when all excited ratios are at
most $q<1$. For $\beta\ge32L$ the parenthesis is at most
$32L/\beta$. This proves the stated upper bound. The physical
gap requires a lower bound along a different scaling of the boxes.

### Which modes can be slower than the sheet estimate?

For a centre flip in $k$ directions, [OddDecay](OddDecay.lean)
bounds the Rayleigh quotient on continuous real odd functions
by $\lambda\exp(-L e^{-2\beta k L^2})$. The proof fixes one
endpoint and integrates over the other endpoint and the temporal
gauge. A [change of gauge](MovingSheet.lean) can move the same
flip to any one of the $L$ heights. The weights changed at
different heights have disjoint support on the temporal links.

For each such involution $S$, the weight $W$ can be multiplied
by $(W-W\circ S)/(W+W\circ S)$ without changing its integral
against an odd function. The discarded part is even.
[SheetAverage](SheetAverage.lean) proves the simultaneous
insertion identity. [LayerLoss](LayerLoss.lean) bounds the product
using the average number $k L^2$ of changed temporal links.

Write $r_* = L e^{-2\beta L^2}$. Applying the inequality to
differences under the three individual flips gives two conclusions.

- [EvenSpectrum](EvenSpectrum.lean) shows that every enumerated
  ratio above $e^{-r_*}$ has a nonzero continuous real eigenfunction
  invariant under every centre flip and orthogonal to the vacuum.
- [EvenGap](EvenGap.lean) proves for $0<r\le r_*$ and any nonzero
  real continuous top eigenfunction $u$ that $G\ge r$ is equivalent
  to $\langle f,Tf\rangle\le e^{-r}\lambda\|f\|_2^2$ for every
  continuous real centre-invariant $f$ orthogonal to $u$.

The invariant inequality remains open at the physical rate.
Also $r_*$ tends to zero as $L$ grows at fixed positive $\beta$.
Neither the sheet estimate nor the upper bound on $G$ supplies
a positive large-volume rate in units of the mesh.

## A local trial function

Fix $\beta>0$. For any rectangular box with all sides at least 3,
write $G$ for the ordinary SU(2) Wilson transfer gap in lattice units.
Let $\kappa$ be the normalized Haar integral of the square of the real
half trace on SU(2). It is positive by continuity at the identity.
Define

$$
w=\min\left(\frac12,\frac{(\beta/2)^4}{24\cdot8192}\right),\qquad
b=\kappa w e^{-16\beta},\qquad
D_\beta=-\log\min(1/2,b/2).
$$

[LocalCeiling](LocalCeiling.lean) gives $0<G<D_\beta$, uniformly
in the spatial sides. [LocalLimit](LocalLimit.lean) gives
$10082 P_n(\beta)>e^{-D_\beta n}$ for all $n\ge3$. In particular
the set in the definition of the rate is bounded above, so
[counting_iff](CountRate.lean) applies at every positive $\beta$.
The pressure limit $d(\beta)$ exists in $[0,D_\beta]$. If
$d(\beta)>0$, [ratio_limit](RatioLimit.lean) applies as well.

Take a continuous nonnegative vacuum $u$, the half trace $F$ around
one [plaquette](Plaquette.lean), and $H=F-\alpha$ where $\alpha$ is
the mean of $F$ against $u^2$ normalized to mass one.
Write $B(f,g)=\langle f,Tg\rangle$.

1. [OneLink](OneLink.lean) counts four incident spatial plaquettes
   and one temporal link. A left translation on one link can reduce
   a kernel row by at most a factor $e^{-6\beta}$. The top eigenvector
   equation gives the same comparison almost everywhere for $u$.
   Averaging the squared norm of $Hu$ over this translation and
   using [HaarVariance](HaarVariance.lean) gives
   $\|Hu\|^2\ge d\|u\|^2$ with $d=\kappa e^{-12\beta}$.
2. Expand the exponential of the score on the four temporal
   links of the plaquette. In the order of positive semidefinite
   kernels, [GramEntries](GramEntries.lean) bounds $F(x)F(y)$ by
   $4096 Q(x,y)^4$ where $Q$ sums the dot products of the real
   entry vectors of those four links. [GramSeries](GramSeries.lean)
   reserves terms of degrees zero and four of $\exp(\beta Q/2)$
   to dominate $wH(x)H(y)$. All other terms remain positive
   semidefinite.
3. After multiplication by the remaining kernel and independent
   gauge averages, the test factors pull out by gauge invariance.
   The resulting test $H^2u$ is nonnegative. This permits a pointwise
   comparison after dropping the four scores, retaining all constant
   action offsets. [LocalForm](LocalForm.lean) obtains
   $B(Hu,Hu)\ge w e^{-4\beta}B(H^2u,H^2u)$.
4. Positivity on $H^2u-du$ gives
   $B(H^2u,H^2u)\ge d\|T\|\|Hu\|^2$. Since $Hu$ is nonzero and
   perpendicular to $u$, [LocalLevel](LocalLevel.lean) shows that
   any common upper bound $q<1$ on the excited ratios has $q\ge b$.

This controls how fast pressure can vanish. A lower bound on the
decay rate still needs an upper estimate on pressure.

## Boundary conditional entropies

For $t\ge2$ transfers take the ordinary cylinder kernel $k(x,y)$
on a spatial cube of side $4t$. The Lean index for the cylinder
is $t-1$. Its squared mass $M=\int k^2$ is $Z_\beta(2t;4t)$.
Choose any strictly positive continuous reference $q(y)$ and order
the final links. At a link $e$ replace $k,q$ by

$$
K=\sqrt{\int k^2\,dy_e},\qquad Q=\sqrt{\int q^2\,dy_e}.
$$

Charge $\int k^2\log(kQ/(qK))$ before each replacement, with
normalized Haar measures throughout. Write $C$ for the sum of
these charges. Dividing one charge by $M$ gives half the mean
relative entropy between the two conditional laws of that link.
The first boundary and the other remaining final links are held
fixed. The reference ignores the first boundary.

* [EntropyPositive](EntropyPositive.lean) proves every charge
  nonnegative. [EntropyRow](EntropyRow.lean) uses the chain identity
  to produce $u(x)$ with $\|u q\|_2^2=M$ and
  $M-C\le\int k u q\le\|T\|^t\sqrt M$.
  Consequently if $C/M\le\varepsilon\le1/400$, then the excited
  sum $s_{2t}$ is at most $5\varepsilon/2$ by
  [EntropyTrace](EntropyTrace.lean).
* In the other direction, [ChainThermal](ChainThermal.lean) gives
  one row $q(y)=k(x_0,y)$ for which **every** order has
  $C/M\le(32\beta |E|+12)s_{2t}$. Here $|E|$ counts spatial
  links. [PickRow](PickRow.lean) chooses the anchor by integrating
  the squared two-by-two determinant. [CrossRatio](CrossRatio.lean)
  bounds the logarithm of the cross ratio by $2\beta |E|$ using
  only the final transfer. This controls the cost of a small
  denominator in [EntropyUpper](EntropyUpper.lean).

For $r>0$, [BoundaryTest](BoundaryRate.lean) asks for one $t$,
one full ordering and one reference with $400 C\le M e^{-2tr}$.
A pass gives a lattice gap of at least $r$ on all cubes of side
at least $4t$ and $d(\beta)\ge r$. Conversely every
$0<r<d(\beta)$ passes on all sufficiently large cubes of this
form by [BoundaryBelow](BoundaryBelow.lean). The size threshold
can depend on $\beta$ and $r$.

[BoundaryGap](BoundaryGap.lean) gives the scalar gap and vacuum
uniqueness **if** the test passes for $r=m a_j$ with a fixed
$m>0$ at infinitely many calibrated cutoffs. The version requiring
each smaller positive mass is equivalent to the hypothesis of
[best_gap](Extraction.lean). The calibrated estimate remains open.

### Reading one link

The choice $q(y)=(\int k(x,y)^2\,dx)^{1/2}$ minimizes every partial
sum, by the exact splitting in [Mutual](Mutual.lean). Use the
probability density $k(x,y)^2/M$. Let $X$ be the entire initial
boundary and $Y$ the final boundary. For a set $H$ of observed
final links and a remaining link $e$, the normalized charge is

$$
j(e,H)=\tfrac12 I(X;Y_e\mid Y_H).
$$

The Lean definition [linkCost](Mutual.lean) takes a list of links
to integrate out before testing $e$. These are the links outside
$H\cup\{e\}$. Divide by $M$ to get $j$. The conditional information
averages over the observed values, including $X$.

Write $n=2t$ and $N=24 n^3$ for the time period and spatial link
count on side $2n$. Put $J_n=\sup_{e,H}j(e,H)$, called
[linkPeak](Peak.lean) at index $t-1$. For every $\beta>0$,

$$
0<J_n\le\min(12\beta,(32\beta N+12)s_n),\qquad
\lim_{n\to\infty,\ n\ {\rm even}} -\frac{\log J_n}{n}=d(\beta).
$$

[LinkRatio](LinkRatio.lean) and [LinkCeiling](LinkCeiling.lean)
bound the log change of each amplitude under a single link move
by $6\beta$, even after integrating out any number of links.
[LinkSignal](LinkSignal.lean) proves the thermal bound. For $r>d$
one must have $400 N J_n>e^{-rn}$, since otherwise the full sum
passes the test. For $0<r<d$ the common reference row bound gives
$400 J_n\le e^{-rn}$ eventually. These statements and the uniform
ceiling prove [PeakLimit](PeakLimit.lean).

[PeakGap](PeakGap.lean) quantifies what this requires at physical
scale. For the rich calibrated extraction there is a finite $D>0$
so that at every sufficiently late cutoff and for every even $n\ge4$
with $a_j n\le T$,

$$
a_j^3 e^{-DT}<9600 T^3 J_n(\beta_j).
$$

For a fixed $T>0$ a sufficient **upper** estimate at infinitely
many cutoffs is $19200 T^3 J_n(\beta_j)\le a_j^3$ at just one
such $n$ per cutoff. This would give the scalar gap $(\log 2)/T$
and uniqueness of its vacuum. The lower bound rules out a
little-oh estimate relative to $a_j^3$ at bounded physical time.
It leaves the dependence on $T$ of the relevant coefficient open.

It also suffices to take **one ordering** and check only its $N$
positions. Integrate away links in that order. At each link $e$,
take $H$ to be the links after it. If on infinitely many cutoffs
some even $n\ge4$ and ordering give
$400N j(e,H)\le e^{-m a_j n}$ throughout, then the scalar
gap is at least $m>0$. Conversely, for some $D>0$ and all late
cutoffs of the rich extraction, every ordering on every such cube
has a position with $400N j(e,H)>e^{-D a_j n}$. This witness
can depend on the cutoff, cube and ordering. The estimates use
the ordinary Wilson transfer, including all electric sectors.

### Interactions between two links

[PairRate](PairRate.lean) tests one link on **each** boundary.
Choose two full orders. For each pair of positions, integrate
out the earlier links on both sides, always on the squared
amplitude. Write $k$ for the square root of this current density.
It still has squared mass $M=Z_\beta(n;2n)$. Let $f$ be the
initial link and $e$ the final one. Put

$$
A=(\int k^2\,dy_e)^{1/2},\quad B=(\int k^2\,dx_f)^{1/2},\quad
C=(\iint k^2\,dx_f\,dy_e)^{1/2},\qquad p=AB/C.
$$

[Recouple](Recouple.lean) shows that $p^2$ has the same marginal
as $k^2$ on dropping either link. It makes the two links independent
conditional on all other remaining links. Write

$$
D=\int k^2\log(k/p),\qquad
E(h)=\int (k^2+p^2)(\log k-h)^2 .
$$

Here $D/M$ is half the conditional mutual information. Allow
$h$ to be the sum of two continuous functions, one independent
of $e$, the other independent of $f$. They can depend on the
other retained links. [Additive](Additive.lean) and
[PairFit](PairFit.lean) give

$$
D\le E(h),\qquad E(\log p)\le4(1+12\beta)^2 D.
$$

The first inequality follows from $\log u\le u-1$ and two squares.
The integrated correction $(k^2-p^2)(h-\log p+1/2)$ vanishes
by marginal matching. For the second, the one-link bound controls
$|\log(k/p)|$ by $12\beta$. [Rectangle](Rectangle.lean) gives
another explicit choice of $h$. Fix reference values $a,b$ of
the two links, suppress the remaining arguments, and use the residual

$$
\log k(x,y)-h(x,y)=
\log \frac{k(x,y) k(a,b)}{k(a,y) k(x,b)} .
$$

[BothLinks](BothLinks.lean) compares the pair costs to the
one-link costs. If at every pair there is an allowed $h$ with

$$
E(h)/M\le e^{-rn}/(400 N^2),
$$

the one-link test passes along the chosen final order. This gives
$d(\beta)\ge r$ for $r>0$. Every strict rate $0<r<d(\beta)$
passes on all sufficiently large even periods. Here $N=24n^3$.
This equivalence allows *any* additive fit in the specified class.
It does not require the explicit four-point residual to be small.

[PairGap](PairGap.lean) gives the scalar conclusion if the
estimate holds at $r=m a_j$ for infinitely many calibrated
cutoffs, with some orders and even period at each cutoff.
For the rich extraction some finite $D_0>0$ fails at $r=D_0 a_j$
for every pair of orders and every even period at least four
on all sufficiently late cutoffs. Thus at bounded physical time
even the best possible fits cannot have uniformly $o(a_j^6)$
normalized squared error. The sufficient coefficient at one
physical scale remains open.

### Summing over both orders

[OrderedSum](OrderedSum.lean) proves an exact identity for two
full orders. The sum of the $N^2$ charges $D$ above equals the
cost against the final marginal. After division by $M$ this
equals half the mutual information of the two entire boundaries.
For each position use the conditional density for **that**
position. In particular the orders specify the variables being
integrated out on both sides.

Write $\mathcal E(H)=\sum_{f,e} E_{fe}(h_{fe})$ for any family of
allowed approximations and $H_0$ for the choice $h=\log p$ at
each position. [TotalError](TotalError.lean) gives

$$
\mathcal E(H_0) \le 4(1+12\beta)^2\sum_{f,e}D_{fe},\qquad
\sum_{f,e}D_{fe}\le\mathcal E(H).
$$

These bounds allow concentration on a few pairs. The comparison
constants are independent of the number of links. [TotalRate](TotalRate.lean)
shows that on a single even period $n\ge4$, with spatial side
$2n$, the inequality

$$
400\,\mathcal E(H) \le e^{-rn} Z_\beta(n;2n)
$$

implies $d(\beta)\ge r$ for $r>0$. At each fixed $\beta>0$,
every strict rate $0<r<d(\beta)$ is attained on all sufficiently
large even periods by $H_0$ for every pair of orders.

[TotalGap](TotalGap.lean) gives two ways the scalar conclusion
would follow along the extraction.

* Use $r=m a_j$ for a fixed $m>0$ and pass the inequality
  infinitely often, with period and orders allowed to vary.
  This gives the gap $m$ and uniqueness of the vacuum.
* For some $T>0$, infinitely often find one even $n\ge4$ with
  $n a_j\le T$, full orders and $800\,\mathcal E(H)\le Z$.
  This gives the gap $\log(2)/T$ and uniqueness of the vacuum.

Both estimates are open. Indeed, for the extraction with richness
there is a finite $D_0>0$ such that eventually, for **all** even
periods $n\ge4$, orders and allowed fits,

$$
400\,\mathcal E(H)> e^{-D_0 a_j n} Z_{\beta_j}(n;2n).
$$

At bounded physical time the normalized total error therefore
has a positive lower bound. The second test asks for a small
constant at one suitable physical scale.

[Gauge invariance](Elimination.md#stopping-at-both-ends) allows
both orders to stop with a tree of $V-1$ visible links. The exact
sum of charges and the sufficient test with factor 400 then use
only $(2V+1)^2$ positions for $V$ spatial sites, at all couplings.

There is a [test with no logarithms in the error](Elimination.md#a-spectral-test-using-only-squared-amplitudes).
At each marked pair integrate $(k-p)^2$ for the current amplitude
$k$ and the recoupled amplitude $p$. Write $S_n$ for their sum.
[SquareTrace](SquareTrace.lean) gives
$1-1/\sqrt{1+s_n}\le8S_n/Z$, while
[SquareReverse](SquareReverse.lean) gives $S_n/Z\le I_n$.
For a fixed $T>0$ the open estimate $1400 S_n\le Z$ at an even
$n\ge800$ with $a_j(n+4)\le T$ infinitely often suffices for
the scalar gap $\log(2)/T$ by [SquareGap](SquareGap.lean).
[SquareRate](SquareRate.lean) gives the strict-rate equivalence
at fixed coupling.

A [two-copy sufficient test](Elimination.md#two-copies-with-the-same-exterior)
takes two independent draws of the marked pair given the exterior.
Let $A$ be the product of their amplitudes and $B$ the product
after exchanging the two final-link values. At the same bounded
physical time, it suffices to bound the sum over marked positions
of the expectations of $(1-B/A)_+^2$ by $1/2800$.
[SwapScale](SwapScale.lean) gives a positive lower bound for that
sum at each fixed physical time bound on the rich extraction.
The required upper estimate is open.

[FaceOrder](FaceOrder.lean) leaves a local plaquette detour
for all but the last three marked links on each end.
[The proof guide](Elimination.md#which-of-the-two-marked-links-have-a-local-alternative-path)
gives the counting argument and the resulting estimate under the
original two-boundary law.

For every $\beta\ge0$, [wilson_face_second](MarkedSpace.lean)
bounds the second moment of $\beta$ times the loss of any
plaquette by $32\exp(2)$ on four-tori with all sides at least
two. See [the proof and the remaining estimate](Marked.md).

[Rotating a straight segment](Turns.md) bounds the entire
contribution of pairs involving the last three positions by
$64(108\beta/m)^2 Z$ for dyadic $m$ shorter than each side,
provided $108\beta/m\le1/4$. On the standard cube, the remaining
[sufficient test](LocalGap.lean) involves only pairs for which
a unit plaquette is visible at both ends.
On the [calibrated sequence](Turns.md#calibrated-physical-times)
the omitted sum divided by $Z$ tends uniformly to zero for physical
times bounded below by a positive constant. The local sum
itself has a positive lower bound in a fixed physical window
on the rich extraction.

### Information at two time separations

Fix a spatial box $B$ with all sides at least three and $\beta>0$.
For even $n\ge4$ let $k$ be the kernel of $T^{n/2}$. Use the
probability density $k(x,y)^2/Z_\beta(n;B)$ with respect to Haar
measure on the two boundaries. Write $I_n(B)$ for their mutual
information in nats. In [BoxInformation](BoxInformation.lean)
this is twice the cost against the final marginal divided by the
squared mass. The conclusions hold for every full link order.

$$
\begin{aligned}
P_n(B)&=2\log Z_\beta(n;B)-\log Z_\beta(2n;B),\\
I_{2n}(B)&\le P_n(B)\le 2I_n(B),\\
\log(1+s_n(B))&\le I_n(B).
\end{aligned}
$$

Here $s_n(B)$ is the sum of excited eigenvalue ratios raised
to power $n$. To obtain the last inequality, take the product
of the two marginal amplitudes, normalized to the same squared
mass as $k$. Its overlap with $k$ divided by that mass is at
most $1/\sqrt{1+s_n(B)}$ by the operator norm. Scale the product
by $\sqrt{1+s_n(B)}$ before using the log inequality.
The second inequality in the middle line follows by dropping
$\log(1+s_{2n}(B))$ from the pressure formula.

For the upper bound on information, [TimeSplit](TimeSplit.lean)
splits a kernel at an intermediate time. By Cauchy–Schwarz it
is bounded by the product of the row norm on the first interval
and the column norm on the second. [EntropyScale](EntropyScale.lean)
normalizes that product in the comparison of costs.
[EntropySandwich](EntropySandwich.lean) gives, for integers $u,v\ge1$,

$$
I_{2(u+v)}(B)\le\log\frac{Z_\beta(2u;B)Z_\beta(2v;B)}{Z_\beta(2u+2v;B)}.
$$

Taking $u=v=n/2$ proves the remaining inequality.
[ScaleInformation](ScaleInformation.lean) also allows the
spatial side to double. With a single number denoting cube side,

$$
I_{2n}(4n)\le128\log(1+s_n(2n))\le128 P_n(2n).
$$

The factor comes from three spatial crossings and the pressure
bound. Neither the coupling nor the number of links enters this
factor. The change of period is essential to this argument.

[InfoGap](InfoGap.lean) gives a sufficient condition for the scalar
gap $\log(2)/T$ and vacuum uniqueness. For some fixed $T>0$,
infinitely many calibrated cutoffs must each admit one even
$n\ge800$ satisfying

$$
a_j(n+4)\le T,\qquad I_n(2n)\le\tfrac12\log(1807/1765).
$$

**This upper bound is open.** For $\beta\ge4608n(n+4)$ the winding
test gives $s_n(2n)>1/55$ and thus $I_n(2n)>1/56$. It also gives
$112\,\mathcal E(H)>Z$ for every allowed fit and full orders.
At the rich extraction there is some finite $D>0$ such that,
eventually for every even $n\ge800$,

$$
2I_n(2n)>\log\left(1+\frac{84}{1765}e^{-D a_j(n+4)}\right).
$$

This leaves room for a small constant at a sufficiently large
fixed physical time. The lower estimate provides no such time.

### Why change the period?

[SamePeriod](SamePeriod.lean) gives an obstruction for general
transfer matrices. For every $\epsilon>0$ and finite $C$ there
is a symmetric positive semidefinite stochastic matrix $T$ with
strictly positive entries for which $P_4<\epsilon$ and $I_4>C$.
Here $Z(k)=\mathrm{Tr}(T^k)$ and the joint law of the two
labels is $(T^2)_{ij}^2/Z(4)$.

On $d+1$ labels keep the current label with probability $x$,
otherwise resample uniformly. Take $dx^4=a$ with $0<a<1$
fixed and $2a<\epsilon$. The marginals are uniform. The joint
diagonal has mass at least $a/(1+a)$. Comparing the diagonal
and the other entries separately gives

$$
P_4\le2a,\qquad I_4\ge \frac a{1+a}\log(d+1)-1.
$$

Increasing $d$ proves the assertion. A same-period estimate
from small pressure alone would need more structure. These
matrices have no Wilson plaquette interactions.

## Replay

Run `python3 -B replay.py --memory 10240 /path/to/new-directory` from here
with the lab Lean wrapper. The optional limit is in MiB and selects one
thread. The default ran out of memory on this build. The directory
receives the entire generated source
`Check.lean` and the unmodified `Check.log`. The script appends all local
proofs in order to the pinned [ShortSteps bundle](../ShortSteps/bundle.py),
which omits unfinished Stage0 roadmap declarations. Its
[checker](../ShortSteps/verify.py) requires the recorded Lean version
and inherited warning prefix, a report for each theorem, and no new
diagnostics. The allowed axiom set is `propext`, `Classical.choice`
and `Quot.sound`.

The imported fixed-observable construction is due to Ethan Sussman and
Levent Alpoge, with Claude and Codex as authors of their text. See the
[upstream receipt](../gapchain/RECEIPT-final.md#build-and-reproduction)
for the recorded Mathlib and YM4 revisions. This replay trusts those
compiled imports and recompiles the bundled local source. It does not
rebuild the external libraries or constitute independent scientific review.
