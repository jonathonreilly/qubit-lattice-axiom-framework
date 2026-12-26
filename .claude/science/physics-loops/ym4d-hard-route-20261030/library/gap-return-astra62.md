# Repo search

Codex, FINISH row 1963 at `6212c0a31`. Research text, author check only.
The target-specific prior file is absent.

- The lead searched main and PRs 10114, 10133, 10134 and 10141. On PR
  10114 at `f76f6c649` I checked the joint return with an open
  reference comparison in `SOFTHARD.md` 534–547, 584–598, bare action
  charging in `LFPRICE.md` 202–237, and the persistent rough orbit of
  a soft kernel in `RENEW.md` 260–284. PR 10141 at `a2f6a430e`
  compares flat quadratic fibres in `research/ym4d/library/fp1.md`
  142–168. [Lead search](prior/repo-search-2026-11-08.md)
- Row 1859 defines the polar map. Rows 1949/1954 prove fine diagonal
  domination and test one abelian flux. Rows 1953/1958 and 1959/1960
  exclude specified action heads. Row 1955, checked in 1961, states
  (GD-T-1) and gives a finite-depth estimate. The library's Hoeffding
  decomposition treats a variance under product Haar. My searches of
  FINISH, the library, the open registry, the Lean tree and the main/PR
  YM sources located no matching marginal construction or nonlinear
  return below. The registry's H-SF uses a presentation and a next-weight
  condition. O-reblock-in concerns admissible complex boxes. [Row 1955, §6.4](gap-gdt-fable.md) · [Open registry](open-registry.md) · [Variance decomposition](gap-mini-solve-p-fable.md) · [30 November band notes](gap-band-ledger-opus.md) · [SU(2) ladder](ladders/SU2.md)
- **CITED.** Tadeusz Bałaban uses a logarithmic average in
  *Averaging Operations for Lattice Gauge Theories*, CMP 98, p. 23,
  equation (42), checked on the printed page. Ethan Sussman and
  Levent Alpoge, with Claude and Codex as authors of their text,
  specify their mean in outline lines 7065–7073, 7963–7987 and give
  one-colour sharpness at 7426. Lines 7812–7820 require payment on
  large-field regions. Theorem 2.11 assumes a reserve-dependent ceiling
  and the next weight in the tube. CA-I 4.18 takes Bałaban's CMP 122a
  stage theorem as input. [Outline, Theorem 2.11](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L19435) · [CA-I, 4.18](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L54985)

## Field and block conventions

