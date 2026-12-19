# Row 2318 · The Gaussian logarithm of the pinned 4D Wilson SU(2) slab

Author: Claude Opus 5.5 (laptop subagent, committee Phase M probe). Record read: `~/ym4d-lead/clone`
at `48e8e650d`, lane `.claude/science/physics-loops/ym4d-hard-route-20261030` (LANE below).
Claim checked: LANE/library/cmte-slabkernel-astra62.md (row 2212) eqs. (1)-(3), (7)-(11), (17);
application LANE/library/cmtel-wallrunning.md (row 2312) eqs. (1)-(3); prior check
LANE/library/cmtel-checkwallrunning-opus.md (row 2317) C2, C3.
Scripts: scratchpad/cmtem-slab-logarithm/ (all mine; none of the row-2212/2312/2317 code is read or imported).

(Status: complete. Sections 0-6; the RESULT line is last.)

## 0. Rejection criteria, fixed before any computation

All numerics are GUIDES (floating point). They can reject an identity; they cannot prove one.

- R1 (stationarity). Brute-force SU(2) gradient of the Wilson action at the lift, all link
  variables, theta in {0, 0.37}: max entry > 1e-12 rejects the stationarity premise.
- R2 (zero modes). Kernel dimension of the full-link Hessian (all interior spatial links and all
  temporal links) at theta in {0, 0.37}: anything other than 3(h-1)n^3 + 3 rejects "only the three
  common wall coordinates disappear" (beyond interior gauge).
- R3 (block and trace formula). F_h(n) from the brute-force Hessian in the temporal slice (rooted
  far wall) against my momentum formula (neutral + p=0 + sum of P + B_h): |difference| > 1e-8 at any
  tested box, including h = 2, 3, rejects the block or formula (9).
- R4 (mixed row, short heights). Per sector (p, q=+2), the eigenvalues of my analytic gauge-fixed
  (Feynman background gauge) block against the brute-force Hessian projected to that sector plus
  D D^* with D computed from the group action: max difference > 1e-10 rejects the block at that h.
- R5 (Faddeev-Popov identity). Per sector p != 0: second theta-derivative of
  log det A_temp - log det A_gf + 2 log det K_D, nonzero beyond 1e-7, rejects the identity.
- R6 (reflected kernels). Image sums for G_D, G_N against the matrix inverse: > 1e-12 rejects.
- R7 (abelian controls). Gaussian Maxwell response not 0 to 1e-10, or compact U(1) Wilson
  response outside [-(dim)/(2hN), 0], rejects; the U(1) value must equal my neutral-sector formula.
- R8 (annulus remainder, diagnostic). sup over 1/h <= K <= 1 of
  |B_h + q^2 (K^-3 - k^2/(4K^5))| / (K^-2 + 1/(h K^4)) growing by a factor > 1.5 per doubling of h
  over h = 16..256 flags the remainder claim (11).
- R9 (record values). n=h=4: F = -0.791454623699686; n=4, h=2: F = -0.891832837301588 (row 2212,
  line 399); cubes 8, 16, 32, 64 from row 2317/2312 GUIDE (-1.2667272316, -1.5792478275,
  -1.8564974436, ...). Disagreement > 1e-8 flags the record (not my formula, if R3 passes).

## 1. Control results (GUIDES; run after section 0 was written)

All runs: `nice`, OPENBLAS/OMP/VECLIB threads = 1, peak RSS at most 1.41 GB (grid.py at n = 256;
every other run below 0.7 GB). Logs are in scratchpad/cmtem-slab-logarithm/.

My brute-force code `brute.py` builds the Wilson action from 2x2 SU(2) matrices, with all link
variables, and takes exact first and second derivatives by inserting generators into each plaquette
word. It uses no quadratic-form formula. The theta-derivatives use a 7-point stencil (step 0.02).
`sector.py` projects that Hessian onto one sector (p, q = +2). `formula.py` evaluates my momentum
formula of section 2. `diag.py` and `grid.py` are diagnostics for section 3.

| Criterion | Result | Passed? | Log |
|---|---|---|---|
| R1 stationarity | max gradient 1.1e-16 at theta = 0.37, all 9 boxes (n,h) in {(2,2),(2,3),(3,2),(3,3),(4,2),(4,3),(3,4),(4,4),(5,2)} | yes | brute_2_2.log, brute_all.log |
| R2 zero modes | kernel dimension = 3(h-1)n^3 + 3 at theta = 0 and 0.37 in all 9 boxes; smallest nonzero eigenvalue >= 0.58 | yes | brute_all.log |
| R3 F_h(n) | brute temporal slice minus formula: at most 4.7e-11 in all 9 boxes, including h = 2, 3 and the tall boxes (2,3), (3,4) | yes | brute_all.log |
| R4 block and mixed row | spectrum of my analytic gauge-fixed block vs brute projection of Q + D D^T, all p != 0, theta = 0.37: at most 2.0e-14 for (n,h) = (3,2),(3,3),(2,3),(3,4); ghost K_D likewise | yes | sector.log |
| R5 Faddeev-Popov | log det A_temp - log det A_gf + 2 log det K_D varies by at most 3.6e-14 over theta in [-0.06, 0.37], every p != 0 | yes | sector.log |
| R5' per sector | (h/2) d^2/dtheta^2 log det A_temp(p,q) - (P + B_h)(p): at most 2.4e-9 (stencil error) | yes | sector.log |
| R6 image kernels | image sums vs matrix inverse, h in {2,3,4,7}, u in [0.003, 12]: at most 1.6e-13 | yes | sector.log |
| R7 abelian | compact U(1) Wilson F (Cartan restriction of the brute Hessian) equals my neutral formula to 2.2e-11 and lies in [-dim/(2hN), 0]; its dA/dtheta vanishes to 1.4e-14 | yes | brute_all.log |
| R8 remainder (11) | sup ratio 1.86, 2.08, 2.24, 2.63, 2.99, 3.29, 3.52, 3.69, 3.81 at h = 2,3,4,8,...,256: growth per doubling 1.03-1.14 (saturating) | no flag | diag_rem.log |
| R9 record values | F(4,4) = -0.7914546236997, F(4,2) = -0.8918328373016 (formula) and -0.79145462365, -0.89183283734 (brute); cubes 8, 16, 32: -1.2667272316, -1.5792478275, -1.8564974436 | yes | brute_all.log, diag_F.log |

The Gaussian Maxwell control needs no computation. Its quadratic form has no cosine factor, and the
background enters only the linear term, which telescopes. So its precision is independent of theta
and its F is exactly 0 (PROVED, two lines). The compact U(1) Wilson value is bounded by the
dimension count; see Lemma 7 below.

