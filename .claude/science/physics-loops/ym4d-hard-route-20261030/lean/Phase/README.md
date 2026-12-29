# Testing for one massive phase

The question here is whether **one** component of the calibrated SU(2)
smeared plaquette-energy limit has a gap. See [the construction and the
test for all phases](../Excitation/README.md). The estimate giving a
positive gap is still open. The [full problem](../../library/cmtev-contract-r8.md)
also requires the prescribed fields, short-distance predictions and
axioms for each group.

## One phase per test

Write $A_x$ for the components of a canonical decomposition of the
centred functional $\sigma$. Use all finite complex linear combinations
$Z$ of separated positive-time tuples. For a component, write $T_x(t)$
for its time translations and set

$$
D_x(Z,k)=\|T_x(k)(1-T_x(2))[Z]_x\|^2,\qquad
F_x(Z,k)=D_x(Z,k+1)-rD_x(Z,k).
$$

$D$ is the second difference of a reflected correlation with times
$2k,2k+2,2k+4$ in physical units. $F$ uses four times in total.
For $m>0$, put $r=\exp(-2m)$. [Selection](Selection.lean) gives

$$
(\exists x\ \mathrm{HasMassGap}(A_x,m))
\ \longleftrightarrow\
(\forall Z\ \exists x\ F_x(Z,0)\le0).
$$

In particular the phase on the right can be chosen after the coefficients
of the whole linear combination. Testing each basis element in its own
phase would lose information. No quotient by a potentially zero $D_x(Z,0)$
occurs. The fixed-phase implication to a gap uses the simplicity of the
time vacuum and density of the range of $1-T_x(2)$ on its complement.

Suppose the left side fails. Positive initial defects are an open cover
of the compact phase space. [Amplify](Amplify.lean) takes a finite
subcover with tests $Z_i$ and finds a **common** integer $k$ at which
$\sum_i F_x(Z_i,k)>0$ for every $x$. Indeed, writing $d_i(k)=F_x(Z_i,k)/r^k$,
the semigroup square in [Orbit](../Excitation/Orbit.lean) gives increasing
$d_i$. The discrete tangent and secant inequalities give

$$
k\sum_i d_i(0)_+
\le \sum_i rD_x(Z_i,k)/r^k
\le \sum_i rD_x(Z_i,0) + k\sum_i d_i(k).
$$

The first sum of positive parts has positive minimum, and the sum of
initial norms has finite maximum. Take $k$ sufficiently large.

At fixed $k$, [Mixing](Mixing.lean) and [Combine](Combine.lean) replace
the sum by one test, with arbitrarily small loss uniformly over phases.
Translate one summand far out in space. The mixed terms in $D$ are
differences of pairings whose disconnected terms cancel, even when
the component changes with the translation. The inverse-square
constants are common. Repeat this for finitely many summands. Finally
[Shift](Shift.lean) translates the resulting test forward in time by
$k$. Its initial defect is bounded below by some $\delta>0$ everywhere.

A separate way to check the key estimate uses the scalar spectral
measure of $T_x(1)^2$ on the moved vector. The variable $s$ lies in
$[0,1]$ and $d_i(k)$ integrates $(s-r)(s/r)^k$. The positive part
integrates to at least $d_i(0)_+$. On $[0,r]$ the absolute value of
the negative part is at most $r/(k+1)$ since
$(1-u)(1+u+\cdots+u^k)\le1$ for $u=s/r$. This gives the same eventual
strict sign uniformly, including continuous spectrum at $r$.

## A test in the original mixture

[Moments](Moments.lean) forms the four-time word $W$ with
$\mathop{\rm Re} A_x(W)=f(x)=F_x(Z,0)$. Starting with products at
iterated infinite separation in $\sigma$, it computes

$$
M_Z(b,n)=\int(b-f(x))^n\,dA(x).
$$

Here $A$ denotes the decomposition law. The definition of $M_Z$ on
the left uses only $\sigma$. The equality uses the canonical product
identity term by term in a finite expansion. The continuum limit is
taken *before* the iterated separations. No interchange of limits or
uniform estimates on increasing word lengths are assumed.

[Powers](Powers.lean) detects $\min f\le0$ by requiring, for every
$\epsilon>0$ and all sufficiently large real $b$, some integer $p\ge1$
with $M_Z(b,p)>(b-\epsilon)^p$. For large $b$, $b-f$ is nonnegative.
If the minimum is positive, take it as $\epsilon$. Otherwise full
support gives positive weight to $f<\epsilon/2$. Large powers detect
this weight, even if the minimizing set has probability zero.

## What is missing

