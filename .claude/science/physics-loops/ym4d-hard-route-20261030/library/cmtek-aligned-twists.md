# Row 2301. Ordinary-aspect neutral traces and aligned twists

**PROVED (scope of the obstruction).** On the grid of boxes in this
comparison, four neutral excesses below $1/7688$ are compatible with three
aligned magnetic sectors whose combined weight exceeds $1/5041$, in
ordinary vacuum units. The witness has positive transfer powers and exact
crossing on that grid. For the homogeneous Wilson action, (9) expresses the
missing sum as one expectation, and the seam bound pays for it when
$\beta D^2\le1/200000$. At the October couplings the required inequality (8)
remains open.

**CHECKED (Codex, row 2301).** The source revision is
`f2855b0afb3499636dfeca5767872f2b6e9c3639`. The dispatch is
`.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2384`.

## The Wilson implication that would suffice

**CITED (finite Wilson transfer, checked by Codex in row 732).** Use normalized
Haar measure and the same plaquette weight
$w_\beta(U)=\exp[-\beta(1-\operatorname{ReTr}U/2)]$, $\beta\ge0$, in all six
orientations on every comparison box. A twist changes $U_p$ to $-U_p$ on the
specified stacks. Write $F(k,m)$ for the resulting partition function, $k$
for the three temporal twist bits, and $m=(m_{23},m_{31},m_{12})$ for the
spatial twist in complementary-plane order (spatial axes $1,2,3$). In this
order the electric character $\mathrm{dual}(m)$ has vector $m$. Write
$Z_{\chi,m}(t;B)=\operatorname{Tr}(P_\chi T_{B,m}^{\,t})$. For integer sides
at least three,
$$
 F(k,m)=\sum_\chi(-1)^{k\cdot\chi}Z_{\chi,m},\qquad
 Z_{\chi,m}=\tfrac18\sum_k(-1)^{k\cdot\chi}F(k,m).
$$
The magnetic spatial multiplication sandwiches the same positive temporal
convolution. Gauge projection preserves it. Each $T_{B,m}$ has a strictly
positive kernel, a simple top and commuting center flips. The seam changes
only temporal plaquettes, including when $k\cdot m=1$. Permuting coordinates
permutes signed stacks and preserves the integral. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise.md:413–422,467–485` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise-check.md:167–218`.

**PROVED (top and normalization).** In any frame the seam involution has
eigenvalues $\pm1$, so removing it increases the trace against $T_m^t$.
Successively using three coordinate frames removes all twist bits, hence
$0<F(k,m)\le F(0,0)$. Taking $t$-th roots with the spatial box held fixed and
letting $t\to\infty$ gives $\lambda_m(B)\le\lambda_0(B)$. Each flip fixes
the positive normalized top vector of $T_{B,m}$ by uniqueness. Thus the
ordinary periodic top occurs in $(\chi,m)=(0,0)$. If $m\ne0$, its selected
character $m$ misses the simple top of its own compact block. Consequently
the top of $\bigoplus_m T_{B,m}|_{P_m\mathcal H}$ is the simple ordinary
top. Each selected character occurs once as a block whose thermal trace
includes every eigenvalue with multiplicity. The axis-invariant raw weight
$(-1)^{\mathrm{Pf}(k,m)}/8=(-1)^{k\cdot m}/8$ Fourier-transforms to exactly
this block selection. Lemma W gives the top value for all three ensembles,
and the preceding simplicity argument uses the aligned selection specifically.
See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise.md:497–517` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise-check.md:256–282,377–398`.

**PROVED (conditional seed and its quantifiers).** Write
$\Sigma_j=(2D)^j D^{3-j}$ for the spatial shape with $j$ long sides,
$\lambda_j=\lambda_{\rm ord}(\Sigma_j)$, $H_j=\lambda_j^D$,
$Z_{0,0}(D;\Sigma_j)=H_j(1+\theta_j^0)$ and $\epsilon=1/7688$.
The four inequalities $\theta_j^0\le\epsilon$ are hypotheses. With
$\Lambda=H_3$, set
$$
 A=\Lambda^{-1}\sum_{m\ne0} Z_{m,m}(D;\Sigma_3),\qquad
 \delta=\frac1{5041}-\frac1{7688}=\frac{2647}{5041\cdot7688}.
