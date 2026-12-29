# One spatial Fourier coefficient on a growing torus

These are research proofs for the question in
[the log](../../parts/gap--separation.md). The continuum gap is open.
See [prior work](../../prior/separation.md). All files here use Mathlib.

## What fixed separations tell us

Let C(i) be a real two-point function on an axis of period 2n, even in
that coordinate. Its two insertions can be separated in time. Write
V(i) for the corresponding equal-time pair. The coefficient below
has no volume divisor. With δf(i) = f(i) − f(i+1), set

$$
 A_k(C)=\sum_{i=0}^{k-1}(-1)^i\delta C(i).
$$

At k=n this is the whole spatial Fourier sum at frequency π. Expand it
to get C(0), twice each interior term with alternating signs, and just
one copy of the antipodal term with sign $(-1)^n$. This is
`Separation.frequency`. Constants cancel. The physical spacing of
the samples is one. No zero-time contact at V(0) is used.

### Reflection input

Take identical, real, spatial-reflection-even local probes. They may
also be covariant translates of one reflection-symmetric pattern.
Suppose their half-width in this coordinate is less than 1/2.
For a pair of time translates take their sum and their difference,
each divided by $\sqrt 2$. Spatial translation and reflection
symmetry give self-pairs V+C and V−C. This uses the symmetric average
of the two time orderings if the two cross terms differ.

For either combination f put a copy at distance i/2 from a reflection
plane, then a second copy one step farther away. Reflect the difference
against itself. Its square has expectation
$f(i)-2f(i+1)+f(i+2)$ for the pair function f. Both copies fit into
the chosen half when $1\le i<n$ and $n\ge2$. Reflection of one
original probe at distance n/2 gives $V(n)\ge0$. Use both site and
bond reflections when required by the mesh. These are conditions on
the finite law and the probes. A spatially odd insertion, a changed
boundary law, a projection onto a phase or a different regulator
needs its own justification. We assume the specified squares. The
Lean theorem `fromSquares` derives `Mirrors` from the inequalities
and symmetry about the opposite point.

### Proof of the uniform bound

Write $g_i=\delta C(i)$ and $b_i=\delta V(i)$. The two squares give
$|g_i-g_{i+1}|\le b_i-b_{i+1}$ before the last slope. At the last
slope reflection gives $|g_{n-1}|\le b_{n-1}$. Backward induction
gives $|g_i|\le b_i$. For the same induction applied to the tail,
subtract $(-1)^i g_i$ from twice $A_n-A_i$. The result at i differs
from that at i+1 by $(-1)^i(g_i-g_{i+1})$. Its absolute value is
therefore at most $b_i$. This proves
$|A_n-A_i|\le b_i$. Since the b's decrease and are nonnegative,
$i b_i\le V(1)-V(i+1)\le V(1)$.

For a sequence of such tori assume $n_j\to\infty$, $V_j(1)\le B$
eventually and $C_j(i)\to C(i)$ at each fixed i. The estimates
above give $i|A_i(C)-A_k(C)|\le2B$ for $1\le i\le k$ by taking
the limit in a comparison with $A_{n_j}(C_j)$. Completeness gives
a limit D for the partial sums. Insert a fixed truncation, then take
it to infinity. This gives the same D for the full sums and
$i|D-A_i(C)|\le B$. See `Mirrors.tail`, `movingLimit` and
`noRate` in [Axial.lean](Axial.lean). No rate of local convergence
or summability of C is assumed.

### Control

Start with the identity covariance in dimension 2n. Remove the
orthogonal projection onto the vector with entries $(-1)^i$.
Its translation kernel becomes
$1_{i=0}-(-1)^i/(2n)$. Every fixed entry tends to the corresponding
identity entry. The whole coefficient vanishes for every n, while
the limiting kernel gives one. This also follows by applying the
projection to the alternating vector. Lean verifies the entries'
limit and the finite cancellation in `hole_fixed` and `hole_full`.
The control uses a different law and shows why convergence of
individual entries by itself would leave a gap in the argument.

## A finite alternating sum with a geometric error bound

Use half period n+1 in this section. Put $f_i=C(i+1)$ and $v_i=V(i+1)$.
For both choices of sign and for $2j+i\le 2n$ require

