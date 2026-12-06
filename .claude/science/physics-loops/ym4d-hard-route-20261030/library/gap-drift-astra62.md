## Repo search

FINISH row 2039, Mac mini Codex runner. Research text at `fe127f21c`.
This is the author's proof. It awaits a cross-provider check.
The lead's November 8 digest searched main and PRs 10114, 10133,
10134 and 10141. Its closest soft-route hit is a one-step
plaquette correlation. The digest predates the present drift question.
The row-specific prior file is absent.

The PR 10114 source is
`MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 106–149, in its soft-route
`ym4d-proof/` folder. It bounds a one-time-step correlation **below**.
The present consumer needs an upper bound at all times. The row 2039
brief has no additional PR pointer. A target search in the open registry,
library and Lean tree located the proposal in row 2033. The registry has
no separate owner for the proposed inequality. A YM4D filename search
on main and the four PR refs, also PR 10144, found no matching drift
note. These are bounded search results.

**CITED.** The following rows give the starting statements.

| Source | Input carried here |
|---|---|
| [941, Proposition W](gap-lsivac-max.md), check 943 | Integrate a pointwise gradient inequality against the stationary slice law to control an invariant eigenvalue. |
| [1995, TN and §4 OBS](gap-bntyp-fable.md), check 2004 | Two derivatives in the recursion. A mean over the middle field misses the saddle of the two-well chain. |
| [2005, G-BN and G-BN-N](gap-crux-after-bn-fable.md), check 2007 | Work with a separately orbit-averaged bridge. The transfer can span several time steps. |
| [2009, §§1–2](gap-gbn-astra62.md), check 2013 | An extra Wilson convolution gives its round free base. Orbit pins and a boundary comparison give joint torus limits under its stronger assumptions. |
| [2028, uniform counterexample](gap-gbn-core-astra62.md), author only | At $N=1$ it reports a round response above $51/100$ for $\beta\ge2^{23}$ and even periods at least four. The pin path tests a supremum. |
| [2033, Claude Fable, MET (2), (W) (3), PUR (5)](gap-direction-1201-fable.md), unchecked | The Riccati bound, the price in middle-slice Poisson energy and the neutral trace consumer. The local drift below replaces that price. |

Credit Ethan Sussman and Levent Alpoge, with Claude and Codex as authors
of their text, and Tadeusz Balaban for his renormalization group papers.
At source revision `31a47c543775`, the outline gives the gauge projection
in the layer transfer (GL8, lines 2313–2335) and the conditional layer
law (GL14, 2475–2503). Its distinction between decay and a spectral gap
is at 31871–31882. The locators are SA-index chunks 02 and 29 and
`obligations.md`. CA-I 2697–2712 gives the scope of its continuum
theorem. The CA-I index for 4.12–4.19 concerns the RG construction.
No bound below is imported from Bałaban's papers. In the local Lean
tree, `GapChain/Transfer.lean` defines the temporal gauge integral and
`GapChain/Purity.lean` defines the trace ratio.

## 1. Three-slice drift

Keep the middle field when differentiating a bridge. After conditioning
on that field, the response at each marked link can be averaged over
the other end. Equation (4) is where this order of operations enters
MET's proof.

**PROVED by hand, author only.** Let the slice be a finite product
$M=\prod_{i\in E}M_i$ of closed connected Riemannian manifolds.
Use their product metric for adjoints and for unmarked norms. Let
$\sigma$ be a smooth strictly positive probability density. Let a compact
group $K$ act smoothly by isometries preserving $\sigma$. Let $k>0$ be smooth,
symmetric and invariant under simultaneous action on both arguments.
Assume its integral operator $T$ on $L^2(\sigma)$ is positive
semidefinite. Average one end over normalized Haar measure to get
$k^o(x,w)=\int k(gx,w)\,dg$. It is symmetric and invariant in each
argument. Its operator is $T\Pi_K=\Pi_K T$, where $\Pi_K$ averages
functions over $K$. On invariant functions this gives the original
transfer. We use $k^o$ for all slice laws below. This avoids any
choice of a representative on a singular orbit.

Choose any smooth positive invariant terminal weight $h$. Put
$h_m=(T\Pi_K)^m h$ and, for every integer $m\ge1$, put
$Q_m(x,dw)=k^o(x,w)h_{m-1}(w)\sigma(dw)/h_m(x)$.
The free end of MET uses $h=1$. For both ends $x,z$ let $b_{xz}$
be the probability with density proportional to $k^o(x,w)k^o(w,z)$
against $\sigma(dw)$. Write $G_f(x,z)=b_{xz}f$.

A **bridge velocity**
$J(x,z;w):T_xM\to T_wM$ carries a change of the first pin into the
middle. For all $x,z$, all smooth real invariant $f$ and $v\in T_xM$
it satisfies

```math
             d_xG_f(x,z)[v]=\int df(w)[J(x,z;w)v]\,b_{xz}(dw).      \tag{1}
```

Use the same field with $x,z$ interchanged for the other derivative.
A measurable field with finite second moment in each bridge suffices.
All the inequalities below can be required pointwise. Taking continuous
fields fixes the values even at a single prescribed middle point.
Equation (1) is linear. It contains no unknown decay rate, weight, or
eigenfunction. Section 3 gives explicit ways to certify it.

Let $U(w)>0$ be a smooth equivariant self-adjoint tensor on $T_wM$.
Write $\Gamma_U f=\langle\nabla f,U\nabla f\rangle$.
It is the squared differential norm for the metric with tensor
$U^{-1}$. For numbers $A,B>0$ require both of the following inequalities
of quadratic forms, for **every** $m\ge1$ and $x,w\in M$.
In both lines $Z$ has the ordinary law $Q_m(w,\cdot)$.

```math
\begin{aligned}
 E[J(x,Z;w)\,U(x)\,J(x,Z;w)^*]&\preceq A^2 U(w),\\
 E[J(Z,x;w)\,U(Z)\,J(Z,x;w)^*]&\preceq B^2 U(w).
