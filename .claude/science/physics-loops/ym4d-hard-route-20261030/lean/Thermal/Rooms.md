# The thermal decay rate on sparse Wilson walls

**The physical gap is open.** The result concerns the SU(2) Wilson
action and the fixed scalar observable of the
[supplied construction](../gapchain/RECEIPT-final.md).
[RoomConclusion](RoomConclusion.lean) keeps the cutoff sequence and
all six witnesses fixed. For any fixed spatial block size and fixed
choice of the band proportion below, at every sufficiently late
cutoff the thermal pressure and a single bounded test on wall data
have **the same large-volume decay exponent**. This includes exponent
zero. The implication for the scalar gap still requires a strictly
positive rate in physical units on a subsequence.

The [previous calculation](Collars.md) retains many links in each band.
The earlier [box argument](../Collective/Boxes.md) proposes
conditional estimates on sparse walls by local convexity and
transport. Here we use simultaneous exchanges of two copies of the
Wilson field and positivity of the half-cylinder kernel. The estimate
is for a difference of expectations of a bounded test.
The proof averages over the frozen data before using the Wilson
moment bound.

## 1. A finite experiment

Use the torus of time period $n=2(t+1)$ and three spatial sides $2n$,
with product Haar reference measure and density proportional to
$\exp(-\beta S)$, $\beta>0$. In the conventions of the proofs,
$S$ is the sum over geometric plaquettes of $1-\operatorname{tr}(U_p)/2$.
Set $Z(n)=Z_\beta(n,(2n)^3)$. In $Z(2n)$ keep the **same** spatial box.

For a continuous $H$ taking values in $[0,1]$ on a pair of fields, let

$$
 B(H)=\mathbb E H(X,X)-\mathbb E H(X,Y)
$$

where $X,Y$ are independent Wilson fields. This is
[roomBias](RoomTest.lean). The first argument of the starting test
uses the spatial slice at time $t$ and the second uses the opposite
slice at $2t+1$. The height of a site is its cyclic distance from
time $t$. So the heights of the slices are $0$ and $t+1$.

Use two closed height bands $[r,r+d]$ and $[l,l+d]$ with integer
parameters $0\le r$, $d>0$, $r+d<l$ and $l+d\le t+1$.
Each band usually has two parts on the time circle. Partition each
spatial coordinate into successive intervals of $k+1$ sites with a
possibly shorter last interval. A wall site has at least one spatial
coordinate at the first or last position in its interval. The same
partition is used at all times.

The data in each band consist of the original oriented links based
in that band **with both endpoints on walls**. Put the identity
elsewhere. The two arrays have the same type as a full configuration
for convenience. Write $W_r,W_l$ for these restriction maps.
If $k+1\le 2n$, the fraction of spatial columns carrying entries is
at most $15/(k+1)$. Each coordinate contributes at most
$2(\lfloor 2n/(k+1)\rfloor+1)+1$ exceptional positions. A union
bound gives the estimate, with no divisibility assumption.
See [the partition](RoomGrid.lean), [the end positions](RoomBorders.lean)
and [the support bound](RoomSparse.lean).

## 2. The bounded test and the pressure

Let $K(x,y)$ be the kernel of the transfer operator to the power
$t+1$. It is symmetric and strictly positive. Put
$M(y)^2=\int K(x,y)^2\,dx$ with $M>0$, and
$Q(x,y)=M(x)M(y)/\sqrt{Z(n)}$. All integrals in this section use
slice Haar. For the ordered pair of slices the joint law has density
$K^2/Z(n)$ and the independent law has density $Q^2/Z(n)$.
[RoomLaw](RoomLaw.lean) proves both identities. Use the test

$$
 H(x,y)=K(x,y)/(K(x,y)+Q(x,y)).
$$

Here and below $H$ on two fields means this function evaluated at
the specified slices. Write $B=B(H)$. The identity
$(K^2-Q^2)H=K^2-KQ$ shows that

$$
 1-B = \frac{\int KQ}{Z(n)}
     = \frac{\langle M,KM\rangle}{Z(n)^{3/2}}.
$$

Thus $B$ is the squared Hellinger distance with the convention
$\frac12\int(\sqrt f-\sqrt g)^2$. No logarithm of a likelihood ratio
occurs in the test.

