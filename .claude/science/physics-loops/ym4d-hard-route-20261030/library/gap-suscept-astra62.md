# Repo search

Row 2049. Research at `c40b33e08`, by Codex on the Mac mini. This
note grants no status. The target-specific prior file is absent.
The [November 8 search](prior/repo-search-2026-11-08.md) covered main
and PRs 10114, 10133, 10134 and 10141. I checked its finite-clock
note at 79–94 and its Dirichlet Maxwell note at 120–145. Both use
different measures from periodic Wilson SU(2). Main at `8b11ae2bb9`
also has `research/mass-gap/library/gap-twist-port.md`, 73–75 and
103–109. It leaves wrapping activities on the twisted torus open.
The soft-route return note `PROBABILITY_SENSITIVE_RETURN_ASTRA.md`
has the same blob in PRs 10114 and 10133. Lines 515–518 ask for
all-order trace estimates. In PR 10134,
`parts/upper-chain.md` 343–348 allows a physical-volume error.
In PR 10141 at `a2f6a430e2`, `research/ym4d/library/in1.md` 205–216
still needs the loaded-label sum. A new phrase search on main, those
four PRs and the PR 10144 snapshot, outside this lane, found no named
comparison. The pinned registry, open-core and l17c have no separate
owner of (S).
The Lean calibration is in `lean/gapchain/GapChain/PurIo.lean` 348–356.
Rows 1930/1932 give the consumer. Rows 1934–1939 study wrapping
histories. Check 1939 leaves a history eligibility case open.

## Outcome and sources

