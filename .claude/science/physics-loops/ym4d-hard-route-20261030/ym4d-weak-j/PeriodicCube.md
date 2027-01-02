# A Gaussian bound for the full periodic Wilson mass

Let $F_b(r)$ be the log partition function on the periodic $r^4$ cube.
Use product Haar probability on SU(2) and $a_p=1-\operatorname{tr}(U_p)/2$.
Put $V=r^4$, $d=3(V-1)$, $h_0=1/(2\pi^2)$ and
$P_r=\det{}'\Delta_r$ for the ordinary scalar lattice Laplacian. Define

$$
G_b(r)=h_0^d(2\pi/b)^{3d/2} V^{3/2}P_r^{-3}.
$$

**Periodic cube estimate.** Write $\ell=\log b$ and $B=2^{256}$.
For every $b\ge B$ and integer $4\le r\le 2^{-7}(b/\ell)^{1/14}$,

$$
                 |F_b(r)-\log G_b(r)|\le 7\ell.                 \tag{1}
$$

In particular (1) holds for $r=512$ and $1024$ at $b=2^{256}$,
since $\log B<2^8$ and $248>14\cdot17$.
The four winding links are integrated. No finite determinant has to be evaluated.
The determinant and its asymptotic are due to rows 1145/1146. The uniform
estimate for the Wilson integral is the part needed here.
[Determinant identity](../library/gap-solve2-astra62.md#L54) ·
[Check of the shape estimate](../library/gap-solve2-check-opus.md#L365)

## A lower bound on the probability of four winding constraints

Let $H_i$ be the straight once-around holonomy in direction $i$ based at the
origin. Let $B_u$ be a geodesic ball of radius $u$ about the identity.
For **every** $b\ge0$ and $u>0$,

$$
             \Pr_b(H_i\in B_u,\ 1\le i\le4)\ \ge\ |B_{u/2}|^4. \tag{2}
$$

Here and below $|B|$ denotes normalized Haar volume. Choose one direction as
time. Any previously imposed winding tests belong to time slice zero. Their
product is a nonnegative gauge-invariant multiplication operator $A$ there.
In temporal gauge the last time link at each vertex is the full winding
$g_x$. The unprojected transfer is $T=M C^{\otimes E} M$, where $M$ is the
square root of the spatial Wilson weight and $C$ is convolution by the
one-link Wilson factor. The SU(2) character multipliers of $C$ are
$2e^{-b}I_j(b)/b$ for dimension $j$ and are nonnegative. At zero coupling
$C$ is Haar averaging. Thus $T$ is positive and commutes with the
representation $U(g)$ of all vertex gauges. The compact continuous kernels
are Hilbert–Schmidt, so $T^r$ is trace class. Changing spatial frames by
successive time-link products leaves product Haar invariant. It places
$U(g)$ in the closing trace, with all $g_x$ integrated independently.
It leaves $A$ on the unchanged zero slice.
[GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2195-L2232) ·
[GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2313-L2347) ·
[Temporal gauge and order of the product](../library/gap-transfer.md#L138)

With $D=B_{u/2}$ insert $f=1_D*1_D/|D|$ on the winding at the origin.
It satisfies $0\le f\le 1_{B_u}$ up to null boundaries and
$\int f=|D|$. In any unitary representation averaging against $f$ is
$U(1_D)^*U(1_D)/|D|$, since $D=D^{-1}$. It has value $|D|$ on the
invariants and preserves their orthogonal complement. The other vertex
averages are commuting orthogonal projections. The resulting operator is
therefore at least $|D|$ times the full gauge projection $P$. Both
operators commute with $A$ and $T$. Taking the trace against the positive
$T^{r/2} A T^{r/2}$ proves the one-direction bound with all preceding
tests present. Apply it four times. SU(2) Haar gives
$|B_v|=(2/\pi)\int_0^v\sin^2 t\,dt\ge 2^{-5}v^3$ for $0\le v\le1$,
using $\sin t\ge2t/\pi$ there.

## A common chart on the smaller cube

Take $\rho=b^{-1/2}$ and $\delta=16\sqrt{\ell/b}$.
All four winding angles are at most $\rho$ with probability at least
$2^{-32}b^{-6}$. Any one plaquette obeys
$\Pr_b(|1-U_p|>\delta)\le 3e^{-b\delta^2/4}$, with quaternion chord norm.
To see this choose one of its axes as time. Halving its electric coupling
costs at most $z(b/2)/z(b)\le2^{3/2}$ in the positive transfer trace,
where $z(b)=\int e^{-b(1-\operatorname{Re}g)}dg$. Indeed the normalized
Fourier multipliers $I_j(b)/I_1(b)$ increase in $b$. Each successive ratio
$I_{k+1}/I_k$ is the tilted mean of $t$ for density proportional to
$e^{bt}(1-t^2)^{k-1/2}$ on $[-1,1]$, by integration by parts.
Its derivative is the variance. The scalar ratio bound follows by
substituting $a=2s$ in the integral with density proportional to
$\sqrt{a(2-a)}\,da$ on $[0,2]$. Operator order is preserved by the
magnetic sandwich and by multiplication in the trace with all the
remaining identical transfers. Markov's inequality and
$a_p=|1-U_p|^2/2$ give the tail. This is the electric comparison of
rows 1149 and 1863. [Electric comparison](../library/gap-weak-e2-astra62.md#L88)

There are $6r^4$ plaquettes. Since $r^4\le b$ and $b\ge B$,
$18r^4 b^{-64}\le 2^{-33} b^{-6}$. The event $E$ that all winding
and plaquette tests pass consequently has probability at least
$2^{-33}b^{-6}$. This estimate is for the unrestricted periodic measure.

Fix to one the tree given by the ordered positive paths from the origin,
in axis order $1,2,3,4$ inside the open cube of vertices. The change of
frames integrates the tree Haar variables to one. Call the four closing
edges of the coordinate axes the anchors. Their tree-frame values are
exactly $H_i$. Write each remaining group element as $e^{X_e}$ in
imaginary-quaternion coordinates on the principal ball.

For an ordinary edge, append its step to the root path and move it to
its ordered position. This uses at most $3r$ adjacent interchanges.
Each interchange costs at most $\delta$ in chord on $E$, by
bi-invariance. For an edge that wraps in axis $i$, first move the step
to its ordered position, then move the $r$ consecutive $i$-steps past
the earlier coordinates to the origin. The latter uses at most $3r^2$
interchanges and leaves the based winding followed by the target tree path.
The geodesic angle is at most twice the chord. For $r\ge4$ and
$\rho\le\delta$ these counts give

$$
 |X_e|\le8r\delta\quad\text{off the wraps},\qquad
 |X_e|\le16r^2\delta\quad\text{on the wraps}.                     \tag{3}
$$

The latter bound is at most $2^{-6}(\ell/b)^{5/14}<1$. The same path
count proves (3) for real Lie algebra cochains with zero tree entries,
anchor norms at most $\rho$ and $\max_p |(d_1 X)_p|\le\delta$.
In that case each interchange adds one signed ordinary curl.

## Error of the quadratic action

For the four signed entries of a plaquette put $x=\max_{e\in p}|X_e|$.
Differentiate $\prod_e e^{t(\pm X_e)}$ twice along $0\le t\le1$.
The quaternion norm of its second derivative is at most $(4x)^2$,
by multiplicativity of the unit-quaternion norm on either side of an
insertion. Hence $\big||1-U_p|-|(d_1X)_p|\big|\le8x^2$.
Whenever either of these two quantities is at most $\delta$,

$$
 \left|a_p-\tfrac12 |(d_1X)_p|^2\right|\le8\delta x^2+32x^4 .
$$

Only $12r^3$ plaquettes at most touch a wrapping edge. For orientation
$ij$ such a plaquette has base coordinate $r-1$ in direction $i$ or $j$.
Using (3) on the other at most $6r^4$ plaquettes and on these exceptional
ones gives

$$
 b\left|\sum_p a_p-\tfrac12\|d_1X\|_2^2\right|
 \le 2^{26}b(r^7\delta^3+r^{11}\delta^4)\le \ell/16 .             \tag{4}
$$

For the last inequality the two terms before $2^{26}$ are at most
$2^{-37}\ell$ and $2^{-61}\ell(\ell/b)^{3/14}$. The Haar Jacobian for
each free edge is $h_0(\sin |X_e|/|X_e|)^2$. For $0\le t\le1$ its
ratio to $h_0$ is between $e^{-t^2}$ and one by $\sin t\ge t-t^3/6$.
The total cost in the logarithm is at most
$\sum_e|X_e|^2\le2^{11}r^7\delta^2\le 2^{-30}\sqrt{\ell/b}<1$.

## The integral on the periodic cube

Fix the four anchor logs $z_i$. Set $X^0=z_i$ on every wrapping edge in
axis $i$, zero elsewhere. As a real one-cochain $d_1 X^0=0$. Translate
the remaining variables by $X^0$. Write $J$ for insertion on edges
other than the tree and anchors. The curl in the Gaussian is $d_1 JY$.
It is injective in $Y$, since a closed one-form is a gradient plus four
periods and these are determined by its tree and anchor values. Thus the
unrestricted Gaussian integral in the remaining variables is $G_b(r)$
for every $z$.

In detail the matrix with columns the based gradients, the four closed
seams, and $J$ has determinant of modulus one by elimination on the
tree, then on the anchors. The gradient Gram determinant is $P_r/V$
by the constant zero eigenvector and the cofactor formula. The seams
project off gradients to orthogonal constant forms of squared norm
$V/r^2$ since the difference is a periodic sawtooth gradient.
The Gram determinant of the closed columns is therefore $VP_r$.
The projected free columns have squared volume $(VP_r)^{-1}$.
On the transverse subspace $d_1^*d_1$ has each nonzero scalar
Laplacian eigenvalue three times, by the Fourier exterior product.
Thus $\det(J^*d_1^*d_1J)=P_r^2/V$. Gaussian integration in three
colours gives the displayed $G_b$. This uses the linear determinant of
row 1145. It makes no identification with the nonabelian Wilson saddle.

For the upper bound integrate on $E$ using (4), extend the free logs to
all Euclidean space and integrate the four anchors against Haar of total
mass at most one. Divide by $\Pr_b(E)$. This gives
$Z_b(r)\le 2^{33}b^6 e^{\ell/16}G_b(r)$.

For the lower bound integrate the anchors over $B_\rho^4$, of Haar
mass at least $2^{-20}b^{-6}$. Under the normalized Gaussian the vector
of curls has covariance $b^{-1}$ times the orthogonal projection onto
$\operatorname{im}(d_1J)$ in each colour. A scalar Gaussian tail in
each coordinate gives
$\Pr(\max_p |(d_1X)_p|>\delta)\le36r^4 e^{-b\delta^2/6}<1/2$.
This bound is uniform in $z$. On the complement (3) puts every free
log in the injective chart. Apply (4) and the lower Haar Jacobian there.
Consequently $Z_b(r)\ge2^{-21}b^{-6}e^{-1-\ell/16}G_b(r)$.
Both log errors are at most $7\ell$ for $b\ge B$. This proves (1).

## A signed SU(2) bound from a commutator of winding holonomies

On the same range the upper bound in (1) sharpens to

$$
                 F_b(r)-\log G_b(r)\le-\tfrac9{16}\log b.             \tag{5}
$$

Here the operation that gives the improvement has a measurable group
dependence. Write $C$ for the event that all chords are at most $\delta$,
$D=B_{\rho/2}$, $p=|D|$ and $f=1_D*1_D/p$ as above. For a tuple of four
group elements define
$S(g)=\mathbb E\prod_{i=1}^4 f(g_i^{-1}H_i)$. Then $S(g)\le S(1,1,1,1)$.
To prove this, rotate one direction into time while keeping arbitrary
centres for the other three tests. They form a positive multiplication
operator $A$ on the unchanged initial slice. Integrating the other
temporal winding variables and the centred test yields a positive
operator $O$ which commutes with vertex gauge rotations. The translated
test instead yields $U(g_i)O$, up to inversion of the rotation. This uses
that $f$ is central. Since $T$ commutes with the rotations, cyclicity
places $X=T^{r/2}AT^{r/2}\ge0$ against $U(g_i)O$. The trace modulus is
at most $\operatorname{Tr}(XO)$ by applying
$|\operatorname{Tr}(YU)|\le\operatorname{Tr}Y$ to
$Y=O^{1/2}XO^{1/2}$ and the unitary rotation. This proof allows the
shifted tests in $A$ to depend on the frame at the origin. Apply the
one-coordinate inequality in succession.

On $C$ the based commutator $[H_1,H_2]$ has chord at most $r^2\delta$.
Swapping the two straight circuits uses the $r^2$ plaquettes of their
coordinate square. Each swap costs at most $\delta$ in the
bi-invariant chord. Put $\epsilon=r^2\delta+4\rho<1$. If
$\prod f(g_i^{-1}H_i)>0$ and $C$ holds, the triangle inequality applied
to the four factors of the commutator gives $g\in T_\epsilon$, where
$T_\epsilon=\{g:|1-[g_1,g_2]|\le\epsilon\}$. Its **product-Haar** volume
is at most $\epsilon^2$. Indeed, if the quaternion angles are
$\theta_1,\theta_2$ and the axes make angle $\psi$, the chord is
$2\sin\theta_1\sin\theta_2|\sin\psi|$. Uniform directions give
$\Pr(|\sin\psi|\le x)\le x^2$ for all $x\ge0$, by the uniform cosine
on $[-1,1]$. Under normalized SU(2) Haar,
$\mathbb E[(\sin\theta)^{-2}]=2$. Averaging bounds the volume as claimed.
This uses the same quaternion geometry as the local plaquette test in
row 1283 and the winding masks in later work.
[Two quaternion axes](../library/gap-mech-selective-fact-astra62.md#L60)
· [Earlier winding-mask scope](../library/gap-newmath-astra62-max-check-opus.md#L100)

Haar integration of each translate of $f$ gives $p$. Fubini and the
maximum property yield
$|T_\epsilon|S(1,1,1,1)\ge\int_{T_\epsilon} S(g)\,dg
\ge p^4\Pr(C)\ge p^4/2$. Thus the probability of four central caps is
at least $p^4/(2\epsilon^2)$. We have $\Pr(C^c)\le18r^4b^{-64}\le p^4/4$
by the earlier tail and cap bounds. Also $|B_\rho|\le 8p$ by doubling
the angle in the Haar integral. On removing $C^c$ we obtain

$$
 \Pr_b(E)\ \ge\ \frac{|B_\rho|^4}{2^{14}\epsilon^2},\qquad
 \epsilon^2\le2^{10}r^4\ell/b .                                    \tag{6}
$$

In the upper integral preceding (5), keep the actual anchor Haar
mass $|B_\rho|^4$. Substituting (6) gives
$Z_b(r)/G_b(r)\le 2^{14}\epsilon^2 b^{1/16}
\le 2^{24}r^4\ell b^{-15/16}
\le 2^{-4} b^{-73/112}\ell^{5/7}$.
For $b\ge B$, $\log b\le b^{1/8}$, as follows at $B$ and by
differentiation thereafter. This proves (5). In particular, (5)
subtracts a definite logarithmic term from the actual upper mass
on both named cubes. The corresponding U(1) mass divided by its
one-colour Gaussian is at least $1/2$ on this range, as proved in
[the compact twin](../library/gap-weak-j-astra62.md#compact-u1-with-the-same-normalization).
