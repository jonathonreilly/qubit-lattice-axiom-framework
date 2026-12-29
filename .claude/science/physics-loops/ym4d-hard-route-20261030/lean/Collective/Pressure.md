# A two-sided short-period comparison

This extends the signed estimate of [Cubic.md](Cubic.md)
to the geometry of [row 1153](../../library/gap-solve6-astra62.md#L43-L110),
(3)–(6). Use the ordinary Wilson law on $n^3\times s$ with
the cost $\beta(1-w_p)$, $N=n^3$, $V=Ns$. Choose
$b=\lfloor\beta^{1/3}\rfloor$, $n\ge2(b+1)^2$,
$3\le s\le b$ integral, and put $\delta=\beta^{-1/3}\log\beta$.
Tile space by boxes B with side counts b or $b+1$ by distributing
the remainder on each circle. Work at sufficiently large $\beta$.
The proposed bound, uniform in these parameters, is

$$
 \left|\log Z_s-\sum_B\log G_{B,s}(1)\right|\le C V\delta.       \tag{T1}
$$

Here $G_{B,s}(1)$ is row 1153's periodic Gaussian integral,
using $h_0\,d^3z$ per free link with $h_0=1/(2\pi^2)$,
spatial trees and all temporal roots zero. The power in row 1153
was $1/4$ with a factor $(\log(2+\beta))^{3/2}$. The proof of
(T1) is by hand with the same Lean sublemmas as (C8).

## 1. The Wilson coordinates keep the holonomy

Use a spatial corner tree in each box on each slice with order
1,2,3. Also include the root temporal links up to but excluding
the last step. This is a forest, so fixing it to one preserves
product Haar on the other links including joining links.
In each box write h for the remaining root temporal link.
On the last step write every other internal temporal link as
$k_x h$. The reference measures for h and the $k_x$ are again
independent Haar. On the last step the temporal plaquette,
based on the final slice, is an ordered product with the
spatial link at time zero conjugated by h and all temporal
entries now $k_x$ or their inverses. For instance with the
time edge first it is
$k_x(h U_{0,e} h^{-1}) k_{x+e}^{-1} U_{s-1,e}^{-1}$.

Let $D_h$ be the linear curl after this convention, with the
same adjoint rotation on every spatial entry crossing the wrap.
Define $G_{B,s}(h)$ as above with cost
$\beta\|D_h z\|^2/2$ on the internal principal-log variables
extended to the full linear space. It is finite uniformly in h
at each fixed grid. Indeed a spatial log is a circulation from
the corner tree. A temporal log is the sum along the tree path
from the root of the corresponding temporal-face circulations,
up to orientation, since the spatial tree entries on both
slices vanish even after rotation. These are paths of at most
$C b$ distinct faces. Thus $\|z_e\|^2\le C b\|D_h z\|^2$
individually, and summing by slice and time step gives
$c b^{-4} I\le D_h^*D_h\le24 I$ by bounded incidence and at
most $C b^3$ links per slice or step.

## 2. The upper bound

Use the reference with all box h independent Haar and,
conditional on these h, the **normalized** box Gaussians of
the preceding section. Keep joining links Haar. We need

$$
 G_{B,s}(h)\le G_{B,s}(1).                                    \tag{T2}
$$

To see this, integrate the rooted temporal variables on every
step by completing the square. For a spatial increment this
projects orthogonally off the vertex gradients, with the same
determinant on every step. Identifying a tree-fixed spatial
field with its projection onto the orthogonal complement of
gradients is bijective. The inverse subtracts the unique
rooted gradient killing the tree entries. This change and the
projection commute with global color rotation. The remaining
spatial quadratic form has strictly positive eigenvalues on
transverse fields by the same spatial paths as above. On a
mode of eigenvalue $\lambda$ there are three color components.
For a complex eigenvalue $e^{i\phi}$ of the orthogonal wrap the
temporal factor in the determinant is

$$
 \prod_{j=0}^{s-1}
 (\lambda+2-2\cos((2\pi j+\phi)/s))
   = e^{s\omega}|1-e^{-s\omega+i\phi}|^2,\qquad
 2\cosh\omega=2+\lambda .
$$

Factor each term as $e^\omega |1-e^{-\omega+i(2\pi j+\phi)/s}|^2$
and use the roots of unity. The minimum is at $\phi=0$.
Complexification preserves the real determinant. Jacobians of
the spatial projection and temporal integration are h-independent,
proving (T2).

For the relative entropy H of the true law in these coordinates
against this reference, the log-normalizer contribution is
$\mathbb E_{\rm true}\sum_B\log G_{B,s}(h_B)-\log Z_s$. Use (T2)
to bound it above by $a=\sum_B\log G_{B,s}(1)-\log Z_s$.
All crossing actions are nonnegative and log Jacobians after
the constant $h_0$ are nonpositive. The first inequality of
[Cubic.md §4](Cubic.md#4-absorbing-the-transport-cost) follows
with this a.

The other inputs to (C8) hold as follows.

* For a free spatial link (C2) follows within its slice.
  A temporal $k_x$ compares to one by the loop from the root
  along the tree to x, across the time edge, back on the
  adjacent tree, then across the inverse root edge. The
  tree path has at most three straight segments. Split the
  loop at these ends, cancelling the intermediate time edges.
  This bounds its chord by the sum of at most three width-one
  strip chords, also at the wrap. Two temporal $k_x$ separated
  along axis three differ by a single such strip since both
  rails are tree links and the common h cancels. Conjugation
  of the time-zero links by h preserves their norms and
  differences. Thus (C2)–(C4) hold under the **unconditional**
  true law by (S1).
* Conditional on h, whiten each Gaussian using $D_h^*D_h$.
  Relative entropy disintegration and the transport inequality
  give (C6) averaged over the true distribution of h, the
  marginal entropy of h being nonnegative. Conditional Gaussian
  curl covariance is a projection on the space of all faces and
  colors together. It bounds the mean squared norm of a sum of
  curls on an interval by three times its length, also after
  averaging h. We need no strip estimate conditional on h.
* Apply the dyadic pairing along axis three as before, padding
  to the next power of two with zero G and copies of the last
  Q. Each line has comparable length to b.

Consequently (C8) gives $0\le H\le2a+CV\delta$, which proves
the upper side of (T1).

## 3. The lower bound

For this trial keep the original last-step temporal links when
varying the last root link, before the change to $k_x h$.
Use h equal to one as the center of the cap. This variation
then changes only the bounded number of faces incident to that
root link. Set all free boundary tangents including temporal
boundary links and all spatial joining links to identity,
later allowing them in caps of radius $\beta^{-1}$.
Every crossing face is flat at the center, as in row 1153.
There are $O(V/b)$ cap restrictions. Each costs $O(\log\beta)$
in log measure and $O(1)$ change in action per incident face.
The same count bounds the removed Gaussian coordinates.
Their Schur complement has eigenvalues between $c b^{-4}$ and
24 before scaling, by §1 and minimization. This costs
$O((V/b)\log\beta)$ in the Gaussian log normalizer.

The remaining Gaussian has component variances at most
$C b/\beta$ by the paths of §1, and the scaled curl has
covariance a projection. Per box there are at most $C b^4$
links so the symmetric chart $|z_e|\le1$ throughout has mass
at least half for large $\beta$. As in (C5) the signed mean
cubic vanishes on this event. The mean action difference is
$O(b^2/\beta)$ per face and the mean log Jacobian loss
$O(b/\beta)$ per free link. Apply Jensen under this product
of restricted trials with the cap variations. This proves
$a\le C V\delta$ and hence (T1).

## 4. Consequence and scale of the residual

For the gauge-invariant homogeneous transfer F put
$g_t=\log\mathrm{Tr}((F/\|F\|)^t)$ and $J_t=2g_t-g_{2t}$.
All normalizations exponential in t cancel in J. On the
physical schedule of row 1153 with $T=n/2$ this gives

$$
 0\le J_T\le C N \beta^{-1/4}(\log\beta)^{3/4}.               \tag{T3}
$$

Also, if $m\to\infty$ and $m^4\delta\to0$ under the size
hypothesis of (T1),

$$
 \frac{m^3 J_m}{N}\to\frac{\pi^2}{8},\qquad
 \frac{m^3 g_m}{N}\to\frac{\pi^2}{15}.                       \tag{T4}
$$

Here is the substitution into [row 1153's thermal sum](../../library/gap-solve6-astra62.md#L82-L105).
At $3\le m\le b/2$ integral, subtract (T1) at m and $2m$.
In the determinant of §2 the exponential factors cancel.
With $f(x)=\log((1+e^{-x})/(1-e^{-x}))$ this gives

$$
 J_m=3\sum_B\sum_{q\ne0}(r(q)-1) f(m\omega_q)+O(Nm\delta).
$$

For box side counts $b_i$ take $0\le q_i<b_i$ and $r(q)$
the number of nonzero components. The spatial free cosine
basis and its normalized edge differences give eigenvalues
$\lambda_q=4\sum_i\sin^2(\pi q_i/(2b_i))$ of curl-square
on the $r(q)-1$ transverse components, as in that row.
In detail, the one-dimensional normalized vertex cosine at
frequency q has discrete difference proportional to the edge
sine at the same frequency with multiplier
$-2\sin(\pi q/(2b_i))$. Tensor the bases with sines on the
directions of a cochain and cosines elsewhere. Then gradient
is the multiplier vector and curl exterior multiplication by
it. Restricting to the orthogonal complement gives the claim.
The three colors give the factor three.

Since $\omega_q\ge c |q|_\infty/b$, grouping in shells with
at most $C j^2$ points and expanding
$f(x)=2\sum_{h\ {\rm odd}}e^{-hx}/h$ bounds each box sum by
$C(b/m)^3$. This uses $\sum_{j\ge1}j^2 e^{-yj}\le C y^{-3}$
from the differentiated geometric series. Take m nearest
$\delta^{-1/4}$. The two costs per spatial site are
$O(m^{-3}+m\delta)=O(\delta^{3/4})$. By log convexity of the
spectral sum $J_t$ decreases for $t>1$ as
$J'_t=2(g'_t-g'_{2t})\le0$. Also $0\le g_t\le J_t$ since
the normalized eigenvalues are in $[0,1]$. This gives (T3).

For (T4) one has $m/b\to0$. In the sum use $u_i=\pi m q_i/b_i$.
The Riemann sum on compact annuli tends to the corresponding
integral by $m\omega_q\to|u|$ there, with lower-dimensional
coordinate planes of vanishing weight. The same shells and
$f(x)=O(1+|\log x|)$ near zero bound the normalized inner
part below radius d by $O(d^3(1+|\log d|))+o(1)$.
The outer tail decays exponentially. Thus the normalized sum
tends to $6(2\pi)^{-3}\int_{\mathbb R^3} f(|u|)\,du=\pi^2/8$,
using the odd series and $\sum_{h\ge1}h^{-4}=\pi^4/90$.
The normalized comparison error is $O(m^4\delta)=o(1)$.
Squeeze between adjacent integers for real m. Iterating
$g_m=J_m/2+g_{2m}/2$ for a fixed number l of steps leaves
a remainder bounded by $2^{-l}J_m$. At every fixed dilation
the limit for J applies. The limiting factor for g is
$\sum_{i\ge0}2^{-1-4i}=8/15$, as required.

The upper bound (T3) still grows with spatial volume. It does
not establish $\limsup J_T<\log(1651/1650)$ at any physical
side. The window in (T4) has vanishing physical length when
$\beta=O(\log n)$. In particular these ultraviolet estimates
cannot be extrapolated to a physical gap. Row 1153's (7)
also exhibits an actual interface cost when the boxes are
separated. Controlling the cancellation at two periods remains
necessary for this approach.
