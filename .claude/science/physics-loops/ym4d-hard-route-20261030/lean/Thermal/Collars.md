# What survives integration over Wilson strips

[su2_pin_limit](PinLimit.lean) gives two conclusions on the same
calibrated SU(2) sequence in the fixed observable construction.

* Thin, disjoint bands of retained links can carry a positive amount
  of information at every fixed physical time bound. Their physical
  thickness tends to zero. The tests exhibiting this effect can
  depend on the cutoff.
* A sufficiently small **constant** bound on that information in
  suitable boxes would give a gap and a unique vacuum for the
  reconstructed scalar field. The upper bound is **open**.

The result concerns the SU(2) scalar observable. The
[Clay contract](../../library/cmtev-contract-r8.md#01-done-the-clay-contract)
also requires the full continuum theory and covers other groups.
See the [work log](../../parts/gap--normalizers.md) for provenance
and verification.

## The finite test

Take the periodic four-dimensional SU(2) Wilson law at $\beta>0$. Set the
time period to $n=2(t+1)$ and the three spatial periods to $2n$.
Time is direction 0. Write $h(x)$ for cyclic distance in time from
slice $t$. Use the two sets of base sites

$$
 r\le h(x)\le r+d,\qquad l\le h(x)\le l+d,
 \qquad r+d<l,\quad l+d\le t+1 .
$$

Each distance interval can include both sides of the time circle.
In each band retain every link **except** direction 1 links based at
sites with $x_2+x_3$ even. These retained links are the
[pins](BulkPins.lean). The two pin sets are disjoint. All expectations
below use the full Wilson law, including its marginal distribution
on the pins.

For any positive, continuous $F_i$ on the first pins and $G_i$
on the second, indexed by the same nonempty finite set, form the
[score](PinTest.lean)

$$
 \mathcal S(F,G) =
 \mathbb E_\beta\log\Big(\sum_i F_i G_i\Big)
 -\log\Big(\sum_i \mathbb E_\beta F_i\,\mathbb E_\beta G_i\Big).
$$

[pinInfoBound](PinGrid.lean) says that every such score is at most
$b$, without restricting the number of terms or the sizes of the
tests. No identification of a supremum with a separately defined
entropy of the pins is needed.

Write $a_j$ for the mesh, $\beta_j$ for the calibrated coupling,
and $d_*(\beta)=\lceil 256\exp(144)\beta\rceil$.
[pin_physical_gap](PinPhysical.lean) has the following hypothesis.
For fixed $T>0$ and $b<\frac12\log(1807/1765)$, infinitely many
cutoffs each admit a box with $n\ge800,\ a_j(n+4)\le T$, and one
placement as above with $d\ge d_*(\beta_j)$ and
$\mathcal S(F,G)\le b$ for all the pin tests. Under that hypothesis
the scalar gap is at least $\log(2)/T$ and the vacuum is unique.

The ceiling is deliberately conservative. The factor $\exp(144)$
makes this an asymptotic estimate, with little numerical reach.

## What rules out an upper bound going to zero

For the rich extraction, [info_required](InfoGap.lean) gives some
$D>0$ such that for all late cutoffs and every allowed box the
opposite-slice information for a full edge order satisfies

$$
 2 I_n > \log\!\left(1+\frac{84}{1765}
                        \exp(-D a_j(n+4))\right).
$$

The transfer estimate below gives $I_n\le b+o(1)$ if the pin
bound holds. Consequently, for fixed $T>0$ and all late cutoffs,
[pin_physical_floor](PinFloor.lean) excludes even one allowed box
and placement satisfying the pin bound at

$$
 c(T)=\tfrac14\log\!\left(1+\tfrac{84}{1765}e^{-DT}\right)>0 .
$$

There are [actual placements](PinSeparation.lean) and tests.
Take $t=\lceil T/(4a_j)\rceil$, $d=d_*(\beta_j)$, $r=0$,
$l=t+1-d$. For late cutoffs the closest bases have time separation
at least $T/8$ in physical units and some score exceeds $c(T)$.
The result allows the score to decrease as $T$ increases. It gives
no individual fixed continuum observable achieving that score.

## From a relative estimate to the pin tests

### 1. Control the marginal normalization

Use a rectangle with all periods at least two, $\beta>0$, and a set $E$
of sites. Integrate the direction 1 links based in $E$ against
normalized product Haar measure with all other links fixed at $U$.
Write $J(f)$ for this integral with insertion $f$ and the
original Wilson density, $M=J(1)$, and $P_E f=J(f)/M$.

Let $A=E\cap\{r\le h\le r+d\}$. Assume $d>0$, $|A|\le dw$,
and that $x+e_2\notin A$ for every $x\in A$. Assume that at most
$m$ sites of $E$ lie in each of the two height pairs
$\{r,r+1\}$, $\{r+d-1,r+d\}$. The near and far tests are
continuous and strictly positive. They may use any frozen links,
and read free links only where $h\le r$ and $h\ge r+d$
respectively.

For every exterior and every such pair, [collar_ratio](CollarRatio.lean)
gives

$$
\begin{aligned}
 |\log(J(fg)M)-\log(J(g)J(f))| &\le B(U),\\
 B(U)&=(4\beta m+2)
 [\exp(-d e^{-32w-16})+3e^{10\beta m-d}P_E H(U)],\\
 H&=4^{-|A|}\exp(\beta L_A/2).
\end{aligned}
$$

Here $L_A$ is the sum of $1-\operatorname{Re}\operatorname{tr}(U_p)/2$
on the $(1,2)$ plaquette at each site in $A$. The Wilson mean of $P_E H$ is at
most one by [projection](RibbonMean.lean) and the [joint moment](MaskMoment.lean).
Write $C(\beta,w,m,d)$ for the bound on $\mathbb E_\beta B$ obtained
by replacing $P_E H(U)$ with one in the formula for $B$.

The [exchange argument](Ribbons.md) extends to the cuts at heights
$r,\dots,r+d-1$. The important change is how the insertions enter.

1. Put $X=J(fg)M,\ Y=J(g)J(f)$. The [cancellation](CollarSieve.lean)
   leaves a product of cut factors in the difference $X-Y$.
   Keep the factor $X+Y$ when bounding the typical contribution.
2. In the exceptional contribution, exchange the near end, the far
   end, or both to move insertions off the copy bearing $H$.
   Each end costs at most $\exp(5\beta m)$, from $4\beta m$ for
   the [density](Collar.lean) and $\beta m$ for the [score](CollarScore.lean).
   [Combining the terms](CollarLog.lean) gives a contribution bounded
   by $3e^{10\beta m-d}(X+Y)P_E H$.
3. A single cut gives both directions of the coarse comparison
   $X/Y\le e^{4\beta m}$, $Y/X\le e^{4\beta m}$. Thus
   $|\log X-\log Y|\le(4\beta m+2)|X-Y|/(X+Y)$. This avoids an
   exponential in $\beta$ on the typical contribution.

In particular, let $V,W$ change only exterior links at heights
strictly below $r$ and strictly above $r+d$, respectively, and let
$T'$ implement both changes. The two changes act as positive tests
because each face spans at most one height step.
[collar_marginal](CollarMarginal.lean) bounds
$|\log M(T')-\log M(W)-\log M(V)+\log M(U)|$ by the same
$B(U)$ for **all** such changes at once. Terms of unbounded range
in the marginal action are allowed.

### 2. Integrate the bulk and many strips

[bulkMean](BulkIntegral.lean) also integrates all directions outside
the closed band. Call this conditional expectation $P$.
For tests of the whole near and far regions, the changes in the
two exterior fields and the insertions combine into a near tilt and
a far tilt. Integrate the relative estimate using independent Haar
fields on the two sides. Apply it to the four choices with both
insertions, either one, or neither. The reference terms cancel in
the logarithms and [bulk_ratio](BulkRatio.lean) gives

$$
 |\log P(fg)-\log(Pf\,Pg)|\le4B(U).
$$

The [mean is preserved](BulkProject.lean). The output only uses the
pins. If several groups of free links share no plaquettes, the density
[factors at fixed exterior](StripApart.lean). After applying the
relative estimate in the first group, the two partial integrals are
admissible tests for the second. [Induction](StripCollection.lean)
therefore adds the errors even when the original tests couple the groups.
For a family of strips use $B(U)$ for the sum of their individual bounds.

On the [checkerboard](StripGrid.lean), each selected spatial column
is a separate group. It contributes at most $2(d+1)$ sites in the
band and at most four in each end pair, so $w=m=4$ works. Exactly
half the sites are selected. With $q$ selected spatial columns and
$P,Q$ the projections on the first and second bands, respectively,
the error bound for the two projections is

$$
 E_{\rm bands}=8q\,C(\beta,4,4,d).
$$

For near and far tests valued in $(0,1]$, the change from
$\operatorname{Cov}_\beta(f,g)$ to
$\operatorname{Cov}_\beta(Pf,Qg)$ is at most this number in
absolute value. The projected covariance is still present.

### 3. Control all outcomes without counting them

Apply the first projection to the near functions $f_i$. At fixed
first pins set $a_i=P f_i$, $D=\sum_i a_i g_i$. The far
functions $g_i/D$ are admissible with the coefficients held fixed.
The [normalization identity](PinRatio.lean) gives

$$
 P\left(\frac{\sum_i f_i g_i}{D}\right)
 \le e^{4B(U)}\sum_i a_i P(g_i/D)=e^{4B(U)} .
$$

The log inequality and preservation of the Wilson mean show that
the expected log drops by at most $4\mathbb E_\beta B$ under this
replacement. The independent-draw normalization stays unchanged.
Now $P f_i$ reads only the first pins and hence is a near test for
the second band. [Project the other side](PinScore.lean) to get

$$
 \mathcal S(f,g)\le\mathcal S(Pf,Qg)+E_{\rm bands}.
$$

There is no factor for the number of terms. This is a one-sided
comparison. Bounding every pin test can be more demanding than
bounding only the projected tests.

### 4. Connect to the scalar gap criterion

With $k$ the transfer kernel for $t+1$ steps, let
$Z=\int k(x,y)^2\,dx\,dy$. [pin_law](PinEnds.lean)
expresses the joint Wilson law of the spatial links at times $t$
and $2t+1$ as $k^2/Z$ relative to product Haar measure.
[Integrate the temporal variables](PinLayer.lean), then
[remove successive slices](PinCycle.lean) up to the first observed
time. The two arcs are reversals of one another.

Let $p(x)^2=\int k(x,y)^2\,dy$. Symmetry gives the same marginal
on the other side. The likelihood relative to independent endpoints is

$$
 H(x,y)=\frac{Z k(x,y)^2}{p(x)^2p(y)^2}.
$$

Its expected log bounds the repository's
[boundaryInfo](BoxInformation.lean) from above for any edge list
by [pin_boundary_test](PinInformation.lean). For each $\delta>0$,
[pin_approx](PinApprox.lean) constructs a finite sum of strictly
positive separated products between $e^{-\delta} H$ and
$e^{2\delta} H$. It uses a finite cover of the rows of $\log H$
in the uniform norm, with a small positive correction to the weights.
Under independent draws its mean is [at most](PinIndependent.lean)
$e^{2\delta}$. This gives a score within $3\delta$ from below
of the expected log. Therefore [pin_transfer](PinTransfer.lean)
gives $I_n\le b+E_{\rm bands}$.

Finally [pin_toll_small](PinThickness.lean) bounds $C$ by
$\exp(-100\beta)$ for $\beta\ge1,\ d\ge d_*(\beta)$.
There are at most $8n^3$ columns. Along the calibrated sequence,
$\beta_j/\log(1/a_j)\to11/(3\pi^2)$.
[pin_physical_error](PinPhysical.lean) makes the error uniformly
small for $a_j(n+4)\le T$, and
[pin_physical_depth](PinPhysical.lean) gives $a_j d_*(\beta_j)\to0$.
The sufficient condition follows from [fixed_info_gap](InfoGap.lean).

## Scope of the remaining estimate

Applying the strip estimate to another set of links under the original
law conditions on the first set again. It gives no control of the
short-range terms generated by first integrating that set out.
The two conditional estimates by themselves cannot rule out a
component of the signal visible in both sets. The positive lower
bound above is a reason to keep the dependence on physical time in
any proposed upper bound. A bound for all pin tests vanishing with
the mesh at bounded physical time would contradict the lower bound on
this extraction for the specified boxes and thicknesses.

For verification use the [Thermal replay](README.md#replay). The
replay includes the statement of the missing estimate as a hypothesis.
