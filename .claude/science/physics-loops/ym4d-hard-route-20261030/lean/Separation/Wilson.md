# What a missing set of spatial links can hide

These finite-volume estimates are a separate attempt at the missing
Wilson estimate in [the spectral test](README.md). The passage from
the Wilson law to the Lean inputs below is a hand argument. In particular
the spectral test has **not** been met.

## A two-neighbour comparison for prescribed links

Consider the SU(2) Wilson vacuum on a finite periodic spatial lattice
with all periods at least four and coupling $\beta\ge0$. Denote three
consecutive slices in temporal gauge by $U,X,V$ and a physical
test by f. Let P be the normalized vacuum transfer, with stationary
measure ν. Put $\mathcal D(f)=\langle f,(1-P)f\rangle_\nu$.
Time reversal and stationarity give
$\mathbb E(f(X)-f(U))^2=\mathbb E(f(X)-f(V))^2=2\mathcal D(f)$
for a real test. Complex tests split into real and imaginary parts.

Take k specified spatial links I with no two in a common plaquette
and write $Z=X_{I^c}$. Use the real unit quaternions with normalized
Haar measure, so half the real trace of $xy^{-1}$ is $x\cdot y$.
The four spatial staples incident to link i sum to $h_i(Z)$ with
$H_i=|h_i|\le4$. The two temporal staples sum to $w_i=U_i+V_i$,
of length at most two. Given $Z,U,V$ the missing links s have density

$$
 q_w(s) \propto \exp\left(\beta\sum_{i\in I}(h_i+w_i)\cdot s_i\right)
$$