\end{aligned}                                                        \tag{2}
```

For a fixed middle covector each left side transports its squared
length to an end and averages over the third slice. These are linear
Lyapunov inequalities in $U$. A large response for an exceptional
draw of $Z$ pays its conditional probability. The end $x$ can carry
a small weight in a bad link direction. The right side keeps the
field $w$ at which the test has its gradient.

For a test on orbits take an equivariant velocity satisfying
$J(gx,h'z;\ell w)Dg_x=D\ell_w J(x,z;w)$ for independent
$g,h',\ell\in K$. Continuous velocities can always be put in this
form. Average $(D\ell_w)^{-1}J(gx,h'z;\ell w)Dg_x$ over the three
group elements. Changing variables in (1) preserves the identity
for invariant $f$. Each transformed field obeys the same (2) because
$U$ is equivariant and the draw kernel is invariant in both ends.
Convexity of $\|U^{1/2}J^*\xi\|^2$ for fixed $U,\xi$ preserves the
bounds under averaging. Thus (2) reads only the two end orbits and the
middle orbit, with tangent directions transported by isometries. It
requires no smooth quotient space.

Put $D=1-4AB$ and assume $D>0$. Put
$q=2A/(1+\sqrt D)$ and $q_+=(1+\sqrt D)/(2B)$.
Require a constant $d_1<q_+$ such that for every $x$ and every smooth
invariant $f$, $\Gamma_U Q_1f(x)\le d_1^2 Q_1\Gamma_U f(x)$,
with $d_1\ge0$. Let $\Omega>0$ be the normalized top eigenfunction,
$T\Omega=\lambda_0\Omega$. The invariant stationary kernel is
$Pf=(T\Pi_K)(\Omega f)/(\lambda_0\Omega)$, with law
$\nu=\Omega^2\sigma$. Then for every smooth invariant $f$, pointwise on $M$,

```math
    \Gamma_U Pf\le q^2 P\Gamma_U f,\qquad
    0\le r_1\le q\le 2A.                                           \tag{3}
```

Here $r_1$ is the spectral radius on invariant mean-zero functions
(zero if that space is trivial). Exponential decay requires $q<1$.
Zero response bounds may be enlarged to positive ones, or limits
of such bounds may be taken with the stated base condition.

**Proof.** Start a free path of length $n\ge2$ at $x$. Write $W,Z$
for its first two slices. Their joint law is
$Q_n(x,dw)Q_{n-1}(w,dz)$. Its density is proportional to
$k^o(x,w)k^o(w,z)h_{n-2}(z)$. Hence $W\mid Z=z$ has law $b_{xz}$.
For $a=x$ or $a=z$, (1) and Jensen's inequality give

```math
 \Gamma_U^{a}G_f(x,z)\le
 b_{xz}\!\left[\langle\nabla f(w),J(a,a';w)U(a)J(a,a';w)^*
                          \nabla f(w)\rangle\right],
```

where $a'$ is the other end. Integrate in $z$, undo the conditioning
on $Z$, then condition on $W$. In (2) use $m=n-1$. This proves

```math
 E\Gamma_U^x G_f(x,Z)\le A^2 Q_n\Gamma_U f(x),\qquad
 E\Gamma_U^z G_f(x,Z)\le B^2 Q_n\Gamma_U f(x).                     \tag{4}
```

In particular one never bounds a conditional mean times a localized
test gradient by the product of two unconditional means.

Let $d_n$ be the least gradient constant for $Q_n$. At fixed $n$
it is finite. The density of $Q_n$ has a positive minimum on the
compact product, its pin score is bounded, and the form $U$ is
uniformly positive there. Comparison with the ordinary compact
Poincaré inequality and covariance Cauchy–Schwarz give finiteness.
Differentiate $Q_n f(x)=E G_f(x,Z)$. The explicit derivative has
norm at most $A\sqrt{Q_n\Gamma_U f(x)}$ by Jensen and (4).
The derivative of the law of $Z$ is
$d(Q_n Q_{n-1}\phi_x)(x)$ with $\phi_x(z)=G_f(x,z)$ frozen.
This smooth function is invariant. Applying $d_n$ then $d_{n-1}$
bounds this derivative by $d_n d_{n-1}\sqrt{E\Gamma_U^z G_f(x,Z)}$.
The second bound in (4) gives
$d_n\le A+B d_n d_{n-1}$. This is MET's recursion with two
three-slice drift bounds. The numbers $A,B$ bound the differentiated
terms directly. Section 4 separates them from MET's scalar alphas.

For $q\le t<q_+$, $Bt<1$ and
$q\le A/(1-Bt)\le t$, with strict upper inequality for $t>q$.
These follow by factoring $Bt^2-t+A=B(t-q)(t-q_+)$.
Start at $\max(q,d_1)$. The iterates decrease to a fixed point
below $q_+$, hence to $q$. They bound $d_n$ by induction.
On the fixed compact slice the strictly positive symmetric compact
operator has a simple top eigenvalue and a positive eigenvector.
For completeness, the Rayleigh maximum is attained, replacing a real
maximizer by its absolute value strictly improves it if it changes
sign, and the kernel sends a nonzero nonnegative function to a strictly
positive function. An orthogonal top eigenvector would have to change
sign. Positivity of the operator and compactness therefore separate
the remaining spectrum from the top. The same argument makes $\Omega$
invariant under $K$. Spectral expansion now gives
$h_m/\lambda_0^m\to\langle h,\Omega\rangle\Omega$ in $L^2$.
One more application of the smooth kernel makes this convergence
uniform with first derivatives, by Cauchy–Schwarz for the kernel and
its derivatives. The positive limiting denominator is bounded away
from zero. Thus $Q_n f\to Pf$ with first derivatives and
$Q_n\Gamma_U f\to P\Gamma_U f$ uniformly. This gives (3)'s gradient
bound. Symmetry gives stationarity since
$\nu(Pf)=\lambda_0^{-1}\langle T\Omega,\Omega f\rangle_\sigma=\nu f$.
For a nonconstant invariant eigenfunction with eigenvalue $r>0$,
smoothing gives a smooth representative. Integration against
$\nu$ gives $r^2\nu\Gamma_U f\le q^2\nu\Gamma_U f$. The energy
is positive by connectedness. The Doob transform is unitarily
equivalent to $T/\lambda_0$ on invariants, so the spectral claim
follows. The formula for $q$ gives $q\le2A$.

## 2. A test on marked links

**PROVED.** Suppose the group acts linkwise by isometries, as do vertex
gauges and centre translations. Take
$U(w)=\operatorname{diag}(u_i(w)I_i)$. Each $u_i>0$ is invariant and
depends only on a specified neighbourhood of link $i$. For a
volume-uniform local test fix its radius before choosing a box.
Choose numbers $p_{ij}\ge0$
with $\sum_j p_{ij}\le1$ for each $i$. If $p_{ij}=0$, require
$J_{ji}=0$ and assign zero to that term. Here $J_{ji}$ is the map
from end link $i$ to middle link $j$. Write
$L_{ij}(x,z,w)=\|J_{ji}(x,z;w)\|_{\rm op}^2/p_{ij}$, or take any
measurable upper bound for this number independent of the weights $u$.

For every middle link $j$, every $x,w$ and $m\ge1$, it suffices that

```math
\begin{aligned}
 \sum_i u_i(x)\,E L_{ij}(x,Z,w)&\le A^2 u_j(w),\\
 E\sum_i u_i(Z)L_{ij}(Z,x,w)&\le B^2 u_j(w),
 \qquad Z\sim Q_m(w,\cdot).
