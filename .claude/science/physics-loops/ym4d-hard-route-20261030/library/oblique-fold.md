# Axis exchange and sparse tests on the Wilson torus

Research note for [the gap attempt](../parts/gap--fold.md).
The [target](cmtev-contract-r8.md#01-done-the-clay-contract) remains open.
All results below concern finite integrals or conditional implications.
In particular the estimates for the actual weak-coupling family,
its construction and the identifications with continuum data are gaps.

The displacement and mark come from [the earlier finite test](oblique-wilson.md).
The [two-offset score](oblique-sum.md) and the one-offset tests below
ask for different inequalities. No claim of equivalence between them.
All Lean file links are relative to this worktree.

## 1. Parity at arbitrary thickness

Use the straight periodic lattice, normalized product Haar measure
$dU$ and weight $w=\exp(-\beta S)$ of Formulation.WilsonDefinitions.
Write $E$ for its normalized weighted integral. There is no condition on
$\beta$. The trace is continuous and invariant under inversion. See
[WilsonMarks](../lean/oblique/WilsonMarks.lean) for the mark $M_x$,
the sum of the 02 and 03 corner-averaged energies less that of 12 and
13, and [WilsonFaces](../lean/oblique/WilsonFaces.lean) for inversion
in the special unitary models. The integration statements use second
countability of the group.

Let the mirror interchange axes 0 and 1. Give a site $x$ depth
$d(x)$, a nonnegative integer invariant under the mirror, with
$d(0)=0$. For a plaquette the depths of its three outgoing link
origins must have diameter at most one. Use either circle distance
of $x_0+x_1$ from zero, or the largest of the four coordinate
circle distances. Both include the return across the periodic seam.
An exchange $T_i$ acts on sites and directions of outgoing links
at depths $\le i$. The site map is an involution and the direction
map at each site is a permutation. Thus $T_i$ preserves $dU$.
The mark at zero changes sign for $i\ge2$ and a mark with
$d(x)>i+2$ is fixed. The two extra steps cover all corner shifts.
See [WilsonExchange](../lean/oblique/WilsonExchange.lean) and
[WilsonDepth](../lean/oblique/WilsonDepth.lean).

Group a face with its mirror, counting the action twice. A reversed
ordering of the reflected plane inverts the holonomy. The real trace
is unchanged. The block energy is therefore invariant unless the
three origins straddle the cut. At most one cut per block can do so.
In particular the mixed second difference of the action vanishes
for two distinct cuts.

Keep a set $K$ of depths. Put
$$
 m(U)=\int w(U_K V_{K^c})\,dV .
$$
For $i<j$ with $j\in K$,
$$
 m(T_i T_j U)m(U)=m(T_i U)m(T_j U).                 \tag{1}
$$
To see this, expand the two integrals on the left. In the two
auxiliary fields turn the interiors through $j$, and swap the
exteriors. Use these as the fields on the right. This preserves
product Haar measure. A block through at most $j$ has merely
turned in both copies. For a block at or beyond $j$ the copies
have exchanged, including their common prescribed boundary at
$j$. Every block is of one of these types. This proves (1)
after integrating. See [WilsonIntegrate](../lean/oblique/WilsonIntegrate.lean)
and [WilsonMarginal](../lean/oblique/WilsonMarginal.lean).

For $i\in K$ set $q_i=(m-m\circ T_i)/(m+m\circ T_i)$.
Then $|q_i|<1$. It changes sign under its own exchange and
is invariant under all other retained exchanges by (1). If $f$
is a continuous observable on $K$, odd for every cut in a finite
$I\subset K$, then
$$
 E f=E(f Q),\qquad Q=\prod_{i\in I}q_i .           \tag{2}
$$
For one cut the integrand $mf(1-q_i)$ is odd with respect to
the Haar-preserving map. Apply this in succession, each time
using invariance of the preceding factors. As a separate check,
if the four weights are $ac,ad,bc,bd$, the signed sum equals
the total times $(a-b)(c-d)/((a+b)(c+d))$.
See [WilsonParity](../lean/oblique/WilsonParity.lean) and
[WilsonFold](../lean/oblique/WilsonFold.lean).

With $K\subset L$ and $J\subset I$, let $Q'$ use $L,J$.
The support of $f$ must still be retained on $K$. Applying
(2) to $f^2 Q$ in each system gives
$E(f^2Q)=E(f^2Q^2)=E(f^2QQ')$. Consequently
$$
 E[(fQ')^2] = E[(fQ)^2] + E[(fQ'-fQ)^2] .
$$
For the diagonal depth both placements of the old signed score
have the same height, so one can keep the same cuts on their
difference. See [WilsonLoss](../lean/oblique/WilsonLoss.lean)
and [WilsonScore](../lean/oblique/WilsonScore.lean).

## 2. Bounding the actual pair

Put $X_r=E[M_0\mid d\ge r]$ using the explicit quotient of the
two interior Haar integrals, and $P(r)=E[X_r^2]$. For $r>2$,
$X_r$ is a continuous function of layer $r$ alone. Given two
exteriors equal there, their weights have a ratio independent of
the open interior. Indeed no plaquette sees both open sides.
The factor cancels, and the mark is interior. The test-function
identity for this quotient follows by exchanging the unretained
coordinates of two independent Haar fields.

For $2<r<s$ keep only $r,s$, and let $q$ be the response
at $r$. The product $X_r X_s$ is odd for $T_r$. Conditioning
and (2) give
$$
 P(s)=E[M_0 X_s]=E[X_r X_s]=E[(X_r q) X_s].
$$
Thus $P(s)\le C(r,s)=E[(X_r q)^2]\le P(r)$. For a sequence
of increasing radii $r_j>2$ it follows that
$$
 P(r_k)\le P(r_0)\prod_{j<k}\frac{C(r_j,r_{j+1})}{P(r_j)} .       \tag{3}
$$
A zero denominator gives zero, as all later powers then vanish.
See [WilsonPredict](../lean/oblique/WilsonPredict.lean),
[WilsonStep](../lean/oblique/WilsonStep.lean) and
[WilsonChain](../lean/oblique/WilsonChain.lean).

If $d(y)\ge r+2$ and $d(x-y)\ge r$ whenever $d(x)=r$,
first condition $M_0$ against $M_y$, then translate and
condition the latter against $X_r$. The result is
$$
 G(y)=E[M_0M_y]=E[X_r(U) X_r(U(y+\cdot))],\qquad |G(y)|\le P(r).
$$
Both factors have the same second moment by translation of the
Wilson law. For $n=2^{k+7}$ use $y=L^K(5n+5,5n-5,6,8)$
and cubical $r_k=L^K n$ on the period $2L^{m+K}$.
The first coordinate alone gives separation if $5n+5\le L^m$.
See [WilsonPair](../lean/oblique/WilsonPair.lean) and
[WilsonBox](../lean/oblique/WilsonBox.lean).

**Checks and limitation.** At $\beta=0$ every $q_i=0$
and $G(y)=0$ at depth above four. At a constant field the
response vanishes as well. For two binary bonds $1+txy$,
eliminating the middle sign gives $1+t^2xy$. Both cuts then act
on the same retained sign. Their mixed determinant is $4t^2$,
so (1) would fail without the separator. Finally consider two
inner signs $x,z$ given two outer signs $y,w$ with density
$(1+sxy)(1+tzw)$ relative to uniform. The prediction of $x$
is $sy$. At $s=0$, flipping both inner signs gives squared
response $t^2$ despite zero prediction. Taking $0<t<1$ close
to one keeps the weights positive. This is a check against a
universal converse to (3), outside the gauge theory.
See [WilsonCheck](../lean/oblique/WilsonCheck.lean).

## 3. The two continuum tests

Assume [FaceRay.Data](../lean/heat/FaceRay.lean) with its six
nonnegative shell coefficients, heat $V$ and first-moment
identity $D(t)=-t V'(t)$ in integral form. Assume a
[StressCharge.Rotation](../lean/heat/StressCharge.lean) on the
physical energy set with exponent $d_*$, with signal $H(t)$
from the same shells. This includes the charge comparison, local
rotation inequality, threshold property and positive spectral
witness. The assignment of these quantities to a *full* theory
is essential. A restricted sector would give only a sector result.

Write $R_j=2^j$, $t_j^2=50(R_j^2+3)$, and let $G_j$ be
the first-offset continuum correlation at integer argument $R_j$
in [the angular law](../lean/heat/OffsetAngle.lean). Put
$v_j=R_j^8 V(t_j)$, $s_j=-R_j^8 G_j$.
The sign is part of the test. For $4u\le3v$ the heat tangent
at tilt zero gives $D(v)\le4V(u)$. For $j\ge7$,
$4t_{j-1}\le3t_j$, so the elementary shell estimate gives
$$
 R_j^2 (G_j+V(t_j)) \le 4P+2Z+6V \le 3D(t_j)
 \le 12V(t_{j-1}).
$$
Here $P$ in the shell formula is the radial coefficient.
Since $12/128^2\le 1/1024$,
$v_j\le v_{j-1}/4+s_j$. Also
$R_{j+4}^8 H(R_{j+4})\le 4\cdot16^8 v_j$
by the tangent again and $H\le D$.

### Critical power with a sum

For $d_*\ge6$, let $W$ and $F>0$ be the charge envelope and
floor, $a=16384\cdot16^8$ and $C_j=W_{j+4}+a v_j$.
By [the envelope step](../lean/heat/OffsetFinite.lean) and the
two inequalities above,
$$
 C_{j+1}\le C_j/2 + a s_{j+1} \quad(j\ge6).
$$
An energy in $(0,1/(4R_{m+10}))$ would imply
$C_j>F$ for $6\le j\le m+6$. Summing the recurrence, or
multiplying through by successive powers of two, yields respectively
$$
 mF/2 + C_{m+6} \le C_6 + a\sum_{k<m}s_{k+7},\qquad
 R_m C_{m+6}\le C_6+a\sum_{k<m}R_{k+1}s_{k+7}.
$$
Thus a subsequence along which either sum divided by its respective
factor $m$ or $R_m$ has limsup at most zero suffices. The
second inequality also gives a finite exclusion test with explicit
constants. See [WilsonScale](../lean/oblique/WilsonScale.lean).

### Isolated distances with an exponent loss

Let $b$ be a positive integer, $5(b+1)<d_*$, $q=\lfloor j/b\rfloor$.
One sufficient condition is
$$
 \liminf_{j\to\infty} R_q^{10}\,s_j \le 0 .
$$
There is no density requirement. The power beyond eight costs at
most $10/b$. This statement requires a charge comparison at the
specified exponent.

Here is why one measurement can suffice. Either $v_j\le2s_j$
or $R_j^2 V(t_j)\le6D(t_j)$. In the latter case
$12\cdot64j\le R_j^2$ and $t_j\ge2$. Apply the supporting
line of exp with tilt $64j$ between times 1 and $t_j$.
The bracket multiplying $\exp(64j)$ dominates $V(t_j)$,
so $2^{64j} V(t_j)\le V(1)$.

Set $s=j+4$ and $h=s+q$. For $t\ge R_s$ use
monotonicity of the charge heat $Q$ to bound
$R_h^{10} Q(t)\le R_q^{10} R_s^8 H(R_s)$.
For $0<t\le R_s$ the initial bound is
$Q(t)\le B\max(1,1/t)^{2d_*}$. Since $R_h/t$
dominates $R_q\max(1,1/t)$, this part costs
$R_h^{10}B/R_q^{2d_*}$ in the charge comparison.
It tends to zero by the exponent condition.
For all sufficiently large selected $j$ both parts cost at most
$F$. The charge is then at most its budget, excluding positive
energies below $1/(4R_h)$.
See [WilsonIsolated](../lean/oblique/WilsonIsolated.lean).

### Reading either test before a limit

Require the first-offset correlations multiplied by a *common*
$w_i^2$ to converge at each fixed $k$ to $G_{k+7}$ along
the cutoff filter. This follows from Offset.Common, and is still
an input. Write $g_{ik}$ for the corresponding unscaled pair
on cutoff $i$, and $B_{ik}$ for the right side of (3).
For each $\epsilon>0$ require arbitrarily large $k$ with
frequently late $i$ satisfying
$$
 2^{10\lfloor(k+7)/b\rfloor+8(k+7)} (-g_{ik})
 \le \epsilon |g_{i0}|.                            \tag{4}
$$
This suffices for the isolated test. A stronger alternative
replaces $-g_{ik}$ by $B_{ik}$ under the box separation
condition. For the weighted test use the left side
$\sum_{k<m} R_{k+1} R_{k+7}^8(-g_{ik})$ and the right side
$\epsilon R_m |g_{i0}|$, with arbitrarily large $m$.
Only finite sums are passed through the limit. Multiplication
by $w_i^2$ respects the inequalities, and the reference pair
has finite normalized limit even if that limit is zero.
No interchange of an infrared and a cutoff limit occurs.
See [WilsonBridge](../lean/oblique/WilsonBridge.lean) and
[WilsonSparse](../lean/oblique/WilsonSparse.lean).

## 4. Removing the response loss at finite cutoff

Denote integration over **only** layer $i$ with unweighted Haar
by $J_i$. Use a list of continuous functions $h_i$ satisfying
$J_i h_i=0$, for $0\le i<r$. Each may depend on the whole
field. One way to meet the constraint is to take $a_i-J_i a_i$.
Form a trial field
$$
 Y=M_0-w^{-1}\sum_{i<r}h_i.
$$
The correction pairs to zero under the Wilson law with any continuous
observable on depths at least $r$. In particular $E[Y X_r]=P(r)$.
This gives $E[Y^2]\ge P(r)$.

Equality is attainable. Write $J_{<i}$ for simultaneous Haar
integration at depths below $i$. For $h=w(M_0-X_r)$ take
$h_i=J_{<i}h-J_{<i+1}h$. The projections compose by product
Haar, so $J_i h_i=0$. Also $J_{<r}h=0$ by the definition of
$X_r$. The sum telescopes to $h$. This gives the exact
minimum with the same field space and the same Wilson measure.
The minimizing construction involves the very prediction one
needs to estimate. A useful upper bound needs more accessible
trials. See [WilsonTrial](../lean/oblique/WilsonTrial.lean)
and [WilsonOptimum](../lean/oblique/WilsonOptimum.lean).

To certify a **signed** expectation $E f\ge0$, use all layers
up to the maximum site depth inclusive and ask for
$\sum h_i\le w f$ pointwise. Integrating gives sufficiency.
For necessity, telescope $h=w f$ over that entire range. The
omitted final term is the constant $\int w f\,dU\ge0$.
In (4) use the observable
$$
 M_0\left(2^{10\lfloor(k+7)/b\rfloor+8(k+7)} M_{y_k}
       +\epsilon a M_{y_0}\right)
$$
for some $a\in\{-1,1\}$, which allows either sign of the
reference pair. The witnesses need not remain local in space
as the period grows. Proving (4) in this formulation still
requires their construction with the stated quantifiers.
See [WilsonCertificate](../lean/oblique/WilsonCertificate.lean)
and [WilsonPoint](../lean/oblique/WilsonPoint.lean).

## 5. A gapless check on the numerical implications

Take the nonnegative heat variable $x$ with measure
$x^7\,dx/15120$ on $(0,\infty)$. The Gamma integral gives
$V(t)=1/(3t^8)$ and first moment $8/(3t^9)$.
Put the scalar column equal to zero and use
$(A,B,C)=(3/16,3/40,1/10)t^{-8}$.
Then $P=Z=V$, $D=8V$, $H=t^{-8}$.
The last expression agrees with the signal in
[StressControl](../lean/heat/StressControl.lean), whose energy set
is $[0,\infty)$ and whose charge inequalities hold for every
exponent at least five.

Here $4P+2Z+6V=12V$. The angular inequalities imply
$V(t_j)/2\le -G_j\le V(t_j)$ for $j\ge7$. Thus
$$
 \frac{1}{6\cdot100^4} \le s_j \le \frac{1}{3\cdot50^4}.
$$
In particular bounded rescaled samples are consistent with no
gap under these numerical hypotheses. This combines the heat
law and the charge comparison on a common signal. It makes no
claim about matching to a gauge action, existence of local
fields or any Yang–Mills counterexample.
See [WilsonControl](../lean/oblique/WilsonControl.lean).

## 6. A bound uniform in volume in the strong coupling region

Assume also that the normalized real trace has magnitude at most
one. The assumptions hold for the special unitary models of
every rank $r\ge2$ in the fixture. For all periods $N>0$ and
either depth from §1,
$$
 |\beta|\le 1/64000\qquad\Longrightarrow\qquad
 |E[M_0 M_y]|\le 128000\, 2^{-d(y)}.                     \tag{5}
$$
The rate is in **lattice units**. Here $\beta$ multiplies the action.

For a continuous $f$ with $E[f M_y]=E[M_0 M_y]$, let $c_i\ge0$
bound the change in $f$ when only the four outgoing links at site
$i$ vary. Translate the global mirror to $y$ to get $E[M_y]=0$.
Subtract a fixed value of $f$, telescope over the sites and use
$|M_y|\le4$ to get $|E[M_0 M_y]|/4\le\sum_i c_i$.
Put $a_i=4\cdot 2^{d(i)-d(y)}$. When $a_i<1$ we can vary site $i$
without changing $M_y$.

Propose replacing that site by the outgoing links of an independent
Haar field, producing $U'$. Accept with probability
$$
 \alpha(U,U')=\exp\left\{\frac\beta2(S(U)-S(U'))-80|\beta|\right\}.
