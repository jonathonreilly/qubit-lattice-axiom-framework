# Translation Ward normalization of a stress insertion on the calibrated scalar witness

FINISH row 2251 (committee Phase H probe). Claude Opus 5.5, laptop subagent, 2026-12-06.
Record read at `~/ym4d-lead/clone` revision `44422afca5ebe8e15e1837cb245c0f9f7922b18e`.
Release `ethanwsussman/Yang--Mills-LLM-experiment` at `3932084a9b82fc79466b4a2faad9ec032b637445`.
Research text. It grants no status. No other model has read it.


## 0. Answer in brief

A translation Ward experiment can fix the **scale** of a stress insertion. It does this only through
smearings of the form $e(v)_{\mu\nu}=(\partial_\mu v_\nu+\partial_\nu v_\mu)/2$ placed on a collar around a
moved probe. It cannot by itself give the reflected norm $Q_j=z_{3,j}^2G_j$, or any lower or upper bound on it.
Four results below make this precise.

1. **PROVED, exact at every cutoff (Proposition L).** Take any local change of link variables supported at
   times $\ge a_j$. Its Schwinger–Dyson operator $N_\xi$ is a null vector of the link-reflected form of $\nu_j$.
   Adding $N_\xi$ to a positive-time stress representative changes neither its reflected norm nor its reflected
   overlap with any scalar word. Lattice Ward identities produce only such null operators, plus contact terms at
   probes inside the support of $\xi$.
2. **PROVED (Lemmas A, A′, B).** (a) A compactly supported displacement $v\ne0$ always has nonzero off-diagonal
   strain, so the six-dimensional (shear) representation enters every compact Ward reading. (b) No vector field
   of any growth has strain $\mathrm{diag}(h,-h,0,0)$ with $h\ne0$ compactly supported. So the anisotropy source
   of row 2232, and its slope $C_j'(0)$, are metric responses. No translation or diffeomorphism Ward identity
   fixes them. (c) The support of $e(v)$ separates the moved probe from every other probe and from infinity.
   Hence every Ward reading has stress support in the half-space of the moved probe. No Ward reading is a
   pure reflected stress–scalar matrix element.
3. **Normalized reading (conditional; Section 5).** The best available form uses the requested $v=e_1\chi$ with
   a box cut-off $\chi=g(x_1)\chi_R(x_2,x_3,x_4)$. It reads
   $Z_{3,j}X^{(3)}_j+\tfrac14 Z_{1,j}X^{(1)}_j+Z_{6,j}X^{(6)}_{j,R}=R_j+E_j$. Here $X^{(1)}_j$ is a **scalar** moment
   of the witness and converges. $X^{(6)}_{j,R}$ lives only on lateral faces at distance $R$ from all probes.
   $E_j$ is the breaking and probe-contact remainder. The specific uncancelled insertions are the lateral shear
   flux $Z_{6,j}\sum_{k=2,3,4}T^{[6]}_{1k}(g\,\partial_k\chi_R)$ and the trace coefficient $Z_{1,j}$. The first
   missing estimate is control of $E_j$ (the matched lattice identity) on these states. No bound that tends to
   zero is available for $E_j$, for the shear or for the probe remainder. Only face-count sup-norm bounds exist.
   They grow like powers of $a_j^{-1}$, up to $\beta_ja_j^{-5}$.
