# Repo search

Research note by Codex for FINISH row 2035, based on `a918c9de5`.
Independent check is pending. This note grants no status.
The target-specific prior file is absent at this pin. The November 8 search covered main and
PRs 10114, 10133, 10134 and 10141. It predates Theorem CUB.
Row 2032 supplies the fixed-box coefficient and the consumer of (6).
Row 2034 checks that work in parallel. [Row 2032](gap-step1-cub-astra62.md#what-a-cutoff-uniform-step-would-need)

I searched main at `8b11ae2bb9` and PR refs 10114, 10133, 10134,
10141 and 10144 outside this lane for CUB-SEED, WRAP-H, STEP-1-cub,
the matched four-box estimate and the cubic pressure defect. No match.
Main's `research/mass-gap/library/gap-twist-port.md` 73–75, 103–109
leaves wrapping activities and the stability floor open on a twisted
torus. PRs 10114 and 10133 have the same soft-route return question in
`PROBABILITY_SENSITIVE_RETURN_ASTRA.md` 515–518. PR 10134's
`parts/upper-chain.md` 343–348 permits an error proportional to physical
volume. PR 10141's `research/ym4d/library/in1.md` 157–159, 205–216
requires genealogy and a loaded-label bound. The registry, open-core
and l17c have no other owner for (6).

**CITED.** Rows 1826–1884 contain the fixed-box calculation (1827),
its check (1831), the neutral thermal comparison by a coupling integral
(1830), and the two-period entropy route (1876/1884). Rows 1930/1932
supply the cubic consumer. Rows 1933–1939 separate the Gaussian
normalizer and the relative mass of wrapping labels. Check 1939
leaves WRAP-H open. Rows 1940 and 2029 direct attention back to weak
entry. Rows 1941 and 1944–1946 already integrate the local staple law
for a cubic defect. I use the full Wilson plaquette and the finite
Wilson conditional law. A new estimate below pays for a marked
plaquette with no smooth enclosing boundary on the *four-box step*.

## Source conventions

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of their text, fix the boxes and the shifted Haar probability
integral in CA-I 405–421, 452–480 at `31a47c543775`. CA-I 61044–61055
represents the mass as a label sum. At 157105–157111, 157204–157222
the full mass is preserved under the stated hypotheses. I use the bare
positive measure itself. The account identifies lifted, nonwrapping
local terms under the hypotheses at 58187–58217, 58273–58288.
The outline treats the background-action coefficient at 3986–4004
and 21064–21092 and counts Gaussian constants at 31908–31928.
At 31941–31953 it says, “Gaussian integration alone does not
establish it.” CA-I 3898–3927 credits Tadeusz Bałaban's CMP 109
and 116 papers. CA-I 56361–56378 and 56425–56441 keep the
incomplete one-loop and unmarked-increment inputs explicit. The
outline index and the CA-I index give the source ranges and their
surrounding obligations. [Outline index](sa-index/README.md) ·
[Obligations](sa-index/obligations.md) · [CA-I index](sa-index/ca-4.12-4.19/README.md) ·
[Lead's search](prior/repo-search-2026-11-08.md) ·
[Outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3986-L4004) ·
[Complete account](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L157204-L157222)

## A source estimate sufficient for (6)

Use the full, untwisted SU(2) Wilson measure. Write $A=\sum_p a_p$,
$a_p=1-\operatorname{tr}U_p$, and $F_B(n)=\log\int e^{-BA}\,dU$
on a cube of lattice side $n$. The trace is normalized. All integrals
in the source estimate use real $B$. Fix $s=2L^m$, $m\ge1$, and
$q=L^i\ge256$, with the admitted odd $L>11$ of row 2032.
At a given cutoff set $n=tL^K$,
$t=s,qs$, and put

$$
 u_t=4/x_t,\qquad d=\frac{11\log L}{3\pi^2},\qquad
 a_t=\frac{3d}{2u_t}=\frac{11}{8\pi^2}\,x_t\log L .
$$

Here $x_t=\bar g(t)^2>0$ in canonical units. With normalized SU(2)
trace the Wilson coefficient is $4/g^2$ in these units and
$g_{\rm SA}^{-2}$ in the account (row 2032, lines 42–45). The $x_t$ are fixed as
$K$ varies. The comparison function below uses $d$ as a trial
inverse-coupling decrement. Its occurrence in the full Wilson
susceptibility will be an explicit input.

The result here is conditional. For both $t=s,qs$, the target of
row 2032 is

$$
 \left|F_{\beta_K}(Ln)-F_{\beta_K}(n)
   -f_K(L^4-1)n^4 + a_t\right|\le a_t/4.                          \tag{6}
$$

The cubic step uses $0<x_{qs}\le 2x_s$. Below I give the proof
both with this calibration and with an extra test that implies it.

Take $M=2L^{6K+r_K}$, where $r_K$ is the least nonnegative integer
with $L^{r_K}\ge1+\beta_K$. This one auxiliary side works for both
values of $t$ and is independent of them. These auxiliary integrals
use ordinary periodic Wilson cubes directly. For late $K$, $n\mid M$.
At *each* $B$ use the same $B$ on every torus. Define

$$
 {\cal D}_{n,M} f=f(Ln)-f(n)-(n/M)^4[f(LM)-f(M)],\qquad
 V_b(B)=\operatorname{Var}_{b,B}(A).
$$

**Named input (susceptibility comparison).** For each physical side
and every sufficiently late $K$, assume

$$
 \int_0^\infty y\left|
    {\cal D}_{n,M} V(\beta_K+y)+\frac{3d}{(u_t+y)^3}
                    \right|\,dy\ \le\ \frac{a_t}{8}.                 \tag{S}
$$

Here the variable of ${\cal D}$ is the lattice side. $V$ is a
connected two-plaquette observable summed over the torus. (S) uses
normalized measures only. It can be tested by a constant plaquette
source at a positive bare shift. There is no coupling retuning as the
source changes. The reference pole has a fixed sign and normalization.
The section on the reference cube derives it in this same integral norm.

**PROVED given (S).** Choose $f_K=p(\beta_K)$, the infinite-volume
Wilson log partition function per site. Then the two inequalities in
(6) hold on the index set of (S). The comparison of pressures uses
only positivity, the bounded plaquette action, and the fixed-cube
saddles of rows 1143–1146. In particular $f_K$ is independent of
$s,q$, and of any fit on the four boxes.

*Bulk.* Tile the periodic cube of side $kb$ by $k^4$ cubes of side
$b\ge3$. Give each vertex its four outgoing link variables. The
product law of the $k^4$ periodic $b$-cubes and the large cube
then use the same Haar integration variables. In a plaquette of
orientation $\mu\nu$, only origins on the last layer of a tile in
direction $\mu$ or $\nu$ can see a different action. Their number
is at most $2(kb)^4/b$ per orientation. Each action changes by at
most two. With six orientations this gives

$$
 |F_B(kb)/(kb)^4-F_B(b)/b^4|\le 24 B/b,\qquad B\ge0.               \tag{1}
$$

Compare any two sides through a common multiple. Their densities
form a Cauchy sequence at fixed $B$. Taking a multiple to infinity
gives $|F_B(b)/b^4-p(B)|\le24B/b$. At $B=\beta_K$, replacing the
auxiliary term in ${\cal D}$ by $p(B)(L^4-1)n^4$ costs at most
$24(L^3+1)\beta_K n^4/M$. This tends to zero for both fixed sides,
since $M\ge 2(1+\beta_K)L^{6K}$.

*Upper endpoint of the source integral.* Fix $K$ first and put
$D(B)={\cal D}_{n,M} F_B$. Row 1143 gives
$e^{F_B(b)}\sim c_b B^{-p_b}\log B$, $p_b=(9b^4-3)/2$ at fixed $b$.
The common power of $B$ cancels in $D$, as does $\log\log B$.
Row 1145, (5)–(6), gives

$$
 \log c_b=c_0+c_1 b^4+6\log b-3\log\det{}'\Delta_b,\qquad
 \log\det{}'\Delta_b=h b^4+2\log b+k+o(1).
$$

Thus $D_\infty=\lim_{B\to\infty}D(B)$ exists at fixed $K$.
If $\rho_b$ is the $o(1)$ in the determinant, then
$D_\infty=-3{\cal D}_{n,M}\rho$, which tends to zero as $K\to\infty$.
No rate, sign of the lattice correction, or joint saddle expansion
is used. The four current partition functions retain every Gaussian
and vacuum normalization. [Saddle](gap-solve-astra62.md#6-a-positive-finite-volume-plaquette-shift) · [Determinant](gap-solve2-astra62.md)

**CITED.** At each fixed $b$, $BF'_B(b)\to-p_b$ by the convex
secant argument of row 1143 after (11). Hence $BD'(B)\to0$.
The outline 327–350, 382–393 gives finite-source differentiation and
the constant-coupling shift. In particular $F_B''(b)=V_b(B)$.
Integration by parts on $0\le y\le T$ gives exactly

$$
 \int_0^T yD''(\beta_K+y)\,dy
 =TD'(\beta_K+T)-D(\beta_K+T)+D(\beta_K).
$$

The boundary limits just proved give
$D(\beta_K)=D_\infty+\lim_{T\to\infty}\int_0^T yD''(\beta_K+y)\,dy$.
The comparison function is $T_t(y)=-3d/[2(u_t+y)]$. It and
$yT_t'(y)$ vanish at infinity. Its curvature is
$-3d/(u_t+y)^3$ and its value at zero is $-a_t$.
Subtract its integration identity. Under (S),
$|D(\beta_K)+a_t|\le |D_\infty|+a_t/8$.
Choose $K$ so the endpoint and the error in (1) each cost at most
$a_t/16$. Both $a_t>0$ are fixed. This proves the quarter bound
at both $t$ with the same $f_K$.

**PROVED, direct bulk version.** Rows 1143–1146 also give a test
using just the two physical tori for each $t$ and the thermodynamic
susceptibility. Define $E_b(B)=F_B(b)-b^4 p(B)$.
At fixed $b$, row 1145, (7)–(8), gives
$E_b(B)=\tfrac32\log B+\log\log B+C(b)+o_b(1)$, with $C(b)$
convergent as $b\to\infty$. Row 1143, (13), gives
$B E'_{b,+}(B)\to3/2$ for the right derivative. These statements
include the SU(2) bulk comparison. Row 1143 credits Sourav Chatterjee
for the related bulk asymptotic for $U(N)$.

The finite convex pressures per site converge to $p$ by (1).
Thus $p$ is convex. Write $d p'_+$ for its nonnegative second
derivative measure. In (S) one may instead impose the bound
$\int_0^\infty y\,d|\mu_t|(y)\le a_t/8$ on the signed measure

$$
 d\mu_t(y)=\left[V_{Ln}(\beta_K+y)-V_n(\beta_K+y)+3d/(u_t+y)^3\right]\,dy
       -(L^4-1)n^4\,d p'_+(\beta_K+y),\qquad y>0.                 \tag{S'}
$$

Indeed put $D(B)=E_{Ln}(B)-E_n(B)$. Its boundary value is now
$C(Ln)-C(n)=o_K(1)$, and $BD'_+(B)\to0$ at every fixed $K$.
For its right derivative, integration by parts on $(0,T]$ gives
$\int y\,dD'_+(\beta_K+y)=TD'_+(\beta_K+T)-D(\beta_K+T)+D(\beta_K)$.
Both convex summands are absolutely continuous on compact interior
intervals, with their increments given by their integrated right
derivatives. The formula includes atoms, with zero weight at the
lower endpoint. The preceding argument
then proves (6). There is no differentiability assumption on $p$.
The finite auxiliary pair in (S) gives a separate test involving only
finite normalized Wilson measures. No interchange of total variation
and the thermodynamic limit is needed. [Bulk slope](gap-solve-astra62.md#7-the-plaquette-shift-against-the-infinite-lattice) · [Bulk constant and check](gap-solve2-check-opus.md)

## The response of a fixed Wilson cube in the required norm

**PROVED.** Fix one lattice side $h\ge3$ before taking weak
coupling. Let $Z(v)=e^{F_v(h)}$, $\alpha=9h^4/2$,
$p=\alpha-3/2$, and $H(v)=\log Z(v)+\alpha\log v$. Then

$$
 v H'(v)\longrightarrow 3/2,\qquad
 v^2 H''(v)\longrightarrow-3/2,\qquad
 v^3 H'''(v)\longrightarrow3.                                      \tag{2}
$$

The first limit in squared-coupling units reads
$x\,\partial_x H(4/x)\to-3/2$. Row 1830 already controls a first
derivative on its reference rectangle. The third derivative here pays
for a *difference of susceptibilities* over the whole bare shift.

For a proof use the fixed-cube equivalent
$Z(v)\sim C v^{-p}\log v$. For complex $z$ put
$G_v(z)=Z(vz)/Z(v)$. On $|z-1|\le1/2$,
$|G_v(z)|\le Z(v/2)/Z(v)$, which stays bounded. This uses
$A\ge0$. For real $z$ in this disk, $G_v(z)\to z^{-p}$.
Here are details for the derivatives. Take any sequence $v\to\infty$.
Cauchy's formula bounds each Taylor coefficient at 1 by $C2^j$
at degree $j$. Successive subsequences and the diagonal subsequence
give coefficient limits at every degree. The geometric majorant gives
uniform convergence on each smaller disk. Equality on the real
interval identifies the limit there with $z^{-p}$ and hence
identifies its Taylor coefficients. This works for every sequence.
The first three derivatives of $\log G_v$ at 1 converge to those
of $-p\log z$, since $G_v(1)=1$ and each uses only the first
three derivatives of $G_v$. Add the derivatives of $\alpha\log v$
to get (2). No differentiation of an uncontrolled saddle error occurs.

For $u>d$ let $T^h_u(y)=H(u+y-d)-H(u+y)$. Put
$\epsilon(v)=\sup_{w\ge v}|w^3 H'''(w)-3|$, which tends to zero.
Integration of $H'''$ over the shift interval gives

$$
 \left|(T^h_u)''(y)+\frac{3d}{(u+y)^3}\right|
 \le\frac{d}{(u+y)^3}
 \left[\frac{3+\epsilon(u-d)}{(1-d/u)^3}-3\right].                 \tag{3}
$$

Indeed $u+y-d\ge(u+y)(1-d/u)$. Separate the error
$\epsilon(w)/w^3$ from the change of $3/w^3$. The bracket in (3)
tends to zero at fixed $d,h$. Since
$\int_0^\infty y/(u+y)^3\,dy=1/(2u)$, the cost in (S) is
$o(d/u)$. This includes the logarithmic Wilson zero mode.
One can use the two *exact* fixed-cube susceptibilities, including the
second derivative of $\alpha\log v$, as a reference in (S). For
example, first choose $u_*(d,h)>d$ so that the bracket is at most
$3/16$ for all $u\ge u_*$. The pole replacement then costs at most
$a_t/16$. A bound $a_t/16$ against that finite reference gives (S).
This choice is independent of $K$.

**PROVED for terminal weights.** The proof of (3) also applies if the
same bounded, continuous, nonnegative gauge-invariant weight $w(U)$
multiplies the fixed-cube integral at both inverse couplings. Require
its average over the sixteen central flat tuples to be positive.
In particular a weight can depend on a winding loop and have order-one
variation. To see this, $P_v(A>\eta)\le e^{-v\eta}/Z(v)\to0$
for each $\eta>0$. Row 1143, after (11), proves concentration of the
four winding holonomies at the sixteen centres, with equal weights.
On a flat field, tree gauge fixes a representative from its four
holonomies because paths with the same endpoints and winding differ
by plaquette moves and backtracks. With central holonomies each tuple
therefore specifies one gauge orbit. Compactness and continuity now
give $Z^w(v)/Z(v)\to\bar w$, the centre average. Every weak limit
gives this same expectation. The equivalent used in (2) changes only
by the constant $\bar w>0$. The bounds are uniform for an equicontinuous
family with a common upper bound and centre averages bounded away from zero.
Indeed restrictions to small neighbourhoods of the orbits then have
a common modulus of continuity. The complements have vanishing Wilson
probability. The subsequence proof of (2) also permits a different
member of this family on each subsequence index.

There is a weaker accuracy requirement for a change of weight.
Suppose two such weights obey $|w_1-a w_0|\le C A^{1+\eta}$
near $A=0$, with $a,\eta>0$. Then for $v$ sufficiently large,

$$
 \left|\partial_v^2\log\frac{Z^{w_1}(v)}{aZ^{w_0}(v)}\right|
       \le C' v^{-3-\eta}.                                         \tag{4}
$$

On the disk $|z-v|\le v/4$, the unnormalized difference costs at
most $C'v^{-1-\eta} Z(v/2)$. In fact
$A^{1+\eta}e^{-vA/4}\le C_\eta v^{-1-\eta}$ by maximization on
the positive real line. Outside the stated neighbourhood the bounded
weights cost $O(e^{-cv}) Z(v/2)$, taking the neighbourhood to
contain $\{A\le a_0\}$ for some $a_0>0$.
The compact-disk convergence in the preceding proof bounds
$|Z^{w_0}(z)|/Z^{w_0}(v)$ below by a positive constant there.
Also $Z(v/2)/Z^{w_0}(v)$ stays bounded. The ratio inside the log
is therefore within $O(v^{-1-\eta})$ of one on the disk. Its log
has the same bound. Cauchy's estimate for its second derivative gives
(4). All constants can be taken uniform under the preceding family
bounds, fixed $a_0,C,\eta$, and compact positive bounds on $a$.
The cost in (S) is $O(u_t^{-1-\eta})$, since the integral of
$y(u_t+y)^{-3-\eta}$ is
$u_t^{-1-\eta}/[(1+\eta)(2+\eta)]$. The same bound holds at
$u_t-d$ for $u_t\ge2d$, with a changed constant.

Thus common winding weights, and changes of the form (4), have a
quantitative source estimate at a fixed terminal cube. An application
to a varying effective measure must identify its weights, the scalar
normalizations and their source dependence. I have no such identification
for the physical labels.

**PROVED, finite source interval.** There is also a form of the
sufficient input on a finite interval for each $K$. It requires
no absolute-integrability estimate at very large positive shifts.
For $t=s,qs$ set $E_t(y)=D(\beta_K+y)-T_t(y)$.
At each fixed $K$, $E_t(y)-yE_t'(y)\to D_\infty$ as $y\to\infty$,
by the endpoint proof above. Before testing any covariance, choose
one finite $Y_K>0$ large enough that the difference from the limit
is at most $a_t/32$ for both sides there. Existence uses exactly
four fixed-size saddle limits per side. Then

$$
 E_t(0)=E_t(Y_K)-Y_KE'_t(Y_K)+\int_0^{Y_K} y E_t''(y)\,dy .
$$

It suffices to bound the absolute integral of the discrepancy as in
(S) on $[0,Y_K]$ by $a_t/8$. Take late $K$ so (1) and
$|D_\infty|$ now cost at most $a_t/32$ each. The total is at
most $7a_t/32<a_t/4$. This removes the improper tail from the
physical test. No cutoff-independent upper bound for $Y_K$ follows
from the fixed-box saddle. The finite reference, boundary restriction
and covariance identities apply also on this interval.

**Calibration.** The curvature proof works separately for every fixed
$x_t>0$. The cubic consumer also needs $x_{qs}\le2x_s$. A coarse
drift bound suffices for this part if the two box coordinates are on
an admitted running sequence $i$ steps apart. With $u=4/x$,
CA-I 56343–56359 gives $u_s-u_{qs}\le iB_\sharp$ under its stated
hypotheses. If $u_s\ge2iB_\sharp>0$, then $u_{qs}\ge u_s/2$.
For $iB_\sharp=0$, the same conclusion follows from $u_{qs}\ge u_s>0$.
This argument requires the identification of the physical box
coordinates with those stops. CA-I 56513–56523 makes a common
depth-$K$ sequence torus independent. It does not thereby identify
two different box-scale stops. Without that identification retain the
stated range $0<x_{qs}\le2x_s$ as a calibration condition.

There is also a version of the named source input which proves the
range for arbitrary specified positive box couplings. In addition to
the two diagonal tests (S), use the response at $n=qsL^K$ once
with the small-box pole $3d/(u_s+y)^3$, with allowance $3a_s/4$.
Both tests now evaluate the *same* larger-box response. The weighted
integrals of the two positive poles are $a_s,a_{qs}$. Subtraction
and the triangle inequality give
$|a_{qs}-a_s|\le a_{qs}/8+3a_s/4$, hence $a_{qs}\le2a_s$.
The two diagonal tests and this coarse cross test are one hypothesis
on the normalized susceptibilities when no flow identification is
available. The cross test is additional and remains open as well.
Under the calibrated range, row 2032 gives
$\Phi_K(Ls)-\Phi_K(s)\le-a_s(3q^4/4-5/2)<0$.

## Which two-plaquette terms still need comparison

**PROVED.** Write $e(z)=\sum_{\mu<\nu}a_{z,\mu\nu}\in[0,12]$,
$\Lambda_b=(\mathbb Z/b)^4$, and
$C_b(B;z)=\operatorname{Cov}_{b,B}(e(0),e(z))$.
Translation invariance gives $V_b(B)=b^4\sum_{z\in\Lambda_b}C_b(B;z)$.
For $b=n,Ln,M,LM$, fold the sum to $\Lambda_n$ by setting
$J_b(w)=\sum_{z\bmod n=w} C_b(B;z)$. This gives

$$
 {\cal D}_{n,M} V(B)=n^4\sum_{w\in\Lambda_n}
 \big\{L^4[J_{Ln}(w)-J_{LM}(w)]-[J_n(w)-J_M(w)]\big\}.             \tag{5}
$$

If a part of all four covariances is the periodization of the
same absolutely summable function on $\mathbb Z^4$, it cancels at
each $w$. Each fold sums that function over exactly the same fibre.
This applies to a common point contact of arbitrary magnitude.
It requires actual agreement of the four contributions.

The outline's short-distance class (7a), lines 26002–26013, requires
the two test supports to be separated by at least their stated scale.
In (5) the constant sources overlap and every separation enters. The
separated coefficient therefore supplies no bound for this sum by itself.
[Test class](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L26002-L26013)

**CITED and PROVED.** For the flat oscillator one can subtract the
entire Gaussian covariance *before* estimating the remainder.
Let $P_b$ project onto exact lattice two-forms, with zero mode
omitted. The outline 1733–1763, 2019–2035 gives the projection and
the quadratic-density contraction. At unit lattice spacing its
three-colour kernel for energy normalized by $1/2$ is

$$
 C_b^{\rm osc}(B;z)=\frac{3}{2B^2}
   \sum_{\mu<\nu,\,\rho<\sigma}
     |P_b(0,\mu\nu;z,\rho\sigma)|^2 .
$$

The finite Gaussian square identity holds also at contact. Since
$P_b^2=P_b=P_b^*$, the sum over both base sites and orientations
is $\operatorname{tr}P_b=3(b^4-1)$. The rank at each nonzero
momentum is three. Thus $V_b^{\rm osc}=9(b^4-1)/(2B^2)$, in
agreement with row 1145. Its entire contribution to (5) vanishes
for every $B>0$. In (5) one may insert the actual $C_b-C_b^{\rm osc}$
without assuming that the interacting covariance is Gaussian.
[Exact projection](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1733-L1763) · [Gaussian square](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2019-L2035)

**PROVED on the calibrated sequence below.** In (5) one can discard
every two-mark sample for which a mark has no enclosing boundary
with all boundary plaquettes below a fixed threshold. The cost tends
to zero in the weighted, absolute integral in (S). The remaining
interiors can be integrated exactly with their boundary links held
fixed.

Fix $0<\delta<1$. Let $W_b,\widetilde W_b$ be two independent
copies of the full Wilson field at $B$. Use

$$
 C_b(B;z)=\tfrac12{\mathbb E}
 \big[(e(0)-\tilde e(0))(e(z)-\tilde e(z))\big].
$$

This also holds at $z=0$. Use lattice cubes in the maximum norm.
A boundary is good when every plaquette in its faces has
$a_p\le\delta$ in both copies. Set $J=2r$, with $r$ chosen below.
For marks at distance greater than $2(J+3)+1$ take concentric cubes
of radii $2+j$, $1\le j\le J$, at each mark. The two families
are disjoint. For the other marks use one family about 0, at radii
$\operatorname{dist}_\infty(0,z)+2+j$, so each cube encloses both marks.
At every late cutoff all these cubes embed in all four tori.

**CITED.** Row 1149, (23), checked in row 1150, gives for any
distinct marked plaquettes $S$ containing one common coordinate
direction
${\mathbb E}_{b,B}\exp(B\sum_{p\in S}a_p)\le z_B^{-|S|}$,
where $z_B=\int_{\mathrm{SU}(2)} e^{-B(1-\operatorname{tr}g)}dg$.
This is an annealed estimate on the full periodic Wilson measure.
The transfer proof removes the marked electric couplings and uses trace
Hölder. To see that $z_B\ge c(1+B)^{-3/2}$, integrate on
$0\le\theta\le(1+B)^{-1/2}$ in Haar angle coordinates.
There $1-\cos\theta\le\theta^2/2$ and
$\sin\theta\ge2\theta/\pi$. [Deletion bound](gap-solve4-astra62.md#9-local-estimates-from-the-homogeneous-long-cylinder) · [Check](gap-solve4-check-opus.md)

If every boundary of one family fails, choose one failed plaquette
and its copy on each boundary. The number of choices is at most a
constant $C_J$ because the radii in both cases are bounded in terms of $J$.
The $J$ choices have $2J$ direction incidences. Some direction
occurs at least $r$ times. Keep $r$ of those choices. Distinct
boundaries use distinct plaquettes. Apply the deletion bound in each
copy and multiply, using independence. The exponential Markov bound
and the union over choices give

$$
 {\mathbb P}_{b,B}(\text{no good boundary in a specified family})
       \le C_{J,\delta}(1+B)^{3r/2}e^{-r\delta B}.                 \tag{7}
$$

Keep the sample if each required family has a good boundary. The
two-mark integrand has absolute value at most $72$. A union over
at most two families bounds the discarded covariance at each $z$.
Write $C_b^{g}(B;z)$ for the unnormalized restriction of this
two-copy expectation. Form $V_b^{g}$ with the
same sum and volume factor as $V_b$. There are $b^4$ separations.
Consequently the absolute cost in (S) is at most

$$
 C_{L,J,\delta}\,n^4M^4 \exp[-r\delta\beta_K/2].                  \tag{8}
$$

Indeed the four volume costs sum to at most
$(1+L^8)[n^8+n^4M^4]$, and $M\ge n$. Absorb
$(1+B)^{3r/2}$ into a constant times $e^{r\delta B/2}$.
The remaining integral of $y e^{-r\delta y/2}$ is finite.

Here is the order of choices. On any calibration with
$\beta_K\to\infty$ and $\limsup K/\beta_K<\infty$, fix
$C_0>\limsup\log[(qsL^K)^4M^4]/\beta_K$. This is finite because
$M\le 2L^{6K+1}(1+\beta_K)$. Take $r\delta/2>C_0$. Then (8)
tends to zero, simultaneously for both $t$. The first-passage
sequence of check 1831 and `PurIo.coupling_limits_at_offset`
has this growth under its hypotheses (strictly increasing passages
and a fixed cutoff offset). Its $\beta_K/(K\log L)$ limit is
$11/(3\pi^2)$. More generally the lower drift in CA-I 56343–56359
gives $\beta_K\ge u_K+\lambda_\sharp K-c_5$ on a run from
$\beta_K$ to $u_K>0$. With common constants and $\lambda_\sharp>0$
this suffices whenever such runs are supplied. A witness subsequence
alone gives (8) on that subsequence. The implication from the full (S)
does not require this growth condition. [Lean calibration](../lean/gapchain/GapChain/PurIo.lean#L348-L356)

On kept samples choose the outermost good boundary in each family.
The choice event reads that boundary and larger boundaries only.
Condition on all links outside its interior, in both copies.
An interior link has both ends in the cube and at least one strictly
inside it. Each plaquette using such a link lies in the cube. Its
other links are interior or boundary links. The conditional density
is consequently the fixed finite Wilson integral with the displayed
boundary links. For the distant marks the interiors share no
plaquette, so their conditional laws factor. For close marks use
the joint conditional integral in the one enclosing cube.
This proves the stated elimination on the actual Wilson measure.
It makes no assumption about the probability law on the good
boundary links, including correlations of two distant boundaries.

One can identify which boundary statistics survive. On each selected
shape write $m_0,m_z$ for the conditional means of the two marked
energies in the first copy and $k$ for their conditional covariance.
Use tildes for the second copy. The conditional mean of the two-mark
integrand is

$$
 \tfrac12\big[k+\tilde k+
           (m_0-\tilde m_0)(m_z-\tilde m_z)\big].                  \tag{8a}
$$

Expand the product in the two-copy formula. The mixed-copy terms
factor because the two interior laws are independent given the
exterior. For distant marks the two interiors also factor within
each copy, so $k=\tilde k=0$. All terms in a single-mark mean that
are constant for that shape cancel before averaging the exterior.
For close marks the two conditional covariances in (8a) are retained.
There are only a bounded number of close separations per site at fixed $J$.

Each mean depends on its boundary links only through holonomies of
loops on that boundary. In fact a gauge transformation at the boundary
vertices preserves the conditional mean by a Haar change of the
interior links. Choose a boundary spanning tree. Transport along it
sets every tree link to the identity. Each remaining link is then the
holonomy of a walk from the root to its tail along the tree, through
the link, and back along the tree.
All these walks lie in one embedded cube. Thus the distant part
of (8a) needs correlations of nonconstant functions of bounded loops
at both marks. Their joint law can still depend on the size of the torus.

It now suffices to prove (S) for the kept two-mark integrals with
right side $a_t/16$. Use (8) to pay the other $a_t/16$.
If the exact reference curvature in (3) is used too, one may
allocate $a_t/32$ to each of these two changes and $a_t/16$
to the comparison between the kept part and that reference.
All bounds here are upper bounds on the absolute error.

**PROVED, finite boundary tests.** At fixed $J$, none of the
conditional integrals on a kept boundary needs arbitrary resolution
in its boundary links. For both copies collect their real quaternion
coordinates into $h\in[-1,1]^D$, with $D$ bounded in terms of $J$.
Let $m_B(h)$ be the conditional expectation of the bounded two-mark
integrand on a specified choice of boundaries. Extend the interior
Wilson action in the boundary coordinates as a polynomial, using
quaternion conjugation for a reversed link. At real $h$ in the
whole cube its Boltzmann weight is positive. The marked observable
uses only interior links.

If complex coordinates $z$ are within $\rho=\gamma_J/(1+B)$ of
a real $h$ in the cube, then
$|B(A(z)-A(h))|\le\log(3/2)$. To choose $\gamma_J\le1$, take
a bound for the sum of the absolute partial derivatives of the
action on the closed unit neighbourhood of the cube, over the
compact interior link space and the finite list of shapes.
The bound also covers the sum of the two replica actions.
The integrand at $z$, divided by its value at $h$, is then
within $1/2$ of one for the Boltzmann factor. Hence the denominator
has modulus at least half the real denominator. The ratio $m_B(z)$
is holomorphic there and bounded by three times the bound on the
marked observable.

Set each boundary coordinate to $(w+w^{-1})/2$. For
$\lvert\log\lvert w\rvert\rvert\le\theta=\rho/4$, its distance from the real interval
is at most $e^\theta-1\le2\theta$. Cauchy's formula on the product
of annuli bounds the Laurent coefficient at $k\in\mathbb Z^D$ by
$C e^{-\theta\sum_i|k_i|}$. Truncating to $|k_i|\le m$ costs at
most $C_J\theta^{-D}e^{-\theta m}$ on the unit circles, by a union
over the discarded coordinates and geometric summation. The function
is invariant under each $w\mapsto w^{-1}$. The truncated sum is a
real polynomial in the original coordinates, of degree at most $m$
per coordinate, since $w^j+w^{-j}$ is a polynomial in $w+w^{-1}$.
Choose the least $m$ making the bound at most
$M^{-9}(1+B)^{-3}$. Its order is
$O_J((1+B)\log[M(2+B)])$.

Keep the boundary selection indicators exact. Each sample selects
at most one choice, so the same approximation error bounds the change
in each kept expectation. The volume factors above cost at most
$C_L M^8$. Integrating against $y$ costs at most
$\int_0^\infty y(1+y)^{-3}dy=1/2$. Therefore the entire polynomial
replacement costs $O_L(M^{-1})$ in (S), including all separations.
On the first-passage sequence the degree is $O_J(K^2)$ on any
fixed bounded window of bare shifts. This is a degree bound. The
moments under the four boundary laws still need a signed comparison.

## An exact identity for the remaining covariance

**PROVED.** There is a second way to evaluate the integrand of (5).
It separates force correlations from single local expectations, at
every $b\ge3$, $B\ge0$. Use the round metric on each unit quaternion. Put
$g_\ell=|\nabla_\ell A|^2$, $G=\sum_\ell g_\ell$, and
$H_1=\sum_\ell\nabla_\ell A\cdot\nabla_\ell G$. Then

$$
 144\,V_b(B)=12\,{\mathbb E}G-B\,{\mathbb E}H_1
                         +B^2\operatorname{Var}(G).                 \tag{9}
$$

To prove it, let $P=6b^4$ be the plaquette count. Each plaquette
trace is a linear function on each of its four link spheres.
The Laplacian on the unit three-sphere sends each linear coordinate
to minus three times itself. For instance the Euclidean coordinate
is harmonic and equals $r$ times its restriction to the sphere.
The radial part of the four-dimensional Laplacian gives the factor
three. Hence $\sum_\ell\Delta_\ell A=12(P-A)$. Integrating
$\operatorname{div}_\ell(f e^{-BA}\nabla_\ell A)$ on each sphere,
and using the same identity at $f=1$ to centre it, gives

$$
 12\operatorname{Cov}(A,f)+B\operatorname{Cov}(G,f)
       ={\mathbb E}\sum_\ell\nabla_\ell A\cdot\nabla_\ell f .
$$

Take $f=A,G$ in turn and eliminate $\operatorname{Cov}(A,G)$.
This proves (9), including its contact terms. At two distinct links with no
common plaquette, the local version gives
$9\operatorname{Cov}(a_\ell,a_{\ell'})=B^2\operatorname{Cov}(g_\ell,g_{\ell'})$.
Here $a_\ell$ sums the six plaquette deficits at $\ell$. Indeed
$\Delta_\ell A=3(6-a_\ell)$, and the derivative on the right vanishes
if the inserted function is independent of that link. Apply this
first to $a_{\ell'}$, then to $g_\ell$ at $\ell'$.

There is actual volume-uniform control of one local fluctuation.
Let $R\in[0,6]$ be the length of the sum of six oriented staples
at a link, and let $\tau=6-a_\ell$. Rows 1941 and 1944 give the
conditional one-link law $\tau=R z$. Here $z\in[-1,1]$
has density proportional to $e^{BRz}(1-z^2)^{1/2}$ given the
other links. Then

$$
 \sup_{b\ge3}
 \left|B^2 {\mathbb E}_{b,B}
      \operatorname{Var}(\tau\mid\hbox{other links})-\tfrac32\right|
 \longrightarrow 0.                                                \tag{10}
$$

For $w=BR>0$, the variable $Y=w(1-z)$ has density proportional
to $e^{-Y}Y^{1/2}(2-Y/w)_+^{1/2}$ on the positive half line.
Here $B^2\operatorname{Var}(\tau\mid\cdot)=\operatorname{Var}(Y)$.
For $w\ge1$ the normalizer is bounded below by the integral on
$[0,1]$ of $e^{-Y}Y^{1/2}$. All moments through order two are
dominated there and on the tail by the corresponding gamma integrals.
For $w\le1$, $0\le Y\le2$, including the zero-field case by
continuity. The variances are bounded uniformly. As $w\to\infty$
the variance tends to $3/2$, since integration by parts gives the first
two moments of the limiting gamma law as $3/2$ and $(3/2)(5/2)$.
On $R\le3$, the six deficits sum to $6-\tau\ge3$.
All six faces contain the link direction. Row 1149, (23), bounds this
event by $z_B^{-6}e^{-3B}$, uniformly in $b$. On $R>3$ the
one-link variance limit is uniform since $w>3B$. This proves (10).

**ARGUED.** Formula (9) gives a concrete remaining comparison.
Away from contact it concerns correlations of gauge forces at two
links. The result (10) controls a single-link fluctuation per link.
Its error has no $b^{-4}$ gain. I could not control the signed
finite-volume difference of the local expectations in (9) and the
force covariance at the precision of (S).

## Strength of the input and checks

**PROVED.** An endpoint pressure bound leaves the absolute source cost
in (S) free, even for positive, normalized Laplace integrals with the
same endpoint and ultraviolet constant. Fix $B_0>0$. For example,
the normalized spectra $(1+m e^{-BE})/(1+m)$ with $E>0$ realize
any log mass in $(-\log(1+m),0)$ at $B_0$. Take $m$ large and
choose energies at the finitely many sides to attain the two prescribed
decreases, successively if a side coincides. Use any fixed positive
energy at the other sides. The bulk pressure is zero and all the
ultraviolet masses are $1/(1+m)$. This supplies passing endpoint
data in the comparison class.

Put $a=e^{-B_0}$ and $z=e^{-B}$. The positive four-level spectra with partition
polynomials

$$
 P(z)=2+2z+2z^2+2z^3,\qquad
 Q_a(z)=2+(2-a)z+(3+a)z^2+z^3
$$

have the same normalizer $8$ at $B=0$. The difference $Q_a-P$ is
$z(1-z)(z-a)$, which vanishes at $0,1,a$ and is negative on
$0<z<a$. Thus $H_0(y)=\log[Q_a(e^{-B_0-y})/P(e^{-B_0-y})]$
vanishes at both ends of the positive source ray and is nonzero
inside. Its derivatives decay exponentially at infinity.
Integration by parts gives $\int_0^\infty yH_0''(y)\,dy=0$.
Its absolute curvature cost is strictly positive. If $H_0''$
vanished identically, both endpoint values would force $H_0=0$.
Taking tensor powers multiplies this cost by any positive integer.
One may multiply the mass on every cube by the same power of $P/8$
and use $Q_a/8$ in its place on the $Ln$ cube. At $B_0$ and
at infinity these factors agree on all sides. The pressure step
and its ultraviolet endpoint are preserved, while the discrepancy
curve acquires a multiple of $H_0''$. Its absolute cost grows
without bound by the reverse triangle inequality. This proves that
the source norm is a strictly stronger test at a given cutoff in
the positive Laplace class. Equation (9) and the boundary
construction use the Wilson action itself.

**Checks.** The proof uses no sampled or floating-point values.
Run `sh ym4d-cub6/replay.sh` from the lane folder. With Lean 4.36.0
and `import Init`, the kernel checked the fold algebra, the affine
site-count cancellation, the quarter budget, the coupling ratio from
the cross test, the product identity in (8a), the elimination in (9),
and the polynomial example.
Each checked theorem reports only
`propext`, `Classical.choice` and `Quot.sound`. The trusted base for
these symbolic checks is the Lean kernel and those standard axioms.
No compiled evaluator is used as a proof rule. The measure,
calculus and Wilson estimates are hand arguments by Codex, pending
cross-provider check. Row 2034 concerns row 2032.

## Summary

**PROVED given the susceptibility comparison.** The two increments
satisfy (6) with the thermodynamic pressure as their common bulk
coefficient. The finite-source-interval test suffices as well. The
coarse cross test supplies the coupling ratio when it is not already
part of the calibration.

**PROVED.** The fixed Wilson reference supplies the required pole in
weighted absolute curvature, including its zero-mode logarithm.
Common winding weights and the changes in (4) have controlled cost.
The full Wilson calculation removes common periodized covariances and
the exact free-oscillator susceptibility. On the specified calibrated
sequence, (8) pays for the absence of good bare boundaries. At distant
pairs only products of differences of local loop responses survive.
Their law still contains the finite-volume response.

**GUESSED.** The retained, interacting covariance meets the budget.
I have neither its signed estimate nor a Wilson counterexample.
The argument gives no WRAP-H estimate for renormalization histories
and moves no band endpoint.

RESULT: Equation (6) follows from the named susceptibility comparison at the stated calibration, with $f_K=p(\beta_K)$. Its reference response and bare-boundary error are proved. The interacting susceptibility comparison, the unconditional calibrated step and CUB-SEED remain open.
