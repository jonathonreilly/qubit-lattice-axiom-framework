# Repo search

**Row 1982, Codex, at `c83187a1e`. Research text.** The lead's November 8
search found a lower bound for the one-step plaquette covariance on an
infinite-time cylinder. I checked equations (4)–(11) of
`.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md`
on PR 10114 (`f76f6c649`). PR 10133 has the same blob. Rows 765–766 use
the cylinder bound on rectangular spatial boxes. Equation (3) below
extends the bound to every even time period of at least four. [Lead's search, §11](prior/repo-search-2026-11-08.md#11-w1w2w5-witness-matching)

**CITED.** Row 668 already gives the periodic covariance identity for a
spatial shift and distinguishes a time torus from a cylinder. Row 700
keeps both time intervals in the torus trace. The copies in
`origin/main:research/mass-gap/library` at `8b11ae2bb` match this checkout.
A search for the label, threshold with covariance, and named criterion on
main and PRs 10114, 10133, 10134 and 10141 gave no match in the YM4D
sources searched outside this lane. The pinned registry has no matching
owner and there is no target-specific prior file. The statement to test is
row 1967, lines 243–251. [Row 668, §7](gap-os-equiv.md#7-statement-7-finite-spatial-volume)
and [row 700, Lemma T](gap-seed-limit.md#2-step-1-the-truncated-correlation-on-the-torus-as-a-trace)

## The plaquette at a full time period

Row 1967 asks for a rational $\beta_1>1011/1000$, an integer $n_0$ and
$m>0$ such that every pair $F,G$ of bounded gauge-invariant functions
of finitely many spatial links on one slice has a finite constant
$C(F,G)$ independent of the torus. On every periodic four-torus with
even periods at least $n_0$, the SU(2) Wilson law at $\beta_1$ must then obey
$|\operatorname{Cov}(F,G\circ\tau_t)|\le C(F,G)e^{-mt}$ for every
integer $t\ge0$. Here $\tau_t$ shifts the field by $t$ time steps.

**PROVED by hand.** Fix a finite real coupling $\beta\ge0$. Take any
four-dimensional periodic lattice with even periods at least four. Denote
its time period by $T$. Choose one elementary spatial plaquette $p$ at
time zero and put $W=\tfrac12\operatorname{Re}\operatorname{tr}U_p$.
It depends on four distinct spatial links and $|W|\le1$. A gauge
transformation conjugates $U_p$ at its base vertex, so $W$ is gauge
invariant. Write $w(g)=\tfrac12\operatorname{Re}\operatorname{tr}g$.
The Wilson density relative to product Haar probability is
$Z^{-1}\exp(\beta\sum_{p'}w(U_{p'}))$. Write $\mu$ for this law.

For each integer $k\ge0$, the shift by $kT$ fixes every link. Hence

$$
\operatorname{Cov}_\mu(W,W\circ\tau_{kT})=\operatorname{Var}_\mu(W).
\tag{1}
$$

Row 667, §5.7, gives the qualitative test already. With all links equal
to the identity, $W=1$. Changing one edge of $p$ to $-I$ gives $W=-1$.
The traces have opposite signs on open neighborhoods of these configurations.
Both neighborhoods have positive Wilson probability because the density
is positive and Haar measure has full support. Thus (1) already recurs
at a positive value on a fixed torus.

There is a lower bound independent of all four periods. Use the one-link
density estimate from row 1858, line 106. Condition on
every link except one edge $e$ of $p$. In each of the three transverse
directions, two plaquettes contain $e$. Their six normalized traces lie in
$[-1,1]$. The conditional Wilson weight for $U_e$, after the factors
independent of $U_e$ cancel, lies between $e^{-6\beta}$ and $e^{6\beta}$.
Its integral against Haar probability is at most $e^{6\beta}$. The
conditional density is therefore at least $e^{-12\beta}$ times Haar density.

Under Haar resampling of $U_e$ the product $U_p$ is Haar. Its other
three factors are fixed, and inversion and multiplication preserve Haar
probability. For a Haar unit quaternion, the real coordinate has mean zero
by the symmetry $u\mapsto-u$. Left multiplication by the three quaternion
units exchanges the real coordinate, up to sign, with each of the other
three. All four coordinates have the same second moment, and their squares
sum to one. Thus, for every real $a$, the Haar mean of $(W-a)^2$ is
$1/4+a^2$. Apply the conditional density bound to this square and set
$a=\mathbb E_\mu W$. Integration over the remaining links gives

$$
\operatorname{Var}_\mu(W)\ \ge\ \tfrac14 e^{-12\beta}>0.
\tag{2}
$$

Now fix any proposed $\beta_1>1011/1000$, $n_0$ and $m>0$. Choose one
even torus with periods at least $\max(4,n_0)$ and set $F=G=W$. Equations
(1)–(2) force $C(W,W)\ge \tfrac14 e^{-12\beta_1}e^{mkT}$ for every $k$.
Since $e^{mkT}\ge 1+mkT$, this lower bound is unbounded. Even if only
the first full period is tested, take even cubes with $T\to\infty$ and
the same plaquette at the origin. Equation (2) rules out a torus-independent
constant with $k=1$.

## Distinct slices within the first period

**PROVED by hand.** On the torus $\Lambda$, write
$\gamma_\Lambda(t)=\operatorname{Cov}_\mu(W,W\circ\tau_t)$.
Put $v=1/4$ and let $r_\beta$ be the Haar integral of $w(g)e^{\beta w(g)}$
divided by the Haar integral of $e^{\beta w(g)}$. For every $\beta>0$
and every such torus,

$$
\gamma_\Lambda(T-1)=\gamma_\Lambda(1)\ \ge
\frac{v^2 e^{-68\beta}}{1+v/r_\beta^4}>0 .
\tag{3}
$$

This uses the one-step estimate of PR 10114, section 2,
equations (7)–(11). That proof uses the positive ground state on a time
cylinder. Here the needed positive function is the integral over half of
the *finite torus*. Both cuts must be kept.

**The two cuts.** Write $T=2q$. Cut between slices $0,1$ and between
$q,q+1$. In the half with slices $1,\ldots,q$, fix the spatial links $x$
at slice 1 and $z$ at slice $q$. Denote the integral of the Wilson weights
of all plaquettes in this half over its remaining links by $H(x,z)$.
The two boundary slices are distinct since $q\ge2$. The function $H$ is
continuous and strictly positive by integration of a continuous positive
weight over compact link spaces. It is invariant under independent vertex
gauges on its two boundaries. Extend each gauge to the half by the identity
at the other vertices and change the integrated links by this gauge.
Time reflection identifies the other half with the same $H$.

Let $k(u,v)=e^{\beta w(uv^{-1})}/\int e^{\beta w(g)}dg$.
Let $K$ be the product of these kernels on the spatial bonds of both cut
faces, acting on the pair $(x,z)$ with product Haar measure. At a cut,
let $x_{ij},y_{ij}$ be opposite spatial links from vertex $i$ to $j$.
Orient the crossing links $g_i,g_j$ from the $x$ side to the $y$ side.
The crossing trace is $w(x_{ij}g_jy_{ij}^{-1}g_i^{-1})$, so the kernel
there is $k(x_{ij},g_i y_{ij} g_j^{-1})$ up to its scalar normalization.
Integrating the $g_i$ averages a vertex gauge. Against $H$ or $fH$, where
$f(x)=W(x)-a$ and $a=\mathbb E_\mu W$, the average can be removed by
changing those boundary variables. This uses their separate gauge
invariance. The two cuts have disjoint time links. Their scalar
normalizations cancel between numerator and denominator. Thus

$$
\gamma_\Lambda(1)=
\frac{\langle fH,K(fH)\rangle}{\langle H,KH\rangle}.
\tag{4}
$$

Here $f$ is on slice 1 in one half and on slice 0 in the other. Time
translation permutes both the Haar link factors and the plaquette weights,
so the two insertions have the same mean. This cut identity uses
the product crossing kernels of Sussman and Alpoge, outline (AM4),
lines 2834–2860.

**Variation at the four links.** Let $B$ be the four edges of $p$ in $x$.
Write $b=x_B$ and let $o$ contain the other links of $x$ and all of $z$.
Put $h(o)=\min_b H(b,o)>0$. For fixed interior links, changing $b$
affects at most thirteen spatial plaquettes. Each of the four edges
meets four spatial plaquettes and $p$ is counted four times. Each edge
also meets one time-like plaquette inside this half. Each affected
normalized trace changes by at most two. The weight ratio is therefore
at most $\exp(2\beta(13+4))$. Integrate with the same interior links on
both sides to get

$$
h(o)\le H(b,o)\le e^{34\beta}h(o).
\tag{5}
$$

**Use of the prior one-step bound.** Factor $K=K_B\otimes K_o$. Both
factors are positive operators with pointwise positive kernels.
For instance $w(uv^{-1})$ is the Euclidean inner product of two unit
quaternions. The exponential power series is a sum of Gram kernels of
tensor powers with nonnegative coefficients. The series converges uniformly
on each finite product, which also proves positivity after integration.
$K_B1=1$ by normalization. On the four-link plaquette $K_BW=r_\beta^4 W$.
A $k(u,\cdot)$ resampling of a link has mean $r_\beta u$. Indeed, the
new link is $gu$, where $g$ has density proportional to $e^{\beta w(g)}$.
Inversion symmetry cancels the imaginary coordinates of its mean. The inverse
link has mean $r_\beta u^{-1}$. The four integrations are independent.
Moreover $\int w e^{\beta w}=\int w\sinh(\beta w)>0$, by the change
$g\mapsto-g$ and $\int w^2=v>0$.

Under Haar on $B$, $1$ and $W/\sqrt v$ are orthonormal. Weighted
Cauchy–Schwarz on these two eigenvectors, and positivity on their
orthogonal complement, give the rank-one estimate of PR 10114 (7),

$$
K_B\ \ge\ c\,|f\rangle\langle f|,\qquad
c=(1+v/r_\beta^4)^{-1}.
\tag{6}
$$

In detail, let $g_0,g_1$ be the coefficients of a test $g$ along $1,W/\sqrt v$.
Then $|\langle f,g\rangle|^2=|-ag_0+\sqrt v\,g_1|^2$ is at most
$(a^2+v/r_\beta^4)(|g_0|^2+r_\beta^4|g_1|^2)$, and $|a|\le1$.
The last parenthesis is at most $\langle g,K_Bg\rangle$. In (4),
apply (6) on $B$ for each Gram feature of $K_o$ and sum. The numerator is at least
$c\langle b_f,K_o b_f\rangle$, where
$b_f(o)=\int f(b)^2H(b,o)\,db\ge(v+a^2)h(o)$.
Since $K_o$ has a nonnegative kernel, this is at least
$c v^2\langle h,K_o h\rangle$. Equation (5) bounds the denominator above
by $e^{68\beta}\langle h,K_o h\rangle$, since the integral of $K_B$ in
both arguments is one. The common factor is strictly positive. Division
gives (3) at $t=1$.

Finally, $T-1$ is the shift by $-1$. Time translation invariance and
symmetry of the covariance of two real observables give
$\gamma_\Lambda(T-1)=\gamma_\Lambda(1)$. Along even cubes $T\to\infty$,
the lower bound in (3) stays positive while $C(W,W)e^{-m(T-1)}$ tends
to zero. Thus the failure also occurs with disjoint plaquettes, within
one traversal of the time circle.

## Obstruction for static annealed bounds

**PROVED.** Fix one of the tori above. For each integer $t\ge0$, allow
any probability space carrying the Wilson field, any extra random variables
and any integrable real output $B_{\Lambda,t}$. The class consists of
all such choices whose last comparison for the named plaquette is
$|\gamma_\Lambda(t)|\le\mathbb E B_{\Lambda,t}$. The field law on each
space must be the specified torus law. This definition permits arbitrary
scales, chessboard estimates and signed matrix products before the last
comparison. Then

$$
\inf_{k\ge0}\mathbb E B_{\Lambda,kT}\ \ge\ \tfrac14 e^{-12\beta}.
$$

This follows by inserting (1) and (2) in the comparison. Thus no member
of this class has $\mathbb E B_{\Lambda,t}\le C e^{-mt}$ for every $t$,
even with $m>0$ and finite $C$ chosen for just this torus. For a family
of tori, equation (3) excludes a common decaying upper bound even along
$t=T-1$. The failed step is passing from the covariance in (T-a) to
section 5's bound using $t$ as the separation. At $kT$ that separation is zero.
The seed implication proposed in row 1967, line 261, encounters the same
problem. For $0<t<T$ the trace in row 700, Lemma T, contains both transfer
powers $R^t$ and $R^{T-t}$. At $t=T-1$ the second power is $R$. A bound
on the cylinder at large positive time cannot remove this one-step term.

## Prior ingredients and the six tests

**CITED.** Rows 834 and 857 treat a slab area-law bound and the
flat-exterior obstruction. Row 845, Theorem AG(d), counts the *least*
number of block steps between supports. Row 1858 studies the annealed
response along the block dynamics. Row 936 gives the cut law and a spectral
obstruction for that cut. Row 1867 uses the flat-exterior test in the
middle band. Row 1949, Theorem GD, controls products of modified
plaquette weights. The band ledger and the SU2 ladder track these
results. [Band ledger, §2](gap-band-ledger-opus.md#2-strong-coupling-side-wilson-weight-fixed-beta-card-units)
and [SU2 ladder](ladders/SU2.md)

Row 859, lines 277 and 621–625, proposes the nonlinear estimate (DIA).
In row 1967, section 6, HESS and SPEC calculate the plaquette Hessian.
ROT, FLOOR and FLOOR-C concern a layer with fixed spatial boundaries.
LAYER assumes the single-site estimate D1. Each could be taken as given
in the all-times argument above. The contradiction already holds for
the exact Wilson covariance. [Row 859](gap-brainstorm-max.md)
and [row 1967, §§5–6](gap-direction-fable.md#5-the-first-lemma-of-the-line-and-its-kill-tests)

Row 1967 gives (k1)–(k6) as tests of a *positive* proof. For the
counterexample the relevant steps can be specified for each test.
[Twin test, §3](gap-purity-crux-card.md#3-the-test-for-new)

| Test | Step tested and outcome |
|---|---|
| (k1) Flat exterior | Freezing the observed slice to the identity fixes $W=1$. The Haar resampling in (2) then ceases to apply. Equation (2) applies to the Wilson integral over that slice. |
| (k2) Coexistence twins | Identity (1) holds for every law on a time torus. If a real slice observable takes values in each of two disjoint intervals with positive probability, its variance at a full period is positive. This test also applies to a single phase. |
| (k3) Four-dimensional U(1) | Use $W=\cos\theta_p$ with weight $e^{\beta\cos\theta_p}$. A half turn gives Haar mean zero and a quarter turn exchanges cosine and sine squares, so the Haar second moment is $1/2$. The six incident plaquettes in (2) give a lower bound $e^{-12\beta}/2$. The return occurs at every coupling in this twin too. |
| (k4) Five dimensions | A link meets two plaquettes in each of four transverse directions. In (2) the density floor becomes $e^{-16\beta}$. Identity (1) still gives a positive return. This uses no value for a transition coupling. |
| (k5) Spin twins | The spatial Wilson link resampled in (2) is absent in the spin model. Equation (1) still holds for any of its slice observables, with the variance under its own law. |
| (k6) Griffiths regions | The link equality in (1) holds on every configuration. Equations (2) and (4) integrate all environments. They require no lower bound on a quenched layer gap. |

**CITED, source conventions.** Ethan Sussman and Levent Alpoge, with Claude
and Codex as authors of their text, give the Wilson measure and gauge action
at outline lines 240–289, the positive one-bond convolution at 2195–2231
(GL3), and the two-cut product at 2834–2860 (AM4). Their distance in the
periodic graph “includes wrapping paths” (947–949). The finite-torus
chessboard estimate is (AM6), lines 2902–2905. Outline lines 588–599 and
31871–31882 distinguish clustering from a positive spectral gap. CA-I
2704–2710 explicitly lists a mass gap among the conclusions outside
Theorem 0. Both source files were read in bounded ranges at `31a47c543775`
using the outline and account indices. Tadeusz Balaban's papers supply
the renormalization group background. The obstruction uses only the finite
Wilson integral.

## Summary

**PROVED.** The stated (M-1) fails for every finite $\beta\ge0$. One
spatial plaquette has positive variance at every full time period. For
$\beta>0$, disjoint plaquettes one step apart across the time boundary
have the strictly positive lower bound (3), uniform in all four periods.

**ARGUED, scope of a repair.** A finite-torus decay statement can use the
time distance $d_T(t)=\min_{j\in\mathbb Z}|t-jT|$, or test
$0\le t\le T/2$. At $t=T-1$ this distance is one. On an infinite time
axis the shift index itself is a distance. The actual `ExpClusters` in
`lean/gapchain/GapChain/Stage0.lean`, lines 208–231, uses measures on
`InfiniteLattice.GaugeField`. Decay in periodic distance at the requested
coupling, nonlinear (DIA), and the infinite-volume mass gap all remain
open here. Both bounds have hand proofs. No proof computation or Lean run
was used. Independent review is pending. The band endpoint change is zero.

RESULT: (M-1) REFUTED as stated. The plaquette covariance returns to its positive variance at every full time period. At one step short of a full period it also has a volume-independent positive lower bound for every positive coupling.