$$
At most five face bases and at most 16 ordered direction labels
per base can contribute to the difference of actions. Each face
cost is in $[0,2]$. Thus the absolute difference is at most 160
and $1-1/400\le\alpha\le1$. The Wilson weight times the acceptance
probability is symmetric under interchange of the two fields at
this site. The interchange preserves the product Haar integral.
Consequently replacing $f$ by the mean after this proposal and
acceptance retains its pairing with $M_y$.

For two inputs differing at $i$ use the same proposal. The proposed
fields coincide, so the new oscillation there is at most
$2c_i/400$. At a different site $j$, the difference is a convex
combination of two changes of magnitude at most $c_j$ plus a term
bounded by $c_i$ times the change in acceptance. This last term
vanishes unless $j$ belongs to the set $B_i$ of origins read by
the affected faces, enlarged to all outgoing directions at the
five bases and their four forward neighbors. Thus the new bounds
can be taken to be
$$
 c'_j = {\bf1}_{j\ne i} c_j + {\bf1}_{j\in B_i} c_i/200.
$$
Each $j\in B_i$ has $d(j)\le d(i)+2$ and $|B_i|\le25$. The cost
$\sum_j a_j c_j$ drops by at least $a_i c_i/2$.

Take the infimum over admissible $f,c$. Within $\epsilon$ of
the infimum, every $i$ with $a_i<1$ must have
$c_i\le 2\epsilon/a_i$. On all remaining sites $c_i\le a_i c_i$.
First let $\epsilon$ decrease to zero with the lattice fixed.
It follows that the infimum bounds $|E[M_0 M_y]|/4$ from above.
For the initial $M_0$ there are at most $5^3$ sites, at depths
at most three, with $c_i\le8$. This gives (5).

