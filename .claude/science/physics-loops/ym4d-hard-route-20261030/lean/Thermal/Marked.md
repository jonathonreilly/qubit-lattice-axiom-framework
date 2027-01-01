# A Wilson plaquette moment uniform in coupling and volume

For the periodic SU(2) Wilson law let $U_p$ be the ordered product
around a unit plaquette $p$. Put

$$
  P_p = 1-\tfrac12\operatorname{Re}\operatorname{Tr}(U_p).
$$

[wilson_face_second](MarkedSpace.lean) proves for every rectangular
four-torus with all sides at least two, every plaquette and
every $\beta\ge0$,

$$
   \mathbb E_\beta [(\beta P_p)^2]\le 32\exp(2).
$$

The proof multiplies by the strictly positive partition function.
There is no large-volume or fixed-coupling limit in this estimate.
It controls one local observable. It gives no decay rate for
dependence between opposite ends of a long cylinder.

## Insert one observable in the cycle

Take one of the plaquette directions as time. Write $n+2$ for
its length and $T$ for the actual gauge-averaged transfer
operator. The other three lengths form the spatial box $B$.
Use a linear functional $M$ on continuous real kernels of two
spatial configurations. For a kernel $q$, perform the independent
gauge averages at its two ends and multiply by the two spatial
half weights. Call this kernel $A(q)$. Use $A(q)$ at the closing
step of the periodic cycle, with $n+1$ ordinary steps.

* [MarkedCycle](MarkedCycle.lean) and [MarkedGauge](MarkedGauge.lean)
  give pointwise monotonicity of $M$ and $M(K)=Z$ for the
  **ungauged** temporal kernel $K$.
* [MarkedTrace](MarkedTrace.lean) evaluates the cycle as the trace
  of $A(q)T^{n+1}$. In the eigenbasis of the positive compact
  operator $T$, each diagonal contribution has nonnegative real
  part if $A(q)$ is positive. The null space contributes zero.
  Thus $M(q)\ge0$ on the uniform closure of finite sums of real
  Gram kernels, by positivity of the gauge average with the
  spatial weights. This property is used on a kernel that can
  change sign.
* [MarkedLayer](MarkedLayer.lean) inserts the observable in the
  original four-dimensional Haar integral. [MarkedTime](MarkedTime.lean)
  identifies the face crossing the closing step. The two gauge
  averages reduce to integration over the actual temporal bonds
  by simultaneous gauge invariance. [MarkedMove](MarkedMove.lean)
  translates the anchor and [MarkedSpace](MarkedSpace.lean)
  permutes the axes, transporting both the measure and the marked
  plaquette.

## Fourth moments in entry coordinates

Use the [entry coordinates](LinkCoordinates.lean) of the temporal
kernel. They are the real and imaginary parts of each matrix
entry multiplied by $\sqrt{\beta/2}$. With $d_i=t_i(x)-t_i(y)$,

$$
 K(x,y) = \exp\big(-\tfrac12\sum_i d_i^2\big).
$$

For each coordinate and each real $h$ the kernel

$$
 K(x,y)\big[2-\exp(hd_i-h^2/2)-\exp(-hd_i-h^2/2)\big]
$$

is in the closure of Gram sums by [GaussianShift](GaussianShift.lean)
and [GaussianBound](GaussianBound.lean), including the positive
constant factor from the norms. Use $h=2$. The pointwise bound

$$
 d^4\le \exp(2d)+\exp(-2d)
$$

comes from squaring $2+d^2\le \exp(d)+\exp(-d)$.
[FourthShift](FourthShift.lean) concludes

$$
 M(K d_i^4)\le 2\exp(2)Z.
$$

[MarkedLink](MarkedLink.lean) uses just the eight coordinates of
the marked link. If its two matrices are $U,V$, then

$$
  \sum_{i=1}^8 d_i^2 = 2\beta L(U,V),\qquad
  (\beta L(U,V))^2\le 2\sum_{i=1}^8 d_i^4,
  \qquad L(U,V)=1-\tfrac12\operatorname{Re}\operatorname{Tr}(UV^{-1}).
