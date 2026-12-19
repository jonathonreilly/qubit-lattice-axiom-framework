# Row 2203 · Neutral thermal purity on calibrated Wilson cubes

Pinned source revision `8cb2f025c03c98659c8392d2ddb54bb22f522b58`.
The requested observable is the neutral transfer trace ratio at integer time
`u = n / 512`. The target requires one physical side divisible by 1024 and
infinitely many positive calibrated depths on that same side.

**PROVED (main estimate).** On the $r=2n^3+1$ spatial links outside any
spanning tree, measure the electric labels $q_e=2j_e$. At both required
periods the neutral thermal weight outside
$\left|\sum_e q_e(q_e+2)/(\beta_k r)-3/2\right|\le\eta$
is at most $C_\eta e^{-c_\eta n}$ for each fixed $\eta>0$ at late depths.
Moreover, blocks joining two label configurations within
$d_\epsilon\sqrt{\beta_k}$ on even a fixed fraction $\epsilon$ of those
links contribute at most $e^{-c_\epsilon n^3}$ to purity. Equations (19)
and (23) specify what a calculation inside the shell still has to prove.
The required lower bound on that contribution is open.

## Observable and choice of variables

**CITED.** The centre average and calibration are in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean`,
lines 70–72, 150–151 and 296–309. The trace and its normalization are in
`.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Purity.lean`, lines 24–34 and 41–69. The set in the
question is in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/PurIo.lean`, lines 24–27. The
conclusion for six scalar witnesses, with all selected depths in the prescribed
set, is in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Offset.lean`, lines 699–716 and 748–773.
In particular $u a_k=\ell/512$ and $2u a_k=\ell/256$. The side and both physical times are fixed before selecting depths.

**PROVED (electric placement).** Write $w(g)=\operatorname{tr}(g)/2$ on
$SU(2)$. Let $C$ be product convolution with
$c(g)=\exp[\beta(w(g)-1)]$ on all spatial links of a slice, and
$W=\exp[-\beta V_{\rm sp}/2]$ the spatial half weight. Work on the
gauge-invariant, centre-neutral subspace. Both $C$ and $W$ preserve it.
Write $T_{\rm m}=WCW$ for the transfer with magnetic half weights, obtained
by integrating the temporal vertex gauges in
`.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Transfer.lean`, lines 547–567 and 574–588. In each
link the kernel $e^{-\beta}\exp(\beta x\cdot y)$ on unit quaternions is
positive semidefinite by its series of tensor-power Gram matrices. Put
$F=C^{1/2}W^2C^{1/2}$, the electric placement. The products of $WC^{1/2}$ and its adjoint in
the two orders have the same nonzero spectrum, with multiplicities. Thus
$Z_t=\operatorname{Tr}F^t=\operatorname{Tr}(P_0T^t)>0$ in the original
trace convention. Measurement in $F^t/Z_t$ of the simultaneous link
Peter–Weyl labels gives nonnegative probabilities. Denote the labels by
$q_e=2j_e\in\mathbb N_0$. Their projectors commute with both vertex gauges
and centre cuts. The square-root convention of the release, its two products
and the gauge projection in the squared half transfer are recorded in
`.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean`,
lines 1330–1335, 1573–1583 and 1659–1662. The cube has the three residue
coordinates and edge labels of that same file, lines 1744–1753, 1792 and
1843. Its zero-flux trace equals the Wilson rectangle's neutral partition
function for every integer $t\ge2$ by lines 223–225 and 6602–6615 and
`.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage4.lean`, lines 110–119.
In mixed-coupling products below we use the magnetic placement $T_{\rm m}$
at each step, so neighboring half weights belong to the same spatial slice.

**PROVED (a joint Wilson estimate).** For any set $H$ of spatial links, any
integer period $t\ge 2$ and any $h_e\ge0$, put
\[
 f_q(h)=\frac{\sinh((q+1)h)}{(q+1)\sinh h},\qquad f_q(0)=1.
\]
Then
\[
 \mathbb E_t\prod_{e\in H} f_{q_e}(h_e)
 \ \le\ \exp\!\left[\beta\sum_{e\in H}(\cosh h_e-1)\right].                 \tag{1}
\]
The estimate allows adjacent links. On one
temporal interface multiply the plaquette holonomy on each marked link by a
conjugacy-averaged rotation with eigenvalues $e^{\pm i\theta_e}$. The
averaging is independent on the different links. On spin $q/2$ this is the
scalar $(q+1)^{-1}\sum_{m=0}^q e^{i(q-2m)\theta_e}$. The weights follow
from the symmetric $q$-th power of the defining representation, and Haar
conjugation takes a matrix to its trace divided by its dimension. Hence the
modified product convolution is $C$ times the product of these scalars.
Cyclicity of the trace gives the corresponding expectation under $F^t/Z_t$.
Equivalently, integrate the usual Wilson weight on the time torus with its
eight positive centre-seam terms, replacing only the indicated factors.
All other factors are real and positive.

Continue $\theta_e$ to $ih_e$. For a real plaquette with signed half trace
$w_e$, multiplying by a boost of size $h_e$ gives real part
$w_e\cosh h_e$ for the complex half trace. Its imaginary part is a uniform
axis component times $\sqrt{1-w_e^2}\sinh h_e$. The boost factor divided
by the ordinary Wilson weight, after averaging axes, is exactly
\[
 b_h(w)=e^{\beta w(\cosh h-1)}
 \operatorname{sinc}\big(\beta\sqrt{1-w^2}\sinh h\big),\qquad
 \operatorname{sinc}(x)=\sin(x)/x,\quad \operatorname{sinc}(0)=1.          \tag{2}
\]
Indeed the component of a uniform unit vector in three dimensions is
uniform on $[-1,1]$, by the sphere area element. Thus the left side of (1)
equals the Wilson expectation of the product of (2) on the marked plaquettes.
Taking absolute values proves (1). The continuation is legitimate at each
finite box. Expanding the exponential of the fundamental half trace gives
degree $s$ with coefficient $e^{-\beta}\beta^s/s!$. The degree-$s$
kernel has only spins $q\le s$, nonnegative scalar Fourier coefficients,
and their sum weighted by $(q+1)^2$ equals its diagonal value 1. A boost
multiplies its terms by at most $e^{s|h|}$. The resulting exponential
series is absolutely, locally uniformly convergent, also for a finite product
of links and after integration. This proves the continued trace identity
without assuming that the state has exponential moments.

**PROVED (signed local check).** Taking the quadratic coefficient separately
on each of any set $S$ of distinct links in (2) gives the exact relation
\[
 \mathbb E_t\prod_{e\in S}\frac{q_e(q_e+2)}{3}
 =
 \left\langle\prod_{e\in S}
  \left[\beta w_e-\frac{\beta^2}{3}(1-w_e^2)\right]\right\rangle_t .
                                                                         \tag{3}
\]
In particular the signed product on the right has nonnegative mean, even
for neighboring plaquettes of the interface. The factors on the right
can be negative on individual fields. All derivatives are justified by the
same series. This identity is also an observable test of the spin convention
and of the sign of the continuation.

## A finite-coupling improvement from moving the rotation off its plaquette

**PROVED.** Suppose the time and spatial periods are at least eight. On a
single temporal interface mark plaquettes in one orientation whose base points
are mutually separated by at least eight in the periodic spatial maximum
distance. For this set $S$, the right side of (1) improves to
$\exp[\beta\sum_{e\in S}g(h_e)]$, where, writing $c(x)=\cosh x-1$,
\[
 g(h)=c(33h/61)+4c(5h/61)+16c(7h/61)+40c(h/61),\qquad
 g''(0)=33/61.                                                        \tag{4}
\]
In particular, at every such period and every $\beta>0$,
\[
 \mathbb E_t q_e(q_e+2)\le(99/61)\beta,\qquad
 \beta\langle1-w_e^2\rangle_t\ge3\langle w_e\rangle_t-99/61 .         \tag{5}
\]

**Proof.** Fix the axis of a single rotation, a traceless skew-Hermitian generator $X$ with
eigenvalues $\pm i$. In the coordinate plane of its plaquette take the
following tree of unit faces, joined across sides. The marked face is the
root. Its four axis neighbors are its children. Give the east child the
children with displacement $(2,0),(1,1)$ from the root, and rotate this
assignment through the other three quarter turns. The twelve joining
edges are distinct primal links. Every other in-plane face meets zero
modified links, since each modified link borders exactly its parent and child.
Each modified link belongs to four further plaquettes out of this plane,
each of which contains just that one modified link.

Send an angle $7h/61$ along each dual edge out of the root and $h/61$
along each dual edge out of a child. A real change of Haar variables can
allocate the rotations so that the residual angle on each face is its
incoming angle minus its outgoing angles, including $h$ at the root.
Read each face as a based oriented word
in its four original links. A rotation just before letter $G_i$ is moved
to the beginning of the word by conjugation by its original prefix
$P_{i-1}=G_1\cdots G_{i-1}$. Replacing $G_i$ by
$P_{i-1}^{-1}\exp(s_i X)P_{i-1}G_i$ yields total left rotation
$\exp((\sum_i s_i)X)$. This follows by multiplying the modified prefixes
in order. On the adjoining child face the shared letter is traversed in
reverse. Its inserted rotation has opposite sign, in a conjugate unit axis.
Start the child word at that letter, absorbing the conjugation into its axis,
and align its outgoing rotations by the same prefix rule. More explicitly,
if the parent letter becomes $RG$, its inverse is $G^{-1}R^{-1}$, so starting
the child immediately after $G^{-1}$ puts $R^{-1}$ at the beginning by
cyclicity of the trace. The parent rotation $R$ here can already depend on
original, earlier links. Order the changed links by tree depth, and within
each face by their occurrence after the incoming rotation. An outgoing
rotation depends only on unchanged links and earlier original links. For an
inverse outgoing letter use right multiplication of the corresponding
positively oriented variable. This triangular substitution preserves product
Haar for real angles by integration in reverse order.

Apply this substitution to the integral with the original rotation already
inserted, first at real substitution parameter. The integral is constant in
that parameter by Haar invariance. For fixed original fields all axes are
unitary conjugates computed from the original fields. The transformed
half traces use matrix inverses and are entire in the rotation parameters
(the complex extension is $\operatorname{tr}/2$). Compactness gives uniform
bounds on compact parameter sets. The identity therefore holds also for
the imaginary substitution parameter that distributes the boost. The
remaining boost magnitudes on root, first-generation and leaf faces are
respectively $33h/61,5h/61,h/61$. The out-of-plane plaquettes see $7h/61$
or $h/61$ according to their one rotated link. A single boost of magnitude
$v$ increases the real part of the signed half trace by at most $c(v)$.
Counting these plaquettes gives (4). The disjoint neighborhoods in the
stated separated set allow all changes at once. The centre signs commute
with every rotation. Differentiation at zero and (3) give (5).

**CHECKED (author, a second derivation for the root stencil).** With
outgoing fractions $a,b$ at the two generations, the quadratic cost is
$(1-4a)^2+4(a-2b)^2+8b^2+16a^2+32b^2$. Its minimum has $b=a/7$ and
$a=7/61$, by completing the two squares. This gives the variance coefficient
in (4). The kernel arithmetic receipt below covers the stated rational
identities. The Haar substitution is a written proof.

## A four-dimensional bound on the whole slice

**PROVED.** Fix $\eta>0$. For each cube choose any spatial spanning tree and
let $H$ be its set of chords, of cardinality $r=2n^3+1$. For all sufficiently
large $\beta,n,t$, with constants independent of the tree and of the periods,
\[
 \Pr_t\left\{\sum_{e\in H}q_e(q_e+2)>
                (3/2+\eta)\,\beta r\right\}\le C_\eta e^{-c_\eta n}.
                                                                         \tag{6}
\]
Here the probability is that of a simultaneous projective measurement in the
actual neutral electric density matrix $F^t/Z_t$. This estimate concerns
the whole thermal trace, at either of the two periods in the question.
We give the proof because the improvement from a single-link estimate to
(6) requires control of an exponential moment on a time slab.

### A local change of variables

**PROVED.** For any $\xi>0$ one can choose a real, finitely supported lattice
1-cochain $b$ in four dimensions such that, for a unit oriented temporal
plaquette cochain $s$,
\[
                    \|s-db\|_{\ell^2}^2\le 1/2+\xi.                    \tag{7}
\]
Indeed Fourier transformation of the lattice coboundary on 1-forms is
exterior multiplication by $v=(e^{ik_j}-1)_{j=1}^4$, up to the choice of
Fourier sign. For $v\ne0$ the image in 2-forms has dimension three. In
coordinates with first basis vector parallel to $v$, its basis consists of
the three wedges containing that vector. The six diagonal entries of the
complementary orthogonal projection have equal integrals by permutation of
the coordinate axes, and the trace equals three almost everywhere. Thus the
squared distance of a coordinate unit plaquette to the closed image equals
$1/2$. To justify the closed-image statement explicitly, on $|v|>\epsilon$
the inverse on the image is contraction by $\bar v$ divided by $|v|^2$
(with contraction in the bilinear coordinate convention). This gives an
$L^2$ preimage of the projected vector on that set. The omitted part tends to zero in $L^2$. Truncating the inverse Fourier transform in position
space preserves convergence of its coboundary since $d$ is bounded.
Taking real parts gives a real cochain. This also proves precisely which
variational problem has value $1/2$.

**PROVED.** Choose a fixed simply connected rectangular box $B$ containing
the support of $b$, its incident plaquettes, the marked plaquette and a
collar. Use spatial translates and coordinate permutations of this box for
the other marks. For one mark there is a triangular Haar substitution for
which the logarithm of the modulus of the transformed Boltzmann integrand,
minus the original logarithm, is bounded above by
\[
 \frac{\beta h^2}{2}\|s-db\|^2+
 C_B\beta h^2\sum_{p\subset B}\sqrt{1-w_p}
                  + C_B\beta h^4,\qquad |h|\le1.                       \tag{8}
\]
The centre-seam representatives can be placed at a time outside all the
boxes on the marked layer. This follows either by moving the centre
translation round the trace, or by multiplying intervening spatial
links by its cut signs. Thus the faces inside $B$ use the ordinary $w_p$.

To see (8), root a tree of the vertices of $B$ at the base of the marked
plaquette. Let $V_y$ be the product of the original links on the directed
tree path from the root to $y$. Orient tree edges away from the root and
give the other edges fixed orientations, expressing $b$ with those signs.
In an integral with fixed external rotation axis $X$, replace each oriented
$y\to z$ link in the support by
\[
                 U_{yz}'=V_y^{-1}\exp(-v b_{yz} X)V_y\,U_{yz}.
\]
For real $v$ the map preserves Haar. In parent-first order the multiplier on
a tree link uses only its ancestors. The remaining multipliers use only tree
links. Inverse-oriented variables may equivalently be integrated using
Haar invariance under inversion. Analytic continuation in $v$ allows
$v=ih$, by the same compact integral argument as for (4). This proof also
allows tree links themselves to move.

Gauge-transform the modified field by the **original** frames $V_y$ to
evaluate the plaquette traces. The original links in those frames are
$W_{yz}=V_yU_{yz}V_z^{-1}$. All tree values equal the identity. For every
other edge,
\[
 \|W_{yz}-I\|_{\rm op}\le C_B\sum_{p\subset B}\sqrt{1-w_p}.
\]
In fact its tree loop contracts by square moves and cancellations of inverse
edges in the rectangular box. A square move changes its holonomy by a
conjugate of an elementary plaquette or its inverse. Use the triangle
inequality for products of unitaries and
$\|U_p-I\|_{\rm op}=\sqrt{2(1-w_p)}$. A finite maximum over these fixed
loops supplies $C_B$.

When all $W$ equal $I$, the real trace increment of face $p$ is exactly
$\cosh(h(s_p-(db)_p))-1$. At arbitrary $W$, the real part at $ih$ has only
even powers because the half trace is real on real rotations. The second Taylor
coefficient is a finite sum of traces of unitary words with two generator
insertions (and scalar coefficients from $b,s$). Telescoping the $W$ factors
against the identity changes that coefficient by at most
$C_B\sum_p\sqrt{1-w_p}$. The absolute Taylor coefficients from order four
onwards are bounded by those of $\exp(|h|A_B)$, with $A_B$ the maximum
over faces of the sum of absolute insertion coefficients, increasing the
constant for the finite number of faces. Subtract the original trace before
summing. This proves (8), uniformly in the original field and axis.
Changes for marks in disjoint boxes, including their incident plaquettes,
can all be made in the same integral.

### Paying for curvature on a single interface

**PROVED.** Let $A_I$ be the sum of the signed Wilson deficits
$1-w_p^z\ge0$ of faces in a specified time strip of fixed width, with
$w_p^z$ including the centre sign. Enlarge the strip to $w$ consecutive
time steps with the faces of interest in its interior. For $0\le d<\beta$
and $t>w$,
\[
 \log\langle e^{d A_I}\rangle_{\beta,t}
 \le {w\over t}\log{Z_t(\beta-d)\over Z_t(\beta)}
 \le C w n^3\,d\,{1+\log\beta\over\beta-d},
 \qquad \beta-d\ge1.                                                   \tag{9}
\]
In the enlarged strip replace $\beta$ by $\beta-d$ in all step transfers.
Every original positive twist term increases by at least $e^{d A_I}$
since an interior spatial plaquette has both half weights in the strip and
a temporal plaquette has its full weight in one step. On the physical
neutral Hilbert space the new partition function is
$\operatorname{Tr}(T_{\beta-d}^{w}T_\beta^{t-w})$. Bound this trace by
$Z_t(\beta-d)^{w/t} Z_t(\beta)^{1-w/t}$. To verify the bound, expand
in the eigenbases of the two positive transfers and apply scalar Hölder
with weights $|\langle i,j\rangle|^2$, whose row and column sums are one
after adding kernel bases. This argument controls the rare simultaneous
curvature events that a one-plaquette mean alone would leave open.

For the second inequality, put $V=n^3t$. On the enlarged probability
space of the eight twists with uniform prior and all Haar links, let
$A$ be the full nonnegative signed deficit sum. Then
$Z_t(b)=\int e^{-bA}$, including its specified factor $1/8$.
Relative entropy of the tilted density gives
$b\langle A\rangle_{b,t}\le-\log Z_t(b)$ (or use convexity of $x\log x$).
Retain just the identity twist, with all $4V$ links within distance
$b^{-1/2}$ of $I$. Normalized Haar of that ball is at least $c b^{-3/2}$
for $b\ge1$, by the radial density proportional to $\sin^2\theta$ on
$[0,\pi]$. Telescoping its four links bounds each plaquette deficit by
$C/b$. Hence $-\log Z_t(b)\le C V(1+\log b)$, including the constant
$\log 8$. Integration of
$-\partial_b\log Z_t(b)=\langle A\rangle_{b,t}$ proves (9).

**PROVED.** For each $\epsilon>0$ there is an integer $m=m_\epsilon$
independent of $\beta,n,t$ such that, for all three parameters sufficiently
large, all choices of $H$ with $|H|=r=2n^3+1$ and every $0<x\le1$,
\[
 \log\mathbb E_t\exp\!\left\{{1\over m}
            \sum_{e\in H}\log f_{q_e}(x/\sqrt\beta)\right\}
 \le {r x^2\over m}(1/4+\epsilon).                                    \tag{10}
\]
To prove this, take (7) with $\xi$ small compared with $\epsilon$. Partition
$H$ into $m$ colors so that boxes of a single color with their incident faces
are disjoint. Such a coloring exists by a greedy choice since each translated
box meets a bounded number of others, also across periodic identifications
once the periods exceed its diameter. All boxes are contained in one time
strip of fixed width. For a color $S$, apply (8) with $h=x/\sqrt\beta$.
For every fixed box and any $\zeta>0$, the scalar inequality
$\sqrt y\le a+y/(4a)$ with $a>0$ small enough yields
$C_B\sum_{p\subset B}\sqrt{1-w_p}\le\zeta+D\sum_{p\subset B}(1-w_p)$,
with fixed $D=D(B,\zeta)$. Consequently
\[
 \log\mathbb E_t\prod_{e\in S}f_{q_e}(h)
 \le |S|x^2(1/4+\xi/2+\zeta+C_B/\beta)
   +\log\langle\exp(Dx^2 A_I)\rangle_{\beta,t}.
\]
The integral of the modulus bounds the positive spectral expectation.
By (9) the last term is $o(1)n^3 x^2$ as $\beta\to\infty$, uniformly down
to arbitrarily small $x$ with $D,w$ fixed first. For the different colors,
apply scalar Hölder with exponent $m$ to the **same joint spin law**. This
divides the sum of their log bounds by $m$. Since $m$ is fixed and $r\ge n^3$,
first choosing $\xi,\zeta$ small, then $\beta$ sufficiently large, gives (10).

### From orbital moments to the electric Casimir

**PROVED.** Uniformly for all $\beta\ge1$ and $q\ge0$, at
$h=1/\sqrt\beta$ we have $f_q(h)\ge e^{qh/2}/4$, since among the $q+1$ weights at least a quarter have $q-2j\ge q/2$.
Also $\beta(\cosh(1/\sqrt\beta)-1)\le\cosh(1)-1$ by the power series.
From (1) and a union bound,
\[
 \Pr_t\{\max_{e\in H} q_e>n\sqrt\beta\}
       \le 4r\exp[\cosh(1)-1-n/2].                                    \tag{11}
\]
This preliminary step handles rare, arbitrarily large spins without
assuming a positive exponential moment of their squares.

For any $\gamma>0$ there is $d_0>0$ such that for
$(q+1)h\le d_0$,
\[
 \log f_q(h)\ge(1-\gamma)q(q+2)h^2/6 .
\]
Indeed $f_q$ is the mean of $\cosh((q-2j)h)$ over $j=0,\ldots,q$.
The mean square of these weights is $q(q+2)/3$, by summing the first two
powers of $j$ (or differentiating the finite geometric series twice).
Thus $f_q\ge1+q(q+2)h^2/6$ and $\log(1+y)\ge(1-\gamma)y$ for small $y\ge0$.

In (10) take $x=d_0/(2n)$, decreasing $d_0$ to at most one. On the complement
of (11) the preceding lower bound applies simultaneously to every link.
Given the $\eta$ of (6), choose $\gamma,\epsilon>0$ such that
\[
       (1-\gamma)(3/2+\eta)/6>1/4+\epsilon .
\]
Markov's inequality applied to (10) then bounds the event in (6) intersected
with that complement by $\exp[-c_\eta r/n^2]$. Adding (11) and absorbing
its polynomial prefactor proves (6). All constants were chosen before the
depth or the tree. The $1/2$ in (7) is sharp for that linear cochain problem.
The argument is one-sided for the Wilson spin distribution.

**CHECKED (author, normalization).** The second derivative of (2) is
$\beta w-\beta^2(1-w^2)/3$. The sinc factor supplies the negative term
in (3). Averaging the squares of the weights $q-2m$, $0\le m\le q$,
gives $q(q+2)/3$. The usual spin Casimir is $j(j+1)=q(q+2)/4$.
The cutoffs in (6) and (12) use $q(q+2)$.

## The other tail and the location of the shell

**PROVED.** On the calibrated rectangles the complementary bound is
\[
 \Pr_t\left\{\sum_{e\in H}q_e(q_e+2)<(3/2-\eta)\beta r\right\}
              \le C_\eta e^{-c_\eta r}.                                \tag{12}
\]
Together (6) and (12) locate the electric Casimir per chord in an
arbitrarily thin fixed neighborhood of $3\beta/2$. The lower-tail argument
uses real heat evolution of a temporal plaquette. We include the pressure
estimate it needs, with credit to the earlier ordinary-torus calculation.

**PROVED (one-link heat comparison).** Normalize the Laplacian $\Delta$ of
the unit quaternion sphere so its eigenvalue on spin $q/2$ is $-q(q+2)$.
Indeed that spin's matrix coefficients are the degree-$q$ spherical
harmonics on $S^3$. In the symmetric-power realization a highest coefficient
is a holomorphic homogeneous polynomial in the two complex first-column
coordinates, hence harmonic. Its left and right translates span the
matrix coefficients and preserve harmonicity. The radial formula for the
four-dimensional Euclidean Laplacian then gives the stated eigenvalue.
For $k_b(w)=e^{-b(1-w)}$ and $s\ge0$,
\[
 e^{s\Delta} k_\beta \le D_s^{-3/2}k_{\alpha_s},\qquad
 D_s=1+(2\beta/3)(1-e^{-3s}),\qquad \alpha_s=\beta e^{-3s}/D_s.        \tag{13}
\]
Writing $a=1-w$, the radial Laplacian gives
$\Delta k_\alpha/k_\alpha=-3\alpha+(3\alpha+2\alpha^2)a-\alpha^2a^2$,
since $\Delta w=-3w$ and $|\nabla w|^2=1-w^2$. Here
$\alpha_s'=-3\alpha_s-2\alpha_s^2$ and
$(\log D_s^{-3/2})'=-3\alpha_s$. Applying $\partial_s-\Delta$ to the
proposed upper bound therefore returns $\alpha_s^2a^2$ times that bound.
Its initial value is $k_\beta$. The maximum principle on the compact sphere
proves both (13) and nonnegativity of the heat-evolved kernel.
This comparison retains the heat normalization factor that contributes to
the lower tail.

**CITED (ordinary pressure input and provenance).** The orientation-pressure
slope and its dissemination to sparse sets were derived in
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve5-astra62.md`, lines 255–282, by the open-box
weak-coupling method credited there to Sourav Chatterjee. What follows
rebuilds the qualitative error needed here for the two aspect ratios of
this question. It applies first to the ordinary periodic trace.