\end{aligned}                                                       \tag{5}
```

Indeed, for each $i$ and each middle covector $\xi$, weighted
Cauchy–Schwarz gives
$\|\sum_j J_{ji}^*\xi_j\|^2\le\sum_j L_{ij}|\xi_j|^2$.
Multiply by the end weight and sum in $i$. This proves (2). The two
positive maps in (5) send a function of one marked slice to a function
of a marked middle slice. The same positive $u$ must bound both maps.
The sum in (5) permits spatially decaying influences. No factor
counts the total number of bad links in a slice.

In particular, (5) has an **ordinary probability** test. Suppose an
envelope for $L_{ij}$ has been proved for each of finitely many local
events in the three fields. Fix the patches of $x,w$. Partition the
possible $Z$ patches into sets $C_d$ and bound
$Q_m(w,C_d)\le t_d$. On $C_d$ bound $L_{ij}(x,Z,w)$ by $l^F_{ijd}$
and $u_i(Z)L_{ij}(Z,x,w)$ by $l^N_{ijd}$. Use
$\sum_{i,d}u_i(x)t_d l^F_{ijd}$ and
$\sum_{i,d}t_d l^N_{ijd}$ as upper bounds on the two left sides in
(5). A different partition can be used for each $i,j$.
This calculation only needs the indicated marginal at the drawn end.
For $m\ge2$ that marginal is a mixture of $b_{wy}$ marginals, by
conditioning one slice later. A bound for all such $y$ and for $Q_1$
therefore works at every length. This is one sufficient verifier.
Equation (5) itself allows the exact conditional law. In both versions
a test can put all of its gradient at one bad middle link.

One useful form separates the response and the ordinary drift.
Suppose independently of $u$ that
$L_{ij}(x,z,w)\le c_{ij}H_i(x)R_i(z)S_j(w)$, with nonnegative
local functions and numbers $c_{ij}\ge0$. For a finite-range
certificate one may set $c_{ij}=0$ outside a fixed link distance.
A summable certificate can use $\sup_{\Lambda,j}\sum_i c_{ij}<\infty$.
Then (5) follows from

```math
\begin{aligned}
 S_j(w)\sum_i c_{ij}\|u_iH_i\|_\infty\,Q_mR_i(w)&\le A^2u_j(w),\\
 S_j(w)\sum_i c_{ij}\|R_i\|_\infty\,Q_m(u_iH_i)(w)&\le B^2u_j(w).
\end{aligned}                                                       \tag{5a}
```

Insert the envelope into each line of (5), and bound only the factor
at the fixed pin. Sums of envelopes work term by term. The inputs
in (5a) are ordinary one-slice conditional moments. The response
estimate precedes the choice of the weight. Section 4 realizes this
form with $R_i=1$ and an explicit nonconstant $u_i$.

The finiteness argument in §1 needs only a finite-volume Poincaré
inequality. Here is one proof. In a coordinate cube, connect two
points by changing one coordinate at a time. Integrate the squared
sum of the resulting line integrals in the two points.
Cauchy–Schwarz bounds it by the number of coordinates times the
squared side length times the normalized integral of $|\nabla f|^2$.
This controls variance by the independent-copy identity. Cover the
connected compact manifold by finitely many such open cubes with
bounded metric and density ratios on their closures in larger charts.
The overlap graph is connected. On a nonempty overlap, integrate
$|a-b|^2\le2|f-a|^2+2|f-b|^2$ for the two cube means. Its positive
measure controls their difference. Sum along finite paths from a
fixed cube. Integration over the cover gives the global inequality.
Positive lower bounds for $U$ and the relevant densities exist on each
fixed compact slice. No uniform Poincaré constant is spent on volumes.

## 3. Constructing a velocity and testing a Wilson end

**PROVED.** If $p_{xz}=db_{xz}/d\sigma$, the linear equation
$-\operatorname{div}_\sigma(p_{xz}Jv)=d_xp_{xz}[v]$ implies (1) by
integration by parts. One can also construct a velocity without an
elliptic inverse. On $M=SU(2)^E$ with product Haar, let $H$ be a
product Haar draw. Let $\ell_i=\log H_i$ be a shortest Lie algebra
logarithm, of length at most $\pi$ on the unit sphere. Its value at
the single ambiguous point has no effect. Write $H^t=(\exp(t\ell_i))_i$.
For $p=p_{xz}$ and $\dot p=d_xp_{xz}[v]$ set

```math
 (Jv)_j(w)=-\frac{1}{p(w)}
       \int_0^1 E_H[\dot p(w H^{-t})\,w_j\ell_j]\,dt.              \tag{6}