$$
The actual excess is $s=\theta_3^0+A$. Thus $A<\delta$ suffices, and
$A<1/5041-\theta_3^0$ is exact for this seed. Theorem S-w takes $N=D$
and spatial side $2D$. For $0<q=5041s<1$, every integer $L\ge2D$ has
$H=2^{k+1}D\le L<2H$ for a unique $k\ge0$. The neutral excited trace
at $H/2$ on $L^3$ is at most $q^{2^k}/71$, and each excited neutral
eigenvalue is at most $\lambda_0(L^3)\exp[-\log(1/q)/D]$. These follow
by inclusion in the positive direct sum. If $s=0$ one may use any fixed
upper bound $0<q_*<1$ for $5041s$ in the estimates. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise.md:503–517` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise-check.md:271–318`.

**PROVED (mesh and period order).** Take one fixed $r>0$, $D=r/a_N$ an
integer divisible by four, and use the target's own $\beta_{N,P}$ on all
boxes and in all frames at that pair. For each of cofinally many $P\ge2r$
require arbitrarily fine jointly good meshes, with $X=P/a_N$ integral.
A common $5041(\theta_3^0+A)\le q_*<1$ gives a physical neutral spectral
gap of at least $\log(1/q_*)/r$ on each such target torus. At period $X$ on $X^3$ the neutral excess is at most
$q_*^{P/r}/71$. Indeed, each excited ratio contributes a factor at most
$q_*^{(X-H/2)/D}$ in the remaining time after $H/2=2^kD$. Multiplying by
the S-w bound at $H/2$ gives the claim.
Thus the bounds hold along the good meshes at each such $P$, then as $P$
grows. Pointwise strictness without a common margin supplies only the
individual finite-lattice seed. A subsequence bound controls the specified
mesh limit when the corresponding full limit is already known to exist.
The gap inference still needs the target's vacuum/limit and observable
hypotheses. Compare `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-neutralprop.md:182–203`
(the seed side there is different) and the
[October mesh and volume order, lines 74–81](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L74-L81).

## Resolving one crossed face

**PROVED (signed combination of the crossed traces).** Exchange the original
time, of length $D$, with one spatial side of length $2D$ on the final
cube. The new time is $2D$ and the spatial shape is $\Sigma_2$, with the old
time as its short spatial axis $i$. Write $y_{\chi m}=Z_{\chi,m}(2D;\Sigma_2)$
in absolute trace units, $X_i=\{(\chi,m):\chi_i=m_i=0\}$ and
$J_b=\{(m,m):m_i=b\}$. The inverse transform in the two transverse bits is
a $1/4$ Fourier transform. Summing the common seam bit inserts twice the
normal-even projector. Equivalently, the old eight seams become two seams
for each of four static backgrounds. Hence
$$
 \sum_{X_i}y=4\Lambda(1+\theta_3^0),\qquad
 \Lambda A=\sum_{J_1}y+\tfrac34\sum_{J_0}y
                     -\tfrac14\sum_{X_i\setminus J_0}y.                 \tag{1}
$$
The second identity subtracts the crossed neutral trace from the invariant
$W_\kappa$. The four terms of $J_0$ are the neutral term and three aligned
terms. The twelve remaining terms in $X_i$ comprise three purely electric,
three purely magnetic and six with unequal nonzero transverse labels.
The four terms of $J_1$ are in a different normal slice. On the original
cube the seven nonzero magnetic vectors have Hamming weights $1,2,3$ with
multiplicities $3,3,1$. In particular $m=(1,1,1)$ lies outside the X16
slice for every choice of the normal. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise.md:525–539` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise-check.md:322–355`.

**PROVED (what the four measurements fix).** For each spatial increase
$j\to j+1$, $j=0,1,2$, choose the old time and a short spatial axis of
$\Sigma_j$ as the exchange pair. On the child they are equal. With the
coordinates identified after that swap, the two measurements give
$$
 \sum_{X_i}Z_{\chi,m}(D;\Sigma_j)=4H_j(1+\theta_j^0),\qquad
 \sum_{X_i}Z_{\chi,m}(2D;\Sigma_j)=4H_{j+1}(1+\theta_{j+1}^0).          \tag{2}
$$
Within the first sum the neutral entry is $H_j(1+\theta_j^0)$.
In the second it is $H_j^2(1+v_j)$ with
$0\le v_j\le(\theta_j^0)^2$, by summing squared individual excited
weights. Thus the first total of the other fifteen is exactly three
neutral traces. The second is the displayed total less $H_j^2(1+v_j)$.
Each second-time entry is the sum of squares of the eigenweights of
its own first-time sector. The square of the sector trace is only an
upper bound. These constraints fix neither the distribution within the
fifteen nor the allocation between $J_1$ and the other normal slices.
The examples below quantify the freedom.