$$

The factor of two in the inequality is $8/4$ by Cauchy.
[MarkedLoss](MarkedLoss.lean) performs the sum. The insertion
and changes of variables above give the claimed bound.

### Separate check of the shift estimate

Here is a second derivation of the kernel inequality, outside
the Lean proof. For one real coordinate let $G(s)=\exp(-s^2/2)$.
For a standard normal $t$, $\mathbb E\cos(ts)=G(s)$, as follows
by differentiating in $s$ and integrating by parts to obtain
$G'=-sG$ with initial value one. Differentiation is dominated
by $|t|$. Hence

$$
 2G(s)-G(s+h)-G(s-h)
   = 2\mathbb E[(1-\cos(th))\cos(ts)].
$$

At $s=u-v$, the cosine on the right is the sum of the two Gram
kernels from $\cos(tu)$ and $\sin(tu)$. The coefficient is
nonnegative. Truncating the normal integral and approximating on
a compact interval by positive quadrature gives uniform
approximation on the bounded coordinate range. For the remaining
coordinates use the same cosine representation of $G$ and
multiply. This gives the sign for the shift by an independent
calculation. For the scalar inequality one may maximize
$r^4\exp(-2r)$ at $r=2$ on $r\ge0$ to get an upper bound of one.

## Return to two spatial boundaries

For an even period $2(t+1)$ write $C$ for the cylinder kernel of
$t+1$ steps. The boundary probability law is $C(x,y)^2/Z$ against
two independent spatial Haar measures. [MarkedPair](MarkedPair.lean)
identifies the marked trace with an integral of two kernels.
[MarkedSlice](MarkedSlice.lean) splits the diagonal of the full
power into two copies of $C$ using symmetry.
[SpatialSecond](SpatialSecond.lean) transfers the bound to a
specified spatial plaquette on either boundary.

Use the [order with visible detours](Elimination.md#one-copy-estimates).
For each marked position $f$ let $p_f$ be the plaquette loss there
and set $\sigma_f=\beta$. At the final three positions on each end
put $p_f=\sigma_f=1$. [LocalScale](LocalScale.lean) proves
$\mathbb E[(\sigma_f p_f)^2+(\sigma_e p_e)^2]\le64\exp(2)$ for
every marked pair. The law in this expectation is the original
two-boundary law.

Choose the scales $\alpha=\sigma_f$ and $\gamma=\sigma_e$ in the
[swap reading inequality](FaceCharge.lean). Write $c_{fe}\ge0$ and
$w_{fe}\ge0$ for its coefficient and exceptional cost. One
sufficient remaining estimate from [ResponseBound](ResponseBound.lean)
is

$$
  \sum_{f,e}\left(\mathbb E[w_{fe}]+256\exp(2)c_{fe}\right)
       \le \frac{1}{5600}.
$$

This requires valid bounds for the swap readings after the
corresponding prefixes have been integrated. Each $w_{fe}$ must
be continuous and insensitive to those prefixes. The number
$256$ comes from $4$ times the two-link moment bound of $64$.
The factor of two from charging both samples changes $1/5600$
to the swap threshold $1/2800$.

[ResponseGap](ResponseGap.lean) uses this at one even period
$n=2(t+1)\ge800$ on the spatial cube of side $2n$ for infinitely
many calibrated cutoffs with $a_j(n+4)\le T$ for a single finite
$T>0$. The implication to the fixed-observable scalar gap
$\log(2)/T$ and unique vacuum uses the existing construction
inputs. **The bound on the sum is open.** The single-plaquette
moment is uniform even as $\beta\to\infty$, but it supplies
neither $c_{fe}$ nor $w_{fe}$.

The [winding estimate](Turns.md) gives a second version of this
test with the budget $1/11200$ applied only to pairs of links
with visible plaquette detours. It controls all the omitted
terms in the squared amplitude test together.