[Optimum](Optimum.lean) minimizes the squared contraction factor over
the compact set of pairs $(x,q)$ with $0\le q\le1$ satisfying every
one-step inequality. The common excitation ensures $q>0$ at the
minimum. A gap exists in a phase exactly when **$q<1$**. The best
factor is determined by the mixture, since the moment test passes
for all $Z$ precisely at rates $m>0$ with $q\le\exp(-2m)$.

[Uniform](Uniform.lean) carries the result back to the calibrated
Wilson sequence. For every $0<r<q$ one finite test and one $\delta>0$
give $F_x(Z,k)\ge\delta r^k$ simultaneously for every phase and every
$k$. For each fixed $k$, the corresponding finite-torus defect is
eventually larger than $\delta r^k/2$. The cutoff threshold can
depend on $k$. Ruling out these witnesses at a single $r<1$ would
suffice. A power-law upper bound alone permits them. An exceptional
minimizer also need not enjoy properties established only almost
everywhere.

## Decay for a fixed observable

[Difference](Difference.lean) and [Quartic](Quartic.lean) give an
unconditional bound. For every finite test $Z$ there is a finite
$B_Z$ such that for every component and every integer $k\ge0$,

$$
(k+1)^4 D_x(Z,k)\le B_Z^2.
$$

To see the gain in the power, let $a(n)$ be the squared norm at
time $n$ of the class of one tuple with its vacuum projection
removed. Its second difference $D$ is decreasing and nonnegative.
Sum the second difference over an $n$ by $n$ square, starting at $n$.
This gives $n^2D(3n)\le a(n)-2a(2n)+a(3n)\le a(n)$. The connected
correlation $a(n)$ is at most $C/n^2$ beyond the clustering radius,
uniformly in the phase. Monotonicity handles times between multiples
of three. Compactness supplies a uniform initial bound for that tuple.
Use the triangle inequality for finite complex sums.

For an independent check on the exponents, in the scalar spectral
measure of the centered vector the comparison amounts to
$n^2(1-s)^2s^{3n}\le s^n$. Indeed $n(1-s)s^n\le1$ for $0\le s\le1$.

## How much must a state lose in one step?

[Dissipation](Dissipation.lean) gives a nonlinear estimate valid in
every component at every time. Write $a=D_x(Z,k)$ and
$u=D_x(Z,k)-D_x(Z,k+1)$. For any valid $B_Z$ above,

$$
a^5\le 32 B_Z^2 u^4.
$$

Convexity gives $D_x(Z,k+n)\ge a-nu$. If $a>0$ then $u$ is positive,
since otherwise the quartic upper bound fails at large $n$. Take
$n=\lfloor a/(2u)\rfloor$. At least $a/2$ remains at time $k+n$,
and $n+1>a/(2u)$. The weighted bound gives the inequality.

In particular if $D_x(Z,1)>rD_x(Z,0)$ then

$$
D_x(Z,0)\le 32 B_Z^2(1-r)^4.
$$

This shows where a uniform gap could fail. Scale a simultaneous
witness from [Uniform](Uniform.lean) so $P(Z)\le1$, where
$P(Z)=\sup_{x,k}(k+1)^2\sqrt{D_x(Z,k)}$. As $r$ approaches one,
its initial squared norm must go to zero in **every** component.
Renormalizing it in Hilbert norm can make the quartic constant
diverge. The desired one-step loss would be linear in $a$ with
a positive uniform coefficient.

The exponent cannot be improved using this power bound and curvature
alone. For the scalar comparison below, $u=4a/(k+5)$ and
$6u^4\le256a^5$. As $a$ goes to zero this excludes any fixed
positive lower bound $u\ge c a^\alpha$ for $\alpha<5/4$.

## A bound from the location of a maximum

The distinction between a finite envelope and a uniform bound on
**where it peaks** is decisive. [Peak](Peak.lean) gives an equivalent
condition involving finite tests alone. Write
$W_x(Z,k)=(k+1)^4 D_x(Z,k)$. Suppose that for some common $N$,

$$
\forall Z\ \exists x\ \exists i\le N\ \forall k,\qquad
W_x(Z,k)\le W_x(Z,i).
$$

Then one phase has a gap at least $\log(4)/(2N+1)$ in physical
time units. In fact put $r=\exp(-2\log(4)/(2N+1))$. A positive
initial defect in the selected component would imply
$D_x(Z,2N+1)>r^{2N+1} D_x(Z,0)= D_x(Z,0)/16$ by persistence.
The weight at that time is $16(N+1)^4$. This contradicts the
maximum since $D_x(Z,i)\le D_x(Z,0)$. Apply phase selection.
Conversely if a phase has a gap, a polynomial times the corresponding
exponential is bounded by one at all sufficiently late times,
uniformly for every test after factoring out $D_x(Z,0)$. A maximum
then occurs within the same finite interval for each test.