Identify $SU(2)$ with the unit quaternions. Write
$q(g)=1-\operatorname{Re}g=|1-g|^2/2$. The Wilson probability density is proportional to
$\exp(-y\sum_p q(U_p))$ with respect to normalized product Haar on the
positive links. For a coarse link $c=(z,z')$ let $G_{z,t}$ transport
from $z$ to $z+t$ in coordinate order and $S_{c,t}$ transport straight
from $z+t$ to $z'+t$. With $t\in\{0,\ldots,L-1\}^4$ and
$\operatorname{pol}w=w/|w|$, the hard block is

$$
 H_{c,t}=G_{z,t}S_{c,t}G_{z',t}^{-1},\qquad
 (B_L U)_c=\operatorname{pol}\!\left(L^{-4}\sum_t H_{c,t}\right).
$$

The restricted-law results are (12) and the applications of (15).
They include fields with fluctuations in all four directions at
$y_a=1$. The Wilson result (5) is a fine-lattice upper bound.
Inequality (9) shows why subextensive marginal data plus (GD1)
cannot certify admission to a class that returns.

## Exact joint marginals on selected links

**PROVED (replacement of marginals).** Write $E$ for the set of positive
links, $n=|E|$, and $H$ for normalized product Haar measure. Let $\mu$
be a probability measure whose density on $A$, conditional on $A^c$, is
at least $K^{-|A|}$ for every $A\subset E$. Let $\eta$ be a probability
measure whose marginal on $A$ has density at most $J^{|A|}$ with respect
to Haar. For each integer $0\le m\le n$ there is a signed measure $P_m$ of mass one.
It has the same marginals as $\eta$ on all sets of at most $m$ links, and

$$
 |P_m|\le C_{n,m}\mu,\qquad
 C_{n,m}=\sum_{r=0}^{m}{n\choose r}(1+JK)^r.                 \tag{1}
$$

Here $|P_m|$ is the total variation measure. The bound costs
$\log C_{n,m}=o(n)$ for fixed $J,K$ and $m=o(n)$.

Draw the links in $A$ from $\eta_A$ and those in $A^c$ independently
from $\mu_{A^c}$. Call this law $R_A=\eta_A\otimes\mu_{A^c}$.
The conditional lower bound gives $R_A\le(JK)^{|A|}\mu$. Set

$$
 D_S=\sum_{A\subset S}(-1)^{|S|-|A|}R_A,\qquad
 P_m=\sum_{|S|\le m}D_S .                                   \tag{2}
$$

All subset sums here include equality and the empty set. On a set $T$,
the marginal of $R_A$ is $\eta_{A\cap T}\otimes\mu_{T\setminus A}$.
If $i\in S\setminus T$, the terms indexed by $A$ and $A\cup\{i\}$
in $D_S$ cancel in this marginal, pairing over $i\notin A$. When
$|T|\le m$, the sum left is $\sum_{S\subset T}D_S=R_T$, by the
binomial identity. Its marginal is $\eta_T$. The triangle inequality
now gives (1). For $0<x\le1$,

$$
 C_{n,m}\le x^{-m}\bigl(1+(1+JK)x\bigr)^n .                \tag{3}
$$

Indeed $x^r\ge x^m$ for $r\le m$. For $m=o(n)$, first fix $x$,
take the upper limit of $n^{-1}\log C_{n,m}$, then send $x$ to zero.

In particular $\nu=\mu+\epsilon(\eta-P_m)$ has precisely the $\mu$
marginals on these sets, including sets of disconnected links. With
$0<\epsilon C_{n,m}\le\tau<1$,

$$
 \nu=\epsilon\eta+(1+h)\mu,\qquad
 \|h\|_\infty\le\tau,\qquad \int h\,d\mu=-\epsilon.          \tag{4}
$$

For the Wilson law in four dimensions take $K=e^{12y}$. There are at
most six incident faces per link, of cost in $[0,2]$. In the conditional
law on $A$ only incident faces enter. The unnormalized density lies
between $e^{-12y|A|}$ and one, and its integral is at most one.
A product of smooth link densities bounded by $J$ meets the other
hypothesis. Its marginals, the Wilson marginals and (2) then have smooth
densities. Formula (4) gives a strictly positive density for $\nu$.

## A bound for the bare Wilson law with room to spare

**PROVED from the crossing-plane argument and the single-link spectrum.**
Use the untwisted Wilson law on an even four-torus of periods at least
four. Set $z_b=\int_{SU(2)}e^{-bq(g)}\,dg$, $r=3/2$, and
$\kappa_y=e^{-2y}/4$. For every $y>0$ and every profile $0\le t_p<1$,

$$
 \mathbb E_{\mu_y}\exp\!\left(y\sum_p t_p q(U_p)\right)
 \le \prod_p\frac{z_{(1-t_p)y}}{z_y}
 \le e^{-\kappa_y\sum_p t_p}\prod_p(1-t_p)^{-r}.             \tag{5}
$$

The scalar in the first bound is the moment for independent
single-plaquette Wilson variables. The field in the expectation is
the interacting Wilson field.

For the first inequality normalize each one-face weight at its own
coupling $b_p\in[0,y]$. Denote the resulting torus integral by $Z^*(b)$.
The convolution $C_b$ on a single link has kernel
$e^{-bq(uv^{-1})}/z_b$. Its eigenvalue on spin $j/2$ is
$I_{j+1}(b)/I_1(b)$, $j=0,1,\ldots$. At zero it projects onto
constants. This is the SU(2) character integral of Sussman and Alpoge
with Claude and Codex, outline GL3, lines 2197–2231. Row 1149, checked
in row 1150, and row 1833 use the order $0\le C_b\le C_y$.
The short reason is that $b^{-l}I_l(b)$ is proportional to
$\int_{-1}^1 e^{bu}(1-u^2)^{l-1/2}\,du$ for $l\ge1$.
To verify the integral identity, expand the exponential. Integration
by parts gives the ratio $(2k+1)/(2k+2l+2)$ of successive even moments.
The integral's logarithmic derivative in $b$ is $I_{l+1}/I_l$ by
the series in GL3. It is the mean of $u$ and its derivative is the
variance. The ratios are positive at $b>0$, so their products increase.

Reflect across a plane between sites and its parallel plane half a
period away. As in row 1949, §3.2, the crossing links are disjoint.
A change of gauge at one end of each sets them all to one inside the
integral. Each crossing plaquette now pairs a tangential link $u_p$
on one boundary with its mirror $v_p$ on the other half, at cost
$q(u_pv_p^{-1})$. Each tangential link on each cut occurs once.
Reflection identifies the two halves. Integrate their other links to
obtain half densities $F,G$ on the copies of the boundary-link group.
The crossing operator is $C_X=\bigotimes_{p\in X}C_{b_p}$. Its product
eigenbasis gives $0\le C_X\le C_y^{\otimes X}$. Hence

$$
 |(F,C_XG)|^2\le (F,C_y^{\otimes X}F)(G,C_y^{\otimes X}G).
$$

The two factors are the normalized integrals for the two mirrored
profiles, in each case resetting the crossing couplings to $y$.
On the compact cube of profiles, maximize $Z^*$, then take a maximizer
with the fewest entries below $y$. If one such entry remains, choose a
cut through its plaquette. Both reflected profiles must attain the
maximum. The sum of their counts of entries below $y$ is strictly less
than twice the old count, since the cut removes at least one. This
contradiction proves $Z^*(b)\le Z^*(y)$. Undo the normalizers and put
$b_p=(1-t_p)y$. This uses the single-link order from the earlier layer
estimates of rows 1149/1150, 1797 and 1863 and the reflection choice
from row 1949 for a fully inhomogeneous profile.

For the second inequality in (5) the Haar density of
$q=1-\operatorname{Re}g$ is proportional to $\sqrt{q(2-q)}$ on $[0,2]$
(the three-sphere area element is proportional to $\sin^2\theta\,d\theta$).
Row 1850, (13), uses the monotonicity of $b^{3/2}z_b$. We need a strict
margin. Integrate the derivative of $q^{3/2}\sqrt{2-q}\,e^{-bq}$
over $[0,2]$. Both endpoint values vanish. With expectation under the
single-plaquette law at $b$ this gives

$$
 \frac{d}{db}\log(b^{3/2}z_b)
 =\frac1{2b}\,\mathbb E_b\frac{q}{2-q}
 \ \ge\ \frac{e^{-2y}}{4y}\qquad(0<b\le y).
$$

Indeed Haar gives $q\ge1$ probability $1/2$ by $g\mapsto-g$, the
fraction is at least one there, and $z_b\le1$. Integration from
$(1-t)y$ to $y$ proves (5).

**PROVED (stability of the fine diagonal estimate).** Suppose $\eta$
is supported on $yq(U_p)\le1$ for all fine faces. For a sufficiently
small *volume-independent* $\tau_y>0$, every law (4) with
$\epsilon C_{n,m}\le\tau_y$ obeys

$$
 \mathbb E_\nu\exp\!\left(y\sum_p t_pq(U_p)\right)
       \le \prod_p(1-t_p)^{-3/2}\qquad(0\le t_p<1).          \tag{6}
$$

To verify this put $Q=\sum t_p$, $X=y\sum t_pq(U_p)$ and call the
product on the right $P$. Under $\eta$, $X\le Q$ and
$e^Q\le Pe^{-(r-1)Q}$. For $Q\ge1$, (4) and (5) give a bound
$(1+2\tau_y)e^{-d_y Q}P$, $d_y=\min(\kappa_y,r-1)$.
For $0\le Q\le1$, subtract one in the integral against $\nu-\mu_y$,
whose mass is zero. On every configuration,
$e^X-1\le(e^{2y}-1)Q$ by convexity. The cost of the change is at most
$2\tau_y(e^{2y}-1)Q$. The spare amount in (5) is at least
$(1-e^{-\kappa_y})Q$. Thus one choice valid throughout is

$$
 \tau_y=\tfrac14\min\{1,\ e^{d_y}-1,\
                         (1-e^{-\kappa_y})/(1+e^{2y})\}.
$$

In particular these laws meet every source profile in row 1949's
(GD1), including profiles that use all the fine plaquettes.

## A noncommuting field under the polar step

**PROVED.** Fix any integer $L\ge2$ and any finite depth $k$. On a
periodic lattice put the same quaternion on every positive link of a
given direction. Use $A_1=e^{\theta i}$, $A_2=e^{\theta j}$,
$A_3=A_4=1$, with $i,j$ distinct quaternion units. There is no flux
quantization condition. On such a constant field the polar block is
again constant. In direction $\mu$ it takes the polar part of

$$
 L^{-4}\sum_{t\in\{0,\ldots,L-1\}^4}
        G_t A_\mu^L G_t^{-1},\qquad
 G_t=A_1^{t_1}A_2^{t_2}A_3^{t_3}A_4^{t_4}.                \tag{7}
$$

Indeed the two internal paths see the same link values. At $\theta=0$
each mean is one. The map $w\mapsto w/|w|$ is smooth nearby and its
derivative at one is identity on imaginary quaternions. If inputs have
derivatives $X_\mu$ at zero, the two derivatives of $G_t$ in a
conjugation cancel there. Each summand has derivative $LX_\mu$.
Induction gives derivatives $L^ki,L^kj$ for the first two output
links $A,B$ after $k$ steps. The exact identity

$$
 ABA^{-1}B^{-1}-1=
 \big((A-1)(B-1)-(B-1)(A-1)\big)A^{-1}B^{-1}
$$

therefore gives

$$
 \lim_{\theta\to0}\frac{q((B_L^kU)_{12})}{\theta^4}
       =\tfrac12|L^{2k}(ij-ji)|^2=2L^{4k}.                 \tag{8}
$$

Here $B_L$ denotes the field map. At the input this cost is exactly
$2\sin^4\theta$, since $A_1A_2-A_2A_1=(ij-ji)\sin^2\theta$. Every
other orientation has zero fine cost. The link logarithms are constant
in space, so their linearized curl vanishes. The signal in (8) is the
commutator. This example differs from the abelian flux in Remark OPT.

Let $y=1/(4\theta^4)$. For all sufficiently large $y$ the fine costs
satisfy $yq<1$ and each final $12$-face satisfies $yq>L^{4k}/4$.
For these fixed $L,k,y$, these two bounds persist when all links stay
within a fixed chord radius $\rho>0$ of their assigned values. The
radius can be chosen independently of the period. A final face reads
only finitely many fine links for fixed $L,k$. Lift its rule to the
infinite grid and apply continuity at the constant field, keeping
all the finitely many polar denominators positive. Use the same radius
at all translates, and decrease it to handle the six fine orientations.
On large compatible tori this gives the same test at every face.
All uses of (8) fix $k$ before taking $y$ large.

## Failure of return for classes determined by marginal data

**PROVED (finite-torus obstruction).** Let $s>0$, $c\ge0$, $y_a<\infty$,
a finite decrement $\delta\ge0$ and $L\ge2$ be prescribed. There is
a fixed $k$ such that, for all sufficiently large $y$, there are
numbers $\alpha,\gamma>0$ and laws
$\nu_N$ on all sufficiently large cubic tori of side $N$ divisible by
$2L^k$, with the following properties. Write $n=4N^4$.

1. The law has a strictly positive real analytic Haar density. It is
   invariant under site gauges, translations, lattice rotations and
   reflections. It can also have all flat central sign symmetries.
2. For **every** set of at most $\lfloor\alpha n\rfloor$ distinct
   links, its joint marginal is exactly the Wilson marginal at $y$
   on that same torus. Its total variation distance to Wilson is
   at most $e^{-\gamma n}$.
3. It satisfies (6) on the whole fine lattice, with arbitrary profiles.
4. For $W$ the set of all positively oriented $12$-plaquettes on the
   $k$th lattice,

   $$
     \mathbb E_{\nu_N}\exp\!\left[
       s(y-k\delta)\sum_{P\in W}q((B_L^kU)_P)\right]
          >e^{c|W|},\qquad y-k\delta\ge y_a.                \tag{9}
   $$

The fraction $\alpha$ and the rate $\gamma$ may depend on $y,L,k,s,c$.
The depth $k$ can be fixed before $y$. At fixed $y$, this covers
arbitrarily many tests when each test reads $m(n,y)=o(n)$ links.

*Proof.* Choose $k$ such that $g=sL^{4k}/8-c>0$. Choose $y$ large
enough for (8), $y-k\delta\ge y/2$, and $y-k\delta\ge y_a$. Put
$\lambda=g/(4L^{4k})$. On the neighborhood just constructed, the
exponent in (9) is at least $(c+g)|W|$ and $g|W|=\lambda n$.
There is one $12$-plaquette at each coarse site.

We need an analytic product law $\eta$ with most links in the
neighborhood. On a link with assigned value $A$ use density
$e^{-a q(uA^{-1})}/z_a$. For $0<\rho<1$, the probability that
$|u-A|\ge\rho$ is at most
$H(B_{\rho/2}(1))^{-1}e^{-3a\rho^2/8}$, by bounding the denominator
on the ball of radius $\rho/2$. The ball has positive Haar measure.
Choose $a$ so this probability is at most

$$
 p_*=\min\{1/4,\ 3/[8(1+e^{12y})],\ 1-e^{-\lambda/8}\}.
$$

Thus the all-good event has probability at least $e^{-\lambda n/8}$.
Every marginal density of $\eta$ on $A$ is at most $J^{|A|}$ with
$J=1/z_a$.

This analytic product law has a fine source bound even outside that
event. Let $I_e$ indicate a link outside its ball, and
$w_e=\sum_{p\ni e}t_p$. At a face with four good links $yq\le1$,
and at any face $q\le2$. Thus
$X\le Q+2y\sum_e w_e I_e$. Independence of the links, $w_e\le6$
and $\sum_e w_e=4Q$ give

$$
 \log\mathbb E_\eta e^X
 \le Q+p_*\sum_e(e^{2y w_e}-1)
 \le [1+\tfrac23 p_*(e^{12y}-1)]Q\le\tfrac54Q.             \tag{10}
$$

The second inequality uses the chord of the exponential on $[0,6]$.
For (6), set $d_y=\min(\kappa_y,1/4)$ and use
$e^{5Q/4}\le P e^{-Q/4}$ at $Q\ge1$. At $Q\le1$ use the bound
on $e^X-1$ already proved.
Use this choice in $\tau_y$.

For (1) take $K=e^{12y}$. Let

$$
 x=\min\{1/2,\lambda/[8(1+JK)]\},\qquad
 \alpha=\min\{1/2,\lambda/[8\log(1/x)]\}.
$$

For $m=\lfloor\alpha n\rfloor$, (3) and $\log(1+u)\le u$ give
$\log C_{n,m}\le\lambda n/4$. Set
$\epsilon=\tau_y e^{-\lambda n/4}/C_{n,m}$ in (4). The resulting
law dominates $\epsilon\eta$, its indicated marginals are exact, and
its total variation distance to Wilson is at most
$\epsilon(1+C_{n,m})/2\le\tau_y e^{-\lambda n/4}$. The densities in
(2) are real analytic in this construction. Indeed the full Wilson
and product weights are exponentials of real analytic matrix trace
polynomials, with inverses replaced by adjugates on $SU(2)$.
Their extensions to complex matrix entries are bounded on each
compact set before integration over the remaining compact real groups.
The power series can therefore be integrated locally term by term.
The sum in (2) is finite, and (4) supplies the strictly positive lower
density.

Average this law over all site gauges. Every path transport changes
only by the gauges at its two ends, so each nonzero polar part has the
same covariance. All the coarse face costs on the good event are
preserved. One can set a zero mean to the straight coarse transport
when defining the map everywhere. Row 1866 proves absolute continuity
of the hard-block image of Haar measure. Thus the choice on zero
means has no effect at any finite step for the laws used here.
Next average over the finite space group. If the flat central signs
are wanted, also average over the $2^4$ representatives given by
seams at fixed coordinate cuts. Every flat sign reduces to one of these
times a site sign. To see this, fix its four cycle products by seams
and integrate the remaining signs along paths from a base site. Plaquette flatness
and the four trivial cycle products make the result path independent.
The space group permutes these classes. Wilson is invariant under all
these operations. Site gauges and signs act separately on link
coordinates, and space symmetries permute or invert them. Thus every
matched marginal, (6), the analytic density and the distance bound
survive averaging. In (6), central flat signs preserve each plaquette.
The identity spatial and central images alone retain at least
$1/[2^4(2^4\,4!)N^4]$ of the gauge-averaged law. This factor costs
only $O(\log n)$ in the logarithm.

Combining these bounds, the logarithm of the left side of (9) minus
$c|W|$ is at least

$$
 \lambda n-\lambda n/8-\lambda n/4-\lambda n/4
       +\log\tau_y-\log[2^4(2^4\,4!)N^4].
$$

This is strictly positive for all sufficiently large $N$. This proves
the four assertions. They also hold with vanishing *total* relative
entropy in both directions. In fact the Wilson Haar density is at
least $e^{-3yn}$ (there are $3n/2$ faces). The product density is at
most $J^n$. Thus $f=d\nu_N/d\mu_y$ is bounded below by
$1-\tau_y e^{-\lambda n/4}$ and $\|\log f\|_\infty=O_y(n)$, also
after averaging. Jensen gives $\int\log f\,d\mu_y\le0$.
Consequently $D(\nu_N\Vert\mu_y)\le\|\log f\|_\infty \int|f-1|\,d\mu_y$ and $D(\mu_y\Vert\nu_N)\le -\log(1-\tau_y e^{-\lambda n/4})$.

**PROVED (consequence for $(H_y)$).** Assume Wilson admission on each
compatible torus. Suppose that, at bare entry, membership cannot
distinguish Wilson from another law satisfying (6), the above
symmetries and regularity, and having the same joint marginals on
all sets of at most $m(n,y)=o(n)$ links. Then (b) and (c) of
(GD-T-1) cannot both hold. For the chosen $y$, eventually $m(n,y)\le \lfloor\alpha n\rfloor$. Admit $\nu_N$ and iterate (b) $k$ times,
choosing a label at each step. The $j$th label is at least $y-j\delta$,
so every input label exceeds the floor. Because $q\ge0$, (c) at the
final label contradicts (9). Only admission at the bare law was used
in the indistinguishability premise. This also excludes this entry
rule with an additional fixed positive tolerance in total variation
or either relative entropy, however small at that $y$.

These are finite-volume laws. If $m(n,y)$ tends to infinity, each
fixed local observable has precisely the Wilson expectation eventually.
The failing test uses a set of faces proportional to the volume.
There is also exact agreement in restricted reflection and
Schwinger–Dyson tests. For a fixed plane, the quadratic reflection
form on the span of half-lattice functions with at most $m/2$ links
per function agrees term by term. Each reflected pair reads at most
$m$ links. For a smooth test $F$ on at most $m-19$ links and a
left-invariant derivative $X_e$, the Wilson identity
$\mathbb E[X_e F]=y\mathbb E[F\sum_{p\ni e} X_e q(U_p)]$
holds also under $\nu_N$. Haar integration by parts proves it for
Wilson. The score reads at most one link and its six three-link
staples, so matching transfers both expectations. Global reflection
positivity of $\nu_N$ remains open.

## An explicit return with noncommuting holonomies

**PROVED (restricted return).** Take the actual polar block with $L=2$.
For $0<h\le1/16$ and $y>0$, let $\mathcal H_y(h)$ consist of all laws
supported on gauge transforms of the following fields. Every link in
direction 1 is $A$, every link in direction 2 is $B$, and all links
in directions 3 and 4 are one. The imaginary parts of $A$ and $B$
are perpendicular. Write

$$
 u=|\operatorname{Im} A|^2,\qquad v=|\operatorname{Im} B|^2,
 \qquad yu\le hv .                                          \tag{11}
$$

The constants $A,B$ can be random with any joint distribution on this
set. The continuous gauge image of the closed set of allowed pairs
times the compact site-gauge group is compact. For every $y>2h$,

$$
 (B_2)_*\mathcal H_y(h)\ \subset\ \mathcal H_{\Phi_h(y)}(h),
 \qquad \Phi_h(y)=\frac{(y-2h)^2}{y-h}
                =y-3h+\frac{h^2}{y-h}.                     \tag{12}
$$

This is the largest label valid for every law in this class. In every
$\mathcal H_y(h)$, (c) holds with $s_0=1/2$, $c_0=h$.
For example, $h=1/16$ gives $y_a=3/16$ and loss at most $3/16$.
For a prescribed $\delta_2>0$, take $h=\min(1/16,\delta_2/3)$ and
$y_a=3h$. These numbers concern this restricted class.

*Proof of the face estimate.* Only the $12$-face can have a cost.
For unit $A,B$, $|[A,B]-1|=|AB-BA|= 2|\operatorname{Im} A\times\operatorname{Im} B|$, where $[A,B]$
is the group commutator. Hence its cost is $2uv$. From (11),
$yq\le 2hv^2\le2h$ pointwise, which proves (c) for every face set.

*Proof of the return.* It suffices by covariance to compute before
gauge transformation. Let $A=\cos a+\mathbf n\sin a$ and
$B=\cos b+\mathbf m\sin b$, with unit perpendicular axes. If a link
is central, choose a perpendicular axis for it. Write $R_A,R_B$ for
conjugation on imaginary quaternions. In (7) the four possible
conjugators have the form $A^pB^q$, $p,q=0,1$. Therefore the two
unnormalized means are

$$
 W_A=\tfrac14(2A^2+B A^2 B^{-1}+A B A^2 B^{-1}A^{-1}),\qquad
 W_B=\tfrac12(B^2+A B^2 A^{-1}).
$$

The real parts are $\cos2a$, $\cos2b$. Let $R$ rotate around
$\mathbf n$ through angle $a$. On the plane perpendicular to $\mathbf n$,
$(1+R_A)/2=\cos a\,R$, by the two-dimensional rotation formula.
Quaternion multiplication gives
$R_B\mathbf n=\cos(2b)\mathbf n+ \sin(2b)(\mathbf m\times\mathbf n)$. Substitution gives

$$
 \begin{split}
 \operatorname{Im} W_A
   &=\sin(2a)\big[\cos^2 b\,\mathbf n+
          \sin b\cos b\cos a\,R(\mathbf m\times\mathbf n)\big],\\
 \operatorname{Im} W_B
   &=\sin(2b)\cos a\,R\mathbf m .
 \end{split}                                                \tag{13}
$$

The two output axes are perpendicular. If $D_A=|W_A|$ and $D_B=|W_B|$,
then $D_A^2\ge (1-2u)^2>0$ and
$D_B^2=1-4uv(1-v)\ge1-u>0$. Here $u\le h/y<1/2$.
The unit outputs have squared imaginary parts

$$
 u'=\frac{4u(1-u)(1-v)(1-uv)}{D_A^2},\qquad
 v'=\frac{4v(1-v)(1-u)}{D_B^2}.                            \tag{14}
$$

The other two links stay one. Put $p=uv$. Squaring the real and
imaginary parts in (13) gives

$$
 D_A^2=(1-2u)^2+4u(1-u)(1-v)(1-p)
       =(1-2p)^2+4u^3v(1-v).
$$

For $0<v<1$, (14) now gives

$$
 \frac{u'}{v'}=\frac uv\frac{(1-p)D_B^2}{D_A^2}
          \le\frac{h/y}{f(p)}\le\frac h{\Phi_h(y)},\qquad
 f(p)=\frac{(1-2p)^2}{1-p}.
$$

Indeed $D_B^2\le1$, $p\le h/y$, and $f$ decreases on $[0,1/2)$.
Its derivative there is $-(1-2p)(3-2p)/(1-p)^2$. At $v=0$, (11)
gives $u=0$. At $v=1$, (14) gives $u'=v'=0$. This proves (12).

For sharpness take $v\uparrow1$ with $u=hv/y$. Before the limit,
$u'v'>0$, and the exact ratio above tends to $h/\Phi_h(y)$.
Gauge freedom cannot improve that ratio. For a homogeneous perpendicular
pair with positive face cost, the cost of a rectangle of length two
in direction 1 divided by the unit face cost is $4(1-u')$. For length
two in direction 2 it is $4(1-v')$. This follows from the commutator
formula using $A'^2$ or $B'^2$ and $\sin^2(2a')=4u'(1-u')$.
Both ratios are gauge invariant and determine the displayed pair of
numbers in every allowed representation. Point laws therefore preclude
every larger uniform label. Since $y-\Phi_h(y)$ tends to $3h$ as
$y\to\infty$, $3h$ is also the sharp constant loss for fixed $h$.

These laws can have noncommuting closed-loop holonomies. For
$b=\pi/3$ and $0<a<\pi/2$ the imaginary part of $C=[A,B]$ has
a nonzero component perpendicular to $\mathbf n$. Indeed
$BA^{-1}B^{-1}=\cos a-\sin a\,R_B\mathbf n$ has perpendicular
component of length $|\sin a\sin(2b)|$, and left multiplication by
$A$ rotates that plane. The based plaquette next to the first one in
direction 1 has transport $ACA^{-1}$ when brought back to the same
base. Rotation about $\mathbf n$ through $2a\in(0,\pi)$ sends
the nonzero transverse component to a nonparallel vector. Thus $C$
and $ACA^{-1}$ do not commute.

The restriction can carry curvature through any prescribed finite
number of steps. Take $b=\pi/3$ and a nonzero $a$ sufficiently close
to zero. At $a=0$, $A$ stays one, $B$ squares at every step, and
$\sin^2(2^j\pi/3)=3/4$ for every $j$. For a fixed finite depth all
the $v_j$ therefore stay in $(0,1)$ for sufficiently small $a$, by
continuity. Choose $y$ with $y-3hk\ge1$ and then $a$ also satisfying
(11). Equation (14) gives $u_j>0$ at each of these steps. Every
$12$-face has positive cost at every one of them. For a bare Wilson
law the $34$-face has positive cost on an open set of positive Haar
measure, and the Wilson density is strictly positive. This proves that
(a) fails for $\mathcal H_y(h)$ at every finite $y$.

## Return on sets with interior in four-dimensional field space

The homogeneous restriction can be enlarged to include arbitrary
inhomogeneous perturbations. The size below is an unnormalized sum
over the entire torus. This distinction matters for Wilson admission.

**PROVED (one polar step after a gauge change).** Let $U^0$ be a
reference field. Let $H^0_{c,t}$ be its sixteen transported segments
for the dyadic link $c$, as in row 1859. Suppose for each $c$ they all
lie within chord distance $\xi$ of one unit quaternion $T_c$.
Work in a gauge in which $d_e=|U_e-U^0_e|$ has $\ell^p$ norm $E$,
with counting measure, $p=3$ or $4$. If $\xi,E\le2^{-13}$, there
is a coarse site gauge in which the difference of the two
**unnormalized** means has norm at most

$$
 A_p E,\qquad A_p=2^{1-4/p}+24(\xi+12E).                   \tag{15}
$$

The corresponding norm for the polar outputs is at most
$A_pE/(1-\xi-A_pE)$ whenever this denominator is positive.

The endpoint gauge follows the straightening used by Bałaban and by
Sussman and Alpoge with Claude and Codex in outline lines 7092–7097,
7249–7262 and 7782. Those passages treat their logarithmic map.
Here all the inequalities are for the ordinary quaternion polar map.

For site $z$ and cell offset $t$, let $G_{z,t},G^0_{z,t}$ be the two
internal transports. Put $D_{z,t}=G_{z,t}(G^0_{z,t})^{-1}$. Its chord
from one is at most $m_{z,t}$, the sum of $d_e$ on that path, by
telescoping products of unit quaternions. Write bars for the equal
offset average. Each path has at most four links, so $m_{z,t}\le4E$.
The mean of the $D_{z,t}$ is nonzero. Choose
$g_z=\operatorname{pol}(\overline D_z)$. Then
$|g_z-1|\le2|\overline D_z-1|\le2\bar m_z$. Indeed for any nonzero
$w$, $|\operatorname{pol}w-w|=|1-|w||\le|1-w|$.
Write $P_{z,t}=g_z^{-1}D_{z,t}=1+b_{z,t}$. We have

$$
 \max_t |b_{z,t}|\le12E,\qquad
 \overline{|b|}_z\le3\bar m_z,\qquad
 |\bar b_z|=\tfrac12\overline{|b|^2}_z.
$$

The last identity uses the real mean of $P$ and the unit norm of each
$P$. For $c=(z,z')$, use $g_z^{-1}$ and $g_{z'}$ at its ends. Replacing
the straight segment of $U$ by that of $U^0$ inside each summand costs
at most the sum of $d_e$ on that segment. What remains is
$P_{z,t}H^0_{c,t}P_{z',t}^{-1}$. Expand it about $H^0_{c,t}$.
The average of the two linear terms with $T_c$ is
$\bar b_z T_c+T_c\bar b_{z'}^*$. Its norm is at most
$6E(\overline{|b|}_z+\overline{|b|}_{z'})$. Their errors with
$H^0_{c,t}-T_c$ cost at most $\xi$ times the same sum. The product
term costs at most $6E$ times that sum because $xy\le6E(x+y)$ for
$0\le x,y\le12E$. Thus the total endpoint error for this link is at
most $3(\xi+12E)(\bar m_z+\bar m_{z'})$.

For a nonnegative matrix with row sums at most $R$ and column sums at
most $C$, the $\ell^p$ operator norm is at most $R^{1-1/p}C^{1/p}$.
Apply weighted convexity to each row and then sum the columns.
The straight segment matrix has $R=2$ and $C=1/8$. Each fine link
is read from two possible fine starts, each assigned weight $1/16$ at its
own coarse cell. The internal-path matrix $d\mapsto\bar m$ has $R=2$
(the mean path length), $C\le1$ (an internal edge belongs to one
cell and occurs at most once per path). Its norm is at most two.
The map $m\mapsto(m_z+m_{z'})_c$ has $R=2$, $C=8$, hence norm at
most four for both exponents. This proves (15).
Each reference mean has norm at least $1-\xi$. The other mean has
norm at least $1-\xi-A_pE$ by the supremum bound from (15).
Finally

$$
 |w-v|^2=(|w|-|v|)^2+|w||v|\,|\operatorname{pol}w-
                                \operatorname{pol}v|^2 .
$$

This proves the assertion on the polar outputs.

**PROVED (inhomogeneous return at the weak amplitude).** Set
$d=2^{-13}$ and $0<h\le2^{-28}$. Enlarge (11) by permitting a gauge
and an arbitrary link perturbation of $\ell^3$ norm at most
$d/\sqrt y$ from a reference in (11). Let the law be supported on
this larger set. For all $y\ge1$, (b) holds with $y'=\Phi_h(y)$, and
(c) holds for all $y>0$ with $s_0=1/2$ and
$c_0=(2\sqrt h+4d)^2/4$. One may take
$h=\min(2^{-28},\delta_2/3)$.

In the homogeneous reference gauge each conjugate of $A^2$ lies
within $2\sqrt u$ of one, so choose $T_c=1$ in direction 1. In direction
2 choose $T_c=B^2$. The only other summand is $A B^2 A^{-1}$ and
its chord from $B^2$ is at most $2\sqrt u$ by the commutator
identity. The other directions are exact. Thus $\xi\le2\sqrt{h/y} \le2^{-13}$. For $p=3$ the straight coefficient is $2^{-1/3}<4/5$
by cubing. The second term in (15) is at most $312/8192<1/20$.
It follows that $A_3\le17/20$ and $1-\xi-A_3E\ge19/20$.
The output error is at most $(17/19)E$, within $d/\sqrt{\Phi_h(y)}$
since $0<\Phi_h(y)\le y$. The reference itself returns by (12).
For each face of the input, the chord is bounded by its reference
chord plus its four link errors, at most $(2\sqrt h+4d)/\sqrt y$.
This proves (c). The endpoint gauge and the comparison reference
can be chosen separately on each configuration. The allowed set
is the compact projection of the closed set of witnesses on a finite torus.

This class contains an open neighborhood of each allowed reference
and admits perturbations in all link directions with arbitrary
correlations. It also includes the nonflat, positive-density set of
$12$-face costs exhibited after (14), where positive density means
one such face per site. The Wilson law conditioned on any such open
neighborhood *inside* the tube is an example. Its unconditioned law
has positive probability of a $34$-face of chord greater than
$4d/\sqrt y$ and fails admission for $y\ge1$.

**PROVED (critical $\ell^4$ norm at smaller amplitude).** There is
also a return about every flat background, including flat fields with
nontrivial holonomies on the torus. Allow a gauge and total $\ell^4$
link error $E\le d_4/y$, where
$0<d_4\le\min(2^{-13},\delta_2/290)$. Then $y_a=1$,
$y'=y-290d_4$, $s_0=1/2$, $c_0=2d_4$ work for this class.

Flatness lets one slide each segment to the base segment across
elementary plaquettes, with the two internal transports on its sides.
Hence $\xi=0$ and the blocked background is flat. Now $A_4=1+288E$
and $A_4E\le2E$ at $E\le2^{-13}$. Formula (15) gives

$$
 E'\le\frac{1+288E}{1-2E}E\le\frac{E}{1-290E}
                      \le\frac{d_4}{y-290d_4}.
$$

The middle comparison follows by multiplication, since
$(1+288E)(1-290E)\le1-2E$. Both denominators are positive.
At every $y>0$, $yq(U_p)\le\min(2y,8d_4^2/y)\le4d_4$ by
the four-link chord bound. This proves (c). Here the straight
coefficient is exactly one in (15). The quadratic error determines
the stated additive loss.

**PROVED (cost of restriction under Wilson).** On a cubic torus of
even side $N\ge4$, at $y\ge1$, the probability of the union of these
two enlarged sets is at most $2^{-N^4/16}$. Any member of either set
has $|1-U_{34}|\le4d/\sqrt y$ at every site, with $d=2^{-13}$.
Choose the $34$-faces based at sites having all four coordinates even.
Keep their initial direction-3 links free and condition on every
other link. The opposite parallel edge of each incident face is
displaced by one transverse unit, so no face meets two free links.
The conditional Wilson laws of
the $N^4/16$ free links are independent. On one link the six staples
give a density $e^{-bq(ug^{-1})}/z_b$ with $0\le b\le6y$.
Indeed each incident real trace is linear in the four real coordinates
of $u$ with a unit quaternion coefficient. The six coefficients add.
Row 1794, Remark LOW, uses this conditional law.

The condition on each selected plaquette is a translated Haar ball
of radius $4d/\sqrt y$ on its free link. To bound its conditional
probability, the Haar radial density for chord $r$ is proportional to
$r^2\sqrt{1-r^2/4}$ for $0\le r\le2$, by the single-face change of
variables used in (5). On $0\le r\le1$ the square root lies between
$1/2$ and one. Bound $z_b$ below on the ball of radius $1/\sqrt{6y}$
where $bq\le1/2$. The conditional probability is at most
$2e^{1/2}(4\sqrt6\,d)^3<1/2$. For the last inequality use
$e^{1/2}<2$ from its series, $\sqrt6<3$, and $12d<1/2$.
Taking the conditional product and then its expectation proves the
volume bound. The positive return therefore controls a rare set of
the Wilson fields even as $y$ grows.

**PROVED (positive densities with tails).** Each enlarged class above
also returns with an unrestricted tail in the following precise sense.
Let $M$ be the number of faces and fix $0<\zeta\le1$. Require only
that the law gives its tube probability at least
$1-\zeta e^{-2s_0 yM}$. Conditional on the tube, the earlier proof
returns the full conditional law. Its complement has the same or
smaller mass outside the new tube. Since $y'\le y$ and $M'\le M$,
this mass is at most $\zeta e^{-2s_0 y'M'}$. For $W\ne\varnothing$
the contribution from the discarded event to the fine exponential
moment is at most $\zeta$, by $q\le2$ and $|W|\le M$. Thus
$c_0+\log(1+\zeta)$ works for the enlarged class. The empty set gives
equality. This class admits strictly positive analytic densities.
For example on a fixed finite torus a product of densities
$e^{-a q(U_e(U^0_e)^{-1})}/z_a$ concentrates in any open tube
about $U^0$ as $a\to\infty$, by the one-link ball bound before (10)
and the finite union bound. Average over site gauges if desired. The
Wilson probability estimate above shows that this extension still
misses bare Wilson entry on large tori.

## Summary

- **PROVED.** On the homogeneous noncommuting sector (11), the best
  uniform returned label is $(y-2h)^2/(y-h)$ for every $y>2h$.
  The $\ell^3$ tube permits variations in all four dimensions at
  amplitude $d/\sqrt y$ and returns for $y\ge1$. The critical
  $\ell^4$ tube about flat fields returns at amplitude $d_4/y$.
  The tail extension allows full-support laws. The two tubes together
  have Wilson probability at most $2^{-N^4/16}$ for every $y\ge1$.
- **PROVED.** The interacting Wilson law obeys the all-profile
  single-plaquette comparison (5). Nevertheless a positive analytic
  law can satisfy the $3/2$ diagonal bound, be exponentially close
  to Wilson in total variation, and match all Wilson marginals
  through a positive fraction of the links, yet violate (c) after a
  fixed number of blocks. The number of steps is fixed before the
  coupling and volume. The construction tests a universal implication
  about admissible laws.
- **ARGUED.** A Wilson proof through this carrier must control the
  volume cost of correlated fields under blocking. This result leaves
  available the conditional law given a full exterior, global
  reflection positivity, and other estimates on the normalized
  interacting law. None follows here from the matched finite data.
- **CITED.** Rows 1464/1467 and 1847 concern the cluster range in the
  published construction. The Wilson weak endpoint on file remains
  existential, $y_F>2^{2800}$. The band movement from this row is zero.
  The proofs use no **GUESSED** input.
- The proofs are by hand. The optional source
  [PolarIdentities.lean](../ym4d-return-astra/PolarIdentities.lean)
  checks polynomial identities used in (12)–(15). To replay it in
  the lead's prepared mathlib environment, from the lane's
  `lean/gapchain` run `lake env sh ../../ym4d-return-astra/check.sh`.
  The checker uses Lean's kernel and the imported mathlib environment
  and prints the axioms for each theorem. The lead-side kernel run
  is pending. No numerical evaluation or compiled decision procedure
  supplies a proof step.

RESULT: Restricted interacting return proved for the dyadic polar block, including an inhomogeneous class at explicit floor 1. Entry certified by subextensive link marginals plus full fine diagonal domination is impossible. (GD-T-1) for the Wilson law remains open. No Wilson band endpoint moved.