**PROVED (ordinary pressure bound).** Let $V=n^3t$, fix one plaquette
orientation $o$ and let $p(d)$ be $V^{-1}\log Z_{\rm per}$ with all couplings
of that orientation changed to $(1-d)\beta$, using shifted Wilson weights.
As $\beta\to\infty$ with $\min(n,t)/(\log\beta)^3\to\infty$, uniformly for
$|d|\le1/4$ (allowing an increase for the pressure calculation),
\[
                         p(d)-p(0)\le \tfrac34 d+Cd^2+o(1).             \tag{14}
\]
Here are details controlling boundary conditions and the order of limits.
Tile by disjoint open boxes of $b=\lceil(\log\beta)^2\rceil$ sites per
side, with leftover fraction $O(b/\min(n,t))$. On each box fix a comb tree
to the identity by integrating its vertex frames based at one root and writing
every other edge in those frames. The Jacobian is
one by successive left and right Haar translations. This works for
disjoint trees in the full torus, including the joining links.

Let $D$ be the real scalar plaquette curl on the chord variables of an open
box. The ordered coordinate paths from its root give a comb tree.
An added edge and the two root paths bound a word contractible by at most
$C b^2$ square moves (interchange adjacent coordinate steps to sort the
path, then cancel inverse steps). Consequently each chord angle in
operator distance to $I$ is at most $C b^2(\sum_p a_p)^{1/2}$ by the same
telescoping argument as in (8). The additive version applied to real
cochains gives $\|y\|_2\le C b^4\|Dy\|_2$, since there are $O(b^4)$
chords. The upper bound $\|D\|\le C$ follows from bounded incidence.
These estimates continue to hold on setting any subset of boundary
chords to zero.

