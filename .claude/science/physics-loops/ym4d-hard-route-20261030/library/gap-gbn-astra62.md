## Repo search

Row 2009, Mac mini Codex research at `339f61948`. The target-specific
prior file is absent. The lead's November 8 search
covers main and PRs 10114, 10133, 10134 and 10141. It concerns earlier RG
obligations. Row 2008 records a later search of those refs for the invariant
bridge. Its closest exact hits are in this lane. I checked PR 10114,
`MASS_GAP_LOCAL_BLOCK_ASTRA.md` 145–166 (a *lower* bound for one
one-step correlation) and `MASS_GAP_CONSTRUCTION_ASTRA.md` 170–215 (a
cylinder rate that deteriorates with spatial volume). On main at
`8b11ae2bb`, `research/mass-gap/library/gap-skeleton-max.md` 190–196
asks for a ground-state log-Sobolev estimate at fixed physical size.
[Lead's search](prior/repo-search-2026-11-08.md)

**CITED.** Row 2005 defines the invariant bridge and its two constants.
Check 2007 corrects the free-end induction to $\limsup_n\kappa_n\le q_-$.
Check 1993 §10 extends the *frame* criterion to simultaneous torus limits.
Rows 1994, 1999 and 2002 treat linear sources in a fixed field. Row 2008
tests selected end pairs and functions. FINISH assigns the uniform
analytic question here and row 2010 the numerical scan. A target search
in `library/open-registry.md` gave no competing row. I found no G-BN
estimate in `lean/`. Its nearest files, `haar/Haar.lean` and
`gapchain/GapChain/Transfer.lean`, concern Haar algebra and integral
kernels. [Row 2005](gap-crux-after-bn-fable.md) ·
[Check 2007](gap-crux-after-bn-check-astra62.md) ·
[Check 1993](gap-ec-fable-check-astra62.md) · [Guide 2008](gap-gbn-guide-astra62.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of their text, give the one-link convolution, temporal-link Haar
projection and common-frame stack law in the outline at `31a47c543775`,
2197–2231, 2315–2335 and 2456–2498 (GL3, GL8, GL13–14).
I checked the neighbouring rows in chunk 02 and the obligations index.
CA-I 47616–47634, indexed in 4.12–4.19, uses Tadeusz Balaban's
trivial-background positivity estimate for a constrained quadratic form.
The present law has arbitrary end orbits and a Wilson weight on the entire
slice. [Outline index](sa-index/README.md) · [CA-I index](sa-index/ca-4.12-4.19/README.md)

**CITED.** The four-edge minimum and the Haar plaquette eigenvalue used
in §4 are on file in rows 1132 and 1205, with the period-four correction
in 1206. Row 1985 packs plaquette reads to bound information between
two time slices. Section 3 packs derivatives of conditional means in
the metric of the bridge. [Row 1205 §2.3](gap-agy-solve-argon.md) ·
[Check 1206, Step 3](gap-agy-argon-check-opus.md) · [Row 1985](gap-m1r-astra62.md)

## Result and notation

The base bound follows from the bridge bound. The bridge bound alone
would also give the requested decay in every periodic-torus Gibbs limit
with infinite time. Its uniform verification above $1011/1000$ is open.
Equations (4) and (13) exclude two classes of upper bounds at the
requested coupling. Equation (8) gives the first nonzero term in the
actual operator norm.

Use $M=SU(2)^E$, with one positive orientation per edge, normalized
product Haar $\sigma$ and the product unit-round metric. Write
$F_P(w)=\operatorname{Re}w_P$ for the real part of a plaquette holonomy and
$S=\sum_P F_P$, with each plaquette counted once. Unit quaternions
have the Euclidean scalar product, summed over edges in $\langle x,w\rangle$.
The vertex group acts by $x_{zz'}^h=h_z x_{zz'}h_{z'}^{-1}$. With
normalized vertex Haar $dh$, the weights and bridge are
\[
 V(w)=e^{\beta S(w)},\qquad k(x,w)=\Phi_x(w)=\int e^{\beta\langle x^h,w\rangle}dh,
 \qquad \bar\nu_{xy}(dw)\propto V(w)k(x,w)k(y,w)d\sigma(w).
\]
Changing gauge variables shows that $k$ is symmetric and invariant in
each argument. Write $H_f(x,y)=\bar\nu_{xy}f$. Differentiating the
normalized integral gives $\nabla_x H_f=\operatorname{Cov}_{\bar\nu_{xy}}
(f,\nabla_x\log k(x,\cdot))$. On one torus $a=\bar a_G$ is the supremum
of its norm over end pairs and smooth invariant $f$ of unit bridge
gradient energy.

## 1. The free base follows from the bridge bound

**PROVED.** At each fixed torus, for $a<1$,
\[
                     b_G\le \frac{a}{1-a}.                         \tag{1}
\]
In particular any common $a\le A<1/2$ gives a common
$b_G\le A/(1-A)<1<\kappa_+(A)$ for $0<A<1/2$. One may enlarge
a zero bound to any positive $A<1/2$.

Let $Q(x,dw)\propto V(w)k(x,w)\,d\sigma(w)$ and
$m_{\beta x}(dw)\propto V(w)e^{\beta\langle x,w\rangle}d\sigma(w)$.
For an invariant $f$, averaging $w$ over vertex gauges gives
$Qf=m_{\beta x}f$ and the same identity for $|\nabla f|^2$.
Consequently $b_G$ is the supremum of $|\nabla Qf(x)|$ under the
constraint $Q|\nabla f|^2(x)=1$, by the free base definition in
row 2005. Attach an extra slice with **no spatial action**
by the Markov kernel $R(w,dy)=k(w,y)d\sigma(y)/c$. The normalizer $c$
is constant. Indeed, before the gauge average, each link integral is
$\int_{S^3}e^{\beta\operatorname{Re}u}\,du$, independent of its pin.
For invariant $h$, $Rh(w)=E h((w_e U_e)_e)$, where the $U_e$ are
independent with density proportional to $e^{\beta\operatorname{Re}u}$.
This follows by removing the gauge in the integral and translating each
link. The map $w\mapsto(w_e U_e)_e$ is an isometry. Differentiation and
Cauchy–Schwarz therefore give $|\nabla Rh|^2\le R|\nabla h|^2$.
The kernel also preserves invariance.

Under $Q(x,dw)R(w,dy)$, the conditional law of $w$ given $y$ is
$\bar\nu_{xy}$. Thus $Q f(x)=\int H_f(x,y)(QR)(x,dy)$.
At $x=x_0$, differentiating the
explicit argument of $H_f$ costs at most
$a(Q|\nabla f|^2)^{1/2}$. For the derivative of $QR$, freeze
$h(y)=H_f(x_0,y)$. It is invariant. By the definition of $b_G$ and
the estimate for $R$, this term is at most
$b_G(QR|\nabla h|^2)^{1/2}$. Symmetry gives the same bridge bound for
the second argument, so $QR|\nabla h|^2\le a^2 Q|\nabla f|^2$ at $x_0$.
All integrals are smooth on finite compact products with positive
normalizers. Taking the supremum gives $b_G\le a+a b_G$. The fixed-volume
constant $b_G$ is finite (check 2007 §1), so division gives (1).
Only the finiteness step uses a volume-dependent constant.

## 2. Orbit pins give the every-limit implication

**PROVED, conditional on (a).** Suppose $a\le A<1/2$ for all rectangular
three-tori with even periods at least $n_0$. Take $0<A<1/2$ and put
$q=2A/(1+\sqrt{1-4A^2})$. Then $0<q<1$ and $A/(1-Aq)=q$.
For every Gibbs state obtained as a limit of the periodic Wilson tori
with time period tending to infinity, and bounded gauge-invariant local
slice tests $F,G$,
\[
 |\operatorname{Cov}(F,G\circ\tau_t)|\le
       \|F\|_\infty\|G\|_\infty q^{|t|}.                          \tag{2}
\]
The spatial periods may grow at unrelated rates. The proof below uses
isotropy when it changes the slicing axis.

**Pin recursion.** Cut out a slab with spatial configurations $x,z$ on
its two boundary slices. Keep all longitudinal links between them inside
the slab. Integrating those links independently, one whole layer at a
time, gives $k$ on each adjacent pair. Each interior slice has the weight
$V$. Spatial weights on the pins cancel in conditional means. Thus the
pinned law for $n$ intervening slices is proportional to
\[
    \prod_{j=1}^{n} V(w_j)d\sigma(w_j)
    \prod_{j=0}^{n} k(w_j,w_{j+1}),\qquad w_0=x,\quad w_{n+1}=z.
\]
The end configurations can be specified in any frames. For invariant
reads their orbit pins suffice. Write $Q_n^z$ for the transition from
$x$ to $w_1$. At $n=1$ its response constant is at most $A$, for every
$z$. For $n\ge2$, given $x,w_2$, the first slice has law $\bar\nu_{xw_2}$.
At fixed $z$ the two-step marginal of $w_2$ is $Q_n^zQ_{n-1}^z$.
Both kernels map invariant functions to invariant functions. Differentiate
$Q_n^z f$ by freezing one argument of $H_f(x,w_2)$ at a time as in
§1. Cauchy–Schwarz and the conditional law for $|\nabla f|^2$ give
$d_n\le A+A d_n d_{n-1}$ for the best gradient-to-mean-energy constants
at fixed torus and pin. At fixed $n$ the first-slice density has positive
minimum and bounded derivative on the compact product. Comparison to
the product round Poincaré inequality bounds the centered test, so each
$d_n$ is finite. Since $d_1\le A\le q$,
induction gives $d_n\le q$ for every $n,z$. Reversing the product gives
the same bound from the right. This proof supplies the pinned base.

**A local read across several slices.** After a change of slicing axis
even a plaquette can involve longitudinal links. GL13 gives invariance
under a *common* gauge in temporal gauge. The pinned transition estimate
acts on a function invariant in its one input slice. To obtain such a
function, keep the original longitudinal links throughout the support of
the read $H$. Take a full cut $u$ one slice before its support. With the
far pin $z$ fixed, integrate everything from the cut to that pin to form
$h_z(u)=E[H\mid u,z]$. A vertex gauge change at the cut, absorbed in
the integration variables, makes $h_z$ invariant in $u$. Only the first
crossing layer depends on $u$ after the constant pin weight cancels.
Each hopping quaternion is unit, so Cauchy–Schwarz bounds the unintegrated
logarithmic derivative in a unit direction by $\beta\sqrt{|E|}$.
The read has no link at the cut. Differentiation of numerator and
denominator gives
\[
              \|\nabla h_z\|_\infty
                  \le 2\beta\sqrt{|E|}\,\|H\|_\infty .
\]
This also works for bounded Borel reads since the integration domain is
fixed, the differentiated weight is smooth and bounded at fixed volume,
and $H$ is independent of $u$. All interior spatial factors stay in
the conditional expectation. If the cut is $d$
transitions from $x$, the preceding $d$ pinned transitions act on the
single invariant function $h_z$. They multiply this sup-gradient bound
by at most $q^d$. Reverse the construction for $z$. If both cut
distances are at least $d$, the oscillation of the slab mean over all
pin pairs is at most
\[
                 4\pi\beta |E|\,\|H\|_\infty q^d.                 \tag{3}
\]
Indeed the diameter of $M$ is at most $\pi\sqrt{|E|}$, by joining each
pair of link values along a round geodesic. This polynomial volume
cost suffices in the next comparison.

**Arbitrary aspect ratios.** Use the same geometric shortening as check
1993 §10. Any two periodic volumes with the same transverse periods
and a common embedded open slab about $H$ mix the same slab mean over
their pin pairs. The same holds in the axial cylinder, by the fixed
transverse-volume transfer limit, or by taking the periodic axial
length to infinity in this comparison. For continuous $H$, (3) bounds
their difference. Fix the support first. Write $T$ for the original
time period. While a spatial length exceeds $2T$, choose a longest one
$L$ and replace it by $2\lfloor L/4\rfloor$. The new length is even,
lies between $T$ and $L/2$, and is at least $L/2-1$. Each
transverse period is at most $L$, so $|E|\le3L^3$. For large $T$ the
fixed width of $H$, two cut buffers and $2\lfloor L/8\rfloor$ fit
in the shorter length with room for the exterior. Thus both boxes
contain a common slab with both cuts at least $\lfloor L/8\rfloor$
from their respective pins. Each integer $L$ occurs at most three times
since each spatial length decreases when chosen. The sum of (3) over
the changes is bounded by a constant times
$\sum_{L>2T}L^3q^{\lfloor L/8\rfloor}$, which tends to zero.
All spatial lengths now are at most $2T$. Compare in the time direction
with their cylinder using cuts at distance $\lfloor T/4\rfloor$.
The error is at most a constant times $T^3 q^{\lfloor T/4\rfloor}$.

For each fixed $t$, apply these comparisons on the same boxes to
$F,G\circ\tau_t$ and their product. Row 2005, check 2007 and (1)
give (2) on each cylinder by the stationary spectral estimate. Weak
convergence now gives (2) for continuous local tests in every indicated
limit. For bounded Borel tests on a fixed support use bounded continuous
approximants in $L^2$ of the limiting marginal. Regularity of finite
Borel measures on compact metric spaces gives approximation of indicators
by continuous cutoffs, then of bounded functions by simple functions.
Clipping preserves the sup bound. Average the approximants over vertex
gauges. Jensen's inequality and invariance of the marginal preserve
convergence. Time stationarity and Cauchy–Schwarz pass each covariance
to the limit. Interchange the two tests for negative $t$. The comparison
is for each fixed separation before the volume limit. A common
finite-period covariance bound at all separations is a separate question.

## 3. Many plaquettes respond in the exact bridge

**PROVED.** Fix any $\beta>0$, every end $y$, and any rectangular torus
with even periods at least four. Let $N$ be its number of vertices.
Take the real Hilbert space of smooth invariant tests modulo constants,
completed in the norm $(\bar\nu_{xy}|\nabla f|^2)^{1/2}$. Let
\[
   D_{xy} f=\nabla_x H_f(x,y),\qquad
   r=\frac{\int q_0 e^{\beta q_0}\,d\sigma_1(q)}
           {\int e^{\beta q_0}\,d\sigma_1(q)},\quad q_0=\operatorname{Re}q .
\]
Here $\sigma_1$ is Haar on one link. Pairing $q$ with $-q$ gives
$0<r<1$. The operator is bounded at fixed volume by the same compact
density comparison as in §2. Its operator norm is the constant sought
at this end pair. Write $\|D\|_{S_p}=(\sum_i s_i(D)^p)^{1/p}$ for the
unnormalized Schatten norm of its singular values. The codomain has
dimension $3|E|$.

Define positive constants
\[
   v_\beta=e^{-10\beta}/4,\qquad
   K_\beta=2\pi^2 e^{8\beta},\qquad
   d_\beta=r^8 v_\beta^2/K_\beta.
\]
For each $y$ there is a common $x$ such that, **simultaneously** for
$1\le p<\infty$,
\[
             \|D_{xy}\|_{S_p}
                \ \ge\ \frac{d_\beta}{4\beta}(N/4)^{1/p}.
                                                                    \tag{4}
\]
The argument also gives $\sup_x\|D_{xy}\|_{\rm op}\ge\sqrt{d_\beta}/2$.
These bounds concern the actual two-pin law with the full Wilson spatial
action. Small constants suffice for (4).

**Draw one end last.** Give $w$ the probability measure proportional to
$V(w)k(y,w)d\sigma(w)$. Then draw $x_e=w_e U_e$ independently given
$w$, with the noise of §1. Do this in one common frame. The density of
$x$ given $w$ is proportional to $e^{\beta\langle x,w\rangle}$.
For invariant $f$, the conditional mean $E[f(w)\mid x]$ is precisely
$H_f(x,y)$. Indeed the prior for $w$ is invariant. Averaging the one
linear hopping weight over its gauges gives $k(x,w)$ in both integrals.
The identity holds for every $x$ by its positive smooth density. The law
of the random end in this proof is used only to locate an end in the
supremum.

Take one elementary plaquette $P$, its four links $B$, and
$F_P(w)=\operatorname{Re}w_P$. Conditional on $w,x_{B^c}$,
\[
                       E[F_P(x)\mid w,x_{B^c}]=r^4 F_P(w).          \tag{5}
\]
Each noisy link has quaternion mean $r w_e$. Conjugation gives the
corresponding inverse-link mean. The four distinct noises are
independent and quaternion multiplication is real multilinear in the
four factors. This is the fundamental one-bond convolution of GL3,
also used on a plaquette in row 1999.

For each fixed $x_{B^c}$,
$\operatorname{Var}(F_P(w)\mid x_{B^c})\ge v_\beta$.
To see this, expose the vertex gauges in the integral $k(y,w)$ and all
links of $w$ except one link $e$ of $P$. No $x$ field remains on $e$
when $x_B$ is integrated out. Its conditional density on $S^3$ has
the form $e^{b\cdot w_e}/Z$, with $|b|\le5\beta$ from four spatial
plaquettes and the single $y$ hopping term. Each staple is unit and
the four plaquettes contain $e$ once each. The density is at least
$e^{-10\beta}$ relative to Haar. With the other links fixed, multiplying
by them and taking an inverse are Haar isometries. The four quaternion
coordinates have equal second moments and mean zero. Hence for every
constant $c$ the Haar second moment of $F_P-c$ is at least $1/4$. Minimize
over $c$, then use total variance to remove the extra conditions.

Put $g_P(x)=H_{F_P}(x,y)$. The tower rule and (5) give
\[
 \operatorname{Cov}(g_P(x),F_P(x)\mid x_{B^c})
    =r^4\operatorname{Var}(F_P(w)\mid x_{B^c})\ge r^4v_\beta .     \tag{6}
\]
Since $|F_P(x)|\le1$, this gives a lower bound $r^8v_\beta^2$ for
$\operatorname{Var}(g_P(x)\mid x_{B^c})$. It holds for every exterior.

The law of $x_B$ given $x_{B^c}$ has density with maximum/minimum
ratio at most $e^{8\beta}$. For each fixed $w$, varying its four
output links changes the exponent by at most $8\beta$. Integrate that
pointwise ratio in the posterior for $w$ given $x_{B^c}$. Product Haar
on these four links has Poincaré constant at most $2\pi^2$. For a hand
proof take independent product Haar $u,v$. Join $u$ to $uv$ by
$u\exp(t\log v)$ using shortest component logarithms. The speed is at
most $2\pi$ and the intermediate point is Haar conditional on $v$.
Integrate the squared gradient along the path and average. The two
ends are independent Haar, so half their mean squared difference is
the variance. A measurable choice of logarithm at the Haar-null
antipodes suffices. Comparing the variance about the Haar mean and
then the two gradient integrals proves the conditional Poincaré bound
$K_\beta$. Consequently, with $\nabla_B$ denoting the four end-link
gradients,
\[
                   E[|\nabla_B g_P(x)|^2\mid x_{B^c}]\ge d_\beta .\tag{7}
\]

**Pack the responses.** In planes parallel to directions 1 and 2,
select every plaquette with both in-plane base coordinates even, at
each height. There are $m=N/4$ plaquettes with disjoint link sets.
After integrating (7), one common $x$ satisfies
$\sum_P |\nabla_B g_P(x)|^2\ge m d_\beta$. By compactness a maximum
exists. For each $P$, write $b_P=|\nabla_B g_P(x)|$. At every end,
$b_P\le2\beta$. In the derivative formula $\nabla_B g_P$ is the
covariance of $F_P$ with the four-link score vector. Each of its four
link scores has length at most $\beta$, by differentiating $k$ under
Haar averaging. Now use Cauchy–Schwarz and
$\operatorname{Var}_{\bar\nu}F_P\le1$. Thus
$\sum_P b_P\ge m d_\beta/(2\beta)$.

The $F_P$ have mutually orthogonal gradients, since their link
supports are disjoint. The derivative of $F_P$ in each link has
length at most one, and it is nonzero on an open set of positive
measure, so the four-link energy norms satisfy $0<t_P\le2$.
Take $F_P/t_P$ as orthonormal input vectors. In the output
take the direction of $\nabla_B g_P$ on its own four links, choosing
any unit direction there when it is zero. These output vectors are
orthonormal in the ambient end tangent space. Embedding the horizontal
range there preserves all singular values. The diagonal entries in this square compression of $D$
are $b_P/t_P$. Its trace is therefore at least
$m d_\beta/(4\beta)$. To bound this trace, use that the $j$th singular
value is the least operator-norm
error of an approximation of rank $<j$, by truncating the orthogonal
singular-vector expansion and testing any smaller-rank map on the first
$j$ right vectors. Compressing such an approximation shows that
restriction and projection cannot increase that singular value. The
absolute trace of a square matrix is at most the sum of its singular values, by expanding
the trace in its left and right singular vectors. Hölder on these $m$
numbers gives (4). Also at this $x$ some $b_P\ge\sqrt{d_\beta}$,
which proves the stated operator lower bound.

**Obstruction.** At $\beta=51/50$, or at any other fixed positive
coupling, no volume-independent constant can bound any fixed finite
$S_p$ norm of the bridge response at all ends. This applies even to
the optimal Dirichlet representative of each score component and after
all gauge averages. In particular summing the separate squared dual
norms of the score components (the squared Hilbert–Schmidt norm)
cannot certify (a). The lower bound in operator norm is volume
independent. It gives no violation of the threshold $1/2$.

## 4. The first physical term in the operator norm

**PROVED.** On every fixed rectangular torus with all periods even and
at least six, both constants have the following expansion.
\[
       \bar a_G(\beta)=\beta^4/128+O_\Lambda(\beta^5),\qquad
       b_G(\beta)=\beta^4/128+O_\Lambda(\beta^5)
       \quad(\beta\downarrow0).                                   \tag{8}
\]
The coefficient is volume independent. The error estimate here is at
fixed volume. A four-link winding cycle also enters when a period is
four. Choosing $n_0\ge6$ removes it.

**Isolate the plaquette.** Write $L=k/c$, the density of $R$ from §1,
and let $F=(F_P)_P$ include each elementary plaquette once. Distinct
$F_P$ are orthogonal under product Haar because flipping a link present
in just one plaquette changes the sign of their product. Each has mean
zero and squared norm $1/4$. By (5), the exact Haar projection of $L(x,\cdot)$ onto their span
and the constants, at every $\beta$, is
\[
                  1+4r^4\sum_P F_P(x)F_P(w).                      \tag{9}
\]
For fixed volume $L$ is analytic at zero, also after taking up to two
spatial or end derivatives. The one-link density has constant term 1 and
every positive-order coefficient has Haar mean zero, since its integral
is identically 1. In a Taylor product, mark the edges carrying a
positive-order coefficient. If a marked vertex has just one marked
incident edge, integrate its gauge first. That edge is Haar and the
term vanishes. A nonempty contributing support of order at most four
must therefore be one simple square. Indeed at least four edges are
needed for a cycle, and a nonwinding four-cycle on the cubic graph
uses two axes and their reverses. All four bonds then contribute their
linear coefficient. At fixed $x$ this term is invariant and multilinear
in the four $w$ links. Put three links equal to 1 by successive vertex
gauges. The remaining linear functional of the holonomy is invariant
under conjugation at the root, so is a multiple of its real part.
Equation (9) now identifies the coefficient. The checkerboard vertex
signs send $x$ to $-x$, making $L$ even in $\beta$. Also
$r=\beta/4+O(\beta^3)$ by antipodal symmetry and the Haar second moment.
Since $L=1+O_\Lambda(\beta^4)$, Taylor expansion of its logarithm gives
\[
 \log L(x,w)=4r^4\,F(x)\cdot F(w)+O_{C^2,\Lambda}(\beta^6).       \tag{10}
\]
The derivatives in (10) refer to $x,w$. Compactness gives uniformity
in these arguments on the fixed torus.

**Sharp differential of all plaquettes.** Write $J(x)=dF(x)$ with the
Euclidean norm on the list of plaquettes. Then
\[
                          \sup_x\|J(x)\|=\sqrt{12}.                \tag{11}
\]
For a tangent vector $v$ at $x$, orient each incidence $(z,e)$
outward from the vertex $z$. In that orientation let
$t_{ze}=\delta x_e\,x_e^{-1}$, an imaginary quaternion with norm
$|v_e|$. At a corner of an oriented plaquette write $a,b$ for the two
incidences, one along the outgoing edge and the other opposite the
incoming edge. The two bond contributions to $dF_P(v)$ at the corner
have sum, up to the order of the difference,
$\operatorname{Re}[(t_{za}-t_{zb})U_{P,z}]$, with the holonomy based
there. This follows by differentiating the product and cycling the
incoming factor in the real part. In particular its absolute value is
at most $|t_{za}-t_{zb}|$. Summing the four corner expressions counts
each bond twice. Cauchy–Schwarz therefore gives
$|dF_P(v)|^2\le\sum_{z\in P}|t_{za}-t_{zb}|^2$.
At any vertex each perpendicular pair of directions occurs once.
The sum over these pairs is at most the sum over *all* pairs of the
six incidences, equal to $6\sum_e|t_{ze}|^2-|\sum_e t_{ze}|^2$.
Each edge has two ends. Summing proves $\|J\|^2\le12$.

For equality fix an imaginary unit $i$ and put
$x_{z,j}=\exp(i\phi_j(z))$, where
$\phi_j(z)=(\pi/2)\sum_{k<j}(z_k\bmod 2)$. Every oriented
plaquette angle is $\pi/2$ or $-\pi/2$. Make an abelian phase variation
$\delta\phi_j(z)=(-1)^{z_1+z_2+z_3}c_j$, with $\sum_j c_j=0$ and
$c\ne0$. On a plaquette in directions $j,k$ the magnitude of the
real-trace derivative is $2|c_j-c_k|$. The squared norm ratio is
$4\sum_{j<k}(c_j-c_k)^2/\sum_j c_j^2=12$. Even periods make both
arrays periodic. This proves (11).

**Pass to the Dirichlet norm.** For product Haar,
$-\Delta F_P=12F_P$. In each of its four links the function is a
linear coordinate on the round sphere. Its second derivative on each
unit great circle is the negative of that coordinate. Summing the three
orthogonal directions in each link gives the formula. Integration by
parts thus makes the $F_P/\sqrt3$ orthonormal in gradient energy.
The map $f\mapsto(\operatorname{Cov}_\sigma(f,F_P))_P$ takes these
vectors to the coordinate basis divided by $4\sqrt3$, and kills
their energy-orthogonal complement. All these plaquettes are invariant.
At leading order the response applied to $f$ is
\[
              4r^4 J(x)^*(\operatorname{Cov}_\sigma(f,F_P))_P .
\]
Its norm in Haar energy is $r^4\|J(x)\|/\sqrt3$. For clarity about
the error on an entire unit ball, subtract the Haar mean of each $f$.
The geodesic argument of §3 gives product Haar a finite Poincaré
constant on every finite product. Both the bridge density and the free
base density on invariant reads equal $1+O_\Lambda(\beta)$ relative
to Haar, uniformly in the pins. This compares the energy norms by
$1+O_\Lambda(\beta)$, and changes the covariances of $f$ with each
bounded plaquette by $O_\Lambda(\beta)\|\nabla f\|_{L^2(\sigma)}$.
The score remainder in (10) costs
$O_\Lambda(\beta^6)\|\nabla f\|_{L^2(\sigma)}$ by the same mean
subtraction and Cauchy–Schwarz. The free base uses the invariant
density $V(w)k(x,w)/\int Vk$, so its score is the same centered
$\nabla_x\log k$. Taking the supremum and using (11) gives
$2r^4+O_\Lambda(\beta^5)$ in both cases. This proves (8).

## 5. An upper-bound test at $51/50$ and a test of its remainder

**PROVED, conditional on the following gap and derivative estimate.**
Let $\gamma_{xy}$ be the best invariant Poincaré gap of $\bar\nu_{xy}$,
with convention $\gamma\operatorname{Var}f\le\bar\nu|\nabla f|^2$.
Define the remainder and its mixed derivative at the actual coupling by
\[
  B(x,w)=\log L(x,w)-4r^4 F(x)\cdot F(w),\qquad
  M_{xy}=\sup_{|v|=1}
       (\bar\nu_{xy}|\nabla_w\partial_{x,v}B(x,w)|^2)^{1/2}.
\]
The **plaquette remainder criterion** is the spectral and mixed-derivative
estimate
\[
       \sup_{\Lambda,x,y}\frac{48r^4+M_{xy}}{\gamma_{xy}}<1/2 .   \tag{12}
\]
Its supremum is over one common $n_0\ge6$. For example, at $51/50$ the
two sufficient bounds $\gamma_{xy}\ge1$ and $M_{xy}\le1/4$ would give
$\bar a_G\le59/128$ and $b_G\le59/69$ throughout the family.

Indeed $\nabla_w\partial_{x,v}(F(x)\cdot F(w))=J(w)^*J(x)v$.
Equation (11) bounds its norm by 12. This bound is attained when $x,w$
both equal the example in (11) and $v$ is a top right singular vector.
The scalar score $s_{x,v}=\partial_{x,v}\log L$ is invariant in $w$.
Apply Poincaré to $f$ and to $s_{x,v}$, then Cauchy–Schwarz to their
covariance. The triangle inequality in gradient $L^2(\bar\nu_{xy})$
gives the bound in (12). For the rational comparison, $r<\beta/4$. In
the positive series GL3 the $k$th term of $I_2$ divided by that of
$I_1$ is $(\beta/2)/(k+2)$, and $r=I_2/I_1$ by the fundamental
one-link eigenvalue. At $51/50$, $\beta^2<21/20$ and $(21/20)^2<9/8$.
Thus $48r^4<3\beta^4/16<27/128$. Adding $1/4$ gives the stated common
constant, and (1) gives its base bound.

The open quantities in (12) are distinct. One measures all invariant
fluctuations in the bridge. The other measures derivatives of a
specified spin integral. The $w$ derivative removes each constant score.
Section 4 controls its entire term of order four and gives
$M_{xy}=O_\Lambda(\beta^6)$ at fixed volume. At zero coupling the
invariant Haar gap is 12. The no-leaf argument in check 1206 uses only
vertex invariance for the four-edge lower bound. The product Laplacian
costs at least 3 on each nonconstant link, and one plaquette attains
12. The extra centre-cut condition used elsewhere in that check is
unnecessary for this bound. Density comparison at fixed volume therefore
gives $\gamma_{xy}\to12$ as $\beta\downarrow0$, uniformly in the pins
*at that volume*. Both uniform order-one estimates remain open. A
converse to (12) for Wilson tori is unknown. At the identity end the
score vanishes for all tests by the stabilizer (check 2007 §4), while
(12) still asks for a positive quantitative gap.

**PROVED obstruction to using a pointwise local score remainder.**
Fix $\beta>0$. Take side lengths $l,n_2,n_3$, all even and at least
six. Write $P=n_2n_3$ and $N=lP$. Give every positive direction-one
end link the value $\exp(i\alpha/l)$ and every other end link the
value 1. Call this end $x^\alpha$. All its contractible holonomies
are trivial. At $\alpha=\pi/2$, let $v=\sqrt{l/P}\,\partial_\alpha x$.
It is unit in the link metric and horizontal. In the inner product with
a vertex rotation, each direction-one edge contributes a constant
times the difference of the $i$ components of its two generators
($x_e$ commutes with $i$), which sums to zero on the torus.
For **every** far end $y$,
\[
  \inf_{c_0\in\mathbb R}
       \|\partial_{x,v}B(x,w)-c_0\|_{L^\infty(\bar\nu_{xy})}
                   \ \ge\ r^l\sqrt N .                           \tag{13}
\]

There are $P$ disjoint direction-one winding lines. Let $H_j(w)$ be
their real holonomies. Under $R(x^\alpha,dw)$ their invariant joint
law is the law under independent one-link noise from §1. Thus they
are independent, and $E H_j=r^l\cos\alpha$ by the proof of (5) with
$l$ distinct links. The two nonnegative tests $T_\pm=\prod_j(1\pm H_j)$
therefore have means $(1\pm r^l\cos\alpha)^P$. Differentiate the logs
of these means along $v$ at $\pi/2$. The two answers are
$\mp r^l\sqrt{lP}$. Each is an average of the same $s_{x,v}(w)$
under $R$ tilted by $T_\pm$. Hence the range of the continuous score
has width at least $2r^l\sqrt{lP}$. The strict positive density of the
actual bridge makes its essential extrema the same as the spatial
extrema. The plaquette term has zero derivative along this path, which
proves (13).

More generally suppose a differentiable approximation to $\log k(x,w)$
reads $x$ only through the **individual gauge orbits** on any collection
of subgraphs whose cycles all have zero direction-one winding. Allow
arbitrary joint use of these orbit data and all of $w$, and an additional
end-only summand. On each such subgraph the zero period condition makes
transport from a root path independent. Using those transports as vertex
gauges sends $x^\alpha$ to 1. Its read is constant in $\alpha$. The derivative of
the approximation thus contributes at most a constant in $w$ to the
test (13). For any fixed allowed $l$, letting the transverse area grow
makes the best uniform score error unbounded. Even when every period
must diverge, one can choose even transverse lengths with
$r^l\sqrt{lP}\to\infty$. This obstruction concerns a pointwise
approximation. The two tilted expectations locate extrema. Their
proof gives no lower bound on the probability of a neighbourhood of an
extremum under the Wilson bridge. The weighted derivative in (12) stays open.

## 6. What the frame estimates supply

**PROVED.** Keep the frame of $x$ and integrate the relative gauge $h$
with its actual weight. The joint law is
\[
 \rho(du,dh)\ \propto\ V(u)e^{\beta\langle x+y^h,u\rangle}
                 d\sigma(u)\,dh .
\]
For invariant $f$, its mean and gradient energy agree with the bridge
values. This follows by integrating $h$ and averaging over the common
gauge of $u$. For $v\in T_xM$ put $u_v=\sum_e v_e\cdot u_e$.
Differentiating in this frame gives
$\partial_{x,v} H_f=\beta\operatorname{Cov}_\rho(f,u_v)$.
At fixed $h,u_{\ne e}$, denote the single-link conditional expectation
by $E_e$ and put $m_e=E_e u_e$. Then
\[
 \partial_{x,v} H_f
   =\beta\sum_e E_\rho\operatorname{Cov}_e(f,v_e\cdot u_e)
      +\beta\operatorname{Cov}_\rho\Big(f,\sum_e v_e\cdot m_e\Big).\tag{14}
\]
Apply the conditional covariance identity at each edge and add. The
first term in (14) is at most
$\beta|v|(\bar\nu_{xy}|\nabla f|^2)^{1/2}/\sqrt{12}$ in absolute
value, at all ends and volumes. Indeed the conditional law is a tilt
of $S^3$ by a single linear field. Row 814, D1–D7 (check 824), bounds
$\operatorname{Var}_e f\le E_e|\nabla_e f|^2/3$. For a linear
coordinate, row 785, Theorem V (check 790), bounds the variance by
$|v_e|^2/4$. Conditional Cauchy–Schwarz, Jensen and Cauchy–Schwarz
in the edge index give the claim. At $51/50$ the first coefficient
is below $3/10$ since $51^2<27\cdot10^2$.
[Row 814](gap-shape-exercise-astra.md) ·
[Check 824](gap-shape-check-opus.md) · [Row 785](gap-vmf-lip.md) ·
[Check 790](gap-vmf-lip-check-opus.md)

Write the conditional field as
$b_e=\beta(x_e+y_e^h+\sum_{P\ni e} a_{P,e})$ with $a_{P,e}$ the unit
oriented staple. By rotation symmetry $m_e=(r(|b_e|)/|b_e|)b_e$,
where $r(t)$ is the one-spin mean at strength $t$, and the multiplier
at zero is $1/4$. Thus $v_e\cdot x_e=0$ drops the $x_e$ term. The
multiplier is bounded by $1/4$ as in §5. The second covariance in
(14) still contains all the staples and the relative frame under their
joint law.

**A single sufficient variance inequality.** At $51/50$ it would
suffice to prove, uniformly in the two pins and tori, for every
smooth link function $g(u)$,
\[
       \sum_e E_\rho\operatorname{Var}_e(g)
                   \ \ge\ (3/5)\operatorname{Var}_\rho(g).        \tag{15}
\]
Here the right variance includes the random $h$. The test $g$ need not
be invariant, but has no $h$ argument. Using (15) on $f$ and on $u_v$,
the two one-link bounds just proved give
$\operatorname{Var}_\rho f\le(5/9)\bar\nu|\nabla f|^2$ and
$\operatorname{Var}_\rho u_v\le(5/12)|v|^2$. Hence
$a\le17/(20\sqrt3)<1/2$, since $17^2<300$, and (1) supplies the base.
The fixed-field box inequality in row 1999 tests
$\operatorname{Var}(g\mid h)$. Even if it held for every field with
constant $3/5$, integration would cover only
$E\operatorname{Var}(g\mid h)$ in (15). The missing term is
$\operatorname{Var}(E[g\mid h])$, as in check 2007 §6.
Testing (15) on a function of one link also bounds the best possible
coefficient by 1, by total variance. Thus this particular sufficiency
argument with constant $\beta/(\sqrt{12}\,\mathrm{gap})$ can only
work below $\sqrt3$. I have no proof of (15) or a converse for the
isotropic Wilson family.

**Free endpoints, matching fields and rotations.** Rows 1994 and 1999
represent some charged link sources by rotations at free endpoints and
use independent signs on the components of a matching field. At fixed
$h$ the field here is $\beta(x+y^h)$. For each link with distinct
endpoints, fixing the gauge at one endpoint determines at most one
value at the other that makes $y_e^h=-x_e$. The exceptional set has
Haar measure zero. The marginal of $h$ has a strictly positive smooth
Haar density. Finitely many
links therefore all have nonzero field almost surely. No free endpoint
or induced matching of field support is supplied, even for a test
direction supported on a single link. A centre sign preserving every
nonzero linear field must agree at both endpoints of every edge, so
on this connected graph only the common sign remains.

For an infinitesimal vertex rotation $v_e=c_zx_e-x_ec_{z'}$, the
end orbit is fixed and $s_{x,v}(w)=0$ identically. Thus the analogue
of row 2002's rotation sources in the $x$ variable gives zero at
*every* wavelength. Rotating the combined field at fixed relative
frame is a different variation. On the middle slice any field tangent
to vertex gauges has zero pairing with $\nabla f$ for every invariant
$f$. Such fields alone could represent only a zero response, excluded
by (7). The single-link part of the frame method transfers through
(14). Its joint covariance and the horizontal sources still require
control. [Row 1994](gap-bn-astra62.md) · [Row 1999](gap-bnfull-astra62.md) ·
[Row 2002](gap-bndense-astra62.md)

**CITED.** Checks 1998, 2000 and 2003 concern those fixed-field
representations. Check 2007 §4 identifies the diagonal orbit pairs
for pattern a and $(x,-x)$ on an even torus. The separately selected
relative frame in each earlier test has been integrated here. The
single-link coordinate of row 1995, Proposition F2, changes sign
under a centre flip at one endpoint and falls outside the invariant
test space. [Check 2007](gap-crux-after-bn-check-astra62.md)

## Summary

- **PROVED.** A common $a\le A<1/2$ implies the base bound (1).
  Orbit pins give the same rate in every Gibbs limit specified in (2).
  The proof controls reads containing longitudinal links after an axis
  change.
- **PROVED.** At each $\beta>0$, each far end admits a near end where
  every fixed finite Schatten norm grows at least as in (4). At flat
  ends with nontrivial winding, (13) also rules out a uniform
  pointwise score remainder based only on contractible end data.
- **PROVED.** On fixed tori the two responses start at $\beta^4/128$.
  At $51/50$, (12) or the single link-resampling inequality (15) would
  prove the required uniform operator bound. The fourth-order term
  and the single-link part of (14) have explicit bounds. Uniform
  control of the remainder in the bridge law is open.
- **ARGUED.** Bounds on the covariance matrix in operator norm can
  retain the disjoint plaquette responses that force a trace estimate
  to grow. A proof along (12) also has to retain winding or control its
  error after integration.
- **GUESSED.** The uniform bound $a<1/2$ may hold at $51/50$. Row 2008
  tested selected directions and ends. Nothing numerical is used here.

All new proofs are written arguments. No proof step uses a computer
calculation, a Lean axiom or a compiled evaluator. This is an author's
research note. Independent checking of the new proofs is pending.

RESULT: PROVED that (a) implies (b) and gives time clustering in every infinite-time limit of the stated tori. Equations (4) and (13) exclude finite Schatten norm bounds and the specified pointwise local approximation at every positive coupling. The uniform Wilson bound (a) above $1011/1000$ remains OPEN. The lower band endpoint stays at $0.4838$.