The unresolved issue is a common $N$ for the Wilson limit. The
comparison below has bounded, strictly increasing $W(k)$ with
no maximum at any finite time.

## A rate chosen after the state

A preparation is a sequence of finite tests with
$P(Z_i)\le1$ and $P(Z_j-Z_i)\le 2^{-i}$ for $j\ge i$. In particular
the moved vectors are Cauchy in each physical space. Only finite
readings are used in the theorem.

[Profile](Profile.lean) constructs **one** preparation such that for
every $r>0$, $q\le r$ holds exactly when

$$
\exists B\in\mathbb R\ \forall K\ \exists k\ge K\
\forall I\ \exists i\ge I\ \exists x,\qquad D_x(Z_i,k)\le B r^k.
$$

For $r\ge q$ the minimizing phase works for every preparation, with
$B=1$. Consequently to prove a positive gap in one phase it suffices
to prove this displayed estimate for every preparation with some
$0<r<1$ **chosen after the preparation**. Both the phase and the
approximant may depend on the time. The order of the two unbounded
indices matters. An isolated pair with both indices large does not
give the displayed estimate.

Here is how the single preparation is built. At stage $n$ let
$r_n=q-q/(n+2)$ and $b_n=n+2$. Take a common positive defect at
$r_n$ and scale its test to make $P$ as small as needed. The
[normalized tangent estimate](Growth.lean) still gives a time $k$
with squared norm above $5b_n r_n^k$ everywhere. At this fixed time
a [spatial translate](Perturb.lean) adds it to the previous test
with loss less than $b_n r_n^k$. Translation leaves $P$ unchanged.
The resulting norm exceeds $2\sqrt{b_n r_n^k}$. The
[remaining budget](Series.lean) is at most $\sqrt{b_n r_n^k}$ and
at most half the preceding budget. Every later approximant then
has squared norm above $b_n r_n^k$ at time $k$. Its initial norm is
at most one. The secant inequality therefore forces a positive
normalized slope at $k$, and the lower bound persists at every
later time with the corresponding power of $r_n$. Given $B$ and
$r<q$, take $n$ with $b_n>B$ and $r_n>r$.

The quartic estimate by itself cannot supply the missing exponential.
The [scalar comparison](../Excitation/Tail.lean) in the base proof
starts with the correlation $C(k)=1/((k+1)(k+2))$. Its second
difference $D(k)=6/((k+1)(k+2)(k+3)(k+4))$ has the stated order
and fails even a sparse exponential bound. This checks the inference.
There is no identification of that example as a Wilson correlation.

## Probability of a gap and a four-point measurement

In [the construction](../Excitation/Component.lean), almost every
phase has a smooth quadruple with nonzero connected four-point
function. An optimizer for the contraction factor could lie in
the exceptional set. Any **strictly positive probability** of gapped phases would
resolve this particular issue. The size of that probability is unknown.

Fix $m>0$, $r=e^{-2m}$ and $G_m=\{x:\mathrm{HasMassGap}(A_x,m)\}$.
[Weight](Weight.lean) proves the identity

$$
1-P(G_m) = \sup_Z P(f_Z>0),\qquad f_Z(x)=F_x(Z,0).
$$

The supremum ranges over single finite tests. The failure set is
the union of their open violation sets, possibly uncountably many.
On any nonempty compact subset of the failure set, amplify a finite
subcover and separate the translated summands as in the one-phase
argument. This gives one test strictly violating the bound everywhere
on that subset. Inner regularity gives the identity. The compact
subset itself need not support a canonical decomposition.

There is a formula in the original mixture alone. Write
$h(s)=s+s^2(1-s^2)/2$. For every real $s$,

$$
1-h(s)=(1-s)^2((s+1)^2+1)/2,\qquad
s\le0\ \Longrightarrow\ h(s)\le0 .
$$

Hence $h$ and every positive iterate are bounded above by the
indicator of $s>0$. For $|s|\le 1/2$ the iterates increase, stay
in $[-1/2,1]$ and converge to a fixed point. Only $0$ and $1$
are possible there. The limit is $1$ exactly for $s>0$. In particular
an atom at zero contributes zero. Apply [bounded convergence](Sign.lean)
to $s=a f_Z$ with $a>0$ small enough for this one test. Continuity
and compactness allow that choice.

[ReadSign](ReadSign.lean) evaluates the iterates using finite
arithmetic on moments. From the moments $M_j$ of a variable $s$,
start with $R_{0,j}=M_j$ and use

