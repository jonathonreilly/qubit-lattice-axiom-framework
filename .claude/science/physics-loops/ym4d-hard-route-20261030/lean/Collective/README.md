# Connected strips in the SU(2) Wilson transfer

Research result, conditional support for the gap. This is a hand
argument with [Lean checks](VERIFICATION.md) of the comparisons.
The full gauge integral and its continuum limit are outside the check.

For all three spatial directions together, see the subsequent
[box calculation](Boxes.md) and [period comparison](Period.md).
The latter isolates the open neutral trace test (P3).
For a separate criterion on individual wall correlations see
[Threshold.md](Threshold.md). The conditional Lean conclusion
is in [SpectrumLink.lean](SpectrumLink.lean). It still requires
a common limiting phase and measured decay on the walls.

A second approach bounds the two ends of the integral in the
observation noise. See [Heat.md](Heat.md) for the derivative and
[Gaussian.md](Gaussian.md) for the large-noise comparison and the
open interval in (G7). The [periodic strip moments](Strip.md)
and [signed cubic comparison](Cubic.md) extend (G7) to
$0<\alpha<1/3$. The [short-period estimate](Pressure.md)
gives a two-sided pressure bound and an application to the
actual periodic trace. Its error at physical time is still
extensive. [Verification details](VERIFICATION.md) distinguish
the checked statements from each application.

The result concerns **conditional** transmission. After the other
links in a time slab are observed, even a connected strip can forget
both end configurations. The strip can grow in both spatial directions.
The constants are uniform in the number of sites on the torus.
The error for the union of strips includes their count.