**PROVED (opposing flux).** A normal cut can be put in either half on
gauge-invariant states. Each transverse cut acts simultaneously on both
halves. Character orthogonality retains $(\eta,\eta)$ for all four
transverse $\mathbb F_2^2$ characters after normal-even projection.
For independent halves its trace is $\sum_\eta Z^A_{(0,\eta)}
Z^B_{(0,\eta)}$. In the interacting Wilson join, if
$U_m=\sum_{\chi_i=0}Z_{\chi,m}$ in each of the four crossed backgrounds
$m_i=0$, $w_m=U_m/\sum U$ at child time, and $k_m=U_m(2D)/U_m(D)^2$,
then $Z_{\rm parent}^0/(Z_{\rm child}^0)^2=4\sum_m w_m^2 k_m$.
Fourier orthogonality gives $4\sum w_m^2=1+\sum_{\eta\ne0}c_\eta^2$
with $c_\eta=Z^{{\rm old}}_{(0,\eta),0}/Z^{{\rm old}}_{0,0}$.
This follows by squaring the Fourier expansion of $4w_m$ and summing over
$m$, interchanging the two transverse plane labels when written as dual
vectors. The $k_m$ use every eigenvalue in that background. Neither a
projection on each half separately nor counting one state per magnetic
sector reproduces (2). See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-neutral-volume.md:9–45,48–77` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-neutralprop.md:225–259`.

## A direction invisible to the neutral measurements

**PROVED (all four normal slices).** Write the old transverse electric and
magnetic labels as $p,s\in\mathbb F_2^2$. Hold the normal electric and
magnetic bits $\alpha,\nu$ fixed. Let $J$ interchange the two transverse
coordinates, and abbreviate the corresponding old sector by $Z^{\rm old}_{p,s}$
and the crossed one by $y_{q,u}$. Fourier inversion on the common temporal
bit enforces the same $\alpha$ and the common magnetic plane keeps $\nu$. The
other two old temporal bits become the two crossed static bits in reverse
order. Inserting the inverse transform on the crossed temporal bits gives
$$
 Z^{\rm old}_{p,s}=\tfrac14\sum_{q,u}(-1)^{p\cdot Ju+s\cdot Jq}y_{q,u}.
                                                                    \tag{3}
$$
At $\alpha=\nu=p=s=0$ this is X16. In either slice $\alpha=\nu$, summing
the four rows $s=p$ gives $\sum_p Z^{\rm old}_{p,p}=\sum_q y_{q,q}$,
since $\sum_p(-1)^{p\cdot J(u+q)}=4\,{\bf1}_{u=q}$. This also derives
the second formula in (1) directly. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise.md:469–479` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise-check.md:211–218`.

**PROVED (sharp price in a pointwise relaxation).** In units of the assigned
vacuum weight one, fix every raw integral with $\mathrm{Pf}=0$ to one.
Let $0\le c<1/2$ and put, in every orientation,
$$
 F(k,m)=1+c[(-1)^{k\cdot m}-1].
$$
Every raw integral is strictly positive and bounded by the untwisted one.
The full raw array is invariant under permutations, since $\mathrm{Pf}$ is
the sum over complementary plane pairs. In any frame its electric transform is
$$
 Z_{\chi,0}={\bf1}_{\chi=0},\qquad
 Z_{\chi,m}=(1-c){\bf1}_{\chi=0}+c{\bf1}_{\chi=m}\quad(m\ne0).
$$
This is ordinary character orthogonality. All sectors are nonnegative and
$Z_{\chi,m}\le Z_{0,m}\le Z_{0,0}$. On an X16 slice the neutral entry is one.
The three nonzero purely magnetic entries are $1-c$ each, the three nonzero
aligned entries are $c$ each and the other nine vanish. Its sum is always
four. The four aligned entries outside the slice contribute another $4c$.
Assigning these arrays pointwise on the four geometries with assigned
$H_j=1$ gives $\theta_j^0=0$ and $A=7c$. It preserves every raw
$\mathrm{Pf}=0$ integral, every untwisted electric trace and every neutral
measurement. The bound $A\le7/2$ is sharp as a supremum in this relaxation,
since $2Z_{m,m}\le Z_{0,m}+Z_{m,m}\le F(0,m)=1$ in each nonzero background.
In raw units the unrestricted direction is precisely the imbalance
$$
 8\Lambda A=
 \sum_{\substack{m\ne0\\k\cdot m=0}}F(k,m)
 -\sum_{\substack{m\ne0\\k\cdot m=1}}F(k,m),                         \tag{4}
$$
with 28 summands on each side of the difference. Varying the rank-four
integrals changes it while leaving every raw integral of rank at most two
fixed. For a four-dimensional alternating matrix, the determinant is the
square of this Pfaffian, as follows by expanding the determinant in
characteristic two.