Let $P=\log (Z(n)^2/Z(2n))$. Then for $n\ge 3$,

$$
 e^{-P} \le 1-B \le e^{-P/4}.
$$

* For the first inequality write $A=K^2$ in operator notation.
  Cauchy–Schwarz gives $A(x,y)\le M(x)M(y)$ and
  $(KM)(x)\le \sqrt{Z(n)}M(x)$. Hence
  $Z(2n)=\int A(x,y)^2\,dx\,dy\le\langle M,AM\rangle
  =\|KM\|^2\le \sqrt{Z(n)}\langle M,KM\rangle$.
  See [the integral proof](RoomFold.lean) and
  [room_purity](RoomCompare.lean).
* For the other inequality let $s_n$ be the sum of the excited
  transfer ratios to power $n$, with multiplicities.
  The operator norm gives $(1-B)\sqrt{1+s_n}\le 1$.
  Use $P\le 2\log(1+s_n)$ from
  [box_pressure_log](BoxInformation.lean).
  See [room_thermal](RoomAffinity.lean) and
  [room_exp_scalar](RoomPressure.lean).

## 3. Reducing to the two wall arrays

Freeze the links just listed and also the direction 1 links based
in the interiors in the band. Average all other links against the
normalized Wilson weight at those fixed values. This is a
[ratio of ordinary Haar integrals](RoomMean.lean) with strictly
positive denominator. Perform this averaging in argument one for
the first band and argument two for the second. Write $G$ for the
result. [RoomTwo](RoomTwo.lean) gives continuity and range $[0,1]$.

The axial links in this description can be dropped. The kernel and
the reference amplitude are invariant under independent end gauges.
The two averages preserve separate gauge invariance by left and
right translations of Haar. Use a site gauge equal to one at every
wall. At each interior site $x$ define it backwards along direction 1
by $g(x)=g(x+e_1)U_1(x)^{-1}$. The remaining axial links are now
one and the measured wall links are unchanged. The precise identity
is $G(X,Y)=G(W_r X,W_l Y)$. See [the gauge argument](RoomGauge.lean),
[the end variables](RoomEndpoints.lean), [the tree](RoomWalls.lean)
and [room_on_walls](RoomStatistic.lean).

Put $V=B(G)$, called `roomValue`. The following constants use
six plaquette orientations. Let

$$
 f=2k(k+1),\qquad A=2f(1+f),\qquad c=6(1+4A),\qquad
 w=24(k+1)^3,\qquad \rho_k=\exp[-c(8w+4)] .
$$

The exchange gives $|B-V|\le C$ with $C=64 n^3 e^{-d\rho_k}$.
[RoomCompare](RoomCompare.lean) and [RoomPressure](RoomPressure.lean)
therefore give

$$
 \boxed{1-e^{-P/4}-C\ \le V\ \le 1-e^{-P}+C.}
$$

The price grows rapidly with $k$. The estimate concerns asymptotic
scales. In particular, a small fraction of columns in a band can
still contain more variables than one entire time slice.

## 4. The exchange estimate

### One cut per block

Work in one band with its frozen values fixed. Draw $X,Y$ independently
from the corresponding conditional measure. Suppose a test $F$ reads
heights at most $r$ in the first argument and at least $r+d$ in
the second. The expression to be cancelled is

$$
 J(X,Y)=F(X,X)-F(Y,X).
$$

For each spatial block $b$ choose one $i_b\in\{0,\ldots,d-1\}$.
Exchange the two copies on links based at height at most $r+i_b$
in that block. This negates $J$ and preserves the product Haar
reference measure. The choice of cut can differ even in neighboring
blocks. In a plaquette based at $x$, the decision on a link at
$x+e_i$ in direction $j\ne i$ can always use the block of $x$.
Indeed, outside the band all choices agree. Inside the band, a free
link has at least one endpoint in the spatial interior. Its coordinate
in direction $i$ is unchanged along $j$. For spatial $i$ the step
in direction $i$ therefore stayed in the same block. A frozen
link takes the same value in both copies.