In the chart $U_e=\exp(i y_e\cdot\sigma)$, with Pauli matrices $\sigma$
and $\max|y_e|\le b^{-20}$, the difference between $U_p-I$ and
$i(Dy)_p\cdot\sigma$ has norm at most
$C b^{-20}\sum_{e\in p}|y_e|$ by the exponential product series.
Its square-summed norm is at most $Cb^{-16}\|Dy\|_2$.
Thus the action is the Gaussian quadratic action
$\frac\beta2\sum_p(1-d\,{\bf1}_{o}(p))|(Dy)_p|^2$ up to a relative
$O(b^{-16})$, uniformly in $d$. Here exactly
$a_p=\|U_p-I\|_{\rm op}^2/2$. Haar density is a constant times
$1+O(b^{-40})$ per free link by the radial volume element. Outside
the chart the Wilson integral is at most $\exp(-c\beta b^{-44})$
by the tree bound. The unrestricted Gaussian integral, with the tangent
Haar constants, is at least $\exp(-Cb^4\log\beta)$, by the upper bound on
$D$. Its mass outside the chart is a relative $O(b^4e^{-c\beta b^{-48}})$
by the covariance bound $C b^8/\beta$ for each color coordinate.
These estimates hold with any prescribed boundary chords pinned to the
identity. Rescaling the Gaussian precision by $1+O(b^{-16})$ changes its
logarithm by $O(b^4b^{-16})$. They prove an $o(1)$ error per site.

