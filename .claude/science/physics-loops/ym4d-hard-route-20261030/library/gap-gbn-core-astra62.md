# Repo search

Row 2028, Codex research at `973b43f5c`. The target-specific prior file
is absent. The registry has no separate owner. The lead's November search
covered main and the YM4D PRs. Row 2008 records the five-ref G-BN search.
On PR 10114 at `f76f6c649` I checked `MASS_GAP_LOCAL_BLOCK_ASTRA.md`
106–166 (one positive loop correlation) and `MASS_GAP_CONSTRUCTION_ASTRA.md`
170–215 (a rate that decreases with volume). On main at `8b11ae2bb`,
`research/mass-gap/library/gap-skeleton-max.md` 190–196 asks for fixed-size
hypercontractivity. The lane's `lean/gapchain/GapChain/Transfer.lean`
treats integral kernels. The Lean files of rows 2014–2015 treat cycles
and local corrections. [Lead's search](prior/repo-search-2026-11-08.md) ·
[Row 2008](gap-gbn-guide-astra62.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of their text, give the one-link kernel, Haar projection and stack
law in GL3, GL8 and GL13–14. I used chunk 02 and the obligations index,
then checked outline lines 2197–2231, 2315–2335 and 2456–2498 at
`31a47c543775`. GL14 calls its two-neighbour formula the “conditional
density”. CA-I 47616–47634, indexed in chunk 04 of items 4.12–4.19,
credits Tadeusz Balaban's CMP 96, Proposition 2.7, at the trivial
background. That coercivity estimate addresses a different operator.

**CITED.** Row 2005 §6 conjectured failure of (a) at large coupling.
It tried an alternating sheet. Rows 2008, 2010 and 2012 tested several
ends, including constant noncommuting links. Rows 2007 and 2013 check
the consumer in rows 2005 and 2009. Row 2011 gives the score criterion.
Row 2015 gives a finite sufficient test. Row 2014 and check 2020 concern
pointwise curvature. Row 1967, Lemma ROT, gives the two rotation angles
used below. Row 1984 studies concentration on one twisted cycle.
[Row 2005](gap-crux-after-bn-fable.md) · [Row 2009](gap-gbn-astra62.md) ·
[Check 2013](gap-gbn-astra62-check-opus.md) · [Row 2011](gap-gbn-fable.md) ·
[Row 2015](gap-gbntool-astra62.md) · [Row 1967](gap-direction-fable.md) ·
[Row 1984](gap-dia-fable.md)

## Uniform counterexample at large coupling

**PROVED by hand, pending independent review.** At $\beta_1=2^{23}$,
$\bar a_G>51/100$ on every rectangular spatial torus with even periods
at least four. The same bound holds at every larger coupling. Two explicit
diagonal pins violate a necessary inequality for (a).

Write $N$ for the number of spatial sites. Give the positive links the
product of the unit round metrics on $SU(2)$. Use normalized product Haar
$d\sigma$ on links and $dg$ on vertex gauges. A gauge sends
$x_{zz'}$ to $g_z x_{zz'}g_{z'}^{-1}$. Let $S(w)$ sum the real parts
of elementary spatial plaquettes, one per square. The bridge mean $H_f$
is the expectation under
$$
 \bar\nu_{xy}(dw)\propto e^{\beta S(w)}k(x,w)k(y,w)\,d\sigma(w),
 \qquad k(x,w)=\int e^{\beta\langle x^g,w\rangle}\,dg .
$$
The bracket is the sum of Euclidean quaternion inner products on links.
At this torus and coupling, $\bar a_G$ is the least $A$ such that
$|\nabla_x H_f|\le A(H_{|\nabla f|^2})^{1/2}$ for all end pairs and
all smooth invariant $f$.

If $f$ is invariant and 1-Lipschitz, then
$$
 |H_f(X',X')-H_f(X,X)|\le 2\bar a_G\,\mathrm{length}(X\to X').
 \tag{1}
$$
For smooth $f$ this follows from the definition of $\bar a_G$ and symmetry
in the two pins. Each partial derivative costs at most $\bar a_G$ times
the pin speed, since the gradient energy of $f$ is at most one.
For a Lipschitz $f$, average its left translates against a smooth
approximate identity on the product group. These translates preserve
the Lipschitz bound. Average the result over vertex gauges, also
isometries. The resulting smooth invariant functions converge uniformly
to $f$ on each finite torus. Their bounds pass to the limit.

The test below is chordal distance to one middle orbit. The orbit moves
farther than the pin. A quadratic energy estimate controls the middle
field at finite temperature.

## Two preferred middle fields

**PROVED.** Take the orthogonal imaginary quaternion units $i,j$.
A constant field $U=U(s,t)$ has
links $e^{is}, e^{jt},1$ in the three directions. Define a constant pin
$X=X(s,t)$ on the same axes with angles
$$
 p=s+\arcsin(\sin(2s)\sin^2t),\qquad
 q=t+\arcsin(\sin(2t)\sin^2s),\qquad 0.                 \tag{2}
$$
Use the principal inverse sine. For the other middle field and pin,
exchange $s$ and $t$. The axes stay fixed.

Put $F_X(w)=S(w)+2\langle X,w\rangle$. The field $U$ is stationary for
$F_X$ under every individual link variation. Indeed, for unit quaternions
$A,B$, the commutator has real part
$1-|AB-BA|^2/2=1-2|\operatorname{Im}A\times\operatorname{Im}B|^2$.
Thus $S(U)/N=3-2\sin^2s\sin^2t$. The two axes are perpendicular.
The squared cross product is the product of the squared lengths minus
the squared inner product. Varying either axis at fixed length has zero
first derivative here. The same holds for its overlap with its aligned pin.
The third link is the identity, so its two commutator traces also have
zero first derivative. Translation symmetry makes the derivative on one
link equal to the derivative per site under the same change on all
parallel links. The two angular derivatives of $S/N$ are
$-2\sin(2s)\sin^2t$ and $-2\sin(2t)\sin^2s$. The pin term cancels both
by (2), including after the exchange.

Set $D=2\sin s\sin t$ for positive acute angles. Only plaquettes in
directions 1 and 2 have nonzero $|1-U_P|$. On each, its value is $D$.
Let $c_X=\min_e\langle X_e,U_e\rangle$. For every $w$,
$$
 F_X(U)-F_X(w)\ \ge\ (c_X-3D-D^2/2)\sum_e|w_e-U_e|^2 .       \tag{3}
$$
To see this, put $v_e=w_e-U_e$. Expand each plaquette product as
$w_P=U_P+L_P(v)+R_P$. The linear term inserts one difference.
In an inverse slot it inserts its quaternion conjugate.
Telescope the product once, then telescope the factors before each
insertion. All undifferenced factors still have norm one. Hence
$|R_P|\le\sum_{a<b}|v_a||v_b|\le(3/2)\sum_{a\in P}|v_a|^2$.
The exact change in its real part is
$$
 \langle1-U_P,L_P(v)+R_P\rangle-\tfrac12|w_P-U_P|^2 .
$$
The tangent part of the linear terms cancels the tangent pin derivative
by stationarity. The normal component of $v_e$ is
$-|v_e|^2U_e/2$. It contributes
$|v_e|^2|1-U_P|^2/4$ to the plaquette linear term
and $-|v_e|^2\langle X_e,U_e\rangle$ to the pin term.
Each link meets at most two of those plaquettes. Sum the remainder and normal
bounds, then drop the negative squares. This proves (3) globally.

For the reverse bound, telescoping gives $|w_P-U_P|^2\le4\sum_{a\in P}|v_a|^2$.
Each edge meets four spatial plaquettes. The negative square just dropped
therefore costs at most $8\sum_e|v_e|^2$ on the other side.
The pin costs at most $\sum_e|v_e|^2$. The radial plaquette term has
favourable sign. Thus the upper coefficient for $F_X(U)-F_X(w)$ is
$9+3D$.

Fix these angles for the rest of the proof.
$$
 s=3/8,\qquad t=5/16,\qquad d=s-t=1/16 .
$$
Both arguments of the inverse sine in (2) lie in $[0,1/10]$, since
they are at most $2st^2$ and $2ts^2$. Hence $c_X\ge99/100$.
Also $D\le 2st=15/64$. Substitution gives, for both pins,
$$
 \tfrac14\|w-U\|^2 \le F_X(U)-F_X(w)\le 10\|w-U\|^2 .         \tag{4}
$$
Here and below $\|\cdot\|$ on link arrays denotes the Euclidean product
norm of quaternion differences. The finite rational comparisons in this
proof are listed in the replay.

## Separation after minimization over every gauge

**PROVED.** Write $U'=U(t,s)$. On every rectangular spatial torus with
periods at least four,
$$
 \min_g\|U'-U^g\|=\sqrt{2N}\,2\sin(d/2).                        \tag{5}
$$
The identity gauge attains this value. The lower bound must include gauges
that vary slowly across the torus.

Write $g_z=a_z+b_z$ with $a_z$ real and $b_z$ imaginary. Write $z+j$
for the positive neighbour of $z$ in direction $j$. Multiplying by the endpoint units gives
the squared cost $|g_{z+j}-T_jg_z|^2$, where
$T_jg=(U'_j)^{-1}gU_j$. Put $e_1=i$ and $e_2=j$ for the two quaternion
axes. Let $P_j$ project the imaginary space onto its $e_j$ axis.
On $\mathrm{span}(1,e_j)$, $T_j$ rotates by $d_j=d,-d$,
respectively. On its orthogonal plane it acts by the rotation through
$-(s+t)$ about $e_j$. This follows from anticommutation with $e_j$ on
that plane. Let $O_j$ denote this rotation on the imaginary space, fixing
its axis. The imaginary-to-imaginary block of $T_j$ is
$O_j-(1-\cos d)P_j$. Put $O_3=T_3=I$ on their respective spaces.

First, for every imaginary site field $b$,
$$
 E_O(b):=\sum_{z,j}|b_{z+j}-O_jb_z|^2\ \ge\ (2/63)\|b\|^2 .     \tag{6}
$$
The normalized characters of a finite rectangular torus are an orthonormal
basis by the finite geometric sum in each coordinate. In this basis each
shift is multiplication by a phase.
For either of the first two rotations the three eigenvalues are
$1,e^{i(s+t)},e^{-i(s+t)}$ in the complexification. They have pairwise
distance at least $2\sin((s+t)/2)>2/3$. Indeed $s+t=11/16$ and
$\sin x\ge x-x^3/6$. The distance of the two nonreal eigenvalues is
$2\sin(s+t)$ and is larger. For a phase $\zeta_j$ choose the nearest
eigenvalue and let $L_j$ project onto its line. Every other eigenvalue
is at least half the separation from $\zeta_j$, by the triangle inequality.
Hence $|(\zeta_j-O_j)b|^2\ge (1/9)|(1-L_j)b|^2$ on that mode.

The eigenlines of a rotation about the first axis have unit vectors
$e_1,(e_2\pm\mathrm{i}e_3)/\sqrt2$. Those for the second have
$e_2,(e_3\pm\mathrm{i}e_1)/\sqrt2$. Here $\mathrm{i}$ is the Fourier
scalar and $e_3$ is the third imaginary quaternion axis. Every cross
inner product has modulus at most $1/\sqrt2\le5/7$. For unit generators
$u,v$ of two lines, the nonzero eigenvalues of their projection sum
are those of the two-column Gram matrix. Its top eigenvalue is
$1+|\langle u,v\rangle|$. Thus the two squared perpendicular components
sum to at least $(2/7)|b|^2$. Sum over modes to get (6).

For the full cost put $A^2=\sum_{z,j}|a_{z+j}-a_z|^2$,
$B^2=\sum_z|b_z|^2$, $c=\cos d$ and $m=4(1-c)$.
Its scalar block is at least $m\|a\|^2+cA^2$, by expanding the
two diagonal terms and their product in each squared difference.
Its imaginary block is at least $E_O(b)-2(1-c)B^2$. Indeed the
extra products are $2(1-c)\sum_z\sum_{j=1}^2\langle P_j b_{z+j},P_j b_z\rangle$.
Cauchy–Schwarz bounds their absolute sum by $2(1-c)B^2$, since the axes
are orthogonal. The full cross term for direction $j=1,2$ equals
$$
 -2\sin d_j\sum_z (a_{z-j}-a_{z+j})\langle b_z,e_j\rangle .
$$
Reindexing the periodic sum gives this central difference.
Its norm obeys $\|a_{\cdot-j}-a_{\cdot+j}\|_2\le2\|a_{\cdot+j}-a\|_2$
by translation and the triangle inequality.
Cauchy–Schwarz in the sites and the two axes bounds the full cross term
by $4dAB$ in absolute value.

Now $c\ge9/10$, $2(1-c)\le d^2$ and $m\le2d^2$.
Completing the square gives $cA^2-4dAB\ge-4d^2B^2/c$.
Since $2/63>(3+40/9)d^2$, the full cost is at least
$m(\|a\|^2+B^2)=mN$. Here each $g_z$ is a unit quaternion.
Equality at the identity gauge and $m=8\sin^2(d/2)$ give (5).

## Return to finite coupling

**PROVED.** For the diagonal pin $(X,X)$, let $D_U(w)$ be chordal distance
to the orbit of $U$. The following bound holds also for the exchanged pin.
For every $\beta\ge 2^{23}$,
$$
                 H_{D_U}(X,X)<\sqrt N/120 .                     \tag{7}
$$
Keep the frame of the first pin and integrate the relative frame $h$.
The exponent before multiplication by $\beta$ is
$$
 H(w,h)=S(w)+\langle X,w\rangle+\langle X^h,w\rangle
       =\tfrac12\big(F_X(w)+F_X(w^{h^{-1}})\big).
$$
This law and the original bridge give the same mean for every invariant
function. Change $w$ by the inverse of the first frame in the two Haar
integrals. Product Haar, $S$ and the test are invariant. The remaining
relative frame is Haar before tilting. This is the frame law of row 2009 §6.

Let $Z=\int e^{\beta H}\,dw\,dh$, with normalized Haar throughout.
Both squared distances in the lower bound (4) are at least $D_U(w)^2$.
Thus $H\le F_X(U)-D_U(w)^2/4$ everywhere. For a lower bound on $Z$,
fix $\tau=2^{-14}$. Put every $w_e$ within chordal distance $\tau$ of
$U_e$ and every $h_z$ within $\tau$ of 1. In the second frame each link
then lies within $3\tau$ of $U_e$, by the triangle inequality and the
isometry of multiplication by a unit. By the upper bound (4),
$F_X(U)-H\le 5(3+27)N\tau^2=150N\tau^2$ on this set.

A single normalized Haar ball of chordal radius $\tau\le1$ has mass
at least $\tau^3/32$. Indeed the unit three-sphere has polar angle density
$(2/\pi)\sin^2\theta$ by its area element and
$\int_0^\pi\sin^2\theta\,d\theta=\pi/2$.
Angle at most $\tau$ implies chord at most $\tau$.
Use $\pi/4=\int_0^1(1+x^2)^{-1}dx<1$ and
$\sin\theta\ge\theta-\theta^3/6\ge\theta/2$ on $[0,1]$ and integrate.
There are $3N$ independent link balls and $N$ independent frame balls
under the reference measure. It follows that
$$
 \frac{\beta F_X(U)-\log Z}{\beta N}
       \le 150\tau^2+\frac4\beta\log(32/\tau^3).
$$
For the tilted density $p=e^{\beta H}/Z$, $\int p\log p\ge0$ follows
by integrating $u\log u\ge u-1$. Hence $\log Z\le\beta\mathbb E_p H$.
Combining the two sides gives
$$
 \frac1N\mathbb E_p D_U^2
 \le 4\left(150\tau^2+\frac{4\cdot47\log2}{\beta}\right)
 < (1/120)^2 .                                                    \tag{8}
$$
The cubic Taylor lower bound for $e^{7/10}$ exceeds 2, so $\log2<7/10$.
The last comparison uses $\beta\ge2^{23}$, with no upper limit on $N$.
Cauchy–Schwarz proves (7).

## The pin path is shorter

**PROVED.** Put $p,q$ as in (2) and write $X'=X(t,s)$.
Then $0<p-q<(79/100)d$. To see this set
$u=\sin(2s)\sin^2t$, $v=\sin(2t)\sin^2s$. The exact difference is
$$
                    v-u=2\sin s\sin t\sin d .
$$
The derivative $(1-x^2)^{-1/2}$ of $\arcsin x$ lies between 1 and 2
on $[0,1/10]$.
For $0\le x\le s$, $\sin x\ge x(1-x^2/6)\ge(39/40)x$.
The elementary estimate $\sin x\ge x-x^3/6$ follows by integrating
$\cos x\ge1-x^2/2$, itself obtained from $\sin x\le x$.
It follows that
$$
 (21/100)d < 2st(39/40)^3d
 \le \arcsin v-\arcsin u\le 4std < d .
$$
Equation (2) now gives the pin bound. Linear interpolation of the two
pin angles on their fixed axes has length $\sqrt{2N}(p-q)$.

Use the invariant test $f=D_U$ in (1). It is 1-Lipschitz since the
ambient chord length is at most the intrinsic path length.
For every $w$, the triangle inequality for the two orbits gives
$D_U(w)+D_{U'}(w)\ge\min_g\|U'-U^g\|$. Apply (7) once at each pin,
and use (5). Thus
$$
 2\bar a_G\sqrt{2N}(p-q)
 \ \ge\ H_f(X',X')-H_f(X,X)
 \ >\ \sqrt{2N}\,2\sin(d/2)-\sqrt N/60 .                       \tag{9}
$$
Finally $2\sin(d/2)\ge(1-d^2/24)d>(999/1000)d$, and
$\sqrt2>7/5$. The strict rational margin is
$$
       (999/1000)d-1/84
       > 2(51/100)(79/100)d .                                    \tag{10}
$$
Dividing (9) by $\sqrt{2N}$ proves **$\bar a_G>51/100$ on every such
torus at every $\beta\ge2^{23}$**. The definition uses smooth invariant
tests. The smoothing argument in (1) covers precisely that definition.
The strict margin also gives a smooth test and a diagonal end pair on
the path with response above $51/100$, for each finite torus.

## Measure for the alternate Fisher test

**PROVED.** Row 2011's two-replica formula (2.3) needs one inverse factor
$k(x,w)^{-1}$ in the stated density. To see this, draw $w$ from the
bridge, then draw $g,g'$ independently given $w$. Each conditional density
is $e^{\beta\langle x^g,w\rangle}/k(x,w)$. The joint density is therefore
proportional to
$$
 e^{\beta S(w)} k(y,w)
 \frac{e^{\beta\langle x^g,w\rangle+\beta\langle x^{g'},w\rangle}}{k(x,w)} .
$$
Integrating out both frames returns the original bridge. Omitting the
denominator gives its $k(x,w)$-tilt. Set $T_g=\beta\langle v^g,w\rangle$
for a tangent $v$ at $x$. Differentiation under the frame integral gives
$\mathbb E[T_g\mid w]=\partial_{x,v}\log k(x,w)$. Conditional independence
then gives $\mathbb E[T_g T_{g'}\mid w]=(\partial_{x,v}\log k(x,w))^2$.
The score-variance definition of Fisher
information and the bound $a(x,y)^2\le\sup_{|v|=1}I_{xy}(v,v)/\gamma_{xy}$
in row 2011 use the original bridge. Indeed, differentiate its normalized
expectation and apply Cauchy–Schwarz to the covariance of $f$ and the
score. The invariant Poincaré bound controls the variance of $f$.

## Verification

From the lane folder run `python3 ym4d-gbn-core/replay.py`.
Five exact fraction checks passed. Lean 4.36.0, commit `611c117bfa`,
checked twelve statements against `Init`. Four are polynomial identities
for the plaquette, both quaternion transports and the pin difference.
One checks the nine eigenline overlaps. Seven check the rational constants
in (2)–(10). The kernel checks the terms produced by `grind` and
`decide +kernel`. The eigenline table uses no axioms. For the other
eleven statements Lean prints `propext`, `Classical.choice` and
`Quot.sound`. The proof uses no compiled decision procedure.
The Fourier estimate, the integral inequalities and their assembly are
written proofs. Independent review of those steps is pending.
The replay took less than one second with one thread per BLAS library.
[Lean proofs](../ym4d-gbn-core/BridgeBounds.lean) · [Replay script](../ym4d-gbn-core/replay.py)

## Summary

- **PROVED.** At $\beta_1=2^{23}$ and throughout $\beta\ge\beta_1$,
  the one-end response exceeds $51/100$ somewhere on the same explicit
  diagonal pin path on every allowed spatial torus. The point on the path
  may depend on the torus. Any even time periods at least four may tend to
  infinity. The two-neighbour bridge already violates (a) at each size.
- **CITED.** Rows 2005 and 2009 give decay from (a). The counterexample
  concerns that sufficient hypothesis. The mass-gap conclusion at this
  coupling is a separate question. Rows 2016–2017 record $123/250$ for
  the wide family and $1/2$ under the larger planar period floor.
  [Pinned band ledger](gap-band-ledger-opus.md)
- **ARGUED.** At $51/50$ the thermal error bound from (8) exceeds the
  displacement margin in (9).
- **GUESSED.** Row 2011 predicts a small response at $51/50$. The uniform
  inequality at that coupling remains open.

RESULT: Hypothesis (a) of Theorem G-BN fails uniformly in large tori at the named rational $\beta_1=2^{23}$. In fact $\bar a_G>51/100$ on every even spatial torus of periods at least four for every $\beta\ge2^{23}$. The lower band endpoint does not move.