Diagnostics for section 3 (diag_rem.log): $\sup|B_h-b_\infty|\,hK^4$ over $K\ge1/h$ stays between
33 and 45 for $h=2,\dots,256$; $\sup|b_\infty-\mathrm{sing}|\,K$ over $K\le1$ stays near 1.02;
$\sup|B_h|K^2/h$ over $K<1/h$ tends to 1.333; $\sup_{K\ge1}|B_h|\le4.81$. The finite-grid closed form
(10) matches the direct derivative sum to 3e-15 (grid.log). The annulus lattice sum minus
$\log h/(2\pi^2)$ stays in $[-0.082, +0.007]$ for $2\le h\le128$, $h\le n\le 8h$ (grid.log).

Guide values of $F_h(n)+g_1\log h$ (diag_F.log; not proof inputs):

| (n,h) | 2,2 | 4,4 | 8,8 | 16,16 | 32,32 | 64,64 | 96,96 | 64,8 | 128,16 | 128,32 |
|---|---|---|---|---|---|---|---|---|---|---|
| $F+g_1\log h$ | 0.0376 | -0.2764 | -0.4942 | -0.5492 | -0.5689 | -0.5772 | -0.5798 | -0.9099 | -0.9359 | -0.9139 |

On cubes the physical $p=0$ term ($\to 4/5$) and the finite-grid derivative term ($\to -0.80$) are
each of order one and nearly cancel (diag_F.log, column "parts"). Neither may be dropped.

## 2. The physical momentum block, derived from the plaquette (PROVED, author: this row)

This derivation does not use row 2212's block or trace. It starts from the plaquette word, uses
the full link space, and reaches the block through a Faddeev-Popov identity that I prove here.
Section 1 checks every displayed matrix against my brute-force Hessian (GUIDE, R3-R5).

**Conventions.** Identify su(2) with the imaginary quaternions, $T_c=i\sigma_c$, with the
Euclidean norm, so $e^X$ has angle $|X|$ and $\operatorname{Re}\operatorname{tr}(e^X)/2=\cos|X|$.
Put $H=T_3$, $D=\operatorname{ad}H$. Then $[X,Y]=2X\times Y$ and
$\langle [X,Y],H\rangle=-\langle X,DY\rangle$. $D$ has eigenvalues $0,\pm2i$, and
$\operatorname{Ad}_{e^{cH}}$ multiplies the charge-$q$ component by $e^{iqc}$. Let $s$ be the twisted
direction ("direction 1" of the brief) and $E=\theta/h$. Sites are $(t,x)$, $0\le t\le h$,
$x\in\mathbb Z_n^3$. The wall spatial links are fixed. The free links are the spatial links at
$1\le t\le h-1$ and all temporal links $(t,x)\to(t+1,x)$, $0\le t\le h-1$. Use the left chart
$U=e^{a}C$, with background $C=B_s(t)=e^{tEH}$ on direction-$s$ spatial links and $C=1$ otherwise.
The chart has the Haar density $(\sin|a|/|a|)^2$ per link, independent of $C$, hence of $\theta$.
Let $Q_\theta$ be the Hessian (precision: action $=\tfrac12 a^TQa+\dots$) of
$S=\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/2)$ at $a=0$.

**Lemma 1 (one plaquette).** Write a plaquette word with its background factors moved to the right,
$U_P=e^{\tilde a_1}e^{\tilde a_2}e^{\tilde a_3}e^{\tilde a_4}e^{\varphi_PH}$, where $\tilde a_k$ is
$\pm a_k$ (minus for a reversed link) transported by $\operatorname{Ad}$ of the background factors
that precede it. Then
$$1-\tfrac12\operatorname{Re}\operatorname{tr}U_P=(1-\cos\varphi_P)+\sin\varphi_P\,\langle\textstyle\sum\tilde a,H\rangle
+\tfrac12\Big[\cos\varphi_P\,|\textstyle\sum_k\tilde a_k|^2-\sin\varphi_P\sum_{k<l}\langle\tilde a_k,D\tilde a_l\rangle\Big]+O(|a|^3).$$
*Proof.* BCH gives $e^{\tilde a_1}\cdots e^{\tilde a_4}=e^Z$ with
$Z=\sum\tilde a_k+\tfrac12\sum_{k<l}[\tilde a_k,\tilde a_l]+O(a^3)$. For unit quaternions
$\operatorname{Re}(e^Ze^{\varphi H})=\cos|Z|\cos\varphi-(\sin|Z|/|Z|)\sin\varphi\,(Z\cdot H)$. Expand to
second order and use $\langle[X,Y],H\rangle=-\langle X,DY\rangle$. $\square$

Only the electric $(0,s)$ plaquettes have a nonzero holonomy: $B_s(t)B_s(t+1)^{-1}=e^{-EH}$, so
$\varphi_P=-E$. The magnetic plaquettes $(s,j)$ have holonomy $B_sB_s^{-1}=1$.

**Lemma 2 (stationarity and the zero modes).** (a) For every $\theta$ the gradient of $S$ at $a=0$
vanishes in all link variables. (b) Let $\mathcal D$ be the linearized gauge action at the interior
sites, $\delta a_{y\to y'}=\omega_y-\operatorname{Ad}_C\omega_{y'}$. Then $Q_\theta\mathcal D=0$.
(c) For small $|\theta|$, $\ker Q_\theta=\operatorname{im}\mathcal D\oplus V_c$, where $V_c$ is the
3-dimensional space of constant variations of the temporal links at $t=0$. Its dimension is
$3(h-1)n^3+3$.

*Proof.* (a) By Lemma 1 the linear term is $-\sin E$ times the $H$-component of
$a_s(t,x)-a_s(t+1,x)+a_0(t,x+s)-a_0(t,x)$ (transport fixes $H$-components). The $a_s$ terms telescope
in $t$ because $a_s=0$ on both walls. The $a_0$ terms telescope in $x$. (b) $S$ is constant on gauge
orbits. Differentiate $\langle\nabla S(a),X_\omega(a)\rangle=0$ at $a=0$ in any direction $v$; the
term $\langle\nabla S(0),DX_\omega(0)v\rangle$ vanishes by (a); so $Q\,X_\omega(0)=Q\mathcal D\omega=0$.
(c) The constant $V_c$ is generated by a constant gauge transformation of the bottom wall, which
fixes its identity links; it is an exact symmetry, hence in the kernel for all $\theta$. Let $S_T$ be
the temporal slice $\{a_0(t,\cdot)=0,\ 1\le t\le h-1\}$. The temporal components of
$\mathcal D\omega$ at $t\ge1$ are $\omega_t-\omega_{t+1}$ ($\omega_h=0$), a triangular bijection, so
$S_T\oplus\operatorname{im}\mathcal D$ is the whole space. At $\theta=0$ take $a\in S_T$ with
$Q_0(a)=0$. All linearized plaquettes vanish. The $(0,i)$ plaquettes at $t\ge1$ give
$a_i(t)=a_i(t+1)$, hence $a_i(t)=a_i(h)=0$. At $t=0$ they give $(e^{ip_i}-1)\hat a_0(0)=0$ in every
momentum sector, so $a_0(0,\cdot)$ is constant. Hence $\ker Q_0\cap S_T=V_c$. For small $|\theta|$ the
kernel contains $\operatorname{im}\mathcal D\oplus V_c$ by (b) and the symmetry, and cannot be larger
by continuity of the nonzero eigenvalues. $\square$