A check by another argument uses a cyclic sweep of all sites
with $a_i<1$. Before its update each such $c_i$ can only increase
during the sweep. The drops dominate half the sum of the initial
interior contributions. Each sweep halves the remaining interior
cost, and the total cost never increases. At fixed period the
smallest weight is positive, so the unweighted interior sum tends
to zero. This gives the same comparison without a minimization.
Both arguments rely on the same estimates for the update.

[WilsonOsc](../lean/oblique/WilsonOsc.lean) proves the infimum
argument. [WilsonLocal](../lean/oblique/WilsonLocal.lean) and
[WilsonSource](../lean/oblique/WilsonSource.lean) count the
sites and center the mark. [WilsonUpdate](../lean/oblique/WilsonUpdate.lean)
and [WilsonInfluence](../lean/oblique/WilsonInfluence.lean) prove
the preservation and influence estimates.
[WilsonDecay](../lean/oblique/WilsonDecay.lean) proves (5).

**Refinement check.** Suppose the inverse mesh $m_i=L_i^{K_i}$
tends to infinity with room for each fixed displacement eventually,
and suppose the common matching of §3 to a live heat law
($V(t)>0$ at every positive time). For every natural $b$,
eventually
$$
 |\beta_i|\le1/64000 \quad\Longrightarrow\quad w_i^2>2^{b m_i}.
