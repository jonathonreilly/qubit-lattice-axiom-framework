# A positive integral on the walls for the two periods

Use the SU(2) Wilson measure and [boxes](Boxes.md) above, now with
periodic time. The objective here is absolute accuracy on a difference
of extensive log partition functions. All the interior spatial and
temporal links are summed out. The resulting integral uses the same
local functions at both periods. This extends the single-column
calculation of [row 1155, (3)–(5)](../../library/gap-solve7-astra62.md#L47-L75)
to whole boxes with exceptional wall data. The estimates apply to
the ordinary trace and to the trace on the neutral subspace.

Take a memory length h and periods p and $2p$ with $2h\le p$ and
p even. Use $k=\lfloor h/(2(\ell+1))\rfloor\ge1$ and
$\epsilon=r^k$ with the box parameters. At each period
$s\in\{p,2p\}$ take $Z_s$ in Haar normalization, using
$e^{-\beta(1-w)}$ per face. Let $Z_s^+$ denote the average over
the eight spatial center twists, with the same normalization.
Equivalently $Z_s^+=\operatorname{Tr}(\Pi F_{\rm W}^s)$ where
$F_{\rm W}$ is the unnormalized physical transfer and $\Pi$ averages
the center actions. This projection includes the positive vacuum.

There are strictly positive integrals $\widetilde Z_s$ and
$\widetilde Z_s^+$ over **only the wall links**, using interactions
supported on one spatial box boundary and at most $h+1$ successive
steps, in addition to the ordinary wall plaquette factors. Put

$$
 U_s=M(s+1)\epsilon,\qquad
 \delta_s=8 M s\sqrt{\epsilon},\qquad e_s=U_s+2\delta_s.
$$

If $\delta_s\le1/2$ then for either choice of trace,

$$
 |\log Z_s-\log\widetilde Z_s|\le e_s .                       \tag{P1}
$$

Consequently for $p\asymp n$, $\beta\asymp\log n$ and
$h=\lceil C b^2\log n\rceil$, both errors are $O(n^{-A})$ for
any fixed A by taking C sufficiently large. In particular, one
may use $M\le n^3$ and $\epsilon\le e^{-h/(800b^2)}$.
This is a temporal range of $O((\log n)^{41/40})$ on a fraction
$O((\log n)^{-1/80})$ of the original links. Evaluating a local
interaction can still require a high-dimensional integral.

## Local function of the wall history

At a fixed exterior put every wall-only plaquette in the exterior
weight once. For each box write its one-step kernel $K_i(x,y)$
between the two hidden spatial configurations. Use all its remaining
temporal plaquettes on step i and the remaining spatial plaquettes
at the arrival time. Integrate the hidden temporal links with
probability Haar. The resulting kernels are strictly positive and
continuous. Assigning the spatial weight this way changes only
one-sided factors in the four-point tests. For some deterministic
face count $N_B=O(b^3)$ in that step,

$$
 e^{-2\beta N_B}\le K_i(x,y)\le1.
$$

Let $A_i=K_{i-h}\cdots K_{i-1}$ with Haar integrations between
successive factors. A history passes at i if this box passes the
window count of [§5](Boxes.md#5-returning-to-the-full-transfer)
over those h steps. On a pass, all four-point ratios of $A_i$
are at most $1+\epsilon$ by the single-box calculation. Define
$O(A)=\int A(x,y)\,dx\,dy$ with probability Haar at both ends.
Use the local factor

$$
 z_i=
 \begin{cases}
 O(A_i K_i)/O(A_i),&\text{on a pass},\\
 e^{-2\beta N_B},&\text{otherwise}.
 \end{cases}                                                  \tag{P2}
$$

Integrate the product of these factors over boxes and time, times
the exact wall-only weight, to define $\widetilde Z_s$. The event
in this definition can be tested on the wall variables alone. The
choice of gauge in the proof is absent from the factor. Gauge
changes translate Haar variables in the open mass.

A spatial center twist g flips direction-j spatial links crossing
a chosen periodic coordinate cut for each selected j. This is
multiplication by a flat central sign field. Implement a twist by
extending the exterior in time with $E_{i+s}=g E_i$, leaving
temporal links periodically extended. Use that extension in all
local functions including the exact wall terms. On any one box the
flat signs are a vertex gauge, since coordinate cuts can be lifted
to its interval coordinates. Thus the passing event is invariant
under a simultaneous flip of the whole segment. Simultaneous
transformation of the two hidden ends and the exterior preserves
the kernel and Haar. The local factors therefore repeat with
period s. Averaging the resulting eight integrals with weight
$1/8$ defines $\widetilde Z_s^+$.

## Two exchanges

Work first with one box and any fixed exterior, including a
possible twist. Write C for its exact cyclic integral with seam g
(the identity for ordinary time). If there is any passing index,
choose it as time zero and prepend its h past kernels A. Let
$L_i$ be the log open mass from $-h$ through time i, so
$L_0=\log O(A)$.

* **Closure.** In the untwisted case the open mass at time s is
  the integral of $A(u,x)B(x,y)A(y,v)$, where B is the intervening
  $s-h$ steps. Exchange the two exits of A. The new integral
  of $A(u,v)B(x,y)A(y,x)$ is $O(A)C$. On a twisted circle the
  last factor before the exchange is $A(g^{-1}y,g^{-1}v)$.
  Change variables in v by Haar invariance. The same exchange
  gives the cyclic kernel $B(x,y)A(g^{-1}y,x)$ with exactly the
  prescribed closing sign. In either case
  $|L_s-L_0-\log C|\le\epsilon$.
* **One step.** At a passing i the open mass up to i starts with
  some earlier path feeding into $A_i$. Pair its extension by
  $K_i$ with the separate open mass of $A_i$. Exchange the exits
  of the two copies of $A_i$. The first path now ends at i and
  the separate open path acquires the step $K_i$. Thus
  $|L_{i+1}-L_i-\log z_i|\le\epsilon$. On a failure the uniform
  lower bound on $K_i$ gives $\log z_i\le L_{i+1}-L_i$.

Both exchanges use two orientations of the four-point inequality
integrated against the rest of the nonnegative path weights, and
$\log(1+\epsilon)\le\epsilon$. See [Memory.lean](Memory.lean).
Adding gives $\sum_i\log z_i\le\log C+(s+1)\epsilon$, with the
reverse inequality up to the same error if every index passes.
When every index fails, the product is at most C by the elementary
kernel lower bound. This proves the upper bound for every exterior.

## Integrating the errors

After multiplication over boxes the upper bound costs $e^{U_s}$
pointwise. The lower bound costs $e^{-U_s}$ on histories with no
failures. In the ordinary periodic law each specified box and
history fails with probability at most $\epsilon$. For the neutral
trace an absolute bound relative to the **ordinary** partition
function is enough. Insert one failure in a half-period A,
possible since $h\le s/2$. Move the seam outside that half by
changing integration variables. Its other half is $B=F_{\rm W}^{s/2}$.
Then $\|B\|_{\rm HS}^2=Z_s$, and $\|A\|_{\rm HS}^2\le\epsilon Z_s$
because its square glues two reflected paths with the event imposed
twice. Dropping the second indicator leaves the ordinary periodic
failure estimate. For the unitary flip $U_g$, Cauchy–Schwarz gives
$|\operatorname{Tr}(A B U_g)|\le\sqrt\epsilon Z_s$. This is
the seam argument of [row 1211, (18)](../../library/gap-solve22-astra62.md#L276-L302).
All twisted integrals are positive and $Z_s^+\ge Z_s/8$.
Summing over boxes and starts therefore costs at most $\delta_s$
as a fraction of either original partition function.

We have for either trace
$e^{-U_s}(1-\delta_s)Z_s\le\widetilde Z_s\le e^{U_s}Z_s$.
Taking logs gives (P1) via $-\log(1-x)\le2x$ on $[0,1/2]$.
The positive fallback in (P2) avoids any upper estimate on a
spurious large weight on the failed histories. There is no claim
that the resulting finite-range action inherits reflection positivity.

## What numerical inequality would suffice on one cube

Take the neutral choice and let $D=Z_p^+/\lambda_0^p$ and
$E=Z_{2p}^+/\lambda_0^{2p}$ in vacuum units. The eigenvalues
at p above the vacuum contribute a summable list $x_i\in[0,1]$
to D and $x_i^2$ to E. Thus $E\le D$ and $E\le 1+(D-1)^2$.
From (P1), a sufficient test for $D<3/2$ is

$$
 2\log\widetilde Z_p^+-\log\widetilde Z_{2p}^+
       +2e_p+e_{2p}<\log(9/5).                             \tag{P3}
$$

Indeed this gives $D^2/E<9/5$, hence $D<2$. On $[3/2,2]$ one has
$5D^2\ge 9(1+(D-1)^2)$. Equality at the lower endpoint is attained
by a single nonvacuum weight $1/2$ in this abstract two-moment
problem. [Neutral.lean](Neutral.lean) checks the two sums and the
criterion. There is no assertion that such a two-level example
is a Wilson spectrum.

For $p=2\lfloor n/1024\rfloor$ on the physical cubes in
[row 1161](../../library/gap-solve9-astra62.md#L213-L215),
this would provide the requested neutral trace bound. (P3) is
**open**. In particular, (P1) bounds the error in computing
the signed difference using short histories. It provides no
strict upper bound on the difference itself. Even if (P3) were
established, the [flux alternatives](../../library/gap-solve9-astra62.md#L417-L423)
and the continuum requirements would still have to be addressed.
