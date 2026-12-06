# Repo search

Row 1969. Research note at `213be3b24`. The target-specific prior note is
absent. The November 8 digest indexes earlier hard-route and soft-route work.
Rows 1962 and 1963 give two different obstructions. Checks 1965 and 1966
leave their joint hypothesis open. This note tests that hypothesis.

**Result (author's hand proof).** The remaining test is exactly P-AR
for the *bare* Wilson rectangles. On the large cubic tori specified
below, the four hypotheses are jointly feasible precisely when Wilson
passes that test. Whenever feasible, they admit a law that violates
the required block bound. Unconditionally, the law matches Wilson on
all subextensive link sets and obeys full P-GD and P-TG. For a rectangle
of short side $r$, its proved area estimate has power $2r$.
The requested power two remains open for the bare law on the shapes
specified below. This is research text, with no status grant.
PROVED labels a written proof. CITED labels a source. ARGUED and
GUESSED denote weaker claims and supply no proof step here.

- **CITED.** The lead's November 8 search covers main and PRs 10114,
  10133, 10134 and 10141. On PR 10114 at `f76f6c649c`,
  `SOFTHARD.md` 534–547, 584–598 requires a joint return on two
  constrained levels. `LFPRICE.md` 202–237 pays for original faces.
  `RENEW.md` 260–284 treats rough inputs to a soft kernel.
  `TQ55.md` 231–238 identifies the periodic time holonomy.
  PR 10141 at `a2f6a430e2`, `research/ym4d/library/fp1.md` 142–168,
  compares two quadratic minima on a flat fibre. Each solves a
  different problem. [Lead's search](prior/repo-search-2026-11-08.md)
- **CITED.** Row 1955, §6.4 specifies the polar return. Rows 1962/1965
  give a single-orbit counterexample, with a correction for repeated
  windings. Rows 1963/1966 give exact marginal replacement and a coarse
  moment violation. Row 1966, line 123 identifies the conjunction.
  Searches of FINISH, the library, its registry and the Lean tree located
  these results and no other owner for this question. The November 30
  [band notes](gap-band-ledger-opus.md) and [SU(2) ladder](ladders/SU2.md)
  place the Wilson return on the weak side.
  [Row 1962](gap-return-fable.md) · [Check 1965](gap-return-fable-check-astra62.md)
  · [Row 1963](gap-return-astra62.md) · [Check 1966](gap-return-astra62-check-opus.md)
- **CITED.** Row 1145, (17), checked in 1146, already controls all
  temporal holonomies and the error from deleting the gauge projection.
  We use their trace ratio. Row 1955 with check 1961 supplies the shifted
  Gaussian factorization and the time bound in limit states. The strict
  finite-torus estimate (3a) below combines these inputs with a midpoint
  variance bound. [Row 1145](gap-solve2-astra62.md) · [Row 1955](gap-gdt-fable.md)
- **CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as
  authors of their text, define a logarithmic contour mean. Their
  Theorem 2.11 assumes class membership and the next weight in its tube.
  Their CA-I Theorem 4.18 on preparatory boundary terms assumes Tadeusz
  Bałaban's CMP 122a stage theorem and a condition on the profiles.
  These texts concern a different block and a stronger input.
  Their GL3 one-bond character formula also enters row 1145.
  [GL3, 2197–2231](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197)
  · [Gauge projection, 2315–2328](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2315)
  · [Outline 7065–7073](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7065)
  · [QC3, 7976–7987](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7976)
  · [Theorem 2.11, 19435–19443](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L19435)
  · [CA-I 54985–55003](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L54985)

## What matched links already determine

**PROVED.** On the cubic torus of side $N$, a coordinate rectangle
reads at most $4N$ distinct positive links. Each of its four sides
lies on one coordinate line. Repeated visits use the same variables.
Thus equality of joint marginals on $4N$ links gives equality of
the *whole law* of each rectangle holonomy, including arbitrary windings.
With $n=4N^4$, the sets of $4N$ links are subextensive. If a
sequence of tori had rectangles with different laws at arbitrarily
large $N$, their boundary sets would violate the matching requirement.
In particular P-AR holds for a matched law if and only if it holds
for Wilson on that torus. Row 1963 already matches this many links
for all sufficiently large $N$ at fixed coupling. Its rectangle
moments need no perturbation estimate. A temporal source
may use a nonzero vector on every spatial link in every layer.

## Interpolation with prescribed Wilson paths

**PROVED (weaken only which link sets must match).** Fix $s_0>0$,
$c_0\ge0$, finite $y_a,\delta_2\ge0$, and an integer $L\ge2$.
For every sufficiently large $y$ there are $k,d$, with
$y-k\delta_2\ge y_a$, such that the following
holds on every sufficiently large cubic torus of side $N$ divisible
by $2d$. The integer $d$ stays fixed as $N$ grows. A gauge-invariant
law has P-GD, P-TG on all four axes and P-AR even for repeated windings.
It agrees **jointly**, in the original fine link variables, with Wilson
on the entire network of straight edges between nearest sites of
$d\mathbb Z^4$. One can include any fixed tree extension to all sites.
The connected graph then has cycle rank $3(N/d)^4+1$.
On a positive fraction of the coarse $12$-faces the $k$-fold polar
block has cost bounded below almost surely. Even one such face violates
(c) at every $y'\ge y-k\delta_2$.

Here $q(u)=1-\operatorname{Re}u=|1-u|^2/2$ for unit quaternions.
The block is row 1859's polar part of the mean of transported straight
segments, with the ordered comb at each end. The three tests have exactly
the normalization of row 1962, §3.1. P-GD bounds
$\mathbb E\exp(y\sum_p t_pq_p)$ by $\prod_p(1-t_p)^{-2}$ for
every $0\le t_p<1$. P-TG bounds $\mathbb E\exp(y\langle h,K\rangle)$
by $e^{y\|h\|^2/2}$. Here $K$ is the
difference of the two spatial links transported to the first slice,
at each edge and layer of the time window. P-AR bounds
$\mathbb E e^{s yq_C/(RT)}$ by $(1-s)^{-2}$ for every coordinate
rectangle and $0\le s<1$. Clause (c) requires
$\mathbb E\exp(s_0y'\sum_{P\in W}q_P)\le \exp(c_0|W|)$
on each coarse test set $W$ at its assigned label $y'$.
[Definitions](gap-return-fable.md) · [Clause (c), §6.4](gap-gdt-fable.md)
The proof also builds an absolutely continuous rough law when all paths
are free. We will use that version for marginal replacement.

### The field and its paths

Take $k$ so that $\ell=L^k\le\sqrt y<L\ell$. Set $f=1/y$.
Choose a multiple $d$ of $8\ell$, at least $16\ell$.
The choices below allow arbitrarily large $d$.
On each period of length $d$, let $\chi$ equal $+1$ on the first
$4\ell$ sites, $-1$ on the next $4\ell$, and zero elsewhere.
Let $a(0)=0,\ a(t+1)-a(t)=\chi(t)$. The zero period sum makes $a$
periodic. Let $B_2(x)=\exp(I f a(x_1)\chi(x_2))$, for one imaginary
quaternion unit $I$. All other links are one. Only the $12$-curl
is nonzero. It equals $f\chi(x_1)\chi(x_2)$. A segment of $d$ layers
in either active direction has at most $8\ell$ nonzero curls over
each transverse link. This is the signed profile of rows 1962/1965
with a longer zero interval.

Partition each positive coordinate line into segments of $d$ links.
Call a line prescribed if all three transverse coordinates are multiples
of $d$. Draw one fine Wilson field at $y$. On every prescribed
segment use its product $D$ from that *same* draw. On every other
segment draw $D$ independently from normalized Haar, also independently
of Wilson. For a second version use independent Haar on every segment.
Write $B_r$ for the product of the first $r$ background links on a
segment. Set

$$
 A_r=(D B_d^{-1})^{r/d}B_r Z_r,\qquad U_r=A_r^{-1}A_{r+1},
 \qquad 0\le r<d .
$$

Here $A_d=D$, $Z_0=Z_d=1$. The interior $Z_r$ are independent,
with the uniform Haar law on the chord ball of radius $1/d$ about one.
Use a measurable shortest logarithm, choosing any fixed axis at minus
one. Finally apply independent Haar site gauges. In the displayed gauge
the error of every link from its background is at most
$e=(\pi+2)/d$. The root step has chord at most $\pi/d$, and
left and right multiplication by unit quaternions preserve distances.
The two interior perturbations add at most $2/d$.

Each product on a prescribed segment equals the Wilson product.
Starting with identity gauges at its two end vertices, the partial
products determine gauges at its interior vertices which identify the
two fields. Segment interiors in the network are disjoint. Thus the
restrictions lie on the same site-gauge orbit, sample by sample.
Haar averaging gives the full Wilson marginal there, since Wilson is
gauge invariant. The gauges extend successively along any attached
trees, even if their link values have already been drawn. A spanning
tree of the graph after contracting the original network supplies such
an extension. Subdivision and tree attachments preserve cycle rank.
There are $v=(N/d)^4$ vertices and $4v$ edges before subdivision.
This proves the count and the marginal assertion.

### Temporal sources

**PROVED.** Define

$$
 K_* = 16\ell f^2 + 32d e^2 .
$$

On any time segment of $d$ layers, the sum of squared temporal chords
over one spatial link is at most $K_*$, on every axis. Each chord has
length $|1-U_p|$. Replacing the four factors by background links
changes this length by at most $4e$. The background chord is at most
$f$ on at most $8\ell$ levels, and is zero on the others. Squaring
with $(a+b)^2\le2a^2+2b^2$ proves the bound.

First take a time interval starting at a segment boundary and using
each segment at most once. Sources may vanish on any of its layers.
At spatial site $x$, start parallel transport with its independent
Haar anchor gauge. Write $Q_{j,x}$ for this transport at successive
segment boundaries. On a free time line the $Q_{j,x}$ are independent
Haar, including the two ends of the interval. In fact
$Q_{j+1,x}=Q_{j,x}D_{j,x}$ with fresh independent Haar $D_{j,x}$.
This is an open lift of the interval, including when the last boundary
is the periodic copy of the first. There is no constraint on the
product around a free line. Different free lines are independent.
Condition on all spatial links in the displayed gauge, the prescribed
time data, their anchor gauges, and all interior jitters on the time
lines. The stated independence on free lines survives this conditioning.

At offset $r$ on a free time line the transport is

$$
 Q_{j,x}\bigl(Q_{j,x}^{-1}Q_{j+1,x}B_d^{-1}\bigr)^{r/d} B_r Z_r .
$$

Simultaneous left multiplication of the two boundary variables left
multiplies this transport. Its conditional law is Haar.
For each spatial edge $(x,x')$, at least one endpoint has a free time
line. Two neighbouring transverse sites cannot both have all three
coordinates divisible by $d$. In the all-free version both are free.
The framed spatial link is the product of the transport at $x$, the
spatial link and the inverse transport at $x'$. The two endpoint
lines are distinct. It follows that the conditional mean of this
spatial link, as a four-vector, is zero at every layer. The same holds
for its time difference $K_{t,l}$.

Group $\sum_t\langle h_{t,l},K_{t,l}\rangle$ by segment $j$ and
spatial link $l$. Each group is centered and bounded in absolute
value by $K_*^{1/2}(\sum_{t\in j}|h_{t,l}|^2)^{1/2}$.
Use the six matchings from row 1962, Lemma ORB (three directions,
two start parities), and the two parities of the segment index on the
lift. Groups of one of the twelve colors use disjoint independent
free boundary variables. For a centered variable bounded by $a$,
the chord bound for the exponential on $[-a,a]$ gives
$\mathbb E e^{tX}\le\cosh(ta)\le e^{t^2a^2/2}$. The last bound
follows term by term from $(2j)!\ge2^j j!$.
Hölder across the twelve colors and independence within each give

$$
 \mathbb E\exp\!\left(t\sum\langle h,K\rangle\right)
 \le \exp\!\left(12K_* t^2\|h\|_2^2/2\right).
$$

For a window of fewer than $N$ layers, split at the next segment
boundary if the window starts inside a segment. Each of the at most
two parts can be padded with zero sources to use distinct whole
segments. Reanchoring each part preserves its individual expectation.
Indeed the old anchor Haar at each spatial site, multiplied by the
raw transport to the new anchor, is still independent Haar conditional
on the entire raw field. This argument works in either direction for
padding. Cauchy–Schwarz for the two parts at $2t$ now gives variance
proxy $24K_*$. Thus $24yK_*\le1$ proves the full P-TG.

### Constants, rectangles and the blocked face

Put $q_*=1-\cos(L^{-2})>0$. Take $y$ large enough that

$$
 \ell\ge3072,\qquad y-k\delta_2\ge\max(y_a,y/2),\qquad
 s_0(y-k\delta_2)q_*/2>c_0+1 .
$$

These choices work for all sufficiently large $y$, since
$k\le \log(y)/(2\log L)$ and $\ell>\sqrt y/L$.
Take $d\ge6144(\pi+2)^2y$, still a multiple of $8\ell$.
Then $24yK_*\le 384/\ell+768(\pi+2)^2y/d\le1/4$.
This gives spare room in the time estimate.

Every face chord is at most $v=f+4e\le 2/y$.
Thus $yq_p\le 2/y\le1$. For a nonnegative fine profile $t_p<1$,
$y\sum t_pq_p\le\sum t_p\le-2\sum\log(1-t_p)$.
For a rectangle of area $A=RT$, successively remove the $A$
elementary squares of its lifted sheet. Each removed square contributes
one conjugate face factor of chord at most $v$. Products of unit
quaternions obey $|1-uv'|\le|1-u|+|1-v'|$.
Hence $q_C/A\le\min(2/A,Av^2/2)\le v$.
This works with multiplicities. Since $yv\le2$ and
$2s\le-2\log(1-s)$, it proves P-AR for every tested $s$.

Take $W$ to consist of the coarse $12$-faces starting at
$x_1=x_2=0\bmod d$, at all transverse coarse sites. On their
required fine boxes the background curl is constant $f$.
The local constant-curvature formula, row 1962, CC-k, checked in
row 1965, gives final angle $L^{-2}<\ell^2f\le1$ and nonzero means at
every contributing step. The box has side $2\ell$ in the plane
and $\ell$ across it. All marked boxes have identical input links
up to translation, independently of $d,N$.
The finite composition of products, averages and normalization is
continuous at those inputs. Take a common positive chord radius so
that the means stay nonzero and the final cost is at least $q_*/2$.
Increase $d$ in multiples of $8\ell$ until $e$ is below that
radius. This order of choice entails no numerical evaluation.
Gauge covariance preserves the cost. There are

$$
 |W|=(N/d)^2(N/\ell)^2 = w n,\qquad
 n=4N^4,\qquad w=1/(4d^2\ell^2).
$$

The inequality $s_0(y-k\delta_2)q_*/2>c_0+1$ proves the violation,
also at every larger label. Fine plaquettes distinguish this example from Wilson.
Wilson has positive Haar density,
and a fine plaquette has open sets of values with cost above $1/y$.
This identifies precisely where unrestricted matching fails here.

### Density of the rough component

**PROVED.** In the all-free version let $J_0$ be the reciprocal Haar
volume of the chord ball of radius $1/d$. Under independent Haar
links, the partial products $A_1,\ldots,A_d$ are independent Haar.
This follows by successive right multiplication by a fresh Haar link.
In our segment, $A_d=D$ is Haar. Conditional on $D$, the other
partial products have independent densities bounded by $J_0$.
Thus the full segment density is at most $J=J_0^{d-1}$.
Every nonempty marginal on that segment has the same upper bound.
Independence of segments gives an upper density $J^{|S|}$ on any
set $S$ of fine links. Site-gauge averaging preserves this bound.
Call the resulting rough law $\eta$.

The prescribed version is also absolutely continuous at each finite
volume. The joint Wilson density of the prescribed products exists,
since the reference is absolutely continuous and their segments
are edge-disjoint. The conditional partial products again have
densities. Row 1866 proves that the polar block preserves absolute
continuity by a submersion off a Haar-null set. Iteration therefore
defines the block at every required step almost surely. One may also
use the straight segment at a zero mean, as in check 1965.

## All small marginals and the exact cost of the time test

Let $\mu$ be fine Wilson at $y$ on the same torus.
Use the all-free law $\eta$ above. Define

$$
 g=s_0(y-k\delta_2)q_*/2-c_0>1,\qquad b=gw>0,\qquad
 \tau=\exp(-bn/4).
$$

**CITED and applied.** Row 1963, (1)–(6), checked in row 1966, constructs
a gauge-invariant probability $\sigma$ with exactly the $\mu$
marginals on every set of at most $m=\lfloor\alpha n\rfloor$ links.
Here $\alpha>0$ is fixed before $N$. The construction gives

$$
 \sigma=\mu-\epsilon P+\epsilon\eta,\qquad
 \epsilon|P|\le\tau\mu,\qquad
 \epsilon=\tau/C_{n,m}\ge e^{-bn/2}.
$$

In detail, Wilson conditional densities on $A$ are bounded below
by $K^{-|A|}$, $K=e^{12y}$, since at most $6|A|$ plaquettes
change and each costs at most two. Our $J^{|A|}$ bound supplies
the other input. The signed replacement $P$ of row 1963, (2),
has mass one and the $\eta$ marginals on all these sets.
Its variation is bounded by $C_{n,m}\mu$. Using row 1963, (3), take

$$
 x=\min(1/2,b/[8(1+JK)]),\qquad
 \alpha=\min(1/2,b/[8\log(1/x)]) .
$$

Then $\log C_{n,m}\le m\log(1/x)+n(1+JK)x\le bn/4$.
All terms can be averaged over site gauges. The resulting estimates
and matched marginals are unchanged. In particular $\sigma$ is
absolutely continuous, dominates $(1-\tau)\mu+\epsilon\eta$,
and has TV distance at most $\tau$ from Wilson.
Since $\eta$ is supported on $yq_p\le1$, row 1963's stability
estimate (6) applies once $\tau\le\tau_y$ in that row. It gives
P-GD, even with exponent $3/2$. The lower bound from $\eta$ gives

$$
 \log \mathbb E_\sigma
 \exp\!\left(s_0(y-k\delta_2)\sum_{P\in W}q((B_L^kU)_P)\right)
   \ \ge\ c_0|W|+bn/2 .                                      \tag{1}
$$

These uses of marginal replacement are from row 1963. The new input
is a rough component satisfying the *full* time test with spare room.

For a gauge-invariant law $\lambda$ define two numbers. Let $T(\lambda)$
be the supremum, over the specified axes, windows and nonzero profiles,
of

$$
 \frac{\mathbb E_\lambda \exp(y\langle h,K\rangle)-1}
      {\exp(y\|h\|_2^2/2)-1}.
$$

Let $A(\lambda)$ be the supremum, over rectangles and $0<s<1$, of
$(\mathbb E_\lambda e^{s yq_C/(RT)}-1)/((1-s)^{-2}-1)$.
The respective test holds exactly when its number is at most one.

**PROVED.** The law $\sigma$ satisfies, for all sufficiently large $N$,

$$
 A(\sigma)=A(\mu),\qquad
 (1-\tau)T(\mu)\le T(\sigma)\le(1+\tau)T(\mu)+\epsilon/4.       \tag{2}
$$

The first identity uses $4N\le m$. For the second, the sign gauge
on the anchor slice given by spatial parity changes every $K$ to
$-K$. Even periods and the nearest-neighbour spatial edges suffice.
Thus each time-test numerator integrates the *nonnegative* function
$\cosh(y\langle h,K\rangle)-1$. Apply the two measure bounds to this
function. The component $\eta$ has $T(\eta)\le1/4$, since
$e^{u/4}-1\le(e^u-1)/4$ for $u\ge0$. This proves (2), also
for arbitrarily small sources. Exact link matching by itself also
matches the whole framed law on windows of $o(N)$ layers, since
all spatial and temporal links read there number $O((T+1)N^3)$
for a window of $T$ layers.

Equations (1) and (2) leave two tests on the finite Wilson law.
The next argument proves the required reserve for $T(\mu)$.

## The time reserve on the bare Wilson torus

**PROVED.** At every fixed $y>0$, all sufficiently large even cubic
tori have

$$
 T(\mu)\le1-\gamma_N/8,\qquad
 V_y=1+1/(4y),\qquad
 \gamma_N=\frac{\min(1,\,2/(3y))}{(8V_y+2)N^4}.              \tag{3a}
$$

The estimate covers every spatial source and every window shorter
than the period. Its reserve exceeds $2\tau$ for large $N$.

**CITED.** Use the exact trace ratio of row 1145, (16)–(17), checked
in row 1146. For the temporal-gauge transfer $T_0$ and spatial gauge
projection $\Pi$, put $D_0=\operatorname{Tr}T_0^N$ and
$Z=\operatorname{Tr}(\Pi T_0^N)$. Then

$$
 1\le D_0/Z\le e^{\xi_N},\qquad
 \xi_N=N^3\log\!\left(1+\sum_{j\ge2} j^2
                  e^{-(j-1)N/[7(1+6y)]}\right).
$$

The trace ratio is the density at identity of the full vector of temporal
holonomies. Row 1145 bounds its nonconstant Fourier modes by conditional
single-link integration. For fixed $y$, $\xi_N$ tends to zero faster
than every inverse power of $N$. Factor out the first exponential
and dominate the remaining series by $\sum_{j\ge2}j^2 e^{-(j-2)}$
once $N/[7(1+6y)]\ge1$.
[Row 1145, §5](gap-solve2-astra62.md) · [Check 1146, (17)](gap-solve2-check-opus.md)

**The strict estimate on a source layer.** Row 1955 factors its shifted
kernel as $T_h=F^*S_hF$, where $S_h$ translates the Euclidean
midpoint variables by $h$. The positive half kernel has factors
$\exp(-y|\psi_l-\phi_l|^2)$, with one half spatial weight and the
normalizing scalar. Put $X=FF^*$. The nonzero singular values of
$T_h$ equal those of $X^{1/2}S_hX^{1/2}$ by the polar decomposition
of $F$. Write $\|\,\cdot\,\|_p$ for the Schatten norm. We need

$$
 \|T_h\|_N^N
 \le \|X^{N/4}S_h X^{N/4}\|_2^2
 =\operatorname{Tr}\!\left(X^{N/2}S_h^*X^{N/2}S_h\right).     \tag{3b}
$$

Here is the interpolation argument. On the strip $0\le\Re z\le1$
use $G(z)=X^{Nz/4}S_h X^{Nz/4}$, initially on finite spectral
truncations of $X$ on its support. The operator norm on the left
edge is at most one. The Hilbert–Schmidt norm on the right edge is
bounded by the middle norm in (3b) before squaring, with the same
truncation. To see the interpolation explicitly, set $\theta=2/N$
and $p'=N/(N-1)$. For a dual test with singular values $a_i>0$
and $\sum a_i^{p'}=1$, use its two fixed singular bases and replace
$a_i$ by $a_i^{p'(1-z/2)}$ in the trace pairing. At $\theta$
this restores $a_i$. On the two boundaries the test has, respectively,
trace norm and Hilbert–Schmidt norm one. The scalar three-lines
inequality gives the right-edge bound to power $2/N$.
It follows by dividing by the exponential interpolant of the two
boundary bounds and applying the maximum modulus principle on growing
rectangles with a factor $e^{\varepsilon(z^2-1)}$, then letting
$\varepsilon\downarrow0$. Supremizing the test gives (3b).
Since $X$ is positive trace class, its truncated powers on each
side of (3b) converge in the corresponding
Schatten ideals by summing their eigenvalue tails.

Put $Y=X^{N/2}$. Since $N$ is even, its integral kernel is real
and nonnegative. The density $Y(v,w)^2/D_0$ integrates to one.
Dividing the trace in (3b) by $D_0$ gives the affinity
$\int\sqrt{P P_h}$ of this density $P$ and its joint translate
by $(h,h)$. Its first marginal is $X^N(v,v)/D_0$.
In the positive integral for this unprojected cyclic kernel, condition
on the adjacent spatial slice variables $\phi,\phi'$.
The midpoint coordinate $v_l$ is Gaussian with mean
$(\phi_l+\phi'_l)/2$ and component variance $1/(4y)$,
by the two half kernels. In any fixed unit direction its unconditional
variance is therefore at most $V_y$. This bound is independent
of the other links and of the volume.

Choose $l$ maximizing $r=|h_l|$. For $r>0$, the scalar component
in the direction $h_l/r$ has its mean shifted by $r$ under $P_h$.
Subtract the midpoint of the two scalar means. Write $P-P_h$ as
$(\sqrt P-\sqrt {P_h})(\sqrt P+\sqrt {P_h})$ and apply Schwarz.
The first squared norm is $2(1-\int\sqrt{P P_h})$.
The other squared norm, weighted by the centered component squared,
is at most $4V_y+r^2$. Hence

$$
 \int\sqrt{P P_h}
 \le 1-\frac{r^2}{8V_y+2r^2}
 \le \exp\!\left(-\frac{\min(r^2,1)}{8V_y+2}\right).          \tag{3c}
$$

The last inequality includes $r=0$. A nonzero source moves a
midpoint with bounded variance. This is where the strict reserve enters.

**All layers.** Set unused sources to zero and put
$u=y\sum_t\|h_t\|_2^2/2$. Successive temporal gauge fixing leaves
one projection on the unused seam, giving
$e^{-u}\mathbb E_\mu e^{y\langle h,K\rangle} = Z^{-1}\operatorname{Tr}(\Pi\prod_t T_{h_t})$.
Indeed, change the spatial variables on successive slices by the
temporal transports from the anchor. Haar measure is preserved.
Only the final product around each time line remains on the closing
layer. Integrating those products gives $\Pi$. The anchor stays
fixed, so this also works for the frame-dependent sources.
Since $\Pi$ is a contraction, trace Hölder bounds the numerator
by $\prod_t\|T_{h_t}\|_N$.
For completeness, for a finite product the products of the first $j$
singular values of the product are bounded by the products of the first
$j$ for each factor, by taking the norm of the $j$-th exterior power.
For the logarithms this is weak majorization. It bounds each sum
of positive parts above a threshold, since that sum is the maximum of
the partial sums minus $j$ times the threshold. Integrating this
bound against $e^t\,dt$ gives the bound for sums of singular values,
using $\int_{-\infty}^a(a-t)e^t dt=e^a$. Scalar Hölder then gives
the trace norm estimate. Truncation gives it for the Schatten factors
here. This argument also gives the ideal product bounds used in (3b).

Use (3b)–(3c) at every layer. There are $3N^3$ spatial links.
Consequently $\sum_t\min(\max_l|h_{t,l}|^2,1)\ge \min(2u/(3yN^3),1)$. We obtain

$$
 e^{-u}\mathbb E_\mu e^{y\langle h,K\rangle}
       \le \exp\{\xi_N-\gamma_N\min(u,1)\}.                  \tag{3d}
$$

Choose $N$ large enough that $\xi_N\le\gamma_N^2/32$.
For $u\ge u_*=\gamma_N/16$, the exponent in (3d) is at most
$-\gamma_N\min(u,1)/2$. The time-test ratio is then at most
$1-\gamma_N/4$, using $1-e^{-v}\ge v/2$ for $0\le v\le1$
and $1-e^{-u}\le\min(u,1)$. For $0<u<u_*$, rescale the same
profile to $u_*$. Parity and the even power series give
$\cosh(\sqrt{u/u_*}\,z)-1\le (u/u_*)(\cosh z-1)$.
The ratio is at most
$(1-\gamma_N/4)(e^{u_*}-1)/u_*\le (1-\gamma_N/4)(1+2u_*)\le1-\gamma_N/8$.
Here $u_*\le1/2$ and $e^v\le1+2v$ on that interval.
This proves (3a).

**Consequence for the exact conjunction.** On every sufficiently large
compatible torus above, $\sigma$ has P-GD, P-TG and all the exact
Wilson marginals. A law satisfying the four properties with the
stated matching through $m$ exists on that torus **if and only if**
Wilson satisfies P-AR there. Whenever it exists, $\sigma$ itself
is such a law and violates (c). The forward implication needs only
matching through $4N$. The reverse uses (1), (2) and (3a).

## The rectangle bound and the exact selection probability

**PROVED (weaken only P-AR).** Fix all five proposed return constants.
For every sufficiently large $y$, the law $\sigma$ above satisfies
the full P-GD and P-TG at $y$. It has the exact Wilson joint marginal
on every set of at most $\lfloor\alpha n\rfloor$ links, is within
$e^{-bn/4}$ in TV of Wilson, and violates the block bound (1).
Its full rectangle laws agree with Wilson. For *all* rectangles it has
the unconditional bound

$$
 \mathbb E_\sigma e^{s yq_C/(RT)}
       \le (1-s)^{-2\min(R,T)}\qquad (0\le s<1).              \tag{4}
$$

The requested power two already holds when $\min(R,T)=1$ or $RT\ge y$.

To prove (4), take $r=\min(R,T)$ and $t=\max(R,T)$ as time length.
If $rt\ge y$, then $yq_C/(rt)\le2$ pointwise. Otherwise $t<N$
on the tori considered, taking $N>y$. The two spatial sides are
products of $r$ links in the same temporal frame. Telescope their
difference and apply Schwarz to the $r$ terms. With
$\Delta_j=\sum_{a<t} K_{a,j}$ this gives $2q_C\le r\sum_j|\Delta_j|^2$.
The spatial links are distinct in this case. Apply P-TG with a constant
source along each of these $r$ time strips. This yields
$\mathbb E_\sigma e^{\langle v,\Delta\rangle} \le e^{t\|v\|^2/(2y)}$ for every $v\in\mathbb R^{4r}$.
Integrate $v$ against independent centered Gaussian components of
variance $sy/t$. Completing the scalar Gaussian squares gives
$\mathbb E_\sigma e^{s y\sum_j|\Delta_j|^2/(2t)} \le(1-s)^{-2r}$, as claimed. This is the quadratic-source argument
of row 1955, (TG1)–(TG3), here on the finite torus for these laws.

**PROVED (weaken only unconditional marginal matching, optimally for
the following requirement).** Require the exact Wilson marginals on
*one common event* of probability $p$. Keep all three fine estimates
at their original constants without conditioning. On these tori the
largest possible $p$, even among laws with the coarse violation, is

$$
 p_*=\frac{1}{\max(1,A(\mu))}.                                \tag{5}
$$

The supremum in $A(\mu)$ only needs Wilson rectangles with
$2\le\min(R,T)$ and $RT<y$ when checking for an excess over one.
In particular $p_*\ge \min\{1,2/(e^{y/2}-1)\}>0$, independent of volume.

For necessity, condition on the common event. For every rectangle,
the nonnegative function $e^{s yq_C/(RT)}-1$ then has the Wilson
expectation since $4N\le m$. Its unconditional expectation is at
least $p$ times that value. P-AR requires $pA(\mu)\le1$.
For attainment let $\nu=p_*\sigma+(1-p_*)\lambda_0^{\rm flat}$,
where $\lambda_0^{\rm flat}$ is the site-gauge orbit of the identity
field. All its chords and rectangle costs vanish. The three estimates
for $\nu$ follow from convexity for P-GD and P-TG, and from
$A(\nu)=p_*A(\mu)$ for P-AR. Fix any fine plaquette $p_0$.
The event $q(U_{p_0})>0$ selects $\sigma$ almost surely. Its
complement has probability $1-p_*$, since $\sigma$ is absolutely
continuous and the Haar zero set is null by integrating one face link.
This one plaquette works for every queried set, including sets that
contain its links. For the volume-free bound on $p_*$, an unresolved
rectangle has area at least four. Convexity on $0\le s\le1$ bounds
its numerator by $s(e^{y/2}-1)$ and the denominator is at least $2s$.
Multiplication of (1) by $p_*$ at the level of the moment costs
only $-\log p_*$. The extensive excess in (1) survives.

**Volume convention.** The prescribed network theorem used $2d\mid N$.
For the all-free $\eta,\sigma,\nu$, (1)–(5) hold on *every* sufficiently
large even cubic torus supporting this depth, that is, $\ell\mid N$.
Here are the adjustments to their constants. On each axis use
$\lfloor N/d\rfloor$ segments, all of length $d$ except the last,
of length in $[d,2d)$. All starts are multiples of $\ell$.
Restart the two signed profiles at each segment start. Each primitive
returns to zero there. The square at each pair of active-axis starts
still sees exactly the same background. Interpolate using each
segment's own length and keep the jitter radius $1/d$. The link
error stays at most $e$. In $K_*$ replace $32d e^2$ by $64d e^2$.
Choose $d\ge12288(\pi+2)^2y$. The coloring uses segment parity
on the open lift and the same split of a window. No parity constraint
on the number of segments enters. Use $J=J_0^{2d}$ and
$w=1/(16d^2\ell^2)$, since $\lfloor N/d\rfloor\ge N/(2d)$.
Then $|W|\ge wn$ replaces equality. Choose $b,\tau,\alpha$ as
before with these constants. All the estimates use this lower bound.

**Consequence for (b).** If a returning $H_y$ admits $\sigma$,
then $k$ applications of (b) give labels $y_j\ge y-j\delta_2$.
Every predecessor is above the floor by the choice of $k$.
Clause (c) at $j=k$ contradicts (1), since the costs are nonnegative.
Thus on each of these tori either a bare rectangular Wilson marginal
already forbids the four hypotheses, or their conjunction contains
a law that cannot be admitted. The argument leaves the Wilson orbit
itself open. Rows 1962/1965 also explain the cost of the strip
estimate. Their larger-flux example with $y=\ell^3/12$ has both
P-GD and P-TG and an $\ell$-square of cost $1-\cos1$.
Its area-normalized cost grows as $\ell(1-\cos1)/12$.

## Summary

- **PROVED, author only.** On the indicated large cubic tori, exact
  matching of subextensive Wilson marginals, fine diagonal domination
  and the full temporal domination at the *same* $y$ allow a coarse
  exponential excess of at least $bn/2$ in its logarithm. The time
  reserve (3a) is a finite-torus bound for the interacting Wilson law.
- **PROVED, author only.** Feasibility of the four hypotheses there
  is equivalent to bare Wilson P-AR. Whenever they are feasible, they
  admit the counterexample (1). Without assuming P-AR, (4) weakens
  just its power. Alternatively (5) keeps P-AR exact and gives the
  best probability for recovering *all* Wilson marginals on one event.
  The network construction keeps the three tests exact and matches
  Wilson unconditionally on an extensive connected graph with cycles.
- **OPEN.** The unresolved shapes have both sides at least two and
  area below $y$. The available time estimate controls a sum of
  squared strip differences. The rectangle needs their transported
  sum. The factor $r$ in (4) enters at this step. Exact marginal
  matching makes the bare rectangle law compulsory. No unconditional
  example with all four exact properties, or additive return for
  Wilson itself, is established here. No band endpoint moves.

All new proof steps are written mathematical arguments. No numerical
run, certificate, compiled evaluator or Lean axiom enters them. They
have not received a separate proof check. The background block formula,
marginal replacement and Wilson transfer inputs have the specific
prior checks cited above.

RESULT: PROVED a counterexample with full P-GD, full finite-torus P-TG and exact Wilson marginals on every subextensive link set, weakening only P-AR to (4). The four exact hypotheses admit a counterexample whenever they are jointly feasible on the stated tori. Their feasibility is exactly the bare Wilson rectangle test. Formula (5) is the sharp probability for conditional Wilson matching. Bare P-AR and the Wilson additive return remain open.