$$
Indeed, [OffsetRead](../lean/heat/OffsetRead.lean) gives strict
negativity of $G_{k+7}$ for large $k$. Choose one such $k$ with
$n=2^{k+7}\ge b+1$. Once the first coordinate fits without
wrapping, $d(y_k)\ge n m_i$ for the box depth. With the opposite
bound on $w_i^2$, (5) bounds the magnitude of the normalized
correlation by $128000\,2^{-m_i}$, eventually below half the
limiting magnitude. See [WilsonRefine](../lean/oblique/WilsonRefine.lean).
Thus this rate cannot be carried over to a live continuum with
a normalization of at most fixed exponential growth. There is no
large-$\beta$ estimate in (5). Even for $U'=U$ the acceptance
in this proof is $\exp(-80|\beta|)$.

## 7. An obstruction on the actual SU(2) law at large β

Consider the **cubical** depth. Take $\beta\ge1$, $r\ge24$,
$2r+6\le N$ and put $\rho=1-\exp(-6)/3200$. For the response
computed with layers $r,r+1$,
$$
 (1-\rho^r)P(r)\le C(r,r+1)\le P(r).                          \tag{6}
$$
Consequently take any interval of consecutive layers from $r$
to $r+k$, with $2(r+k)+6\le N$ and $P(r+k)>0$. Its entire
product on the right of (3) is at least
$$
 1-\rho^r/(1-\rho),                                           \tag{7}
$$
which tends to one uniformly in $k,N,\beta$ as $r$ grows.
The lower bound concerns the **upper estimate** in (3).
The actual power $P(r+k)$ can be much smaller. The loss
$P(r)-C(r,r+1)$ measures how much the estimate improves after
one step. It is small even though $P(r)-P(r+1)$ might be large.

### Local test of two densities

Write $T=T_r$, $X=X_r$, $p=w$, $p'=w\circ T$.
For these consecutive layers the ratio $p'/p$ depends only on
the retained coordinates. In fact the doubled action difference
is a sum over straddling faces and their mirrors, and each term
reads only those two layers. Change the omitted variables by
the same exchange to see that the ratio is unchanged upon
marginalization. Hence $q=(p-p')/(p+p')$ in §2.
[WilsonAdjacent](../lean/oblique/WilsonAdjacent.lean)

At fixed $U$ make simultaneous choices $s_i$ among 16 changes
at each of $m$ patches. Write $U_s$ for the resulting field.
Each change of variables for fixed $s$ preserves product Haar
and $X$. Suppose
$$
 \log p(U_s)=x+\sum_i f_i(s_i),\qquad
 \log p'(U_s)=y+\sum_i g_i(s_i)