**PROVED (scope of this assignment).** Taking that same array at times
$D$ and $2D$ cannot represent a common positive transfer with top bound one
for $0<c<1/2$. Its unprojected magnetic trace at both times is one. The
individual eigenweights $v\in[0,1]$ at $D$ would have
$\sum v=\sum v^2=1$. This forces exactly one nonzero weight, equal to one.
It cannot split as $1-c,c$ between distinct electric subspaces. Thus the
sharp pointwise price tests (3) and the positivity inequalities. A common
transfer requires a separate construction.

## A witness with common transfer powers on the comparison grid

**PROVED (construction).** Fix any $D\in4\mathbb N$, $D\ge4$. Put a coarse
site at each multiple of $D$ in each direction and write the four lengths
as $D\ell_\mu$ with integer $\ell_\mu\ge1$. For each oriented axis pair
$\mu<\nu$ and each transverse position, use an independent two-dimensional
$\mathbb Z_2$ gauge sheet. Every plaquette has the same weight
$1+z\,s_p\sigma_p$, $0<z<1$, with $s_p$ the assigned twist sign. Different
sheets have separate links. The center cut in direction $i$ acts diagonally
on the sheet links in that direction. Each sheet of type $\mu\nu$ sees one
negative plaquette when $n_{\mu\nu}=1$. Expanding the product and integrating
the independent link signs forces neighboring plaquettes of each sheet
to have the same occupation. The connected sheet can be empty or full,
including periods one (a repeated neighboring plaquette imposes an identity).
The raw integral on the whole box is therefore
$$
 F(n;\ell)=\prod_{\mu<\nu}
 \big(1+(-1)^{n_{\mu\nu}}z^{\ell_\mu\ell_\nu}\big)^{\ell_\rho\ell_\sigma},
 \qquad \{\rho,\sigma\}=\{0,1,2,3\}\setminus\{\mu,\nu\}.                \tag{5}