Thus integrating the interior gauge group and the common right Haar factor removes exactly these
coordinates. The common factor of the time-line products $W_x$ is the only wall direction removed.
The constant gauge transformations of the moving wall commute with $e^{\theta H}$ only in the Cartan
direction; at the saddle their orbit is the same constant $W$, so they add no further zero mode.

**Relation to the brief's $A_\theta$.** The brief's coordinates $(v,\phi)$ are the same group
variables as $(a|_{S_T})$ with $W_x=U_0(0,x)$; the brief writes the bottom plaquette with the
effective wall link $W_xW_{x+i}^{-1}$, which is the same function. The map
$v=Y-l_t(1-T_i)\phi$ is a $\theta$-independent shear, and the nonlinear wall chart changes the
Hessian only through the gradient, which vanishes by Lemma 2(a). Any rooting of the constant mode
(fixing $\phi_o=0$ or $\sum\phi=0$) changes $\det$ by a $\theta$-independent factor, because the
kernel direction $V_c$ does not move. Hence
$$F_h(n)=\frac hN\cdot\tfrac12\,\partial_\theta^2\log\det\big(Q_\theta|_{S_T,\ \text{rooted}}\big)\big|_0 ,$$
with the sign of the real half log determinant: $-\log Z=\beta S_{\rm cl}+\tfrac12\log\det A_\theta+\dots$
and $\partial^2\log\det A=\operatorname{Tr}(A^{-1}A''-A^{-1}A'A^{-1}A')$. R3 confirms
$F_4(4)=-0.79145462365$ and $F_2(4)=-0.89183283734$ by brute force (GUIDE).

**Lemma 3 (sectors).** $Q_\theta$ commutes with spatial translations and with the global Cartan
rotation $\operatorname{Ad}_{e^{cH}}$, which fixes the background. It is therefore block diagonal in
$(p,q)$, $q\in\{0,\pm2\}$. Identify the real charged plane with $\mathbb C$ so that $D=2i$. The real
log determinant of the charged part is $\sum_p\big[\log\det A(p,+2)+\log\det A(p,-2)\big]$, with
$A(p,-2)=\overline{A(-p,+2)}$. The neutral part is $\sum_p\log\det A(p,0)$. Write
$$F=F_{\rm neu}+F^{[0]}_{\rm ch}+\frac1N\sum_{p\ne0}\sum_{q=\pm2}\frac h2\partial_\theta^2\log\det A_{\rm temp}(p,q).$$

**The charged sector forms.** Fix $q=\pm2$, $p\ne0$, $k=p_s$. Put $\psi_t=k+qtE$,
$d_t=2\sin(\psi_t/2)$ (also at half-integer $t$), $A_j=e^{ip_j}-1$, $u_\perp=\sum_{j\ne s}|A_j|^2$,
$\Omega=e^{iqE/2}$. Rotate the Fourier amplitudes by the unitary diagonal change
$$Y_s(t)=\Omega^{t}y_t,\qquad Y_j(t)=e^{-ik/2}y_j(t)\ (j\ne s),\qquad a_0(t)=e^{-ik/2}z_t ,$$
where $z_t$ sits at $t+\tfrac12$. Unitary changes do not change $\log\det$. Lemma 1 gives the
precision (twice the quadratic action) as a sum of the following terms.

- $(i,j)$ magnetic, $i,j\ne s$: $|A_iy_j-A_jy_i|^2$.
- $(s,j)$ magnetic, $1\le t\le h-1$: $|id_t\,y_j(t)-A_jy_t|^2$. The transported word gives
  $(e^{i\psi_t}-1)Y_j-A_jY_s$, and $\Omega^{-t}e^{-ik/2}(e^{i\psi_t}-1)=id_t$.
- $(0,j)$ electric, $0\le t\le h-1$: $|y_j(t)-y_j(t+1)+A_jz_t|^2$, with $y_j(0)=y_j(h)=0$.
- $(0,s)$ electric, $0\le t\le h-1$, with $y_0=y_h=0$:
$$\mathcal E_t=(\cos E-1)\big(|y_t|^2+|y_{t+1}|^2+2|z_t|^2\big)+|y_t-y_{t+1}|^2+d_{t+1/2}^2|z_t|^2
+2\operatorname{Re}\big[i d_{t+1}\bar y_tz_t-i d_t\bar y_{t+1}z_t\big].$$

*Proof of the last line.* The word is $e^{Y_s(t)}B_te^{a_0(t,x+s)}B_{t+1}^{-1}e^{-Y_s(t+1)}e^{-a_0(t,x)}$.
Its transported fluctuations are $\tilde a_1=Y_s(t)$, $\tilde a_2=e^{i\psi_t}a_0$,
$\tilde a_3=-\Omega^{-2}Y_s(t+1)$, $\tilde a_4=-\Omega^{-2}a_0$, and $\varphi=-E$. In a sector the
quadratic part of Lemma 1 is $\cos E\,|\sum\tilde a|^2+\sin E\sum_{k<l}\operatorname{Re}(\bar{\tilde a}_k\,iq\,\tilde a_l)$.
Since $|q|=2$, $\cos E+i(q/2)\sin E=\Omega$, so every pair contributes
$2\operatorname{Re}(\bar{\tilde a}_k\Omega\tilde a_l)$, and the diagonal contributes
$\cos E\sum|\tilde a_k|^2$. The six pairs give $|Y_s(t)-\Omega^{-1}Y_s(t+1)|^2$ (with the diagonal),
$[2-2\cos(\psi_t+qE/2)]|a_0|^2=d_{t+1/2}^2|a_0|^2$, and the cross terms
$2\operatorname{Re}[\bar Y_s(t)\Omega^{-1}(e^{i\psi_{t+1}}-1)a_0]$ and
$-2\operatorname{Re}[\bar Y_s(t+1)\Omega(e^{i\psi_t}-1)a_0]$. Substituting the rotation and
$e^{i\psi}-1=id\,e^{i\psi/2}$ turns both phases into the common factor $e^{i\psi_{t+1/2}/2}$, which
the rotation of $z$ absorbs. The remaining diagonal is $(\cos E-1)\sum|\tilde a_k|^2$. $\square$