$$
R_{i+1,j}=R_{i,j+1}+(R_{i,j+2}-R_{i,j+4})/2.
$$

These are the moments of $h(s)^i s^j$. Replace the input sequence
by $R_{i,0}$ and repeat. Start with $(-a)^j M_Z(0,j)$ from the
separated words above. After $n+1$ replacements take moment one.
[Distribution](Distribution.lean) calls this number
$\mathrm{statistic}(\sigma,m,Z,a,n)$ and proves, for every real $b$,

$$
\big(\forall Z,\ a>0,\ n\ge0,\quad
\mathrm{statistic}(\sigma,m,Z,a,n)\le b\big)
\iff P(G_m)\ge 1-b.
$$

This determines the gap probabilities identically for every
canonical decomposition. [Together](Together.lean) uses $b<1$ to
obtain the gap, the scalar OS properties, motion off the vacuum and
the smooth connected four-point measurement in the **same** phase.
This is conditional. Even a nonzero connected four-point function
of a composite would not alone identify the full interacting theory.
The moments here use iterated separation after the cutoff limit.
The recursion can require arbitrarily high orders for a given $Z$.

## A formula with two moments

Allow the finite test to vary. [Two](Two.lean) gives the sharper
description, stated in Lean as equivalence of the lower bounds
for every $b\in\mathbb R$,

$$
P(G_m)=\inf_Z M_Z(1,2)=\inf_Z E[(1-f_Z)^2].
$$

Only the first and second moments enter. The test can still contain
arbitrarily many fields and arbitrarily large translations. All
moments here are in the continuum limit. Positivity of each number
in the infimum would leave the uniform lower bound open.

### How to weight a vector across phases

For any continuous real $g$ on phase space and any finite
positive-time test $Z$, [Localize](Localize.lean) constructs a single
finite positive-time test $W$ at each tolerance $\epsilon>0$ with

$$
\|[W]_x-g(x)[Z]_x\|<\epsilon
\quad\text{for every }x.
$$

First take a tuple $X$ as input and $g(x)=A_x(Y)$.
[Product](Product.lean) translates $Y$ into positive time and
controls the reflected lists including their [permutation](Permute.lean).
Write $R_X$ for the reflection of $X$ followed by $X$.
Translate $Y$ later in time to $V$, then far in space to $U$.
Use the concatenation of $X$ and $U$ as the new test. Write
$a=A_x(R_X)$, $d=A_x(R_V)$, $b=A_x(R_X U)$ and
$c=A_x(R_X R_U)$, with juxtaposition denoting concatenation.
Translations leave the phase mean unchanged. [Separate](Separate.lean)
uses the common inverse-square estimates first to make $|d-g^2|$
small, then to make both $|b-ag|$ and $|c-ad|$ small. The second
choice may depend on the first. In particular no bound uniform
over all translated tests was assumed.

By [reflection positivity and the matrix elements](Estimate.lean)
the squared error is

$$
g^2a-2gb+c=(c-ad)-2g(b-ag)+a(d-g^2).
$$

Continuity and compactness bound $|g|$ and $a$ uniformly, giving
the desired error. [Multiply](Multiply.lean) extends from tuples
to finite sums with complex coefficients and proves the algebra
rules. Since tuple expectations separate phases, the real
[Stone–Weierstrass theorem](Continuous.lean) then gives all $g$.

### Sharpness

[Approximate](Approximate.lean) controls the error in $D$ for
**all** ages simultaneously. The difference operator costs at most
two in norm and every time shift is contractive. Thus $f_W$ can
approach $g^2 f_Z$ uniformly. For each compact $K\subset G_m^c$
choose $Z$ with $f_Z\ge d>0$ there and set

$$
g=\frac{\sqrt{\max(f_Z,0)}}{\max(f_Z,d)}.
$$

Then $v=g^2 f_Z$ is in $[0,1]$ and equals one on $K$.
[Gain](Gain.lean) bounds $2f_W-f_W^2$ from below by
$v-3\epsilon$ when $|f_W-v|\le\epsilon\le1$. Inner regularity
gives the upper bound on the infimum. The opposite bound holds
pointwise since $f_W\le0$ on $G_m$. No assumptions on the
boundary measure, discrete phases or purity are used. The missing
estimate is a **common** $b>0$ for some $m>0$ in the calibrated
limit. [Together](Together.lean) applies with ceiling $1-b$.

## Fixed finite torus measurements

[Place](Place.lean) turns a formal span $H$ into a positive-time
test $Y$ by replacing its coefficients by their real parts and
translating each tuple above the reflection plane. Any one such
rule works. The vacuum mean in each phase is
$h_x=\operatorname{Re} A_x(H)$. For the mixed functional $\sigma$ write

