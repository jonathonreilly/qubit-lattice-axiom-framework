# Row 2247 · What can a Wilson block retain about the periodic trace?

**CHECKED (author, source revision).** The record used here is the checkout at
`e987aabcf06cdbb52557fefcf175a108140b9465`. Paths below are relative to its root.

**CITED (target).** Use normalized SU(2) Haar measure and the homogeneous
four-dimensional Wilson weight `exp[−β(1−tr U/2)]`, $\beta\ge0$. The flat-wall slab tests
$H=(d/n^3)(-\log Z)''(0)$. The periodic exit tests the entire excited
transfer trace, at one physical side $r$ and infinitely many selected cutoffs.
The question is which boundary data can carry a neutral excitation through a
join and how much it costs to keep that information.
See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-pressure-opus.md:110–130`.

**PROVED (answer).** Retain the conditional moments of the three-link
temporal staple opposite a changed boundary link, with the far boundary
fixed and zero electric flux selected. If their summed log response is
at most $1/64$ on each half-slab, the joined slab passes the same test
and its periodic neutral excited trace is at most $1/7688$. A positive
truncation of the Wilson exponential also bounds an ordered spectral
tail by $1/65536$ at every cutoff, in vacuum units. The low moments at
physical size remain the open inequality (14).

## What the stiffness obstruction says

**PROVED (profile mixture).** On $\{0,\ldots,d\}\times\mathbb T_n^3$ set
the direction-1 links on one wall to $\exp(\theta A)$, with all other
wall links equal to the identity. Integrate the interior and temporal
links with product Haar. Write $u=1-\operatorname{tr}(U)/2$ and
$w=e^{-bu}+e^t e^{-Rbu}$. Expand the product over plaquettes of a pinned
slab. Up to a twist-independent wall factor,
$$
 Z_w(\theta)=\sum_\sigma e^{t|\sigma|}Z_\sigma(\theta),\qquad
 \beta^\sigma_p=bR^{\sigma_p},\quad \sigma_p\in\{0,1\}.
$$
Use the posterior probabilities $\pi_\sigma=e^{t|\sigma|}Z_\sigma(0)/
\sum_\eta e^{t|\eta|}Z_\eta(0)$. With $s_\sigma=(\log Z_\sigma)'(0)$,
differentiating the finite sum twice gives
$$
 H_w=\sum_\sigma\pi_\sigma H_\sigma
       -\frac d{n^3}\operatorname{Var}_{\pi}s_\sigma.                 \tag{1}
$$
Indeed $Z_\sigma''/Z_\sigma=(\log Z_\sigma)''+s_\sigma^2$. At the flat
walls a constant conjugation sending the twist generator to its negative
preserves Haar, every scalar plaquette weight and the identity wall. Thus
each $Z_\sigma$ is even and every individual score vanishes. This uses no
time-reflection symmetry of the label profile. The posterior score
variance in (1) would in general have to be subtracted at other pins.
See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon.md:91–104`.

**CITED (coexistence input).** Put $R=2^{512}$ and prescribe the head slope
$y=R$. Balancing the two phases yields a fixed pair $(b_*,t_*)$, with
$b_*\in[1,R]$, on the curve $b(t)=y(1+e^t)/(1+Re^t)$. The two translation-
invariant Gibbs states differ by at least $1/2$ in the expectation of the
plaquette reading $h(u)=(1+\exp((R-1)b_*u-t_*))^{-1}$. Both exponentials
have nonnegative character coefficients by the power series in the
fundamental character and the tensor product rule. The sum retains positive
type. The fixed action has a full excited sum at period $D$ on $(2D)^3$
of at least $1/5041$ for every integer $D\ge3$. The route to that last
statement uses persistence of a strict finite-box seed under perturbation
in $t$, which would bound the pressure curvature near its kink.
See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md:114–171`.

**PROVED (consequences of those inputs).** Define
$\Phi_2(D)=16\log Z(D^4)-\log Z((2D)^4)$ with the same coupling in both
boxes. Write $G_j(s)=\log(1+\Theta(s;\Sigma_j))$, $\Sigma_j=(2D)^jD^{3-j}$.
The defect from doubling one axis is $2\log Z(D)-\log Z(2D)=
2G_j(D)-G_j(2D)$ at fixed transverse periods.
The top-eigenvalue terms cancel. The four terms have respective weights
$8,4,2,1$ and are each at least $G_j(D)$ before weighting, since the
eigenvalue ratios lie in $[0,1]$. In particular $\Phi_2(D)\ge
\log(1+1/5041)\ge1/5042$, by integrating $1/(1+x)$. If one side passed
$1/100$, the cited positive-transfer contraction would give
$\Phi_2(16D)\le16(7/10)^{16}/1050<1/5042$, a contradiction. In the
opposite direction the same telescope gives
$\Phi_2(D)\le 2\sum_j2^{3-j}\Theta(D;\Sigma_j)$.
See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-contraction-opus.md:64–90` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-pressure-opus.md:110–130`.

**PROVED (quantifier).** At the *same* slab $(d,n)$, an upper bound
$H_\sigma\le\epsilon$ for **every** profile taking values in $[1,\beta]$,
$\beta\ge R^2$, covers every arrangement of $b_*,Rb_*$ and passes through
(1). The fixed mixed weight then has $H_w\le\epsilon$ while failing the
pressure test on every side. Even the two-valued profiles at that particular
pair suffice. The premise involving only the constant profile at $\beta$
leaves the other summands uncontrolled. Coordinatewise monotonicity of the
stiffness would be an additional hypothesis. This construction establishes
no failure of the homogeneous Wilson exit.
See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-exit-opus.md:38–80,85–121`.