$$
where all functions and constants can depend on $U$.
For each $i$ suppose the range of $f_i$ has length at most
six, and the range of $g_i-f_i$ has length at least $1/2$.
Normalize the 16-vectors with entries $e^{f_i/2},e^{g_i/2}$
to unit Euclidean length, calling the results $u,v$ locally.
Every entry of $u$ is at least $c=e^{-3}/4$. The largest
$v_j/u_j$ divided by the smallest is at least
$e^{1/4}\ge5/4$. If all $|v_j-u_j|<c/10$, the ratio of
the extremes is less than $11/9$. Thus
$$
 \langle u,v\rangle=1-\|u-v\|^2/2\le 1-c^2/200=\rho .
$$
The normalized vectors over the entire array of choices are
tensor products. Their inner product is at most $\rho^m$.
Using the arithmetic and geometric mean inequality twice gives
$$
 \sum_s (p+p')(U_s)(1-q(U_s)^2)
 \le 2\sum_s\sqrt{p(U_s)p'(U_s)}
 \le \rho^m\sum_s (p+p')(U_s).
$$
Multiply by $X(U)^2=X(U_s)^2$ and integrate over product Haar.
The exchange $T$ fixes both $X^2$ and $q^2$ and interchanges
$p,p'$. Divide by twice the partition integral and the number
of choices. This bounds $P(r)-C(r,r+1)$ by $\rho^m P(r)$.
There is no independence assumption on the Wilson field.
[WilsonOverlap](../lean/oblique/WilsonOverlap.lean) ·
[WilsonPerturb](../lean/oblique/WilsonPerturb.lean) ·
[WilsonStall](../lean/oblique/WilsonStall.lean)

### Producing the mismatch

For $i=0,\ldots,r-1$, take
$$
 z_i=(r+1,0,3+3(i\bmod4),3+3\lfloor i/4\rfloor).
$$
A patch at $z$ uses two choices for the outgoing 2-link $V$
and then eight choices of gauge $h$ at $z$. Replace $V$ by
$R^bV$ for $b=0,1$. Here
$$
 R=\begin{pmatrix} a&d\\-d&a\end{pmatrix},\qquad
 a=1-\frac{1}{2\beta^2},\qquad d=\sqrt{1-a^2}.
$$
For $h$ take the SU(2) matrices with first rows $\pm(1,0)$,
$\pm(i,0)$, $\pm(0,1)$ and $\pm(0,i)$, with $i$ here the
imaginary unit. For any $t$ in SU(2), let $\tau$ be the
normalized real trace. The eight quantities
$$
 \beta\{\tau(hRt)-\tau(ht)\}
$$
are the four coordinates with both signs of a unit vector in
$\mathbb R^4$. Indeed $\tau$ takes the real part of the top
left entry. On the first column of $t$, the linear map
$\beta(R-I)$ preserves norm by $\beta^2((a-1)^2+d^2)=1$.
[WilsonFrame](../lean/oblique/WilsonFrame.lean)

Each fixed choice acts by left and right translations of the
links. The Haar integral is unchanged, by uniqueness of the
normalized Haar probability on the compact group. The link
rotation at depth $r+1$ fixes $X$ by layer dependence. The
subsequent gauge transformation can also affect incoming links
based on layer $r$. It commutes with filling the open interior
by an independent field, since no link based at depth $<r$
can reach a chosen vertex. It leaves the action invariant by
conjugation and fixes the interior mark. Both integrals defining
$X$ are therefore unchanged.
[WilsonGauge](../lean/oblique/WilsonGauge.lean)

The two last coordinates of every link origin on a face are
those of the base or their successors. This holds also after
exchange. Including the possible endpoint of the link adds at
most one more forward step. Distinct centers are spaced by at
least three in one of the last two coordinates, also across the
periodic seam. Thus each face uses at most one label in either
action. Sum the individual changes from the original field
to get the stated additive decompositions.
[WilsonPatch](../lean/oblique/WilsonPatch.lean) ·
[WilsonPack](../lean/oblique/WilsonPack.lean)

For one label, the ordinary action is independent of the
gauge. Each of the six faces meeting the chosen 2-link has
a change of log weight at most one in magnitude by the unit
vector calculation, cyclicity and inversion. The length of the
range of $f_i$ is at most six. Of those six faces, only the
02-face based at $z-e_0$ straddles the cut. Its two interior
origins are $z-e_0$ and $z-e_0+e_2$. They are reflected and
their directions exchanged. The three reflected links do not
touch $z$, since their initial and final 0-coordinates are zero.
The remaining link is $hR^bV$. The exchanged face thus has
trace $\tau(AhR^bVB)$ with $A,B$ fixed.
[WilsonIncidence](../lean/oblique/WilsonIncidence.lean) ·
[WilsonSingle](../lean/oblique/WilsonSingle.lean)

The change in $g_i-f_i$ from $b=0$ to $1$ at fixed $h$ is
a constant plus $\beta\{\tau(hRt)-\tau(ht)\}$ at $t=VBA$.
The constant includes the change of the original crossing face.
One coordinate has magnitude at least $1/2$, so two of these
increments differ by at least one. The range of $g_i-f_i$
has length at least $1/2$. This gives (6) with $m=r$.
For (7) use $P(r+j)\ge P(r+k)>0$ and bound the deficit of
the product by the sum of the deficits, at most
$\sum_{j<k}\rho^{r+j}\le\rho^r/(1-\rho)$.
[WilsonMixed](../lean/oblique/WilsonMixed.lean) ·
[WilsonChord](../lean/oblique/WilsonChord.lean) ·
[WilsonBarrier](../lean/oblique/WilsonBarrier.lean) ·
[WilsonThin](../lean/oblique/WilsonThin.lean)

**Separate finite check.** [The rational calculation](../checks/oblique_fold.py)
uses quaternion multiplication on actual link words and a
different choice of rotation. It enumerates the $16^2$
assignments on two patches for each of three test fields at
$\beta=5/2$. The first attempt checked the sum of squares of
the eight increments without removing their common shift.
That equality failed. The centered sum of squares equals two
in all six tests. This checks the geometry and constants on
those fields only.

### Consequence for refinement

Take a live heat law, the common matching used in §3, an
inverse mesh $L^K$ tending to infinity, eventual $\beta\ge1$
and room for every fixed dyadic index eventually. Start (3)
at $r_0=128 L^K$ and take **all** consecutive layers through
$r_k=2^k r_0$. Call that upper estimate $B^{(1)}_{ik}$.
Then for all sufficiently large $k$, eventually in cutoff $i$,
$$
                    B^{(1)}_{ik} > |g_{i0}|/2.
$$
Indeed the [angular law](../lean/heat/OffsetAngle.lean) gives a
strictly negative limit for the normalized pair for each such $k$.
This forces the unscaled pair to be nonzero on late cutoffs,
so $P(r_k)>0$ by §2. By monotonicity $P(r_0)>0$ as well.
The factor in (7) exceeds $1/2$ once the mesh is sufficiently
fine, and $P(r_0)\ge |g_{i0}|$. This obstructs using $B^{(1)}$
in (4) even at tolerance $1/2$. It leaves open the signed test
and the version using only the dyadically spaced layers. In
the latter, the equality of marginal and full weight ratios
used for (6) need no longer hold.
[WilsonUnitSteps](../lean/oblique/WilsonUnitSteps.lean)

## 8. Alternating conditional expectations at fixed physical spacing

Here is another approach to the critical power in §3. It requires
a bound for one source. The quantity to control is a sum of
**nonnegative** correlations of that source under alternating
updates of the Wilson field. No estimate uniform in the cutoff
for this sum is known here. All constructions up to the passage
to a limit are at finite period, with no restriction on $\beta$.

### Retaining the sign until the last pairing

Use cubical depth and inverse mesh $b=L^K$. Retain the even
walls $0,2b,4b,\ldots$ for one conditional expectation $P$ and
the odd walls $b,3b,5b,\ldots$ for another $Q$. These act on
continuous real functions on the torus field space, with
the inner product of the Wilson law. They integrate all
unretained coordinates with the Wilson weight and divide by
the corresponding integral of the weight. Set
$$
 f=X_{4b},\qquad T=(2P-I)(2Q-I),\qquad D=I-T.
$$
Both factors are orthogonal reflections, so $T$ is an isometry
with inverse given by reversing the order. We have $Pf=f$.
The reflections act on **functions**, and their values can
have either sign.

If a function uses only depths through $r$, and the mask
retains $r$, conditioning on the mask still gives a function
supported through $r$. To see this, enlarge the mask temporarily
by retaining all depths above $r$. Hold its prescribed values
through $r$ fixed and vary the exterior. The ratios of weights
are independent of all variables still being integrated by the
same plaquette argument as in §2. These ratios cancel between
numerator and denominator. Removing the extra exterior data now
does nothing, by iterated Haar integration in the two integrals.
Thus the projection preserves the original pairing with *every*
test on the exterior from $r$ out, including data on $r$ itself.
Its reflection preserves it too.
[WilsonProject](../lean/oblique/WilsonProject.lean) ·
[WilsonWall](../lean/oblique/WilsonWall.lean)

A step with the odd mask followed by the even mask can move the
outermost depth from $4b$ to $6b$, and so on. For $s\ge(4+2j)b$
this proves
$$
                  \langle T^j f,X_s\rangle=P(s).                    \tag{8}
$$
Here and below $P(s)$ still denotes the prediction power from
§2. At $j=0$ use the defining test identities for $X_{4b}$ and
$X_s$. In each induction step use the next two walls.
[WilsonPropagation](../lean/oblique/WilsonPropagation.lean)

### Why five averages

At $n=2^k$ let $B_n=n^{-1}\sum_{j<n}T^j$. For $s=128nb$
we can take every $j\le5n$ in (8). Thus
$$
                  P(s)\le\|B_n^5 f\|^2
$$
by subtracting $X_s$ and expanding the square. The conclusion
also holds when $P(s)=0$.

Take a continuous trial function $v$. Averaging $D^4v$ five times
gives $n^{-4}(I-T^n)^4 B_n v$. Put $y=B_n v$. By the
parallelogram identity and $B_{2n}v=(y+T^ny)/2$,
$$
 \|(I-T^n)y\|^2=4(\|B_n v\|^2-\|B_{2n}v\|^2).
$$
Each remaining difference costs at most four in squared norm.
Therefore
$$
 n^8\|B_n^5 D^4v\|^2\le
             256(\|B_n v\|^2-\|B_{2n}v\|^2).                      \tag{9}
$$
This last average lets the contributions telescope. For
$e=f-D^4v$ use $\|B_n^5 e\|\le\|e\|$. Splitting the square
at cost two and summing $0\le k<m$ yields
$$
 \sum_{k<m} 2^{8k} P(128\cdot 2^k b)
 \le 512\,\mathcal E_m(v),\qquad
 \mathcal E_m(v)=\|v\|^2+2^{8m}\|f-D^4v\|^2.                    \tag{10}
$$
The trial can depend on cutoff and $m$. In particular an
exact solution of a Poisson equation is unnecessary.
[WilsonAverage](../lean/oblique/WilsonAverage.lean) ·
[WilsonPrimitive](../lean/oblique/WilsonPrimitive.lean)

On cutoffs with room for all $k<m$, (10) controls
$\sum_{k<m}R_{k+7}^8(-g_{ik})$ with the extra factor $128^8$
by §2. Under the common matching and charge assumptions of §3
with $d_*\ge6$, the following suffices for the numerical gap.
For each $\epsilon>0$ there must be arbitrarily large $m$ and
for each such $m$ frequently late cutoffs $i$ with room and
a trial satisfying
$$
                   \mathcal E_m(v)\le\epsilon m|g_{i0}|.           \tag{11}
$$
Multiply by the common square normalization and pass the finite
sum through the limit at fixed $m$. The normalized absolute
reference pair has finite limit. This bounds the first sum of
§3 at arbitrarily small linear cost along a subsequence. The
charge floor gives the exclusion. The only Wilson hypothesis
used beyond the estimates and geometry in that passage is
the common matching of one offset.
[WilsonWindow](../lean/oblique/WilsonWindow.lean) ·
[WilsonWave](../lean/oblique/WilsonWave.lean)

### Constructing the trial from positive correlations

Let $H=(I+T)/2$, $A=H^*H=(2I+T+T^{-1})/4$. Expanding the
reflections gives $A=I-P-Q+PQ+QP$. On even-wall functions,
$A=PQ$, which returns an even-wall function. Thus with the
original $f$ the following numbers use conditional averages only,
$$
 c_j=\langle f,(PQ)^j f\rangle=\langle f,A^j f\rangle
       =\|H^j f\|^2,\qquad
 W_J=\sum_{j<J}((j+1)^4-j^4)c_j .
$$
Indeed $H,H^*$ commute. In particular $c_j$ are nonnegative
and nonincreasing.
[WilsonLazy](../lean/oblique/WilsonLazy.lean)

For $J=4^m$, put $S_J=\sum_{j<J} A^j$ and use
$$
                v=T^{-2} S_J^2 f/16.
$$
Since $D^2 T^{-1}=4(A-I)$, the residual is
$2A^J f-A^{2J}f$. The square norm is at most $10 c_{2J}$.
Also $\|S_J^2 f\|^2=\langle f,S_J^4 f\rangle$. Group the
four indices in $S_J^4$ by their maximum $j$. Each term has
index sum at least $j$, so its contribution is at most $c_j$.
This accounts for the exact weight in $W_J$. Thus
$$
       256\|v\|^2\le W_J,\qquad
       J^4 c_{2J}\le W_J,\qquad
       \mathcal E_m(v)\le 11 W_J .
$$
This proves the sufficient test (11) with $W_{4^m}$ in place
of $\mathcal E_m(v)$ since the tolerance is arbitrary.
[WilsonSums](../lean/oblique/WilsonSums.lean) ·
[WilsonGreen](../lean/oblique/WilsonGreen.lean) ·
[WilsonDynamics](../lean/oblique/WilsonDynamics.lean)

For example a uniform bound
$c_j\le C |g_{i0}|/(j+1)^{4+\delta}$ with fixed $\delta>0$
on the indicated windows would suffice. Even a uniform
little-oh improvement over the fourth power would work by
splitting the sum at a fixed index, provided each fixed prefix
is uniformly controlled in the same units. Strictly positive
weights on a finite torus by themselves give no such estimate
uniform in cutoff and physical volume.

### Checks on the exponent

A reverse comparison for (10)'s **cost** follows by summation
by parts. For a general function $x$ put $a_j(x)=\|H^j x\|^2$.
The parallelogram identity gives $a_j(Dx)=4(a_j(x)-a_{j+1}(x))$.
For nonnegative weights $w$ let $(Cw)_j=\sum_{i=0}^j w_i$.
Through $J-1$ the sum of $a_j(Dx)$ against $(Cw)_j$ is at
most four times the sum of $a_j(x)$ against $w_j$. The dropped
term is $-4a_J(x)\sum_{j<J}w_j$. For the constant sequence
$w_j=24$,
$$
 (j+1)^4-j^4\le4(j+1)(j+2)(j+3)=(C^3 w)_j.
$$
Apply summation by parts three times, then telescope the last
difference with weight 24. Hence
$W_J(D^4v)\le 4^4\cdot24\|v\|^2$, with $W_J(x)$ defined
using $a_j(x)$. For the residual, $W_J(e)\le J^4\|e\|^2$.
Thus $W_{4^m}(f)\le12288\,\mathcal E_m(v)$ for every trial.
This check uses neither the polynomial trial nor (8).
It compares two sufficient conditions. No converse from a
physical gap is asserted.
[WilsonReverse](../lean/oblique/WilsonReverse.lean)

The [finite calculation](../checks/oblique_wave.py) uses the
open two-state chain with transitions $(1+txy)/2$, unit wall
spacing and source sign at zero. All functions used are linear
combinations of single-site signs. Conditioning one sign on
its neighbors gives their sum times $t/(1+t^2)$, and the
endpoint coefficient is $t$. Two-site moments are $t^{|i-j|}$
by the transition law. The calculation checks (8), its failure
one site past the allowed range, the identities for the
trial, and (9) with rational arithmetic for three values of
$t$. It is a separate implementation on a simpler measure.

### Why a critical upper bound alone would be insufficient

Here is a separate model check on paper. Give every site of a
finite chain the same parameter $t\in(0,1)$, with marginal law
$8(1-t)^7\,dt$. Conditional on $t$, take the preceding open
chain on $0,\ldots,L$ with unbiased first sign. Every wall
includes $t$. The chain has the separation property, although
its law on the enlarged variables is singular with respect to
the product of site marginals. It is no model of the Wilson
action. It tests the use of locality, projection identities and
positivity alone.

For any $r\le L$, $X_r=t^r s_r$, where $s_r$ is the site sign,
so the prediction power is
$$
                8\int_0^1 t^{2r}(1-t)^7dt
                =\frac{8!}{(2r+1)\cdots(2r+8)} .
$$
This follows by integrating by parts seven times. At fixed $t$
each odd or even projection on a linear combination supported on
the opposite parity reduces its coefficient one-norm by a factor
at most $2t/(1+t^2)$, including the endpoints. Initially $f=t^4s_4$.
Consequently $c_j$ is at most
$$
 8\int_0^1(1-t)^7 t^8
          \left(\frac{2t}{1+t^2}\right)^{2j}\,dt
 \le 8\int_0^\infty u^7 e^{-ju^2}\,du=\frac{24}{j^4}
 \quad(j\ge1).
$$
Here $1-2t/(1+t^2)\ge(1-t)^2/2$. The upper bound yields
$W_{4^m}=O(m)$ with absolute constants. For $L\ge128\cdot2^m$
the left side of (10) is bounded **below** by a positive
absolute constant times $m$ by the formula for $P(r)$. The
proofs of (8)–(10) use only conditional independence on this
chain and squared norms, and the polynomial trial still
applies. Thus $W_{4^m}$ has at least linear growth as well.
In this example $j^4c_j$ is bounded and (11) fails even with
an order-one reference. Passing from this bound to the needed
improvement will require further information about the measure.

### Direct bound from positivity and where it fails

Here is the result of trying to prove the rate just from the
Wilson density, on paper. Let $\lambda$ be product Haar and
let $0<a\le d\mu/d\lambda\le b'$ on the whole finite field
space. Put $\delta=a/b'$. A uniform value for these bounds
on one fixed torus exists by strict positivity and compactness.
For a centered function $z$ on the even walls,
$$
 \|(I-Q)z\|_\mu^2
 \ge a\,\mathop{\rm Var}_\lambda z
 \ge \delta\,\mathop{\rm Var}_\mu z=\delta\|z\|_\mu^2.
$$
Indeed $Qz$ uses only the odd walls, which are independent
of the even ones under $\lambda$. The Haar square error
against any such function dominates the Haar variance.
Evaluating the Wilson error against the constant Haar mean
gives the second inequality. The same argument works in
the other direction.

The source has mean zero by exchange of the two axes and the
projection identity. Each conditional expectation preserves
this mean. Each application of the opposite projection
reduces squared norm by a factor at most $1-\delta$.
For even $j=2l$, $c_j=\|(PQ)^l f\|^2$, and for $j=2l+1$,
$c_j=\|Q(PQ)^l f\|^2$. Hence
$c_j\le(1-\delta)^j P(4b)$. On any single fixed period the
weighted sum over all updates is finite.

Even for the defining SU(2) trace this argument based on
the full density ratio loses uniformity. If the period $N$
is even, the center-valued field
$U_0(x)=(-I)^{x_1}$ with all other directions equal to $I$
has all 01-plaquettes equal to $-I$ and all other plaquettes
equal to $I$. It has action $2N^4$. The identity field has
action zero. The ratio of the minimum to maximum density
is therefore at most $\exp(-2|\beta| N^4)$. This explains
why even the best global density ratio in the displayed
argument does not give the desired uniform tail estimate.
No loss of this size has been proved for the true spectrum of
the alternating updates. One must also control the ratio of
the source power to the reference pair in the estimates above.

### Removing the shared parameter from the chain check

The singularity in the first example can be avoided. Here is
a second check on paper, with strictly positive nearest-neighbor
weights on a finite product space. For $m\ge1$ use $m+8$
independent copies of the open sign chain, indexed by
$\ell=1,\ldots,m+8$. Take $L\ge128\cdot 2^m$ and
$$
 u_\ell=2^{-\ell},\qquad t_\ell=1-u_\ell,\qquad
 M_i=\sum_\ell u_\ell^4 s_{\ell,i}.
$$
Every site state is a vector of signs and has full support.
Every transition has strictly positive probability. The marks
have magnitude at most $1/15$. Each is odd under simultaneous
sign reversal. All walls have unit spacing.

Independence across copies gives
$X_r=\sum_\ell u_\ell^4 t_\ell^r s_{\ell,r}$ and
$P(r)=\sum_\ell u_\ell^8 t_\ell^{2r}$. For $r=128\cdot2^k$,
$0\le k<m$, choose $\ell=k+9$. Then $u_\ell=1/(4r)$,
so $t_\ell^{2r}\ge1-2r u_\ell=1/2$. Thus every summand on
the left of (10) is at least $2^{-73}$. This forces strictly
positive average cost per scale for every choice of trial.

Conditional averaging preserves the sum of single-copy sign
functions, and the cross terms vanish. The same coefficient
estimate as above gives, for $j\ge1$,
$$
 c_j\le\sum_\ell u_\ell^8 e^{-j u_\ell^2}
 \le\frac{8}{1-2^{-8}}\int_0^\infty u^7 e^{-ju^2}\,du
 =\frac{24}{(1-2^{-8})j^4}.
$$
For the middle inequality integrate on the disjoint intervals
$(u_\ell/2,u_\ell]$. Even relative to the fixed-distance
pair $E[M_0 M_{128}]$ the bound is uniform, by its strictly
positive contribution from $\ell=9$. The lower bound on
(10) and the polynomial trial again imply linear growth of
$W_{4^m}$. The alphabet grows with $m$ and the example has
no plaquette action. It only isolates the limitation of
strict positivity, a bounded source and the Markov property.

## 9. Verification instructions and scope

Use the Lean and Mathlib revisions and WilsonDefinitions digest
in [the checkpoint](../parts/gap--fold.md#1730-utc--arbitrary-thickness).
The Lean executable must resolve Mathlib and
Formulation.WilsonDefinitions from the fixture. The files under
lean/heat and lean/oblique use the filename stems as module
names. In a fresh build put an empty output directory on the
Lean search path before the fixture paths. For each local module
in import order, run the following with its source directory
as ROOT and its filename stem as NAME.

```sh
lean -R "$ROOT" -o "$OUT/$NAME.olean" "$ROOT/$NAME.lean"
```

Start with the transitive local dependencies of OffsetFinite,
OffsetRaw and StressControl, then those three heat modules,
then all of lean/oblique, always respecting import order.
One can equivalently give the checked heat output directory
on the search path after OUT. The reported run reused those
heat objects and checked their source digests. It compiled
the oblique modules individually. Each contains axiom queries.
To inspect the main claims together, import WilsonDynamics,
WilsonReverse, WilsonRefine, WilsonUnitSteps and WilsonControl.
For the finite checks on other data run the following from
the worktree root.

```sh
python3 checks/oblique_fold.py
python3 checks/oblique_wave.py
```

The Python checks are diagnostics. The proofs do not call them.
The sign-chain examples and the full-density ratio estimate
at the end of §8 are hand checks outside the Lean dependency
chain. No check here verifies continuum existence, local field
identification, all-order short-distance laws, the physical
charge comparison or the needed uniform improvement in decay.