Consequently the only action changes come from temporal plaquettes
straddling a chosen height. Define $D_{bi}$ to be $\beta$ times
the change in the sum of both actions across cut $i$ of block $b$.
The density ratio for a plan is $\exp(-\sum_b D_{b i_b})$.
The move reverses the signs of exactly the selected entries of $D$
and leaves all the others unchanged, including every earlier trial
in that block. Zero entries cause no ambiguity in this rule.
[RoomCut](RoomCut.lean), [RoomFace](RoomFace.lean) and
[RoomRise](RoomRise.lean) contain the geometric identities.

For each block try cuts in increasing order, with acceptance
$\alpha_{bi}=\exp(-\max(D_{bi},0))$. The weight of a plan is

$$
 \prod_b \left[\alpha_{b i_b}\prod_{j<i_b}(1-\alpha_{bj})\right]
$$

where the earlier rejections belong to the same block as the
acceptance. This weight times density is unchanged under its move.
The signed integral of $J$ against each such weight is zero.
The remaining mass fraction is bounded by
$\sum_b\prod_i(1-\alpha_{bi})$, since the weights sum to the
product of the success probabilities. Use $|J|\le 1$.
This step uses no independence of plaquette losses. See
[RoomPlan](RoomPlan.lean) and [RoomCancel](RoomCancel.lean).

### Charging the cuts to the Wilson action

Use the squared chordal loss
$\ell(a,b)=1-\operatorname{tr}(ab^{-1})/2$. Let $L_b$ denote the
total loss in one copy on all plaquettes based in this block in
the band, and let $R_b=L_b(X)+L_b(Y)$. We need

$$
 \sum_i (D_{bi})_+ \le c\beta R_b .
$$

* For a transverse spatial link (direction 2 or 3), compare the
  two copies one step farther along direction 1. The two axial
  rails agree. If $D$ is the current link discrepancy, $D'$ the
  next, and $E$ the sum of the two face losses, the estimate is
  $uD\le(u+1)D'+2u(u+1)E$ for $u\ge0$. Following the line reaches
  a frozen link in at most $k$ steps. Translation is injective at
  each step. The induction in [RoomSum](RoomSum.lean) uses
  $u$ equal to the remaining bound on depth. It gives a sum of
  discrepancies at most $fR_b$ for each transverse direction.
* A direction 1 link can differ only where it enters the interior
  from a wall. Follow direction 2 along that wall. The near rail
  is fixed. The far rail is a transverse link with discrepancy $D_2$.
  The [turn estimate](RoomPath.lean) replaces $2u(u+1)E$ by
  $4u(u+1)(E+D_2)$. These far rails are distinct under translation
  by $e_1$, in the same block. Hence the sum in direction 1 is
  at most $2f(R_b+fR_b)=AR_b$. See [RoomRail](RoomRail.lean).
* For each temporal plaquette the increase is at most its two
  original losses plus four times the discrepancy of the shifted
  spatial link. Each such face crosses at most one cut. Summing
  gives the claimed estimate in [RoomCharge](RoomCharge.lean).

The patch in $L_b$ contains at most $wd$ faces by
[RoomSize](RoomSize.lean). If both copies satisfy
$\beta L_b\le d(4w+2)$, Jensen's inequality gives
$\sum_i\alpha_{bi}\ge d\rho_k$. The product of the rejection
probabilities is then at most $e^{-d\rho_k}$. For the other case
use the Wilson moment bound
$\mathbb E[2^{-2|{\cal P}|}\exp(\beta L_b/2)]\le 1$ for the patch
$\mathcal P$. A violation costs at most $e^{-d}$ in each copy.
This moment bound applies **after** integrating the frozen values
back against their marginal. Each conditional draw recovers the
original Wilson law by [room_project](RoomMean.lean).
[RoomTail](RoomTail.lean) uses continuous majorants throughout.

[RoomMove](RoomMove.lean) charges at most $4 e^{-d\rho_k}$ per
block. It overcounts block labels by all $(2n)^3$ spatial sites.
The independent expectation stays fixed under conditional averaging.
The second band uses the complementary exchange to switch the far
argument, as in [RoomReverse](RoomReverse.lean). This adds the
same error. Applying the result to $1-H$ gives the reverse bound.
See [RoomComplement](RoomComplement.lean).