$$
R(H,k)=\operatorname{Re}\sigma(\operatorname{pair}(Y,k))
=E\big[h_x^2+\|T_x(k)([Y]_x-h_x\Omega_x)\|^2\big].
$$

The second term is nonnegative and tends uniformly to zero for
this $Y$. [Project](Project.lean) proves this on tuples by
inverse-square clustering. Contraction lets us use the latest
of finitely many sufficient times. Linearity and the norm bound
extend the argument to the finite span. Thus
[Reflected](Reflected.lean) gives $\inf_k R(H,k)=E[h_x^2]$.

Take $H$ to be the unit minus the signed four-time word for $f_Z$.
[Wilson](Wilson.lean) proves that the following finite-torus
condition is **equivalent** to $b\le P(G_m)$. For every $Z$, every
integer $k\ge0$ and every $\epsilon>0$, the real torus value of
$\operatorname{pair}(Y,k)$ is at least $b-\epsilon$ at arbitrarily late
cutoffs of the same extraction. The limit exists for each such
fixed test. The common lower bound is the issue, with no common
cutoff required. The formulas are independent of the placement
rule. There is no assumed identification between different Wilson
subsequences.

## A lower bound without choosing a trial mass

Write $u=D_x(Z,0)$ and $v=D_x(Z,1)$. [Loss](Loss.lean) studies

$$
L(Z)=E[1-2v+u^2]=E[(1-u)^2+2(u-v)].
$$

Both terms on the right are nonnegative. To measure $L$ use
$1-2\operatorname{Re}\sigma(\operatorname{stencil}(Z,1))+R(H,k)$
with $H=\operatorname{stencil}(Z,0)$ and take the infimum over
$k$. [Threshold](Threshold.lean) gives the same finite-cutoff
quantifiers as above for this expression.
[Mass](Mass.lean) proves that a common lower bound $b>0$ implies

$$
P(G_{b/8})\ge b/4.
$$

In particular there would be a phase at that rate with the
nonzero connected four-point measurement. Conversely any
$P(G_m)>0$ with $m>0$ gives the common lower bound
$(1-e^{-4m})P(G_m)$ by completing the square on $G_m$.

For the forward implication take $g=1/\sqrt{\max(u,1/2)}$ and
$r=e^{-2m}$. Then $g^2u\le1$ and $2f_Z-f_Z^2\le g^2v+1-r$.
For $u\le1/2$ use $2f_Z\le2v$. For $u>1/2$ and $f_Z>0$ use
$v/u>r$. Otherwise the left side is nonpositive.
[Penalty](Penalty.lean) checks the errors in both readings.
Approximation by finite tests gives
$b\le2E[(1-f_Z)^2]+2(1-r)$. The two-moment identity yields
$P(G_m)\ge b/2-(1-r)$. Set $m=b/8$ and use $1-r\le2m$.

### An unconditional estimate and its limitation

Let $Q$ be the mixed first difference
$\operatorname{Re}\sigma(\operatorname{pair}(Z,0)-\operatorname{pair}(Z,1))$.
[Bound](Bound.lean) proves, for every $B\ge0$,

$$
Q\le B\quad\Longrightarrow\quad L(Z)\ge\frac{2}{B+2}.
$$

This bound is independent of the support, number of fields and
number of terms. In a phase put $M=1-T_x(2)$, $z=[Z]_x$ and
$Q_x=\langle z,Mz\rangle$. Positivity on $sz-Mz$ gives
$2su\le s^2 Q_x + u-v$. Add $(u-(1-2s))^2\ge0$, average and
set $s=1/(B+2)$.

The bound deteriorates with $B$. As a check, take a single
transfer eigenvalue for $T(2)$ equal to $1-1/(B+2)$ and choose
$\|z\|^2=B(B+2)$ for $B>0$. Then $Q=B$, $u=B/(B+2)$ and
$L=2/(B+2)$. This scalar calculation tests the inequality alone.
It gives no evidence that these eigenstates occur in a Wilson
phase. A sequence with $L\to0$ must have $Q\to\infty$.
Whether the Wilson interaction excludes such a sequence is open.

## Excluding an interval inside the transfer spectrum

[Interior](Interior.lean) gives a different sufficient condition
on **one phase**. Write $T$ for its Euclidean time evolution. Fix
$0<q<1$ and $0<c\le(1-q)^2$. It suffices to prove

$$
\|(T(2)-q)z\|^2\ \ge\ c\|z\|^2
$$