$$
It is positive, covariant under every coordinate exchange and uses a single
$z$ for every shape. The single-plane expansion in the lane has the same
empty/full alternatives. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-neutral-volume.md:148–155`.

**PROVED (transfer, reflections and multiplicity).** For spatial coarse
lengths $l_1,l_2,l_3$ put $M_i=l_jl_k$ for the complementary pair of indices.
Let
$$
 B_m=\prod_{i=1}^3(1+(-1)^{m_i}z^{M_i})^{l_i},\qquad
 K(v)=\tfrac12\begin{pmatrix}1+v&1-v\\1-v&1+v\end{pmatrix}.
$$
On one bit per temporal sheet the fine-time transfer is
$T_m=B_m^{1/D}\bigotimes_i K(z^{l_i/D})^{\otimes M_i}$.
This interpolates the coarse transfer on this spatial box because $K(v)$
has the constant and sign eigenvectors with eigenvalues $1,v$.
Every entry is strictly positive, the operator is positive definite, and the
commuting center involution $C_i$ flips all $M_i$ bits. The ordinary top
to power $D$ is $B_0$. The unique positive top of each $T_m$ is neutral and
$B_m\le B_0$. Tracing $C^kT_m^{hD}$ gives $B_m^h$ times
$\prod_i(1+(-1)^{k_i}z^{h l_i})^{M_i}$, exactly (5) with time $h$.
Thus the *same* spectrum gives every time power at fixed spatial lengths,
and the rotated transfers agree on every box with all sides in $D\mathbb N$.
For a reflected slab in any static background the boundary quadratic form
is $\langle f,T_m^{2a}f\rangle=\|T_m^a f\|^2$. For an odd thickness insert
the positive $T_m$ between the halves. On the coarse lattice the ordinary
sheet plaquette crossing a reflection plane, in temporal gauge, has
factor $1+z\,u\,\vartheta u$. Expanding crossing factors and integrating
the reflected halves gives a sum of squares with nonnegative coefficients.
Independent sheets preserve this inequality. Temporal seams give the
commuting involutions already included in the trace formula.

**PROVED (the four measured numbers).** Define
$E(M,u)=((1+u)^M+(1-u)^M)/2$ and
$O(M,u)=((1+u)^M-(1-u)^M)/2$. They sum the even and odd binomial
multiplicities. In background $m$, the trace at time $D$ in electric
character $\chi$, normalized by $B_0$, is $(B_m/B_0)\prod_i f_{\chi_i}
(M_i,z^{l_i})$ with $f_0=E,\ f_1=O$. In particular two odd sheets in the
same direction survive the neutral projection. Take any
$1/225\le z\le1/220$ and put $x=z^2$. Expanding the even factors gives

| $j$ | Spatial coarse lengths | $1+\theta_j^0$ at time $D$ |
|---|---|---|
| 0 | $1,1,1$ | $1$ |
| 1 | $2,1,1$ | $(1+x)^2$ |
| 2 | $2,2,1$ | $(1+x^2)^2(1+6x+x^2)$ |
| 3 | $2,2,2$ | $(1+6x^2+x^4)^3$ |

Here $\theta_1^0\le3x$. Since $(1+x^2)^2\le1+3x^2$ and
$1+6x+x^2\le2$, we have $\theta_2^0\le6x+7x^2\le25x/4$. For
$u=6x^2+x^4\le7x^2<1$, $\theta_3^0=(1+u)^3-1\le7u\le49x^2\le x$.
Consequently all four satisfy $\theta_j^0\le25/(4\cdot220^2)<1/7688$.

**PROVED (failure even with the actual $\theta_3^0$).** On the final cube set
$E=E(4,x)$, $O=O(4,x)=4x+4x^3$ and
$R=((1-z^4)/(1+z^4))^2$. Each magnetic component contributes one factor
$R$ to its vacuum ratio. The exact answer and its three multiplicities are
$$
 \frac{W_\kappa}{\Lambda}=(E+RO)^3,\qquad
 A=3E^2RO+3ER^2O^2+R^3O^3.                                          \tag{6}
$$
Indeed a one-bit magnetic background selects one odd sheet character, a
two-bit background selects two and the all-ones background selects three.
Since $z^4\le1/31$, $R\ge(15/16)^2>7/8$. As $E\ge1$ and $O\ge4x$, the
three one-bit backgrounds alone give
$$
 A\ \ge\ 3E^2RO\ >\frac{21}{2\cdot225^2}>\frac1{5041}.
$$
These are inequalities for an interval of positive parameters derived from
(5), with all periods and normalizations fixed. They require no fitted
Wilson coupling. The example even has $W_\kappa\le W_{\rm per}$ on every
coarse torus because each character is selected once and its magnetic vacuum
factor is at most its ordinary one.

**PROVED (scope and side change).** This construction realizes the common
positive powers, all seams, coordinate exchange and (1)–(3) on the entire
multiple-of-$D$ grid. Its spatial fibers count integer *coarse* sheets.
It is a counterexample to deductions restricted to that grid, with the
actual top on each of the four shapes. The next rectangle tests whether
these data extend to the full all-integer class.
The failure in (6) is local to the proposed side. At time $2D$ on $(4D)^3$
put $\lambda'=\lambda_{\rm ord}((4D)^3)$. Then
$W_\kappa/(\lambda')^{2D}\le W_{\rm per}/(\lambda')^{2D}
=(1+z^8)^{48}$. The binomial bound $(1+b)^{48}\le(1-48b)^{-1}$ for
$0\le48b<1$ and $48\cdot5042<220^8$ put its excess below $1/5041$.
This side change is proved for (5) only.

**PROVED (why the grid witness cannot refute all-integer propagation).**
Test the untwisted rectangle with fine lengths $(hD,D+1,D,D)$ for
integer $h\ge1$. Put $\gamma=(D+1)/D$ and
$B=(1+z)^\gamma(1+z^\gamma)^2$. In the frame with time $D+1$ the other
three lengths are on the grid. Their transfer above gives the ordinary trace
$$
 B^h(1+z^{h\gamma})(1+z^h)^{2\gamma}.
$$
This fine-time value is forced even if the transfer on each on-grid
spatial box is rebuilt. Its ordinary traces at all times $kD$ give the
power sums of a positive $T^D$. Taking large roots identifies its top,
dividing by the top power and taking the limit identifies the integer
multiplicity, and subtraction repeats the argument. Here the list from
(5) is finite. A positive residual of zero trace must vanish. Thus the
nonzero spectrum of $T^D$, and hence of $T$, is fixed.

In the exchanged frame, a single positive compact transfer on
$(D+1,D,D)$ would have to give the displayed trace as the $h$-th power
trace of its $D$-th power for every $h$. Dividing by $B^h$ gives
$1+2\gamma z^h+o(z^h)$ since $\gamma>1$. Its $D$-th power would have
top $B$ with multiplicity one. The next eigenvalue would be $Bz$ with
multiplicity $2\gamma=2+2/D$, strictly between two and three. This
contradicts integer multiplicity. The large-power coefficient rule follows
by dividing by the largest remaining power and using summable domination
from one trace-class power. This identifies the precise coordinate exchange
that fails on an untwisted integer rectangle. The implication in the full
structural class remains open.

**PROVED (even all sixteen entries can leave a direction free).** Take
(5) on the final torus. At $z=0$ its aligned excess is zero, and at
$z=1/225$ it is above threshold by (6). Continuity gives an interior
$z_*$ with $s=1/5041$, where all four neutral bounds are still strict
(their even polynomials have nonnegative coefficients). At $z_*>0$, every
sector in every frame on this torus is strictly positive by the product of
$E$ and $O$. Change just the raw integral with all six twist bits one by
$\pm d$. In every frame only $m=(1,1,1)$ changes, with sector increments
$\pm(-1)^{\chi\cdot m}d/8$. In particular *every entry* of every X16 slice
is fixed, as are the neutral and the unprojected ordinary traces. With
the ordinary tops held fixed, the two aligned excesses straddle the
threshold by $d/(8\Lambda)$. Sufficiently small $d>0$ preserves strict
positivity of all finitely many raw integrals and sectors. This last
perturbation tests the one-torus linear equations. Equations (5)–(6)
provide the separate witness with common time powers.

## The missing Wilson estimate in a single measure

**PROVED (exact seam observable).** Return to the homogeneous fine Wilson
action at $(D,(2D)^3)$. For each static background $m$ put
$\alpha_m=Z_{0,m}/Z_{0,0}$. One has $0<\alpha_m\le1$. To see the upper
bound, average the old temporal twists and take spatial direction $i$ as
time. Averaging the common seam bit inserts the normal-even projector.
The old static twists incident to $i$ are now commuting seam involutions.
Removing them increases the trace against the positive projected transfer.
Iterate over the spatial axes, leaving the old temporal average in place.
Also $0\le Z_{\chi,m}\le Z_{0,m}$ by positivity of the projected transfer
and of all eight raw integrals. This proves the sector domination used here.
See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve9-astra62.md:46–63`.