[Row 1155](../../library/gap-solve7-astra62.md#L47-L75) treats
plaquette-separated parallel links. Its one-dimensional estimate
does not apply inside the connected strip.
[Row 1211](../../library/gap-solve22-astra62.md#L13-L74) gives a
rough exterior with two persistent signs and an energy barrier
proportional to strip width. Its later box argument takes fixed
boxes first and uses power-law time windows. Here a replacement
inside a ball controls the dependence on the width. A weighted
one-site comparison then works even at sites with six hidden
neighbours. We pay for bad windows under the Wilson law.

## Statement

Use an ordinary periodic spatial cube with n sites per side. Take
the isotropic SU(2) Wilson weight $\exp(\beta w_p)$ per plaquette,
where $w_p$ is half the real trace. Work in lattice units. Use temporal
gauge in an open slab, or include every temporal link in the exterior.
At each fixed coordinate in direction 1, choose disjoint rectangles
of starting points for links in direction 1. In directions 2 and 3
they have sizes $B-1$ and $m$, respectively. Separate them by at
least one observed row or column, also across the seam. Take
$n\ge4$ and leave at least one observed row and column in each plane.
Hide these same links on every slice of the slab. Call the remaining
history E. Let M be the number of rectangles, with $1\le M\le n^3$.
Assume

$$
 B_0\le B,\qquad B^{40}\le\beta,\qquad F=\beta/B^{34},
 \qquad 1\le m\le\exp(F/1000).
$$

Here B is an integer and $B_0$ is an absolute, sufficiently large
integer. Different rectangles can have different m. Use

$$
 J=B^3,\quad R=J(B+1)+1,\quad
 \ell=\lceil B^2 F\rceil +2R+3,\qquad r=\exp(-F/100).
$$

Take T time steps with $k=\lfloor T/(2(\ell+1))\rfloor\ge1$ and
$M r^k\le1/2$. There is an event G determined by E such that

1. On G the hidden endpoint kernel has every four-point ratio
   at most $1+2Mr^k$. This holds before multiplying by the two
   ground-state factors, and also afterwards.
2. Write $P$ for the normalized vacuum transfer on physical
   functions, with stationary slice law $\nu$. In the stationary
   vacuum path law, for physical $f,g$ of unit $L^2(\nu)$ norm,
   $\mathbb E[1_{G^c}|f(X_0)g(X_T)|]\le M r^k$.
3. Put $L_i f=1_G\mathbb E[f(X_i)\mid E]$ for either end $i=0,T$.
   Then
   $$\|P^T-L_0^*L_T\|\le3Mr^k,\qquad
     r^k\le\exp[-T/(800 B^2)]. \tag{1}$$
   In particular, for any unit physical f,
   $$
   \frac{1-\|L_0 f\|^2+1-\|L_T f\|^2+\|L_0 f-L_T f\|^2}{2}
     \le \langle f,(1-P^T)f\rangle+3Mr^k . \tag{2}
   $$

The norm in (1) uses the physical slice space at both ends.
The adjoints are taken from the space of exterior observations.
The matrix-element estimate avoids any amplitude assumption on f or g.
In (2), using ordinary conditional expectation at either end can
only reduce the corresponding prediction loss $1-\|L_i f\|^2$.

For instance let $\beta/\log n$ tend to a finite positive constant
and $B=\lfloor\beta^{1/40}\rfloor$. Grid lines at spacings B and
$\lfloor\exp(F/1000)\rfloor+1$, with leftover points observed,
hide a fraction tending to one of the direction-1 links. Indeed
both spacings diverge and are $o(n)$. With $T=\lceil C B^2\log n\rceil$
and C sufficiently large, (1) has error $O(n^{-A})$ for any
prescribed A. For physical spacing $a=L/n$ at fixed L, any unit
vector of energy at most $\Lambda$ has
$\langle f,(1-P^T)f\rangle\le Ta\Lambda$ by spectral calculus.
Thus even all these states together have vanishing prediction loss.
All links in the other directions and many time slices remain visible.
This is different information from the single-slice erasure problem.

## 1. The conditional experiment

Use unit quaternions in $\mathbb R^4$ with probability Haar measure.
A plaquette containing a hidden link either involves a parallel hidden
neighbour or an observed one. Its deficit is
$1-w_p=|u_v-A_{vw}u_w|^2/2$, where $A_{vw}$ transports the other
link by the observed sides. These maps are orthogonal and
$A_{wv}=A_{vw}^{-1}$. Thus at fixed exterior the hidden integral
factors by rectangle. Its graph has the two transverse neighbours
in each spatial direction 2 and 3, and two neighbours in time.
A missing spatial neighbour is a prescribed spin. Half magnetic
weights at the time ends are one-sided and cancel from every
four-point ratio. The whole-slice ground states can couple the
rectangles at each end but are also one-sided.

In a window of $\ell$ steps call a rectangle aligned if there are
unit vectors $t_v$ at its interior times satisfying

$$
 |t_v-A_{vw}t_w|\le \eta,\quad \eta=B^{-17}
$$

on every bond between these times and on bonds to the prescribed
spatial neighbours there. At a prescribed neighbour take its true
value. Do not test the two time ends. This condition is measurable
by compactness and invariant under gauge transformations. A failure
implies a genuine plaquette with squared chord above $\eta^2$ in
that list. Otherwise the true hidden spins themselves work.

## 2. Local control independent of length

Here and below, increasing $B_0$ means taking the maximum of a
finite number of eventual bounds. The estimates that justify
those bounds are uniform for $\beta\ge B^{40}$.

Use either of these two tests on an aligned rectangle.

* At distance at least R from both time ends, test for distance
  at least $\rho=B^{-9}$ from $t_v$. The time ends are arbitrary.
* Between two interior cuts whose end spins lie within $\rho$ of
  their reference vectors, test any interior spin for distance
  at least $a_0=1/(16B)$. Include the bonds to the cuts in the
  alignment condition on the reference vectors.

For either test the conditional probability, with fixed ends, is
at most $p_*=\exp[-\beta/(32 B^{20})]$ at each tested site.

To prove this, let t be the **square** of the threshold, and s
equal $\eta$ in the first test and $\rho$ in the second. For a site
failing the test take balls in the maximum coordinate distance
about it, intersected with the free sites. Use rectangular
coordinates opened along the observed lines. Let $S_j$ sum
$|u_v-t_v|^2$ over the ball of radius $j(B+1)$. For $0\le j<J$ let
$D_j$ sum original squared bond lengths on bonds touching the ball
enlarged by B. There are at most $N=(2R+1)^3$ sites per ball.
The first test never touches a time end. The second can have
bonds to the prescribed cuts.

Walk from each site of the smaller ball toward the same observed
short side. The path has at most B bonds. Orthogonal transport and
the triangle inequality give an upper bound on the site's distance
by the sum of the actual bond lengths plus B times $\eta$.
Each bond occurs on at most B of the paths. Squaring and summing gives

$$
 S_j\le 2 B^2(D_j+N\eta^2).
$$

Replace every spin of the enlarged ball by any spin within s of
its reference vector. On a bond with both ends replaced the chord
is at most $3s$. This also holds at an observed neighbour or a
prescribed cut. On a bond to an unreplaced free spin w the squared
chord is at most $2|u_w-t_w|^2+8s^2$. Such w lie in the next
shell and each has at most six neighbours. Thus every replacement
costs at most
$$
 R_j=12(S_{j+1}-S_j)+u,\qquad u=60Ns^2.
$$
The expression $R_j$ can be bounded using just the exterior of the
enlarged ball by counting only unreplaced neighbours. We need only
the displayed upper bound for each original configuration.

We have $u\le t/(16B^2)$ eventually since $N=O(B^{12})$.
Also $S_J\le4N<(1+1/(48B^2))^J t$ eventually, since the right side
grows at least as $e^{B/96}B^{-18}$ for large B. Consequently some
j has $D_j\ge R_j+t/(8B^2)$. Otherwise the two inequalities above
force $S_{j+1}\ge (1+1/(48B^2)) S_j$ successively from $S_0\ge t$.
See [Ball.lean](Ball.lean).

For each j condition on the exterior of its enlarged ball. Every
original point satisfying this j's comparison has weight at most
$\exp[-\beta t/(16B^2)]$ times the weight of **every** cap refill.
Product Haar gives the refill set mass at least $(c s^3)^N$
for some absolute $0<c\le1$, by integrating the polar density
proportional to $\sin^2\theta$ for $0\le\theta\le s$.
Average the comparison over that set, then sum over j.
The resulting bound is $J(c s^3)^{-N}\exp[-\beta t/(16B^2)]$.
Its prefactor has logarithm $O(B^{12}\log B)$, whereas
$\beta/B^{20}\ge B^{20}$. This gives $p_*$.
[Comparison.lean](Comparison.lean) checks the averaging step.

## 3. Response on the middle interval

Use time cuts at R and $\ell-R$. At first prescribe their spins
inside the $\rho$ caps. Set $d=\ell-2R$ and number the times from
0 to d. Compare two left ends with the same right end. One site's
conditional density is proportional to $\exp(h\cdot x)$, with
$h=\beta\sum_{w\sim v} A_{vw}u_w$ over six neighbours.

Here is the coupling from [row 1155](../../library/gap-solve7-astra62.md#L112-L128)
with its dependence on field size. For fields h and h' of length
at least $D\ge1$, rotate the first axis onto the second in their
plane. Its maximum chord displacement is the distance of the unit
axes, at most $|h-h'|/D$ by squaring. For opposite axes choose any
measurable perpendicular direction, for instance by projecting the
first coordinate axis with nonzero projection and normalizing.
For the radial change use a common uniform azimuth and common
polar quantile. The polar density at length s is proportional to
$\sin^2\theta\,e^{s\cos\theta}$ on $[0,\pi]$. The ratio for larger
s decreases in $\theta$, so the quantiles are ordered. The expected
absolute angle change equals the absolute change of mean angle.
Its derivative in s is $\operatorname{Cov}(\theta,\cos\theta)$.
The moments of orders $j=1,2,3$ are $O(s^{-j/2})$ for $s\ge1$.
For the upper integrals use $\sin\theta\le\theta$ and
$1-\cos\theta\ge 2\theta^2/\pi^2$ after removing $e^s$. For
the denominator restrict to $[0,1/\sqrt s]$ to get a lower bound
$c s^{-3/2}$. Since $1-\cos\theta\le\theta^2/2$, the derivative
is $O(s^{-3/2})$. Thus expected chord distance after both changes
is at most $(1/D+C D^{-3/2})|h-h'|$.

When all free neighbours are within $a_0$ of their reference vectors,
each transported spin is within $2a_0$ of the site's reference.
Taking its dot product with that unit vector gives
$|h|\ge\beta(6-12a_0^2)$. Thus for both configurations good the
coupling costs at most the sum of neighbour distances divided by
$6-1/(2B^2)$. Indeed $12a_0^2=3/(64B^2)$ and the error
$O(\beta^{-1/2})$ in the response coefficient is $O(B^{-20})$.
On failure the distance is at most two. The probability of failure
for the two configurations together is at most $12 p_*$ by §2.

Start from the two Gibbs laws independently. Choose a common uniform
free site to update with this coupling, keeping both marginals
stationary. Let $D_v$ be a subsequential limit of the Cesàro means
of the expected distances at all sites. Such limits exist since
the graph is finite and distances are bounded. For each v, subtract
the holding probability in the one-step inequality and average.
After division by the update probability, the endpoint term in
this time average is at most twice the number of free sites divided
by the number of updates. It tends to zero at fixed grid. Hence
$$
 D_v\le \frac{\sum_{w\sim v}D_w}{6-1/(2B^2)}+24p_* .
$$
Use zero distance on all fixed common spins and at most two on
the left end.

At short coordinate i set $w_i=B^2+i(B-i)$, for $0\le i\le B$.
These weights are between $B^2$ and $2B^2$. The sum over neighbours
is at most $6w_i-2$. Including the denominator, the row applied to
the weights is at most $q w_i$, with $q=1-1/(12B^2)$.
Induction on distance j from the left gives at time j
$$
 D_v\le w_i\left(2q^j+\frac{24p_*}{1-q}\right).
$$
Indeed the induction bound at depth at least j applies to every
neighbour of each site at depth at least $j+1$. The expected spin
difference is bounded by $D_v$ since all marginals are stationary.
See [Response.lean](Response.lean).

Differentiate the log ratio of the two middle kernels in one
right-end spin. The common end terms cancel. The derivative in
a unit tangent direction is bounded by $\beta$ times the difference
of the transported mean spins just before that end. This follows
by direct differentiation under a finite integral of smooth
positive functions on a compact domain. Join two allowed right
ends one coordinate at a time by great-circle segments within
the caps. The caps have angular radius below $\pi/2$, so normalized
positive combinations stay inside. The four-point log ratio of
the middle kernel is bounded above by
$$
 2\pi\beta (B-1)m B^2
 \left(2q^{d-1}+288 B^2 p_*\right).
$$

Here $q^{d-1}\le e^{-F/12}$ and $p_*\le e^{-F/12}$ for large B.
For $H=600\pi\beta B^5 m$, we have $16 H\le e^{F/100}$ eventually,
uniformly in the allowed parameters. Indeed $B\le F^{1/6}$,
$\beta=FB^{34}$ and $m\le e^{F/1000}$. The middle ratio is
therefore at most $1+r/4$ by [Windows.lean](Windows.lean).

Integrating the outer pieces with the two cuts still restricted
preserves this comparison. For any two outer left ends take their
two corresponding measures on the first cut. Integrate the
four-point inequality against their product. Do the same with
the right ends. This uses no common boundary distribution
(`Cross.rows` and `Cross.swap` in [Comparison.lean](Comparison.lean)).
For every prescribed pair of outer ends, §2 bounds the fraction
lost at these cuts by $p=2(B-1)m p_*\le r/8$. Removing both
restrictions increases the ratio by a factor at most $(1-p)^{-2}$.
Thus each aligned window has four-point ratio at most $1+r$.
This is uniform even over very rough outer ends.

## 4. Composition and exceptional exteriors

Reserve $2k$ windows starting at $1+j(\ell+1)$ for
$0\le j<2k$. A rectangle passes if at least k of its windows
are aligned. Let G require every rectangle to pass.

Arbitrary intermediate kernels with nonnegative weights preserve a
relative four-point upper bound by the averaging argument. Two
successive kernels with bounds $1+a$ and $1+b$ give $1+ab/2$.
For fixed endpoints write x and y for the direct and interchanged
products of the first kernel at two intermediate points. Write u
and v for the corresponding products of the second kernel. We have
$|x-y|\le a\min(x,y)$ and $|u-v|\le b\min(u,v)$. Thus
$(x-y)(u-v)\le ab(xv+yu)/2$. Integrate against two copies of
the intermediate measure. The direct terms have equal integrals,
as do the interchanged terms. This proves the rule, checked in
[Multiply.lean](Multiply.lean). Consequently a passing rectangle
has bound $1+r^k$. Multiplication over all rectangles gives at most
$(1+r^k)^M\le1+2Mr^k$ by the assumed smallness.

For the exceptional event use [row 1211, (6)](../../library/gap-solve22-astra62.md#L74-L95).
The input used here is that for h distinct specified plaquettes
internal to the slab,
$$
 \mathbb E\left[ |f(X_0) g(X_T)|
 \exp\left(\frac\beta8\sum_p(1-w_p)\right)\right]\le C^h
$$
for unit gauge-invariant end functions. All our plaquettes have
direction 1 in common. The bound also holds without the end
functions in a periodic Wilson integral.

For clarity, the operator argument for this input uses normalized
single-link convolution at reduced positive coupling below the
original one in positive-operator order. See
[row 1149, (16)](../../library/gap-solve4-astra62.md#L214-L223)
for the Bessel ratios. With direction 1 as time, weakening the
selected faces leaves each normalized electric product below the
ordinary one. Projection and the two magnetic multipliers preserve
order. The normalization cost per face is bounded by a constant
by the same polar bounds as in §3. Schatten Hölder around the
period gives the periodic estimate, using the homogeneous trace
as denominator. For the open slab return to the original time.
Repeat any single layer of spatial marks and any single step of
temporal marks on a circle. The marked transfer with identical
marked half-weights on both sides is positive and trace class.
Taking roots of its power traces relative to the ordinary traces
bounds its operator norm. With different marks at adjacent times,
split at the positive square root of the weakened electric step.
The two norms so obtained are bounded by the square roots of the
two equal-sided bounds. Multiplying over time counts each internal
spatial mark once, and each temporal mark once. Normalization by
the vacuum eigenvalue on each step yields the displayed estimate.
This part uses hand inputs on the Wilson transfer.

A failing rectangle has k distinct windows with a witness face.
The windows have disjoint lists, each of size at most
$V=6(B-1)m(\ell+1)$. Choose k windows in at most $4^k$ ways and
one face from each. The exponential estimate and a union bound
give at most $(4VC e^{-F/16})^k\le r^k$, since a witness deficit
exceeds $\eta^2/2$ and $\log V\le F/1000+O(\log F)$. Sum over
rectangles. This argument uses no independence between windows
or between different exteriors.

## 5. What the exterior must do

On a good exterior let K be the density of the pair of ends
against the product of their two conditional marginals. Marginal
division preserves every four-point ratio. Integrate the ratio
inequality against a second pair of endpoints under the product
law. In the two orientations this gives
$$
 (1+2Mr^k)^{-1}\le K\le1+2Mr^k .
$$
Thus replacing the joint law by that product costs at most
$2Mr^k$ on a unit pairing, by $2|fg|\le |f|^2+|g|^2$ after
integrating over good exteriors. On the complement we set both
predictors to zero and apply §4. This gives (1), since
$\ell+1\le 2B^2F$ eventually and $T<2(k+1)(\ell+1)\le 8kB^2 F$.
Expanding the square gives (2). Complex tests use the same modulus
estimate with conjugation and the real part for (2). Real operator
bounds also extend by complexification. See
[Loss.lean](Loss.lean) and [Estimate.lean](Estimate.lean).

At physical time T the remaining matrix element is
$\langle L_0 f,L_T g\rangle$. Even exact knowledge of the hidden
conditional kernel leaves the common exterior distribution in this
quantity. For example, both predictors reproduce an observed end
plaquette on G. A uniform contraction on the centered space at a
fixed physical time would yield a lattice spectral bound by (1).
No such estimate on the exterior is established here. In the
regime where the error vanishes this norm question is as hard as
the corresponding transfer norm question.

## 6. Checks on the argument

* In thickness one ($B=2$) the spatial pins are present at every
  site. The path count still holds. The theorem uses large B
  because of the joint asymptotic choices in §2.
* A separate check of the weighted comparison uses a walk killed
  at the observed sides. Normalize each row of the adjacency
  matrix by six. At each interior step the expected increment of
  $i(B-i)$ is $-1/3$ if one includes the boundary state until
  arrival. Other killing only reduces the expectation. Adding
  $B^2$ before killing yields the same row loss of at least $1/3$.
  Thus the walk also has enough loss to absorb the factor
  $6/(6-1/(2B^2))$ in §3. This checks the rate, conditional on the
  site update inequality.
* Row 1211's example varies the field periodically along the
  strip. The alignment test and the two-end cost use the actual
  exterior. No bound uniform in arbitrary exterior fields follows.
* The time step is positive throughout. Counting a bad window by
  stationary probability alone would give a bound for bounded
  functions. The estimate for arbitrary states uses the insertion
  between the two end functions. It does not bound the squared
  amplitude on a rare exterior by its stationary probability.