**PROVED (what $\chi$ reads).** Here $\chi(D)$ is the supremum of
$(6V)^{-1}\operatorname{Var}(\sum_p f(U_p))$ over real class functions
$|f|\le1$. On the individually balanced even tori in the coexistence
proof, let $M$ be the mean of the $6V$ face labels, $V=D^4$.
The cited contour estimate gives $\mathbb EM=1/2$ and
$\mathbb E[M(1-M)]\le1/64$. Conditional on the links the labels are
independent Bernoulli with probabilities $h_{b,t}(u_p)$. We have
$\operatorname{Var}M=1/4-\mathbb E[M(1-M)]$ and
$\mathbb E\operatorname{Var}(M\mid U)\le (6V)^{-2}(6V)/4=1/(24V)$.
Hence the conditional mean $F=\mathbb E[M\mid U]$ obeys
$\operatorname{Var}F\ge15/64-1/(24V)\ge3/16$. Consequently
$\chi(D)\ge6V\operatorname{Var}F$ on those tori. For any stochastic block
output $Y$, both $\mathbb E\operatorname{Var}(F\mid Y)$ and
$\operatorname{Var}(\mathbb E[F\mid Y])$ contribute to this variance.
The balanced actions depend on volume. At the fixed limiting action the
two infinite-volume states give, in their equal mixture, a between-state
variance at least $(1/2)^2/4$ for the orientation-averaged plaquette mean.
These are distinct quantifiers.
See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md:123–159,203–213`.

## A neutral test on an open Wilson block

**PROVED (setup and normalization).** Let $\Sigma$ be a periodic spatial
three-torus with all sides at least three, $V=|\Sigma|$ and $M=3V$ spatial
links. A pin $x$ fixes *all* those links on a time slice. Use spatial
periodicity and open time of height $h\ge1$. The kernel $K_h(x,y)$
integrates all temporal links and all strictly interior spatial links,
using half of each spatial boundary action and full interior actions.
Use product probability Haar $dx$ on a slice. Then $K_h=T^h$ and
$K_hK_l=K_{h+l}$ by integration over the common slice. A plaquette
constant per layer only rescales $T$ and cancels from every ratio below.

For $S=\mathrm n$ (zero electric centre flux), average $K_h(x,cy)$ over
the eight $c\in(\mathbb Z_2)^3$ with weight $1/8$. A generator changes
the sign of the spatial links crossing one fixed dual two-torus. Denote the
result by $K_h^S$ and use $K_h^{\mathrm{all}}=K_h$ for the full trace. The
centre average is the orthogonal projection $P_{\mathrm n}$, which commutes
with $T$ by simultaneous centre invariance. Thus these two choices both
give strictly positive symmetric kernels with exact sewing, including for
unequal heights. The neutral Gibbs bridge samples $c$ with posterior
proportional to $K_h(x,cy)$, then the ordinary bridge with pins $(x,cy)$.

On the physical slice the transfer is a positive operator. In temporal
gauge its kinetic part is a product of convolutions with
$e^{-\beta}e^{\beta x\cdot y}$ on unit quaternions. The exponential series
is a positive sum of tensor-power Gram kernels. Integrating the temporal
vertex gauges projects onto gauge invariants, and the spatial half weights
multiply on each side. The continuous kernel is Hilbert–Schmidt, so
$T^N$ is trace class for $N\ge2$. Its strictly positive kernel makes its
top eigenvector unique up to a scalar. Indeed taking the absolute value of
a real top vector raises its Rayleigh quotient strictly if it changes
sign on sets of positive measure. A nonnegative top vector is strictly
positive by the kernel equation, ruling out a second orthogonal top
vector. The normalized positive vector is centre invariant by uniqueness.
Thus both sectors here have the same top $\lambda_0$. These are the
finite-volume Wilson transfer conventions of
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-opencrux-astra62.md:29–42`
and [Lüscher, 1977](https://bib-pubdb1.desy.de/record/396349?ln=en).

**PROVED (the measured family).** At the initial pin replace one oriented
link $x_e$ by $x'_e$. Write $v=x'_e-x_e$ in $\mathbb R^4$, so $|v|\le2$.
Only one *temporal* plaquette touches this link. With the three remaining
links of that plaquette fixed, its half trace is $x_e\cdot s_e$ for a
unit quaternion $s_e$ (choose the inverse of the oriented staple as needed).
All the spatial contributions to this replacement are deterministic at $x$.
Hence, writing $\langle\cdot\rangle_{h;x,y}^S$ for the bridge above,
$$
 \frac{K_h^S(x',y)}{K_h^S(x,y)}
 =\frac{W(x')}{W(x)}\langle F_v(s_e)\rangle_{h;x,y}^S,\qquad
 F_v(s)=e^{\beta v\cdot s},                                             \tag{2}
$$
where $W$ is the spatial half weight. At height one the staple includes
the opposite spatial link at its *actual*, possibly centre-translated,
pin. Simultaneous gauge changes of the pins rotate both four-vectors in
the dot product. The resulting scalar ratios on the neutral bridge are
separately gauge and centre invariant in the boundary configurations
when the replacement transforms with its pin.

Choose an integer $k\ge1$ such that $k\ge8\mathrm e\beta$ and $2^k\ge256M$.
The statistic uses only the tensors $\langle s_e^{\otimes j}\rangle^S$
for $0\le j<k$ at a pair of pins. Their contraction gives the positive reading
$$
 P_v(s)=e^{-2\beta}\sum_{j=0}^{k-1}
              \frac{[\beta(2+v\cdot s)]^j}{j!},\qquad
 m_{h,e}^S(x,y;v)=\langle P_v(s_e)\rangle_{h;x,y}^S.                 \tag{3}
$$
For each $e$ take the supremum over $x$, the replacement value, and two
arbitrary far pins $y,y'$ of
$|\log m_{h,e}^S(x,y;v)-\log m_{h,e}^S(x,y';v)|$. Sum these $M$
suprema and denote the answer by $B_h^{S,[k]}$. This is a finite list of
tensor components **per pin**. The pins still range over a continuum.
The sum is dimensionless. It asks how much the far wall can change the
local likelihood of a boundary-link replacement. It uses neither the
vacuum wavefunction nor a transfer eigenvalue.

**PROVED (uniform price of discarding the other moments).** Set
$\epsilon=2^{-k}$, $\gamma=-\log(1-\epsilon)$. The ratio $P_v/F_v$ is
the probability that a Poisson variable of mean
$z=\beta(2+v\cdot s)\in[0,4\beta]$ is below $k$. For $0<z<k$,
exponential Markov with parameter $\log(k/z)$ bounds its upper tail
by $e^{-z}(\mathrm ez/k)^k\le2^{-k}$. At $z=0$ the tail is zero.
Thus $(1-\epsilon)F_v\le P_v\le F_v$ for every staple. The same bracket
holds after *any* of the bridge averages. A difference of two log means
is changed by at most $\gamma$, since each individual log error is in
$[-\gamma,0]$. Write $b_{h,e}^S$ for the exact single-link supremum
using $F_v$ and $B_h^S=\sum_e b_{h,e}^S$. Then
$$
 |B_h^S-B_h^{S,[k]}|\le M\gamma\le2M\,2^{-k}\le1/128.               \tag{4}
$$
Here $-\log(1-\epsilon)\le\epsilon/(1-\epsilon)$. This prices the
omitted moments at every coupling and spatial volume, including at a
selected cutoff. The Poisson approximation for a Wilson slice link also
appears in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-twobox-astra62.md:69–87`.
Here it bounds a *change of pin* in the true joined measure.

## Paying the conditional covariance at one join

**PROVED (actual exterior and both fluctuations).** Join heights $h,l$
with outer pins $x,z$. Use the separating slice $Y$, represented with
a uniform centre orientation when the zero-flux projection is used.
Its probability law is
$$
 d\pi_{xz}(y)=\frac{K_h^S(x,y)K_l^S(y,z)}{K_{h+l}^S(x,z)}\,dy.       \tag{5}
$$
Given $Y$, draw the two interiors, including their respective seam labels
when $S=\mathrm n$, independently from these conditional bridges.
The factors on both sides, including both magnetic half weights on $Y$,
are present. To check the neutral representation against the microscopic
cut, put the two independent seam sums at the middle. Before normalization
their joint weight is $8^{-2}K_h(x,a y)K_l(b y,z)\,dy$ at labels $a,b$.
Set $u=a y$ and $c=ab$. Translating the right half by $c$ gives the
true joined slice $u$ and a single seam $c$ at $z$. Its weight becomes
$8^{-2}K_h(x,u)K_l(u,cz)\,du$, independent of the extra uniform $a$.
Thus $Y=aU$ represents the same physical centre orbit as the raw
separator $U$. The one-seam density of $U$ is
$K_h(x,u)K_l^{\rm n}(u,z)/K_{h+l}^{\rm n}(x,z)$.

If a further outer region is integrated, first use (5)
at its reached outer pins and then integrate their joint marginal. For
example closing the outer pins gives $z=x$ with density
$K_{h+l}^S(x,x)/\int K_{h+l}^S(w,w)dw$. This explains why two separately
sampled middle slices would give the wrong answer. Compare
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-longstep-astra62.md:197–202`
and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-spinexit-astra62.md:118–155`.

For replacements $x\to x',z\to z'$, let $A,C$ be the positive
microscopic ratios of the two half weights, evaluated on their respective
paths. For a general replacement the boundary spatial ratio is
deterministic and the temporal ratio is the product over the changed
links of (2)'s $F_v$. Write
$L(y)=\mathbb E[A\mid Y=y]=K_h^S(x',y)/K_h^S(x,y)$ and
$R(y)=\mathbb E[C\mid Y=y]=K_l^S(y,z')/K_l^S(y,z)$, using symmetry
to view $z$ as the starting pin of the right half. In the raw one-seam
description the right replacement is $cz\to cz'$, with the same $c$ in
both copies of the pin. For any real $u,v$,
$$
 \operatorname{Var}(uA+vC)=
 \mathbb E_\pi[u^2\operatorname{Var}(A\mid Y)+v^2\operatorname{Var}(C\mid Y)]
 +\operatorname{Var}_\pi(uL+vR).                                      \tag{6}
$$
Conditional independence kills the *interior cross covariance*. The
conditional-mean covariance survives. In fact the four changes of
partition function give exactly
$$
 \frac{K_{h+l}^S(x',z')K_{h+l}^S(x,z)}
      {K_{h+l}^S(x',z)K_{h+l}^S(x,z')}
 =\frac{\pi(LR)}{\pi L\,\pi R}
 =1+\frac{\operatorname{Cov}_\pi(L,R)}{\pi L\,\pi R}.                 \tag{7}
$$
Equations (6) and (7) follow by integrating the two path ratios at fixed
$Y$, then averaging over (5). In particular the cross term may have either
sign.

In the neutral case this covariance can also be computed at the *raw*
cut. The left conditional mean there is
$L_*(u)=K_h(x',u)/K_h(x,u)$. The right one is $R(u)$, constant on each
centre orbit $O=[u]$. Within $O$ the conditional weights of the raw
orientations are proportional to $K_h(x,u)$ because the right factor
is centre invariant. Hence $\mathbb E[L_*(U)\mid O]=L(Y)$ and the raw
cross covariance is exactly the one in (7). The left interior term on
conditioning only on $O$ is
$\mathbb E\operatorname{Var}(A\mid U)+
  \mathbb E\operatorname{Var}(L_*(U)\mid O)$ after exterior averaging.
This explicitly retains the fluctuation within a centre orbit as well
as the covariance between orbits.

**PROVED (contraction on the same spatial shape).** Let $\Delta_s^S$ be
the supremum of the absolute log four-pin ratio for $K_s^S$ as on the
left of (7). Telescoping the near pin one spatial link at a time in (2)
gives $\Delta_s^S\le B_s^S$. For positive $L,R$ with log oscillations
at most $p,q$, Cauchy–Schwarz gives
$$
 \frac{|\operatorname{Cov}_\pi(L,R)|}{\pi L\,\pi R}
       \le\frac{(e^p-1)(e^q-1)}4 .
$$
Indeed a variable in $[a,b]$ has variance at most $(b-a)^2/4$ by
comparison with its midpoint, and its positive mean is at least $a$.
For arbitrary pin changes use $p=B_h^S,q=B_l^S$. For a change of
only $x_e$ use $p=b_{h,e}^S$. Interchanging $x,x'$ treats the reciprocal
ratio with its own correct base law (5). Equation (7) now gives
$$
 \begin{split}
 e^{\Delta_{h+l}^S}-1 &\le (e^{B_h^S}-1)(e^{B_l^S}-1)/4,\\
 B_{h+l}^{S,[k]} &\le M\gamma+
                 (e^{B_h^S}-1)(e^{B_l^S}-1)/4.                       \tag{8}
 \end{split}
$$
For the second line sum the single-link bounds on the *log* ratio,
using $\log(1+t)\le t$ and
$\sum_e(e^{b_{h,e}^S}-1)\le e^{\sum_e b_{h,e}^S}-1$, then apply (4).
This accounts for every changed link once in a half. It does not infer
independence between staples on a boundary.

**PROVED (numerical margin).** Suppose both children satisfy
$B_h^{S,[k]},B_l^{S,[k]}\le1/64$. Their exact sums are at most
$1/64+1/128<1/32$. The exponential series gives $e^{1/32}-1\le1/31$.
The normalized conditional covariance in (7) is thus at most $1/3844$
in absolute value, uniformly in the outer pins. The joined block again
satisfies the finite-moment test, with
$B_{h+l}^{S,[k]}\le 1/128+1/3844<1/64$. This is a propagation
statement along **time at fixed spatial periods**.

## From the joined kernel to a periodic excited trace

**PROVED (all neutral channels, with multiplicity).** Set $h=\lfloor N/2\rfloor$,
$l=N-h$, $N\ge3$. Let $K=K_N^S$, $g(x)=\sqrt{K(x,x)}$ and
$Z_S=\int g(x)^2dx=\operatorname{Tr}(P_S T^N)$, with $P_{\rm all}=I$.
The diagonal integral equals the trace by sewing the two Hilbert–Schmidt
factors. In the four-pin bound take the two diagonal pairs and use
symmetry. It yields
$K(x,z)\ge e^{-\Delta_N^S/2}g(x)g(z)$. The Rayleigh quotient at $g$ is
therefore at least $e^{-\Delta_N^S/2}Z_S$ and at most $\lambda_0^N$.
It follows from (8) and $\sqrt{1+t}-1\le t/2$ that
$$
 \Theta_S(N;\Sigma):=\frac{Z_S}{\lambda_0^N}-1
 \ \le\ e^{\Delta_N^S/2}-1
 \ \le\ \frac{(e^{B_h^S}-1)(e^{B_l^S}-1)}8.                         \tag{9}
$$
Thus the two $1/64$ tests yield $\Theta_{\rm n}\le1/7688$ on this
periodic shape. The Rayleigh step compares with the *diagonal integral*,
so every eigenstate of $P_{\rm n}T^N$ contributes its original weight.
There is no overlap assumption on parity, spatial momentum, rotations,
number of plaquettes, or a degeneracy. This is the reason a slow state
orthogonal to all one-plaquette sources cannot evade a passing test (3).

**PROVED (charged budget and the four shapes).** At the same $\Sigma,N,\beta$
let $Z_e=\operatorname{Tr}(P_e T^N)$ for the eight spatial electric-flux
characters, $Z_0=Z_{\rm n}$, and $\rho=\sum_{e\ne0}Z_e/Z_0$.
All terms are nonnegative. The identity
$1+\Theta_{\rm all}=(1+\Theta_{\rm n})(1+\rho)$ gives the explicit budget
$$
 \Theta_{\rm n}\le 1/7688,\quad \rho\le1/6000
 \quad\Longrightarrow\quad
 \Theta_{\rm all}<3/10000<1/3000.                                      \tag{10}
$$
The unprojected version of (3)–(9) can also pay all eight sectors
directly. For the split in (10) the charged input is on the periodic
box, with every pin integrated. A charged fraction at the single flat
wall does not supply this bound. For $j=0,1,2,3$ put
$\Sigma_j=(2N)^jN^{3-j}$, $V_j=2^jN^3$, $M_j=3V_j$. Repeat the two
height tests on each shape and the charged test there, **at the same**
$N=rL^K$ and $\beta_K$. Passing on all four shapes gives $\Phi_2(N)<9/1000$ by the
telescope above. This leaves $1/1000$ of the pressure allowance.
The time join alone makes no comparison between different spatial
periods. A common infinite set of cutoffs and a single fixed $r$ are
required. The scalar-sector implication on the largest-root family is
the supplied consumer. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-pressure-opus.md:110–139,163–174`.

## A positive control in homogeneous Wilson theory

**PROVED (arbitrary pins at strong coupling).** For $0<\beta<1/18$,
set $q=18\beta$. For either $S$, every $k$ in (3), and every $h\ge1$,
$$
 B_h^{S,[k]}\ \le\ 3M(e^{4\beta}-1)q^{h-1}.                          \tag{11}
$$
Here is a finite-volume coupling proof. Work first with an ordinary
bridge. Keep $x$ fixed and vary the far pin arbitrarily. In one link's
heat-bath conditional, changing another link changes the log density,
up to normalization, by a function of oscillation at most
$4\beta n_{ij}$, where $n_{ij}$ counts shared plaquettes. Each
plaquette half trace is in $[-1,1]$. Interpolating the log densities
shows that the total variation change is at most $\beta n_{ij}$, since the
derivative of an event probability is its indicator's covariance with the change,
bounded by one quarter of the oscillation. Thus $c_{ij}=\beta n_{ij}$
for $i\ne j$, $c_{ii}=0$, bounds a single conditional influence.
Counting at most six plaquettes per link with three other links per
plaquette gives row sum at most $q$, including changed top links.
This is the single-site comparison argument of Dobrushin. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-irx-dobrushin-astra62.md:73–77`
and [Rebeschini and van Handel, *Comparison Theorems for Gibbs Measures*](https://arxiv.org/abs/1308.4117).

Initialize two copies in their respective pinned Gibbs laws.
At each random-scan update choose the same uniformly random free link
and couple its two conditionals maximally (sample the common part of
their densities first). Both marginals remain Gibbs. For the vector of
mismatch probabilities, $a\leftarrow[(1-1/m)I+C/m]a+b/m$ is an upper
recursion, where $m$ is the number of free links, $C$ the free-link
submatrix, and $b_i$ the sum of the influences of the changed top
links. This follows by changing the mismatched neighbours one at a time.
The matrix in brackets has row sums at most $1-(1-q)/m<1$. The limiting
upper vector is $w=(I-C)^{-1}b$. It is at most $\mathbf1$ because
$C\mathbf1+b\le q\mathbf1$. Put $w=1$ on changed top pins. Induction
in the distance from them in the shared-plaquette graph gives
$w_i\le q^j$ at distance at least $j$ by $w=Cw+b$. A graph step changes
the temporal midpoint coordinate by at most one.

At $h\ge2$ the reading $P_v$ sees only the two free temporal links at
height $1/2$ and the one spatial link at height $1$. Their distances
from the changed pins are at least $h-1$. A union bound gives a limiting
mismatch probability at most $3q^{h-1}$ on the reading. The reading
itself lies in $[e^{-2\beta},e^{2\beta}]$. Bounding the difference of its
two expectations by its range times that probability, and dividing by
their lower bound $e^{-2\beta}$ to take logarithms, proves (11) after summing.
At height one the direct log range $4\beta$ suffices. For the neutral
bridge, each conditional mean is a convex combination of these raw
means at centre-translated far pins. The same max/min ratio bounds
every such pair of convex combinations, regardless of their posterior
weights. At $\beta=0$ the kernel and the reading are both constant.

**PROVED (finite positive control with margin).** If $0<\beta\le1/36$,
then $q\le1/2$ and $e^{4\beta}-1\le1/8$ by the geometric series.
On the largest of the four shapes $M=24N^3$, so the right side of (11)
at either child height is at most $9N^3\,2^{1-\lfloor N/2\rfloor}$.
This is at most $1/64$ for every $N\ge64$. The pair $64,65$ is covered
by $64\cdot9\cdot65^3\le2^{31}$. Advancing by two at most doubles the
cubic numerator because $(1+2/N)^3\le(5/4)^3<2$ there, and doubles the
denominator. In particular (9) for $S=\mathrm{all}$ gives
**$\Theta_{\rm all}\le1/7688$ on all four shapes** in this regime.
This includes the complete conditional-mean term of (7) in the actual
Wilson law at strictly positive coupling. The calibrated weak-coupling
sequence eventually leaves the range of the contraction $18\beta<1$.

## What the Wilson exponential gives at every coupling

**PROVED (an absolute spectral tail already paid at the selected couplings).**
The positive truncation used in (3) has a second application on a whole
time layer. Here the error can be put in **vacuum units** without
knowing $\Theta$. Use the same shape and write
$A(\beta)=\int e^{\beta\operatorname{tr}U/2}dU\ge1$ by Jensen.
Use $e^{\beta x_e\cdot y_e}/A(\beta)$ as the one-link kinetic kernel.
This rescales the shifted Wilson transfer by a constant on the given
shape. Before gauge and centre projection the product kernel is
$$
 D(x,y)=A(\beta)^{-M}e^{-\beta M}e^{\beta J(x,y)},\qquad
 J(x,y)=M+\sum_e x_e\cdot y_e .
$$
$J$ is the Gram kernel of $(\sqrt M,x_1,\ldots,x_M)$ and takes values
in $[0,2M]$. Truncate the last exponential at degrees $0,\ldots,s-1$
and call the resulting kernel $D_s$. Each power $J^j$ is a Gram
kernel of tensor powers, positive as an operator. The discarded terms
converge in trace norm since their diagonal integrals form a convergent
exponential series of nonnegative traces. The range of $D_s$ consists
of polynomials of degree below $s$ in $4M$ real coordinates, so its rank
is at most $R_s=\binom{4M+s-1}{s-1}$, by counting the monomials.
With $s\ge\max(32,12\beta M)$ an integer, the diagonal has the bound
$$
 0\le\operatorname{Tr}(D-D_s)
 =A(\beta)^{-M}e^{\beta M}
        \Pr\{\mathrm{Poisson}(2\beta M)\ge s\}
 \le e^{\beta M}2^{-s}.
$$
Use the same exponential Markov estimate as in (4), with
$2\mathrm e\beta M/s\le1/2$. Here $\mathrm e<3$ follows by summing
$1/j!\le 2^{1-j}$ for $j\ge1$, strictly for $j\ge3$.

Let $P_*$ project onto the gauge-invariant slice, also onto zero
flux when that sector is requested. Both kernels commute with $P_*$
by simultaneous left/right invariance on each link under slice gauge
and centre transformations. The spatial multiplication $W$ also
commutes with $P_*$ and $e^{-\beta M}\le W\le1$. Compress $D,D_s$
by the same factors to $T_S=WP_*DP_*W$ and $T_{S,s}=WP_*D_sP_*W$.
Their difference is positive and its trace is at most
$\operatorname{Tr}(D-D_s)$, by cyclicity and $\|WP_*\|\le1$.
The Rayleigh quotient at $W^{-1}1$ gives
$\lambda_0\ge1/\int W^{-2}\ge e^{-2\beta M}$ since $D1=1$.
Index the sector eigenvalues from zero, with multiplicity. The sum
after its first $R_s$ entries is at most $\operatorname{Tr}(T_S-T_{S,s})$.
Indeed the trace of $T_S$ on the range of $T_{S,s}$ is at most the
sum of the largest $R_s$ eigenvalues, as its projection has diagonal
entries in $[0,1]$ summing to at most $R_s$. On the orthogonal
complement only the positive residual contributes. Therefore, for any
integer $N\ge1$,
$$
 \boxed{\displaystyle
 \sum_{i\ge R_s}(\lambda_i^S/\lambda_0)^N
 \le \big(e^{3\beta M}2^{-s}\big)^N
 \le 2^{-sN/2}\le1/65536.}                                           \tag{11a}
$$
We used $\sum t_i^N\le(\sum t_i)^N$ for nonnegative $t_i$ and
$3\beta M\le s/4\le (s/2)\log2$. The rank can be enormous.
Equation (11a) pays for actual ordered transfer eigenvalues even on
the calibrated family. It gives no estimate on the first excited
eigenvalue. The block bound (9), when available, includes the tail.
For comparison, the slice-spin projection in
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-twobox-astra62.md:103–129`
bounds its tail as a fraction of the thermal partition function.

### An inversion-odd Wilson word

**PROVED (an actual missing channel).** On a spatial slice with all sides
at least three let $C$ be the closed six-link word with steps
$(e_2,e_1,-e_2,e_3,-e_1,-e_3)$. Let $-C$ be its spatial inversion.
Use the unnormalized fundamental trace in
$$
 G(x)=\frac1{\sqrt{2V}}\sum_{a\in\Sigma}
        \big[\operatorname{tr}U_{a+C}(x)-\operatorname{tr}U_{a-C}(x)\big].
                                                                         \tag{12}
$$
This is a real, translation-invariant, centre-neutral function, odd under
spatial inversion. Contractibility gives the centre parity. The $2V$ loop
traces in the sum are pairwise orthogonal and of unit norm under slice
Haar. In detail, in $C$ the positively oriented bases of the direction-2
and direction-3 edges both have transverse coordinates $(x_2,x_3)=(0,0)$.
In $-C$ these two sets have $(x_2,x_3)=(-1,0)$ and $(0,-1)$ respectively.
One translation cannot match both. Within a single family the two
direction-2 bases have consecutive first coordinates, a pair whose only
translation stabilizer on a circle of length at least three is zero.
Distinct edge supports are orthogonal by multiplying an unpaired link by
$-I$. Each loop uses six distinct links, so its product is Haar and
its trace has second moment one by fundamental character
orthogonality (also $4\mathbb E x_0^2=1$ on the unit three-sphere).
Thus $\|G\|_2=1$.

For an elementary plaquette $p$, even in a temporal plane, spatial
inversion takes its unoriented loop to a spatial translate of itself.
Compose with the compensating translation. This fixes any class reading
$f(U_p)$ because every SU(2) element is conjugate to its inverse, and
changes the sign of $G$. Consequently in the ordinary homogeneous
periodic Wilson law $\mathbb E[G_t f(U_p)]=0$ at every time separation.
The vacuum also has even parity. This is a zero linear overlap, including
for sums defining $\chi$. Odd levels can still affect a finite-temperature
susceptibility through other matrix elements and the partition function.

**PROVED (strictly positive odd weight).** Normalize the one-link kinetic
convolution to be Markov. Write $A(\beta)=\int e^{\beta x_0}dU$ and
$r_\beta=A'(\beta)/A(\beta)>0$ for $\beta>0$, by pairing $x_0$ and
$-x_0$. On gauge-invariant functions write the normalized transfer as
$T=W D W$, with $D$ the product of these convolutions,
$W=\exp[-(\beta/2)\sum_{p\ {\rm spatial}}(1-x_p)]$ and $P=3V$ spatial
plaquettes. This normalization leaves all eigenvalue ratios fixed.
One convolution multiplies a fundamental link matrix, or its inverse, by
$r_\beta$, since averaging the other quaternion coordinates gives zero.
The six distinct edges in each trace give $DG=r_\beta^6G$.
$W^{-1}G$ has the same flux, momentum and parity. Its Rayleigh quotient
is $r_\beta^6/\|W^{-1}G\|^2\ge r_\beta^6e^{-2\beta P}$, and $\|T\|\le1$
by contraction of $D$ and $W$. The compact transfer restricted to this
odd subspace thus contributes at least
$(r_\beta^6 e^{-2\beta P})^N$ to $\Theta_{\rm n}(N;\Sigma)$.

There is also a literal conditional-mean term on the $4^4$ Wilson torus.
Pin the two opposite slices $X,Z$ and join two height-two halves. The
two middle copies of $G$ are independent given $(X,Z)$. Use the same
one-link normalization for the kernels and $Z_S(4)$. For the full
transfer, or for $T_{\rm n}=P_{\rm n}T$ (which gives the same insertion
rule since multiplication by $G$ commutes with $P_{\rm n}$), put
$J=T_S\,\mathrm{mult}(G)\,T_S$. The conditional mean in either half is
$J(X,Z)/K_2^S(X,Z)$ and the pin density is $(K_2^S(X,Z))^2/Z_S(4)$.
Its global mean is zero by inversion, so
$$
 \operatorname{Var}_{X,Z}\!\big(\mathbb E[G_{\rm mid}\mid X,Z]\big)
 =\frac{\|J\|_{\rm HS}^2}{Z_S(4)}>0 .                                \tag{13}
$$
Indeed the matrix element of $J$ between $W^{-1}1$ and $W^{-1}G$ is
$r_\beta^6\int W^2G^2>0$. The same conditional mean is orthogonal to a
one-plaquette conditional mean in the ordinary join by the spatial
symmetry just proved, applied simultaneously to $X,Z$ and the interiors.
The tower law for products uses different interiors here. This Wilson
term would be erased by projecting conditional means onto that source
span. Its lower bound establishes existence for every finite $\beta>0$. The
decay rate of this channel on the calibrated family is unknown.

**PROVED (cost of testing all pins).** The criterion (3) is stronger in
its treatment of very rare pins than a thermal eigenvalue test. For
example the two-state positive block matrix with diagonal $(1,\eta)$
and both off-diagonals $\eta^2$, $0<\eta<1$, has excited-to-top ratio
at most $\eta$ by its trace and a Rayleigh quotient of $1$. Its log
four-pin ratio includes $3\log(1/\eta)$. This example concerns the
operator comparison (9) only. In the coexistence model the changed
temporal face has ratio
$(1-h(u))e^{-b(u'-u)}+h(u)e^{-Rb(u'-u)}$ for old and new deficits
$u,u'$, by direct division of its two-term weight.
Equation (1) supplies no bound on that posterior's far-pin variation.
The present calculation neither proves a large Wilson $\Theta$ nor
attributes the twin's fixed-action seed failure to the odd word (12).

## First inequality on a selected cutoff

**ARGUED (open physical input).** On the first shape $\Sigma_0=N^3$,
homogeneity and cubic symmetry make every single-link supremum in (3)
equal. Translating a chosen dual centre sheet changes its representative
by a slice gauge transformation, so the neutral projection has these same
symmetries. For one fixed link $e$ the first unproved estimate on this route is
$$
 \sup_{x,x'_e,y,y'}
 \left|\log\frac{\langle P_{x'_e-x_e}(s_e)\rangle_{h;x,y}^{\rm n}}
                    {\langle P_{x'_e-x_e}(s_e)\rangle_{h;x,y'}^{\rm n}}\right|
       \ \le\ \frac{1}{192N^3},\qquad
 h\in\{\lfloor N/2\rfloor,\lceil N/2\rceil\}.                         \tag{14}
$$
Here $r$ is fixed before taking infinitely many largest-root cutoffs,
$N=rL^K$, $\beta=\beta_K$, and $k$ is chosen by (3)–(4). Neither small
flat-wall $H$ nor a bound on the one-plaquette susceptibility presently
establishes (14). At the other three shapes translations give precisely
$B_h^{\rm n,[k]}=V_j\sum_{i=1}^3\omega_{h,i}$, where $\omega_{h,i}$ is
the same supremum for a representative direction-$i$ link of that shape.
These sums must be at most $1/64$ at both heights, with the charged
budget (10) on each of the four shapes, or with the full pin test in
each shape where it is used. At the selected couplings (4) bounds the
omitted staple moments and (11a) bounds the ordered spectral tail in
vacuum units. Control of the retained responses in (14) is open.

## Verification

**CHECKED (author and scoped same-session checks).** The author checked
the hand proofs against the pinned sources. A strong-coupling worker
checked the single-link comparison and (2)–(10), including the distinction
between the raw and centre-randomized cut laws in (5)–(7). A second
worker supplied the six-edge test and checked the ordered tail by
min–max on the kernel of the rank-$R_s$ approximant. A third worker
checked inversion blindness using an alternative product of spatial
plaquette readings. These checks concern the stated finite-volume
lemmas. The continuum implication and the coexistence construction
remain cited inputs.

**CHECKED (Lean kernel).** The replay used Lean 4.36.0, commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, on the Mac mini in its
assigned `r2247` replay folder. The requested SSH alias did not resolve,
and loopback SSH authentication failed. The checkout was already on the
Mini with the designated replay volume mounted, so the kernel command
ran there directly. Free memory immediately before the run was 67%.
`lean -j1 -M 4000 R2247Margin.lean` exited 0. The Lean file uses only
core, with `by decide` and an immediate axiom print after each theorem.
It checks the cleared integer margins and the two oriented edge lists
in (12). The covariance, spectral and Gibbs estimates are hand proofs.
No floating-point calculation was used. Source
`.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-nexitc/R2247Margin.lean:5–87`
has SHA-256 `566328f25efd6c369117cf6dbf497c2e4d8c9077a578eec3018cd50814ed9ac2`.

Verbatim kernel output follows.

```text
'R2247.twin_contradiction' does not depend on any axioms
'R2247.balanced_variance' does not depend on any axioms
'R2247.tolerance_budget' does not depend on any axioms
'R2247.propagated_budget' does not depend on any axioms
'R2247.sewing_denominator' does not depend on any axioms
'R2247.charged_margin' does not depend on any axioms
'R2247.four_shape_margin' does not depend on any axioms
'R2247.strong_prefactor' does not depend on any axioms
'R2247.link_constants' does not depend on any axioms
'R2247.strong_initial_pair' does not depend on any axioms
'R2247.strong_pair_step' does not depend on any axioms
'R2247.ordered_tail_budget' does not depend on any axioms
'R2247.chair_edges' does not depend on any axioms
'R2247.inverted_chair_edges' does not depend on any axioms
```

RESULT: PROVED that finite conditional Wilson staple moments propagate across one common time cut and give a neutral excited trace at most 1/7688 under the two 1/64 child bounds. The full strong-coupling control passes, and an explicit ordered tail is at most 1/65536 in vacuum units even at the calibrated cutoffs. For β>0 a six-link odd Wilson channel has positive weight and zero single-plaquette overlap. The calibrated low-state and charged bounds remain open. The first unproved step is (14), the single-link neutral far-pin response at most 1/(192N³) on the cubic half-slab at one fixed physical side for infinitely many largest-root cutoffs.
