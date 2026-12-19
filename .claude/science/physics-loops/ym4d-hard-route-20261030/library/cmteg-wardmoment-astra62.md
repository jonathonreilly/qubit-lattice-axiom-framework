# A reflected traceless-stress matrix element on a scalar Wilson witness

FINISH row 2232. Source revision `5224b5a440a6cd9fc10135394ad0992566808dd9`.
The repository-relative base for lane sources is
`.claude/science/physics-loops/ym4d-hard-route-20261030/`.

**CHECKED (row author).** The working revision matches the brief. The object
under study is one volume-first scalar witness, with its own states, spacings
and couplings. Any extraction below must retain that witness.

**PROVED.** The scalar probe in the reflected Gram pair survives and has
a nonzero response when one of its lobes is translated. A matched Ward
identity would equate this response to the stress flux through a surface
enclosing that lobe, including its off-diagonal components. **ARGUED (open).** On these states
the physical normalization and the reflected norm of the diagonal
stress insertion still require an independent estimate.

## Which state and which reflection

**CITED.** Choose the witness constructed in the proof of the fixed-observable
theorem. Write $M_n$ for its limiting **centred moment**, and $C_n$ for its
limiting cumulant. Thus $M_2=C_2$. We keep
$a_j=L^{-K_j}$, $\beta_j=\operatorname{betaAt}(L,M,K_j,g_0)$, and the
measure $\nu_j$ obtained by taking a volume limit at that cutoff. The proof
chooses its states before extracting its convergent scalar subsequence. We
will use an internal scalar short-distance estimate on this particular
witness. [lean/gapchain/GapChain/Stage0.lean, lines 150–151 and 296–329](../lean/gapchain/GapChain/Stage0.lean#L296-L329),
[release, FixedObservableContinuum.lean, lines 18–52 and 130–145](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/FixedObservableContinuum.lean#L130-L145),
[ContinuumLimit.lean, lines 153–177 and 198–202](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/ContinuumLimit.lean#L153-L202).

**CITED.** For an $SU(2)$ plaquette holonomy put
$E_p=1-\operatorname{Re}\operatorname{tr}(U_p)/2$.
The centred scalar is $S_j(f)=\sum_p f(x_p)E_p-\nu_j(\sum_p f(x_p)E_p)$.
The tests are real and the barycentre weights enter the sum directly.
The candidate $D_j(h)=\sum_p d_p h(x_p)E_p$ uses the same barycentres,
with $d_{13}=d_{14}=1$, $d_{23}=d_{24}=-1$ and $d_{12}=d_{34}=0$.
Direction 4 is time.
The pullback by $r_j(\mathbf{x},t)=(\mathbf{x},-a_j-t)$ sends either a spatial
or a time–space face energy to the energy of its reflected face. Reversing
the temporal plaquette orientation preserves its real trace. Write
$\Theta_j$ for this antilinear reflection and $r_0(\mathbf{x},t)=(\mathbf{x},-t)$. The states inherit the spatial axis exchange $\sigma=(12)$ from
the periodic measures, and have link reflection positivity. In particular
$D_j(h)$ has zero mean when $h\circ\sigma=h$.
[Release, GaugeFieldsAndStates.lean, lines 44–62, 87–89 and 338–347](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/InfiniteLattice/GaugeFieldsAndStates.lean#L44-L89),
[ConnectedCorrelations.lean, lines 14–17](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/InfiniteLattice/ConnectedCorrelations.lean#L14-L17),
[lean/gapchain/GapChain/Stage2.lean, lines 51–67](../lean/gapchain/GapChain/Stage2.lean#L51-L67),
[library/cmte-stressword-opus.md, lines 36–52](cmte-stressword-opus.md#L36-L52).

**PROVED (uniform scalar bound on separated compact sets).** For pairwise
disjoint fixed compact sets $B_1,\ldots,B_n$, let $X_i$ be the real
Banach space of $C^1(\mathbb R^4)$ functions supported in $B_i$, with
$p_1(f)=\|f\|_\infty+\|\nabla f\|_\infty$. It is closed in the bounded
$C^1$ norm. On their product set

$$
 A_j(f_1,\ldots,f_n)=\nu_j\!\left(\prod_i S_j(f_i)\right).
$$

At fixed $j$ this is a continuous multilinear form since only finitely
many bounded face energies occur in each slot. The witness gives convergence
at **every** tuple in the product of these Banach spaces, hence pointwise
boundedness. Apply uniform boundedness in the last slot with the other
arguments fixed. Enlarge the family to include all unit last arguments and
apply uniform boundedness in the preceding slot. Induction gives

$$
 \sup_j |A_j(f_1,\ldots,f_n)|\le C(B_1,\ldots,B_n)\prod_i p_1(f_i).
 \tag{1}
$$

This also proves convergence to $M_n(f_1,\ldots,f_n)$ for tests depending
on $j$ that converge in their respective $X_i$. Subtract the fixed
tuple one slot at a time and use (1). In particular $f\circ r_j\to f\circ r_0$ in $C^1$ for smooth compact $f$. Fixed slightly larger
separated compact sets accommodate all sufficiently late supports.
[Release, FixedObservableContinuum.lean, lines 33–40](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/FixedObservableContinuum.lean#L33-L40),
[FunctionalsOnSeparatedTuples.lean, lines 9–12](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/Continuum/FunctionalsOnSeparatedTuples.lean#L9-L12),
[PointsAndSeparatedTuples.lean, lines 37–40 and 60–62](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/TestSpaces/PointsAndSeparatedTuples.lean#L37-L62).

## A scalar Gram vector and a nonzero one-insertion translation

**PROVED (choice of tests).** Use physical length units in which the centre
of the stress test has time one. Let $\rho$ be the unit-integral radial
bump proportional to $\exp[-1/(1-|x|^2)]$ for $|x|<1$, zero outside.
Fix, once and for all,

$$
                       h(x)=\rho(8(x-e_4)).
$$

Its time support is in $[7/8,9/8]$, and it is even in each spatial
coordinate and invariant under $\sigma$. The time faces extend at most
$a_j/2$ from their barycentres. These faces and their reflected partners
are strictly on opposite sides for all fine meshes.

For the scalar probes first use unscaled coordinates. Take
$0<\epsilon<1/16$, put $b=(\epsilon/8)^{-4}\rho(8\,\cdot/\epsilon)$,
and write $b_y(x)=b(x-y)$. For the four spatial vectors
$z\in\{\pm e_1,\pm e_2\}$ set

$$
  p_z=b_{z+\epsilon e_4},\quad q_*=b_{3\epsilon e_4},
  \qquad P_*=\sum_z c_z p_z,\qquad
  c_{\pm e_1}=1,\quad c_{\pm e_2}=-1 .
$$

Use $f^{[m]}(x)=f(2^m x)$, $\lambda=2^{-m}$. The two positive-time
scalar tests will be $P=P_*^{[m]},\ q=q_*^{[m]}$. The choice of small
$\epsilon$ and then one finite $m$ is justified below, independently
of the stress and of $j$. Put $Y_j=S_j(P)S_j(q)$. Both the two
positive-time bands and their two reflected bands are pairwise disjoint
for all fine meshes. Each spatial sign flip fixes $Y_j$, and exchange of
axes 1 and 2 negates it. The three axis choices for the pair of opposite
lobes permute under the spatial cubic group. Their differences transform
as spatial diagonal traceless components, as does $D_j(h)$. Thus their
pairing is allowed even after the other spatial symmetries are imposed.

**CITED (extra scalar information on this witness).** If $X$ is a fixed
separated tuple, the dyadic short-distance limit of its continuum cumulant
of degree $k=2,4$ is

$$
 \ell_m^k\, C_k(X^{[m]})\longrightarrow F_k(X),\qquad
 \ell_m=\log(2^m)/\mathrm{oneLoopCoeff}.
 \tag{2}
$$

$F_k$ is the release's scalar cyclic integral. This internal statement
can be kept when the existential witnesses are chosen. In the construction,
$Q'$ defines the very $S$ exported after reindexing, and the second
projection of the volume-first clause of the coupling constants gives (2)
for this $S$. The two limits used below are ordered. First establish a
property of the continuum scalar functional using (2), fix the tests, then
apply the witness's $j$-convergence to those tests. No stress observable
occurs in (2). [Release, ConditionsOfTheMainStatement.lean, lines 34–52](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/ConditionsOfTheMainStatement.lean#L34-L52),
[ContinuumLimit.lean, lines 159–177 and 198–202](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/ContinuumLimit.lean#L159-L202),
[LawsOfTheTopStatement.lean, lines 63–72](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/LawsOfTheTopStatement.lean#L63-L72),
[CyclicFormulaOfTheLaw.lean, lines 9–25](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/LawByMomentsOfTheFlow/CyclicFormulaOfTheLaw.lean#L9-L25).

**PROVED (a strictly positive scalar denominator).** At distinct points
the two-point cyclic kernel, including its prefactor, is
$k(x-y)=\kappa |x-y|^{-8}$, $\kappa>0$. Indeed the inversion
$J(u)=I-2uu^{\mathsf T}/|u|^2$ is the orthogonal reflection across
$u^\perp$. At the two ends $J(-u)=J(u)=J(u)^{-1}$. The trace of the
exterior square of their product is the dimension of a nonzero space.
Every cyclic weight in degree two is positive and the identity order
occurs. In degree four the absolute value of the connected cyclic
integrand, apart from the test factors, is bounded by a constant times
the sum over simple cycles of $\prod_{uv\ {\rm edge}}|u-v|^{-4}$.
The product of inversions is orthogonal, so its exterior square has
bounded trace. These facts follow directly from the cited integral.

Write $Q_Y^{[m]}=M_4(P\circ r_0,q\circ r_0,P,q)$ and
$B_\epsilon=\lim_{m\to\infty}\ell_m^4 Q_Y^{[m]}$. This limit exists
by (2) and the centred fourth-moment identity, the fourth cumulant plus
the products of second cumulants over pairings. In the expansion with
lobes $z,w$, take the pairing $(q_*\circ r_0,q_*)$ and
$(p_z\circ r_0,p_z)$ when $z=w$. Both pairs have distances
between $c\epsilon$ and $C\epsilon$ on their supports, where the
constants are independent of $\epsilon$. Each bump has unit integral.
This contribution to $B_\epsilon$ is at least $c_0\epsilon^{-16}$
after summing the positive weights $c_z^2$. For $z\ne w$ only the
pair at spatial position zero can be short. For $z=w$ all other pairings
connect the separated spatial positions. Thus all remaining products of
two pair integrals together have absolute value at most $C_0\epsilon^{-8}$.
In a connected cycle a short edge can only join the two vertices at one
spatial position. A simple cycle visits each vertex once and uses at
most two such edges. All other distances are bounded below independently
of $\epsilon$. Integrating the absolute bound against the unit-mass
bumps gives $C_1\epsilon^{-8}$ for the whole connected part. Consequently

$$
 B_\epsilon\ \ge\ c_0\epsilon^{-16}-(C_0+C_1)\epsilon^{-8}>0
 \tag{3}
$$

for sufficiently small fixed $\epsilon$. This uses separated scalar
moments throughout. [Release, centred moment partition identity, lines
72–84](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/ContinuumLimit.lean#L72-L84).

**PROVED (moving only one scalar insertion has a response).** Displace
the $+e_1$ lobe by $s e_1$ in *physical* coordinates, holding its
three fellow lobes and $q$ fixed. At $s=0$ the scalar derivative is
$R^{[m]}=M_2(-\partial_1 p_{+e_1}^{[m]},q)$, by $C^1$
differentiability of the translated smooth test and (1). Since
$\partial_1 p^{[m]}=\lambda^{-1}(\partial_1p)^{[m]}$, equation (2)
applied to the derivative test gives

$$
 \lim_{m\to\infty}\lambda\ell_m^2 R^{[m]}
   = -A_\epsilon,\qquad
 A_\epsilon=8\kappa\iint p_{+e_1}(x)q_*(y)
                    \frac{x_1-y_1}{|x-y|^{10}}\,dx\,dy>0 .
 \tag{4}
$$

Integration by parts in $x_1$ has zero boundary term, and
$x_1-y_1>0$ on the full product support. Applying (2) directly
to the differentiated test avoids any assumption on derivatives of
the asymptotic error.

Fix an $\epsilon$ satisfying (3), then a single $m\ge1$ large enough
that $Q_Y^{[m]}\ge B_\epsilon/(2\ell_m^4)$ and
$-R^{[m]}\ge A_\epsilon/(2\lambda\ell_m^2)$. All three tests are
now fixed. With $Q_Y=Q_Y^{[m]}$ and $R=R^{[m]}$, (1) and scalar
convergence give on the **original constructed witness**

$$
 \nu_j((\Theta_jY_j)Y_j)\ \longrightarrow\ Q_Y>0,\qquad
 R_j:=\nu_j\!\left(S_j(-\partial_1p_{+e_1}^{[m]})S_j(q)\right)
                 \ \longrightarrow\ R<0 .
 \tag{5}
$$

The first is a centred four-field moment. The second is a differentiated
centred two-field moment. Both are finite. A one-lattice-step difference
quotient in that lobe also gives $R$, since the quotient test tends to
$-\partial_1p_{+e_1}^{[m]}$ in $C^1$ and (1) applies. Translating
all factors by a common lattice vector leaves their moment invariant.

## What the Ward experiment measures

**PROVED (Gram estimate).** For any independently specified real number
$Z_j$ put $H_j=Z_jD_j(h)$,
$Q_j=\nu_j((\Theta_jH_j)H_j)$, and
$b_j=\nu_j((\Theta_jH_j)Y_j)$. Reflection positivity applied to
$uH_j+vY_j$ gives

$$
 0\le Q_j,\qquad
 |b_j|^2\le Q_j\,\nu_j((\Theta_jY_j)Y_j),\qquad
 \liminf_j Q_j\ \ge\ \frac{(\liminf_j |b_j|)^2}{Q_Y}.
 \tag{6}
$$

For late $j$ the denominator is bounded away from zero by (5). The
numerator is a centred stress–scalar–scalar matrix element. Its exchange
parity permits a nonzero value. Equation (5) determines a different
matrix element on the scalar side of a translation identity.

**PROVED (supported variation, conditional on a local Ward identity).**
Use the convention $\partial_\mu\langle T^R_{\mu\nu}(x)\prod O_i(y_i)\rangle =-\sum_i\delta(x-y_i)\partial_{y_i^\nu}\langle\prod O_i(y_i)\rangle$
for scalar probes. Smearing with a compact vector $v$ constant near
each probe, integration by parts gives the stress pairing against
$e_{\mu\nu}(v)=(\partial_\mu v_\nu+\partial_\nu v_\mu)/2$. Its right
side translates the probes by their respective constants. Take
$v^+=e_1\chi$ with $\chi=1$ on a neighbourhood of the physical
$+e_1$ lobe and zero near every other lobe and $q$. Choose its entire
support in positive time. Then

$$
 \sum_\mu\langle T^R_{\mu1}(\partial_\mu\chi)\,Y\rangle=R .
 \tag{7}
$$

On the moved lobe $\nabla\chi=0$, so only the derivative
$-\partial_1p_{+e_1}^{[m]}$ enters the probe integral. Terms involving
the derivative of a centring constant in a two-field covariance multiply
a centred one-point expectation. The unit contact at the moved insertion
is essential. The stress tests on the left are in the collar where
$\chi$ changes, separated from *every* scalar support. Compact support
removes the boundary at infinity. Smoothing a sharp translation window
produces precisely this collar flux. Translating both probes with the
same constant instead gives the simultaneous translation derivative zero.

For an explicit comparison with the requested test, add the compact past
vector $v^-(x)=(x_1,-x_2,0,0)\,h^-(x)$, $h^-=h\circ r_0$.
Its contact against these probes is zero. Symmetry of $T^R$ gives

$$
 0=\langle (T^R_{11}-T^R_{22})(h^-)\,Y\rangle
   +\sum_\mu\left\langle
     \{T^R_{\mu1}(x_1\partial_\mu h^-)
             -T^R_{\mu2}(x_2\partial_\mu h^-)\}\,Y\right\rangle .
 \tag{8}
$$

Thus the variation $v^++v^-$ has the nonzero response $R$.
Its past part contains a boundary contribution with the same exchange
parity as the diagonal insertion. Its time derivative involves $T_{41}$
and $T_{42}$. Spatial derivatives also involve $T_{12},T_{31},T_{32}$
as well as diagonal entries. Axis symmetry does not set this contracted
sum to zero. For example exchange swaps the two terms in braces and
negates $Y$. In (7), even $T_{11}$ includes the trace until a trace
subtraction is matched. A compact time window forces a time derivative
in the strain. Its individual matrix element is undetermined.
Setting $h^-=h\circ r_j$ gives the same separated
geometry on each fine grid. Equations (7)–(8) are conditional consequences
of a matched continuum Ward law. Equation (5) establishes their scalar
input on the witness.

A trace-free calibration experiment is possible with the same contact.
Set $\psi=x_2\chi$ and use $v=(\partial_2\psi,-\partial_1\psi,0,0)$.
This is $e_1$ on the chosen lobe and zero near the other insertions.
It has zero divergence. In its flux the diagonal term is exactly
$(T^R_{11}-T^R_{22})(\partial_{12}\psi)$. The rest is

$$
 T^R_{12}((\partial_{22}-\partial_{11})\psi)
  +\sum_{\alpha=3,4}\{T^R_{\alpha1}(\partial_{\alpha2}\psi)
                      -T^R_{\alpha2}(\partial_{\alpha1}\psi)\}.
$$

This follows by differentiating $v$ in the Ward contraction. It
eliminates the singlet, while leaving the relative normalization of the
diagonal and off-diagonal representations in the experiment. If a
matched lattice flux reproduces (7) up to $o(1)$, the triangle
inequality gives a limit inferior at least $|R|>0$ for the sum of
the absolute values of these traceless flux matrix elements. Its stress
window still surrounds the moved lobe.

There is a geometric obstruction to dropping the extra terms in this
experiment. If a compactly supported $v$ had $e(v)= {\rm diag}(h^-,-h^-,0,0)$ everywhere, its $44$ entry would give
$\partial_4 v_4=0$, hence $v_4=0$. The $i4$ entries would then
give $\partial_4 v_i=0$ for all spatial $i$, hence $v_i=0$.
This contradicts $h\ne0$. Also, if the whole strain were confined to
the reflected band, the future half-space would have $e(v)=0$.
Differentiating the Killing equation there and permuting its three
indices gives $\partial_i\partial_j v_k=0$, so $v$ is affine.
Compact support forces $v=0$ throughout that connected half-space.
It cannot move just the chosen lobe there. This tests the proposed
local-translation argument and leaves open other ways of measuring $b_j$.

**ARGUED (independent normalization still required).** A lattice
implementation of (7) would have to match each translation generator
with coefficient one, the probe contact, and the breaking term of the
discrete local variation. The fixed lattice admits translations
by integer mesh vectors. Identifying the test variation $R_j$ with
an action-variation insertion requires a matching argument. In a
multiplicative diagonal scheme write $Z_j=2\beta_j z_{3,j}$.
The off-diagonal hypercubic representation has its own matching
coefficient. A trace coefficient may also enter (7). Independent
translation windows and probes must determine enough linearly
independent responses to fix all nonredundant coefficients and control
the contact and discretization errors. The flux sum in (7) alone
cannot determine $z_{3,j}$. An identically conserved improvement
$(\partial_\mu\partial_\nu-\delta_{\mu\nu}\Delta)B$ contributes no
translation flux but changes the diagonal test by
$B((\partial_1^2-\partial_2^2)h^-)$. In the usual dimension-four
pure-gauge polynomial basis a scalar improvement of this type would need
a gauge-invariant scalar of dimension two, and a single $SU(2)$
curvature has zero colour trace. Using that classification for the
scaling limit, or fixing any allowed improvement by convention, and
bounding same-symmetry lattice admixtures are matching obligations.
If more than one diagonal operator survives, the Ward identity
normalizes a linear combination, whose norm requires a further
comparison to the stipulated $Z_jD_j$.
[library/cmte-stress-astra62.md, lines 194–206](cmte-stress-astra62.md#L194-L206),
[Del Debbio, Patella and Rago, §6, equations 6.6–6.10](https://arxiv.org/pdf/1306.1173#page=15),
[Giusti and Pepe, equations 26–31, hypercubic representations and normalization conditions](https://arxiv.org/pdf/1503.07042#page=3).

## The interacting source Hessian

**PROVED (relative pressure in the prescribed infinite-volume state).**
In this section $h^-=h\circ r_j$. With $h_p=h(x_p)$ and
$h_p^-=h^-(x_p)$, put

$$
 V_j(s,t)= -\beta_j\sum_p E_p
       \left[\exp\{-2d_p(sh_p+th^-_p)\}-1\right],
 \qquad \mathcal P_j(s,t)=\log\nu_j(\exp V_j(s,t)).
$$

At each cutoff this is a local change of the Wilson action. It is the
limit of the logarithm of the perturbed-to-unperturbed partition function
ratio along the periodic volumes defining $\nu_j$. Indeed its integrand
is a bounded continuous cylinder at each fixed real $s,t$, reading
exactly the specified finite collection of plaquettes on large boxes.
The first and second derivatives of the integrand at zero are also
bounded continuous cylinders. Differentiation under the fixed-state
integral is justified by the finite face count, $0\le E_p\le2$, and a
uniform bound on its derivatives on each compact parameter rectangle at
fixed $j$. The derivatives at zero of the finite-volume ratios
therefore converge to those of the local generating function. This
establishes the volume-first identity without any thermodynamic
derivative of an extensive free energy. [Release, WilsonGibbsMeasure.lean,
lines 17–32](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/Lattice/WilsonGibbsMeasure.lean#L17-L32),
[GaugeFieldsAndStates.lean, lines 338–347](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/InfiniteLattice/GaugeFieldsAndStates.lean#L338-L347).

At zero, $\partial_s V_j=2\beta_j D_j(h)$ and
$\partial_t V_j=2\beta_j D_j(h^-)$. The action contact
$-4\beta_j\sum_p d_p^2 h_p h_p^-E_p$ vanishes termwise by separation.
The log removes the product of means, and spatial exchange already makes
both means zero. Thus, for the multiplicative trial,

$$
 G_j:=\partial_s\partial_t\mathcal P_j(0,0)
  =(2\beta_j)^2\operatorname{Cov}_{\nu_j}(D_j(h^-),D_j(h))\ge0,
 \qquad Q_j=z_{3,j}^{\,2}G_j .
 \tag{9}
$$

The bare factor follows from the inverse metric factors for the diagonal
metric ${\rm diag}(e^{2s},e^{-2s},1,1)$ of unit determinant. It supplies
no value for $z_{3,j}$. [library/cmte-stress-astra62.md, lines 177–196](cmte-stress-astra62.md#L177-L196).

The numerator of (6) can be measured in the same source experiment.
Tilt $\nu_j$ by $\exp V_j(0,t)$ and normalize it to a probability.
Let $C_j(t)$ be the covariance of the two scalar smears at **fixed**
tests $P,q$ in this tilted state. Differentiating both means in the
covariance centres the two probes. Differentiating the probability
subtracts the mean of the score $2\beta_jD_j(h^-)$. Consequently

$$
 b_j=z_{3,j}C'_j(0),\qquad |C'_j(0)|^2\le
 G_j\,\nu_j((\Theta_jY_j)Y_j).
$$

Exchange gives $C_j(-t)=-C_j(t)$ because it changes the sign of
the metric source and of $P$, and fixes $q$. It leaves the slope
undetermined. The derivative $R_j$ in (5) varies a probe with the
law fixed. The derivative $C'_j(0)$ varies the law with the probes
fixed. Equations (7)–(8) identify the missing flux terms in an attempt
to equate these measurements.

**PROVED (a quantitative upper bound in the interacting states).** An
explicit scalar test representing the plane sign is

$$
 w_a(x)=\tfrac12\{\cos(2\pi x_2/a)-\cos(2\pi x_1/a)\},\qquad
 g_a(x)=h(x)w_a(x).
$$

At a face centre the cosine in coordinate $i$ equals
$1-2\mathbf1_{\{i\ {\rm in\ the\ plane}\}}$, since that coordinate
is shifted by $a/2$ precisely in the plane. Thus $w_a(x_p)=d_p$,
$|w_a|\le1$, and $w_a$ commutes with both time mirrors. For the
symmetric $h$ the centred scalar $S_j(g_{a_j})$ equals $D_j(h)$.
For an arbitrary test it represents $D_j(h)-\nu_jD_j(h)$.
The derivative of the carrier gives

$$
 p_1(h w_a)\le p_1(h)+c\,a^{-1}\|h\|_\infty .
 \tag{10}
$$

Inserting (10) in (1) yields, on separated compact supports and with
$I$ the scalar slots and $J$ the centred stress slots, the
following bound, for $D_j^\circ(f)=D_j(f)-\nu_jD_j(f)$.

$$
 \left|\nu_j\!\left(\prod_{i\in I} S_j(f_i)
       \prod_{k\in J}Z_jD_j^\circ(h_k)\right)\right|
 \le C(B_1,\ldots,B_n)\prod_{i\in I}p_1(f_i)
 \prod_{k\in J}|Z_j|\,[p_1(h_k)+c\,a_j^{-1}\|h_k\|_\infty].
 \tag{11}
$$

In particular, with $C_h<\infty$ independent of $j$,

$$
             0\le G_j\le C_h(2\beta_j)^2(1+a_j^{-1})^2 .
 \tag{12}
$$

This improves the absolute face-count bound of order
$\beta_j^2 a_j^{-8}$ for the bare metric Hessian. It still grows
with the cutoff. It was obtained directly for the interacting measures.
[ym4d-stressword/R2221/StressWord.lean, lines 88–107](../ym4d-stressword/R2221/StressWord.lean#L88-L107),
[ym4d-stressword/R2221/Bridge.lean, lines 86–101](../ym4d-stressword/R2221/Bridge.lean#L86-L101).

There is an unavoidable cost for this use of a scalar test. In a ball
where $h\ge c_*>0$, take 13 and 23 faces based at the same vertex
for each fine mesh. Their centres are distance $a/\sqrt2$ apart,
and the prescribed values have opposite signs and magnitude at least
$c_*$. Any interpolant **of these coefficients** has Lipschitz
constant at least $2c_* /(a/\sqrt2)$. In particular the uniform
scalar bound (1) applied by interpolation cannot supply the desired
upper bound. Faster decay of the actual signed covariance remains
possible. The release's local cumulant estimate
also uses a Lipschitz norm. Its quadratic curvature-response input
measures the slope **between** different plane orientations at their
barycentres. Giving it the smooth slope of $h$ would miss these
nearby opposite signs. [Release, ObservablesAndTestNorms.lean, lines
22–34](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/Lattice/ObservablesAndTestNorms.lean#L22-L34),
[TopStatementDefs.lean, lines 92–112](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TopStatementDefs.lean#L92-L112),
[WeightsOfAnExpansion.lean, lines 18–30](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ResponseInTheExpansion/WeightsOfAnExpansion.lean#L18-L30),
[TheResponseIsAQuadraticFormOfTheCurvature.lean, lines 27–35](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ResponseInTheExpansion/TheResponseIsAQuadraticFormOfTheCurvature.lean#L27-L35).

**ARGUED (remaining pressure estimate).** For example, if independently
matched $z_{3,j}$ give a common holomorphic bidisk of radius $r$
on which the connected relative pressure

$$
 \mathcal P_j(z_{3,j}s,z_{3,j}t)
    -\mathcal P_j(z_{3,j}s,0)-\mathcal P_j(0,z_{3,j}t)
$$

is uniformly bounded by $B$, two applications of Cauchy's formula
give $Q_j\le B/r^2$. The local cylinder argument supplies analyticity
near zero at each $j$, with bounds and a neighbourhood that can depend on $j$.
I obtained neither this uniform estimate nor a positive lower estimate
for the mixed derivative. The separated Gaussian tensor comparison
would need a bound on its interacting error on these same states.
[library/cmte-stress-astra62.md, lines 229–254](cmte-stress-astra62.md#L229-L254).

## Compactness for one stress insertion

**PROVED (one reflected stress against arbitrary separated scalar words).**
Let $W_j=\prod_{i=1}^k S_j(f_i)$ with $f_i$ in fixed, pairwise
separated positive-time compact sets, bounded away from zero time. Apply
(1) to the $2k$ scalar slots in its reflected norm and use Cauchy–Schwarz
in the reflected form. For the **unmodified** $H_j=Z_jD_j(h)$,

$$
 \big|\nu_j((\Theta_j H_j)W_j)\big|
      \le C_{B_1,\ldots,B_k}\sqrt{Q_j}\prod_i p_1(f_i).
 \tag{13}
$$

This estimate is uniform except for the single unknown norm. If
$\sup_j Q_j<\infty$ on a refinement, (13) gives a cutoff-uniform
seminorm bound for this mixed class, with no further bound on a
stress–scalar cumulant. One can extract all these matrix elements for
this fixed $h$ together. For each choice of supports the $C^1$
spaces are separable (embed the functions and their first derivatives
in a finite product of continuous-function spaces on a compact box).
Use dense countable tuples, diagonal extraction and (13). Countably
many finite unions of boxes with rational endpoints suffice to enclose
arbitrary separated supports with a margin, and the degrees are countable.
The scalar limits and (5) persist.

For this conditional conclusion the mirror shift in the mixed matrix
element also costs $o(1)$. Lattice translation invariance moves the
one-step difference between $r_j$ and $r_0$ onto *all the scalar
slots*. Each shifted scalar test then differs in $C^1$ by $o(1)$,
and telescoping (13) proves the assertion. A uniform bilinear test
bound would handle the mirror for two varying stress tests. For the
single fixed $h$ there is also a weaker sufficient condition.

**PROVED (one-step mirror error).** Suppose on a refinement that
$Q_j$ is bounded and $a_j\log(1+|Z_j|)\to0$. Then

$$
 \nu_j\!\left(Z_jD_j(h\circ r_0)H_j\right)-Q_j\longrightarrow0 .
 \tag{14}
$$

Here the site mirror $r_0$ exists at each spacing. Write $\tau_s$ for
forward translation of the support by a lattice time $s$. Suppress $j$
and let $N=\lfloor1/(4a)\rfloor$, $B=\tau_{-Na}H$. The stated support
of $h$ leaves $B$ strictly in positive time for all sufficiently fine
meshes, including the half-face margins. Put
$u_n=\nu((\Theta_0 B)\tau_{na}B)$, where $\Theta_0$ is the site
reflection. For $n=2k$, $u_n$ is the site-reflected squared norm of
$\tau_{ka}B$. For $n=2k+1$ it is the link-reflected squared norm of
the same vector, by a common lattice translation. Hence $u_n\ge0$.
In the respective reflected forms, the Gram inequality for $\tau_{ka}B$
and $\tau_{(k+1)a}B$ gives $u_{n+1}^2\le u_n u_{n+2}$ for both parities.
Both mirrors are included in the state positivity theorem. [Release,
TimeReflections.lean, lines 7–16 and 26–27](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/InfiniteLattice/TimeReflections.lean#L7-L27),
[ContinuumLimitsOfLatticeApproximationsDefs.lean, lines 26–29](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/Conventions/ContinuumLimitsOfLatticeApproximationsDefs.lean#L26-L29),
[lean/gapchain/GapChain/Stage2.lean, lines 58–67](../lean/gapchain/GapChain/Stage2.lean#L58-L67).

All $u_n\le E=\max(1,\|B\|_\infty^2)$. The sequence is nonincreasing
because a strict increase between positive terms would force at least
geometric growth by successive ratios. A zero forces
every later term to vanish by the same Gram inequality. Log-convex
interpolation between indices $0$ and $2N+1$ gives, for $N\ge1$,

$$
 0\le u_{2N}-u_{2N+1},\qquad
 u_{2N}\le E^{1/(2N+1)}u_{2N+1}^{\,2N/(2N+1)} .
$$

If the last term vanishes the Gram inequality also gives $u_{2N}=0$.
Now $u_{2N+1}=Q_j$, and $u_{2N}$ is its site-mirror counterpart.
Counting faces in the fixed support gives
$\|B\|_\infty\le C_h|Z_j|(1+a^{-1})^4$, so $\log E/(2N+1)\to0$. On each bounded
interval of nonnegative $x$, $x^{1-t}\to x$ uniformly as $t\to0$,
including at zero. This proves (14). The growth condition on $Z_j$
holds for the bare metric factor by the release's coupling slope. Its
verification for the independently matched coefficient is part of the
conditional application. Full continuity in stress tests does not
follow from this one-step estimate. [Release, FixedObservableContinuum.lean,
lines 24–33](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/FixedObservableContinuum.lean#L24-L33).

**CITED (scope of the available comparisons).** Row 2221's scalar
interpolant depends on the spacing. Its transfer estimate for moving
vectors assumes a seed on good cutoffs, convergence of their
correlations and, for all times, continuity. It cannot supply an
absolute amplitude for (9). In the October theory the tensor–trace
two-point argument uses a smooth $O(4)$-covariant mixed kernel,
conservation off the diagonal, an identification of the scalar as the
centred trace, and a nonconstant trace two-point function in the same
phase. In radial coordinates the kernel is
$A(r)\hat x_\mu\hat x_\nu+B(r)\delta_{\mu\nu}$. If $A=0$
everywhere, conservation forces $B$ constant, contradicting the
trace law. An asymmetric smear can detect $A\ne0$. The calibrated
release scalar has no such identification with a Ward-normalized
trace in these states. The October Wilson limit also uses a different
order of limits and a phase selection for reconstruction. Its overlap
assigns no value to $b_j$ or to $Q_j$.
[library/cmte-stressword-opus.md, §§4–6, lines 64–121](cmte-stressword-opus.md#L64-L121),
[ym4d-stressword/R2221/StressWord.lean, lines 302–309 and 353–359](../ym4d-stressword/R2221/StressWord.lean#L302-L359),
[library/cmte-commonlimit-opus.md, §3.2, lines 147–180](cmte-commonlimit-opus.md#L147-L180),
[October acceptance specification, lines 80–108](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L80-L108),
[October trace and Wilson clauses, lines 168–179](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L168-L179).

**ARGUED (outstanding continuum obligations).** First fix or otherwise
establish the independent translation normalization of this plaquette
representative, including its mixing errors. For survival one still
needs a positive lower bound and a finite upper bound on
$z_{3,j}^2G_j$ along the same refinement. Equation (6) can supply the
lower side from a nonzero mixed overlap if it is proved. Equation (13)
isolates the upper side needed for compactness in the scalar slots.
Joint convergence for varying stress tests and arbitrary mixed lists,
continuity in those tests and in time, restoration of continuous
rotations linking the diagonal difference to $2T_{12}$ up to rotation
convention, and labelled OS reconstruction all remain open here. Lattice
reflection positivity will pass to convergent joint Gram matrices with
the correct mirror. It cannot decide whether a putative tensor vector
is null. No normalization was selected using its norm.

**CHECKED (row author, source and proof inspection only).** The two
copies of row 2201 named in the brief are byte-identical. The release
source was read at `3932084a9b82fc79466b4a2faad9ec032b637445`.
The positivity estimates use integral inequalities and the cycle
structure without evaluating a finite sign sum or a numerical kernel.
No numerics were used. The sandbox denied the remote memory preflight
before it returned a reading. No Lean job ran and there is no
`#print axioms` output for this row. The new arguments are written
proofs and have had no independent review.

RESULT: PROVED that a separated exchange-odd scalar product has a strictly positive limiting reflected four-field moment on one calibrated volume-first witness, and that moving one scalar lobe gives a nonzero limiting differentiated two-field moment. PROVED the fixed-state relative-pressure Hessian identity, its cutoff-growing upper bound (12), and the relative mixed-word bound (13). The Ward-normalized stress overlap and the two-sided stress norm estimate remain unproved. The first missing step is an independent translation-Ward matching for this representative, followed by control of its interacting separated Hessian or mixed overlap and upper norm on the same states.