For the tiling upper bound drop all plaquettes outside the open boxes.
For a lower bound restrict joining links, links in the leftovers, and
tangent boundary chords of the boxes to radius $\beta^{-1}$, keeping fixed
tree values. These are $O(V/b+Vb/\min(n,t))$ links. Every external
plaquette now has deficit $O(\beta^{-2})$ since any one of its edges internal
to a box lies in its boundary. Replacing the restricted tangents by the
identity inside the box integrands costs at most a constant in the action
per incident face by Lipschitz continuity of the half trace. The log Haar
cost is $O((V/b+Vb/\min(n,t))\log\beta)$. In the Gaussian integral pinning
$O(b^3)$ boundary chords per box changes its logarithm by $O(b^3\log\beta)$, since
the Schur complement on the removed coordinates has spectrum between
$c b^{-8}$ and $C$ by minimizing the quadratic form in the other coordinates.
The Gaussian pressure per site is $O(\log\beta)$ in absolute value, so the
leftover volume has vanishing error per site as well. It follows that $p(d)$
differs by $o(1)$ from the per-site log of the unconstrained open-box
Gaussian, uniformly for the stated $d$.

The scalar matrix $J=(D^*D)^{-1/2}D^*{\bf1}_oD(D^*D)^{-1/2}$ lies between
zero and one. Its trace equals one sixth of $m_b=4(b-1)b^3-b^4+1$, the
number of scalar chords. In fact $D(D^*D)^{-1}D^*$ projects onto the
curl image, which is independent of the tree by subtracting a gradient.
The open cube permutes its six orientations. Each therefore carries an
equal share of the trace. The three colors give the per-site Gaussian log
difference $-\frac{3}{2b^4}\log\det(I-dJ)$. Expanding $-\log(1-y)=y+O(y^2)$
on $[-1/4,1/4]$ and using $m_b/b^4\to3$ proves (14), with the same
two-sided error in the linear approximation.