```

To verify it, integrate $\dot p(y)(f(y)-f(yH))$ in $y,H$. The second
term vanishes since $yH$ is Haar for fixed $y$ and $\int\dot p=0$.
Write the difference as the negative integral of the derivative of
$f(yH^t)$. For fixed $H,t$, change the Haar variable to $w=yH^t$.
The tangent at link $j$ is $w_j\ell_j$. The result is exactly (1).
Formula (6) works also for the free one-step density. It requires
no gradient-energy estimate for a Poisson solution on bad fields.

For the Wilson estimates take one bare time step, $h=1$, and even
spatial periods at least four. Take vertex gauges, optionally extended
by spatial centre translations, or a closed subgroup of that group.
Let $s$ count spatial plaquettes and $e=|E|$. In the orbit bridge the unnormalized
density is $e^{\beta S(w)}\Phi_x(w)\Phi_z(w)$, with
$\Phi_x(w)=\int_K e^{\beta\langle gx,w\rangle}\,dg$.
All endpoint spatial factors cancel. The maximum-to-minimum density
ratio is at most $R=\exp(2\beta(s+2e))$, since each real quaternion
product lies in $[-1,1]$. The derivative of $\log\Phi_x$ in one unit
link direction is a weighted mean of numbers in $[-\beta,\beta]$.
Center it to get $|\dot p|\le2\beta p$ in that direction. Consequently
(6) gives $\|J_{ji}\|\le 2\pi\beta R$. For the Wilson half-action
kernel with $h=1$ the free density has only half the spatial action
and one hopping factor, so the same estimate holds for its velocity.
With $u_i=1$ and $p_{ij}=1/e$, (5) and the free base all hold with
constant $2\pi e\beta R$. Taking this number below $1/2$ supplies an
actual finite-box example at positive coupling, by continuity at
zero. This gives an explicit current with a volume-dependent bound.

**PROVED, local part of the Wilson test.** Let $q_p=1-\tfrac12
\operatorname{tr}U_p$ on a spatial plaquette. A smooth choice in (5)
is $u_i=(1+\eta \sum_{p\ni i}\beta q_p)^{-1}$ for any $\eta>0$.
It is invariant even under the centre translations. Each plaquette
crosses a given centre cut in zero or two links. Each positive spatial
link meets four spatial plaquettes on the three-tori with periods at
least four. For $a\ge2$, GD1–GD3 of row 1949, checked in 1954,
give the stationary bound

```math
 {\mathbb P}\!\left(\max_{p\ni i}\beta q_p\ge a\right)
       \le 4(a/2)^2 e^{2-a}.                                      \tag{7}
```

The torus estimate follows by the union bound from GD3. At fixed
spatial volume it passes to the infinite-time cylinder, for example
by first passing the continuous exponential moments in GD1 and
then applying Markov's inequality with $t=1-2/a$.
GD has no pin. In (5) it would be incorrect to put (7) in place
of $Q_m(w,C_d)$.

The following bound holds for the one-step Wilson transfer tail,
uniform in the box, $m$, and the middle orbit $w$. Reveal the
temporal links, all other spatial links and the other slices of the
free tail. At one remaining spatial link of $Z$, each plaquette
meeting it contributes a linear form of norm at most $\beta$ in its
unit quaternion. There are four spatial and at most two temporal
plaquettes (the one-link conditional law in rows 1145 and 1460).
The free endpoint can only reduce a spatial coefficient
for the half-action kernel with $h=1$. Thus this conditional density
against Haar is proportional to $\exp\langle a,U\rangle$ with
$|a|\le6\beta$. In the positive orbit mixture one may first reveal
the group variables on each boundary. Left and right
translations, inversion, and multiplication by $-1$ preserve Haar
and the norm of a linear form. With the other three links fixed the
same density bound holds for the plaquette holonomy. This also
follows directly by introducing the Haar variables in the product
of the averaged pair kernels. For every Haar-measurable holonomy set
$C$ of Haar measure $h_C$, it gives

```math
    e^{-12\beta}h_C\ \le\ Q_m(w,U_p\in C)
       \le\ \min\{1-e^{-12\beta}(1-h_C),\,D_\beta h_C\}.           \tag{8}
```

For a test of an orbit use a conjugacy-invariant $C$. The lower
bound follows by comparing the minimum and maximum densities.
For the second upper bound put $r=|a|$ and integrate over a cap of
radius $d=(1+r)^{-1/2}$ about the mode. There the exponent is at
least $r-1/2$, since $1-\cos d\le d^2/2$. The normalized round
three-sphere cap mass is $(2/\pi)\int_0^d\sin^2 t\,dt$, by polar
coordinates. Since $\sin t\ge2t/\pi$ on $[0,\pi/2]$, the mass is
at least $8d^3/(3\pi^3)$. Thus one may take
$D_\beta=(3\pi^3/8)e^{1/2}(1+6\beta)^{3/2}$. The first upper
bound follows by applying the lower bound to the complement.
Integration over the revealed variables proves (8). It pays a small
local neighbourhood of a prescribed plaquette at the drawn end.

There is also an ordinary drift bound for the Wilson weight itself.
Write $v_i=1/u_i$, $V_*=1+8\eta\beta$ and
$d=4\eta\beta/(1+4\beta)$. For every middle pin $w$ and $m\ge1$,

```math
 Q_m v_i(w)\le V_*-d,\qquad
 Q_m v_i(w)\le \frac{V_*-d}{V_*-d/2}\,v_i(w)
       \quad\text{if }v_i(w)>V_*-d/2.                            \tag{8a}