**Lemma 4 (Faddeev-Popov identity, $p\ne0$).** Let $\mathcal D$ act in rotated variables. After the
unitary change $\omega\mapsto-e^{ik/2}\omega$ it is
$\mathcal D\omega=(id_t\omega_t;\ A_j\omega_t;\ \omega_{t+1}-\omega_t)$ with $\omega_0=\omega_h=0$.
Put $K_D=\mathcal D^*\mathcal D=L_D+u_\perp+\operatorname{diag}(d_t^2)$ and
$A_{\rm gf}=Q+\mathcal D\mathcal D^*$. For small $|\theta|$,
$$\log\det A_{\rm temp}(p,q)=\log\det A_{\rm gf}(p,q)-2\log\det K_D(p,q)+c(p,q,n,h),$$
with $c$ independent of $\theta$.

*Proof.* Decompose $a=\sigma+\mathcal D\omega$, $\sigma\in S_T$. The Jacobian $J$ of
$(\sigma,\omega)\mapsto a$ is block triangular with the $\theta$-independent temporal difference
map as its only nontrivial block. By Lemma 2(b), $a^*A_{\rm gf}a=\sigma^*Q\sigma+|\mathcal D^*\sigma+K_D\omega|^2$.
Integrate $e^{-a^*A_{\rm gf}a}$ over $\mathbb C^M$: the $\omega$ integral gives $\pi^m\det K_D^{-2}$
(complex variables), the $\sigma$ integral $\pi^{M-m}\det(Q|_{S_T})^{-1}$. Comparing with
$\pi^M\det A_{\rm gf}^{-1}$ gives the identity with $c=2\log|\det J|$. All forms are positive for small
$|\theta|$ by Lemma 2(c). $\square$

**Lemma 5 (the gauge-fixed block; uniform for $h\ge2$).** In the rotated variables, ordered
$(y_s;\ y_j,\ j\ne s;\ z)$,
$$A_{\rm gf}=\begin{pmatrix}K_D+2(\cos E-1)&0&M\\0&K_D\otimes I_2&0\\M^*&0&K_N+2(\cos E-1)\end{pmatrix},
\qquad K_N=L_N+u_\perp+\operatorname{diag}(d_{t+1/2}^2),$$
where $L_D$ is the Dirichlet Laplacian on the sites $1,\dots,h-1$, $L_N$ the free-end path Laplacian
on the $h$ midpoints, and the mixed row on $y_t$ is
$$(Mz)_t=i(d_{t+1}-d_t)z_{t+1/2}+i(d_t-d_{t-1})z_{t-1/2},\qquad 1\le t\le h-1 .$$

*Proof.* $|\mathcal D^*a|^2=\sum_{t=1}^{h-1}|-id_ty_t+\sum_j\bar A_jy_j(t)+z_{t-1}-z_t|^2$. Add the
plaquette terms above and collect pairs. (i) $y_j$-$y_j$: $L_D+d_t^2$ from $(0,j)$ and $(s,j)$; the
two transverse magnetic terms plus $|\sum\bar A_jy_j|^2$ give $u_\perp$ on each $y_j$ (their cross
terms cancel). (ii) $y_j$-$y_s$: $(s,j)$ gives $2\operatorname{Re}(id_tA_j\bar y_jy_t)$, the
divergence gives its negative. (iii) $y_j$-$z$: $(0,j)$ gives
$2\operatorname{Re}[A_j\bar y_j(t)(z_t-z_{t-1})]$ after re-indexing, the divergence its negative.
(iv) $z$-$z$: $d_{t+1/2}^2+2(\cos E-1)$ from $\mathcal E_t$, $u_\perp$ from $(0,j)$, $L_N$ from
the divergence (differences only across interior sites). (v) $y_s$-$y_s$: $L_D+2(\cos E-1)$ from
$\mathcal E_{t-1},\mathcal E_t$, $u_\perp$ from $(s,j)$, $d_t^2$ from the divergence. (vi)
$y_s$-$z$: the coefficient of $\bar y_t$ is $id_{t+1}z_t$ from $\mathcal E_t$, $-id_{t-1}z_{t-1}$
from $\mathcal E_{t-1}$, and $id_t(z_{t-1}-z_t)$ from the divergence; the sum is the stated row.
The computation never uses $t\pm1$ beyond the walls except through the scalars $d_0,d_h$, so the
stencil is the same at $t=1$, $t=h-1$ and for $h=2,3$. $\square$

Lemmas 4 and 5 give $\log\det A_{\rm temp}=\log\det\mathcal M+c$, where $\mathcal M$ is the
$(y_s,z)$ block: the two spectators $\log\det K_D$ cancel the ghost $-2\log\det K_D$. R4 confirms the
spectrum of this block against the brute-force projection to 2e-14 at $h=2,3,4$ (GUIDE).

**Lemma 6 (the per-momentum trace; equation (9)).** For $p\ne0$, $q=\pm2$, with
$G_D=(L_D+u)^{-1}$, $G_N=(L_N+u)^{-1}$, $u=u_\perp+4\sin^2(k/2)$, $w=2\sin k$, $w'=2\cos k$,
$(J_0z)_t=z_{t-1/2}+z_{t+1/2}$ and $t_X$ the position (sites for $D$, midpoints for $N$),
$$\frac h2\partial_\theta^2\log\det A_{\rm temp}\Big|_0=P(p)+B_h(p),$$
$$P=\frac{q^2}{2h}\partial_k\Big[w\sum_X\operatorname{Tr}(t_X^2G_X)\Big],\qquad
B_h=\frac{q^2w^2}{4h}\sum_{X,t,v}(t-v)^2G_X(t,v)^2-\frac{q^2\cos^2(k/2)}{h}\operatorname{Tr}(G_DJ_0G_NJ_0^*)-\frac1h\sum_X\operatorname{Tr}G_X .$$