**PROVED (use on one neutral interface).** For a subset $S$ of faces of
orientation $o$, the ordinary log moment of $d\beta\sum_{p\in S}a_p$
is at most $|S|[p(d)-p(0)]$. Here is the dissemination argument.
Use any coordinate direction as time. When $o$ contains that direction,
the pattern changes only slice-dependent electric convolutions and each
step has form $W C_i W\ge0$. Otherwise only slice potentials change and
one may use $C^{1/2}W_i^2C^{1/2}\ge0$ under the trace. Work on the
gauge-invariant space. With $N$ layers, trace Hölder bounds the patterned
partition function by the geometric mean of the $N$ partition functions
in which a single layer's pattern is repeated. For clarity, the Hölder
inequality follows by applying the norm on each exterior power to obtain
$\prod_{i\le k}s_i(\prod_j A_j)\le\prod_{i\le k}\prod_j s_i(A_j)$ for
decreasing singular values. Divide by $v^k$, maximize over $k$ including
zero, and take logs. Integration over $v>0$, using
$\int_0^y\log(y/v)\,dv=y$, bounds the sum of product-operator singular
values by $\sum_i\prod_j s_i(A_j)$. Scalar Hölder finishes the proof,
by finite-rank approximation for Schatten factors. Repeat the dissemination
in the four directions. Previously repeated directions stay constant and
the proportion of tilted faces stays the same on average. The resulting
constant patterns have tilted fraction $|S|/V$, which gives the claimed
bound after subtraction of the ordinary pressure.