for every finite positive-time test vector $z$. The conclusion
is a gap of at least $c/4$. [Repeat](Repeat.lean) calls this
condition $\mathrm{Avoids}$ and uses only the three raw reflected
squares at ages 0, 1 and 2. No such interval is currently excluded.

### Why separated copies matter

[SpatialProduct](SpatialProduct.lean) multiplies finite positive-time
tests with one test translated far in space. [Pack](Pack.lean)
reorders the two incoming and two outgoing tuples. Clustering gives
factorization of the matrix elements in the limit at any fixed
time. [ProductLimit](ProductLimit.lean) extends this to four
arbitrary finite sums. Repeated use in a closed inequality gives
the corresponding inequality for powers of the three squares.
Each limit is taken with the other tests fixed. There is no
uniformity assumption in the number of copies.

Take as input $T(k)(1-T(2))z$, itself represented by a finite test.
Write $x=D(k),\,y=D(k+1),\,z'=D(k+2)$ for its three squares.
When $y<x$ put $a=y/x$ and $b=z'/x$. Then $a^2\le b\le1$ and
the power inequalities give

$$
c\le b^n-2qa^n+q^2=(b^n-a^{2n})+(q-a^n)^2 .
$$

[Crossing](Crossing.lean) takes the first $n$ with $a^n\le q$.
The overshoot is at most $1-a$. If
$1-2a+b<(c/2)(1-a)$, then $1-a<c/2$ by curvature,
and $b-a^2\le(c/2)(1-a^2)$. By induction
$b^n-a^{2n}\le c/2$. The squared overshoot is strictly below
$c/2$, a contradiction.

Thus $x-2y+z'\ge(c/2)(x-y)$, also valid at $x=y$.
[Telescope](Telescope.lean) shows that
$(c/2)D(k)-(D(k)-D(k+1))$ is increasing. It is bounded above
by $(c/2)D(k)$, which tends to zero by the fixed-test estimate.
At age zero this gives $D(1)\le(1-c/2)D(0)\le e^{-c/2}D(0)$.
The one-step criterion gives the claimed mass. In particular,
if no mass works, every $q\in(0,1)$ is an approximate eigenvalue
of $T(2)$, witnessed by finite test vectors.

## A strict improvement on one bounded interval

Put $R=Q+2$. We have $RL\ge2$. Choose $0<s<1/2$ and $0<\eta\le1$.
It would suffice to improve the constant from 2 to $2+\eta$ **only
for tests satisfying $1/2<sR<2$**. [Band](Band.lean) gives

$$
P(G_{s^3\eta/128})\ge s\eta/4.
$$

[Window](Window.lean) applies this to the calibrated extraction.
At finite cutoff $j$ use the first difference plus two for $R_j$
and the reading before taking the infimum over ages for $L_{j,k}$.
For each finite $Z$, each integer $k\ge0$ and each $\epsilon>0$,
require arbitrarily late $j$ such that

$$
1/2<sR_j<2\quad\Longrightarrow\quad R_j L_{j,k}\ge 2+\eta-\epsilon.
$$

For any placement rule the existence of such $s,\eta$ is equivalent
to some $P(G_m)>0$ at positive $m$. The forward direction uses the
open interval and then the infimum over $k$. In the reverse direction
use the common lower bound $b>0$ on $L$, take $s=\min(1,b)/8$
and $\eta=1$. [FiniteBand](FiniteBand.lean) proves the equivalence
with the existential quantifiers. It leaves the endpoints free.

### Proof of the rate

In a phase put $H_s=1-2v+u^2-4s+4s^2+2s^2Q_x$. This is nonnegative
by the affine estimate. In the mixture,

$$
R E[H_s] = RL-2+2(1-sR)^2 .
$$

Inside the interval the improvement gives $E[H_s]\ge s\eta/2$.
Outside, the last square already suffices.

[Strict](Strict.lean) shows that $H_s\ge\delta$ for all tests in a
single phase, $0<\delta\le1$, implies the interior exclusion with
$q=1-s$ and $c=\delta s^2/8$. Indeed,
$$
H_s=(u-(1-2s))^2+2\langle (s-M)z,M(s-M)z\rangle.
$$
Scale the test to $u=1-2s$ when $u>0$. Undoing this scaling gives
$\delta u\le 2\|(s-M)z\|^2$, valid also for $u=0$. Apply
$s^2\|z\|^2\le 2u+2\|(s-M)z\|^2$ and the interior result.

[Margin](Margin.lean) starts with $E[H_s]\ge b$ for every test and
$0<b\le1$. For $m=bs^2/64$ every phase outside $G_m$ has a test
with $H_s<b/2$. Cover any compact subset of this open set with
finitely many such tests. Take their pointwise minimum together
with the zero test, whose cost is at most one. Its integral is
still at least $b$. Thus the compact subset has probability at
most $1-b/2$. Inner regularity gives $P(G_m)\ge b/2$.