```

Use row 1460, Lemma SE(a), on the one link just revealed.
For the projection $s$ of a unit quaternion onto the tilt axis, its
density is proportional to $e^{rs}\sqrt{1-s^2}$ on $[-1,1]$.
Integrating the derivative of $e^{rs}(1-s^2)^{3/2}$ gives
$3E s=r E(1-s^2)\le 2r(1-E s)$. Reflection about zero gives
$E s\ge0$ for $r\ge0$ and the transverse means vanish by symmetry.
At $r\le6\beta$ the signed mean of the real part of any translated
holonomy thus has magnitude at most $1-1/(1+4\beta)$.
Each of the four conditional means of $q_p$ is at most
$2-1/(1+4\beta)$. Add them to obtain (8a). For $\eta,\beta>0$ the
displayed multiplier is strictly below one. The rough set there
requires some incident $\beta q_p>2\beta-\beta/[2(1+4\beta)]$.
Equation (7) bounds its stationary probability when this threshold exceeds two.
One explicit use of (8a) is the following sufficient Wilson estimate.
Suppose a velocity obeys
$L_{ij}(x,z,w)\le c_{ij}u_j(w)v_i(x)^2v_i(z)$ with
$C_*=\max_j\sum_i c_{ij}$. In **both** lines of (5), division by
$u_j(w)$ then leaves at most
$\sum_i c_{ij}v_i(x)Q_m v_i(w)\le C_*V_*(V_*-d)$.
Thus $4C_*V_*(V_*-d)<1$ and the free base give (3) with $A=B<1/2$
(choose their square to be that upper bound when positive).
This calculation allows a larger unweighted response on rough end
links and spends their conditional return estimate.

The finite-box construction (6) verifies this envelope with
$p_{ij}=1/e$ and $c_{ij}=e V_*(2\pi\beta R)^2$, since
$u_j\ge1/V_*$ and $v_i\ge1$. It gives the free base
$d_1\le 2\pi e\beta R\sqrt{V_*}$ by comparison with the round energy.
At fixed box and $\eta$, both bounds tend to zero with $\beta$.
A summable current estimate of useful size at a band coupling, or its
counterpart for a calibrated slab, remains open. The more general
test (5) can also use local events that do not factor in this way.

## 4. Strict separation on a compact product

**PROVED.** There are smooth strictly positive transfers on products
of circles for which (5) gives a common $q<1$ at one time step.
For the **same metric** the response with both ends pinned exceeds
$1/2$ on one circle. Even MET's scalar condition with a drawn end
fails on sufficiently large products. This example tests the order of
the average and the link maximum.

Use the angle $s\in(-\pi,\pi]$ and Haar probability on one circle.
Fix $1/\sqrt2<c<1$ and $L=2$. Choose a smooth odd function $\psi$
supported in $(-1,1)$ with $\max|\psi'|=1$ and $\psi'(s_0)=1$
for some $s_0$. For instance, normalize the derivative norm of a
nonzero smooth odd bump and choose its sign. Choose a smooth cutoff
$\chi$, equal to one on $[-1,1]$, zero off $[-2,2]$, with
$0\le\chi\le1$. For sufficiently small $\epsilon>0$ put

```math
 H(s)=\cos s+L\epsilon\psi(s/\epsilon^2),\quad
 k(x,w)=1+\epsilon H(x)H(w),\quad
 u(s)=1-(1-c^2/L^2)\chi(s/\epsilon^2).                            \tag{9}
```

The added functions extend smoothly by zero at the angular seam.
Write $\sigma$ for Haar. Since $\sigma H=0$, $Q_m=k\,d\sigma=P$
for all $m$ with $h=1$. Positivity of the quadratic form follows
from its two squares, and $k>0$ since $H$ is uniformly bounded.
Take $K$ trivial.

Write $a=H(x), b=H(z)$. The bridge density is
$p_{ab}=(1+\epsilon aH)(1+\epsilon bH)/(1+\epsilon^2ab\,\sigma H^2)$.
For $a,b$ in any fixed interval containing the range of $H$,
$p_{ab}\to1$ uniformly and $g_{ab}=\epsilon^{-1}\partial_a p_{ab}
\to\cos s$ uniformly. Indeed the derivative of the numerator
divided by $\epsilon$ is $H(1+\epsilon bH)$, and the derivative
of the denominator divided by $\epsilon$ is $\epsilon b\,\sigma H^2$.
Each $g_{ab}$ has integral zero. Define

```math
 V_{ab}(w)=-p_{ab}(w)^{-1}\int_0^w g_{ab}(s)\,ds,\qquad
 J(x,z;w)=\epsilon H'(x)V_{ab}(w).
```

The primitive is periodic. Integration by parts proves (1).
Uniform convergence on a circle of finite length gives
$V_{ab}(w)\to-\sin w$ uniformly. In particular
$\sup_{a,b,w}|V_{ab}(w)|/\sqrt{u(w)}\to1$ because outside the shrinking
patch $u=1$, and inside it $u\ge c^2/L^2$ while $\sin w\to0$
uniformly. Further,

```math
 \sup_x \sqrt{u(x)}\,|\epsilon H'(x)|\longrightarrow c,\qquad
 \int |\epsilon H'(s)|^2\,d\sigma(s)=O(\epsilon^2).