Let $\mu_m$ be the normalized Wilson measure with just the spatial twist.
Use three temporal stacks $S_i$ and put
$$
 Y_i=\sum_{p\in S_i}\operatorname{ReTr}U_p/2,\quad
 V_i=e^{-2\beta Y_i},\qquad
 d\nu_m=\frac{\prod_{i=1}^3(1+V_i)}{\mathbb E_{\mu_m}\prod_{i=1}^3(1+V_i)}
            \,d\mu_m .
$$
Changing the sign of a temporal plaquette multiplies its weight by
$\exp[-\beta\operatorname{ReTr}U_p]$. The three stacks have disjoint
plaquette orientations, so $F(k,m)=F(0,m)\mathbb E_{\mu_m}\prod_{i:k_i=1}V_i$,
even where stacks meet. Factor the eight-term Fourier sum *inside* the
integral. Each $m_i=1$ then replaces $1+V_i$ by $1-V_i$. Therefore
$$
 b_m=\frac{Z_{m,m}}{Z_{0,m}}
 =\mathbb E_{\nu_m}\prod_{i:m_i=1}\tanh(\beta Y_i),\qquad
 A=(1+\theta_3^0)\sum_{m\ne0}\alpha_m b_m.                             \tag{7}
$$
The product may have either sign on individual configurations. Its mean is in $[0,1]$
by the two trace inequalities just proved. Equivalently, for
$p_m(k)=F(k,m)/\sum_{k'}F(k',m)$, $b_m=1-2p_m(k\cdot m=1)$.
This gives a seven-background test in terms of genuine positive sampling
laws. It prices the correlation of the electric characters **in their own
magnetic backgrounds**. A large $\alpha_m$ costs little when its seam mean is
small, and an arbitrary untwisted purely electric trace can coexist with
small $\alpha_m$. For the actual neutral credit the required inequality is
$$
 \sum_{m\ne0}\alpha_m b_m
 < \frac{1/5041-\theta_3^0}{1+\theta_3^0}.                             \tag{8}
$$
A uniform upper bound strictly below $2647/(5041\cdot7689)$ suffices under
the assigned four hypotheses. Spatial permutation symmetry of the final
Wilson cube makes the left side exactly
$3\alpha_{100}b_{100}+3\alpha_{110}b_{110}+\alpha_{111}b_{111}$.
Each entry still includes its full thermal spectrum.
Positivity supplies signs and sector order, while (8)
requires a magnitude. Even positive coefficients in a surface expansion
would give $W_\kappa\le W_{\rm per}$. Expanding (5) gives such coefficients
and (6) still fails. Compare
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise.md:597–613` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise-check.md:400–424`.