$$
 \delta^{2j}(v\pm f)(i)\ge0.
$$

Indeed, place the first copy at distance $(i+1)/2$ from the mirror.
Place the last at $(i+1)/2+j\le n+1/2$. A forward difference on
each side of the pairing takes two differences of the pair function.
Repeat j times. This proves the requirement for reflected half-box
forms. See `polarOfReflection` in [Reflection.lean](Reflection.lean).
No comparison with the same-point variance is needed.

Write $S_n(f)=\sum_{i=0}^{2n}(-1)^i f_i$ for a symmetric list and
$F_0(f)=0$. Define

$$
 F_{k+1}(f)=f_0+\tfrac12\delta f(0)+\tfrac14 F_k(\delta^2f).
$$

[The Euler transformation](https://dlmf.nist.gov/3.9) motivates this
recursion. The period matters for the error. Add the alternating
sum to its one-position shift, keeping the two ends. More precisely
twice the alternating sum on $0,\ldots,b$ equals
$f_0+(-1)^b f_b$ plus the alternating sum of the first differences
on $0,\ldots,b-1$. Apply twice, using the symmetry at both ends.
For $n>0$ this gives the same recursion for $S_n$ with $S_{n-1}$
on the right.

Here are the error estimates. Nonnegative even differences for the
two signs give $|\delta f_i|\le\delta v_i$ before the midpoint
by convexity and symmetry. For $n\ge2$ we have
$0\le\delta^2 v_0\le\delta v_0\le v_0$.
At $n=1$ the second difference is twice the first. In that case
$S_0(\delta^2 f)$ is a single entry of modulus at most
$2\delta v_0$. At larger n the induction bound
$2\delta^2 v_0$ is at most $2\delta v_0$. Thus
$|S_n(f)|\le v_0+\delta v_0\le 2v_0$, including the trivial
one-entry base case. Iterating the recursion gives for $0\le k\le n$

$$
 \left|A_{n+1}(C)-(C(0)-F_k(f))\right|\le 2 V(1)4^{-k}.
$$

The final second difference can cost a factor of two exactly when
one entry remains. The bound on that entry is $v'_0$ for its new
comparison sequence, so the displayed constant still suffices.
See [Euler.lean](Euler.lean). The reading uses C from 0 through 2k.
For fixed k all those entries can be passed to the limit individually.

### Why these tests apply to ordinary Wilson plaquettes

This paragraph is a hand argument. Lean starts at the reflected
bilinear forms. Use the four-dimensional periodic pure Wilson
measure at nonnegative coupling with normalized product Haar
measure. Use a coordinate of even lattice period at least four.
For gauge-invariant real bounded probes use their actual reflected
copies, including the orientation of each link. A reflection through
sites leaves two boundary slices. Conditional on the links within
those slices the halves have independent, reflected densities, so
the pairing of a probe with its reflection integrates a square.

For a reflection between sites first condition on the links crossing
the two cuts. They are disjoint as vertex pairs. For each fixed
assignment, a gauge transformation at their endpoints sets them
to identity, preserving the measures of the remaining links and
the gauge-invariant integrands. Every mixed plaquette then pairs
a tangential link on one side with the inverse of its mirror.
Its nonconstant Boltzmann factor is the exponential of a nonnegative
multiple of the real dot product of the two lists of matrix entries
(real and imaginary parts). Expand all these exponentials. Each
term factors as matching real monomials with a nonnegative coefficient.
The remaining weights split between reflected halves. Each integrated
term is a nonnegative multiple of a square. Absolute uniform convergence
holds at fixed finite volume by compactness and the exponential series.
This proves positivity for either type of cut. Translation and reflection
of the lattice then give the entries of the required bilinear forms.
This is the mechanism of [Osterwalder and Seiler](https://doi.org/10.1016/0003-4916(78)90039-8).
For the real trace identity see also the local SU(2) proof in
[Transfer.lean](../gapchain/GapChain/Transfer.lean#L604-L663).

The finite bound thus applies to such probes when the unit sample
step is a lattice translation dividing the chosen period an even
number of times. For a limiting application one must still identify
the probe and prove the stated convergence.

## The spectral test

Consider a single vacuum satisfying [the VT assumptions in §3.1](../../library/opus56-free-e.md#L132-L177).
Let W(E) be the **square** of the maximum vacuum norm there.
The following inputs remain explicit.

* For positive E we have $W(E)\le C(1+E)^d$.
* For some positive ε and integer n, at any R greater than zero,
  $R^8 W(E)\le\varepsilon (1+RE)^n$ for all positive E implies
  that every positive energy is at least $1/(2R)$. This is
  `VT` in [Threshold.lean](Threshold.lean).
  In the notation of the cited theorem take n twice its exponent,
  and ε the square of its threshold. It is a substantial input.
* Use the positive stress representation with spin measures in
  [the convention of the scalar note](../../library/astra63-scalar-channel.md#L40-L70).
  Write $\mu=\rho_0+(2/3)\rho_2$ on squared masses $s\ge0$, including
  a longitudinal null contribution in $\rho_0$. These measures are
  locally finite and grow at most polynomially. Use $d^3k/(2E)$ on
  each shell and absorb common Fourier constants in the measures.

Choose time 0, longitudinal axis 1 and the Euclidean diagonal
difference $J_{11}-J_{00}$. Up to sign it continues to $T_{11}+T_{00}$.
This is a point insertion with separated arguments. Write $P=k_1^2$,
$r=k_2^2+k_3^2$, $q=P+r$. In the scalar channel the weight is
$(s+P+q)^2$. In the tensor channel the diagonal projector gives

$$
 (P+s)^2+q^2+2P(q+s)-(P+s+q)^2/3.
$$

These formulas follow by contracting the longitudinal tensor
$k_\mu k_\nu-sg_{\mu\nu}$ and the symmetric traceless projector
built from it. The off-diagonal square contributes $2P(q+s)$.
Subtracting $3/4$ of the tensor weight $(2/3)q^2$ for the energy
density leaves
$((2s-r)^2+13P^2+10Pr+16Ps)/6$. The scalar comparison holds
with factor one. In the other direction, the angular means for
one momentum density are $(s+q)q/3$ and $(5sq+2q^2)/9$.
For $s+q\le E^2$ these are bounded by $E^4$ and $(2/3)E^4$.
Integrating $4\pi k^2 dk/(2\sqrt{s+k^2})$ up to E costs at most
$\pi E^2$. Thus $W(E)\le A E^6\mu([0,E^2])$ with $A=\pi$ in
this normalization. [Weights.lean](Weights.lean) checks the polynomial
inequalities, including equality in the tensor comparison at P=0,
s=r/2. The field identification and the shell representation are
hypotheses.

For t positive let D be the alternating coefficient of this pair.
At longitudinal frequency $p=\pi$ put $b=\sqrt{p^2+s}$. The integral
over transverse momentum of the energy-density weight is

$$
 \pi\int_b^\infty (y^2-s)^2 e^{-ty}dy
 =\frac{\pi}{t}K(p,t,s),
$$

$$
 K=e^{-tb}\left(p^4+4p^2 b/t+(4p^2+8b^2)/t^2+24b/t^3+24/t^4\right).
$$

Here $y=\sqrt{s+p^2+r}$ and $d^2k_\perp=\pi\,dr$ after angular
integration. The primitive is minus the exponential times the sum
of the polynomial and its first four derivatives, divided respectively
by $t,t^2,\ldots,t^5$. Each term vanishes at infinity.
[Shell.lean](Shell.lean) checks the derivative and lower endpoint.
The longitudinal density is at least $3\pi/(4t)$ times the integral
of K against μ. In particular if D dominates that density then
$\int K\,d\mu\le tD$. This last inequality is called primary.

For $s\le u^2$, $tu^2\le1$ and $p\ge1$, we have $b\le p+s$.
Thus $p^4\mu([0,u^2])\le e^{1+tp}tD$. For an integer $l\ge1$,
choose $n\ge 8(l+1)+1+d$ before choosing $z\ge1$ with
$C\le\varepsilon z$. Put $t=z^{2l}$, $u=z^{-l}$ and $R=z^{l+1}$.
Test the following single inequality.

$$
 A z^{4l+2} e^{1+tp} D\le\varepsilon p^4. \tag{1}
$$

It implies $A R^2\mu([0,u^2])\le\varepsilon$. Below u this gives
$R^8 W(E)\le\varepsilon(RE)^6$. Above u use $RE\ge z$ and
$C R^8\le\varepsilon z^{8(l+1)+1}$ in the growth bound. This proves
the VT premise. The positive spectrum therefore starts no lower
than $1/(2R)$. [Bridge.lean](Bridge.lean) verifies the implication
with $C_t(0)-F_k(f_t)+2B/4^k$ in place of D, where $B$ eventually
bounds the separated finite-volume comparison $V_j(1)$.
For a fixed l and B the truncation error can be made smaller than
half the right side after weighting by taking k linear in t,
since $\log z\le t$ and $4^{-k}=\exp(-k\log4)$.
The absolute precision needed on the signed combination remains
exponential.

## From the physical density to measurements on finite tori

Here is a way to discharge **primary**. Let ν be the finite longitudinal
momentum measure of the time-separated pair, written in the coordinate
$x=k_1-\pi$. Thus $C(i)=a+(-1)^i\int\cos(ix)\,d\nu(x)$, with a possible
constant a. Assume ν dominates $g(x)\,dx$ on shrinking intervals about
zero, with g continuous at zero. With the positive shell representation
take g to be $3\pi/(4t)$ times the integral of $K(\pi+x,t,s)$ against
μ. Polynomial growth and exponential damping give continuity by dominated
convergence. On $|x|\le 1$ a constant times
$(1+s)^2\exp(-t\sqrt{s})$ suffices as a majorant at fixed positive t.
Then $t g(0)\ge\int K(\pi,t,s)\,d\mu$. The domination by ν follows
from the pointwise comparison of the spin weights and the transverse
integral above. This paragraph uses the physical representation as
input, outside Lean.

Sum $A_{2j+1}$ for $0\le j<m$. Its kernel against ν is

$$P_m(x)=\sum_{j<m}\sum_{i=0}^{2j}
  \big(\cos(ix)+\cos((i+1)x)\big).$$

Multiplying by $2(1-\cos x)$ telescopes to $1-\cos(2mx)$.
At multiples of $2\pi$ the sum equals $2m^2$. It is nonnegative
everywhere. For $|x|\le1/(2m)$ each cosine is at least a half,
so $P_m(x)\ge m^2$. Dividing by m, the left side converges to D
by averaging the converging sequence of partial sums. The right
side is at least $m\nu([-1/(2m),1/(2m)])$, whose lower limit is
at least g(0). This proves primary even in the presence of other
positive contributions. See [Peak](Peak.lean), [Fourier](Fourier.lean)
and [Local](Local.lean).

[Regulated](Regulated.lean) combines these bounds, allowing general
t, R and z. Assume the samples converge along one sequence, the periods
grow, the polarizations hold and $V_j(1)$ stays bounded. For $R,z\ge1$,
$t(z/R)^2\le1$, $C R^8\le\varepsilon z^m$, $n\ge\max(6,m+d)$, test

$$
 A R^2 e^{1+t\pi} t \left(C_j(0)-F_k(\operatorname{rest} C_j)
             +2 V_j(1)/4^k\right)\le\varepsilon\pi^4. \tag{2}
$$

It suffices for (2) to hold for arbitrarily large j, at fixed k.
The expression in parentheses bounds the full finite coefficient
above. The latter converges to D, so the same inequality holds with D.
Apply the two energy estimates with cut $u=z/R$. The resulting lower
bound is $1/(2R)$ in sample units. There is no volume prefactor or
tuning of k against the regulator. This result supplies neither
a cutoff error estimate for one j nor a proof of (2).

### Keeping the exponent fixed

Here is a change of units in the hand argument. Let the sampling step
in physical units be $H=z^l$ for an integer $l\ge1$. Take an admissible
step on the regulators (for instance a fixed positive integer dividing
the chosen half periods). Use $t=1,\ R=z,\ m=8(l+1)+1$. Multiply both
pair functions by $H^8$. With $W_H(E)=H^8 W(E/H)$, the shell measure
becomes $H^2$ times the pushforward of μ by $s\mapsto H^2s$, by scaling
the shell volume and the two degree-two weights. The new growth constant
is at most $C H^8$. Hence $C\le\varepsilon z$ in physical units suffices.
VT in these units follows by applying the original VT at HR. The
physical lower bound would be $1/(2Hz)$.

Thus (2) requires absolute precision of order $H^{-8-2/l}$ in the raw
pairs at a single physical scale. When the lattice and probes respect
interchange of axes 0 and 1 the two sign changes of the diagonal
difference cancel, giving $V_j(1)=C_j(0)$. This test can have k=0,
in which case it costs three times this pair and resembles the
one-distance criterion in [VT, Corollary 2](../../library/opus56-free-e.md#L178-L194).
For larger k it also uses the signed correlations. None of the powers
or constants here is evidence that the test passes. In particular,
for $d\mu=c\,ds$ on the positive half-line the primary lower bound
gives $e^{1+\pi}D\ge c\pi^4$ at t=1 in *every* choice of H. Then
(2) in the limit would require $A c z^2\le\varepsilon$. Reflection
positivity and a massless continuum of this strength cannot furnish
the required gain for growing z.

## Equal spacing gives no cancellation gain

This is a limitation of (2) under the continuum stress hypotheses.
It concerns the aspect ratio $t=1$ in sampling units. For the
centered pair at this ratio,

$$ C(0)\le D\le \tfrac52 C(0). \tag{8} $$

In fact every $A_j(C)$ with $j\ge2$ lies in this interval. Thus,
with the same normalization and thresholds, the estimate in (2)
forces a bound at least as stringent on the original axial pair.
The price of removing the exponential in t by this particular
change of units is the loss of a possible cancellation mechanism.

Here are the physical inputs to [Rotation](Rotation.lean).
Use [the angular convention in §1 of the scalar note](../../library/astra63-scalar-channel.md#L40-L70).
Let P be the axial pair of the diagonal difference and V four times
the positive momentum-density pair. In the positive shell formula
above their angular means are

| Spin | P | V |
|---|---|---|
| 0 | $s^2+8sq/3+28q^2/15$ | $4(q^2+sq)/3$ |
| 2 | $2s^2/3+4sq/9+56q^2/45$ | $(8q^2+20sq)/9$ |

Substitute the means $q/3,q^2/5$ for $k_1^2,k_1^4$ in the two
diagonal weights. Both columns have nonnegative coefficients.
In each row $V\le(4/3)P$ pointwise, checked by `spin_ratio`.
For the tensor row the difference is
$(12s-11q)^2/162+19q^2/810$. In either column the radial pair
multiplied by the squared distance is nonincreasing. Indeed change
variables from momentum k to $u=rk$ in the integral at distance r.
After multiplication by $r^2$ the common factor against $d^3u$
is $\exp(-\sqrt{r^2s+|u|^2})/(2\sqrt{r^2s+|u|^2})$, and each power
of $q=|u|^2/r^2$ also decreases. The origin in u is null.

Take $r_i=\sqrt{1+i^2}$, $P_i=r_i^2 P(r_i)$ and $V_i=r_i^2 V(r_i)$.
Rotate the separation $(1,i)$ to the time axis. The traceless
diagonal test rotates through twice the angle, its mixed term with
the shear vanishes by spatial reflection, and the Euclidean time-space
component contributes a minus sign. Thus

$$ C(i)=\frac{(i^2-1)^2}{(1+i^2)^3}P_i
         -\frac{4i^2}{(1+i^2)^3}V_i. $$

The diagonal coefficient vanishes at one and decreases on the integers
from two onward. The shear coefficient decreases from one onward.
Clearing denominators and expanding the two forward drops at $i=2+x$
and $i=1+x$ respectively gives polynomials with positive coefficients.
Both tails therefore start with a positive sign after alternation.
Let p be the first positive sequence starting at index two, and v the
second one starting at index one, both reindexed from zero. Denote
the length-j alternating sum starting with plus by $S_j$. Then
$A_{j+2}(C)-C(0)=S_{j+1}(p)+S_j(p)+S_{j+2}(v)+S_{j+1}(v)$.
Each sum is between zero and its first term. Their combined upper
bound is $18 P_2/125+V_1\le(18/125+4/3)P_0$. This proves (8),
including the antipodal correction before passage to the limit.
No assertion about other aspect ratios or a bare lattice rotation
through an arbitrary angle follows.