```

For the first limit use $\epsilon H'=-\epsilon\sin s+
L\psi'(s/\epsilon^2)$, the constant weight on the bump, and
$x_\epsilon=\epsilon^2s_0$ for the lower bound. The integral bound
uses bounded height on an interval of length $2\epsilon^2$
and a bound of $\epsilon$ off it.

The first drift constant can therefore be any fixed $A\in(c,1)$
for all sufficiently small $\epsilon$. The square of the second
is $O(\epsilon^2)$ since $k(w,z)\le2$ for small $\epsilon$.
The free gradient constant stays bounded independently of $\epsilon$.
Indeed $(Pf)'=\epsilon H'\sigma(fH)$, and the uniformly bounded
periodic primitive of $H$ gives
$|\sigma(fH)|\le C(\sigma|f'|^2)^{1/2}$ by integration by parts.
Also $k\ge1/2$ and $u\ge c^2/L^2$. Thus $q_+\to\infty$ and
$q\to A<1$ if one takes positive $B=O(\epsilon)$ bounding the
second drift. On any finite product take the product kernel,
one $u$ per link, and the diagonal velocity formed from the one-link
fields. Differentiation conditional on the other links proves (1).
Equation (5) uses $p_{ii}=1$ and has the same constants. The free
base tensorizes. To see this, differentiate in one end coordinate,
apply the one-coordinate bound and average the remaining transitions
by Jensen. Sum the squared derivatives to obtain the common bound in (3).

To test MET, take $f(w)=\cos w$. At $x_\epsilon$ the numerator
$\sqrt{u(x_\epsilon)}\,|d_x G_f|$ tends to $c/2$, uniformly in $z$,
by the formula for $g_{ab}$ and $\sigma\cos^2=1/2$. The denominator
$(b_{xz}(u|f'|^2))^{1/2}$ tends uniformly to $1/\sqrt2$ since the
density tends uniformly to one and the modified patch shrinks.
The ratio tends to $c/\sqrt2>1/2$. Fix any $\gamma$ strictly
between $1/2$ and this limit. For small fixed $\epsilon$ there is
an open interval $I$ about $x_\epsilon$ where the ratio exceeds
$\gamma$ for every other pin. Compactness and continuity give the
common interval. On products a one-coordinate test has the same
ratio. MET's $\alpha_{\rm far}\ge\gamma$ by placing one responding pin
in $I$. In its $\alpha_{\rm near}$, each link drawn from $Q_1$ hits $I$
with probability at least $p=\sigma(I)/2>0$, independently. Thus
$\alpha_{\rm near}\ge\gamma\sqrt{1-(1-p)^{|E|}}$.
For large $|E|$, $4\alpha_{\rm far}\alpha_{\rm near}>1$.
(5) uses the probability at the single tested link.

In the original round metric
the one-step test $f=\cos$ at $x_\epsilon$ for $P$ has gradient
ratio tending to $L/\sqrt2>1$. Here the numerator is
$|\epsilon H'(x_\epsilon)\sigma(H\cos)|$ and the denominator is
$(P\sin^2(x_\epsilon))^{1/2}$. Thus (3) with $q<1$ is impossible
in that metric. The only nonconstant nonzero eigenvalue on one
circle is $\epsilon\,\sigma H^2$, by applying $P$ to $H$ and to its
orthogonal complement in the mean-zero subspace. An eigenvalue
bound alone does not give this local drift test in a prescribed
metric. All limits in the example follow from (9).

## 5. The two-well test fails at the saddle

**PROVED.** Use OBS of row 1995 with both wells visible ($K$ trivial)
and one time step. Put $a=5\beta/2$, $t=b^2/\beta\ge200$, $\beta,b>0$.
Absorb the slice weight $e^{-ay^2/2}2\cosh(by)$ into $\sigma$ and use
$k(x,z)=e^{\beta xz}$. For **every** positive smooth scalar weight
$u$ and every bridge velocity satisfying (1) with finite first moment,
(2) would require

```math
                        A\ge4/5,\qquad B\ge2/5.                    \tag{10}
```

Thus $4AB\ge32/25>1$. The failure occurs in the local drift inequality
itself. It holds on the real line before imposing compactness or
testing an eigenvalue. It also holds for any positive $L^2(\sigma)$
terminal weight.

The bridge at $\theta=\beta(x+z)$ is a mixture of two normal densities
with means $\mu_\pm=(\theta\pm b)/a$, common variance $1/a$, and
weights $q_\pm=e^{\pm\theta b/a}/(2\cosh(\theta b/a))$. Denote the
mixture density against Lebesgue measure by $p_\theta$. Row 1995 §4.1,
Step 4 gives the following velocity. Set $d=2b/a$ and let $K(w)$
be the integral of the density of $N(v,1/a)$ at $w$ over
$\mu_-\le v\le\mu_+$. Then

```math
 J_\theta(w)=\beta\left(a^{-1}
             +q_+q_- d\, K(w)/p_\theta(w)\right)\ge 2/5.           \tag{11}
```

Indeed the derivative is $\beta\operatorname{Cov}(f,W)$.
Integration by parts within each normal law gives the first term.
The covariance of the two component means gives $q_+q_-d$ times
the difference of the component expectations of $f$. Integrate the
derivative of a translated Gaussian expectation to get the second
term. Since $\int K(w)\,dw=d$, (11) has finite first moment.
Two integrable velocities agreeing on compact smooth tests have
$p_\theta(J-J_\theta)$ constant as a distribution. An integrable
constant on the line is zero. Thus a different choice of velocity
cannot cure (10).

We may use the stationary transition $P(w,dz)$ in each necessary
inequality (2). In fact $Q_m(w,\cdot)\to P(w,\cdot)$ in total
variation. The transfer is Hilbert–Schmidt since $a>2\beta$ and
the extra linear terms $b|x|+b|z|$ are absorbed by the Gaussian.
It is positive semidefinite by the power series of $e^{\beta xz}$
(each partial sum is a sum of positive rank-one kernels, dominated
in $L^2$ by $e^{\beta|xz|}$). Strict positivity separates the top
eigenvalue as in §1. Apply $L^2$ convergence of the normalized
terminal factors and Cauchy–Schwarz with $k(w,\cdot)\in L^2(\sigma)$
for each $w$. This gives total variation convergence after dividing
by the positive normalizer. Truncate positive integrands first.

The draw from the saddle satisfies
$P(0,\{z:|\beta z|\le b\})\ge1/4$. To see it take $h=1$ and a free
path of length $m$ from zero. Expand the coshes using signs
$\delta_j=\pm1$. Conditional on those signs the first field has mean
$b\sum_j G_{1j}\delta_j$ and variance $G_{11}$, by completing the
square. Here $G=(aI-\beta N)^{-1}$ and $N$ is path adjacency.
The inverse has nonnegative entries by the Neumann series since
$2\beta<a$. The vector $v_j=2^{-j}/\beta$ satisfies
$(aI-\beta N)v=e_1+\beta v_{m+1}e_m$ on $1,\ldots,m$, including
$m=1$. Hence $G_{1j}\le v_j$. The mean of $\beta Z$ has absolute
value at most $b$ and its variance is at most $\beta/2$, conditional
on the signs. For a mean in $[0,b]$, centered noise in $[-b,0]$
suffices. Reflect for a negative mean. Symmetry and the variance bound
give probability at least $1/2-1/(2t)\ge1/4$. Pass to $P$.
This uses the Gaussian mixture of OBS. Its corrected spin-flip bound
in check 2004 is unnecessary for this lower bound.

Take the fixed end $x=0$ and the middle $w=0$. For $|\theta|\le b$
the interval $[\sqrt a\mu_-,\sqrt a\mu_+]$ contains one of
$[0,T_0]$, $[-T_0,0]$, where $T_0=b/\sqrt a$ and $T_0^2=2t/5>64$.
Consequently $K(0)\ge1/2-1/T_0^2\ge3/8$ by the unit normal variance.
Direct substitution in (11) gives

```math
 J_\theta(0)=\frac{\beta}{a}\left[1+
  \frac{\sqrt{2\pi}\,T_0 K(0)}{2}\,
  \frac{\exp((\theta^2+b^2)/(2a))}{\cosh(\theta b/a)}\right]
 \ge 8/5.