For this last step [Choose](Choose.lean) approximates switching
between $Y$ and $Z$ by approximating $Y+g_n(Z-Y)$ with
$g_n=\min(1,n\max(H_s(Y)-H_s(Z),0))$ evaluated in each phase.
Uniform norm bounds give dominated convergence. [Minimum](Minimum.lean)
iterates the argument with the bound from the zero test. Selectors
are used only to construct tests for this proof. The proposed torus
bound has to hold for ordinary finite linear combinations.

## Fixing one first difference

In fact the following two statements are equivalent, by
[FixedCost](FixedCost.lean).

* For some $m>0$, $P(G_m)>0$.
* For some $B>0$ and $\delta>0$, every $Z$ with $Q=B$ has
  $L\ge 2/(B+2)+\delta$.

To get a mass from the second statement put $s=1/(B+2)$ and $H=E[H_s]$.
If $Q\le B/2$, the square in $RH$ gives $H\ge s(1-2s)^2/2$.
Otherwise set $t^2=B/Q<2$. [Rescale](Rescale.lean) uses the
sum of the square and the positive quadratic form in $H_s$ to give

$$
\delta\le H(tZ)\le 8H(Z)+2((t^2-1)(1-2s))^2.
$$

The error is $2t^4(1-sR)^2\le t^4 R H(Z)\le (2B+8)H(Z)$
by [Dilation](Dilation.lean). With
$b=\min(1,s(1-2s)^2/2,\delta/(16+2B))$ the conclusion is
$P(G_{bs^2/64})\ge b/2$. The opposite implication follows
from the earlier common lower bound by choosing $B$ large.

### Three readings from the same Wilson torus

At cutoff $j$, take the first difference $Q_j$, the real stencil
value $v_j$ at age one, and the reflected square $w_{j,k}$ at age
$k$ of the placed age-zero stencil. [QuarticTest](QuarticTest.lean)
tests the following inequality for each finite $Z$, each $k\ge0$,
each $\epsilon>0$ and arbitrarily late $j$.

$$
(1-2/(B+2)-\delta)Q_j^2-2B Q_j v_j + B^2 w_{j,k}\ge -\epsilon.
$$

Pass to the limit at fixed $Z,k$, then take the infimum over $k$.
When $Q>0$, [Homogeneous](Homogeneous.lean) identifies the resulting
left side with $Q^2(L(\sqrt{B/Q}\,Z)-2/(B+2)-\delta)$.
When $Q=0$ only a nonnegative term survives. This proves equivalence
to the fixed normalization, with the **same** $B,\delta$.

[Calibrated](Calibrated.lean) obtains this torus inequality at
$\delta=0$ for every $B>0$. A common $\delta>0$ for even one
$B>0$ would give the stated rate and simultaneous phase conclusions.
If there is no positive probability of a positive gap, then for
each $B,\delta>0$ a **fixed** $Z,k,\epsilon$ witnesses failure
at every sufficiently late cutoff, by [Alternative](Alternative.lean).
Which case occurs remains open.

### Why the inverse-square bound is insufficient

[Comparison](Comparison.lean) tests the fixed normalization on
the scalar sequence $C(k)=1/((k+1)(k+2))$ from
[Tail](../Excitation/Tail.lean). Take $a$ shifts of two and $b$
second differences. The result is
$$
C_{a,b}(k)=\frac{(2a+k)!(2b+1)!}{(2a+k+2b+2)!}.
$$
[BetaMoment](BetaMoment.lean) checks the recurrences directly.
Equivalently integrate $x^{2a+k}(1-x)^{2b+1}$ from zero to one.
Thus these operations correspond to multiplying the original vector
by $x^a(1-x)^b$ in the spectral representation.

Scale the sequence by a positive constant so its first drop is $B$.
For the resulting second differences at ages zero and one,

$$
u/B=(2b+3)/(2a+2b+4),\qquad
v/u=(2a+1)/(2a+2b+5).
$$

Choose $b=n$ and $a=\lfloor(B+1)(n+1)\rfloor$. The ratios tend to
$1/(B+2)$ and $(B+1)/(B+2)$. Consequently $1-2v+u^2$ approaches
$2/(B+2)$ for **every** $B>0$ using the same initial sequence.
This comparison concerns the scalar decay estimate. It makes no
claim about the Wilson moments.

## A positive margin for products of unbounded degree