4. **Reflected matrix elements (Section 7).** Under the matched identity, keep the Ward combination $K_j$ and
   put the moved probe and its collar on the positive side. Then $\nu_j((\Theta_jS_j(q'))K_jS_j(p))\to R'\ne0$.
   This is a positive-energy reflected matrix element with a finite nonzero limit (**PROVED given the matched
   identity**). Its value is the scalar momentum response. $K_j$ alone is null on the vacuum. So it carries no
   information on the pure stress vector. The pure norm $Q_j$ still needs two independent dynamical estimates:
   (U) $\sup_j z_{3,j}^2G_j<\infty$ and (L) $\liminf_j z_{3,j}^2G_j>0$. No Ward identity supplies either.

## 1. Sources, conventions and the reflection plane

**CITED.** Witness, scalar $S_j(f)=\sum_pf(x_p)E_p-\nu_j(\cdot)$, $D_j(h)=\sum_pd_ph(x_p)E_p$, link reflection
$r_j(\mathbf x,t)=(\mathbf x,-a_j-t)$ with mirror at $-a_j/2$, $\Theta_j$, $r_0$, the tests $P,q,h$, and
(1)–(14): `library/cmteg-wardmoment-astra62.md` lines 18–212 and 222–413. Bare metric score and the Gaussian
normalization $2\beta E_p\leftrightarrow\sum_A(F^A_{{\rm can},p})^2$: `library/cmte-stress-astra62.md` lines 177–206.
The periodic boxes use one side `torusSide L m` in all four directions: release
`YM4 Lean/YangMills/Construction/InfiniteLattice/GaugeFieldsAndStates.lean` lines 334–347 (read here at the
pinned revision). **ARGUED.** Each $\nu_j$ is therefore invariant under the full hypercubic group $H(4)$,
including quarter turns that mix time and space. A weak limit of invariant measures along the defining subsequence
is invariant, because pull-back by a lattice symmetry preserves bounded continuous cylinder functions. Row 2232
used only the axis exchange $\sigma=(12)$. Section 5 uses $H(4)$ to give the three diagonal traceless components
one common coefficient.

**PROVED (sign and contact conventions; checked symbolically as a guide).** Euclidean canonical stress:
$T_{\mu\nu}=F^A_{\mu\rho}F^A_{\nu\rho}-\tfrac14\delta_{\mu\nu}F^A_{\alpha\beta}F^A_{\alpha\beta}$.

* (C1) With $S=\tfrac12\sum_{\mu<\nu}g^{\mu\mu}g^{\nu\nu}F_{\mu\nu}^2$ and $g={\rm diag}(e^{2s},e^{-2s},1,1)$,
  $-\partial_sS|_0=T_{11}-T_{22}=\sum_pd_pF_p^2$. This matches the bare score $2\beta_jD_j$ at tree level.
* (C2) Classically $T_{11}=\tfrac12\sum_p([1\in p]-[1\notin p])F_p^2$, and $T_{\mu\mu}=0$. The bare lattice partner
  is $T^{(3)}_{11,j}(f)=\beta_j\sum_p([1\in p]-[1\notin p])f(x_p)E_p$. One checks
  $T^{(3)}_{11}-T^{(3)}_{22}=2\beta_jD_j$, using $[1\notin p]=1-[1\in p]$.
* (C3) For a free scalar the change of variables $\phi\mapsto\phi+\varepsilon v\cdot\partial\phi$ gives
  $\delta S=\int(\partial_\mu v_\nu)T_{\mu\nu}+\int\partial_\nu(v_\nu\mathcal L)$. A linear probe changes by
  $\phi(f)\mapsto\phi(f)+\varepsilon\phi(-v\cdot\partial f)$ when $v$ is constant on ${\rm supp}f$. Hence
  $\langle T(\partial v)\,\prod O_i\rangle=\sum_i\frac{d}{ds}\langle\cdots O_i(f_i(\cdot-sv))\cdots\rangle$. This is
  row 2232's (7), with the probe moved in the $+e_1$ direction and $R=M_2(-\partial_1p,q)$.

The sympy log is `cmteh-wardnorm-opus/strain_checks.log` (items 4 and 5). The plane tables in (C1)–(C2) and
their exchange oddness were also run in the Lean kernel (Section 9). These checks are guides. The written proofs
are the one-line differentiations stated.

## 2. The exact lattice local identity on the extracted states

**Definitions.** For a positively oriented bond $\ell$ and $a\in\{1,2,3\}$ let
$(\nabla^a_\ell F)(U)=\frac{d}{d\varepsilon}F(U_\ell\mapsto e^{\varepsilon\tau_a}U_\ell)|_{\varepsilon=0}$, with
$\tau_a=\mathrm i\sigma_a/2$. A *local link field* $\xi=(\xi^a_\ell)$ is a finite family of real $C^1$ bounded
cylinder functions. Put $X_\xi=\sum_{\ell,a}\xi^a_\ell\nabla^a_\ell$, ${\rm div}\,\xi=\sum_{\ell,a}\nabla^a_\ell\xi^a_\ell$
and $N_\xi=X_\xi S_j-{\rm div}\,\xi$, where $X_\xi S_j=\beta_j\sum_pX_\xi E_p$ runs over the finitely many faces
that contain a bond acted on.

**PROVED (Schwinger–Dyson identity on $\nu_j$).** For every bounded $C^1$ cylinder function $G$,

$$
 \nu_j(N_\xi\,G)=\nu_j(X_\xi G).
 \tag{SD}
$$

*Proof.* Left multiplication by $e^{\varepsilon\tau_a}$ preserves Haar measure on $SU(2)$. So
$\int\nabla^af\,du=0$ for $C^1$ $f$. On a periodic torus of the defining sequence that contains all the supports,
apply this to $f=\xi^a_\ell Ge^{-S}$ in the variable $U_\ell$, integrate over the other bonds and sum over $(\ell,a)$.
This gives $\langle({\rm div}\,\xi)G\rangle+\langle X_\xi G\rangle-\langle(X_\xi S)G\rangle=0$. Once the torus
contains the supports, $X_\xi S$ involves only the faces through bonds acted on, so all four functions are bounded
continuous cylinder functions independent of the torus. Weak convergence along the subsequence that defines
$\nu_j$ passes (SD) to the limit. $\square$

**Proposition L (PROVED: lattice Ward operators are reflection-null).** Suppose that every bond acted on by
$\xi$ has both endpoints at times $\ge a_j$, and that each $\xi^a_\ell$ reads only bonds with both endpoints at
times $\ge0$. Then $N_\xi$ is a real bounded function of the closed positive half (all faces met have their
corners at times $\ge0$). For every bounded continuous cylinder function $F$ of the closed positive half,

$$
 \nu_j\big((\Theta_jF)\,N_\xi\big)=0,\qquad \nu_j\big((\Theta_jN_\xi)\,N_\xi\big)=0 .
$$

For every bounded continuous positive-half $H$ we also have
$\nu_j((\Theta_j(H+N_\xi))(H+N_\xi))=\nu_j((\Theta_jH)H)$, and $\nu_j((\Theta_j(H+N_\xi))Y)=\nu_j((\Theta_jH)Y)$ for
positive-half $Y$.

*Proof.* The link reflection $r_j(\mathbf x,t)=(\mathbf x,-a_j-t)$ maps times $\ge0$ to times $\le-a_j$. So
$\Theta_jF$ reads only bonds with both endpoints at times $\le-a_j$. These are disjoint from the bonds acted on.
Hence $X_\xi(\Theta_jF)=0$, and (SD) with $G=\Theta_jF$ gives the first identity. Take $F=N_\xi$ for the second.
For the cross term $\nu_j((\Theta_jN_\xi)H)$ use invariance of $\nu_j$ under $r_j$ (a symmetry of each symmetric
torus, inherited by the limit). For real $A,B$ it gives $\nu_j((A\circ r_j)B)=\nu_j(A\,(B\circ r_j))$. So the cross
term equals $\nu_j((\Theta_jH)N_\xi)=0$. Complex $H$ follow by linearity. The last identity is the first with $F=Y$.
$\square$

**Consequences.**

* (L1) **Exact.** The reflected norm $Q_j$ and the overlap $b_j$ of row 2232 depend on the stress representative
  only modulo the real span of the $N_\xi$ supported at times $\ge a_j$. This holds whatever normalization is chosen.
* (L2) **Exact.** A lattice Ward identity has a nonzero right side only through $X_\xi G$, that is, only at
  probes that $\xi$ acts on. With probes strictly outside the support of $\xi$, (SD) gives zero. In particular the
  simultaneous-translation control is the exact lattice translation invariance (row 2232, after (5)). It is not
  an instance of (SD), since a constant covariant translation is not an exact lattice symmetry.
* (L3) **ARGUED.** Each identity obtained from a local change of link variables has the form (SD). So such
  identities add null vectors and contacts at the probes acted on, and nothing else. They cannot by themselves
  give $Q_j$ or $b_j$. Sections 4 and 7 give the continuum form of this statement.

**An exact finite-translation identity, recorded and rejected.** Let $\pi$ be the bond permutation that shifts
a box of bonds around the moved lobe by one lattice step along $e_1$. Close each $e_1$-line of the box cyclically.
Haar measure is invariant under bond permutations. Hence exactly
$\nu_j(S_j(\tau_{a}p)S_j(q))=\nu_j(S_j(p)S_j(q)e^{-(S_j\circ\pi^{-1}-S_j)})$ (PROVED on each torus). The inserted
factor is not linear in a stress, and is not gauge invariant on the seams. Its exponent is of order
$\beta_j\times(\text{number of seam faces})\sim\beta_ja_j^{-3}$. It is useless as a stress insertion. It shows
that an exact one-step translation identity exists but does not linearize.

## 3. The covariant-translation choice of $\xi$

**Definition (one admissible choice; ARGUED to be adequate).** For a bond $(x,\mu)$ and $\nu\ne\mu$, let
$\Phi_{\nu\mu}(x,\mu)$ be the traceless anti-Hermitian part of the average of the two $(\nu,\mu)$ plaquette loops
that start along the bond. For smooth fields $\Phi_{\nu\mu}=a^2F_{\nu\mu}(x+a\hat\mu/2)+O(a^3)$. Given a
$C^2$ compact vector field $v$, put

$$
 \xi^{(v)}_{(x,\mu)}=a_j^{-1}\sum_{\nu\ne\mu}v_\nu(x+a_j\hat\mu/2)\,\Phi_{\nu\mu}(x,\mu).
$$

This is the lattice form of the covariant translation $\delta A_\mu=v_\nu F_{\nu\mu}$: translation by $v$ followed
by a field-dependent gauge transformation. Define the remainders $V_j(v)$ and $C_j(v;Y)$ by the exact splittings

$$
 N_{\xi^{(v)}}=\sum_{r\in\{1,3,6\}}T^{[r],{\rm lat}}_j(e_r(v))+V_j(v),\qquad
 X_{\xi^{(v)}}Y=\sum_{\text{moved }i}(\text{probe }i\text{ replaced by }S_j(-v\cdot\partial f_i))\cdot(\text{others})+C_j(v;Y).
$$

Here $T^{[r],{\rm lat}}$ are the bare lattice operators of Section 5 and $e_r(v)$ is the part of the strain in
representation $r$. Neither remainder is small in sup norm (Section 6). The classical smooth-field expansion
makes both of order $a_j^2$ per unit volume. Interacting renormalization is expected to turn $V_j(v)$ into
$\sum_r(Z_r-1)T^{[r]}(e_r(v))$, plus operators proportional to the equations of motion, plus terms of order $a_j$.
The equation-of-motion operators are null by Proposition L. Near a probe inside the plateau of $v$ they give a
contact proportional to that probe's translation. That changes the overall contact coefficient, which the unit
normalization absorbs. **ARGUED** (Symanzik power counting; not proved on these states; the lattice literature
on this mixing was not read in this row and is not relied on).

## 4. What a displacement can and cannot smear

Write $e_{\mu\nu}(v)=(\partial_\mu v_\nu+\partial_\nu v_\mu)/2$ on $\mathbb R^4$. A Ward reading smears the stress
with $e(v)$. Its diagonal traceless part couples to the triplet. Its trace couples to the singlet. Its off-diagonal
part couples to the shear sextet.

**Lemma A (PROVED).** Let $v\in C^2(\mathbb R^4;\mathbb R^4)$ vanish outside a bounded set.
(a) If $e_{\mu\nu}(v)=0$ for all $\mu\ne\nu$, then $v=0$.
(b) If $e_{\mu\mu}(v)=0$ for all $\mu$, then $v=0$.

*Proof.* (b) $\partial_\mu v_\mu=0$ makes $v_\mu$ independent of $x_\mu$. It vanishes for large $|x_\mu|$, so
$v_\mu\equiv0$. (a) For pairwise distinct $\lambda,\mu,\nu$, the three relations $e_{\mu\nu}=e_{\lambda\mu}=e_{\nu\lambda}=0$ give
$\partial_\lambda\partial_\mu v_\nu=-\partial_\lambda\partial_\nu v_\mu=\partial_\nu\partial_\mu v_\lambda=-\partial_\mu\partial_\lambda v_\nu$, so
$\partial_\lambda\partial_\mu v_\nu=0$. Fix $\nu$ and $x_\nu$. As a function of the other three coordinates, $v_\nu$ has
all mixed second derivatives zero. Hence $v_\nu=\sum_{\lambda\ne\nu}G_\lambda(x_\lambda)$, with $x_\nu$ as a parameter.
Pick $\kappa\ne\nu$ and put $x_\kappa$ outside the support. Then $\sum_{\lambda\ne\kappa}G_\lambda(x_\lambda)=-G_\kappa(x_\kappa)$
for all values of the other variables. So each $G_\lambda$ with $\lambda\ne\kappa$ is constant. A second choice
$\kappa'\ne\kappa,\nu$ shows $G_\kappa$ is constant. So $v_\nu$ is constant in those three variables, and therefore
zero. $\square$

**Lemma A′ (PROVED: the anisotropy source is not a Lie derivative).** Let $h\in C^\infty_c(\mathbb R^4)$, $h\ne0$.
No $v\in C^3(\mathbb R^4;\mathbb R^4)$, of any growth, has $e(v)={\rm diag}(h,-h,0,0)$.

*Proof.* All off-diagonal strains vanish. The local argument in (a) gives $\partial_2\partial_3v_1=0$. Then
$\partial_2\partial_3h=\partial_1\partial_2\partial_3v_1=0$. So $\partial_3h$ is independent of $x_2$ and vanishes for large $|x_2|$.
Hence $\partial_3h=0$, so $h$ is independent of $x_3$ and therefore zero. $\square$

So the metric perturbation used for $G_j$ and $C_j'(0)$ in row 2232, (9) and the following paragraph, has nonzero
linearized curvature. Its response is the physical stress two-point and three-point function. No translation or
diffeomorphism Ward identity fixes it. In particular no Ward identity equates $C_j'(0)$ with $R_j$. This is a
second proof of row 2232's geometric obstruction (lines 311–321), extended to non-compact $v$.

**Lemma B (PROVED: the stress test encloses the moved probe).** Let $v\in C^2$ vanish outside a bounded set.
Let $v=e_1$ on a neighbourhood $N_+$ of the moved probe, and $v=0$ on a neighbourhood $N_0$ of another probe.
Then every path from $N_+$ to $N_0$, and every path from $N_+$ to infinity, meets ${\rm supp}\,e(v)$.

*Proof.* The identity $\partial_\lambda\partial_\mu v_\nu=\partial_\lambda e_{\mu\nu}+\partial_\mu e_{\nu\lambda}-\partial_\nu e_{\lambda\mu}$
shows that $v$ is affine on each connected open set where $e(v)=0$. Its linear part is antisymmetric there.
Suppose a component $U$ of the complement of ${\rm supp}\,e(v)$ met $N_+$ and either $N_0$ or the exterior of the
support of $v$. Then $c+\Omega x=e_1$ on one open set and $c+\Omega x=0$ on another, which forces $\Omega=0$ and
$e_1=c=0$. $\square$

**Corollary B1 (PROVED).** Take a scalar probe word whose moved probe lies in the open positive half
$\{t>0\}$. Every Ward reading that moves it has stress support in $\{t>0\}$: the vertical path from the probe to
$t=+\infty$ must meet ${\rm supp}\,e(v)$. Hence no Ward reading has all of its stress test on one side of the
reflection plane and all of the probes it moves on the other side. A matrix element
$\langle\Theta W,\ T(h)\rangle$, in which $T(h)$ is the only positive-time insertion, is never the left side of a
Ward reading with a nonzero contact. If $v$ is supported in $\{t>0\}$ and the probes are all in $\{t<0\}$, the
reading gives $\langle T(e(v))\,\Theta W\rangle=0$. This is the continuum form of Proposition L.

**Lemma C (PROVED; algebra checked with sympy as a guide).** These are the possible smearings for a compact
displacement that equals $e_1$ on the moved lobe and $0$ near the other probes.

| Family | Construction | Triplet | Singlet | Sextet |
|---|---|---|---|---|
| general $v=e_1\chi$ | any cut-off $\chi$ | yes | yes ($\partial_1\chi$) | yes |
| divergence-free (row 2232) | $v=(\partial_2\psi,-\partial_1\psi,0,0)$, $\psi=x_2$ on the lobe | yes ($T_{11}-T_{22}$ against $\partial_{12}\psi$) | no | yes, **near** the lobe |
| triplet-free | $v=(\partial_{234}b,\partial_{134}b,\partial_{124}b,\partial_{123}b)$, $b=x_2x_3x_4$ on the lobe | no (all $e_{\mu\mu}=\partial_{1234}b$) | yes | yes, near the lobe |
| box collar | $\chi=g(x_1)\chi_R(x_2,x_3,x_4)$ | yes ($T_{11}$ on two faces) | yes (same faces) | yes, only on lateral faces at distance $\ge R-O(\lambda)$ |
| triplet only, or diagonal only | — | impossible (Lemma A(a)) | | |
| shear only | — | impossible (Lemma A(b)) | | |

For the box collar the flux is exactly $T_{11}(g'\chi_R)+\sum_{k=2,3,4}T_{1k}(g\,\partial_k\chi_R)$. Here
$T_{11}=T^{(3)}_{11}+\frac14T_{\mu\mu}$, and $T^{(3)}_{11}=\frac14\sum_{\nu\ne1}(T_{11}-T_{\nu\nu})$ is a component of the
same three-dimensional diagonal traceless representation as $T_{11}-T_{22}$.

**Lemma S (PROVED: symmetry cannot split one Ward equation).** Let $g$ be a symmetry of $\nu_j$ (an element of
$H(4)$, a lattice translation, or $r_j$). Let the bare lattice operators transform covariantly. Then the
experiment $(g_*v,g_*Y)$ has the same bare matrix elements, representation by representation, and the same
contact as $(v,Y)$. So it gives the identical equation. *Proof.* Invariance of $\nu_j$ applied to each term.
$\square$ Separating $Z_3$ from $Z_1$ or $Z_6$ therefore needs experiments that are not related by a symmetry and
whose matrix of bare matrix elements is nonsingular. Another option is a coefficient calibrated independently.
Symmetry does three things. It forbids mixing between different representations. It gives one coefficient to
all components of a representation. It removes the singlet from $T_{11}-T_{22}$ (axis exchange; row 2201,
lines 89–91).

## 5. The normalized Ward reading

**Bare basis (definitions).** All stress slots are centred by their $\nu_j$ means. The vacuum subtraction is part
of each operator.

* Triplet: $T^{[3]}_{\mu\mu,j}(f)=\beta_j\sum_p([\mu\in p]-[\mu\notin p])f(x_p)E_p$. The four components sum to zero.
  $T^{[3]}_{11}-T^{[3]}_{22}=2\beta_jD_j$ (Section 1, C2).
* Singlet: $T^{[1]}_j(f)=S_j(f)$, the release scalar itself.
* Sextet: $T^{[6]}_{\mu\nu,j}$ for $\mu\ne\nu$, the clover form of row 2201 (`library/cmte-stress-astra62.md`,
  lines 258–267). At tree level its coefficient agrees with the triplet one (same source).
* Renormalized: $T^R_{\mu\nu}=Z_{3,j}T^{[3]}_{\mu\nu}[\mu=\nu]+Z_{6,j}T^{[6]}_{\mu\nu}[\mu\ne\nu]+\tfrac14\delta_{\mu\nu}Z_{1,j}T^{[1]}$.
  By $H(4)$ invariance (Section 1) one $Z_3$ serves all diagonal traceless components. In particular
  $z_{3,j}=Z_{3,j}$ for the stipulated $2\beta_jz_{3,j}D_j$.
* Allowed improvement. An identically conserved term $\partial_\rho\partial_\sigma B_{\mu\rho\nu\sigma}$, antisymmetric in
  $(\mu\rho)$ and in $(\nu\sigma)$, gives zero against every $e(v)$, since
  $\int B_{\mu\rho\nu\sigma}\partial_\rho\partial_\sigma\partial_\mu v_\nu=0$. So no Ward reading sees it. It does change
  $T(h)$ for curvature tests such as ${\rm diag}(h,-h,0,0)$. At dimension four it needs a gauge-invariant local
  field of dimension two. In the classical $SU(2)$ curvature basis there is none (${\rm tr}\,F=0$). **ARGUED:** this
  classification is for the scaling limit, and the local field content of the limit is not constructed. Lattice
  improvement terms of dimension $4+k$ enter with $a_j^k$ and are part of $E_j$.

**Hypothesis (MW, matched Ward law; not proved).** For the displacements of Lemma C and scalar words $Y$ whose
probes lie each in the plateau of $v$ or in its zero set, at positive distance from ${\rm supp}\,e(v)$:

$$
 \sum_{r\in\{1,3,6\}}Z_{r,j}\,\nu_j\big(T^{[r]}_j(e_r(v))\,Y\big)
   =\sum_{\text{moved}}\frac{d}{ds}\nu_j(Y_s)\Big|_{s=0}+E_j(v,Y),\qquad E_j(v,Y)\to0 .
$$

By Section 3, (MW) is the statement that $\nu_j(V_j(v)Y)$ and $\nu_j(C_j(v;Y))$ reduce to coefficient changes plus
$o(1)$. It is the matching obligation.

**The box-collar reading (the requested $v=e_1\chi$).** Use row 2232's fixed tests, $\lambda=2^{-m}$, and the moved
lobe $p=p^{[m]}_{+e_1}$ centred at $\lambda(e_1+\epsilon e_4)$ with radius $\lambda\epsilon/8$. Take $g\in C^\infty_c(\mathbb R)$
with $g=1$ on $[3\lambda/4,5\lambda/4]$ and $g=0$ outside $(\lambda/4,7\lambda/4)$. Take $\chi_R\in C^\infty_c(\mathbb R^3)$ with
$\chi_R=1$ within distance $R$ of $(0,0,\lambda\epsilon)$ and $\chi_R=0$ beyond $R+1$, where $R\ge\lambda$. Then
$v=e_1g(x_1)\chi_R$ equals $e_1$ on $p$. It vanishes near the other three lobes and near $q$, all of which have
$x_1\le\lambda\epsilon/8<\lambda/4$. The two $T_{11}$ faces $x_1\in[\lambda/4,3\lambda/4]\cup[5\lambda/4,7\lambda/4]$ are at distance
$\ge\lambda/8$ from every probe. The reading is

$$
 \boxed{\;Z_{3,j}X^{(3)}_j+\tfrac14Z_{1,j}X^{(1)}_j+Z_{6,j}X^{(6)}_{j,R}=R_j+E_j\;}
$$

with $X^{(3)}_j=\nu_j(T^{[3]}_{11,j}(g'\chi_R)\,Y_j)$, $X^{(1)}_j=\nu_j(S_j(g'\chi_R)\,Y_j)$,
$X^{(6)}_{j,R}=\sum_{k=2,3,4}\nu_j(T^{[6]}_{1k,j}(g\,\partial_k\chi_R)\,Y_j)$, $Y_j=S_j(P)S_j(q)$ and
$R_j=\nu_j(S_j(-\partial_1p)S_j(q))$.

* $R_j\to R<0$: **PROVED** in row 2232, (4)–(5). This is the calibrated right side.
* $X^{(1)}_j\to M_3(g'\chi_R,P,q)$: **PROVED.** It is a centred moment of three separated compact scalar slots on the
  witness (row 2232, (1)). So the trace insertion is calibrated by the witness up to its coefficient $Z_{1,j}$.
* $X^{(6)}_{j,R}$, the **specific uncancelled shear insertion**, has test support at distance
  $\ge R-2\lambda$ from all probes. Under a cutoff-uniform clustering bound for mixed stress–scalar moments,
  for example $|\nu_j(T^{R}_{1k}(f)Y_j)|\le C\,e^{-m_0\,{\rm dist}({\rm supp}f,{\rm supp}Y)}\|f\|_{C^1}$ with $C,m_0$
  independent of $j$, one gets $\limsup_j|Z_{6,j}X^{(6)}_{j,R}|\le C'R^2e^{-m_0R}$. **ARGUED.** No such bound exists
  on these states. Without it the shear coefficient $Z_{6,j}$ and a sextet bound are both needed.
* Exchange: under $\sigma$ the triplet face test moves to the $x_2$ faces and $Y_j\to-Y_j$. Lemma S says this
  gives no new equation. The singlet term does not vanish by symmetry, since $g'\chi_R$ is not $\sigma$-invariant.
* Scale: $R_j=O(1)$ in physical units at fixed $m$. In the short-distance regime $R^{[m]}\sim\lambda^{-1}\ell_m^{-2}$
  (row 2232, (4)). If the degree-three scalar cumulant had the analogue of (2) with $\ell_m^{-3}$, the singlet term
  would be smaller than $R$ by one factor $\ell_m^{-1}$, matching $T_{\mu\mu}\sim g^2F^2$. **GUESSED:** (2) is cited
  for degrees 2 and 4 only, so this is not used.

**Normalization by translation (definition, given $Z_{1,j}$).** At fixed $R$ define
$\hat z_{3,j}:=\big(R_j-\tfrac14Z_{1,j}X^{(1)}_j\big)/X^{(3)}_j$. This uses only the translation of one probe, the
witness's scalar moments and one bare triplet three-point moment. It does not use $Q_j$, $G_j$ or $b_j$. It equals
$Z_{3,j}$ up to $(Z_{6,j}X^{(6)}_{j,R}+E_j)/X^{(3)}_j$. Two obligations remain open. (i) $X^{(3)}_j$ must stay away
from $0$ in the sense that $\hat z_{3,j}$ stays bounded. (ii) $\hat z_{3,j}$ must be asymptotically the same for
other probe words and other boxes, which is (MW).

**The trace coefficient $Z_{1,j}$.** There are two independent routes. Neither is available on the witness.
(a) The trace identity $T_{\mu\mu}\propto(a\,d\beta/da)\sum_pE_p$ along the calibrated trajectory. It is a
dilatation Ward identity that needs correlators at a continuum of spacings. The witness has only $a_j=L^{-K_j}$.
(b) A second box reading that is not symmetry-related to the first, for example faces normal to $e_4$ around a
moved probe of a $\sigma$-non-invariant word. (With $Y_j$ itself, a time box around $q$ is $\sigma$-invariant and
gives $0=0$.) Its $2\times2$ system with the first reading determines $(Z_3,Z_1)$ if its bare determinant stays
away from zero. That is again a statement about bare triplet moments.

**The divergence-free reading of row 2232** keeps the triplet $T_{11}-T_{22}$ exactly, with no trace, but its
shears sit on the collar **next to** the lobe. Its specific uncancelled insertion is
$Z_{6,j}\big[T^{[6]}_{12}((\partial_{22}-\partial_{11})\psi)+\sum_{\alpha=3,4}(T^{[6]}_{\alpha1}(\partial_{\alpha2}\psi)-T^{[6]}_{\alpha2}(\partial_{\alpha1}\psi))\big]$,
at distance $O(\lambda)$ from the probes. Clustering does not remove it, so $Z_{6,j}$ and sextet moments are needed. The
box reading trades this near shear for a calibrated scalar and a remote shear. That is why the box reading is the
preferred form.

## 6. Price of the reading on the same extracted states

The table lists every term of the box reading with the best bound available on $\nu_j$. "Face count" means
the sup norm from counting faces in a fixed physical support, with $\|E_p\|_\infty\le2$ and bonds of size
$a_j^{-1}$ in $\xi^{(v)}$.

| Term | Representation, symmetry | Best available bound | Status |
|---|---|---|---|
| $R_j$ (right side) | scalar, one moved lobe | converges to $R<0$ | PROVED (row 2232 (5)) |
| $X^{(1)}_j$ | singlet; release scalar | converges to $M_3$ | PROVED (witness (1)) |
| $X^{(3)}_j$ | triplet; same irrep as $2\beta_jD_j$ | $\le C\beta_j(1+a_j^{-1})$ | PROVED, see below |
| $X^{(6)}_{j,R}$ | sextet $T_{1k}$, $k=2,3,4$, incl. $T_{14}$ | operator sup norm $\le C\beta_ja_j^{-4}$; no moment bound | face count only |
| $V_j(v)$ (breaking) | all, supported on all of ${\rm supp}\,v$ incl. the lobe | sup norm $\le C\beta_ja_j^{-5}$ | face count only |
| $C_j(v;Y)$ (probe remainder) | at the moved lobe | sup norm of $X_\xi S_j(p)$ $\le Ca_j^{-5}$ | face count only |
| corner versus barycentre quadrature | scalar and triplet | $O(a_j^{-2})$ absolute (row 2201, line 175) | absolute only |

**PROVED (triplet bound).** At a face centre the coordinate $x_1$ is shifted by $a_j/2$ exactly when $1\in p$.
So $[1\in p]-[1\notin p]=-\cos(2\pi x_{p,1}/a_j)$. This carrier has sup norm one and gradient $2\pi/a_j$. Row
2232's argument for (10)–(11) then applies verbatim with $w_a$ replaced by $-\cos(2\pi x_1/a)$. With the centred
stress slot this gives $|X^{(3)}_j|\le C\beta_j\big(p_1(g'\chi_R)+ca_j^{-1}\|g'\chi_R\|_\infty\big)p_1(P)p_1(q)$.

**Conclusion of the pricing (PROVED as a statement about available bounds).** On these states no term other than
$R_j$ and $X^{(1)}_j$ has a bound uniform in $j$. The sextet, the breaking remainder and the probe remainder are
not of the form $\sum_pf(x_p)E_p$, so the witness's estimate (1) does not apply to them. The sextet is a product
of clover curvatures in two planes, or equivalently a difference of skew six-link loop energies; neither is a
plaquette energy. Their only bounds are face counts that grow like powers of $a_j^{-1}$. The expected size of
$E_j$ is $O(a_j)$ up to logarithms (Symanzik). **ARGUED, not priced:** no estimate on $\nu_j$ makes it $o(1)$. The
tree-level (Gaussian) version of the identity has no renormalization. There the conventions of Section 1 hold
exactly, and the remainder is $O(a^2)$ for smooth fields. A finite-lattice Gaussian Maxwell computation of the box
reading was **not run**. The contact and sign conventions were checked in the free scalar and in the classical
metric score only (Section 9).

## 7. Reflected matrix elements from the kept combination

Keep the Ward combination $K_j(v)=\sum_rZ_{r,j}T^{[r]}_j(e_r(v))$ as one operator, as the brief requires. The
reflection plane is the link mirror of $r_j$ throughout, and the continuum mirror $r_0$ in the limit.

**7.1 A positive-energy matrix element with a finite nonzero limit (PROVED given (MW)).** Put the box of
Section 5 around $p=p^{[m]}_{+e_1}$, now with $\chi_R=1$ within $\lambda\epsilon/2$ of $(0,0,\lambda\epsilon)$ and
$\chi_R=0$ beyond $5\lambda\epsilon/8$. The box still contains the lobe (radius $\lambda\epsilon/8$), and
${\rm supp}\,v\subset\{t\ge3\lambda\epsilon/8\}$, strictly positive time for fine meshes. Its shear faces are now
near the lobe; this is harmless here because the whole combination is kept. Pair with the reflected scalar
$\Theta_jS_j(q)=S_j(q\circ r_j)$, which is supported near time $-3\lambda\epsilon$. (MW) with $Y=S_j(q\circ r_j)S_j(p)$
gives

$$
 \nu_j\big((\Theta_jS_j(q))\,K_j(v)\,S_j(p)\big)=\nu_j\big(S_j(q\circ r_j)\,S_j(-\partial_1p)\big)+o(1)
 \ \longrightarrow\ R':=M_2(q\circ r_0,-\partial_1p).
$$

The convergence uses (1) and $q\circ r_j\to q\circ r_0$ in $C^1$ (row 2232, after (1)). $R'\ne0$ for suitable $m$:
the proof of row 2232 (4) applies with $q_*$ replaced by $q_*\circ r_0$. The two supports still have
$x_1-y_1>0$, since $p$ sits at $x_1\approx\lambda$ and $q\circ r_0$ at $x_1\approx0$. So
$\lambda\ell_m^2R'^{[m]}\to-A'_\epsilon$ with $A'_\epsilon=8\kappa\iint p_{+e_1}(x)q_*(r_0y)(x_1-y_1)|x-y|^{-10}dx\,dy>0$. Choose
the single $m$ of row 2232 large enough to satisfy this third condition as well. Reflection positivity (exact at
each $j$) gives

$$
 \liminf_j\ \nu_j\big(\Theta_j(K_jS_j(p))\,K_jS_j(p)\big)\ \ge\ \frac{R'^2}{M_2(q\circ r_0,q)}>0 .
$$

The denominator is positive because the two-point kernel $\kappa|x-y|^{-8}$ is positive (row 2232, before (3)).

**What this vector is.** Apply (MW) with any reflected scalar word $\Theta_jF$ in place of $\Theta_jS_j(q)$. The
same computation shows that $[K_jS_j(p)]-[S_j(-\partial_1p)]$ is orthogonal in the limit to the whole reflected
scalar sector. The overlap $R'$ is therefore the action of the momentum operator on the scalar vector
$[S(p)]$, read through the stress flux. Proposition L (exactly) and Corollary B1 (in the limit) show that $K_j(v)$
alone, without the probe it encloses, is null on the vacuum. So 7.1 gives a non-null stress-carrying vector. It
gives no information about the pure stress vector $[T^R(h)]$.

**Uniform upper norm for 7.1: missing.** $\nu_j(\Theta_j(K_jS_j(p))K_jS_j(p))$ is a reflected moment with two stress
collars and two scalars. The sextet part has no moment bound (Section 6). The triplet part, by (11), grows like
$\beta_j^2a_j^{-2}$, like (12).

**7.2 The pure stress norm.** For $H_j=z_{3,j}2\beta_jD_j(h)$, Lemma A′ and (L1) say the following. The Ward law
fixes $[T^R(f)]$ only for strain tests $f=e(v)$, where it is null. The class of ${\rm diag}(h,-h,0,0)$ modulo strain
tests is nonzero. So no Ward identity constrains $Q_j$ or $b_j$ beyond fixing $z_{3,j}$. Two estimates remain that
are independent of the Ward law. Neither follows from any result in rows 2201, 2221 or 2232.

* (U) $\sup_jz_{3,j}^2G_j<\infty$ on a refinement, with $z_{3,j}$ fixed by Section 5. (12) grows like $a_j^{-2}$.
  A candidate route is row 2232's uniform bidisk bound on the connected relative pressure (ARGUED there, not proved).
* (L) $\liminf_jz_{3,j}^2G_j>0$. Equivalently, by (6), a nonzero limit of $|b_j|=|z_{3,j}C_j'(0)|$ for some
  positive-time scalar word. By Lemma A′ this is a metric-response slope and not a Ward quantity. A candidate
  route is the interacting comparison with $Q_{\rm free}(h)$ in row 2201 (lines 229–254), with relative error
  below one.

**ARGUED (what a full theory would add).** In a Wightman theory reconstructed with $O(4)$ covariance, locality
holds. The Reeh–Schlieder property then says that a nonzero local field cannot annihilate the vacuum when smeared
with a generic test. The Ward law with $R\ne0$ shows $T^R\ne0$. So $[T^R_{\mu\nu}(h)]\ne0$ for some component and
generic $h$. For the fixed component $11-22$ and the fixed bump $h$ one would also need its spectral measure not to
be carried by the zero set of the Laplace–Fourier transform of $h$. This route needs the joint stress–scalar
limit, $O(4)$ and reconstruction. These are full-theory inputs, not available for the fixed test.

## 8. The fixed tensor test versus a field theory

**For this fixed test (what follows above).**
* PROVED, exact at each $j$: (SD); Proposition L; invariance of $Q_j$ and $b_j$ under lattice Ward operators;
  the one-step translation identity (and its uselessness).
* PROVED, continuum geometry: Lemmas A, A′, B, C, S; Corollary B1.
* PROVED, on the witness: $X^{(1)}_j\to M_3$; $|X^{(3)}_j|\le C\beta_j(1+a_j^{-1})$; $R'\ne0$; and given (MW) the
  positive lower bound of 7.1 for the mixed vector $K_jS_j(p)$.
* Conditional definition: $\hat z_{3,j}$ from the box reading, given $Z_{1,j}$ and remote-shear control.
* Open for this test: (MW) on these states; uniform mixed clustering, or a $Z_6$ matching with sextet moment
  bounds; $Z_{1,j}$; the size of $X^{(3)}_j$; and then (U) and (L).

**Still needed for a full field theory (none addressed here).** Joint convergence of mixed scalar–stress moments
of all degrees, with continuity in the stress tests and in time. Distributional growth bounds of the type in row
2201 (lines 278–284). Restoration of $O(4)$, which would also tie $Z_3$ to $Z_6$ through
$(T_{11}-T_{22})(h)\leftrightarrow2T_{12}(h_R)$. Contact-term conventions on partial diagonals. Density of the
joint field family. An all-states gap on the joint space.

## 9. Checks run

**CHECKED by sympy 1.14.0 (a guide, not a proof step).** Script `cmteh-wardnorm-opus/strain_checks.py`, log
`cmteh-wardnorm-opus/strain_checks.log`, verbatim:

```text
1 div v = 0
1 flux - row2232 formula = 0
1 psi=x2 gives v= [1, 0, 0, 0]
2 diag strains equal: True
2 b=x2x3x4 gives v= [1, 0, 0, 0]
3 flux box = T11*chi(x2, x3, x4)*Derivative(g(x1), x1) + T12*g(x1)*Derivative(chi(x2, x3, x4), x2) + T13*g(x1)*Derivative(chi(x2, x3, x4), x3) + T14*g(x1)*Derivative(chi(x2, x3, x4), x4)
4 score - (T11-T22) = 0
4 trace of canonical T = 0
4 T11 = F12_sq/2 + F13_sq/2 + F14_sq/2 - F23_sq/2 - F24_sq/2 - F34_sq/2
5 dS - [T(dv) + div(vL)] = 0
```

**CHECKED in the Lean 4.36.0 kernel on the Mac mini** (folder `/Volumes/SANDISK SSD/lean-replay/r2251`, file
`PlaneTable.lean`, copy at `cmteh-wardnorm-opus/PlaneTable.lean`; memory before the run: 67 percent free; plain
`decide`, no `native_decide`, no `sorry`). The theorems are the $d_p$ table of $T_{11}-T_{22}$, the triplet sum
$\sum_{\nu\ne1}(T_{11}-T_{\nu\nu})\leftrightarrow4[1\in p]-2$, and the exchange oddness of $d_p$. Output, verbatim:

```text
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'd_table' depends on axioms: [propext]
'triplet_sum' depends on axioms: [propext]
'd_exchange_odd' depends on axioms: [propext]
exit=0
```

The lemmas of Sections 2–4 are written proofs with no finite computation. They have had no independent review.
No numerics were run on Wilson states. The release files `GaugeFieldsAndStates.lean` and `TimeReflections.lean`
were read at the pinned revision (copies in `cmteh-wardnorm-opus/release-src/`). Other release lines are cited
through rows 2201 and 2232 and were not re-read here.

RESULT: PROVED (exact at every cutoff) that every lattice Ward identity from a local change of link variables is the Schwinger–Dyson identity (SD) and that its operator N_ξ, placed at positive time, is null for the link-reflected form of ν_j, so it leaves Q_j and b_j unchanged; PROVED that no compact displacement avoids the shear sextet (Lemma A), that the row-2232 anisotropy source diag(h,−h,0,0) is not a Lie derivative of any vector field (Lemma A′), so C_j′(0) is a metric response that no Ward identity fixes, and that every Ward reading encloses its moved probe (Lemma B), so it is never a pure reflected stress–scalar element; GAVE the box-collar Ward reading Z_3X^(3)+¼Z_1X^(1)+Z_6X^(6)_R=R_j+E_j, with the trace term calibrated by the witness, the triplet bounded only by Cβ_j(1+1/a_j), and the remote shear X^(6)_R plus the breaking and probe remainders as the specific uncancelled insertions (face-count bounds only); PROVED given (MW) a reflected element ν_j((Θ_jS_j(q))K_jS_j(p))→R′≠0 with a positive lower norm, but it is the scalar momentum response, with no upper norm. FAILED: no Ward identity yields the pure stress norm, its lower bound or its upper bound. First unproved step: the matched lattice identity (MW) on these states, i.e. o(1) control of the breaking remainder V_j and the probe remainder C_j, together with remote-shear clustering and the trace coefficient Z_1; after that, the Ward-independent estimates (U) sup z_3²G_j<∞ and (L) liminf z_3²G_j>0 remain.