**PROVED (one positive Wilson measure for the residual).** There is also
a formula involving only $\nu_0$. For each complementary spatial plane
let $Y_i^{\rm mag}$ be the sum of $\operatorname{ReTr}U_p/2$ over its static
stack and $V_i^{\rm mag}=\exp(-2\beta Y_i^{\rm mag})$. For background $m$,
put $M_m=\prod_{i:m_i=1}V_i^{\rm mag}$. Changing just those spatial
plaquette signs in the positive eight-seam integral gives
$\alpha_m=\mathbb E_{\nu_0}M_m$ and
$d\nu_m=M_m\,d\nu_0/\mathbb E_{\nu_0}M_m$.
Substitution into (7), followed by expansion over the three bits, gives
$$
 \boxed{\quad
 \frac{A}{1+\theta_3^0}=
 \mathbb E_{\nu_0}\!\left[
  \prod_{i=1}^3\bigl(1+V_i^{\rm mag}\tanh(\beta Y_i)\bigr)-1\right].
 \quad}                                                               \tag{9}
$$
Pointwise the Pfaffian sum gives the same factorization, since the four
choices of $(k_i,m_i)$ contribute
$1+V_i+V_i^{\rm mag}(1-V_i)$ before dividing by $1+V_i$.
Equation (9) charges a static twist only together with its complementary
electric imbalance. Its expectation needs the upper bound (8), with the
same common margin across meshes. No independence of stacks is used.

**PROVED (explicit homogeneous Wilson window).** Each temporal stack on the
final cube has $(2D)^2$ plaquettes, hence $|Y_i|\le4D^2$. By (7),
$b_m\le u^{|m|}$ for $u=\tanh(4\beta D^2)$. Thus
$$
 A\le (1+\epsilon)(3u+3u^2+u^3).
$$
For $0\le\beta D^2\le1/200000$, $u\le1/50000$. With $v=1/50000$ one has
$(7689)(5041)(3v+3v^2+v^3)<2647$, so $A<\delta$. This gives an explicit
common S-w margin $q_*=5041[\epsilon+(1+\epsilon)(3v+3v^2+v^3)]<1$.
Only $\theta_3^0\le\epsilon$ is needed in this window. At fixed physical
$r$ the endpoint for $\beta$ tends to zero as $a_N\to0$. The October
running condition has positive limiting slope for $\beta_{N,P}/\log(1/a_N)$,
so the window leaves the prescribed fine couplings. The pointwise seam
estimate there can approach one in every factor. [October running
condition, lines 10–14](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L10-L14)

## Controls

**PROVED (strong-coupling endpoint).** At $\beta=0$ every Wilson plaquette
factor is one and the one-step kernel averages against probability Haar.
The top on every box is one. In each $m$ there is just one nonzero
eigenvalue, in electric character zero. All four $\theta_j^0$ and $A$ vanish,
while the three nonzero purely magnetic terms in each X16 slice each have
weight one. Their sum already exhausts the non-vacuum part of its sum rule.
The positive-coupling window above gives the corresponding conditional test
away from the endpoint. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-neutral-volume.md:146–148`.

**PROVED (deconfined finite-group control, including finite coupling).** Here
use the ordinary four-dimensional homogeneous $\mathbb Z_2$ Wilson action,
with plaquette weights $1,w=e^{-2\beta}$. For $0<w<1$ its signed integrals
are positive. The temporal one-link matrix is
$\tfrac12\left(\begin{smallmatrix}1&w\\w&1\end{smallmatrix}\right)$.
It has positive eigenvalues. Tensor it, sandwich it between the positive
magnetic spatial half-weights and project to vertex-gauge invariants.
This gives a positive transfer with strictly positive kernel in every
static background. The commuting center flips preserve those half-weights.
Closing with a flip changes only its temporal stack. Permuting the lattice
axes gives the same proof in each frame for all integer sides at least
three. The raw weight is bounded below by $w^{6|\mathrm{torus}|}$, giving
the finite pressure condition used in S-w. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-checkneutralprop-astra62.md:145–153`.

At $w=0$, positive-weight configurations are flat. Every nonzero twist has
a plane on which the required plaquette product is $-1$ while the product
of ordinary plaquettes on a closed coordinate two-torus is $+1$.
For the untwisted static transfer, the flat orbits on a three-torus
are labeled by three independent $\mathbb Z_2$ holonomies (fix a spanning
tree, then use flatness). Temporal evolution preserves each, with the same
weight. The flips act by translation on these eight labels. Thus the
ordinary vacuum normalization gives one state in each electric character,
one neutral state, and zero trace for every nonzero static twist. All four
neutral excesses and the final aligned sum vanish. Each purely electric
term has normalized weight one. The crossed sum again has weight
four. The limiting kernel has zeros. At sufficiently small *positive* $w$,
continuity of the finite matrices, their norms and traces gives the four
strict neutral bounds and the aligned seed together at any fixed $D$.
It also gives the S-w seed for $W_{\rm full}=\sum_m Z_{0,m}$ there.
That seed verifies the deconfined behavior in an actual growing-volume
observable. For a nonzero static twist on $L^4$ one has
$F(0,m)/F(0,0)\le 8 S_{\rm full}(L;L^3)\to0$ at this same finite
coupling, by sector domination and S-w. The flat-endpoint computation
uses no assumption of strict kernel positivity at $w=0$. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise.md:497–517,543–549` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-checkneutralprop-astra62.md:145–155`.