*Proof.* $\partial_\theta=h^{-1}\partial_E$. At $E=0$, $M=0$ and $\mathcal M=G_D^{-1}\oplus G_N^{-1}$.
The first derivatives are $\partial_Ed_t^2=qwt$ on both diagonals and $\partial_EM=iq\cos(k/2)J_0$;
the second are $\partial_E^2d_t^2=q^2w't^2$ and $-2$ from $2(\cos E-1)$. In
$\operatorname{Tr}(\mathcal M^{-1}\mathcal M''-(\mathcal M^{-1}\mathcal M')^2)$ the products of a
diagonal and an off-diagonal first derivative have zero block trace, and $M''$ has zero block trace
against $G_D\oplus G_N$. The off-diagonal square gives $-2\operatorname{Tr}(G_DM'G_NM'^*)$. For each
diagonal use $\operatorname{Tr}(tGtG)=\operatorname{Tr}(t^2G^2)-\tfrac12\sum_{t,v}(t-v)^2G(t,v)^2$
and $\partial_kG=-wG^2$, so that
$\tfrac12[q^2w'\operatorname{Tr}(t^2G)-q^2w^2\operatorname{Tr}(t^2G^2)]=\tfrac{q^2}2\partial_k[w\operatorname{Tr}(t^2G)]$.
Divide by $h$. $\square$

This is row 2212's (9) and its block (8), now derived independently. The total-derivative split is
exact; nothing is assumed about its grid sum.

**Lemma 7 (neutral sector; abelian controls).** For $q=0$ Lemma 1 has no spin term and no transport
phase, so $A_{\rm neu}(\theta)=A_{\rm neu}(0)+(\cos(\theta/h)-1)\,\mathcal E_s$, where $\mathcal E_s$ is
the $(0,s)$ electric energy, $0\le\mathcal E_s\le A_{\rm neu}(0)$. Hence
$$F_{\rm neu}=-\frac1{2hN}\operatorname{Tr}\big(A_{\rm neu}(0)^{-1}\mathcal E_s\big)\in\Big[-\frac{3(h-1)n^3+n^3-1}{2hN},0\Big]\subset[-\tfrac32,0].$$
By Lemma 4 at $q=0$ (ghost independent of $\theta$) it equals
$-\frac1{2hN}\big[\sum_{p\ne0}\big(\sum_{j\ge1}\frac{\lambda^D_j}{\lambda^D_j+u}+4\sin^2\tfrac k2\operatorname{Tr}G_N\big)+(h-1)\big]$,
so in fact $-1\le F_{\rm neu}\le0$. The neutral sector is the Cartan restriction, which is the compact
U(1) Wilson theory: $F^{U(1)}_{\rm Wilson}=F_{\rm neu}$, bounded, no logarithm. Gaussian Maxwell
replaces $\cos E$ by 1: $F^{\rm Maxwell}=0$ exactly.

**Lemma 8 (charged $p=0$; equation (17)).** At $p=0$ the charged $a_0(0)$ lies in $V_c$ and is
removed. The blocks are $L_D+2(\cos E-1)$ for $y_s$, with determinant $\sin(\theta)/\sin(\theta/h)$,
and $L_D+\operatorname{diag}(4\sin^2(qtE/2))$ for each of the two transverse $y_j$. Using
$L_D^{-1}(t,t)=t(h-t)/h$ and $\sum_{t=1}^{h-1}t^3(h-t)=h(h^2-1)(3h^2-2)/60$,
$$F^{[0]}_{\rm ch}=\frac hN\Big[16\sum_{t=1}^{h-1}\frac{t^2}{h^2}\frac{t(h-t)}h-\frac13(1-h^{-2})\Big]
=\frac{(h^2-1)(12h^2-13)}{15\,h\,n^3}\in\Big[0,\frac45\frac{h^3}{n^3}\Big].$$
This agrees with row 2212's (17) and gives its leading $4h^3/(5n^3)$ exactly.

## 3. The summable remainder and the logarithm (PROVED, author: this row)

Throughout, $C$ denotes absolute constants (independent of $n,h,p$), and $\Lambda$ is the centred grid
$\{2\pi m/n:\ m\in(-n/2,n/2]\}^3$, $K=|p|$ for $p\in\Lambda$. Elementary facts:
$u=\sum_i4\sin^2(p_i/2)$ satisfies $(4/\pi^2)K^2\le u\le K^2$, $u\le12$. Put
$\omega=2\operatorname{arsinh}(\sqrt u/2)$, $\rho=e^{-\omega}$. Then $c_1K\le\omega\le K$,
$\omega\le\omega_{\max}=2\operatorname{arsinh}\sqrt3$, $\sinh\omega\ge\omega$ and
$1-\rho^2\ge c_2\,\omega$ (concavity). Also $w^2=4\sin^2k\le4K^2$.

**Lemma 9 (line Green function and reflected kernels).** On $\mathbb Z$,
$g_r=\rho^{|r|}/(2\sinh\omega)$ solves $(2+u)g_0-2g_1=1$ and $(2+u)g_r-g_{r+1}-g_{r-1}=0$, $r\ne0$,
because $2+u=2\cosh\omega$. The interval kernels are the odd and even reflections about $0$ and $h$:
$$G_D(t,v)=\sum_{l\in\mathbb Z}\big[g_{t-v+2lh}-g_{t+v+2lh}\big],\qquad
G_N(t,v)=\sum_{l\in\mathbb Z}\big[g_{t-v+2lh}+g_{t+v+2lh}\big],$$
with $t,v$ sites $1..h-1$ for $D$ and midpoints $\tfrac12..h-\tfrac12$ for $N$. Odd reflection gives
zero at $t=0,h$ (Dirichlet). Even reflection gives $y(-\tfrac12)=y(\tfrac12)$ and
$y(h+\tfrac12)=y(h-\tfrac12)$, which is the free-end row $(1+u)y_{1/2}-y_{3/2}$ of $L_N+u$. The
series converge for $\omega>0$. (R6 checks them numerically to 1.6e-13.) If $\omega h\ge c_1$, then
with $R_X=G_X-g_{t-v}$,
$$|R_X(t,v)|\le\frac{C}{\omega}\big(\rho^{t+v}+\rho^{2h-t-v}\big),\qquad |G_X(t,v)|\le\frac C\omega\rho^{|t-v|}.$$
*Proof.* For $l\ne0$, $|t-v+2lh|\ge2|l|h-|t-v|$, and $2h-|t-v|\ge\max(t+v,2h-t-v)$ for $t,v\in[0,h]$.
The reflected terms have exponents $t+v+2lh$ ($l\ge0$) and $2|l|h-t-v$ ($l\le-1$). Sum the geometric
series; the factor $(1-\rho^{2h})^{-1}\le(1-e^{-2c_1})^{-1}$. $\square$

**Lemma 10 (the bulk integrand, exactly).** Put
$M_2=\sum_rr^2g_r^2=\cosh\omega/(8\sinh^5\omega)$,
$S_{\rm spin}=\sum_rg_r(2g_r+g_{r+1}+g_{r-1})=(1+\cosh\omega)/(2\sinh^3\omega)$,
and $g_0=1/(2\sinh\omega)$, all from the geometric series. With $\sinh\omega=\sqrt{u(1+u/4)}$ and
$\cosh\omega=1+u/2$, the line integrand
$b_\infty(p)=\tfrac12q^2w^2M_2-q^2\cos^2(k/2)S_{\rm spin}-2g_0$ is
$$b_\infty=\frac{q^2\sin^2k\,(1+u/2)}{4[u(1+u/4)]^{5/2}}-\frac{q^2\cos^2(k/2)}{u^{3/2}(1+u/4)^{1/2}}-\frac1{[u(1+u/4)]^{1/2}} .$$
For $K\le1$: $u=K^2+O(K^4)$, $\sin^2k=k^2+O(k^4)$, $\cos^2(k/2)=1+O(k^2)$, hence
$$\Big|b_\infty(p)+q^2\Big(K^{-3}-\frac{k^2}{4K^5}\Big)\Big|\le\frac CK .$$
The first term of $b_\infty$ is the orbital (diamagnetic) part, the second the spin part. For
$K\ge1$, $|b_\infty|\le C$ since $u\ge4/\pi^2$.

**Lemma 11 (both ends; equation (11)).** If $K\ge1/h$ then $|B_h(p)-b_\infty(p)|\le C/(hK^4)$.

*Proof.* $\omega h\ge c_1$, so Lemma 9 applies. (Orbital) Let $O_X=\sum_{t,v\in X}(t-v)^2G_X^2$. Then
$O_X-|X|M_2$ consists of (a) $\sum(t-v)^2(2g_{t-v}R_X+R_X^2)$ and (b) minus the line pairs with
$t\in X$, $v\notin X$. For (b), pairs with $t-v=m$ number at most $m$ at each end, so (b) is at most
$2\sum_mm^3g_m^2\le C\omega^{-2}(1-\rho^2)^{-4}\le C\omega^{-6}$. For (a), near the lower end
$g|R|\le C\omega^{-2}\rho^{2\max(t,v)}$ and $R^2\le C\omega^{-2}\rho^{2(t+v)}$, and
$\sum_{t,v\ge0}(t-v)^2\rho^{2\max(t,v)}\le\sum_M(M+1)^3\rho^{2M}\le C\omega^{-4}$; the upper end is
the same after reflection $t\mapsto h-t$. So $|O_X-|X|M_2|\le C\omega^{-6}$. With $|X_D|+|X_N|=2h-1$,
$$\Big|\frac{q^2w^2}{4h}\Big(\sum_XO_X-2hM_2\Big)\Big|\le\frac{CK^2}{h}(\omega^{-6}+\omega^{-5})\le\frac C{hK^4}.$$
(Spin) $T=\operatorname{Tr}(G_DJ_0G_NJ_0^*)=\sum_{t,t'}G_D(t,t')\sum_{\sigma,\sigma'=\pm1/2}G_N(t'+\sigma',t+\sigma)$.
Replacing $G_D,G_N$ by $g$ and summing $t'$ over all of $\mathbb Z$ gives $(h-1)S_{\rm spin}$. The
errors are sums of $|R|\cdot|G|$ and of line products with $t'$ outside, each bounded by
$C\omega^{-2}\sum_{t,t'\ge0}\rho^{|t-t'|+t+t'}\le C\omega^{-4}$ (the half-step offsets cost
$e^{\omega_{\max}}$). So $|T-hS_{\rm spin}|\le C\omega^{-4}+S_{\rm spin}\le C\omega^{-4}$, and the
spin error is $\le C/(hK^4)$. (Contact) $|\operatorname{Tr}G_X-|X|g_0|\le\sum_t|R_X(t,t)|\le C\omega^{-2}$,
so the contact error is $\le C/(hK^2)\le C/(hK^4)$. $\square$

Together with Lemma 10, for $1/h\le K\le1$:
$$B_h(p)=-q^2\Big(K^{-3}-\frac{k^2}{4K^5}\Big)+O\Big(K^{-1}+\frac1{hK^4}\Big),$$
which is row 2212's (11) with a smaller lattice remainder ($K^{-1}$ in place of $K^{-2}$). The
diagnostics in section 1 give $\sup|B_h-b_\infty|hK^4\approx40$ and $\sup|b_\infty-{\rm sing}|K\approx1.02$.
For $K\ge1$, $|B_h|\le C$.

**Lemma 12 (low region).** If $0<K<1/h$ then $|B_h(p)|\le Ch/K^2$.

*Proof.* $\lambda^D_j,\lambda^N_j\ge4j^2/h^2$, so $\|G_D\|\le h^2/4$,
$\operatorname{Tr}G_D\le Ch^2$, $\operatorname{Tr}G_N\le u^{-1}+Ch^2\le CK^{-2}$ (as $h^2<K^{-2}$).
Orbital: $\sum(t-v)^2G_X^2\le h^2\operatorname{Tr}G_X^2\le h^2(u^{-2}+Ch^4)$, times
$q^2w^2/(4h)\le CK^2/h$, gives $\le C(h/K^2+h^5K^2)\le Ch/K^2$. Spin:
$J_0G_NJ_0^*\ge0$ and $\|J_0\|\le2$, so $0\le T\le\|G_D\|\,4\operatorname{Tr}G_N\le Ch^2K^{-2}$; times
$q^2/h$. Contact: $h^{-1}\sum\operatorname{Tr}G_X\le C/(hK^2)+Ch$. $\square$

**Lemma 13 (the finite-grid derivative; equation (10)).** Let $c^X_j=\langle e^X_j|t_X^2|e^X_j\rangle\in[0,h^2]$
for the normalized eigenvectors of $L_X$ (independent of $p$), $a=\lambda^X_j+u_\perp=2(\cosh\zeta-1)$,
$f_a(k)=2\sin k/(a+2-2\cos k)$, $\alpha(z)=e^{-z}/(1-e^{-z})^2=[4\sinh^2(z/2)]^{-1}$. Then
$w\operatorname{Tr}(t_X^2G_X)=\sum_jc^X_jf_{a}(k)$ and, exactly,
$$\frac1N\sum_{p\ne0}P(p)=\frac{q^2}{2hN}\Big[\sum_{p_\perp}\sum_{X,j:\,a>0}c^X_j\,2n^2\alpha(n\zeta)
-\sum_{X,j:\,\lambda_j>0}c^X_j\frac2{\lambda^X_j}-c^N_0\frac{n^2-1}6\Big].$$
*Proof.* $\log(2\cosh\zeta-2\cos k)=\zeta-2\sum_{l\ge1}e^{-l\zeta}\cos(lk)/l$; so
$f_a=2\sum_le^{-l\zeta}\sin lk$, $f_a'=2\sum_lle^{-l\zeta}\cos lk$, and the full $k$-grid sum keeps
$l\in n\mathbb Z$: $\sum_kf_a'(k)=n\cdot2n\alpha(n\zeta)$. The sector $p=0$ is excluded: at
$p_\perp=0$ remove $k=0$, where $f_a'(0)=2/a=2/\lambda_j$. For $p_\perp=0$, $X=N$, $j=0$ ($a=0$),
$f_0'=-\tfrac12\csc^2(k/2)$ and $\sum_{m=1}^{n-1}\csc^2(\pi m/n)=(n^2-1)/3$. $\square$

*Bound.* With $c_j\le h^2$, $\zeta\ge c\sqrt a\ge c(j/h+|v|/n)$ for the folded transverse index
$v\in\mathbb Z^2$, and $\alpha(z)\le\min(z^{-2},Ce^{-z})$: for $n\ge h$ the first term is at most
$(q^2h/n)\sum_{(j,v)\ne0}\alpha(c(j+|v|))\le C\,h/n$. The $k=0$ subtraction is at most
$Cq^2h^{-1}N^{-1}h^2\sum_jh^2/j^2\le Ch^3/n^3$. The punctured constant line is
$q^2(4h^2-1)(n^2-1)/(144\,h\,n^3)\le Ch/n$ (here $c^N_0=(4h^2-1)/12$). Hence
$|\frac1N\sum_{p\ne0}P|\le C(h/n+h^3/n^3)$. It is not zero: on cubes it tends to about $-0.80$ per
the guide table, so "setting the derivative sum to zero" would change $F$ by order one. (grid.log
checks the closed form against the direct sum to 3e-15.)

**Lemma 14 (lattice sums).** (a) For $r\ge1/n$, $\#\{p\in\Lambda:r\le K<2r\}\le C(nr)^3$, and
$K\ge2\pi/n$ on $\Lambda\setminus0$. (b) For $n\ge h\ge2$,
$$S:=\frac1N\sum_{p\in\Lambda,\ 1/h\le K\le1}K^{-3}=\frac{\log h}{2\pi^2}+O(1),\qquad
\frac1N\sum_{p\in\Lambda,\ 1/h\le K\le1}\frac{k^2}{K^5}=\frac S3 .$$
*Proof.* (a) Disjoint cubes of side $2\pi/n$ around the points fit in a ball of radius $Cr$. (b) The
second identity holds because the grid and the annulus are invariant under permutations of
coordinates, and $\sum_ip_i^2=K^2$. For the first, let $\delta=\pi\sqrt3/n$ (cell half-diagonal),
$r_*=2\delta$. Points with $K<r_*$ number at most $C$ and each contributes $\le(2\pi)^{-3}$. For
$K\ge r_*$ the cell $p+[-\pi/n,\pi/n]^3$ has volume $(2\pi)^3/N$ and $|p'|\ge K/2$ on it, so
$N^{-1}K^{-3}=\int_{\rm cell}|p'|^{-3}d^3p'/(2\pi)^3+O(N^{-1}n^{-1}K^{-4})$; the errors sum to
$\le(C/n)\sum_{\rm shells}r^{-1}\le C/(nr_*)\le C$. The union of these cells differs from the annulus
only within $\delta$ of the spheres $K=1/h$, $K=1$ and inside $K\le2r_*$. The first costs
$\le C\delta/\max(1/h,r_*)\le C$, the second $\le C/n$, and the third
$\le C\log_+(2r_*h)\le C\log(4\pi\sqrt3)$ because $h\le n$. Finally
$\int_{1/h\le K\le1}K^{-3}d^3K/(2\pi)^3=4\pi\log h/(8\pi^3)$. (Small $n$, where the cells are large,
is covered because all terms are then bounded.) $\square$

The condition $n\ge h$ enters only in the third error and in Lemma 13. For $n\ge ch$ the same proof
works with constants depending on $c$. For $n\ll h$ it fails, as it must: $F^{[0]}_{\rm ch}\sim\frac45(h/n)^3$.

**Theorem (equation (7), uniform).** There is an absolute constant $C_W$ such that
$$|F_h(n)+g_1\log h|\le C_W\qquad\text{for all integers } n\ge h\ge2,\qquad g_1=\frac{11}{3\pi^2}.$$
In particular it holds on the cube $n=h=s$ for every $s\ge2$.

*Proof.* By Lemmas 3-8,
$F=F_{\rm neu}+F^{[0]}_{\rm ch}+\frac2N\sum_{p\ne0}(P+B_h)$ (both charges give the same values,
$q^2=4$). $|F_{\rm neu}|\le1$ (Lemma 7), $0\le F^{[0]}_{\rm ch}\le4/5$ (Lemma 8), and
$|\frac2N\sum P|\le C$ (Lemma 13). Split $\frac1N\sum_{p\ne0}B_h$ by $K<1/h$, $1/h\le K\le1$, $K>1$.
The low part is $\le\frac CN\sum_{K<1/h}h/K^2\le Ch\sum_{\rm shells\ }r\le C$ (Lemmas 12, 14a). The
outer part is bounded by Lemma 11 and $|b_\infty|\le C$. On the annulus,
$B_h=-q^2(K^{-3}-k^2/(4K^5))+e(p)$ with $|e|\le C(K^{-1}+1/(hK^4))$, and
$\frac1N\sum|e|\le C\sum_{\rm shells\ }(nr)^3n^{-3}(r^{-1}+h^{-1}r^{-4})\le C+Ch^{-1}\cdot h\le C$,
with dyadic shells starting at $\max(1/h,2\pi/n)$. The main part is
$-q^2(1-\tfrac1{12})S=-\tfrac{11}{12}q^2\big(\frac{\log h}{2\pi^2}+O(1)\big)$ by Lemma 14(b). Summing
the two charges: $-2\cdot4\cdot\frac{11}{12}\cdot\frac{\log h}{2\pi^2}=-\frac{11}{3\pi^2}\log h$. $\square$

The proof gives an existence constant. I did not track its value. The guide values in section 1
give $F+g_1\log h\in[-0.94,0.04]$ on the tested boxes; those numbers are not proof inputs.

## 4. Verdicts

| Step | Verdict | Evidence |
|---|---|---|
| Block: physical momentum block, ghost, spectators, mixed row (8), temporal midpoints, charges $0,\pm2$, $p=0$ sector (17), zero modes | **HOLDS.** PROVED here by an independent route (plaquette expansion, full link space, Faddeev-Popov identity, explicit $Q+\mathcal D\mathcal D^*$). The mixed stencil is the same at every interior site and for $h=2,3$; no boundary stencil changes. Exactly three wall coordinates (the common right factor) leave, besides interior gauge. | Lemmas 1-8; R2, R3, R4, R5 (GUIDES) |
| Sign and normalization of (3) | **HOLDS.** $F=\frac hN\cdot\frac12\partial_\theta^2\log\det A_\theta=\frac h{2N}\operatorname{Tr}(GC-GBGB)$, from $-\log Z=\beta S+\frac12\log\det A+\dots$ | section 2, "Relation to the brief's $A_\theta$" |
| Annulus remainder (11) | **HOLDS**, with a sharper lattice term: $B_h=-q^2(K^{-3}-k^2/(4K^5))+O(K^{-1}+1/(hK^4))$ on $1/h\le K\le1$; bounded for $K\ge1$; $O(h/K^2)$ for $K<1/h$. | Lemmas 9-12; R6, R8 (GUIDES) |
| Finite grid (10), punctured constant line, actual $p=0$ | **HOLDS.** Exact closed form; normalized cost $O(h/n+h^3/n^3)$; nonzero (about $-0.80$ on large cubes) and offset by the physical $p=0$ term ($\to4/5$). | Lemma 13, Lemma 8; grid.log |
| Cube coefficient (7) | **HOLDS** on every cube $s\ge2$, and the same proof is **uniform for all integers $n\ge h\ge2$** (for $n\ge ch$ with $c$-dependent constant). Coefficient $g_1=11/(3\pi^2)$ from $\sum_qq^2=8$, angular factor $1-1/12$, radial factor $1/(2\pi^2)$. | Lemma 14, Theorem |

No identity failed, so no correction was needed. Two remarks on row 2212's text: its lattice
remainder in (11) can be improved from $K^{-2}$ to $K^{-1}$ (not needed); and its mixed-row argument
for $h=2$ ("embedding in a longer interval") is unnecessary, since Lemma 5 gives the stencil
directly at every $h\ge2$.

**The certified decrement.** Row 2312's comparison (2), $H_b(s)=b+F(s)+o(1)$ when
$s^{15}L_b^3/b\to0$, was CHECKED by Claude Opus 5.5 in row 2317 (C3) and does not use (7). With the
Theorem at cubes, for $p=\lfloor\beta^{1/30}\rfloor\ge2$ (so $\beta\ge2^{30}$) and
$r=\lfloor(\beta/L_\beta^4)^{1/15}\rfloor$, $L_\beta=\log(2+\beta)$, at the same Wilson coupling:
$$H_\beta(p)-H_\beta(r)=g_1\log(r/p)+\Delta,\qquad|\Delta|\le2C_W+o(1),$$
$$\log(r/p)=\tfrac1{30}\log\beta-\tfrac4{15}\log L_\beta+o(1),\quad\text{so}\quad
H_\beta(p)-H_\beta(r)=\frac{11}{90\pi^2}\log\beta-\frac{44}{45\pi^2}\log\log(2+\beta)+O(1).$$
Since $\log(r/p)\to\infty$, this exceeds $c\log(r/p)$ for any fixed $c<g_1$ once $\beta$ is large.
This is the decrement row 2312's (3) states; its only uncited input, (1), is now proved in this
row. The value of $C_W$ is not computed, so no explicit $\beta$ threshold follows.

## 5. Status labels and provenance

- PROVED (complete written proof in this row, author Claude Opus 5.5): Lemmas 1-14 and the Theorem.
  This is a second derivation of row 2212's analytic steps, by a different provider and a
  different route (direct plaquette expansion and a proved Faddeev-Popov identity, instead of
  row 2212's stationarity composition $A_{\rm gf}D_B=D_BK_D$). It has not had a line-by-line check
  by another model.
- Prior status (row 2317, C2, lines 113-144 and 288-292 of its file): coefficient arithmetic, sign,
  remainder power counting and finite values had been checked; row 2212's per-momentum formula (9),
  its block (8) and the line-kernel expansion (11) had not. This row supplies those two analytic
  steps (Lemmas 1-8 and 9-12) by a separate derivation.
- CHECKED by me numerically (GUIDES, floating point, independent implementation): R1-R9, section 1.
  The brute-force code shares no code or formula with rows 2212, 2312, 2317.
- CITED: row 2312 eq. (2) (LANE/library/cmtel-wallrunning.md lines 37-43, proof lines 60-130),
  checked by row 2317 (LANE/library/cmtel-checkwallrunning-opus.md lines 146-197). Used only for the
  decrement in section 4.
- Not used as evidence: the universal continuum beta-function coefficient, and finite-size fits.
  They agree with $g_1$ but settle neither analytic step.
- Lean: no exact finite computation is a step of these proofs (the sums in Lemmas 8 and 13 are
  identities in $h,n$, proved by hand), so no Lean job was run.

## 6. Scope

This row concerns the Gaussian coefficient $F_h(n)$ only. It says nothing about the interacting
remainder beyond citing row 2312's (2), about the superpolynomial carry (row 2312's (9), (14)),
about longer widths, or about the mass gap.

RESULT: PROVED (author Claude Opus 5.5, by an independent derivation; no second-model line check yet) that $|F_h(n)+\frac{11}{3\pi^2}\log h|\le C_W$ with an absolute existence constant for all integers $n\ge h\ge2$, so in particular on every cube; the block (8)-(9) with ghost cancellation, the mixed row at every $h\ge2$, the zero-mode count (exactly the three common wall coordinates), the $p=0$ term (17) in closed form $(h^2-1)(12h^2-13)/(15hn^3)$, the both-ends remainder (11) (sharpened to $O(K^{-1}+1/(hK^4))$), and the finite-grid derivative (10) with cost $O(h/n+h^3/n^3)$ all HOLD; brute-force SU(2) numerics (GUIDES) agree with the derived formula to 5e-11 at $h=2,3,4$ and with the record values. Nothing failed. With row 2312's (2) this certifies $H_\beta(p)-H_\beta(r)=\frac{11}{90\pi^2}\log\beta-\frac{44}{45\pi^2}\log\log(2+\beta)+O(1)$ for $p=\lfloor\beta^{1/30}\rfloor$, $r=\lfloor(\beta/\log^4(2+\beta))^{1/15}\rfloor$. First unproved step: none inside this calculation; the value of $C_W$ is not computed, and outside it row 2312's (9) remains open.