against product Haar. Indeed the three-slice weight is the product
of the two Wilson kernels and the two outside ground-state factors.
The spatial half-weights combine on X. Each remaining plaquette
that uses a missing link gives exactly one of the six scalar products
above by cyclically permuting or inverting the product. This also
explains why no prior independence of U and V given Z is needed.
See [row 1298, (7)](../../library/gap-solve34-astra62.md#L98-L108).

For $0<r\le1$ let $b_r$ be the Haar measure of a closed chordal
r-ball on the unit sphere, independent of its centre by multiplication.
It is positive since finitely many translates of the open ball
cover the compact group. Set

$$
 L(H)=\begin{cases}
 2-H^2/4 & H\le 2,\\
 2/H & H>2,
 \end{cases}
 \qquad
 \delta(Z)= b_r^k\exp\left[-\beta\sum_{i\in I}(L(H_i)+6r)\right].
$$

For almost every z,

$$
 \frac{\delta(z)}{2+\delta(z)}
 \operatorname{Var}(f(X)\mid Z=z)
 \le\mathbb E[\operatorname{Var}(f(X)\mid Z,U,V)\mid Z=z]. \tag{3}
$$

Averaging the right side gives at most $2\mathcal D(f)$ by predicting
with f(U). For fixed k the worst exponential cost in (3) can be
made arbitrarily close to $2k\beta$ by choosing r small before taking
the cutoff limit. Compare the $8k\beta/3$ estimate for general
sets in [row 1315's two-observation argument, (14)–(15)](../../library/gap-solve35-astra62.md#L172-L192).
Here I must be plaquette-separated.

**Proof.** For each coordinate take two fields $a=h+w$ and
$a'=h+w'$ at the same z. Project the candidate point to
$h/\max(2,H)$ and extend it to a unit vector x by adding a vector
orthogonal to $h,a,a'$. There is a fourth dimension. For $H\le2$,

$$ |a|-a\cdot x\le 1+|a|^2/4-a\cdot h/2
       = 1+(|w|^2-H^2)/4\le L(H). $$

For $H>2$ use $2H|a|\le |a|^2+H^2$ to get
$|a|-a\cdot x\le |w|^2/(2H)$. These bounds also hold for $a'$.
On the r-ball about x each loss increases by at most $6r$.
The normalizer is at most $\exp(\beta\sum |a_i|)$ for product
probability measure. Both densities therefore have a common
subdensity of mass at least δ on the product of these balls.
[Staple](Staple.lean) and [Overlap](Overlap.lean) check the geometry
and integral for an arbitrary probability supported on unit links
with the stated ball bound. The product norm in Lean is the maximum
of the Euclidean norms.

Now let $c_y,d_y$ be the mean and variance of the test in posterior y,
where y denotes both neighbours. Integrating
$(c_y-c_{y'})^2\le2((f-c_y)^2+(f-c_{y'})^2)$ against the smaller
density gives $\delta(c_y-c_{y'})^2\le2(d_y+d_{y'})$. Average over
independent y and y' at fixed z to get
$\delta\operatorname{Var}(c_y)\le2\mathbb E d_y$. Adding back
the conditional variance gives (3). See [Variance](Variance.lean)
and [Redraw](Redraw.lean). The centered mean and the error integrals
appear explicitly in the latter. At a fixed grid the tilt densities
are uniformly bounded above and below by positive constants, so
square integrability on almost every fibre suffices.

For example, if $k=5,\ H_i\ge19/5,\ r=1/1000$ the sum in the
exponent is at most $5(10/19+6/1000)<8/3$. For
$\beta/\log n\to11/(3\pi^2)$ the inverse comparison constant is
$o(n)$ there. This arithmetic is checked by `five` and `budget`.
[Row 1298, (8)–(10)](../../library/gap-solve34-astra62.md#L109-L142)
already yields the five-link conclusion about low energies using
one neighbour. Its bad-exterior argument applies verbatim here.
A small H implies at least one incident spatial face has deficit
greater than $1/20$ for every completion. Repeated marks bound
its mass in unit vectors of bounded physical energy by a quantity
tending to zero. The additional content of (3) is a direct comparison
with the variance after **both** neighbours have been revealed.
The deterioration with k remains.

## Many missing links with one extra bit

[Row 1298 (20)–(28)](../../library/gap-solve34-astra62.md#L258-L351)
gives mean square recovery after random erasure for bounded tests.
Here is a variant for **all** unit vectors in a bounded energy band.
It keeps one bit computed on the original slice. The bit depends on
the vacuum law. The law of the observations includes the random mask.
The result is averaged over masks and uniform in the vector.

Let I now have m parallel links, no two in a plaquette. Draw a
uniform s-subset M of I independently of the path. Observe
$O=(M,X_{M^c})$. Complete the erased links independently from
one-link densities $\rho_i(\cdot\mid Z)$ using only $Z=X_{I^c}$.
Call the new slice $X'$. Write $q_i$ for the original conditional
densities given U,V,Z and $L_i=\rho_i/q_i$. After averaging the mask
the law of $U,X',V$ has density

$$ R(U,x,V)=\mathbb E_M\prod_{i\in M} L_i(x_i) $$

against the original triple. This is the average over **all** masks
of size s at the completed configuration. Fix a number $K>0$, put
$A=1_{\{R(U,X',V)\le K\}}$ and record this one bit

$$ G(X,M)=1_{\{\mathbb E[A\mid X,M]\ \ge\ 3/4\}}. $$

The conditional expectation integrates both adjacent slices and
the completion. G is a deterministic function of the original X
and the mask. It uses no value of f. It need not be local, and it
need not be recoverable from O.

For a physical real test with $\|f\|_2=1$, assume

$$ K\,\mathbb E[(1-A) f(U)f(V)]\le B. \tag{4} $$

Below are two bounds B independent of f. With
$J=2\mathcal D(f)$ we obtain

$$
 \mathbb E[1_G\operatorname{Var}(f(X)\mid O,G)]
 +\mathbb E[1_{G=0} f(X)^2]\le (16+8K)J+8B/K. \tag{5}
$$

In particular, use the conditional mean when the bit is one and
zero otherwise. The right hand side bounds the full squared error.
For a nonunit test multiply the last term by its squared norm when
(4) is uniform. The same holds for complex tests by splitting the
quadratic form.

### Proof of (5)

On an observation fibre let ρ be the completion law. Given the
original X on that fibre, the accepted completions have subdensity
$w_X(x')=\Pr(A=1\mid X,M,X'=x')$ against ρ. Indeed $X'$ is
conditionally independent of the missing values and both neighbours
given O. For two passing slices these subdensities lie in $[0,1]$
and have integral at least $3/4$ each. The smaller one has integral
at least $1/2$. Use the two-point argument of (3) with these weights
and with $f(X)$ in place of a posterior mean. For independent X and
Y on the passing fibre,

$$
 \tfrac12(f(X)-f(Y))^2\le
 2\int \big(w_X(x')(f(X)-f(x'))^2+
            w_Y(x')(f(Y)-f(x'))^2\big)d\rho(x').
$$

Averaging and multiplying by the probability of passing bounds
the first term in (5) by $4\mathbb E[A(f(X)-f(X'))^2]$. For the
latter expectation, split through f(U) and use the density R.
It is at most $2J+2KJ$, since $R1_{\{R\le K\}}\le K$ after
averaging out M. See [Flag](Flag.lean).

On a failure the conditional probability of rejection exceeds 1/4.
Hence the second term in (5) is at most $4\mathbb E[(1-A)f(X)^2]$.
Use the pointwise inequality

$$
 (1-A)F^2\le(F-u)^2+(F-v)^2+2(1-A)uv
$$

with $F=f(X),u=f(U),v=f(V)$. The slack is
$(1-A)(F-u-v)^2+A((F-u)^2+(F-v)^2)$. By (4) this part costs
at most $8J+8B/K$. Adding gives (5).
[Coupling](Coupling.lean) checks the joint estimate from integrable
readings with the two increment bounds, change-of-law estimate,
(4), and the two conditional error comparisons. The identification
of the readings and conditional laws is by the argument above.
At any fixed finite lattice all the likelihood ratios used below
are bounded, with bounds allowed to depend on the grid. One can
first take bounded tests, then pass to square-integrable tests by
truncation in the fixed experiment.

### Bounding the rejected two-step term

Write $K_i=\mathbb E[(L_i-1)^2\mid U,V,Z]$ under the original law.
Conditional product structure gives

$$
 \mathbb E[R^2\mid U,V,Z]=
 \sum_{S\subset I} \Pr(S\subset M)^2\prod_{i\in S}K_i. \tag{6}
$$

Expand in products of $L_i-1$. The cross terms integrate to zero
because a coordinate in the symmetric difference has mean zero.
The coefficients before squaring are at most $(s/m)^{|S|}$ by
sampling without replacement, with $m>0$. The rejection probability
given U,V,Z in the refilled experiment is
$\mathbb E[R1_{\{R>K\}}\mid U,V,Z]$ in the original one. It is
bounded by (6) divided by K.

**Elementary version.** Choose $\rho_i$ proportional to
$\exp(\beta h_i\cdot x_i)$. Since $|w_i|\le2$, both the change of
the numerator and the reverse change of the normalizer cost at most
$e^{2\beta}$. Thus $L_i\le e^{4\beta}$ and $K_i\le e^{4\beta}$.
The product expansion in (6) gives (4) with

$$ B=\exp(e^{4\beta}s^2/m), $$

using $\mathbb E|f(U)f(V)|\le1$. [Mask](Mask.lean) verifies
the individual ratios, second moment inequality and subset sum
estimate. The last step is $\prod_i(1+\theta^2 C)\le e^{m\theta^2 C}$
with $\theta=s/m$. For $m=n^3/2$ and $\beta/\log n\to b_*$,
$b_*=11/(3\pi^2)$, one can take
$s=\lfloor\sqrt{\eta m e^{-4\beta}\log n}\rfloor$
for any $0<\eta<1$. This already tends to infinity as a positive
power of n and needs no change of couplings in a trace.

**Larger masks using the marked-plaquette estimates.** Here take
as inputs the pointwise estimates and the positive coupling
comparison of [row 1298 (21)–(26)](../../library/gap-solve34-astra62.md#L270-L338).
For $H_i\le9/4$ use the elementary proposal above. Otherwise take
$\rho_i$ proportional to $\exp(60\beta h_i\cdot x_i/H_i)$.
For $\beta\ge1$ the inputs bound $K_i$ by

* $C(1+\beta)^{-3}\exp(\beta D_i^{\rm sp})$ on the low branch,
  where $D_i^{\rm sp}$ is the sum of the four spatial deficits at i,
* $C\exp((160/171)\beta D_i^{\rm all})$ on the high branch,
  where $D_i^{\rm all}$ also includes both temporal deficits.

They hold at any original middle configuration. In using these
bounds in a product, drop the branch indicators and sum over
branches. The usual vacuum expectation of (6) alone would not
justify (4) for unbounded tests. Here is the extra operator argument.

Insert the nonnegative function (6) on a two-step transfer with
endpoints U,V. It is symmetric in the endpoints, invariant under
the common spatial gauge group and bounded at fixed grid. Denote
the resulting operator on the physical space by T. For an upper
bound on the absolute value of the left side of (4), use
$\langle |f|,T|f|\rangle$. For each fixed spatial grid T is
self-adjoint and Hilbert-Schmidt, by bounded domination of its
kernel by a constant times that of $P^2$. In the even power trace
$\operatorname{Tr} T^{2l}$, the middle slices carrying the factors
(6) are two steps apart. They use distinct spatial plaquettes
and distinct temporal plaquettes, including across the periodic seam.
Within each middle slice distinct links of I share no face. All
the faces used contain the common direction of I. The trace is the
periodic Wilson integral with these insertions, divided by the
normalization of $4l$ vacuum steps. To see this, undo the ground-state
transform, telescope the endpoint factors and implement the gauge
projection at the seam by the final temporal gauge transformation.
Each $K_i$ depends on the transported neighbours in the middle
frame. Its scalar products are unchanged by a common change of
frame. The bounds above therefore apply on the closed path.

For each term of the expansion, use the common direction as
transfer direction. A weakened face costs a fixed normalizer ratio,
and a deleted one costs at most $C(1+\beta)^{3/2}$. This is the
operator order and trace Hölder input in row 1298, including
deletion at coupling zero. Four deletions times the low-branch
prefactor cost at most $C'(1+\beta)^3$ per selected link. Summing
over the two branches, then over S **at every insertion**, gives

$$
 \operatorname{Tr} T^{2l}
 \le \exp\big(2l C_2(1+\beta)^3 s^2/m\big)\operatorname{Tr}P^{4l}.
$$

Take $2l$-th roots and send l to infinity at fixed grid. The normalized
physical transfer has top eigenvalue one and square-summable spectrum.
This proves (4) with $B=\exp(C_2(1+\beta)^3s^2/m)$. The signed
two-step estimate needs no separate bound on $f^4$.

On even cubes of side n choose the direction-one links with
$x_2+x_3$ even. Then $m=n^3/2$. For $\beta\asymp\log n$, fixed
physical side length and any fixed physical energy cutoff,
$J=O(1/n)$ uniformly for unit vectors in that band, by
$1-e^{-aE}\le aE$. Choose

$$ s=\left\lfloor\sqrt{\frac{\eta m\log n}{C_2(1+\beta)^3}}\right\rfloor,
 \qquad K=n^{(1+\eta)/2},\qquad 0<\eta<1. $$

Then $B\le n^\eta$, so (5) is $O(n^{-(1-\eta)/2})$. This gives
$s\asymp n^{3/2}/\log n$ with one additional bit, without the
amplitude hypothesis of the ordinary erasure bound.

## What happens to the spectrum

There is a linear version of the estimate that maps into functions
of O alone. It changes the weights. Write $p(O)=\Pr(G=1\mid O)$,
and set

$$
 Lf(O)=\sqrt{p(O)}\,\mathbb E[f(X)\mid O,G=1],
$$

with zero value for $p=0$. Conditional Jensen makes L a contraction.
The left side of (5) equals $\|f\|^2-\|Lf\|^2$. This gives a
uniform estimate after positive time, even without restricting
to an energy band. For a positive integer l use
$2l(1-x)x^{2l}\le1-x^{2l}\le1$ on the spectrum of P in $[0,1]$.
Apply (5) to $P^l f$ by homogeneity. As quadratic forms,

$$
 0\le P^{2l}-P^l L^* L P^l
 \le \left((16+8K)/l+8B/K\right)I.
$$

Consequently the ordered eigenvalues of $L P^{2l} L^*$ on the
retained space, padded with zeros, differ from those of $P^{2l}$
by at most the displayed bound. Use the common nonzero eigenvalues
of $S^*S$ and $SS^*$ for the compact map $S=LP^l$, then min–max.
At fixed positive physical time l grows proportionally to n.
The bound goes to zero for the choices above. It gives no bound
on the second eigenvalue of the reduced operator itself.

The weighting matters. In a two-stage example one observation
has probability p, and only a fraction p of this observation passes.
Let the test be $1/p$ on that passing part and zero elsewhere.
All other observations pass. Its squared norm is one. Failure has
probability at most p and has zero test mass. Prediction with the
bit is exact. The ordinary conditional mean without the bit loses
$1-p$ of squared norm. See [Compression](Compression.lean) for
this arithmetic and the scalar power bound. The example concerns
the inference from the two error terms alone. It is not a Wilson
counterexample.

There is a second limitation. Consider the form
$\mathbb E\operatorname{Var}(f(X)\mid O,G)$, allowing the predictor
on failures as well. Pick a centered normalized trace of a spatial
plaquette meeting I at one link. Such a face exists for the colour
above and has nonzero variance by full support. Off the event that
M hits this link the value is observed exactly. On that event
predict zero. Independence of M and X gives a Rayleigh quotient
at most $s/m$, which is $O(n^{-3/2}/\log n)$ in the large-mask
example. Thus the upper estimate (5), of order $n^{-(1-\eta)/2}$
on the physical band, is too large to obtain a contradiction
just by comparing it with a lower bound for that form on **all**
centered tests. Transfer of the information in the retained links
is still open.

### Direct energy comparison

[Propagation](Propagation.lean) gives another derivation for real
inner-product spaces. Put $d(x)=\|x\|^2-\langle x,Px\rangle$.
The input on P is symmetry, contraction and
$\|Px\|^2\le\langle x,Px\rangle$. The latter follows for a positive
self-adjoint contraction by $x^2\le x$ on its spectrum. Then

$$
 d(x)-d(Px)=\|x-Px\|^2+\langle x-Px,P(x-Px)\rangle\ge0.
$$

The one-step squared norm drop lies between $d(x)$ and $2d(x)$.
Telescoping gives $l\,d(P^l x)\le\|x\|^2$ and
$\|x\|^2-\|P^l x\|^2\le2l\,d(x)$. Use the homogeneous loss bound
$\|x\|^2-\|Lx\|^2\le a_0d(x)+b_0\|x\|^2$, with
$a_0=32+16K,\ b_0=8B/K$ from (5). For any x satisfying
$\|LP^l x\|^2\le q\|x\|^2$ this proves

$$ (1-q-a_0/l-b_0)\|x\|^2 \le 2l\,d(x). \tag{7} $$

A fixed q below one on all centered tests at a physical time
would give a positive physical rate once the two errors vanish
uniformly. No such q has been shown. At fixed physical size even a
positive rate would still have to survive the infinite-volume limit.

**Independent check of the pass estimate.** Take a median of the
real test under the proposal given O. On a passing slice the
accepted completions on the opposite side of the median from the
true value, including equality, have mass at least $1/2-1/4=1/4$.
The accepted squared error therefore bounds one quarter of the
squared error of this median predictor. The conditional mean on
passing slices is at least as accurate. This gives the factor four
in (5) by a different argument without pairs of original slices.

For a fixed colour the all-test comparison has an even simpler
obstruction. A face in the transverse plane never loses a link,
so its conditional variance vanishes. Randomizing over the six
direction and parity choices prevents this particular argument.
The local test still has quotient at most $4s/m$ by a union bound
on its four edges, retaining the mismatch of powers.