```

The last factor is at least one since $\cosh s\le e^{|s|}$.
Also $\sqrt{2\pi}>2$, since the unit disk strictly contains its
inscribed square of area two. The weight ratio $u(x)/u(w)$ is one at
this collision. The first drift inequality therefore costs at least
$(8/5)^2/4=(4/5)^2$. For merely measurable versions of $J$, fix $x=0$
and apply Fubini to (11), which holds for almost every $(z,w)$ in either
orientation. Take $w\to0$ through that full-measure set. On
$|\beta z|\le b$ the displayed velocity is continuous, and the
stationary densities in $z$ converge in $L^1$ as $w\to0$.
For $|w|\le1$, their unnormalized factor is bounded by
$e^{\beta|z|}\Omega(z)$ in $L^1(\sigma)$ by Cauchy–Schwarz.
The same lower bound follows.

The second inequality in (2) and (11) imply
$P u\le(5B/2)^2u$ almost everywhere. If $B<2/5$, iteration gives
$P^n(u\wedge1)\to0$ almost everywhere, dominated by one.
Stationarity would give $\nu(u\wedge1)=0$, impossible for $u>0$.
This proves (10) without assuming that $u$ is bounded on the line.
The small unconditioned mean in OBS and the failure at the middle
saddle concern different measures.

## 6. What the rate buys

**PROVED, cylinder.** Fix a finite spatial torus, $N\ge1$, and apply
§1 to the slab kernel of $T^N$. In this paragraph $T$ is the original
one-time-step positive transfer. Its top vector is also the slab's
top vector. On invariant functions the slab Doob kernel is $P^N$.
For $0<q<1$, every invariant one-step excited ratio satisfies
$\rho_i=\lambda_i/\lambda_0\le q^{1/N}$. For all integers $t$ and
all invariant slice functions $F,G\in L^2(\nu)$ this gives

```math
 |\operatorname{Cov}_{\rm cyl}(F(X_0),G(X_t))|
 \le q^{|t|/N}\sqrt{\operatorname{Var}_\nu F\,\operatorname{Var}_\nu G}.
                                                                    \tag{12}
```

For $t\ge0$ the covariance is the inner product of the centered $F$
with $P^t$ applied to the centered $G$. Use the spectral bound and
Cauchy–Schwarz. For complex functions use conjugation in the first
slot. The real spectral bound extends by complexification.
Reversibility exchanges the two functions at negative $t$.
At fixed spatial volume, integrating the complementary time
layers gives the cylinder as the infinite-time limit of the periodic
tori. At fixed separation the long complementary normalized power
converges in trace norm to the top projection. Indeed the transfer is
Hilbert–Schmidt, $\sum_i\rho_i^2<\infty$ and each excited $\rho_i<1$.
Dominated convergence proves the trace-norm assertion. Products of
bounded slice insertions then converge, and $L^2$ density gives the
cylinder formula. This argument uses the actual physical transfer
for the periodic traces. Restriction to $K$ is made in the resulting
cylinder inner product. With vertex gauges $K=G_{\rm gauge}$, (12)
covers all gauge-invariant slice functions. With the additional centre
translations it covers just the neutral ones.

**PROVED, limits with stated order.** For any sequence of finite
spatial tori with $\inf_\Lambda N_\Lambda^{-1}\log(1/q_\Lambda)
\ge m>0$, every weak local limit of their cylinders satisfies (12)
with $e^{-m|t|}$ for local tests invariant on the approximating tori.
Pass each of the two means, the product and second
moments at fixed $t$ for bounded continuous local tests. In a fixed
local limiting marginal, establish $L^2$ density by approximating
indicators by continuous cutoffs between a compact subset
and an open superset of arbitrarily small measure difference, then
use simple functions and truncation. Average over the acting gauges
(and centre if required). Jensen preserves convergence for an invariant
test. This gives the bound for invariant local $L^2$ tests. Here $m$
is per original lattice time step. A physical rate at spacing $a$ is
$N^{-1}\log(1/q)/a$ in physical time units.

For a simultaneous periodic-box limit there is also a direct sufficient
condition. Let $L_t$ denote the time period, $S=T/\lambda_0$ the full
physical transfer, and $\Pi$ its top projection. If for every fixed
integer $d\ge0$,
$\operatorname{Tr}(S^{L_t-d}-\Pi)\to0$ along the boxes, the same
clustering follows there. The two-insertion numerator is
$\operatorname{Tr}(S^{L_t-d}M_F S^d M_G)$. Replacing its long
power by $\Pi$ costs at most the stated trace tail times
$\|F\|_\infty\|G\|_\infty$. The denominator tends to one by $d=0$.
One-insertion means obey the same bound. Use §6's cylinder estimate
and the same local approximation. Free-end drift by itself supplies
the cylinder and its spatial limits. Arbitrary joint aspect ratios
would need a comparison such as this one or a pinned boundary estimate
of the type in row 2009.

**PROVED, with orbit pins.** There is a local sufficient version for
all such joint limits of isotropic Wilson tori at fixed $\beta>0$.
At $N=1$, take vertex
gauges for $K$. Assume the free test and, in every slicing direction,
the same drift test for each right orbit pin $z$, using the terminal
weight $h=k^o(\cdot,z)$. Require common $A,B$ with $q<1$, a common
base bound $d_*<q_+$, and $cI\preceq U\preceq CI$ with fixed
$0<c\le C$ on the family of even rectangular boxes of periods at
least four. These include extra hypotheses on the pinned laws.
Then every local limit with time period tending to infinity has
(12) with $q^{|t|}$ for gauge-invariant local slice tests.

To verify the boundary comparison, fix $r\in(q,1)$. The scalar
iterations starting at $\max(d_*,q)$ give $d_n^z\le r$ after a fixed
number $n_0$, uniformly in $z$ and the periods. Before that point
they bound $d_n^z$ by $\max(d_*,q)$. A product of $d$ consecutive
pinned transitions therefore costs at most $C_0r^d$ in supremum
gradient, with $C_0=\max(1,d_*/r,q/r)^{n_0}$. As in row 2009 §2,
leave the longitudinal links of a bounded local read $H$ inside its
integration region. Integrating from a cut one slice outside the
read to the far pin gives an invariant function of the cut.
Differentiating its normalized integral costs at most
$2\beta\sqrt{C|E|}\|H\|_\infty$ in the $U$ norm. Only the first
hopping layer remains in the score, and each link score has norm at
most $\beta$ before centering. Transport it $d$ cuts to the pin.
The diameter in the metric $U^{-1}$ is at most $\pi\sqrt{|E|/c}$.
Reverse time for the other pin. Thus changing both boundary orbits
changes the local mean by at most
$4\pi\beta C_0\sqrt{C/c}\,|E|\|H\|_\infty r^d$ when both cuts are
that far inside. Two periodic volumes sharing the slab mix the same
pinned means. To use row 2009's aspect-ratio comparison, shorten a
longest spatial period $L>2L_t$ to $2\lfloor L/4\rfloor$ until all
are at most $2L_t$. For a fixed read and large $L_t$, cuts at depth
$\lfloor L/8\rfloor$ fit in each shortened period. Each $L$ occurs
at most three times and the transverse link count is at most $3L^3$.
The total error is bounded by a constant times
$\sum_{L>2L_t}L^3r^{\lfloor L/8\rfloor}\to0$. Comparing the final
box with its time cylinder costs $O(L_t^3r^{\lfloor L_t/4\rfloor})$
by the same cuts. Apply this to the two reads, their product and
their second moments at each fixed separation. The free cylinder
estimate (12) now passes to the joint limit.

**PROVED, neutral purity.** On a Wilson cube the group $K_0$ generated
by vertex gauges and the eight spatial centre translations preserves
the transfer. The spatial plaquette weight is invariant. In each
temporal product simultaneous cut signs cancel. Integrating the
temporal variables makes the physical kernel separately gauge
invariant because a gauge on one end can be absorbed into the vertex Haar
integral. Thus the range of the transfer is gauge invariant and every
eigenvector of nonzero eigenvalue belongs to it. Averaging the eight
commuting involutions projects orthogonally onto their common fixed
space (square the average, or translate its summation index).
Consequently the positive spectrum read by the neutral trace is
exactly the one controlled with $K_0$. This also resolves the
operator-identification assumption in row 2033 §3.1. The defining
integral is in `GapChain/Transfer.lean`, lines 547–555 and 584–589,
and the projection in `GapChain/Stage0.lean`, lines 60–73.

Assume the drift and base of §1 for the $K_0$ slab with $q<1$.
Let $s(v)=\sum_{i\ge1}\rho_i^v$ count excited neutral modes **with
multiplicity**. For integers $u>u_0\ge1$ with $s(u_0)<\infty$,

```math
 s(u)\le q^{(u-u_0)/N}s(u_0),\qquad
 {\rm purity}(u)=\frac{1+s(2u)}{(1+s(u))^2}
                    \ge(1+s(u))^{-2}.                              \tag{13}
