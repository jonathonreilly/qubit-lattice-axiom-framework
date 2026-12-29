# Integrating the interior links of growing spatial boxes

This hand argument concerns the four-dimensional SU(2) Wilson
lattice. [The comparison proofs](VERIFICATION.md) verify specific
inequalities in Lean. The construction of the measures and their
analytic and geometric estimates here still need formalization.

[Row 1211, (7)–(10)](../../library/gap-solve22-astra62.md#L96-L163)
takes fixed spatial boxes first, then lets them grow by a diagonal
argument. It uses time $n^\gamma$ with fixed $\gamma>0$.
Here the axial gauge gives quantitative control of the interior
of a growing box. The time needed for polynomial accuracy becomes
$O((\log n)^{1+1/40})$ when $\beta$ is comparable with $\log n$.
A [period comparison](Period.md) keeps a positive weight on the
walls alone with that temporal range.

## Statement

Take a spatial torus of side n in lattice units. Use the normalization
and stationary vacuum of the [strip calculation](README.md). Let
$b=\lfloor\beta^{1/80}\rfloor$ be sufficiently large, $n\ge4b$.
Split each spatial circle into intervals with integer lengths in
$[b,2b]$ and take their products. For example divide the remainder
among $\lfloor n/b\rfloor$ intervals. Observe the **walls** throughout
the slab, meaning the tangential spatial links on each box boundary
and all temporal links there. At most $O(n^3/b)$ links per layer
are observed. Every plaquette with an unobserved link belongs to
one box and the number of boxes is $M\le n^3$.

Use the parameters

$$
 F=b^{10},\quad J=b^6,\quad R=J+2,\qquad
 d=b^2 F+3,\quad \ell=d+2R,\quad r=e^{-F/100}.
$$

For T steps set $k=\lfloor T/(2(\ell+1))\rfloor$. Suppose $k\ge1$
and $M r^k\le1/2$. The three conclusions in the [strip statement](README.md#statement)
hold for these observed walls with b in place of B and the parameters
above. In particular, for a wall event G and the two good-event
conditional predictions $L_i f=1_G\mathbb E[f(X_i)\mid\text{walls}]$,

$$
 \|P^T-L_0^*L_T\|\le 3 M r^k\le 3 M e^{-T/(800 b^2)}.       \tag{B1}
$$

Here every spatial direction in the interior and every interior
temporal link are integrated. With $\beta\asymp\log n$ one can
take $T=\lceil C b^2\log n\rceil$ for any prescribed inverse power
of n in the error by choosing C large enough. This gives (B1) on
the entire physical space. Applying (2) of the strip calculation
to unit vectors in a fixed physical energy band bounds their total
prediction loss by $2Ta\Lambda +6 M r^k$ at spacing a and energy
cutoff $\Lambda$. This tends to zero at fixed physical side.
The prediction still uses an entire time interval on the walls.

## 1. Fixing the gauge on one time window

In a window of $\ell$ steps require that **some** gauge at the
wall vertices puts every wall link between interior times, including
spatial wall links on those times, within chord $\eta=b^{-31}$ of
the identity. This is a gauge-invariant closed condition on the
observed data by compactness. No condition is imposed at the two
outer times or on the first and last temporal steps.

Failure implies that some plaquette in the whole box strictly
between those times has chord above $\sigma=b^{-34}$. To see this,
use the actual configuration on the box. Join a corner on the
first interior time to any vertex by going first in time at that
corner, then in spatial order 1, 2, 3 on the target slice. Choose
the gauge by transport along these paths. Appending any positive
link and moving that step left into its prescribed place costs at
most $6b$ elementary interchanges, even for a temporal step.
Each interchange changes the product by at most $\sigma$ in chord
if all plaquettes satisfy the threshold. This uses bi-invariance
and does not require commuting the group elements. The resulting
links are within $6b\sigma\le\eta$ of identity. Restrict the
gauge to the wall. The argument supplies a witness face for
failure for *every* hidden completion.

On a passing window choose such a gauge and extend it arbitrarily.
For coordinates $(x,y,z)$ write $X,Y,Z$ for the three side lengths,
so $0\le x\le X$ and likewise for the others. On each line at fixed
interior y,z and time, put every direction-1 link except the last
one equal to identity by gauge transformations at interior vertices.
Start from $x=0$. The last link H is now the product along the line.
One can make this choice also at prescribed cuts by simply relabeling
the end configuration. For an interior slice, changing from the
first $X-1$ links to their successive products preserves product
Haar by iterated translation. At fixed such products, translating
the remaining links on either side preserves their Haar measures.
The unused gauge variables integrate to one. At a fixed end,
the kernel is unchanged under boundary-fixed gauge changes there,
by translation of the incident temporal links. Consequently the
four-end comparison in these coordinates gives the one in the
original variables. Gauges need not agree between adjacent boxes
or windows. The comparison is pointwise for each of their kernels.

## 2. A quantitative bound by axial plaquettes

Write $D$ for a sum of squared plaquette chords and measure a free
link by its squared chord to identity. In this gauge consider any
set of interior spatial slices and temporal steps between interior
times. Let S sum the free-link measurements on them and D include
their spatial plaquettes and the temporal plaquettes on the selected
steps. For N an upper bound on the number of sites in the whole
window, $N=O(b^{15})$, one has

$$
 S\le C b^3 D+C b^2 N\eta^2.                             \tag{B2}
$$

Here and below numerical constants are uniform. For a free
transverse link at $x<X$ compare with its counterpart at $x=0$
across an axial strip of at most $2b$ faces. Its two rails consist
of identity links or wall links. The same argument applies to a
free temporal link, whose rails are identity links. Thus its chord
is at most the sum of the face chords and $C b\eta$. Each face is
used at most $2b$ times in its direction. For the last axial link
$H(y,z)$ use the rectangle between its line and the parallel line
at $y=0$. The other three sides are wall links of total length at
most $6b$. Its area is at most $4b^2$ and each face occurs for
at most $2b$ choices of y. The rectangle estimate follows by
swapping adjacent steps of the two axis paths across the rectangle,
once per face. Squaring by Cauchy–Schwarz and adding gives (B2).
This also works for temporal steps incident to spatial end slices
already in axial gauge, irrespective of the free end values.

[WilsonFace.lean](WilsonFace.lean), theorem
`wilsonPlane`, checks the ordered products for one plane.
For horizontal length m and n rows, starting at the bottom,
it bounds the sum of squared chords of the horizontal products by
$2n((m+2n)^2\eta^2+2mn\sum_p(1-w_p))$. Use $m=X,n=Y$
for H. For a transverse or temporal strip use $m=1$ and rows
$x=0,\ldots,X-1$. To match the theorem's n face layers with
$n=X$, append an artificial last layer with identity rails and
duplicate the preceding horizontal link on top. Its deficit is
zero. This avoids a pin on the actual final axial link H. The
assembly and gauge choices are hand arguments.

With all pinned links equal to identity, linearize (B2) at identity
using unit imaginary quaternion coordinates. The squared face chord
to second order is the squared norm of the signed sum around the
face. Zero variations on fixed links are allowed. Since the action
is half the sum of squared chords, its Hessian on free coordinates
satisfies

$$
 \nabla^2 V_{\rm Wilson}(0)\ \succeq\ c b^{-3} I.          \tag{B3}
$$

This includes the temporal variables on the very first and last
steps. Temporal links at interior vertices have a strip to $x=0$
even on those steps.

## 3. Getting into one convex coordinate chart

The cuts are at times R and $\ell-R$. Fix arbitrary hidden
configurations at the two outer ends. At either cut, the probability
that any gauge-fixed free spatial link lies beyond $\rho=b^{-12}$
in chord from identity is at most $\exp(-b^{40})$ for large b.
This estimate is conditional on the walls and both outer ends.

Here are details that keep endpoint energy out of the bound. Let
$S_j$ count the sum in (B2) on the $2j+1$ spatial slices about
the tested cut. Let $D_j$ count squared face chords on these
slices and all steps touching them, including the two crossing
steps. For $0\le j<J$ replace the free spatial links of those
slices and free temporal links of those steps by arbitrary links
within $\eta$ of identity. No step involved reaches an untested
time end. Each face at a crossing contains at most one outside
spatial link. Its squared chord after replacement is at most twice
that outside link's squared chord plus $18\eta^2$. All the other
faces cost at most $16\eta^2$ each, including wall-only faces if
counted on both sides. With $u=C N\eta^2$ large enough for these
constants, (B2) and the replacement cost $R_j$ give

$$
 S_j\le 2b^4(D_j+u),\qquad R_j\le 12(S_{j+1}-S_j)+u.
$$

On the event under test, $S_0\ge t=b^{-24}$. Now
$u=O(b^{-47})$, $S_J\le C N$ and
$(1+1/(48b^4))^J t$ dominates every polynomial. Apply
[the saving estimate](Ball.lean) with parameter $b^2$.
For some $j<J$ every such replacement saves at least
$t/(8b^4)$ in squared chords. Integrating over Haar caps and
summing over j as in [the strip proof](README.md#2-local-control-independent-of-length)
costs at most
$\exp(C N\log b-\beta b^{-28}/16)$, proving the cut estimate.

Now prescribe both cuts inside their caps and integrate the middle
d steps in the same gauge. Use coordinates $\exp(z)$ with imaginary
quaternion $z\in\mathbb R^3$ for each free link. Restrict every
coordinate to $[-b^{-6},b^{-6}]$, forming a rectangle Q. Outside
Q at least one free link has chord at least $c b^{-6}$ using
the principal angle in $[0,\pi]$. By (B2), D on the middle region
is at least $c' b^{-15}$ for large b. It is enough here to include
all interior spatial faces and all temporal steps. Spatial weights
at the two cuts can be omitted as one-sided factors. In contrast,
putting all free links within $\eta$ of identity costs at most
$C(N\eta^2+b^3\rho^2)=O(b^{-21})$. The Haar price again has
logarithm $O(N\log b)$. Thus the restriction to Q loses at most
$\exp(-b^{40})$ of the middle mass uniformly in the cut values.

Up to constant factors the restricted density is $e^{-\beta V}$
with respect to Lebesgue measure on Q. The potential V is the sum
of face deficits minus $\beta^{-1}$ times the sum of the log Haar
Jacobians $2\log(\sin |z|/|z|)$, continued smoothly at zero.
On Q the Hessian differs from the all-identity action Hessian by
at most $C(b^{-6}+\beta^{-1})$ in absolute row sum. Indeed each
entry comes from a bounded number of smooth terms on a fixed
chart and each coordinate has bounded degree. For a symmetric
matrix the absolute row bound also bounds the quadratic form
in absolute value on unit vectors by $2|xy|\le x^2+y^2$.
By (B3), throughout Q,

$$
 \nabla^2 V\succeq m I,\qquad m=c_0 b^{-3},\qquad
 \max_i\sum_j |V_{ij}|\le C_0.                            \tag{B4}
$$

One may decrease the positive absolute $c_0$ here. These bounds hold
also for cut parameters interpolated in their exponential coordinates,
since chord caps centered at identity are coordinate balls there.

## 4. Comparing two end conditions by transport

Number the middle times 0 to d. Put a temporal link at the time
of its lower end, and give each coordinate i of layer $t_i$ the
weight $w_i=(1+b^{-2})^{t_i}$. For $W=\operatorname{diag}(w_i)$ and
any Hessian H in (B4), including any segment average, we have

$$
 v^\top W^2 H v\ge (m-C_0 b^{-4})|Wv|^2
                   \ge \kappa |Wv|^2,\qquad \kappa=m/2.     \tag{B5}
$$

Indeed nonzero entries have $|t_i-t_j|\le1$. Subtract the form
on $Wv$ and symmetrize. The difference is
$\tfrac12\sum_{ij}H_{ij}(w_i-w_j)^2 v_i v_j$.
On that support $(w_i-w_j)^2\le b^{-4} w_i w_j$.
The absolute row bound suffices. See [Wall.lean](Wall.lean).

Hold the right cut fixed and change the left cut, giving two
potentials P and Q' on the same rectangle Q. Denote the corresponding
probability laws by p and q. Order all real coordinates and map p
to q by successive conditional quantiles. More precisely, if
$y=T(x)$, the cumulative probability of $x_i$ under p given
$x_{<i}$ equals that of $y_i$ under q given the already computed
$y_{<i}$. Positivity and smoothness on the compact rectangle
give smooth conditional densities by integration and division.
Their cumulative functions have strictly positive derivatives in
the last coordinate. The map is invertible by swapping p and q,
and carries p to q by iterated one-dimensional substitution.
For fixed earlier coordinates $T_i$ fixes both endpoints of its
own interval. With $S=T^{-1}$, the derivatives
$a_i=\partial_i T_i(x)>0$ and $a'_i=\partial_i S_i(Tx)$ satisfy
$a_i a'_i=1$ by triangularity. These assertions hold through the
faces by one-sided limits or smooth local extension.

Put $v=Tx-x$, $D=|Wv|$ and

$$
 Y=\sum_i w_i^2 v_i [\partial_i Q'(Tx)-\partial_i P(x)].
$$

Integration by parts under p with $T_i(x)-x_i$ gives
$\beta\mathbb E_p[v_i\partial_i P(x)]=\mathbb E_p[a_i-1]$.
Under q use $y_i-S_i(y)$, giving $1-a'_i$ after changing variables
back. Both boundary terms vanish. Therefore

$$
 \beta\mathbb E_p Y=\mathbb E_p\sum_i w_i^2(2-a_i-a'_i)\le0.
$$

Let $L>0$ bound $|W(\nabla P(x)-\nabla Q'(x))|$ on Q. Applying
(B5) to the segment in Q from x to $Tx$ for potential Q' gives
$\kappa D^2\le Y+L D$. Hence $\kappa L D\le L^2+\kappa Y$ by
$(\kappa D-L)^2\ge0$. For any smooth G with
$|W^{-1}\nabla G|\le A$, integrate along that same segment to get

$$
 |\mathbb E_q G-\mathbb E_p G|\le A L/\kappa.             \tag{B6}
$$

[Transport.lean](Transport.lean) checks the one-dimensional boundary
identity, derivative sign, weighted algebra and averaged estimate.
It assumes the change-of-variables identity and the indicated
bounds. Existence of the triangular transport is a hand step.

The difference of the gradients defining L involves only layers
0 and 1. Hence $L\le C b^3$ suffices. Join two allowed right
cuts by a straight segment in exponential coordinates over a
unit parameter interval. For G the parameter derivative of V
at the right, its gradient involves only the last step, so
$A\le C b^3(1+b^{-2})^{-(d-1)}$. In both estimates there are
$O(b^3)$ terms with bounded derivatives, including the end speeds.
The same G works for both left ends. Differentiating the log ratio
of the restricted middle kernels gives $\pm\beta$ times the
difference of these expectations by compact integration. Integrate
along the right segment. The absolute log four-point ratio is at most

$$
 C\beta b^9(1+b^{-2})^{-(d-1)}
   \le C\beta b^9 e^{-F/2}.
$$

The inequality uses $\log(1+s)\ge s/2$ for $0\le s\le1$.
As $\beta<(b+1)^{80}$, this yields ratio at most $1+r/16$
for sufficiently large b. Restoring the middle mass costs a factor
at most $(1-e^{-b^{40}})^{-2}$, giving at most $1+r/4$.
Integrate both outer pieces over the restricted cuts and restore
the two cut caps as in [the strip comparison](Comparison.lean).
Their total loss is at most $2e^{-b^{40}}\le r/8$ for every
outer pair. The full window ratio is at most $1+r$.

## 5. Returning to the full transfer

As in [the strip proof](README.md#4-composition-and-exceptional-exteriors),
reserve $2k$ disjoint windows separated by one step, starting at
$1+j(\ell+1)$ for $0\le j<2k$. Require at least k passing windows
for each box. This is G. The good four-point estimate follows by
composition, then multiplication over boxes before the one-sided
end weights are inserted. On failure for one box choose k witnesses
as in §1. There are at most $C b^{15}$ candidates per window.
For these marks the common-direction restriction of the strip
calculation is unnecessary. On a periodic lattice assign each
marked plaquette to one of its directions and apply ordinary
Hölder with exponent four. For each direction the corresponding
estimate at coefficient $1/2$ uses electric weakening by one half,
giving the marked estimate at $1/8$ overall. Repeating the marked
layer on a circle and taking roots as in
[row 1211, (6)](../../library/gap-solve22-astra62.md#L74-L95)
gives the open-slab version. No spatial mark lies on an end.

A witness costs $\exp(-\beta\sigma^2/16)$ apart from its constant.
Since $\beta\sigma^2\ge b^{12}$,
$(4 C b^{15}\exp(-b^{12}/16))^k\le r^k$ eventually after absorbing
the mark constant into C. This is both an ordinary periodic
probability bound and an open-slab two-end bound for each box.
There is no independence assumption. The product comparison,
density argument and norm estimate of the strip calculation give
(B1) since $\ell+1\le2b^2F$ eventually.

## 6. A separate derivation of the response estimate

Here is a check of the decay in §4 that uses an elliptic equation
in place of matched quantiles. It still uses the same gauge estimate
and Hessian bound. It does not independently check those inputs.

Interpolate the left cut while holding the right fixed. Write
$\mu$ for the probability with density proportional to $e^{-\beta V}$
on the coordinate rectangle. Let h be the left parameter derivative
of V and G the right one. With homogeneous Neumann boundary solve

$$
 \mathcal L u=-\Delta u+\beta\nabla V\cdot\nabla u
              =h-\mu h .
$$

At each fixed lattice the density is smooth, bounded above and
bounded away from zero. In the space of functions of mean zero,
the gradient norm gives a Hilbert norm equivalent to the ordinary
$H^1$ norm by comparison with Lebesgue measure and the rectangle's
cosine expansion. The weak solution thus exists by representation
of the bounded functional $\phi\mapsto\mu[(h-\mu h)\phi]$ there.
Testing with $\phi e^{\beta V}$ gives the unweighted Neumann
equation for the Laplacian with square-integrable right side
$h-\mu h-\beta\nabla V\cdot\nabla u$. Expanding in products of
cosines shows that the partial sums converge in $H^2$. Indeed
the sum of squared Laplace eigenvalues times squared coefficients
is finite, which controls every second derivative by orthogonality
of the corresponding sine and cosine products.

With $u_i=\partial_i u$ one obtains

$$
 \int \nabla h\cdot W^2\nabla u\,d\mu
 =\sum_i w_i^2\int|\nabla u_i|^2d\mu
   +\beta\int (\nabla u)^\top W^2(\nabla^2 V)\nabla u\,d\mu .
$$

First use a cosine polynomial in place of u and its image under
$\mathcal L$ in place of h. Differentiate the operator and integrate
by parts. On a face normal to i, $u_i=0$. On the other faces its
normal derivative vanishes. To pass to the limit on the left,
integrate the derivative of the image onto $u_i$ and the density,
using the first of these face conditions. The images converge in
$L^2$ and the polynomials in $H^2$, as required.

Now (B5) bounds $\beta\kappa\|W\nabla u\|_2$ by
$\|W\nabla h\|_2$. The derivative of the expectation of G in the
left parameter is $-\beta\operatorname{Cov}_\mu(G,h)$ since the
two ends have no common term. The weak equation identifies this
covariance with $\int\nabla G\cdot\nabla u\,d\mu$. Applying the
opposite weight to $\nabla G$ gives the same exponential decay
and the same bound on the four-end log ratio. This check is by hand.

## Limitation

For a centered state, the pairing of the two predictions on the
same walls can still be arbitrarily close to one as far as this
argument goes. [Row 1211, (16)–(17)](../../library/gap-solve22-astra62.md#L247-L275)
exhibits the analogous recovery in a gapless Gaussian model.
A strict estimate on the retained Wilson law is still needed.