Measure the electric Casimir on the chord set $H$ on one interface, and put
$K_H=\sum_{e\in H}q_e(q_e+2)$. In the trace its Laplace multiplier
$e^{-sK_H}$ changes just the indicated temporal kernels to $e^{s\Delta}k_\beta$.
Apply (13) pointwise in the positive centre-seam sum. The resulting tilted
neutral partition function is at most the ordinary tilted partition function.
On this single interface the former is the trace of $P_0 T' T^{t-1}$, with $T'$ the
positive step with lower temporal couplings. All centre projectors commute
with the two positive factors. The complementary-sector trace is nonnegative
by taking the trace of their positive sandwich. Also $Z_t\ge Z_{\rm per}/8$
from the positive eight-term representation. Write $H_o$ for the three
temporal orientations, and $d=1-\alpha_s/\beta$. Scalar Hölder with
exponent three and the dissemination bound imply, for $3d\le1/4$,
\[
 {1\over r}\log\mathbb E_t e^{-sK_H}
 \le {\log8\over r}-\tfrac32\log D_s+
     \sum_o {|H_o|\over3r}\,[p_o(3d)-p_o(0)].                           \tag{15}
\]
In particular the neutral projection has cost at most $\log8/r$ in this
estimate. Take $s=\tau/\beta$ with fixed sufficiently small $\tau>0$.
Then $D_s\to1+2\tau$ and $d\to 2\tau/(1+2\tau)$. By (14) the right side
of (15) is at most $-(3/2)\tau+O(\tau^2)+o(1)$. Choose $\tau$ small first
relative to $\eta$, then take the calibrated depth large. Exponential
Markov proves (12). The proof works for any fixed aspect ratio and
$\min(n,t)/(\log\beta)^3\to\infty$.

**PROVED (implication for a small-spin truncation).** A one-step electric
space supported on $K_H<(3/2-\eta)\beta r$ captures at most
$C_\eta e^{-c_\eta r}$ of the neutral thermal weight. In particular a cap
$q_e=o(\sqrt\beta)$ on every chord has this defect. This is an obstruction
to approximating the short *trace* by that subspace. It puts no restriction
on whether the thermal state is nearly a single coherent vector spread
over many electric configurations.


**CHECKED (author, a separate calculation of the shell centre).** For a
homogeneous change of one temporal orientation the neutral pressure differs
from the ordinary one by at most $\log8/V$, also for small negative $d$.
Indeed the transfer is positive and centre-invariant, and its neutral trace
contains the identity twist with coefficient $1/8$. Convexity of the neutral
log partition function and the two secants at fixed $\pm d$ in (14), first
sending the cutoff to infinity and then $d\downarrow0$, give
$\beta\langle a_p\rangle_{\rm neu}\to3/4$. Faces of the same orientation
have equal mean by translation (a seam may be moved by a centre change of
link variables). A tilt of just one temporal face is bounded by eight
times its ordinary partition ratio as in (15). Dissemination and (14)
therefore bound $\langle e^{d\beta a_p}\rangle_{\rm neu}$ for a fixed small
$d>0$. In particular $\langle a_p^2\rangle_{\rm neu}=O(\beta^{-2})$.
Substitution in (3) gives independently of the two tail estimates
\[
 \frac{\mathbb E_t q_e(q_e+2)}{\beta}
 =3(1-\langle a_p\rangle)-2\beta\langle a_p\rangle+
    \beta\langle a_p^2\rangle\longrightarrow 3/2 .                     \tag{16}
\]
This checks the centre of the shell. The pressure comparison is shared with the lower-tail proof.

## What the shell pays for in the requested ratio

**PROVED.** Fix $0<\eta<3/2$ and take $Q$ to be the joint electric-label
projection
\[
       (3/2-\eta)\beta r\le K_H\le(3/2+\eta)\beta r .
\]
Let $G=QFQ$ on its range, $\widehat Z_t=\operatorname{Tr}G^t$ and
$\widehat P=\widehat Z_{2u}/\widehat Z_u^2$. The same **one-step** matrix
$G$ is used at both times. Its dimension is at most
\[
                         [C_\eta(1+\sqrt\beta)^3]^r .                  \tag{17}
\]
In fact after fixing the spatial tree, gauge-invariant functions are functions
of the $r$ chord holonomies invariant under simultaneous conjugation at the
root. For fixed tree links each chord is changed by left and right
translations, preserving its Peter–Weyl degree. Haar on the chords is
product, as follows by integration conditionally on the tree links.
Ignoring residual conjugation and centre constraints bounds the dimension
by the sum of $\prod_{e\in H}(q_e+1)^2$ over the allowed chord labels.
Exponential weighting of the upper cutoff at parameter $1/\beta$ bounds
this sum by
\[
 e^{(3/2+\eta)r}
  \left[\sum_{q\ge0}(q+1)^2 e^{-q(q+2)/\beta}\right]^r .
\]
For $\beta\ge1$ the summand is at most $C\beta e^{-q^2/(2\beta)}$ and
the decreasing Gaussian sum is at most $1+C\sqrt\beta$ by integration.
This proves (17). In a spin-network basis of the range, $G_{ab}=
\sqrt{c_a c_b}\langle a,W^2b\rangle$, where $c_a,c_b$ are the product
electric multipliers. This requires spatial Wilson integrals only. The
dimension bound can still be exponential in spatial volume.

