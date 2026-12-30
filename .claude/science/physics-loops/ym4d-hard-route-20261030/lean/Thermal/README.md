# Ordinary thermal pressure and the scalar decay rate

**The mass gap remains open.** The results here concern the centred
SU(2) action density on the fixed-observable extraction. They do not construct
the fields in the [full contract](../../library/cmtev-contract-r8.md).
The [work log](../../parts/gap--thermal.md) records attempts and diagnostics.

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

## Replay

Run `python3 -B replay.py /path/to/new-directory` from here with the lab
Lean wrapper. The directory receives the entire generated source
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