```

Multiply each $\rho_i^{u_0}$ by the one-mode bound for
$\rho_i^{u-u_0}$ and sum. The trace identity follows by canceling
the top eigenvalue in the two traces of the same cube. Powers at
least two are summable by the Hilbert–Schmidt bound. Hence a cube
of side $n$ passes if at the integer $u=n/512$ one has
$q^{(u-u_0)/N}s(u_0)\le1/6$. Its purity is then at least
$36/49\ge457/625$. The product form includes $s(u_0)=0$.
In §4, with $d$ independent circles and nonzero one-link ratio
$r=\epsilon\sigma H^2$, the exact tail is $(1+r^{u_0})^d-1$ by
tensor multiplication. It grows unboundedly at fixed $u_0$ although
the link drift constants are common. Thus a common rate does not
supply the early neutral trace budget.

For (PUR-io) fix one admissible blocking factor $L$, the calibrated
$M,g_0$, and a positive $\ell$ divisible by 1024. It suffices that
for infinitely many cutoff indices $k$, **every** periodic cube of
side $n=\ell L^k$ at $\beta=\mathrm{betaAt}(L,M,k,g_0)$ satisfy
(2) or (5), the base, $q<1$, and (13)'s passing bound with $K_0$.
The choices of $N,u_0$, velocities and weights may depend on the
cube and cutoff. Each such $k$ belongs to the card's passing set.
This is the exact consumer in row 2033's Corollary PUR.

## Verification and summary

**PROVED.** Equations (2) and (5) convert three-slice link drift into
the MET rate. In (5a) the required averages are ordinary conditional
moments of local functions. The compact example satisfies the test
uniformly in the number of links, in a metric where MET's scalar
test fails on large products. The OBS saddle forces the product
$4AB$ to exceed one for every positive smooth weight. The rate gives
cylinder clustering and the late-time factor in the neutral purity
bound. The earlier neutral trace has its own budget.

**PROVED by exact arithmetic.** The verification entry point is
`ym4d-drift/replay.sh`. Run it with `sh` and put Lean 4.36.0 on
the path or set `LEAN` to its executable. The actual replay used
Lean 4.36.0 (`611c117b`), Init only, one thread. The three
rational declarations in `ym4d-drift/DriftBounds.lean` use
`decide +kernel`. Their reported axioms are `propext`,
`Classical.choice` and `Quot.sound`. The replay also checked
row 2033's existing `purity_sixth`, which reports no axioms.
These checks cover the endpoint arithmetic of (10) and (13).
The analytic estimates and the product example are written proofs.
No numerical simulation enters them.

**ARGUED.** For a calibrated Wilson slab the outstanding step is a
bound on the marked bridge velocities at the local patches in (5),
with constants and slab length that fit (13). Equations (7), (8)
and (8a) distinguish a stationary tail, a conditional probability,
and ordinary conditional drift. None bounds the velocity on its own.

**GUESSED.** Adjacent plaquette roughness may be a useful weight for
that slab. Its proved Wilson return estimate here is for the bare
one-step kernel. The action after blocking needs its own estimate.

RESULT: PROVED the link-local three-slice drift theorem and its clustering and PUR implications. The two-well chain fails the drift test at the saddle. The calibrated Wilson drift and early neutral trace remain open. No band endpoint or research status changed.