**PROVED (trace comparison without a commutation assumption).** Put
$\delta_t=\operatorname{Tr}((I-Q)F^t)/Z_t$. Equations (6) and (12) give
$\delta_t\le C_\eta e^{-c_\eta n}$ for $t=u,2u$ at all sufficiently late
calibrated depths. For every such $t$,
\[
                    (1-\delta_t)^t Z_t\le\widehat Z_t\le Z_t .          \tag{18}
\]
Indeed $B=F^{1/2}QF^{1/2}$ has the same nonzero eigenvalues as $QFQ$,
and $0\le B\le F$. Ordered eigenvalues give the upper bound. For the other
direction, cyclicity gives
$\operatorname{Tr}(B F^{t-1})=(1-\delta_t)Z_t$. Trace Hölder as in (9)
bounds it by $\widehat Z_t^{1/t} Z_t^{1-1/t}$. This prices projection at
*every step* even though $F$ mixes the measured labels. Also, for the
low-only projection in (12), $\operatorname{Tr}[(Q_{\rm low}FQ_{\rm low})^t]
\le\operatorname{Tr}(Q_{\rm low}F^t)$. In its eigenbasis apply scalar Jensen to
$\langle v,Fv\rangle^t\le\langle v,F^t v\rangle$. Its repeated-step trace
therefore also misses almost all of the true trace.

**PROVED (exact budget).** At $\beta=\beta_k$, $n=\ell L^k$,
$u=n/512$, equations (18) give
\[
 (1-\delta_u)^{2u}\widehat P\ \le\ P(\Gamma,k,u)\
       \le (1-\delta_{2u})^{-2u}\widehat P .                            \tag{19}
\]
Thus the error in log purity from both discarded tails is at most
$-2u\log(1-\max(\delta_u,\delta_{2u}))=O_\eta(n e^{-c_\eta n})$.
At any eligible late cube, $\widehat P\ge3/4$ and
$2u\delta_u\le47/1875$ suffice for the exact $457/625$ threshold, since
Bernoulli's inequality gives $P\ge(1-2u\delta_u)(3/4)$ and
$(1-47/1875)(3/4)=457/625$. More generally any fixed positive margin above
$457/625$ in the shell suffices at late depth. Conversely passing at a
given cube forces $\widehat P\ge(457/625)(1-\delta_{2u})^{2u}$.
These two bounds leave a vanishing interval at equality.

**PROVED (quantifiers).** For the release data of the fixed-offset theorem
$\beta_k/(k\log L)\to11/(3\pi^2)$ at the original depths. If infinitely
many positive depths violated a fixed neighborhood of this value, apply
the extraction to that infinite set. It gives a strictly increasing
sequence in the same set with the indicated convergence, a contradiction.
The source for this use of the release is
`.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/PurIo.lean`, lines 389–405 and 416–421.
In particular $\beta_k\to\infty$, $\beta_k=O(\log n)$ on any fixed
positive side, and the growth requirement in (14) holds at both periods.
For every fixed positive $\ell$ divisible by 1024, the estimates above
therefore hold on all sufficiently late cubes in the question, uniformly
over the choice of their spatial tree. The estimate is available, for
example, on $\ell=1024$. Passing on that side is open.

**ARGUED (strength of the remaining premise).** The calculation left by
(19) is a uniform lower bound on the purity of $G$ on one fixed physical
side along infinitely many original depths. It concerns eigenvalues
*within* the typical electric shell. Up to the explicit vanishing slack,
it is as strong as the original purity target. Equation (19) gives no
selection at exact equality. In an orthonormal family of electric-label vectors in the shell, the equal
superposition and the uniform mixture give identical label probabilities.
Their purities are one and the reciprocal of the family size, respectively. The shell result
pays for both omitted tails but supplies no positive infrared purity
margin. The physical conclusion supplied by the indicated Offset theorem
concerns the fixed scalar observable. Extending a gap to a generating
local field algebra with the full Euclidean axioms remains a separate
obligation.

## Which off-diagonal matrix elements can supply the threshold