**PROVED given (A).** A bound on cumulative action distributions at
one bare coupling gives row 2035's susceptibility comparison. I prove
the bound at the small-energy end and pay for the high-energy end
uniformly. The signed comparison on the intervening interval remains
open. I also control the size dependence of the zero-mode logarithm
and re-derive the cancellation of the quadratic size term at one loop.
Row 2041's measurements leave the comparison unresolved.
[Remaining input (A)](#one-remaining-input) ·
[Logarithmic finite part](#size-dependence-of-the-logarithmic-finite-part) ·
[Quadratic term](#check-of-the-quadratic-size-term-at-one-loop)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of their text, give the shifted Haar density in CA-I 405–421,
452–480 at `31a47c543775`. I use their finite-source differentiation
and constant-shift identity, outline 327–350, 384–392. Outline
31941–31953 says the one-loop normalization “requires the actual
lattice determinant/trace calculation”. CA-I 3898–3917 credits
Tadeusz Bałaban's CMP 109 and 116 papers. CA-I 56343–56368 and
56425–56441 give hypotheses for the flow and mark its incomplete
steps. These are background-action estimates. The test below uses
the bare Wilson law and the pole specified by row 2035.
[Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) ·
[CA-I index](sa-index/ca-4.12-4.19/README.md) ·
[Outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L327-L350) ·
[Complete account](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56343-L56368)

## A comparison at one bare coupling

Take the odd integer $L>11$, $s=2L^m$ with $m\ge1$, and $q=L^i\ge256$.
Work separately at $t=s,qs$ on the calibrated sequence $\beta_K\to\infty$.
Set $n=tL^K$, $M=2L^{6K+r_K}$, where $r_K$ is the least
nonnegative integer with $L^{r_K}\ge 1+\beta_K$. Let $x_t=\bar g(t)^2$
be the canonical squared coupling at that physical side. Write $\beta=\beta_K$,
$u=4/x_t$, $d=11\log L/(3\pi^2)$ and $a=3d/(2u)$. All three
parameters $u,d,a$ are positive and fixed as $K$ grows. The coefficients
on the sides $b=(Ln,n,LM,M)$ are $c=(1,-1,-w,w)$, $w=(n/M)^4$.
They obey $\sum c_b=\sum c_b b^4=0$. On side $b$ let
$A_b=\sum_p(1-\operatorname{Re}\operatorname{tr}U_p)$, with
$\operatorname{tr}1=1$. Write $F_b(B)=\log Z_b(B)=\log\int e^{-BA_b}dU$
for product Haar probability and $V_b(B)=F_b''(B)$ for the variance
of the total action. The requested estimate is
$$
 \int_0^\infty y\left|\sum_b c_b V_b(\beta+y)+\frac{3d}{(u+y)^3}\right|dy
 \le a/8                                                        \tag{S}
$$
at each $t$ for every sufficiently late $K$.
[Row 2032](gap-step1-cub-astra62.md) · [Check 2034](gap-step1-cub-check-opus.md) ·
[Row 2035](gap-cub6-astra62.md) · [Guide 2041](gap-suscept-guide-astra62.md)

Use independent copies $A_b,A'_b$ at each side, all at the **one**
bare coupling $\beta$. Set
$$
 S=\sum_b(A_b+A'_b),\qquad Q=\tfrac12\sum_b c_b(A_b-A'_b)^2.
$$
Let $\mu$ be the law of $S$. Let $\xi([0,E])=\mathbb E[Q\,1_{S\le E}]$.
Use convolution on the nonnegative real line. Introduce the two positive
densities
$$
 h(r)=\tfrac{3d}{2}r^2 e^{-ur},\qquad
 g(r)=\frac{r\,1_{0<r<1/u}}{2(1+\log(1/(ur)))^{3/2}}
 \quad (g=0\text{ outside its indicated interval}).
$$
Define the signed cumulative mass $H(E)=(\xi+\mu*h)([0,E])$
and the positive cumulative mass $J(E)=(\mu*g)([0,E])$.

**PROVED.** Let $\mathcal L$ denote the Laplace transform. At every
$y\ge0$, the error inside the absolute value in (S) equals
$\mathcal L(\xi+\mu*h)(y)/\mathcal L\mu(y)$.
Indeed weighting all eight copies by $e^{-yS}$ shifts each Wilson
coupling to $\beta+y$. The independent-copy square gives its variance
exactly. Also $\mathcal Lh(y)=3d/(u+y)^3$. The comparison now concerns
a cumulative action distribution. It has no two-point insertions at
variable coupling.

The envelope has unit cost. By nonnegativity and direct integration,
$$
 \int_0^\infty y\,\mathcal Lg(y)\,dy
 =\int_0^{1/u}g(r)\,r^{-2}dr=1 .
$$
The last equality follows on putting $v=1+\log(1/(ur))$. In particular
a bound $|H(E)|\le (a/16)J(E)$ up to an energy $T$, including $T$,
controls the part of the signed measure on $[0,T]$. Beyond $T$ its
restricted cumulative mass is constant, while $J$ increases. For
$y>0$, integration of the cumulative masses against $y e^{-yE}dE$
therefore bounds this part of the error by $(a/16)\mathcal Lg(y)$.
The same bound at $y=0$ follows by continuity. The weighted absolute
cost is at most $a/16$.

### The high-energy part, uniform in the cutoff

**PROVED.** Put $W=2\sum_b b^4$. For late $K$ the smallest side is $n$.
There is an absolute $C>1$ such that for $\beta\ge2$, with
$$
 D=C+6\log(\beta)/n,\qquad T=16DW/\beta ,
$$
the part of $\xi+\mu*h$ on $(T,\infty)$ costs at most
$$
 576\,W^2 T^{-2}e^{-3DW}+2a e^{-3DW}+a e^{-uT/2}.                 \tag{1}
$$
Cost means the integral of $y$ times the absolute transform divided by
$\mathcal L\mu(y)$. This bound tends to zero. On the first-passage
calibration, $D$ stays bounded. The sublevel test only needs energies
per site of order $1/\beta$ or smaller there.

Here is a proof with an order of choice for $C$. On a torus with $V=b^4$
sites fix a spanning tree to one. Haar changes of variables leave
$3V+1$ independent Haar links before the action is inserted. Requiring
each angle to be at most $\beta^{-1/2}$ costs at least
$(c_0\beta^{-3/2})^{3V+1}$, $c_0=8/(3\pi^3)$. Integrate the angle
density $(2/\pi)\sin^2\theta$ using $\sin\theta\ge2\theta/\pi$.
The bi-invariant distance satisfies the triangle inequality. Each
plaquette then costs at most $8/\beta$, since $1-\cos r\le r^2/2$.
Thus $Z_b(\beta)\ge e^{-48V}(c_0\beta^{-3/2})^{3V+1}$.

For an upper bound choose the temporal forest with one seam per line.
Set its links to one, and keep only the temporal plaquettes off that
seam. This increases the integral. Each spatial link now starts a chain
of $b-1$ temporal differences. Integrating from its free end gives
$z_{\beta/2}^{3b^3(b-1)}$, where $z_v$ is the one-link Wilson mass.
In angle coordinates $1-\cos\theta\ge2\theta^2/\pi^2$ and
$\sin\theta\le\theta$ give $z_{\beta/2}\le C_0\beta^{-3/2}$,
$C_0=\pi^{5/2}/2$. Hence
$$
 \log[Z_b(\beta/2)/Z_b(\beta)]
 \le b^4(48-4\log c_0+3\log C_0)+(9b^3+3)\log(\beta)/2 .
$$
Take $C=49-4\log c_0+3\log C_0$. Multiplication on the eight copies
gives $\mathbb E_{\beta}\exp(\beta S/2)\le e^{DW}$. Markov's inequality
now gives $\mu(S>T/4)\le e^{-DW}$ and $\mu(S>T/2)\le e^{-3DW}$.
In these probability formulas $\mu(S>z)$ denotes the mass above $z$.
For every $y\ge0$, divide the upper-tail integral at $\beta+y$ by
the contribution of $S\le T/4$ to its normalizer. This gives
$$
 \mathbb P_{\beta+y}(S>T/2)\le 2e^{-3DW-yT/4}.
$$
Since $|Q|\le72\sum b^8\le18W^2$, integration proves the first
term of (1). For the positive convolution, $S+r>T$ implies
$S>T/2$ or $r>T/2$. The first event costs at most
$2e^{-3DW}\int y\mathcal Lh(y)dy=2a e^{-3DW}$.
For the second event the cost is
$\int_{T/2}^\infty h(r)r^{-2}dr=a e^{-uT/2}$.
Finally $M\ge2(1+\beta)L^{6K}$ gives $T\to\infty$ and
$W^2T^{-2}e^{-3DW}\to0$. Both fixed physical sides obey this bound.

### The bottom of the energy distribution

**PROVED at fixed lattice side.** Let $f_b$ be the Haar density of the
total Wilson action near zero, with $b\ge3$ fixed. Set
$p_b=(9b^4-3)/2$. There are $l_b>0$, $j_b\in\mathbb R$, and $e_b>0$
such that for $0<v<e_b$,
$$
 f_b(v)=v^{p_b-1}\{l_b\log(1/v)+j_b+O_b(v^{1/4})\}.              \tag{2}
$$
The finite part matters. The weaker leading equivalent of row 1143 does
not bound the absolute tail in (S). I use the local slice of row 1827,
(8)–(9), to get the density and the error before taking a Laplace
transform. This proof uses no coefficient of order $g^2$.

In the quotient by based gauge transformations there are $9b^4+3$
coordinates. Flat orbits correspond to four commuting holonomies.
There are sixteen central tuples. At any other flat tuple the common
axis has two parameters and the four angles have four. In the neutral
colour the flat curl modulo gradients leaves these angle directions.
In the charged colours, at least one shifted momentum component is
nonzero. Exterior multiplication by that momentum has a contraction
by its adjoint divided by its squared length. This proves exactness
of the charged complex. The two global rotations of the axis survive
basing. The normal Hessian is thus positive and has rank $2p_b$.
On compact patches of this regular locus, normal coordinates give a
density $v^{p_b-1}(j+O_b(\sqrt v))$. Indeed the action in the normal
variables is a positive quadratic form with smooth matrix depending on
the variables. Multiplication by its positive square root straightens
it near zero. Evaluate the smooth density on the sphere of radius
$\sqrt v$. A finite partition of unity sums these patches.

Near each centre the transverse, mean-zero coordinate $z$ has dimension
$D_0=9(b^4-1)$. The constant links give a real $3\times4$ matrix $B$.
The quaternion commutator makes the action at $z=0$ exactly
$c\sum_{i<j}|B_i\times B_j|^2$, $c>0$. Translation invariance
kills the linear term in $z$. The Hessian in $z$ is positive at the
origin by the nonzero Fourier modes, hence positive on a smaller
chart. Taylor's integral remainder and the same square-root change
give this quartic plus $|z|^2$ exactly, with a smooth positive density.
Use a smooth central cutoff, equal to one near the centre and supported
strictly inside the chart. Extend its density by zero. The regular
patches cover the remaining flat set. Off all these patches the
action has a positive minimum.

Write $B=v^{1/4}X$. Polar integration in $z$ for the density at $v$
gives the power $v^{D_0/2+3-1}=v^{p_b-1}$ and a weight proportional
to $(1-c\sum_{i<j}|X_i\times X_j|^2)_+^{D_0/2-1}$. Replacing the
smooth chart density on that sphere by $f(v^{1/4}X,0)$ costs
$O_b(\sqrt v(1+|\log v|))$ after division by the power. The
following radial count proves the logarithmic volume bound used here.

For squared singular values $x>y>z'>0$ of $X$, row 1827, (9), gives
the angular measures and Jacobian proportional to
$(x-y)(x-z')(y-z')\,dx\,dy\,dz'$. Put $s=\sqrt{x}$,
$h_1=xy$, $h_2=xz'$. Then
$\sum_{i<j}|X_i\times X_j|^2=h_1+h_2+h_1h_2/s^4$. The transformed
radial measure, up to a constant, is
$$
 \frac{ds}{s}(h_1-h_2)(1-h_1/s^4)(1-h_2/s^4)\,dh_1dh_2,
 \qquad 0<h_2<h_1<s^4 .
$$
For $s$ above a fixed $s_0$, the positive part restricts $h_1,h_2$
to a fixed compact interval. Its exponent $D_0/2-1$ exceeds one.
Consequently the density factor in $h_1,h_2$, including the positive
part, differs from its $s=\infty$ limit by $O_b(s^{-4})$ in absolute
integral. That limit has positive mass. The two smaller singular
values of $X$ are then $O_b(1/s)$. Replacing the chart density by its
value on the rank-one matrix $v^{1/4}s\Omega$ costs
$O_b(v^{1/4}/s)$, where $\Omega$ carries the left and right angular
variables. In the $O_b(s^{-4})$ difference of radial weights one can
also replace $f(v^{1/4}s\Omega,0)$ by $f(0,0)$ at integrated cost
$O_b(v^{1/4})$, using the Lipschitz bound. For $s<s_0$ the domain
is bounded and the same replacement costs $O_b(v^{1/4})$.
These replacements leave a constant plus a positive multiple of
$\int_{s_0}^\infty \overline f(v^{1/4}s)ds/s$, with the bar denoting
the angular mean on rank-one matrices. The integrand has compact support
at large $v^{1/4}s$. At zero, $\overline f(r)-f(0,0)=O_b(r)$.
Change variables to $r=v^{1/4}s$ to get
$f(0,0)\log(1/v)/4$ plus a constant and $O_b(v^{1/4})$. This proves
(2), including its positive logarithmic coefficient.

**PROVED.** At each fixed $K$, there is $E_-(K,t)>0$ such that
$|H(E)|\le(a/16)J(E)$ for every $0\le E\le E_-$. This includes
the contribution of the logarithmic zero mode. The proof gives a
separate $E_-$ for each set of sides. No uniform flat chart is needed.

Let the eight exponents in (2) be $p_i$, with equal entries within
each pair, and put $P=\sum_i p_i$. Use $A_i=Ez_i$ on
$\Delta=\{z_i\ge0,\ \sum_i z_i\le1\}$. Let
$q(z)=\tfrac12\sum_b c_b(z_b-z'_b)^2$. For all sufficiently small
$|h'|$ one has the exact identity
$$
 \int_\Delta q(z)\prod_i z_i^{p_i+h'-1}\,dz=0.                    \tag{3}
$$
Indeed, under the normalized simplex density, the mean of
$(z_b-z'_b)^2/2$ is
$(p_b+h')/[(P+8h'+1)(P+8h'+2)]$. To see this, integrate independent
unit-rate gamma variables of shapes $p_i+h'$ and an additional
variable of shape one. Write each as the total times its fraction.
The Jacobian is the eighth power of the total. The fractions are
independent of that total, whose second moment is the denominator.
For the two equal shapes the mean of half the squared difference
before division by the total is their common variance $p_b+h'$.
The gamma mean and variance follow by integration by parts.
The weighted sum vanishes since $p_b=(9b^4-3)/2$ and $\sum c_b=\sum c_b b^4=0$.

Set $m=\log(1/E)$. The product of (2) on this simplex, with the
tilt $e^{-\beta E\sum z_i}$, has leading weight proportional to
$E^P\prod z_i^{p_i-1}$. The polynomial in $m$ above this weight
starts with $m^8+m^7\sum_i(j_i/l_i-\log z_i)$.
Errors after integration against $1$ or $q$ are $O_K(m^6)$.
Indeed all products of the eight logarithms are integrable against
$\prod z_i^{p_i-1}$, the density errors are $O_K(E^{1/4})$, and the
tilt differs from one by $O_K(E)$. Equation (3) at zero removes
$m^8$ from the marked integral. Its derivative at zero removes the
sum of logarithms at order $m^7$. Dominated differentiation follows
by reducing each positive exponent slightly. The denominator has a
positive leading coefficient. Thus for all small $E$,
$$
 |\xi([0,E])|\le C_K\mu([0,E])\,E^2/m^2,qquad
 \mu([0,E])\sim C'_K E^P m^8,\quad C'_K>0 .                       \tag{4}
$$
The reference $\mu*h$ costs at most $(d/2)E^3\mu([0,E])$ there.
For $E<1/u$, integrate $g(r)\mu([0,E-r])$ on $[E/4,E/2]$.
The result is at least $c_{K,u}\mu([0,E])E^2/m^{3/2}$ for all
small $E$. Here $\mu([0,E/2])/\mu([0,E])\to2^{-P}$, by (4).
The ratio $|H|/J$ therefore tends to zero. To fix the lower cut,
first take the constants in (4) and the lower bound for $J$, and a
radius on which both hold. Choose $m_0\ge2$ with $e^{-m_0}$ inside
this radius and below $T/2$, such that
$(C_K/c_{K,u})m_0^{-1/2}+[d/(2c_{K,u})]e^{-m_0}m_0^{3/2}\le a/16$.
Both terms decrease for $m\ge m_0$. Set $E_-=e^{-m_0}$.

**PROVED, absolute large-source tail.** There is also a direct check
in the source variable. At fixed $K$ write
$k_b=j_b/l_b-\Gamma'(p_b)/\Gamma(p_b)$ and
$k_D=\sum_b c_b k_b$. Then, as $B\to\infty$,
$$
 \sum_b c_b\operatorname{Var}_{b,B}(A)
 =\frac{k_D}{B^2\log^2 B}
    +O_K\!\left(\frac1{B^2\log^3 B}\right).                      \tag{5}
$$
In fact the transform of (2) is
$l_b\Gamma(p_b)B^{-p_b}(\log B+k_b)$ up to
$O_b(B^{-p_b-1/4})$. Its first two derivative errors cost an
additional $B^{-1}$ and $B^{-2}$ respectively. These bounds follow
by integrating $v^j e^{-Bv}$ times the density error for $j=0,1,2$.
The complement of the small-energy interval costs exponentially little
at each fixed side, since the full energy is bounded.
Logarithmic differentiation gives
$B^2 F_b''(B)=p_b-(\log B+k_b)^{-1}-(\log B+k_b)^{-2}+O_b(B^{-1/4})$.
Both $p_b$ and the common inverse-log term cancel.
Equation (5) gives a finite absolute tail in (S) at every cutoff.
For $Y\to\infty$ at fixed $K$ its cost on $y>Y$
is $|k_D|/\log Y+O_K(1/\log^2Y)$, since $B=\beta+y$ and the pole
costs $O(1/Y)$. This is an absolute estimate. Row 2035's finite-interval
test uses a signed endpoint identity. The constants in (5) can depend
on all four sides.

### One remaining input

**Named input.** On each specified calibrated pair and all sufficiently
late cutoffs, the cumulative Wilson action distribution obeys
$$
 \left|\mathbb E_\beta[Q\,1_{S\le E}]
          +\int_0^E h(r)\,\mathbb P_\beta(S\le E-r)\,dr\right|
 \le \frac{a}{16}\int_0^E g(r)\,\mathbb P_\beta(S\le E-r)\,dr,
 \qquad E_-\le E\le T.                                            \tag{A}
$$
All eight distributions here are at one bare coupling. The endpoints
are chosen above before testing the comparison. In particular there is
no fit to the susceptibility. The input uses only scalar action laws.
For example, if $P_b$ is the single-copy action law, the pair law is
$P_b*P_b$. Its marked measure is
$(v^2P_b)*P_b-(vP_b)*(vP_b)$, where $vP_b$ denotes weighting by
the energy. Multiply by $c_b$, convolve with the other three pair laws,
and sum to obtain $\xi$. This follows by expanding the pair square.

**PROVED from (A).** Equation (4) supplies the interval below $E_-$.
The cumulative estimate on $[0,T]$ costs $a/16$. Take $K$ late
enough that (1) costs at most $a/16$ at each of the two fixed sides.
The triangle inequality now gives exactly (S), with allowance $a/8$.
With the calibration $0<x_{qs}\le2x_s$, row 2035 and the checked
implication in row 2034 give (6) and the negative cubic step.
This is a conditional proof. Neither (3) nor (5) asserts (A) on
the extensive energy range.

**PROVED, strength of the test.** The cumulative bound supplies a
pointwise constraint at $y=0$, including an error at most
$36W^2e^{-3DW}+2e^{-3DW}\mathcal Lh(0)+\int_{T/2}^\infty h(r)dr$
from the discarded part. This follows from the proof of (1) before
integration in $y$. The constraint for the kept part is
$(a/16)\mathcal Lg(0)$. An absolute integral with weight $y$ does
not give such control. For a concrete positive action law let the
slot with coefficient $-1$ have a Poisson number of independent
exponential jumps of rate $u$, with Poisson mean $a$. Its normalized
transform is $\exp[a(u/(u+y)-1)]$. Its tilted variance equals
$2au/(u+y)^3=\mathcal Lh(y)$. Take the other slots constant.
Add to the slot with coefficient $+1$ an independent energy
taking values $0,N$ with odds $1:c$. Its added curvature is
$N^2 c e^{-Ny}/(1+c e^{-Ny})^2$. Integration by parts gives weighted
cost $\log(1+c)$, while the value at zero grows as $N^2$.
Choosing $\log(1+c)<a/8$ gives passing (S) with arbitrarily large
endpoint error. For fixed $N$, $H(T)\to H(\infty)$ and
$J(T)\to\int g$ as $T\to\infty$. Thus the cumulative test already
fails at its top cut for large $N$ and sufficiently large $T$.

The example can also have **bounded** energy. Condition the Poisson
sum, denoted by $X$, on $X\le R$. Its atom at zero has mass
$p=e^{-a}>0$ before conditioning. Write
$m_j(y)=\mathbb E[X^je^{-yX}]$, and $e_j(y)$ for the same integral
over $X>R$. Let $t=\mathbb P(X>R)$. Both unnormalized Laplace
denominators are at least $p$. Subtract their variance fractions.
The absolute difference is bounded by a constant depending on $p$
times $e_2+t m_2+m_1 e_1+t m_1^2$. Now
$\int y e_2\,dy=t$, $\int y m_2\,dy\le1$,
$m_1^2\le m_2$, and $e_1^2\le t e_2$.
Cauchy–Schwarz gives $\int y m_1 e_1\,dy\le t$.
The weighted change tends to zero, and the endpoint variance
converges by its finite second moment. Take $R$ large with the
strict margin above. This establishes strictness within positive
compact action laws. It makes no claim of a Wilson counterexample.

## Attack on the intermediate energies

**PROVED on the full Wilson measure.** The total action on every cube
of side $b\ge3$ has a density with
$$
 \|f_{b,B}\|_\infty\le C(1+B)/b^2,\qquad B\ge0 .                 \tag{7}
$$
In particular the distribution in (A) permits finite energy intervals
with a certified upper error on both sides of every cut. Rows 1707
and 1712 used sparse links for a different, two-period action-rank test.
Row 1712, §4, proposes Fourier control of the action. Rows 1536,
1941 and 1944 give the one-link tilt. I use their conditional law to
prove the upper density estimate needed here.

Select $m\ge b^4/7$ links in one direction so that no plaquette
contains two of them. Greedily select a link and remove at most its
six parallel neighbours and itself. Given the exterior of these links,
the nonconstant part of the action is a sum of independent negative
staple traces. For one of them the trace is $Rz$, $0\le R\le6$,
with density in $z$ proportional to $e^{wz}\sqrt{1-z^2}$, $w=BR$.
Here $R$ is the norm of the sum of its six staple quaternions.

First, $\mathbb E_{b,B}(1/R)\le C\sqrt{1+B}$. In a specified
staple choose its parallel link opposite the selected link. For
$b\ge3$ it occurs once and none of the five other staples contains it.
Freeze all other links. This opposite link has density relative to
Haar bounded by $C(1+B)^{3/2}$. Indeed its field strength is
$w'\le6B$ and the Haar cap of angular radius $(1+w')^{-1/2}$
about its mode costs at least $c(1+w')^{-3/2}$. On that cap the tilt
is at least $e^{w'-1/2}$. The selected staple is an isometric image of
this link. A ball of chordal radius $r\le1$ about any point of
$\mathbb R^4$ meets $S^3$ in Haar measure at most $Cr^3$. If nonempty,
it is inside a ball of radius $2r$ about one point of the sphere.
Use $|q-q'|=2\sin(\theta/2)$ and the Haar angle density.
It follows that $\mathbb P(R<r)\le \min(1,C(1+B)^{3/2}r^3)$.
Integrate $\mathbb P(1/R>v)$, splitting at $v=\sqrt{1+B}$.
This also rules out an atom at $R=0$.

For $X=(1+w)(1-z)$ the density is proportional to
$$
 e^{-wX/(1+w)}X^{1/2}(2-X/(1+w))_+^{1/2},\quad X>0 .
$$
It is unimodal. Its peak is bounded above, and the density on
$[1/2,1]$ is bounded below by a positive constant, uniformly in $w$.
For $w\ge1$ the denominator is bounded above by a gamma integral
and below by the integral on $[1/2,1]$. For $w\le1$ the support
lies in $[0,4]$ and the same interval gives the lower bound.
These arguments also bound the numerator's peak. Write $\phi$ for
the characteristic function of $X$. Subtract a fixed positive
multiple of the uniform law on that interval. The resulting mixture
gives $|\phi(v)|\le1-c\min(v^2,1)$ because the interval characteristic
function has modulus $|\sin(v/4)/(v/4)|$, below one off zero,
quadratic loss near zero, and limit zero at infinity. Unimodality
bounds the total variation of the density by twice its peak. Integration
by parts gives $|\phi(v)|\le C/|v|$. On $|v|\le1$ integrate the
Gaussian bound, on $1<|v|\le2C+2$ the fixed geometric bound, and
beyond that point integrate $(C/|v|)^m$. This proves
$\int|\phi(v)|^m dv\le C'/\sqrt m$ for $m\ge2$.

Conditional on the exterior, take the product of these characteristic
functions with their respective scales $R/(1+BR)$. Hölder with all
exponents equal to $m$, followed by the arithmetic-geometric mean
inequality, bounds its absolute integral by
$$
 \frac{C'}{\sqrt m}\,\frac1m\sum_{\ell}(B+1/R_\ell).
$$
Translation or reversal of a summand preserves its Fourier modulus.
Fourier inversion gives the same bound divided by $2\pi$ on the
conditional density. Averaging and using the bound on $1/R$ proves
(7). The proof does not assume independent staple lengths.

**PROVED, a finite sufficient test for (A).** The sum law $\mu$ has
density bounded by $U=C(1+\beta)/(LM)^2$, by (7) on its largest
summand and convolution with probabilities. Thus $H$ and $J$ are
Lipschitz with constants $U(18W^2+\int h)$ and $U\int g$.
Fix $E_-$ as above. For an explicit positive lower bound on $J(E_-)$
take $\rho=\min(1,\sqrt{E_-/(96W)})$. On the event that every link
angle is at most $\rho$, $S\le E_-/2$. Haar independence, $Z\le1$,
and the positive tilt give
$$
 j_* = e^{-\beta E_-/2}(c_0\rho^3)^{4W}
        \int_0^{\min(E_-/2,1/(2u))}g(r)dr\ \le J(E_-) .
$$
On any grid containing both endpoints of $[E_-,T]$, require
$|H(E_j)|\le aJ(E_j)/32$. Take the maximum spacing $\delta$ with
$$
 \delta U(18W^2+\textstyle\int h+(a/16)\int g)\le a j_*/32 .
$$
The Lipschitz bounds give (A) between grid points. All constants can
also be chosen from the cap and Fourier bounds in the preceding proof.
This is a sufficient finite test at each cutoff. Its size can grow
very fast. A sample of a few source directions supplies no upper bound
on this grid.

**PROVED, exact cancellation in the marked moments.** Row 1163 uses
moment matching for a vortex ratio and a thermal ratio. There is a
second way to attack these grid values. Take all copies under Haar,
and write $A_b$ for a single action there. For integer $j\ge0$ the
identity
$$
 \mathbb E_0[QS^j]=\sum_{k=0}^j {j\choose k}\,
    \mathbb E_0[S^{j-k}]\sum_b c_b\,\kappa_{k+2}(A_b)             \tag{8}
$$
follows by differentiating at zero. In fact the normalized transform
of $Q$ under $e^{zS}$ is the sum of the single-action second log
derivatives. The finite-source formula in the outline justifies
differentiation. Only the Taylor polynomial at zero is used.

In each cumulant of order $k+2$, root the first plaquette at a site.
The joint cumulant of a tuple vanishes if its graph of shared links
is disconnected. In that case the joint generating function factors
and the mixed derivative of its logarithm vanishes. A connected rooted
tuple of lattice plaquettes wholly inside $|x|_\infty<n/4$ in the
universal cover contributes the identical Haar cumulant on all four
cubes. Its projected links have precisely the old identifications.
There is one translate per site for each rooted tuple. Distinct tuples
in this patch have distinct projections with the root fixed. Removing
this same list at each side is exact since $\sum c_b b^4=0$. This
works at **every polynomial degree**. In particular
$\mathbb E_0[QS^j]=0$ when $4(j+3)<n$. Each connected tuple then
lifts inside the patch. Follow a spanning tree of its overlap graph
from the root. Origins of successive plaquettes differ by at most one
in each coordinate, and a vertex of a plaquette costs at most one
more. No additional periodic identification occurs within that range.

The remaining data in (8) are rational. Normalized traces are real
parts of quaternion products. On one Haar quaternion, a monomial with
an odd coordinate exponent integrates to zero. For exponents $2k_i$
its mean is
$\prod_{i=1}^4(2k_i-1)!!/[4\cdot6\cdots(4+2\sum_i k_i-2)]$.
To derive it, split a four-dimensional unit Gaussian into its
independent radius and direction, and use integration by parts on the
one-dimensional Gaussian and radial densities. Empty products are one.
Haar independence multiplies the single-link integrals.

This moment method applies on the middle interval without continuing
a high-temperature series. Smooth each threshold over a strip of width
$\epsilon$ by a linear ramp. The marked error at coupling $\beta$
is at most $18W^2 U\epsilon$. The convolution terms satisfy the same
strip bound with $18W^2$ replaced by $\int h$ or $\int g$. On
$[0,12W]$ the resulting functions of $S$, including $e^{-\beta S}$,
are Lipschitz. For the marked term the function multiplies $Q$.
A degree-$k$ Bernstein polynomial for any such function $f$ has
uniform error at most $12W\operatorname{Lip}(f)/(2\sqrt{k})$.
It is the expectation of $f(12W X/k)$, with $X$ binomial of mean
$kS/(12W)$. Apply Cauchy–Schwarz to the binomial variance.
Use a lower bound for $\mathbb E_0 e^{-\beta S}$ from the tree
estimate above when converting an unnormalized error. This specifies
finite Haar moment bounds at any prescribed accuracy and fixed
parameters. Convolving the smoothed ramp with $h$ or $g$ preserves
its Lipschitz bound multiplied by their masses. Exact rational
enclosures for any nonrational scalar data would be needed in a
kernel replay. I have no bound on the sum of the surviving large
connected tuples precise enough to certify the grid along the
calibrated sequence.

## Size dependence of the logarithmic finite part

**PROVED.** On four-dimensional cubes the finite part $k_b$ in (5)
has a common limit, with $|k_b-k_\infty|\le C b^{-2}$. Consequently
the entire explicit inverse-log contribution to the susceptibility
in (S) costs $O(n^{-2}/\log\beta)$, uniformly for late $K$.
This removes a size-dependent term from the actual Wilson saddle.
The analytic remainder in (2) still has a side-dependent constant.

Row 1830, (2), gives the two-term **mass** on a fixed rectangle and
bounds a first derivative. I used its central radial method above
for the action **density**. Row 2032, (5c), describes the charged
determinant on the regular flat set in five dimensions. I use the
corresponding four-dimensional determinant. The divergence to match
is logarithmic here. All limits in the matching argument first fix $b$.

Let $\lambda(p)=2\sum_{j=1}^4(1-\cos p_j)$,
$P_b=\prod_{m\ne0}\lambda(2\pi m/b)$ on the $b^4$ grid. For adjoint
holonomy angles $\theta\in[-\pi,\pi]^4$ put
$$
 U_b(\theta)=\frac{b^2}{P_b}\prod_m
          \lambda((2\pi m+\theta)/b).
$$
It is positive off the origin in this angle cell and
$U_b(\theta)/|\theta|^2\to1$ there. There is a constant $k_0$,
independent of $b$, for which
$$
 k_b=k_0+\frac4{|S^3|}\lim_{\epsilon\downarrow0}
 \left[\int_{[-\pi,\pi]^4\setminus B_\epsilon}
       U_b(\theta)^{-2}d\theta+|S^3|\log\epsilon\right].          \tag{9}
$$

To match the two parts, multiply the mass by $v^{p_b}$, with $v$
the inverse coupling, and divide by its coefficient of $\log v$.
Its finite part is $k_b$ by (2). Use the central slice in (2) with
the quaternion link $[\sqrt{1-|B_i|^2/4},B_i/2]$. At constant links
$A=(b^4/8)\sum_{i<j}|B_i\times B_j|^2$, by the quaternion
commutator. Cut each of the sixteen central charts at
$b\,s_{\max}(B)<\epsilon$. Use a fixed smaller normal-coordinate
neighbourhood. Outside it the local action stays positive at fixed
$b,\epsilon$. Gaussian integration in the normal coordinates evaluates
the leading smooth density at $z=0$. Scaling the mass leaves an error
$O_b(v^{-1/2}(1+\log v))$. The change
$X=(v/8)^{1/4}b B$ leaves the same quartic at all sides. Its cutoff
is $s_{\max}(X)<\epsilon(v/8)^{1/4}$. For this exponential weight
the radial integral to $R$ is $c_*\log R+d_*+O(R^{-4})$, $c_*>0$.
Use the variables $s,h_1,h_2$ above with weight
$e^{-h_1-h_2-h_1h_2/s^4}$. Their exponential moments bound the
integrated error by $O(s^{-4})$ for $s\ge1$. The truncation
$h_1<s^4$ has exponentially small cost at large $s$.
Replacing the central density by its value at the centre changes
this finite part by $O_b(\epsilon)$ because the density changes by at
most $C_b v^{-1/4}s/b$ on the large radial interval. All scale factors
multiplying the radial integral also multiply its logarithmic
coefficient. Since $\log R=\log\epsilon+(\log v-\log8)/4$, the
normalized central contribution less $\log v$ is
$4\log\epsilon+k_0+O_b(\epsilon)+o_{b,\epsilon}(1)$, with common
$k_0$. The centre copies have the same action and Haar density.

For the regular part use the full group orbit of a flat diagonal
representative with constant links. Its covariant gradient on vertex
rotations has Gram matrix $d_\theta^*d_\theta$. Thus orbit volume
supplies its primed square-root determinant. The stabilizer is the
constant diagonal circle for every regular tuple. Tangents in the
four angle directions are constant diagonal link forms, orthogonal
to the gradients, with constant metric. Normal directions have
curl-square Hessian, up to one fixed scalar. At momentum $p$, curl
is exterior multiplication by the four forward differences. In each
nonzero scalar mode the gradient has one singular value
$\sqrt{\lambda}$ and the three normal directions have Hessian
eigenvalue proportional to $\lambda$. After normal integration the
net power of each scalar eigenvalue is $1/2-3/2=-1$. In the two
charged colours the momentum grids shift by $\pm\theta/b$. Their
products are equal by reflection. The neutral determinant, the gauge
volume, the Weyl multiplicity and the number of centre cells are
constant in $\theta$. It follows that the normalized regular measure
is $C_b U_b(\theta)^{-2}d\theta$. The flat-angle parametrization
covers the regular set because parallel transport there factors
through the four commuting torus generators. These can be diagonalized
together and distributed as constant links by a vertex gauge change.
Any two such generic representatives differ by phase periods or the
Weyl sign. Singular central points have already been cut out.

On a commuting constant field,
$\theta_i=2b\arcsin(B_i^\parallel/2)$ in the central angle cell.
The central cut on the flat manifold thus differs from
$|\theta|<\epsilon$ by a relative $O_b(\epsilon^2)$. Its cost
against the regular measure is $O_b(\epsilon^2)$, since
$U_b=|\theta|^2(1+O_b(|\theta|^2))$ by evenness and the finite
product. At fixed $\epsilon$ the boundary of either cut has zero
flat angle measure, so normal Gaussian convergence applies also
with the cut. The integral outside the cut diverges as
$|S^3|\log(1/\epsilon)$. Finiteness of $k_b$ forces
$C_b=4/|S^3|$. Taking $v\to\infty$ first and then
$\epsilon\downarrow0$ proves (9).

Here is the comparison across sizes in (9). Use the heat subtraction
of row 2032 in four dimensions. On the Brillouin torus let
$$
 D(p)=-\sum_{j\in\mathbb Z^4}\int_1^\infty
           e^{-t|p+2\pi j|^2}\,dt/t,qquad H_0(p)=\log\lambda(p)-D(p).
$$
The second function extends continuously at zero. Its Fourier
coefficients satisfy $|\widehat H_0(k)|\le C(1+|k|)^{-6}$.
Indeed $D-\log|p|^2$ is smooth near zero. The remaining nonsmooth
term there is $O(|p|^2)$ with order-$j$ derivatives
$O_j(|p|^{2-j})$, by expanding the cosines radially. On a smooth
dyadic shell of radius $R$ integrate by parts $m>6$ times, using the
smaller of $CR^6$ and $C_m R^6(R|k|)^{-m}$, and sum the shells.
The shifted grid sum of $H_0$ minus its value on the zero-shift
grid is therefore bounded by $C b^{-2}\min(|\theta|,1)$.
Only frequencies $bk$, $k\ne0$, survive in this Fourier sum, and
$|e^{ik\cdot\theta}-1|\le\min(2,|k||\theta|)$.

For the $D$ part define
$\Theta_\theta(s)=\sum_{m\in\mathbb Z^4} e^{-s|2\pi m+\theta|^2}$.
The shifted grid sum of $D$ is
$-\int_{1/b^2}^\infty\Theta_\theta(s)ds/s$ for $\theta\ne0$.
For $b\ge b'\ge3$, subtract the corresponding sum for $b'$.
Only $1/b^2\le s\le1/b'^2$ remains. Normalize the difference at
$\theta=0$, using $U_b/|\theta|^2\to1$ for both sizes.
The resulting integrand contains $\Theta_\theta-\Theta_0$.
The Fourier series of the periodized Gaussian bounds it by
$Cs^{-2}e^{-1/(8s)}\min(|\theta|,1)$ on this interval. Indeed the
nonzero image $k$ contributes $(4\pi s)^{-2}e^{-|k|^2/(4s)}(e^{ik\cdot\theta}-1)$.
Integrating and adding the $H_0$ bounds gives
$$
 |\log U_b(\theta)-\log U_{b'}(\theta)|
     \le C(b')^{-2}\min(|\theta|,1).
$$
Comparison with $b'=3$ bounds $U_b/|\theta|^2$ above and below
near zero, uniformly, and bounds $U_b$ below away from zero.
Thus $|U_b^{-2}-U_{b'}^{-2}|$ has integral at most $C(b')^{-2}$.
Near zero the integrand is bounded by $C(b')^{-2}|\theta|^{-3}$ in four
dimensions. Formula (9) now proves the claimed convergence rate.

In particular $|k_D|\le C(n^{-2}+w M^{-2})$. More holds without
using the power remainder of any saddle outside its range. Subtract
the explicit function $\partial_B^2\log(\log B+k_b)$ at each side
for $B\ge\beta$, once $\log\beta>2(1+\sup_b|k_b|)$.
Its difference between two sides is at most
$C|k_b-k_{b'}|/[B^2(\log B)^2]$ by differentiation in $k$.
After the four-box subtraction its total weighted absolute cost is
at most $C(n^{-2}+wM^{-2})/\log\beta$. Use $y\le B$ and integrate
from $\beta$ to infinity. This argument gives no uniform bound on
the power remainder in $F_b''$ at the moving lower limit.

## Check of the quadratic size term at one loop

**PROVED for the cubic boxes, from the fixed-box Wick representation.**
The coefficient of $b^2$ in row 1827, (13), vanishes. The argument
below uses a position-space Green function and an integration by
parts on the Brillouin torus. It does not use the marked-soft-line
argument of row 1827. It answers the specific question left by check
2034. It grants no separate check of the whole based-slice construction.
The proof of (A) $\Rightarrow$ (S) uses neither this coefficient nor
the fixed-box extraction to identify a running coupling.

Use $V=b^4$ and the mean-zero scalar Green function $G_b(r)$ with
symbol $1/\lambda$ at nonzero momenta. Write $G$ for its infinite-grid
version. In formulas on the finite torus write $G_r=G_b(r)$,
$g_b=G_b(0)$, $h_b=G_b(e_1)$ and $k=g_b-h_b=(1-1/V)/8$.
The last equality follows by evaluating $\Delta G_b$ at zero.
Define
$$
 A_i(r)=G_b(r+e_i)+G_b(r-e_i)-2G_r,\quad
 B_i(r)=G_b(r+e_i)-G_b(r-e_i),\quad S_r=\sum_i A_i(r)=1/V-1_{r=0}.
$$
Use $J_b=\sum_rG_r^2=V^{-1}\sum_{p\ne0}\lambda(p)^{-2}$.
These local symbols apply only in this section.

Here are the vacuum terms, with the contractions exposed. In the
mean-zero averaged gauge of row 1827 the four signed links of a
plaquette have covariance $g_b$ on each diagonal, $-h_b$ on opposite
parallel links, and zero between different axes. In its scalar
quaternion product the four quartic terms, after multiplying by four,
are $-15g_b^2/8$, $(54g_b^2+12h_b^2)/16$,
$-36g_bh_b/8$, and $-3h_b^2/4$. These follow respectively from one
scalar quartic, two scalar quadratics, two vectors and a quadratic,
and four vectors. For each product of two dot products the three
pairings have colour factors $9,3,3$. Their sum is
$3(g_b^2-3g_bh_b)/2$ on each of the $6V$ plaquettes.
The quadratic Haar and one-vertex ghost terms total
$(3V+9)g_b/8$. The Haar quadratic gives $3\cdot4Vg_b/8$.
In the ghost derivative
$\sqrt{1-|b_e|^2/4}\,d_e+(b_e/2)\times S_e$, the quadratic
part contributes $-9g_b\sum_e d_e\Delta^+ d_e^t/8$.
Here $d_e$ takes an endpoint difference and $S_e$ an endpoint sum.
The sum is the trace of the projection off the constant mode, $V-1$.
The based ghost adds $3J_b$ by the calculation checked in row 2034.

To see the double-cubic contraction directly, group the oriented
plaquette triples by their repeated axis $i$. Their sum, up to a
common sign, is one half of the colour determinant of the $i$ links
at $x,x+e_j$ and the **sum** of the $j$ links at $x,x+e_i$.
This follows by putting the signed ordered links
$(u_i(x),u_j(x+e_i),-u_i(x+e_j),-u_j(x))$ into the four ordered
three-slot determinants in the quaternion product. A pairing within
one determinant vanishes. A pair of such terms needs the same ordered
axes. The colour contractions give six times the determinant of the
two parallel-link covariances times the remaining scalar covariance.
These factors are $G_r^2-G_b(r+e_j)G_b(r-e_j)$ and $4G_r+A_i$.
The Taylor factor is $6/(2\cdot2^2)=3/4$. The two-vertex mean-zero
ghost contributes $-3V\sum_{r,i}G_r B_i^2/4$. Parallel links
have $S_e\Delta^+d_f^t=\pm B_i$, with the opposite sign on exchange,
and $\operatorname{tr}(\mathrm{ad}_v\mathrm{ad}_w)=-2v\cdot w$.
Thus the two graph types sum to $3V/4$ times
$$
 \sum_r\left\{\sum_{i\ne j}
 [-G_r A_j+(B_j^2-A_j^2)/4](4G_r+A_i)-G_r\sum_iB_i^2\right\}.
$$
Summing neighbour differences of $G_r^3$ gives
$\sum_r G_r\sum_i(A_i^2+B_i^2)=-2\sum_r G_r^2 S_r$.
Indeed cubes of the individual first differences cancel on reversing
an edge. Expanding the display then gives the sum over $r$ of
$$
 -16G_r^2 S_r-4G_r\sum_i A_i^2-G_r S_r^2+
           \tfrac14\sum_i(S_r-A_i)(B_i^2-A_i^2).
$$
The first term gives $12Vg_b^2-12J_b$ after its multiplier.
The third gives $-3Vg_b(1-2/V)/4$. Combining the plaquette, Haar,
and based terms above, the vacuum coefficient takes the form
$$
 b_* = V\left[-6g_b^2+3g_b-3\sum_rG_r\sum_i A_i^2+T_b\right]
                       -9J_b+O(1),                                 \tag{10}
$$
where $T_b=-3\sum_{r,i} A_i(B_i^2-A_i^2)/16+3/64$.
More precisely, the displayed $O(1)$ equals
$3V(k^2-1/64)-3g_b/4+(3/16)\sum_{r,i}(B_i^2-A_i^2)$.
For the $S_r$ contact use $A_i(0)=-2k$, $B_i(0)=0$.
For the local terms use $8Vk=V-1$. The bounds below give convergence
of the remaining sum.

For completeness, the position-space limits in (10) have the necessary
accuracy. For any fixed order $j$ of lattice differences, on
$|r|_\infty\le b/2$,
$$
 |\nabla^jG(r)|\le C_j(1+|r|)^{-2-j},\qquad
 |\nabla^j(G_b-G)(r)|\le C_j b^{-2-j}.                            \tag{11}
$$
On a smooth momentum shell of radius $R$, the Fourier coefficient of
the differenced symbol is bounded by
$C_{j,m}R^{2+j}(1+R|r|)^{-m}$, by rescaling and integration by parts.
Summing shells proves the infinite estimate. For $R\ge1/b$ sum the
nonzero aliases $r+bk$. Their norms are at least $c b|k|$ for
$k\ne0$. Sum shells with $m>j+6$. In the ball of radius $C/b$
both the integral and the finitely many nonzero grid summands cost
$O_j(b^{-2-j})$. This proves the second bound, also at lattice
points within a fixed distance of this cell for large $b$.

Put $g=G(0)$ and $\delta_b=g_b-g=O(b^{-2})$. Evenness and the
order-two bound in (11) give
$|(G_b-G)(r)-\delta_b|\le C(1+|r|)^2 b^{-4}$.
Indeed the central first difference vanishes at zero, and all its
increments are bounded by $C b^{-4}$. The same reasoning gives
$|B_i-B_i^\infty|\le C(1+|r|)b^{-4}$, while
$|A_i-A_i^\infty|\le C b^{-4}$. Here superscript $\infty$ takes
the same differences of $G$. Write
$I=\sum_{r,i}(A_i^\infty(r))^2$. Substitution and summation give
$$
 \sum_{r,i}G_r A_i^2=\sum_{r,i}G(r)(A_i^\infty)^2+
       \delta_b I+O(b^{-4}),\qquad T_b=T_\infty+O(b^{-4}).
$$
For the first sum the two error weights are bounded by $C b^{-4}$
times $(1+|r|)^{2-8}$ and $(1+|r|)^{-2-4}$. For $T_b$, changing
the second difference costs $Cb^{-4}(1+|r|)^{-6}$, and changing a
first difference costs $Cb^{-4}(1+|r|)^{1-4-3}$. All are summable.
The tails of the limiting cubic sums outside the cell are $O(b^{-6})$.
The omitted tail of $I$ is $O(b^{-4})$. These estimates justify
each expansion without summing $G$ over the infinite lattice.

The sole possible $V\delta_b$ coefficient in (10) is
$-12g+3-3I$. Set $\lambda_i=2(1-\cos p_i)$. By Parseval,
$I=\int\sum_i\lambda_i^2/\lambda^2$ with normalized torus measure.
Integrate $\sum_i\partial_i(\sin p_i/\lambda)$ on the punctured
Brillouin torus. Periodic faces cancel. The small-sphere boundary is
$O(\epsilon^2)$ since the vector field is $O(1/|p|)$. This gives
$$
 4g-\tfrac12=2\int\sum_i\sin^2 p_i/\lambda^2=2g-I/2 .
$$
Thus $I=1-4g$, and the coefficient vanishes exactly. Since
$V\delta_b^2=O(1)$, (10) gives $b_*=c_{\rm bulk}V-9J_b+O(1)$.
This cancellation uses the actual lattice vertices and the Haar term.

For the remaining winding factor of row 1827, (10), the quadratic
log-amplitude is $O(b^2)|B|^2$. On collinear $B$ the charged flat
determinants shift their momenta, giving a sum of second derivatives
of $\log\lambda$ and a bounded coordinate term as in that row's (12).
The integral of each derivative vanishes by periodicity with a small
boundary of order $\epsilon^2$. Its omitted-origin grid error per site
is $O(b^{-2})$ by the shell argument for a degree $-2$ pole.
Colour invariance and polarization extend this estimate to every
quadratic direction. Its square divided by $V$ is $O(1)$.
The genuine quartic log divided by $V$ is $O(1+\log b)$. On a
nonzero momentum shell the free Hessian and ghost symbols start
at degree two in momentum and background. For $|B|\le c|p|$ their
normalized symbols remain bounded and invertible by the finite
Taylor expansion about the free symbol and a smaller fixed $c$.
Four derivatives of the log determinant therefore cost at most
$C|p|^{-4}$ there. Away from zero compactness bounds all derivatives.
The local Haar log gives at most $O(V)$ before division. This also
bounds $J_b=O(1+\log b)$. Neither winding contribution has a
quadratic size term. The full iterated-limit log coefficient uses
additional work in rows 1827 and 2032. This calculation concerns
the possible $b^2$ contamination identified in check 2034.

The position-space argument also gives convergence of the bounded
vacuum remainder. For fixed $r$,
$$
 V[(G_b-G)(r)-\delta_b]\longrightarrow |r|^2/8 .
$$
At zero the left side vanishes. Its value at each unit neighbour is
$1/8$, because the sum of its eight neighbour differences is one.
Third differences are $O(b^{-1})$ by (11). A mixed forward difference
at zero is the negative of its value one step back in the first
coordinate, by reflection. The third-difference bound therefore makes
it $O(b^{-1})$. The same-axis central differences at zero equal $1/4$.
Summing differences to any fixed $r$ proves the displayed limit and
the corresponding limits for its first and second differences.
The summable bounds below (11) now give limits for both remainders
after multiplication by $V$, by dominated convergence. The $1/V$
contact sums in (10) have limits after that multiplication as well.
To obtain the limit of $b^2\delta_b$, separate the homogeneous
$|p|^{-2}$ term near zero with a smooth cutoff. After $p=x/b$,
the grid error on each smooth shell $|x|\asymp R\ge1$ is
$O_m(R^{2-m})$ by Poisson summation with $m>4$ integrations by
parts. The inner shell has a finite integral and a primed grid sum.
The summable majorant allows the outer cutoff to tend to infinity.
The residual degree-zero symbol has grid error $O(b^{-4})$, by the
same shell argument before rescaling. Thus $V\delta_b^2$ also
converges. In particular (10) gives
$b_*=c_{\rm bulk}V-9J_b+c_2+o(1)$ by this separate derivation.

### The part of the trial pole that remains to be produced

**CITED and PROVED.** Let $\ell_b$ be the fixed-cube coefficient of
$g^2(\log(1/g))^0$ in row 1827, (10)–(13). The based-slice and
quartic angular calculations remain inputs at their stated scope.
Use that row's $-2J_b$ from the winding factor, its convergent finite
part, and $J_b=(8\pi^2)^{-1}\log b+c+o(1)$. With the vacuum result
above this gives $\sum c_b\ell_b=-(3d/8)(1-w)+o(1)$.
In the exact curvature subtract the explicit comparison functions
$\partial_B^2\log(\log B+k_b)$ and $\partial_B^2(4\ell_b/B)$
at both sizes and their references. Subtracting these functions is
an identity for the remainder at all late cutoffs. No truncation of
the Wilson measure is involved. Equation (9) pays for the logarithmic
term uniformly. The second subtraction differs from $-3d/B^3$ by
$o(1)/B^3$ after the contrast, with weighted cost $o(1)/\beta$.
Thus the residual response must supply the difference between the
poles at $\beta$ and $u$. This still carries asymptotically the full
budget scale $a$.

For clarity the reference difference has an exact positive expansion.
For $\beta>u$, let $r=1-u/\beta$. In
$$
 \frac{3d}{(u+y)^3}=
 \frac{3d}{(\beta+y)^3}\sum_{j=0}^\infty {j+2\choose2}
       \left(\frac{\beta-u}{\beta+y}\right)^j ,
$$
the weighted integral of term $j$ is precisely $a(1-r)r^j$.
Twice differentiating the geometric series proves the expansion.
Integration of $y(\beta+y)^{-j-3}$ gives
$\beta^{-j-1}/[(j+1)(j+2)]$. Hence keeping terms through $J$ costs
exactly $ar^{J+1}$ in this norm. This gives a finite positive
target to any prescribed fraction of $a$, with $J$ chosen before
estimating Wilson errors. These are coefficients of the reference
pole. Identifying the remaining Wilson response with this sum at a
calibrated cutoff is precisely the step still requiring an estimate.

## Verification

Run `sh ym4d-suscept/replay.sh` from the lane folder. Lean 4.36.0
checked 12 symbolic identities with `import Init`. They cover the
simplex cancellation, pair moments, cubic link minor, quartic colour
sum, cubic and ghost reduction, local vacuum terms, Green function
shift, periodic derivative cancellation, sine identity, inverse-log
difference, and both budgets. The trusted base is the Lean kernel with
`propext`, `Classical.choice`, and `Quot.sound`. Every declaration
reports these three axioms. The initial grid lemma omitted the
nonnegative sign of its interpolation allowance. The final lemma
includes that hypothesis, which the Lipschitz bound supplies.
[Lean proof](../ym4d-suscept/ActionComparison.lean) ·
[Replay](../ym4d-suscept/replay.sh)

The measure, saddle, Fourier and limiting estimates are hand proofs
by Codex. A different provider has yet to check this note. The
physical grid has no certified values. There was no numerical run.

## Summary

**PROVED from one extra input.** The cumulative action estimate (A) on
one compact energy interval at each size implies (S) for every late
cutoff. It uses the bare coupling only once. Under the stated coupling
ratio, rows 2035 and 2034 then give (6) with the common bulk coefficient
$f_K=p(\beta_K)$, the thermodynamic log partition function per site.
For $\Phi_K(t)=q^4F_{tL^K}(\beta_K)-F_{qtL^K}(\beta_K)$ this gives
$$
 \Phi_K(Ls)-\Phi_K(s)\le -a_s(3q^4/4-5/2)<0,
 \qquad a_s=11x_s\log L/(8\pi^2).
$$

**PROVED.** The bottom of the energy interval satisfies the cumulative
bound at each fixed cutoff. The high-energy contribution above $T$
vanishes uniformly along the sequence. On the middle interval (7)
controls the error between grid points, and (8) cancels the embedded
small supports. The signed contribution of the remaining supports is
open. For the actual cubic Wilson saddle the matched inverse-log
tower costs $O(n^{-2}/\log\beta_K)$. The position-space calculation
also re-derives the cancellation of the $n^2$ vacuum term in row 1827.

**ARGUED.** A bound on the *signed* middle-interval action masses
would reach the consumer. Single-box density bounds estimate the
positive and negative terms separately and allow errors of extensive
size. The fixed-box saddle controls the end of the source ray, while
its power remainder still depends on the side.

**GUESSED.** The physical Wilson response meets (S) at the weak
calibration. Neither this work nor GUIDE 2041 decides that assertion.
No seed or band endpoint follows.

RESULT: Row 2035's susceptibility comparison follows from the single bare-coupling action-sublevel bound (A). Its small-energy end, the high-energy cost, the uniform inverse-log subtraction, and the cubic one-loop quadratic-size cancellation are proved here by hand. The intermediate signed bound, the unconditional negative step, and CUB-SEED remain open.