### Check by averaging a finite group of exchanges

Here is an independent derivation of the cancellation estimate by
hand. It checks the step from the sign and density identities to
a bound on the residual integral. It uses those geometric identities
as inputs. The formal proof above uses the ordered trials.

At fixed frozen values average over all subsets of the finite set of
plans, composing the corresponding swaps. They commute and preserve
the two-copy Haar measure. For each pair of starting configurations
record the parity $a_{bi}$ of the number of times each entry was
selected. The image consists exactly of binary arrays with a *common*
row parity $\epsilon$. Each plan has odd parity in every row. Adding
two plans differing only in one row gives any pair of bits in that
row, which generates all even rows. Adding one more plan gives the
odd coset. All fibers have the same size since this map is linear
over the two-element field. Neither distinct plans nor distinct
arrays have to produce different configurations.

The signed factor is $(-1)^\epsilon J$. The density relative to
the starting pair is $\exp(-\sum a_{bi}D_{bi})$ by telescoping
the sign flips. Write $q_b=\prod_i \tanh(D_{bi}/2)$. Summing the
weights of even and odd choices in one row gives a common positive
factor times $1+q_b$ and $1-q_b$. The absolute signed fraction on
the orbit is therefore bounded by

$$
 \left|\frac{\prod_b(1+q_b)-\prod_b(1-q_b)}
              {\prod_b(1+q_b)+\prod_b(1-q_b)}\right|
 = \left|\tanh\!\left(\sum_b\operatorname{arctanh}(q_b)\right)\right|
 \le \sum_b |q_b|.
$$

The last inequality follows by monotonicity and the addition
formula for nonnegative arguments. This upper bound is invariant
under every exchange, so it can be moved back inside the original
Wilson expectation. Now $|\tanh(D/2)|\le 1-e^{-|D|}$.
The face estimate also bounds the magnitude of a negative change,
since a decrease cannot exceed the original loss. Thus the same
sum bound holds with $|D_{bi}|$ and the same moment argument applies.

## 5. Physical scales and the two orders of limits

Use the [fixed-observable witnesses](../gapchain/GapChain/Stage0.lean)
in the [ShortSteps assembly](../ShortSteps/bundle.py), the same
extraction as in [Comparison](Comparison.lean). Write $a_j$ for its
mesh and $\beta_j$ for its Wilson parameter. The conclusions below
are simultaneous on those witnesses.

**Bounded physical size.** Fix $T>0$ and impose

$$
 n\ge 800,\quad a_j(n+4)\le T,\quad
 d\ge\left\lceil16\beta_j/\rho_k\right\rceil .
$$

The error tends to zero uniformly in all such choices. In fact
$C\le 64n^3 e^{-16\beta_j}$ and the calibration eventually gives
$\beta_j\ge 0.37\log(1/a_j)$. For each fixed $k$, the minimum
depth times $a_j$ tends to zero. See
[RoomDepth](RoomDepth.lean) and [RoomPhysical](RoomPhysical.lean).

* Suppose that for some $T>0$ and $b<1/200$ there are admissible
  choices with $V\le b$ at infinitely many cutoffs. Then [room_physical_gap](RoomPhysical.lean)
  gives the scalar gap $\log(2)/T$ and a unique vacuum. To see the
  constants, set $m=a_j\log(2)/T$ and $u=\exp[-m(n+4)]\ge1/2$.
  Eventually $B\le b+C\le u/100$. [RoomPass](RoomPass.lean)
  gives $Z(n)^2\le(1+84u/1765)Z(2n)$, the input of
  [test_gap](Sharp.lean).
* There exists $D>0$ such that for each $T>0$, eventually every
  admissible choice satisfies $V>e^{-DT}/200$. This uses the
  [ceiling on possible rates](Sharp.lean) from the existing
  excitation result. [RoomFloor](RoomFloor.lean) proves it for all
  placements. [RoomSignal](RoomSignal.lean) shows nonvacuity.
  Given any $\delta>0$ and integer $m\ge1$, take $k=15m$.
  At all sufficiently late cutoffs one can arrange physical depth
  $a_jd\le\delta$, separation at least $T/8$ and at most fraction
  $1/m$ of the spatial columns carrying data. The lower bound
  holds with the same $D$. The bounded test depends on the cutoff.
  This lower bound decreases with $T$ and permits the proposed
  upper bound at a sufficiently large fixed $T$.