**PROVED.** Write $\rho=F^u/Z_u$. Let $Q_\alpha$ project onto the joint
chord labels $\alpha=(q_e:e\in H)$ and $p_\alpha=\operatorname{Tr}(Q_\alpha\rho)$.
For each fixed $0<\epsilon<1$ there are $d_\epsilon,c_\epsilon>0$ such
that, on all sufficiently late cubes,
\[
 \sum_{\substack{\alpha,\gamma:\;
       \#\{e:|\alpha_e-\gamma_e|\le d_\epsilon\sqrt\beta\}\ge\epsilon r}}
     \|Q_\alpha\rho Q_\gamma\|_{\rm HS}^2
                 \le \exp(-c_\epsilon n^3).                            \tag{20}
\]
For width $\beta^{1/4}$ the bound improves to $\exp(-c_\epsilon n^3\log\beta)$.
In particular even exact treatment of all terms between configurations
differing on only $o(r)$ chords captures a vanishing absolute part of purity.
The proof uses the actual probability of electric labels, including the
neutral projection.

**Proof.** On one marked temporal plaquette the insertion of label $q$
replaces $k_\beta$ by $(q+1)c_q\chi_q$, with $c_q$ the Haar convolution
eigenvalue and $\chi_q$ the spin-$q/2$ character. This follows by
projecting the central kernel onto the degree-$q$ Peter–Weyl space. Its
pointwise modulus is bounded uniformly in $q$ by
\[
       (q+1)^2c_q\le {4\over\pi\sqrt{e\beta}} .                         \tag{21}
\]
Indeed with $l=q+1$ the left side is
$(2l/\pi)\int_0^\pi k_\beta(\cos\theta)\sin\theta\sin(l\theta)\,d\theta$
by the character and Haar formulas. Integration by parts bounds it by
$2/\pi$ times the total variation of $k_\beta(\cos\theta)\sin\theta$.
This nonnegative function vanishes at both endpoints and has a single
maximum because its derivative has the sign of $\cos\theta-\beta\sin^2\theta$.
That expression decreases to a negative value on $[0,\pi/2]$ and is
negative thereafter. The maximum is at most $1/\sqrt{e\beta}$ since
$\sin^2\theta\le2(1-\cos\theta)$. This proves (21).

Associate to each marked temporal face an elementary three-cube containing
it, using one additional spatial direction. For a subset $S$ with
face-disjoint associated cubes, completely delete the temporal factors on
$S$. The ratio of the resulting positive neutral integral to $Z_u$ is at
most $\exp(Cn^3)$ uniformly in $S$ at late cutoffs. To see this, choose the
seam outside these cubes. The boundary path of a deleted face can be
pushed across the other five faces of its cube, so its holonomy is a
product of conjugates of their holonomies or inverses. The norm triangle
inequality and Cauchy–Schwarz give
$a_p\le5\sum_{\rm other\ five} a_f$. Thus the retained action on that
cube dominates one sixth of its original action. Lower all couplings to
$\beta/6$ on a fixed-width time strip containing all cubes in its interior.
The resulting positive step-product integral bounds the deletion integral
above, including at the strip boundary by the half-weight convention.
Trace Hölder as in (9) bounds its ratio by
$[Z_u(\beta/6)/Z_u(\beta)]^{w/u}$. The homogeneous pressure difference
per site is bounded at these two couplings by the open-box proof of
(14) at both with the *same* $b=\lceil(\log\beta)^2\rceil$. The Gaussian
precision changes by a scalar $1/6$, giving per-site log difference
$(3m_b/(2b^4))\log6=O(1)$. Both approximation errors tend to zero, and
the neutral and ordinary homogeneous pressures differ by at most
$\log8/(n^3u)$. This proves the uniform deletion bound.

Fix an arbitrary reference label list $\alpha$, including ones of zero
probability. Let $\gamma$ have the true thermal law $p$. On a prescribed
$S$ as above, the probability that $|\alpha_e-\gamma_e|\le y$ for every
$e\in S$ is at most
\[
              e^{C n^3}\,[C(2y+1)/\sqrt\beta]^{|S|}.                   \tag{22}
\]
Insert the indicated sets of labels in the trace. The joint probability is
nonnegative. Before integrating, bound each sum of character kernels in
absolute value by (21) times the number of allowed integer labels. The
remaining positive factors integrate to the deletion integral, with precisely
the same eight-term centre average. This proves (22) without treating the
spins as independent.

The conflict graph for these cubes has bounded degree independently of the
periods (a conflict requires bases within a fixed number of lattice steps).
If at least $\epsilon r$ coordinates agree to width $y$, greedy selection
gives a face-disjoint subset of size at least $c\epsilon r$. Union-bound
over at most $2^r$ choices. In (22), $r=2n^3+1$, so a sufficiently small
fixed $d_\epsilon>0$ gives an upper bound $e^{-c_\epsilon n^3}$ for
$y=d_\epsilon\sqrt\beta$. For $y=\beta^{1/4}$, the negative term in the
logarithm is of order $r\log\beta$. Both probability bounds hold uniformly
in $\alpha$.

Finally, factor the block as $(Q_\alpha\rho^{1/2})(\rho^{1/2}Q_\gamma)$
and bound its Hilbert–Schmidt norm by the product of the two Hilbert–Schmidt
norms. This gives $\|Q_\alpha\rho Q_\gamma\|_{\rm HS}^2\le p_\alpha p_\gamma$.
Averaging the last probability bound over $\alpha$ gives (20).

**PROVED (the residual on the original Wilson state).** Let $X$ be the sum
of the squared Hilbert–Schmidt norms in (20) over the *complementary*
pairs, with both labels in the shell of (6), (12). Then
\[
                 0\le P-X\le 2P\,\delta_{2u}+e^{-c_\epsilon n^3}.       \tag{23}
\]
Indeed all blocks are orthogonal in Hilbert–Schmidt space. The total
squared norm with the first label outside the shell is
$\operatorname{Tr}((I-Q)\rho^2)=P\delta_{2u}$, and the second label gives the same bound. Add (20). Thus a passing cube must carry at least
$457/625-2\delta_{2u}-e^{-c_\epsilon n^3}$ on pairs of typical configurations
that differ by more than $d_\epsilon\sqrt\beta$ on more than
$(1-\epsilon)r$ chords. A lower bound $X\ge457/625$ suffices. This isolates
the unsupplied estimate with an absolute error tending to zero. Existence
of an infinite passing set remains open.

## Prior results and checks

**CITED.** The one-interface formula for specified spin labels is in
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-hs-max.md`, lines 98–119. The per-link polynomial
compression and its exponential dimension issue are in
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve10-astra62.md`, lines 125–156. The earlier
ordinary pressure calculation is cited at (14). The parity min-entropy and
the small contribution of blocks with identical local parities are in
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve4-astra62.md`, lines 236–245 and 255–263.
For complex rotations in a different model see McBryan and Spencer,
*On the decay of correlations in SO(n)-symmetric ferromagnets*, pp. 299–302.
[Original paper](https://haltasaki.github.io/OL/ATSP/pdf/ATSP_2DXY_4.pdf)

**CHECKED (author, novelty against the pinned lane).** The earlier parity
argument already shows a loss from suppressing off-diagonal blocks. Equation
(20) permits different parities and spin differences of order $\sqrt\beta$
at its matched coordinates. The estimate prices *all* pairs matching on
even a chosen positive fraction of the chords. Equations (6) and (12)
also specify the typical normalized quadratic Casimir, with both tails
under the original neutral law. Targeted searches in the pinned record for
electric Casimir concentration, spin cutoffs, heat supersolutions,
dephasing, and electric min-entropy led to the sources above. This is a
comparison with those statements, without a claim of publication priority.

**CHECKED (Lean 4.36.0 kernel on the Mini).** The exact statements are in
`.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-opencrux/SpinBudget.lean`, lines 9–61.
The job used one Lean thread with a 4000 MB limit. `memory_pressure`
reported 68 percent free before launch. The first compilation rejected
the unavailable name `Nat.choose`. The successful source uses the direct
four-coordinate pair count. The successful `#print axioms` output is reproduced verbatim.

```text
'Row2203.geometry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2203.planarResiduals' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2203.quadraticCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2203.fourDimensionalProjection' does not depend on any axioms
'Row2203.purityAllowance' does not depend on any axioms
```

**CHECKED (scope).** The kernel checks cover the finite tree, its residuals
and quadratic cost, the dimension count, and the rational purity allowance.
The concentration bounds, the Wilson comparison and the off-diagonal estimate
are written proofs by the author. No independent review or simulation was
performed. The cited continuum consumer was inspected at the pinned revision.

RESULT: PROVED that at both periods of the actual calibrated neutral Wilson measure the total chord Casimir concentrates at $(3/2)\beta_k(2n^3+1)$, and pairs of spin configurations within $d_\epsilon\sqrt{\beta_k}$ on at least $\epsilon(2n^3+1)$ chords contribute at most $e^{-c_\epsilon n^3}$ to purity. Equations (19) and (23) give the exact margins. The $457/625$ lower bound and the infinite passing set remain open. The first unproved step is an order-one lower bound on the squared off-diagonal blocks between widely separated configurations in the retained shell on one fixed physical cube along infinitely many original depths.
