# Row 2315. Integer side lengths and the aligned-flux bound

Author: Claude Opus 5.5 (laptop subagent, FINISH row 2315). No other model
checked this note. Record revision read: `d4ff54f627860b0f3dd07d1c445044dfe45ffc7c`
of `~/ym4d-lead/clone`. Primary source: `library/cmtek-aligned-twists.md`
(row 2301), lines cited as `2301:N`. Scripts, Lean file and replay log are in
`<tmp>

Notation is that of row 2301: $\epsilon=1/7688$, $\Sigma_j=(2D)^jD^{3-j}$,
$\Lambda=\lambda_3^D$, $E(M,u)=((1+u)^M+(1-u)^M)/2$, $O(M,u)=((1+u)^M-(1-u)^M)/2$.

## Summary

1. Row 2301's grid witness, its multiplicity obstruction, the seam identity
   (7)–(9) and the window $\beta D^2\le1/200000$ are all correct as stated.
   Their scopes are below.
2. **PROVED.** Integer side lengths force the sheet witness to have $D^2$
   independent copies per coarse sheet. With that many copies the implication
   holds with $q_*=1/16$ for every $D\in4\mathbb N$, $D\ge4$, and every
   $z\in(0,1)$, which may depend on $D$. A single charged sheet cannot defeat
   the budget. Each charged sheet on $\Sigma_3$ at time $D$ has the weight of a
   neutral *pair* of short sheets on $\Sigma_2$. The pairs outnumber the
   charged sheets by the factor $(4\kappa-1)/2$ per orientation.
3. **PROVED (new reduction).** For every structural model, every box and
   every $m\ne0$ with $m_i=1$, one has $0\le Z_{m,m}\le Z_{e_i,e_i}$. The
   one-bit term equals one quarter of a sum of sixteen time-$2D$ sector
   traces on the neighbouring box $\Sigma_2$.
4. **Not found.** I found no structural proof and no all-integer
   countermodel. The first unpaid comparison is a *fusion lower bound* (FUS)
   for the neutral sector of $\Sigma_2$. It says that the squared twisted
   odd-short eigenweights on $\Sigma_2$ are paid by its neutral excited
   eigenweights. Reflection positivity and axis exchange bound doubled traces
   only from above, so they do not give it. In the sheet family it holds
   because independent sheets form tensor products.

## 1. Verdicts on row 2301

**(a) Grid counterexample (2301:226–331). CHECKED (Claude, independent
character calculation).** I took the raw integrals (5) and did the explicit
eight-term Fourier transform over the temporal twists for every sector. I did
not use the $E/O$ shortcut. Exact rational arithmetic (script `sheets.py`)
gives the following at the endpoints.

| $z$ | $\theta_0^0$ | $\theta_1^0$ | $\theta_2^0$ | $\theta_3^0$ | $A$ | $5041(\theta_3^0+A)$ |
|---|---|---|---|---|---|---|
| $1/225$ | 0 | $3.95\cdot10^{-5}$ | $1.185\cdot10^{-4}$ | $7.0\cdot10^{-9}$ | $2.371\cdot10^{-4}$ | 1.195 |
| $1/220$ | 0 | $4.13\cdot10^{-5}$ | $1.240\cdot10^{-4}$ | $7.7\cdot10^{-9}$ | $2.480\cdot10^{-4}$ | 1.250 |

The computed $A$ equals the closed form (6) exactly at both points. All four
$\theta_j^0<\epsilon=1.3007\cdot10^{-4}$. The normalization is the true top
$B_0$ of the model, so the ordinary vacuum normalization is not changed. The
binding neutral bound is $\theta_2^0$, not $\theta_0^0$: in this witness
$\theta_0^0=0$ identically, because $M=1$ coarse sheet per orientation has no
pairs. Verdict: valid counterexample for deductions that use only the grid of
multiples of $D$. Lean check of the final margin $21/(2\cdot225^2)>1/5041$:
`grid_witness_margin`.

**(b) Fractional multiplicity $2+2/D$ (2301:333–359). CHECKED and
strengthened.** Reconstruction from large time powers (mpmath, 60 digits, a
guide only): $\big((1+z^{h\gamma})(1+z^h)^{2\gamma}-1\big)/z^h$ at $h=80$ is
$2.50000000003$ for $D=4$ and $2.2500059$ for $D=8$ at $z=0.3$. The exact
argument is the uniqueness lemma (U) of §3, which differs from the author's
finite arithmetic. Verdict: valid. Section 3 extends it to $\kappa$ copies
per coarse sheet. One off-grid side forces $D\mid2\kappa$. Two off-grid sides
force $D^2\mid\kappa$.

**(c) Exact seam identity (7)–(9) (2301:377–454). PROVED (re-derived).**
Flipping a plaquette's sign multiplies its Wilson weight by
$e^{-\beta\operatorname{ReTr}U_p}$. The three temporal stacks and the three
static stacks are pairwise disjoint sets of plaquettes. Hence
$F(k,m)=F(0,0)\,\mathbb E_{\mu_0}\big[\prod_{k_i=1}V_i\prod_{m_i=1}V_i^{\rm mag}\big]$.
Insert this into $Z_{m,m}=\frac18\sum_k(-1)^{k\cdot m}F(k,m)$ and factor the
sum inside the integral. Each bit gives $1+(-1)^{m_i}V_i$. Divide by
$Z_{0,0}=\frac18F(0,0)\mathbb E_{\mu_0}\prod(1+V_i)$ and use
$(1-e^{-2a})/(1+e^{-2a})=\tanh a$. This gives (7), and summing over $m\ne0$
gives (9). The identity is exact and the law $\nu_0$ is positive. The identity
is a rewriting. It does not supply the magnitude bound (8). I did not recheck
the cited sector-domination lemma (2301:379–389, from `gap-solve9-astra62.md`).

**(d) Scope of $\beta D^2\le1/200000$ (2301:456–470). PROVED (re-derived)
with its limited scope.** A temporal stack on $(2D)^3$ has $(2D)^2$
plaquettes, so $|Y_i|\le4D^2$ and $|b_m|\le\tanh(4\beta D^2)^{|m|}$. The
budget follows. At fixed $r=Da_N$ the condition means
$\beta\le a_N^2/(200000r^2)\to0$. On the October witness
$\beta_{N,P}\to\infty$. So the window is a strong-coupling statement only and
says nothing on the physical sequence.

## 2. The unit-lattice sheet family (the brief's falsifier)

**Model. PROVED.** Take integer lengths $L_0,\dots,L_3$. For each plane
$\mu<\nu$ and each transverse fine position $(x_\rho,x_\sigma)$ use an
independent two-dimensional $\mathbb Z_2$ gauge field on the
$L_\mu\times L_\nu$ torus with its own links. Its plaquette factor is
$1+z\,s_p\sigma_p$ with $0<z<1$. A twist stack of plane $\mu\nu$ meets each
sheet of that orientation in exactly one plaquette. The normalized link sums
leave only the empty and the full sheet, which is 2301's computation with
fine positions. Therefore
$$
F(n;L)=\prod_{\mu<\nu}\big(1+(-1)^{n_{\mu\nu}}z^{L_\mu L_\nu}\big)^{\kappa' L_\rho L_\sigma},
$$
with $\kappa'=1$ (or $\kappa'$ independent copies).

*Structure.* In the frame with time $0$, each temporal sheet $0i$ at
$(x_j,x_k)$ carries one $\mathbb Z_2$ holonomy. Its one-step kernel is
$K(z^{L_i})$, which is entrywise positive with eigenvalues $1$ (even) and
$z^{L_i}$ (odd under $C_i$). Every static sheet $jk$ is a scalar factor per
time slice. So
$T_m=b_m\bigotimes_i K(z^{L_i})^{\otimes\kappa'L_jL_k}$ with
$b_m=\prod_i(1+(-1)^{m_i}z^{L_jL_k})^{\kappa'L_i}$, and
$\operatorname{Tr}C^kT_m^{L_0}=F(k,m)$. The model has the following
properties on all integer boxes: positive raw integrals; invariance under
axis exchange (the formula is symmetric); one positive compact transfer per
spatial box and background for all times; integer multiplicities; a simple
ordinary top $b_0$; commuting centre flips; and reflection positivity (each
sheet is an RP two-dimensional gauge theory, and the sheets are independent).
It is a genuine all-integer structural model. It is also the unique extension
of row 2301's grid data with $\kappa=D^2\kappa'$. Uniqueness follows from steps
(i)–(ii) of §3 by induction on the number of off-grid sides: put time along an
off-grid side, and the spatial spectrum is fixed by boxes with one fewer
off-grid side. On the grid it equals
(5) with $z\to v=z^{D^2}$ and $D^2\kappa'$ copies.

**Sector traces. PROVED.**
$Z_{\chi,m}(t;L_s)=b_m^t\prod_i f_{\chi_i}(\kappa'L_jL_k,z^{tL_i})$, with
$f_0=E$ and $f_1=O$. Put $M=\kappa'D^2$ and $v=z^{D^2}$. At time $D$:

* $1+\theta_0^0=E(M,v)^3$;
* $1+\theta_2^0=E(2M,v^2)^2E(4M,v)$;
* $1+\theta_3^0+A=\sum_m(b_m/b_0)^D\prod_if_{m_i}(4M,v^2)$, with
  $(b_m/b_0)^D=R^{|m|}\le1$.

**The brief's two estimates. PROVED.** First, $E(M,v)\ge1+\binom M2v^2$
because all coefficients are nonnegative, and $(1+a)^3\ge1+3a$. Hence
$1+\theta_0^0\ge1+3\binom M2v^2$. Second, $R\le1$ and
$\sum_m\prod_if_{m_i}=\prod_i(E+O)=(1+v^2)^{12M}$. Hence
$1+\theta_3^0+A\le(1+v^2)^{12M}$. Both estimates are correct.

**Budget from $\theta_0^0$ alone. PROVED.** From $\theta_0^0\le\epsilon$ we
get $v^2\le2\epsilon/(3M(M-1))$, so $12Mv^2\le8\epsilon/(M-1)\le8\epsilon/15=:y$
for $M\ge16$. Then $\theta_3^0+A\le e^{y}-1\le y/(1-y)=1/14414$, and
$5041(\theta_3^0+A)\le5041/14414<7/20$. Lean: `theta0_y`, `theta0_margin`.

**Sharper budget from $\theta_2^0$. PROVED.** $E(4M,v)\ge1+\binom{4M}2v^2$
gives $12Mv^2\le6\epsilon/(4M-1)$. For $M\ge16$, $y\le6\epsilon/63=1/80724$,
and $5041(\theta_3^0+A)\le5041/80723<1/16$. Lean: `fine_y`, `fine_margin`.
For any copy number $\kappa\ge2$ of the coarse family, the same argument with
$4\kappa$ short sheets gives $y\le6\epsilon/7$ and
$5041(\theta_3^0+A)\le15123/26905<9/16$. Lean: `kappa_two_y`,
`kappa_two_margin`, `pair_ratio`. These bounds are uniform in $z$, so $z$ may
depend on $D$. They hold for every $D\in4\mathbb N$, $D\ge4$. The family
therefore has no unbounded sequence of failing $D$.

**Single charged sheet against its neutral pairs. PROVED.** On $\Sigma_3$ at
time $D$ a charged sheet spans area $D\cdot2D$ and has weight $v^2$. There are
$4M$ positions per direction. On $\Sigma_2$ at time $D$ a short sheet has
weight $v$, and two of them form a neutral state of weight $v^2$. There are
$\binom{4M}2$ such pairs. So the leading ratio is
$A/\theta_2^0\to12M/\binom{4M}{2}=6/(4M-1)$. The charged sheet wins only when
$4M-1<6\cdot7688/5041$, that is $M=1$. Floating scan (`kappa_scan.py`, a
guide only): for each $\kappa$, the largest $5041(\theta_3^0+A)$ subject to all
four $\theta_j^0\le\epsilon$ is

| $\kappa$ | 1 | 2 | 3 | 4 | 8 | 16 | 64 | 144 |
|---|---|---|---|---|---|---|---|---|
| sup $5041(\theta_3^0+A)$ | 1.312 | 0.562 | 0.358 | 0.262 | 0.127 | 0.062 | 0.015 | 0.007 |

The binding bound is $\theta_2^0$ in every case. The sup is reached at
$v_*=4.66\cdot10^{-3}$ when $\kappa=1$. Only $\kappa=1$ fails.

## 3. Integer lengths force $D^2$ copies

**Lemma U (uniqueness of exponential sums). PROVED.** Let
$\sum_nc_n\mu_n^h=\sum_nd_n\nu_n^h$ for all integers $h\ge h_0$. Assume both
sides converge absolutely at $h_0$ and that the atoms $\mu_n$, $\nu_n$ are
positive with only finitely many above any $\delta>0$. Then the two atomic
measures are equal. Proof: divide by the largest atom to the power $h$ and let
$h\to\infty$, using dominated convergence. This identifies the top atom and its
coefficient. Subtract it and repeat. This covers the eigenvalue lists of
positive trace-class operators, and the generalized binomial expansions below,
whose exponents lie in a discrete set.

**Theorem (copy number). PROVED.** Fix $D\ge2$, $0<z<1$ and $\kappa\in\mathbb N$.
Suppose a structural model on all integer boxes with sides at least three has
the coarse raw integrals
$G_\kappa(n;\ell)=\prod(1+(-1)^{n_{\mu\nu}}z^{\ell_\mu\ell_\nu})^{\kappa\ell_\rho\ell_\sigma}$
on every box with sides $D\ell_\mu$. Here structural means positive
trace-class transfers with integer multiplicities in every frame and raw
integrals independent of the frame. Then $D^2\mid\kappa$.

*Proof.* (i) Fix an on-grid spatial box. The grid data give
$\operatorname{Tr}T^{hD}$ for all $h$. By U they fix the spectrum of $T^D$,
hence that of $T$ by positive roots, hence $\operatorname{Tr}T^t$ for every
integer $t$. So $F$ on boxes with one off-grid side is $G_\kappa$ at
$\ell_0=t/D$. (ii) The spatial box $(D+1,\ell D,\ell'D)$ in a frame with an
on-grid time has $\operatorname{Tr}S^{hD}$ given by (i) through axis exchange.
By U its spectrum is fixed. Hence $F$ on $(t;D+1,\ell D,\ell'D)$ is $G_\kappa$
at $\ell=(t/D,\gamma,\ell,\ell')$ with $\gamma=(D+1)/D$, for every integer $t$.
(iii) Take $t=D+1$, $\ell=1$, $\ell'=h$. In the frame whose time is the
$hD$-axis, the spatial box is $(D+1,D+1,D)$ and its transfer $S''$ satisfies
$$
\operatorname{Tr}S''^{hD}=X^h(1+z^{h})^{\kappa\gamma^2}(1+z^{h\gamma})^{2\kappa\gamma},
$$
where $X^h$ collects the static planes, each with an exponent linear in $h$.
The relative atom $z$ arises only from the first factor. Its coefficient is
$\kappa(D+1)^2/D^2$, and U makes this a multiplicity of $S''^D$. Since
$\gcd(D+1,D)=1$, $D^2\mid\kappa$. The one-off-grid box $(D+1,D,D)$ already
gives $D\mid2\kappa$, which is row 2301's case $\kappa=1$. $\square$

Lean instances: `integrality_D4` and `integrality_D8` ($\kappa<D^2$ gives a
fractional multiplicity), and `one_offgrid`. With $\kappa=D^2\kappa'$ the
extension exists: it is the fine model of §2. The four $\theta_j^0$ and $A$ are
grid data. **Corollary (PROVED):** every all-integer structural model whose
grid data lie in the sheet family satisfies
$\theta_j^0\le\epsilon\ (j=0..3)\Rightarrow5041(\theta_3^0+A)<1/16$.

## 4. What the sheet family lacks, and the extra input

Hypotheses of homogeneous Wilson dynamics that the family does **not** have:
(1) shared links, since in Wilson each link lies in six plaquettes of different
orientations, while the sheets are independent; so it has no glueballs, no
string hopping or roughening, and no interaction between fluxes;
(2) the SU(2) group and its non-Abelian characters (only $\mathbb Z_2$ is
present); (3) magnetic–electric coupling, since here $T_m=(b_m/b_0)T_0$ is a
scalar multiple of $T_0$; (4) dispersion, since the charged states are flat
bands with exact degeneracy $\kappa'L_jL_k$; (5) the Wilson weight
$e^{\beta\operatorname{ReTr}U/2}$ and the October running coupling.

The extra input that the family supplies for free is tensor-product
*fusion*. If $\psi_a,\psi_b$ are odd eigenvectors on two different sheets,
then $\psi_a\otimes\psi_b$ is a neutral eigenvector with weight $w_aw_b$.
Section 6 states this as the inequality that Wilson theory must supply.

## 5. A structural reduction: one-bit domination

**Lemma (crossed reading). PROVED.** Let $m\ne0$ with $m_i=1$. Exchange the
old time with axis $i$. Old $k_i$ and $m_i$ stay electric and magnetic for the
new short axis $s$ (the old time). The old $k_\perp$ become the new static bits
$m'_\perp$. The old $m_\perp$ become fixed new temporal bits. Fourier
inversion gives
$$
Z_{m,m}=\tfrac14\sum_{\chi'_\perp,m'_\perp}(-1)^{a_m\cdot m'_\perp+b_m\cdot\chi'_\perp}
Z'_{(1,\chi'_\perp),(1,m'_\perp)},
$$
with $a_m,b_m\in\mathbb F_2^2$ fixed by $m_\perp$, and $a_m=b_m=0$ for one-bit
$m$. The unsigned sum equals $4Z_{e_i,e_i}$. The crossed sectors $Z'$ are
nonnegative, so $0\le Z_{m,m}\le Z_{e_i,e_i}$.
CHECKED: exact rationals in the sheet family for $\kappa=1,2,16$ and all seven
$m$, with the sign vectors found by search (`crossed.py`). The lemma holds for
any box and any time.

On the cube $\Sigma_3$ with spatial permutation symmetry, put
$a_1=\Lambda^{-1}Z_{e_1,e_1}(D;\Sigma_3)$. Then $3a_1\le A\le7a_1$, and in the
notation of (7)–(8), $\alpha_mb_m\le\alpha_{100}b_{100}$ for every $m\ne0$.
Inequality (8) therefore reduces to a single one-bit seam mean. Moreover
$$
a_1=\frac{H_2^2}{4\Lambda}\sum_{\chi_s=m_s=1}\ \sum_{n}w_n(\chi,m)^2,\qquad
w_n=\mu_n^D/H_2,
$$
where the sector is taken at time $D$ on $\Sigma_2$ with short axis $s$, and
$H_2^2/\Lambda\le4(1+\epsilon)$ by 2301 (2).

## 6. The first unpaid all-integer comparison

**(FUS) Fusion lower bound on the neighbouring box. OPEN.** For a uniform
$K<2647/35287\approx0.0750$:
$$
\frac{H_2^2}{4\Lambda}\sum_{\chi_s=m_s=1}\sum_nw_n(\chi,m)^2\ \le\ K\,\theta_2^0,
\qquad \theta_2^0=\sum_{n\in(0,0),\,n\ne\rm top}w_n .
$$
Together with §5, FUS implies $5041(\theta_3^0+A)\le5041\epsilon(1+7K)=:q_*<1$
(PROVED as an implication). In the sheet family FUS holds at $\kappa\ge16$
(ratio $a_1/\theta_2^0\approx0.032$ at $\kappa=16$, a floating guide), and it
fails at $\kappa=1$ (ratio $0.67$).

*Why structure does not pay it. ARGUED.* Reflection positivity and axis
exchange give $Z(2t)\le Z(t)^2$ sector by sector, and the linear crossed
identities (1)–(3). These are upper bounds on doubled traces. FUS is a lower
bound on the neutral sector by squares of charged-twisted weights. Integer
multiplicity forced it within the sheet family only because that family is a
tensor product. I found no structural argument that the neutral spectrum
contains the products $w_aw_b$. I also found no all-integer model in which it
fails. A countermodel must be non-local enough to remove the two-charge states,
and must still keep axis exchange and integer multiplicities in every frame.
The obvious non-local candidates fail as follows. A one-state-per-direction
flux, $\varphi=1\pm e^{-cL_\mu L_\nu}$, has a non-exponential static factor in
time. A pure Gaussian flux model has modular weight $1/x$, which forces a
non-integer vacuum multiplicity. An oblique ($\theta=\pi$) twist structure has
negative raw integrals. In $1+e^{-\kappa|L|}(-1)^{\rm Pf}$ the same state also
enters the neutral sector, giving $A=7\theta_3^0$. These were short hand
checks, not proofs.

**Wilson form of the residual.** By (7) and §5,
$a_1=(1+\theta_3^0)\alpha_{100}b_{100}$. The new inequality to prove at
$\beta_{N,P}$ on the October witness is
$$
(1+\theta_3^0)\,\alpha_{100}\,b_{100}\big|_{(D,\Sigma_3)}\ \le\ K\,\theta_2^0\big|_{(D,\Sigma_2)},\qquad K<2647/35287,
$$
uniformly at fixed $Da_N=r$, over arbitrarily fine good meshes, at each of
cofinally many periods. It compares the one-bit seam mean on $\Sigma_3$ with
the neutral excess on the neighbouring box $\Sigma_2$ (one side halved). A
plausible Wilson route is a Jensen (variational) lower bound
$\operatorname{Tr}P_0T^D\ge\sum_\psi\langle\psi,T\psi\rangle^D$ with trial
states built from twisted odd eigenvectors on disjoint transverse halves. That
route needs a locality or decoupling estimate for the Wilson transfer at scale
$D$. It is GUESSED and not attempted. I did no further finite computation on
the Wilson side. No physical conclusion is claimed. No step uses enlargement by
a fixed factor.

## 7. Lean record

File `R2315.lean`, SHA-256
`478e39dfebec5222963cfc644b773bf174da62913448c5885424aabc8f85a1b8`. It was
replayed on the Mac mini in `/Volumes/SANDISK SSD/lean-replay/r2315` with
Lean 4.36.0, `-j1 -M 4000`, after `memory_pressure -Q` reported 67 percent
free. Exit 0. It contains plain `decide` statements over `Nat` only. They are
finite margins and instances. The analytic steps (U, the theorem, the budgets,
the crossed lemma) are hand proofs. Verbatim axiom output:

```text
'R2315.grid_witness_margin' does not depend on any axioms
'R2315.kappa_two_y' does not depend on any axioms
'R2315.kappa_two_margin' does not depend on any axioms
'R2315.fine_y' does not depend on any axioms
'R2315.fine_margin' does not depend on any axioms
'R2315.theta0_y' does not depend on any axioms
'R2315.theta0_margin' does not depend on any axioms
'R2315.pair_ratio' does not depend on any axioms
'R2315.integrality_D4' does not depend on any axioms
'R2315.integrality_D8' does not depend on any axioms
'R2315.one_offgrid' does not depend on any axioms
```

RESULT: PROVED that integer side lengths force $D^2\mid\kappa$ copies in row 2301's sheet witness (one off-grid side gives only $D\mid2\kappa$). With those copies, the unit-lattice sheet family, which is a genuine all-integer structural model, satisfies "all four $\theta_j^0\le1/7688\Rightarrow5041(\theta_3^0+A)<1/16$" for every $D\in4\mathbb N$, $D\ge4$, and every $z$ (also $<7/20$ from $\theta_0^0$ alone; any $\kappa\ge2$ gives $<9/16$; only $\kappa=1$ fails). A single charged sheet cannot beat its $\binom{4M}{2}$ neutral pairs on $\Sigma_2$. Also PROVED for all structural models: $0\le Z_{m,m}\le Z_{e_i,e_i}$ when $m_i=1$, which reduces (8) to the one-bit seam mean, written as squared time-$D$ eigenweights on $\Sigma_2$. Row 2301's grid witness, its $2+2/D$ obstruction, (7)–(9) and the strong-coupling window were rechecked and are valid within their stated scopes. FAILED to find either a structural proof or an all-integer countermodel. The first unproved step is the fusion lower bound (FUS) on the neighbouring box $\Sigma_2$: the time-$2D$ odd-short twisted sectors must be at most $K\theta_2^0$ with $K<2647/35287$, which at $\beta_{N,P}$ reads $(1+\theta_3^0)\alpha_{100}b_{100}\le K\theta_2^0$ uniformly over meshes and periods.