[ProductTests](ProductTests.lean) proves the strict estimate on
an infinite family in the calibrated SU(2) limit. Fix a canonical
decomposition. There are one finite test $X$, one increasing
sequence of integer spatial positions $a_j$, and $0<r<1$ common
to every phase. Write $X_J$ for the product of the translates
at the sites in $J$, and $X_\varnothing$ for the unit. At each
insertion the two tuples [have disjoint supports](Disjoint.lean).
At stage $n$ take

$$
Z=\sum_{J\subseteq\{0,\ldots,n-1\}} z_J X_J
$$

with arbitrary complex coefficients. No independence of the
Wilson fields is assumed. In a phase put $E_i(Z)=\|T(i)[Z]\|^2$
and $e_i=E_i(X)$ for $i=0,1$. Then

* The $2^n$ vectors are linearly independent. If the empty
  coefficient vanishes, $E_1(Z)\le r E_0(Z)$.
* For $i=0,1$, $W_i=\sum_J |z_J|^2 e_i^{|J|}$ satisfies
  $W_i/2\le E_i(Z)\le2W_i$. If only terms with at least $d$
  factors occur, [Degree](Degree.lean) gives
  $E_1(Z)\le 4 r^d E_0(Z)$.
* For **all** coefficients the mixture has $L(Z)\ge b=1-r^2$.
  The three-reading test above holds with $B=4/b$ and
  $\delta=b/2$ on this entire family.

All these constants are independent of $n$. The spacing is
chosen recursively, with no upper bound. There is no analogous
result here for arbitrary choices of locations, arbitrary local
tests or all time translates. In particular neither density in
the physical space nor invariance under evolution has been shown.
The degree estimate concerns a single time step.

There is a concrete obstruction to inferring density from these
estimates alone. Drop $a_0$ and build the products starting at
$a_1$. [TailSites](TailSites.lean) lifts every such combination
$Y$ to the full family with a zero coefficient at the first
singleton. The same lower bound on $L$ still holds. But in
**every** phase [Omission](Omission.lean) gives

$$
\|[X_{\{0\}}]-[Y]\|^2 \ge e_0/2>0 .
$$

Indeed, the coefficient of the first singleton in the difference
is one, so its contribution to $W_0$ is $e_0$. This rules out
density for the smaller family even with the unit included. It
leaves the density question for the original sequence open.

### Preserving the constants at finite separation

[Arrays](Arrays.lean) takes a common excitation and represents
its image under $1-T(2)$ by $X$. It is orthogonal to the vacuum
in every phase, with $0<e_1<r e_0$ uniformly by compactness.
To add a new site, split the coefficients into $u$ for terms
without that site and $v$ for those including it. At infinite
separation the matrix elements give the two diagonal blocks

$$
E_i(u)+e_i E_i(v).
$$

Here $E_i(u)$ denotes the energy of the old combination with
coefficients $u$. Cross terms vanish by the vacuum orthogonality.
The [weight](Weights.lean) has exactly this recursion. The
[contraction](Split.lean) and both [comparisons](Balance.lean)
are strict for each nonzero allowed coefficient vector in the
limit. For the contraction, if $v\ne0$ the new block gains the
strict factor from $X$. If $v=0$ the old block gives strictness.

One sufficiently large finite displacement works for all
coefficients and phases at this stage. Otherwise take failing
displacements tending to infinity. Normalize the coefficient
vectors, extract convergent subsequences of them and of the
phases, and use the [matrix limit](Insert.lean) and finite sums
to contradict strictness. The [compactness argument](Sphere.lean)
is repeated only for each finite stage. [Tower](Tower.lean)
chooses one sequence realizing the estimates for all stages.

Finally [BlockLoss](BlockLoss.lean) passes the same ratio to
the moved vector. Put $s=1-r$. In each phase $E_1\le r E_0$
implies $u=D(0)\ge sQ_x$ by expanding $\|(T(2)-r)[Z]\|^2$.
The affine estimate gives $u-v\ge 2su-s^2Q_x\ge su$.
[AllCoefficients](AllCoefficients.lean) removes the empty term,
since moving kills the vacuum. Completing the square and
averaging proves the common lower bound. The family is closed
under scalar multiplication, which suffices for the normalized
polynomial test.

## Verification

Run `python3 verify.py "$(mktemp -d)/proof"` here with the Lean 4.33.1
environment of the [base proof](../Excitation/README.md). This checks
the pinned combined source and all listed theorem dependencies against
the supplied compiled imports. It does not rebuild the imported
construction. The proof log and exact combined source stay in the new
directory. The [infrared](../../parts/gap--infrared.md) and
[phase probability](../../parts/gap--phase-law.md) logs record
checks and open obligations.