**PROVED (massless control for the premise).** In the free lattice Maxwell
oscillator with the constant mode removed, take one transverse photon of
momentum $p=(2\pi/(2D),0,0)$ on $\Sigma_3$. It has zero harmonic electric
flux. The massless difference equation gives
$2(\cosh\omega-1)=4\sin^2(p_1/2)$, hence
$\omega=2\operatorname{arsinh}(\sin(\pi/(2D)))\le\pi/D$.
This single neutral eigenweight gives
$\theta_3^0\ge e^{-D\omega}\ge e^{-\pi}>1/81>1/7688$, using $\pi<4$ and
$e<3$. The Gaussian premise fails on the measured geometry at every $D$.
This control concerns the free mode. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-checkneutralprop-astra62.md:163`.

**CITED (scope of the short-time route).** The separate S12 hypothesis measures
a neutral cube at a time at most its side divided by $512$. The four data here
give no such short-time trace upper bound by monotonicity. No sublinear twist
cost or vortex tension enters (1)–(9). Passing the seed to all integer tori
uses S-w after the Wilson estimate is available. A fixed change of $r$
for the Wilson action would need an estimate on the changed geometry.
See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve9-astra62.md:48–69,215–227`,
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-neutralprop.md:206–247` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-checkneutralprop-astra62.md:157–163`.

## Verification and remaining obligation

**CHECKED (Codex, hand derivations).** Resolving the equal-normal-bit slices
in (3) and summing the Pfaffian-signed raw integrals give the same aligned
functional. The sheet expansion (5) and the tensor transfer independently
give its finite-box weights within the same model. The off-grid rectangle
checks the limit of that model's applicability. These are author checks.
The earlier hand check of S-w and X16 is
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise-check.md:21–40,256–355`.

**CHECKED (Lean 4.36.0 kernel on the assigned Mac mini).** Ten finite
statements cover the crossing coefficients, the rank-four variation, the
magnetic multiplicities, the Wilson budget and the controls' numerical
margins. The sheet trace check uses a parity recursion, separately from
the hand binomial bounds. Every theorem uses plain `decide` and has an
immediate `#print axioms`. The source SHA-256 is
`b67d5fd9dec833748fbdbc7f5eb2f3682ec55f5bda00e7c059426635c680d65d`. The SSH alias failed to resolve and a loopback SSH login
failed authentication. The shell was already on the Mac mini with the
assigned replay volume mounted. The final replay ran there directly in
folder `r2301`, after `memory_pressure -Q` reported 60 percent free,
with `-j1 -M 4000`. It exited 0. The analytic transfer and Wilson-measure
proofs above are hand proofs. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-aligned-twists/R2301.lean:1–127` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-aligned-twists/R2301-replay.log:1–14`.

Verbatim axiom output follows.

```text
'R2301.crossed_counts' does not depend on any axioms
'R2301.crossed_fourier_kernel' does not depend on any axioms
'R2301.pfaffian_direction' does not depend on any axioms
'R2301.crossed_price' does not depend on any axioms
'R2301.wilson_seam_budget' does not depend on any axioms
'R2301.sheet_parities' does not depend on any axioms
'R2301.four_neutral_traces' does not depend on any axioms
'R2301.compatible_grid_margins' does not depend on any axioms
'R2301.three_twisted_traces' does not depend on any axioms
'R2301.photon_margin' does not depend on any axioms
```

RESULT: PROVED that the four ordinary-aspect neutral bounds and the exact crossed equations leave the aligned sum underdetermined. A common-transfer witness on the comparison grid violates $1/5041$ at the chosen side and passes after doubling it. Its off-grid multiplicity contradiction excludes it as an all-integer structural or Wilson countermodel. For homogeneous Wilson SU(2) the four-box hypothesis suffices at $\beta D^2\le1/200000$. At the October couplings the comparison failed to close. The first unproved step, given the neutral hypothesis, is the uniform bound (8) on the single-measure expression (9) at one fixed physical $r$ or at a justified fixed replacement. S-w already supplies the passage from such a seed to every larger target torus.
