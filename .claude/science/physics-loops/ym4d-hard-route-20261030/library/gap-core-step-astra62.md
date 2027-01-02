# Repo search

FINISH row 1951. Codex, author research text at `582486536`. This
note grants no scientific status. The
target-specific prior file is absent. The November 8 digest covers UV
and stopped-history estimates. Its PR 10141 flat-fibre hit equates
two quadratic minima. Main's `gap-ds-gauge.md` gives a conditional
mixing test. PR 10114's `MASS_GAP_CONSTRUCTION_ASTRA.md` leaves the
crossover open. PR 10133's `MASS_GAP_CW_CROSSOVER_ATTACK.md` leaves
the norm in its block-openness lemma unspecified. I checked these
source passages and searched YM research and soft-route paths on
main and PRs 10114, 10133, 10134, 10141 and 10144 for the exit radius
with exact marginalization or a blocking pressure obstruction. No hit
supplied the finite-coupling test here. The refs checked were
`8b11ae2bb`, `f76f6c649`, `89faef229`, `1e70c7211`, `a2f6a430e`
and `1f20846b8`, respectively. The registry's ST1-CORE-old
is an outer-core substitution in a different proof. Row 1949 owns the
weak-zone return. [Lead's search](prior/repo-search-2026-11-08.md)

**CITED.** Row 1925 already corrects test (4) as logic. A failed
outgoing step does not exclude other entries. Rows 861/877 identify
the vacuum term. Row 1346, lines 59–75, uses bounded absolute mass to
exclude a fixed-scale class along a divergent bare coupling and gives
the common-bulk repair. Rows 863/879 and 1603/1607 give the Wilson
lower pressure bound. Rows 1921 and 1928/1931 give an upper bound by
averaging directional cuts on a cube. Here the volume ratio at
**one step at $11/25$** forces $r_c>47/120$ even after optimizing
the coarse head. This decides the numerical test for the full action.
[Vacuum check](gap-exit-check-astra.md) · [Earlier mass obstruction](gap-blockstep-fable-check-astra.md) · [Row 1925](gap-middle-arch-fable-check-astra62.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of their text, give the Wilson Haar measure, preservation of
sourced mass, GL3 and the gauge-projected transfer in outline lines
239–278, 394–417, 2195–2239 and 2313–2336. Their polymer theorem
requires an activity bound (1271–1279, 1357–1373). CA-I 157263–157293
includes the additive constant in the exact step under its induction
hypotheses. CA-I 49495–49508 concerns admission of backgrounds.
The outline chunk and obligations indices and the CA-I indices locate
these results. GL3 is the character input below. [Outline, pinned source](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2195-L2239) · [CA-I, pinned source](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L157263-L157293)

## The mass that an exit action can carry

**PROVED (hand argument).** Let the fine torus have $N_f$ sites and the
coarse torus $N$ sites. Use probability Haar measure on each positive
link. Put $D=N_f/N$. One isotropic block of side $L\ge2$ has $D=L^4$.
Start in the ordinary periodic sector. K1's eight-sector family
includes this sector (row 1751, §3.1). The strip ball has two coarse
periods at least ten and the other two at least six (row 1916).

Write $x_p=\operatorname{Re}\operatorname{tr}(U_p)/2$. The fine log
density is $y\sum_p x_p+R^f$ with $y\ge s_0=11/25$. The unshifted
Wilson weight $u_y=e^{yx}$ is row 1921's convention (line 25).
An exact step is a probability kernel $K(dV\mid U)$. This includes a
deterministic pushforward. Integrating the kernel gives
$Z_c=Z_f$ on this torus. If its image has a density and admits the
proposed exit representation, write its **full** log density as
$b\sum_p\epsilon_p x_p+\sum_X R^c_X$, with $\epsilon_p\in\{-1,1\}$.
A singular image already fails entry. For a decomposition into real
gauge-invariant terms on nonempty connected link sets, row 1912 uses

$$
 r(R)=\sup_i\sum_{X\ni i}2^{|X|}
 \left(\|R_X\|_\infty+|X|\max_{j\in X}\delta_jR_X\right).          \tag{1}
$$

Here $\delta_j$ is the one-link Lipschitz constant in Euclidean
chord distance on unit quaternions, with all other links fixed.
Write $r_f$ and $r_c$ for this norm on the fine and coarse remainders.

For any such interaction on $N$ sites,

$$
  2\sum_X\|R_X\|_\infty
  \ \le\ \sum_X |X|2^{|X|}\|R_X\|_\infty
  \ \le\ 4Nr.                                                     \tag{A}
$$

The second sum counts the terms at each of the $4N$ links. Every
support is nonempty. Row 1912, lines 39–44 and 278–283, charges
additive constants to this norm. By (A), adding $R$ to the log
density changes $\log Z$ by at most $2Nr$. A
constant of $c$ per site attains this cost when $c/4$ is put on each
link. The argument applies to every decomposition in (1).

### The finite-volume pressure bounds

Let $H(t)=\int e^{t x(g)}\,dg$. The spin-zero coefficient of the
Wilson character expansion is

$$
 H(t)=\sum_{k\ge0}a_k(t),\qquad
 a_k(t)=\frac{(t^2/4)^k}{k!(k+1)!}.
$$

**CITED, with the remainder used here.** Take spin zero in GL3 in the
outline, 2195–2231, multiply back $e^t$, and use the displayed series
for $I_1(t)$. At zero $H(0)=1$, and $H(-t)=H(t)$ by $g\mapsto-g$.
For $Q=t^2/[4(m+2)(m+3)]<1$,
the tail after $a_m$ is between zero and $a_{m+1}/(1-Q)$ because
all ratios starting at $a_{m+2}/a_{m+1}$ are at most $Q$. The series converges
for every finite $t$. Its positive terms give $H(t)\ge1+t^2/8$.
Since $(k+1)!=\prod_{j=1}^k(j+1)\ge2^k$, comparison term by term
gives $H(t)\le\exp(t^2/8)$. These bounds include the whole tail.

**CITED and applied on the fine torus.** Rows 863/879 and 1603/1607
give $N_f^{-1}\log Z_f(y,0)\ge3\log H(y)$. Here are the checks on
the sign, the period and the normalization. Keep the three temporal
face orientations in the action. The single spatial-link time kernel
is $C(g,h)=\exp(y\langle g,h\rangle)$ in unit-quaternion coordinates.
Its operator is positive because each term
$y^m\langle g^{\otimes m},h^{\otimes m}\rangle/m!$ is a positive
finite-rank kernel, of trace $y^m/m!$. Their sum converges in trace
norm. $C$ has constant eigenfunction with eigenvalue $H(y)$.
On a spatial slice take the tensor product on its $B$ links.
Integration of the temporal links averages the next slice over
vertex gauge rotations. Denote this orthogonal projection by $P$.
The product commutes with $P$ by simultaneous left and right
invariance of the chord inner product. Periodic integration of the
slice kernels is $\operatorname{Tr}[(C^{\otimes B}P)^t]$ at time
period $t$, obtained by multiplying their kernels in time order and
identifying the last slice with the first. The positive trace-class expansion also
justifies this identity by finite-rank approximation (the power
series is uniform on the compact group). Its constant eigenvector
contributes $H(y)^{Bt}=H(y)^{3N_f}$. Positivity bounds the remaining
trace below by zero for odd and even $t$. In the resulting
electric-only probability, flip one spatial bond by the central
$-1$ in every time slice. All temporal traces stay fixed. Each
spatial plaquette using that bond changes sign. Thus every spatial
trace has mean zero. Jensen restores their exponential with mean at
least one. This proves the lower bound with the periodic wrap included.

**PROVED on the coarse rectangle.** For coarse periods $n_i\ge6$ put

$$
 W=\sum_{i=1}^4\frac{n_i}{n_i-1},\qquad p=W/2\le12/5 .
$$

Use the directional cut lists of rows 1921 and 1928 (check 1931).
Choose direction $i$ with weight $w_i=n_i/[(n_i-1)W]$, then one of
its $n_i$ layers uniformly as a cut. Keep all faces containing $i$
except those based at the cut layer. A face in directions $i,j$ is
kept with weight $w_i(1-1/n_i)+w_j(1-1/n_j)=1/p$. Thus the original
Boltzmann product is the weighted geometric mean of the list products
with coupling $pb$. Within each list proceed from just past the cut
in increasing order. Each face has a fresh far transverse edge
because its other occurrence in the list would be in the next
layer. No other face of the current layer uses that edge. Reverse-order Haar
integration therefore gives one factor $H(pb)$ per face, also for
negative plaquette signs by Haar symmetry. Weighted Hölder gives

$$
 \frac{1}{N}\log Z_c(b,0)
 \le \frac{6}{p}\log H(pb)
 \le \frac{3p}{4}b^2\le\frac95 b^2 .                              \tag{B}
$$

The exponent $6N/p$ is the weighted count of kept faces. No
thermodynamic limit enters (B).

**PROVED (all block maps).** Equating the masses and using (A), (B)
on opposite sides gives

$$
  2r_c\ \ge\ D\bigl(3\log H(y)-2r_f\bigr)-\frac95 b^2.             \tag{C}
$$

In particular $y^2/8\ge121/5000$. Integration of $1/(1+x)$ gives
$\log(1+u)\ge u/(1+u)$ for $u\ge0$. Hence
$3\log H(y)\ge363/5121>17/240$, since
$363\cdot240-17\cdot5121=63$.
For $|b|\le11/25$, the last term of (C) costs at most
$1089/3125<7/20$ (cross-product difference $95$).
If $r_f\le1/64$ the fine pressure lower bound stays positive. On
every $D\ge16$, (C) now gives

$$
 r_c>\frac{47}{120}-16r_f .
$$

Thus $r_c>47/120$ on Wilson and $r_c>17/120$ throughout this
fine neighbourhood. Both exceed $1/64$. This tests **all** allowed
Wilson heads, including the best choice of $b$ and all decompositions
of its remainder. Positive-step compositions preserve the same mass
and have $D\ge16$, so taking more steps cannot repair the inequality.

## A Wilson input strictly outside the ball

**PROVED.** The bare Wilson ray itself intersects the ball as far as

$$
                  y_* = \frac{11}{25}+\frac{1}{30720}.
$$

This is a **zero-step** endpoint. At head $b$ the plaquette
decomposition has norm $480|y-b|$. A link belongs to six plaquettes,
each of size four, and each trace $x_p$ has sup norm and link
Lipschitz constant one. This Lipschitz bound follows by
quaternion isometry and projection onto one coordinate. It is attained
between $1$ and $-1$ when the other links are identity.

For optimality, change just one link from $1$ to $-1$ at the identity
configuration. Write $d_X$ for the absolute change of $R_X$ divided
by two. Then $d_X\le\|R_X\|_\infty$ and $d_X\le\delta_iR_X$.
Only incident sets contribute. A gauge-invariant function on a
forest is constant because vertex rotations can fix each successive
edge to $1$, starting at a root. Every set with $d_X>0$ thus has
at least four links on these tori (row 1916). The six changed
plaquettes give $\sum_{X\ni i}d_X\ge6(y-b)$ when $0\le b\le y$.
Even allowing different signs in the proposed head gives this same
lower bound, since $\sum_{p\ni i}(y-b\epsilon_p)\ge6(y-b)$.
Each such $d_X$ costs at least $16(1+4)d_X$ in (1). This proves
optimality for $y\ge s_0$, with $b=s_0$ attaining the minimum.
Consequently $480(y-s_0)\le1/64$ gives exactly the displayed endpoint.
The attaining terms $(y-s_0)\epsilon_p x_p$ use the same local
plaquettes on every period. For a temporal centre twist in spatial
direction $j$, place its signs on the temporal $j$-faces crossing
both cuts. Flipping the spatial $j$-links across the spatial cut in
one time slice moves the temporal cut by one layer. The two opposite
$j$-links in every affected spatial face acquire cancelling signs.
This Haar-preserving change works for the head and the residual,
including after multiplication by any interpolation parameter.
The zero-step witness thus has the required period compatibility.

There is no least real coupling strictly above $y_*$. Use
$y_1=13201/30000=s_0+1/30000$. It lies outside even with a freely
chosen head. Equation (C) rules out every positive-step entry at
$y_1$ and at every $y>y_*$. At $s_0$ the same positive-step
obstruction holds, and the original Wilson action already qualifies.

## One local block map and its Wilson head

**PROVED.** Use side two. For an oriented positive coarse bond from
$z$ to $z+2e_\mu$, write $S$ for the straight two-link transport.
For each of the six signed unit vectors $v$ transverse to $e_\mu$,
let $P_v$ go from $z$ to $z+v$, along two $\mu$ links, and back by
$-v$ to the endpoint. With the quaternion inner product
$\langle a,b\rangle=\operatorname{Re}\operatorname{tr}(ab^*)/2$, put

$$
 h(t)=\tfrac12(1+t^2),\qquad
 A_c(U)=\tfrac16\sum_v h(\langle P_v,S\rangle)P_v,\qquad
 K(dV\mid U)=\prod_c\bigl([1+\alpha\langle V_c,A_c(U)\rangle]\,dV_c\bigr),
 \quad \alpha=1/64.                                                \tag{D}
$$

Here the product is of the one-link densities against independent
probability Haar. Each $|A_c|\le1$, and the first Haar moment of $V_c$
vanishes by $V_c\mapsto-V_c$. Each factor is positive and integrates
to one. Both $S$ and $P_v$ transform by the two endpoint rotations.
Thus (D) is gauge covariant. It uses the same local rule on every
period, respects coordinate symmetries, and reads the reversed bond
by inversion. Periodicity of this kernel alone would not prove
period compatibility of a logarithmic interaction expansion.

This map differs from the tested families of rows 1793/1796
(checks 1795/1798). By rotational invariance on $S^3$, the second
moment of each coordinate is $1/4$ and the mixed moments vanish.
The conditional first moment of $V_c$ is therefore $\alpha A_c/4$.
Vary just one longitudinal link on one displaced path as
$e^{\mathbf i\theta}$ and hold all other links at $1$. Then
$6A_c=5+h(\cos\theta)e^{\mathbf i\theta}$. The term
$\cos^2\theta\,e^{\mathbf i\theta}/2$ contributes
$e^{3\mathbf i\theta}/8$.
Each fixed-tree face transport in row 1796, (3), visits a given link
at most once. Its path consists of a simple path in each of two disjoint
trees and one crossing. Its first moment, including fixed linear combinations
of those paths, has only harmonics $0,1,-1$ on this test.
The straight path does not read the varied link. Also $|A_c|$ changes
from $1$ to $2/3$ between $\theta=0$ and $\pi$. A group-valued mean
followed by a fixed independent central rotation has constant
first-moment length. Row 1796, (8), in addition factors out two raw
end bonds on a side-four stencil. Even that raw-end property fails
here. Vary just the first straight bond as $g=e^{\mathbf i\theta}$,
with all other links at $1$. Then $A_c=h(\cos\theta)1$ has variable
length. A raw left end times a middle independent of that end would
have first moment $gB$ for fixed $B$, also after mixing such middles.

On even coarse periods (D) also preserves ordinary link-reflection
positivity of Wilson. A mirror midway between coarse sites is a
fine site plane. The opposite mirror on an even coarse cycle is also
a fine site plane. For a coarse observable supported on links with
both ends in one half, the transverse detours reach at most the
bounding fine planes. Conditional expectation of this observable in
(D) thus uses only fine links in the closed half. The two coarse
halves use disjoint kernel factors, and reflection exchanges them.
To see positivity of the fine reflection form, condition on the tangential
links in the two planes. Every Wilson face lies in one closed half,
and boundary face weights are positive. The two interior integrals
are complex conjugates. The form is an integral of a squared modulus.
The mass obstruction itself needs only the ordinary sector on one
allowed torus, even if more reflections are imposed on a candidate.

### An expansion in Wilson characters with a rational tail

For the fine Wilson input one has an explicit expansion of the
**blocked density** at $s_0$ and $y_1$. On each fine face use

$$
 e^{y x(g)}=\sum_{j\ge0}\frac{(y/2)^j}{j!}\,
              \chi_{(\mathbb C^2)^{\otimes j}}(g).
$$

The character on the right is $(\operatorname{tr}g)^j$ by
multiplicativity of trace on tensor products. Its absolute value is
at most $2^j$. The degree-$m$ truncation $W_m$ has one-face absolute
error at most

$$
 T_m=\frac{(1/2)^{m+1}}{(m+1)!}\frac{1}{1-1/[2(m+2)]}
       \qquad(0\le y\le1/2).
$$

This sums a geometric majorant for the remaining ratios. The
original weight is at least $1/2$, since $e^{1/2}\le\sum_{k\ge0}2^{-k}=2$.
Thus $|W_m/e^{yx}-1|\le 2T_m$. For $2T_m<1$ the truncation is
positive, and its one-face log error is at most
$2T_m/(1-2T_m)$ by integrating $1/(1+x)$.
Multiply the upper and lower pointwise bounds over all $6N_f$
faces and integrate the positive kernel (D). The resulting uniform
log error **per coarse site** also bounds the difference of the two
log partition functions per coarse site. For the density it gives

$$
 \frac1N\big|\log\rho'_m(V)-\log\rho'(V)\big|
 \le 6D\,\frac{2T_m}{1-2T_m}.                                    \tag{E}
$$

Here $\rho'_m$ uses the polynomial on each fine face. Finite products
are sums of characters or matrix coefficients, and (D) itself is
polynomial in link coordinates. For $m=6$,
$T_6=1/604800$. At $D=16$ the error in (E) is at most $96/302399<1/3000$.

The degree-six polynomial alone certifies the strict fine pressure
threshold at both test inputs once its tail is paid. Put $d=1/302399$
and $H_6(y)=\int W_6\,dg$. Replacing all fine faces by $W_6$ costs
at most $6d$ per fine site by (E). The truncated electric transfer
uses the same positive tensor kernels as the full transfer. Its
constant state supplies $H_6(y)^{3N_f}$. In its electric-only
probability the same sign flip gives mean zero for each spatial
$x_p$. Since $\log W_6(U_p)\ge yx_p-d$, Jensen for the spatial
factors costs at most a further $3d$ per fine site. Haar odd moments
vanish and the quadratic moment is $1/4$, so $H_6(y)\ge1+y^2/8$.
Consequently

$$
 \frac{\log Z_f(y,0)}{N_f}\ge3\log H_6(y)-9d
 \ge\frac{363}{5121}-\frac9{302399}>\frac{17}{240}.
$$

The last inequality is $63\cdot302399>9\cdot5121\cdot240$.
This covers every omitted fine character in the pressure test.
The next estimate controls one plaquette coefficient without a
volume factor.

### The coefficient after one step

Norm (1) permits different allocations between head and remainder.
For a definite readout take the coefficient of $\sum_p x_p$ in the
Haar least-squares fit of the coarse **log density**, with an
intercept. Write $b_H$ for the signed coefficient and
$\widehat b=\max(0,b_H)$ for the fit with a nonnegative head.
For a single face define $b_p=4\int x_p(V)\log\rho'(V)\,dV$.
Different elementary faces are orthogonal under product Haar because
one of their links occurs only once in the pair. Each $x_p$ has mean zero
and squared norm $1/4$ by the coordinate moment above. Therefore
$b_H=(6N)^{-1}\sum_p b_p$. This definition also works on rectangles
where the orientations need not give the same coefficient.

**PROVED.** Fix all coarse links off the four links of $p$. Absorb
their kernel factors into a positive probability on the fine field,
with expectation $E$. Its normalizing factor is independent of the
four links. Set $h_c=\langle V_c,A_c(U)\rangle$ on those links. Up
to that constant the log density is the convergent logarithm

$$
 \log E\!\prod_{c\in p}(1+z h_c)
   =\sum_{k\ge1}\frac{(-1)^{k+1}}{k}
          \left[E\!\prod_{c\in p}(1+z h_c)-1\right]^k,
 \qquad z=\alpha.                                                  \tag{F}
$$

Each $h_c$ is a fundamental matrix coefficient in $V_c$ or a sum
of them. Products are coefficients of tensor powers. At $R=1/8$
the sum of absolute coefficients of the bracket weighted by $R^j$
is at most $S_R=(1+R)^4-1=2465/4096<1$. The sum for the full
logarithm is at most $S_R/(1-S_R)=2465/1631$. This estimate holds
for every exterior, volume and positive fine input. Every monomial
of degree less than four misses a plaquette link. Integrating that
link against $x_p$ kills the monomial. The omitted terms of degrees
$j\ge m$ in $b_p$ cost at most $4(\alpha/R)^mS_R/(1-S_R)$, since
$|x_p|\le1$. Taking $m=4$ gives

$$
 |b_p|\le \frac{4}{8^4}\frac{2465}{1631}<\frac1{512},
 \qquad |b_H|<\frac1{512},\qquad 0\le\widehat b<\frac1{512}.        \tag{G}
$$

In the last comparison $4\cdot2465<8\cdot1631$. Since
$(9/5)(1/512)^2<1/120$, (C) gives $r_c>9/16$ at this head for
Wilson, and $r_c>5/16$ if $r_f\le1/64$. This is a lower bound
on the full norm for every choice of the terms representing the
remainder. Conversely for bare Wilson and **any** exact map, (C)
forces $|b|>3/4$ if one insists on $r_c\le1/64$, since
$1/32+(9/5)(3/4)^2<17/15$. Head extraction is unnecessary for
this latter obstruction.

## A separate pressure check

**PROVED for bare Wilson.** A direct sign average supplies a separate
check of the mass mismatch. Use a long direction as time on the fine torus. Its length
$t$ is at least $20$. Split its cycle into the singleton layer $0$
and the string $1,\ldots,t-1$. Give each spatial bond an independent
uniform sign on each string, constant through that string. Leave
temporal links fixed. Product Haar is unchanged. At a fixed field,
the mean over signs kills every spatial trace and the traces of
temporal faces between strings. Distinct bonds in a spatial face
have independent signs. Jensen in the signs retains the other
temporal faces as a lower bound for $Z_f$. With the temporal links
held fixed, integrate the spatial layers from $t-1$ down to $2$.
Each far spatial edge then occurs in just one remaining face and
gives $H(y)$. Thus
$\log Z_f/N_f\ge3(1-2/t)\log H(y)$, including every cut cost.

On the coarse torus, integrate one coarse link at a time. Apply
six-factor Hölder to its six incident face factors. After a set of
links has been integrated each factor is the sixth root of the
integral of its original sixth power over the links of that face
already visited. This assertion follows at the next link by raising
each factor to its sixth power in Hölder. At the end the result is
$Z_c(b,0)\le H(6b)^N$. With $D\ge16$, $|b|\le s_0$, (A) now gives

$$
 2r_c>\frac9{10}\frac{17}{15}-\frac{(6s_0)^2}{8}
      =\frac{51}{50}-\frac{1089}{1250}=\frac{93}{625}.
$$

Even this weaker bound gives $r_c>93/1250>1/64$ on the bare input.
In fact the sign-average proof also works with fixed fine plaquette
signs. Deleted traces still average to zero and each retained face
integrates to $H(\pm y)=H(y)$. Combining its fine lower bound with
(B) gives a bound in each such sector. The fine pressure per site
exceeds $51/800-2r_f$, which is positive for $r_f\le1/64$. Thus
$r_c>67/200-16r_f\ge17/200>1/64$ with any allowed coarse head and
any coarse signs. This tests the sectors before averaging them.

## What the result says about CORE

**PROVED.** For the unshifted Wilson inputs $y>y_*$, no chain of
one or more exact side-$L$ steps, $L\ge2$, reaches the literal exit
ball. Zero steps fail there too. This rules out that choice of core
level and class for (CORE) if the class
$B(y_c)$ contains this Wilson member at that $y_c$ and carries
its full mass. For other inputs, (C) is a necessary mass test. The
argument rules out entry into a period-compatible family already
on its untwisted torus.

**PROVED, different Wilson convention.** The outline uses
$e^{-y(1-x_p)}$ per fine plaquette. Throughout
$s_0\le y\le y_1<1/2$, (B) on the fine torus bounds its log mass per
site by $(9/5)y^2-6y\le9/20-66/25=-219/100$.
The head in row 1912 has log mass at least zero by Haar Jensen.
Equation (A) and exact mass therefore require $r_c\ge438/25$ for
$D\ge16$ if that fine convention is used with the stated coarse
head.

**PROVED, given an exact scalar split.** Rows 877 and 1346 explain
the relevant repair. Allow the unnormalized coarse log density to
contain $cN$ in addition to the head and residual in (1). For
unshifted bare Wilson, any such split with $|b|\le s_0$ and
$r_c\le1/64$ must have $c>47/60-1/32=361/480$. This follows by
adding $c$ on the coarse side of (C) before solving for the radius.
If $c$ is the same for every time period and centre sector at fixed
spatial side $n$, subtracting $c n^3 t$ from $\log Z(t)$ subtracts
$c n^3$ from its limiting pressure per time. The two changes cancel
in $X(t)$ of row 1751, also for the sector average. Such a split
requires a common scalar and a period-compatible residual. Choosing
an independent normalization at each period does not give that
information.

**ARGUED / open.** Row 1924 also permits a class specified by the
release actions. Applying the mass test to those actions requires
their absolute normalization. Exempting a
common bulk scalar removes the absolute pressure bound on that scalar.
Whether the field-dependent terms then fit radius $1/64$ remains
open. This result imposes no condition on the weak return under
study in row 1949.

## Verification

The inequalities above are hand proofs. PROVED and CITED refer to
the displayed arguments and identified sources. ARGUED denotes an
open step. No GUESSED value enters a bound. The two finite arithmetic
implementations use exact arithmetic. The reproduction commands run
from the lane folder.

```sh
python3 -I ym4d-core/check_bounds.py
(cd lean/gapchain && lake env lean ../../ym4d-core/CoreStep.lean)
```

The Python `Fraction` run passed, including the two distinct
pressure comparisons. It took less than one minute. The
[Lean file](../ym4d-core/CoreStep.lean) contains
the rational comparisons and the two real implications from (C).
Its tactics construct terms for the Lean kernel. The trust base for
that check is Lean 4.33.1 and mathlib at `0df444a360ea` as pinned in
the lane, with their foundational axioms. The file prints the axioms
of each result. It
uses no compiled decision procedure. The kernel run belongs to the
lead and its receipt is pending. The analytic estimates and kernel
construction have only the author's hand check. [Exact arithmetic script](../ym4d-core/check_bounds.py)

## Summary

The preserved log partition function per coarse site exceeds what
the exit ball allows. On bare Wilson at $11/25$ or $13201/30000$, every allowed
head costs $r_c>47/120$. The explicit detour kernel gives
$0\le\widehat b<1/512$ and $r_c>9/16$ at that head. The obstruction
persists under further coarsening and for a fine perturbation of
norm $1/64$. A common extensive vacuum can be carried separately in
the thermal observable. Its removal changes the entry problem.

RESULT: PROVED by hand for the full unshifted Wilson action. Every exact four-dimensional block chain with volume ratio at least 16 from $y\ge11/25$ misses the literal radius $1/64$ ball. Zero-step entry ends at $11/25+1/30720$. CORE with a separately carried bulk scalar remains open. Lead-side Lean check pending.