**Large volume first.** For any fixed integers $k,p\ge0$, let
$d=u+1$, $r=0$, $l=(p+2)d$ and $n=2(p+3)d$. Write $V_j(u)$ for
the resulting statistic, called `roomTrace`.
At each sufficiently late $j$ it is eventually positive in $u$,
and

$$
 \lim_{u\to\infty}\frac{-\log V_j(u)}{n}
   =\lim_{n\to\infty}\frac{-\log P(n,\beta_j)}{n}
   =\lambda_j .
$$

Here $\lambda_j$ is the ordinary thermal rate
[defined in the repo](Extremum.lean). First fix the cutoff.
The right limit follows from [wilson_limit](LocalLimit.lean).
When $\lambda_j<\rho_k/(2(p+3))$ the exchange error goes to zero
exponentially faster than the pressure. For $0<x\le\min(P,1)$
use $x/5\le1-e^{-P/4}$. On the other side $1-e^{-P}\le P$.
The comparison now gives both inequalities for the decay exponent,
including at $\lambda_j=0$. See [RoomWindow](RoomWindow.lean)
and [RoomExponent](RoomExponent.lean). The [calibrated upper
bound](Extraction.lean) $\lambda_j\le D'a_j$ makes the strict
comparison of rates automatic at late cutoffs for fixed $k,p$.

By [room_criterion](RoomAtCutoff.lean) the following is equivalent to
$\limsup_j\lambda_j/a_j\ge m$ for $m>0$, stated using strict
subrates to avoid any issue at the endpoint. For every $0<s<m$,
at infinitely many $j$, there are arbitrarily large $u$ with
$V_j(u)\le e^{-sa_j n}$. This suffices for a scalar gap $m$ by
[best_gap](Extraction.lean). The implication from a gap of that
scalar theory back to a bound on all the thermal modes is open.

## 6. What still needs a bound

There is a precise finite comparison to attack. At fixed physical
size take the law of $(W_rX,W_lX)$ and the product of its marginals.
A signed upper estimate on the single function $G$ is enough.
An upper estimate for their total variation distance below $1/200$
with fixed slack would suffice as well. The [positive lower bound
on the same test](RoomSignal.lean) rules out treating the wall
histories as independent to accuracy tending to zero at fixed $T$.

Three attempted extensions illustrate the difficulty.

1. Reproject onto a different partition in a third band. The exchange
   bounds control the change in the expectation. They give no strict
   contraction of a conditional mean on the retained data. Repeated
   projections alone add the errors.
2. Increase time on a fixed spatial cube until the excited transfer
   ratios are small. To invoke the criterion one must also enlarge the
   spatial sides. The [short-step estimate](../ShortSteps/Grow.lean)
   uses an initial small trace to balance that enlargement. The
   comparison in section 3 supplies no such initial estimate.
3. Compare two independent fields by cutting the entire spatial slice.
   The proof above exploits that the copies agree on the frozen
   links, so a transverse discrepancy can be followed to zero.
   For different wall histories the terminal discrepancy and the
   changes on the sides of a block are uncontrolled by this proof.

In particular, the equality of rates does not establish positivity
of either rate. The result leaves the full field content, short
distance identification, choice of a common vacuum theory and
spectrum for every group in the [contract](../../library/cmtev-contract-r8.md#01-done-the-clay-contract)
unresolved.

## Replay

Run the following in this directory in the lab's Lean 4.33.1
environment, with a new output directory.

```sh
python3 -B replay.py --memory 10240 "$TMPDIR/ym-room-replay"
```

[replay.py](replay.py) checks the pinned ShortSteps assembly, the
Thermal file inventory, the declaration list and the axiom report
for each theorem. It assembles the source and calls Lean. This uses
the installed Mathlib, fixed-observable construction and cubic torus
imports. It does not rebuild those imports. The [checkpoint](../../parts/gap--rooms.md)
gives the exact runs, failures, paths and hashes. The parity derivation
in section 4 is a separate hand check. No numerical input is used.
