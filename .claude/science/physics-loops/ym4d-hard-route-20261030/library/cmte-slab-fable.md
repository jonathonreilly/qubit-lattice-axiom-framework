# FINISH row 2198 — finite Wilson slab, one-loop twist response retained by a finite-range response field

Status: COMPLETE as a Gaussian-measure method test (2026-12-05). The file was created with the first write and extended as the work proceeded. The answer to the brief is collected in §8; the RESULT line is last.

Labels used: PROVED, CHECKED (by whom), ARGUED, GUESSED, CITED (file:line).
Floating-point output is a guide and is labelled NUMERIC; it is never a proof step.

Author: Claude Fable 5.2 (laptop subagent). No other model checked this note. Scripts: `cmte-slab-fable/` beside this file.

## 0. Scope in one paragraph

This note is a **Gaussian-measure method test**. It computes, on the discrete SU(2) Wilson slab with the stated walls, the order-$\beta^0$ term $H_1(D,n)$ of $H(D)=\beta+H_1(D,n)+O(1/\beta)$ (fixed $n$, $D$; $\beta\to\infty$ first). It then builds an explicit linear, covariant response field, truncates it to spatial range $R=cd$, and computes the part of the Gaussian decrement $H_1(d)-H_1(bd)$ that the truncated field still certifies. Nothing here bounds the interacting Wilson measure at any finite $\beta$.

## 1. The joint quadratic form (PROVED by hand; CHECKED by the author's two programs on different data paths, §4; no second party)

### 1.1 Variables, walls, background

Sites $(x,t)$, $x\in\mathbb Z_n^3$, $t=0,\dots,D$. Temporal links $V(x,t)$, $t=0,\dots,D-1$, are free. Spatial links $U_i(x,t)$ are free for $1\le t\le D-1$. Walls: $U_i(x,0)=1$; $U_i(x,D)=1$ for $i\ne s$; $U_s(x,D)=e^{\theta X}$. Unit quaternions; $\tfrac12\operatorname{Re}\operatorname{tr}U=\operatorname{Re}q$; the Wilson metric on imaginary quaternions is the Euclidean one. $Z_D(\theta)$ is the Haar integral of $\exp[-\beta\sum_p(1-\operatorname{Re}U_p)]$ over the free links, and $H(D)=(D/n^3)\,\partial_\theta^2[-\log Z_D]_{\theta=0}$.

Background: $U_s(x,t)=B_t:=e^{\theta tX/D}$, all other links $1$. Every $(t,s)$ plaquette is $P=e^{fX}$, $f=\theta/D$; all other plaquettes are $1$. Classical action $n^3D(1-\cos(\theta/D))$, so the classical term of $H$ is $\beta$ at every $D$.

Chart: $U_i(x,t)=e^{u_i(x,t)}B_{i,t}$, $V(x,t)=e^{z(x,t)}$, with $u,z$ imaginary quaternions. The Haar density in this chart does not depend on $\theta$.

### 1.2 One plaquette

Every plaquette word is $e^{w_1}e^{w_2}e^{-w_3}e^{-w_4}P$ after transport of the tangents to the base point. With $C=w_1+w_2-w_3-w_4$ and $\sigma=(+,+,-,-)$,
$$
1-\operatorname{Re}(\cdots)=1-\cos f+(C\cdot X)\sin f+\tfrac12\cos f\,|C|^2+\sin f\sum_{i<j}\sigma_i\sigma_j\,(w_i\times w_j)\cdot X+O(w^3).
$$
Proof: $e^{a_1}e^{a_2}e^{a_3}e^{a_4}=1+C+\tfrac12C^2+\tfrac12\sum_{i<j}[a_i,a_j]+O(3)$; $\operatorname{Re}(vP)=-(v\cdot X)\sin f$ and $\operatorname{Re}(v^2P)=-|v|^2\cos f$ for imaginary $v$; $\tfrac12[a,b]=a\times b$.

The transported tangents are:

| plaquette | $w_1$ | $w_2$ | $w_3$ | $w_4$ | $P$ |
|---|---|---|---|---|---|
| $(t,s)$ at $(x,t)$ | $z(x,t)$ | $u_s(x,t{+}1)$ | $\mathrm{Ad}_{B_{t+1}}z(x{+}s,t)$ | $\mathrm{Ad}_Pu_s(x,t)$ | $e^{\theta X/D}$ |
| $(t,j)$, $j\ne s$ | $z(x,t)$ | $u_j(x,t{+}1)$ | $z(x{+}j,t)$ | $u_j(x,t)$ | $1$ |
| $(s,j)$ at time $t$ | $u_s(x)$ | $\mathrm{Ad}_{B_t}u_j(x{+}s)$ | $u_s(x{+}j)$ | $u_j(x)$ | $1$ |
| $(j,l)$, $j,l\ne s$ | $u_j(x)$ | $u_l(x{+}j)$ | $u_j(x{+}l)$ | $u_l(x)$ | $1$ |

The linear term $\sum_p(C\cdot X)\sin f$ telescopes to zero: the $X$-components are not rotated, $\sum_x(z(x)-z(x+s))=0$ and $\sum_t(u_s(t+1)-u_s(t))=u_s(D)-u_s(0)=0$. So the background is critical for every $\theta$ and the score has no linear part. With a non-harmonic lift the score would have a linear part of size $\beta$, and cubic vertices would enter at order $\beta^0$; the Gaussian measure alone would then not be enough.

### 1.3 Colour sectors and the three kinds of term

Split a tangent into its neutral part (along $X$) and its charged part, written as the complex number $a=a^1+ia^2$ in the plane perpendicular to $X$. $\mathrm{Ad}_{e^{\phi X}}$ multiplies the charged part by $e^{2i\phi}$ (charge $q=2$, $c_H=2q^2=8$) and $(a\times b)\cdot X=\operatorname{Im}(\bar ab)$. The two sectors decouple for all $\theta$. Put $c_t=e^{2i\theta t/D}$, $p=e^{2i\theta/D}$. In spatial Fourier modes $e^{ik\cdot x}$, $k\in(2\pi/n)\mathbb Z^3$, $e_j=e^{ik_j}$, the charged form is $Q=\tfrac12\sum_kv_k^\dagger A_\theta(k)v_k$ with $v=(z_0,\dots,z_{D-1};u_{i,t})$, $u_{i,0}=u_{i,D}=0$, and
$$
\begin{aligned}
v^\dagger A_\theta v=\sum_{t=0}^{D-1}\Big\{&\cos\tfrac\theta D\,\big|z_t(1-c_{t+1}e_s)+u_{s,t+1}-p\,u_{s,t}\big|^2
+\sum_{j\ne s}\big|z_t(1-e_j)+u_{j,t+1}-u_{j,t}\big|^2\\
&+2\sin\tfrac\theta D\,\operatorname{Im}\big[\bar z_tu_{s,t+1}-c_{t+1}e_s|z_t|^2-p\,\bar z_tu_{s,t}-c_{t+1}e_s\,\bar u_{s,t+1}z_t-p\,\bar u_{s,t+1}u_{s,t}+\bar c_{t+1}\bar e_sp\,\bar z_tu_{s,t}\big]\Big\}\\
+\sum_{t=1}^{D-1}\Big\{&\sum_{j\ne s}\big|u_{s,t}(1-e_j)-u_{j,t}(1-c_te_s)\big|^2+\big|u_{j,t}(1-e_l)-u_{l,t}(1-e_j)\big|^2_{\,j<l,\ j,l\ne s}\Big\}.
\end{aligned}\tag{1.1}
$$
The neutral form is (1.1) with all phases $c,p$ set to $1$, the $\sin$ line deleted, and the factor $\cos(\theta/D)$ kept on the $(t,s)$ squares.

- **Orbital terms**: the $\theta$-dependence of the covariant differences ($c_t$, $p$) and of $\cos(\theta/D)$.
- **Spin term**: the $\sin(\theta/D)$ line. It contains a temporal–temporal bracket ($-\operatorname{Im}(c_{t+1}e_s)|z_t|^2$), a spatial–spatial bracket and four temporal–spatial brackets.
- **Mixed terms**: every $z$–$u$ entry of $A_1=\partial_\theta A_\theta|_0$, from both lines. For a general profile $b_t$ ($c_t=e^{2i\theta b_t}$, $\Delta=b_{t+1}-b_t$, $\bar b=(b_t+b_{t+1})/2$) the one-temporal-one-spatial part of the score per $(t,s)$ plaquette is $2\Delta\operatorname{Im}(\bar z\,\tfrac{u^++u^-}2)-2\bar b\operatorname{Im}(\bar z'(u^+-u^-))$. This is row 2060's equation (1) at $r=0$ ($\langle Jz,u\rangle=2\operatorname{Im}(\bar zu)$), up to that row's symmetric chart.

All three are kept in the one matrix $A_\theta(k)$; nothing is dropped or integrated by parts.

### 1.4 Gauge removal, residual frame, constant modes (PROVED)

1. **Interior gauge.** The transformations $g(x,t)$, $1\le t\le D-1$, act on the free links and preserve the weight and Haar measure. Choosing them successively gives the exact identity $Z_D(\theta)=\int\prod dU\prod_xdW(x)\,e^{-\beta S}$ with $V(x,t)=1$ for $t<D-1$ and $V(x,D-1)=W(x)$. No Faddeev–Popov factor appears; temporal links carry no background. Any other distribution of $W$ along the time line (for example $V(x,t)=e^{w(x)/D}$, the "uniform slice") differs by a gauge transformation whose Jacobian is $1$.
2. **Residual global frame.** Write $W(x)=\bar W e^{w(x)}$ with $w(x_0)=0$ (so $\bar W=W(x_0)$; exact, no Jacobian) or with $\sum_xw(x)=0$ (Jacobian independent of $\theta$ and $\bar W$, equal to a constant at Gaussian order). Conjugating every other variable by $\bar W$ removes $\bar W$ from the weight, because the lower wall is the identity. So $\bar W$ is an exact Haar factor: one relative colour frame between the walls. It is not Gaussian-integrated. (The map $W\mapsto gW$, $U\mapsto gUg^{-1}$ is an exact symmetry of the gauge-fixed weight for every $\theta$. So the Hessian on all of $(w,u)$ has a three-dimensional null space for every $\theta$; for $\theta\ne0$ it tilts into the constant $u_s$ modes, $w=\xi$, $u_{s,t}=(1-\mathrm{Ad}_{B_t})\xi$. A naive determinant would vanish. Both slices are transverse to it with a $\theta$-independent orbit factor.)
3. **Constant modes.** At $k=0$ the $w$ mode is absent (item 2). The spatially constant $u_{i,t}$, $1\le t\le D-1$, are kept; their form is positive (time-Dirichlet), so they are ordinary Gaussian modes. On the one-site torus $n=1$ they are the only modes.
4. **Sector removed.** Only the three real directions of $\bar W$. Their removal is exact for the one-wall move. It is not a regulator choice.
5. **Order of limits.** $\beta\to\infty$ at fixed $(n,D)$ first; this defines $H_1(D,n)$ exactly as a finite sum over the $n^3$ torus momenta. No continuum momentum integral and no momentum translation is used. Then tables in $(D,n)$; $n\to\infty$ at fixed $D$ is only read off numerically.
6. **Common regulator.** The lattice itself: the same spacing and the same $n^3$ box at heights $d$ and $bd$; aspect ratio $n/(bd)\ge4$ in the stated domain.

Slice variables per $k$: $(w;u_{i,t})$, $N=3D-2$ complex charged components ($w$ absent at $k=0$). With $A_j=\partial_\theta^jA_\theta|_0$ on the slice, $G=A_0^{-1}$, and $N_j$ the neutral matrices,
$$
H_1(D,n)=\frac D{n^3}\sum_k\Big[\operatorname{tr}(GA_2)-\operatorname{tr}(GA_1GA_1)+\tfrac12\operatorname{tr}(N_0^{-1}N_2)\Big].\tag{1.2}
$$
The first term is the direct term $\langle S''\rangle$, the second is the score variance, the third is the abelian plaquette tadpole. The split between the first two depends on the slice; the sum does not (checked: three slices agree to 12 digits).

Closed form at $D=1$: $A_\theta(k)=\lambda_\perp(k)+2\cos\theta-2\cos(k_s+\theta)$, so $H_1(1,n)=-\tfrac12(1-n^{-3})-\tfrac4{n^3}\sum_{k\ne0}\sin^2k_s/\lambda(k)^2$, $\lambda=\sum_i(2-2\cos k_i)$. This is the one-loop helicity modulus of the 3D O(4) nearest-neighbour model, as it must be.


## 2. Response fields in the Gaussian measure (PROVED, elementary)

For a vector field $V$ on the free variables put $\delta_V=V\cdot\nabla S-\operatorname{div}V$ (weighted divergence), so $\langle f\,\delta_V\rangle=\langle V\cdot\nabla f\rangle$. With $S'=\partial_\theta S$,
$$
H(D)=\frac D{n^3}\big[\langle S''\rangle-\operatorname{Var}S'\big]\ \le\ U_V(D):=\frac D{n^3}\big[\langle S''\rangle-2\langle V\cdot\nabla S'\rangle+\langle\delta_V^2\rangle\big],\qquad U_V-H=\frac D{n^3}\big\langle(S'-\delta_V)^2\big\rangle .\tag{2.1}
$$
This is row 2090's (V) with the opposite sign convention for $\delta$. It bounds $H$ from **above** only. A "signed two-height calculation" therefore needs $H(d)$ itself (or a lower bound from another tool) and uses the response field at the larger height $bd$:
$$
\text{certified decrement}=H(d)-U_V(bd)=[H(d)-H(bd)]-\text{loss},\qquad \text{loss}=\frac{bd}{n^3}\big\langle(S'-\delta_V)^2\big\rangle_{bd}\ \ge0 .\tag{2.2}
$$
At order $\beta^0$, with the critical background of §1, $S'=\tfrac12\sum_kv^\dagger A_1v$ is a pure second-chaos variable. Only linear fields $V=Mv$ matter (a quadratic correction to $V$ changes (2.1) at order $1/\beta$). For a translation-invariant complex-linear kernel $M(k)$ in the charged sector put $K=\tfrac12(A_0M+M^\dagger A_0)$; then $\delta_V=v^\dagger Kv-\operatorname{tr}M$ and
$$
\text{loss}(M)=\frac D{n^3}\sum_k4\operatorname{tr}\big[(K-\tfrac12A_1)G(K-\tfrac12A_1)G\big].\tag{2.3}
$$
The loss is zero iff $A_0M+M^\dagger A_0=A_1$. The test form $K$ may be local ($A_1$ has range one), but the **field** $M=G(\tfrac12A_1+\Omega)$, $\Omega^\dagger=-\Omega$, is not. The spatial range of $M$ is the object of the task.

Covariance (ARGUED). The slice variables are gauge-invariant composites: links transported to the lower wall along time lines, and the wall-to-wall holonomy $W(x)$. A complex-linear $M$ commutes with rotations about $X$. Replacing the global frame $\mathrm{Ad}_{\bar W}X$ by the local frame $\mathrm{Ad}_{W(x)}X$ changes $V$ at second order in the fluctuations, hence (2.1) at order $1/\beta$. So every $M$ below is the Gaussian part of a gauge-covariant field of the same spatial range on the original links.

## 3. The kernel (PROVED by hand; every formula also verified numerically to 10 digits)

### 3.1 Block form in the uniform slice

Use the uniform slice $z_t=w/D$ and write the slice variables as $(w;u)$, $A_\theta=\begin{pmatrix}a_{ww}&a_{wu}\\a_{uw}&a_{uu}\end{pmatrix}$.

**Proposition 3.1.** For every $D\ge1$, $n\ge2$, $k\ne0$:

(a) $a_{wu}(k)=0$ at $\theta=0$. (The only $w$–$u$ cross terms are $\tfrac1D\overline{w(1-e_j)}\sum_t(u_{j,t+1}-u_{j,t})$, which telescope to zero.)

(b) $a_{ww,\theta}(k)=\dfrac1{D^2}\sum_{t=0}^{D-1}\Big[\lambda_\perp(k)+2\cos\tfrac\theta D-2\cos\big(k_s+\tfrac{(2t+1)\theta}D\big)\Big]$. (Insert $z_t=w/D$, $u=0$ in (1.1); the orbital square and the temporal–temporal spin bracket combine by $\cos a\cos b+\sin a\sin b=\cos(b-a)$.) Hence $a_{ww,0}=\lambda(k)/D$, $\partial_\theta a_{ww}=2\sin k_s/D$ (because $\sum_{t<D}(2t+1)=D^2$), $\partial_\theta^2a_{ww}=-\tfrac2{D^3}+\tfrac{2(4D^2-1)}{3D^3}\cos k_s$.

(c) The Schur complement $\sigma_\theta=a_{ww}-a_{wu}a_{uu}^{-1}a_{uw}$ (the stiffness of the temporal holonomy field) has $\sigma_0=\lambda/D$, $\partial_\theta\sigma=\partial_\theta a_{ww}$ and $\partial_\theta^2\sigma=\partial_\theta^2a_{ww}-2A_{1,wu}\,g\,A_{1,uw}$, $g=a_{uu}^{-1}$.

(d) **The response kernel is universal:**
$$
\boxed{\ \mu(k):=\frac{\partial_\theta\sigma_\theta(k)}{2\sigma_\theta(k)}\Big|_{0}=\frac{\sin k_s}{\lambda(k)},\qquad
\mu(x)=\frac i2\big[G_n(x-\hat s)-G_n(x+\hat s)\big]\ }\tag{3.1}
$$
for every height $D$. $G_n$ is the Green function of the lattice Laplacian on $\mathbb Z_n^3$ without its zero mode. In infinite volume $|\mu(x)|\to|x_s|/(4\pi|x|^3)$: a dipole kernel with a $1/r^2$ tail.

Meaning. At long distance the slab is a three-dimensional O(4) spin system $W(x)$ with coupling $\beta/D$; the wall twist is a uniform twist of charge one for $W$. $w$ is massless, so its linear response to the twist is a dipole field. The factor $i$ is $\tfrac12\operatorname{ad}_X$: the field rotates $w(y)$ about $X$.

The block $a_{uu}$ (all temporal links trivial, spatial links time-Dirichlet) has a gap of order $(\pi/D)^2$. So $g$ is exponentially local with range of order $D/\pi$ (measured in §5).

### 3.2 Channel form of the one-loop coefficient

Since $\det A_\theta=\det a_{uu,\theta}\cdot\sigma_\theta$,
$$
H_1(D,n)=\underbrace{\frac D{n^3}\sum_k\partial_\theta^2\log\det a_{uu,\theta}}_{T_u}+\underbrace{\frac D{n^3}\sum_{k\ne0}\frac{\sigma''}{\sigma}}_{T_\sigma}+T_{\rm neutral}-\underbrace{\frac{4D}{n^3}\sum_{k\ne0}\frac{\sin^2k_s}{\lambda(k)^2}}_{W_\mu=D\,W_1(n)}.\tag{3.2}
$$
$W_1(\infty)=2\,[G_\infty(0)-\tfrac16]=0.1721287$ (Watson's constant $G_\infty(0)=0.2527310$). $W_\mu$ grows linearly in $D$ and is cancelled by the linear growth of $T_\sigma$; the logarithm is in the sum.

### 3.3 The explicit trial family and its exact loss

**Schur family** $\mathcal S_R$ (uniform slice):
$$
M=\begin{pmatrix}\mu_R&0\\ g\,A_{1,uw}&\tfrac12\,g\,A_{1,uu}\end{pmatrix},\qquad\mu_R(x)=\mu(x)\,\mathbf 1[\max_i|x_i|\le R].\tag{3.3}
$$
In words: (i) the holonomy field responds by the truncated dipole convolution $\delta w=\mu_R*w$; (ii) the spatial links respond to the spatial links and (iii) to the holonomy field through the gapped propagator $g$.

**Lemma 3.2 (exact loss).** For (3.3) all entries of $A_0M+M^\dagger A_0-A_1$ vanish except the $ww$ entry, which is $2\sigma(\mu_R-\mu)$. By (2.3) and Parseval,
$$
\text{loss}(\mathcal S_R)=\frac{4D}{n^3}\sum_k|\mu(k)-\mu_R(k)|^2=D\,L_n(R),\qquad
L_n(R):=\sum_{x\in\mathbb Z_n^3,\ \max|x_i|>R}\big[G_n(x-\hat s)-G_n(x+\hat s)\big]^2 .\tag{3.4}
$$
Proof. $uu$: $a_{uu}\cdot\tfrac12gA_{1,uu}+{\rm h.c.}=A_{1,uu}$. $uw$: $a_{uu}\,gA_{1,uw}=A_{1,uw}$ (and $a_{uw}=0$). $ww$: $2a_{ww}\mu_R=2\sigma\mu_R$ against $A_{1,ww}=2\sigma\mu$. $G_{ww}=1/\sigma$ by (a). $\square$

**Lemma 3.3 (floor for every linear field).** Let $M$ be any kernel in these variables. Because $A_0$ is block diagonal, (2.3) is a sum of three non-negative terms; the first gives
$$
\text{loss}(M)\ \ge\ \frac{4D}{n^3}\sum_{k\ne0}\big|\operatorname{Re}M_{ww}(k)-\mu(k)\big|^2 .
$$
If $M_{ww}$ is supported in the cube $\max|x_i|\le R$, so is the kernel of $\operatorname{Re}M_{ww}(k)$, and Parseval gives $\text{loss}(M)\ge D\,L_n(R)$. $\square$

**Theorem G (Gaussian order).** For all $D,n,R$, the least loss over translation-invariant linear response fields of spatial range $R$ satisfies
$$
D\,L_n(R)\ \le\ \text{loss}_{\min}(D,n,R)\ \le\ D\,L_n(R)+\epsilon_{D,n}(R),\tag{3.5}
$$
where $\epsilon_{D,n}(R)$ is the cost of cutting the exponentially local blocks (ii), (iii) at the cube $R$. The lower bound is PROVED. The upper bound is the loss of the explicit field (3.3) cut hard at range $R$; $\epsilon$ is measured numerically (§5). The $1/R$ tail is therefore a property of the problem and not of the family.

$L_n(R)$ does not depend on $D$. In infinite volume (NUMERIC, §5) $L_\infty(R)=\dfrac{\kappa_\square}{R+\frac12}\,(1+o(1))$ with
$$
\kappa_\square=\frac1{2\pi^2}\int_{[-1,1]^2}\frac{dy\,dz}{(1+y^2+z^2)^2}=0.088192,\qquad(\text{Euclidean ball: }\kappa_\circ=\tfrac1{3\pi}=0.106103).
$$
(ARGUED: integrate $4x_s^2/(16\pi^2|x|^6)$ outside the cube; by symmetry $x_s^2\to|x|^2/3$, and $\int_{\rm outside}|x|^{-4}=\oint x\cdot n\,|x|^{-4}$.)

Range and covariance of the variables. A slice other than the uniform one differs by a gauge transformation that is local in space, so "range $R$" changes by at most one lattice unit.

**Remark 3.4 (fields that are not translation invariant, or not linear).** PROVED: the loss (2.2) is a convex quadratic function of a linear field, and the Gaussian measure is invariant under torus translations. The average of a field over the $n^3$ translations has the same range and no larger loss. So the floor of Lemma 3.3 holds for every linear field of range $R$. ARGUED: a field with nonlinear parts splits into Hermite orders; only its first-order part has a non-zero covariance with the second-chaos score, the other parts add a non-negative variance, and the first-order part of a range-$R$ field has range $R$. So the floor holds at Gaussian order for every smooth square-integrable field of range $R$. The range is measured in the sup norm on $\mathbb Z^3$ (a cube). A Euclidean ball of radius $R$ lies inside the cube, so the floor is larger for balls ($\kappa_\circ>\kappa_\square$).

## 4. Finite-case cross-check from the link Hessian (CHECKED by a second program, same author)

`cmte-slab-fable/realspace.py` does not use (1.1). It builds every plaquette as a word of four quaternions $e^{\pm u}B$, inserts basis quaternions for the second derivatives, and carries $\theta$ by exact rational jets to order $\theta^2$. It uses no Baker–Campbell–Hausdorff expansion, no colour split and no Fourier transform. Its slice is different: $V=1$ except in the last layer, and $w(x_0)=0$ at one site. It inverts the full real-space Hessian (a real-space inverse of the link Hessian; the Schur complement on $w$ is checked separately below).

`cmte-slab-fable/slabk.py` is the Fourier-mode program for (1.1)–(1.2). It was run in three slices.

NUMERIC (`check4.py`; floats, linear algebra in double precision; entries of the real-space Hessian are exact rationals before inversion):

| $(D,n)$ | Fourier, uniform slice | Fourier, last-layer slice | Fourier, first-layer slice | real space | note |
|---|---|---|---|---|---|
| (1,1) | 0 | 0 | 0 | 0 | no free charged mode |
| (2,1) | 3.250000000000 | 3.250000000000 | 3.250000000000 | 3.250000000000 | $=13/4$ |
| (1,2) | −0.437500000000 | same | same | −0.437500000000 | $=-7/16$ from the $D=1$ closed form |
| (2,2) | −0.219940476190 | same | same | −0.219940476190 | float matches $-739/3360$ |
| (1,4) | −0.584583333333 | same | same | −0.584583333333 | float matches $-1403/2400$ |
| (2,4) | −0.891832837302 | same | same | −0.891832837302 | |
| (3,4) | −0.946286629729 | same | same | −0.946286629729 | |
| (4,4) | −0.791454623700 | same | same | −0.791454623700 | |

All four columns agree to the 12 digits printed in every row. The common finite case asked for is $(d,bd,n)=(2,4,4)$ with $b=2$, and also $(1,2,4)$, $(1,3,4)$, $(1,4,4)$.

The one-site entry gives $H_1(1,1)-H_1(2,1)=-13/4$. This is the $\beta\to\infty$ limit of row 2090's one-site decrement, "$D\to-13/4$" (CITED `library/gap-h1w-var-astra62.md:45`). The two derivations are independent: row 2090 integrates the exact one-site density; this note inverts a Hessian.

Further checks, all NUMERIC:

- Gauge directions. At $\theta=0.37$ the full form (before the slice) annihilates the interior gauge directions and the tilted frame direction of §1.4 item 2 to $10^{-15}$.
- Schur complement. `schur.py` computes $\sigma,\sigma',\sigma''$ from the matrices and sums the four channels of (3.2). Channel sum against (1.2): $-0.6332252738$ $(1,8)$, $-0.9920187946$ $(2,8)$, $-1.2015732079$ $(3,12)$, $-1.3399145482$ $(4,16)$; equal to all digits printed. The measured $\sigma'/(2\sigma)$ equals $\sin k_s/\lambda$ to $10^{-15}$ at every $k\ne0$ for $(D,n)=(1,8),(2,8),(3,12),(5,12),(8,16),(16,16)$. $W_\mu=D\,W_1(n)$: $0.1342018363,\ 0.2684036727$ at $n=8$ for $D=1,2$.
- Parseval form of (3.4): the loss of the field (3.3), computed from (2.3) with the full matrices, equals $4D\sum_{x\notin{\rm cube}}|\mu(x)|^2$ to 10 digits (`trial.py`).
- Theorem G against a direct optimum. `optimum.py` minimises (2.3) over **all** translation-invariant kernels of range $R$ by least squares (LSMR). At $(D,n)=(2,8)$:

| $R$ | floor $D\,L_n(R)$ | least loss over all range-$R$ fields | field (3.3) cut hard at $R$ |
|---|---|---|---|
| 0 | 0.268404 | 0.80338 | — |
| 1 | 0.0487126 | 0.054814 | 0.08617 |
| 2 | 0.0097555 | 0.0099465 | 0.0107147 |
| 3 | 0.0010121 | 0.0010133 | 0.0010393 |
| 4 | 0 | 0 | 0 |

  The optimum lies between the two ends of (3.5) in every row. At $(2,4)$: range 0 loses $0.65722$, range 1 loses $0.0042526$, range 2 loses 0.

What this check does not cover: both programs were written by the same author in one session. The real-space program is feasible only for $n\le4$. The large tables rest on the Fourier program alone.
| $(D,n)$ | $R=1$ | $R=2$ | $R=3$ | $R=4$ | $R=5$ | $R=6$ | $R=7$ | $R=8$ | $R=9$ | $R=10$ |
|---|---|---|---|---|---|---|---|---|---|---|
| (2,16) | 3.9e-02 | 1.0e-03 | 3.9e-05 | 1.8e-06 | 1.0e-07 | 6.1e-09 | — | — | — | — |
| (3,18) | 3.0e-01 | 1.2e-02 | 7.9e-04 | 7.3e-05 | 8.0e-06 | 9.6e-07 | 1.2e-07 | 1.0e-08 | — | — |
| (4,16) | 1.4e+00 | 6.0e-02 | 5.3e-03 | 7.0e-04 | 1.1e-04 | 2.0e-05 | 2.4e-06 | — | — | — |
| (4,24) | 1.4e+00 | 6.2e-02 | 5.6e-03 | 7.6e-04 | 1.2e-04 | 2.2e-05 | 4.1e-06 | 8.2e-07 | 1.7e-07 | 3.3e-08 |
| (5,20) | 5.0e+00 | 2.2e-01 | 2.2e-02 | 3.5e-03 | 7.3e-04 | 1.7e-04 | 4.1e-05 | 9.7e-06 | 1.5e-06 | — |
| (6,24) | 1.5e+01 | 6.7e-01 | 6.6e-02 | 1.2e-02 | 2.8e-03 | 7.7e-04 | 2.2e-04 | 6.8e-05 | 2.1e-05 | 6.1e-06 |
| (8,24) | 9.9e+01 | 4.1e+00 | 3.8e-01 | 7.1e-02 | 1.9e-02 | 6.1e-03 | 2.2e-03 | 8.1e-04 | 3.0e-04 | 1.1e-04 |

Reading. $\epsilon$ depends on $n$ weakly: $(4,16)$ against $(4,24)$ differ by less than ten percent for $R\le6$. At fixed $r=R/D\ge\tfrac12$ it is nearly independent of $D$: $r=1$: $1.0,\ 0.7,\ 0.8,\ 0.8\times10^{-3}$ at $D=2,4,6,8$; $r=\tfrac12$: $0.039,\ 0.060,\ 0.066,\ 0.071$; $r=\tfrac32$: $3.9,\ 2.1,\ 2.1\times10^{-5}$ at $D=2,4,6$. For $r<\tfrac12$ it grows with $D$ ($r=\tfrac14$: $1.4$ at $D=4$, $4.1$ at $D=8$). GUESSED: for $r\ge\tfrac12$, $\epsilon$ has a finite scaling limit $\epsilon_*(r)$ with $\epsilon_*(\tfrac12)\approx0.08$, $\epsilon_*(\tfrac23)\approx0.012$, $\epsilon_*(\tfrac34)\approx0.006$, $\epsilon_*(1)\approx8\times10^{-4}$, $\epsilon_*(\tfrac32)\approx2\times10^{-5}$. The $(8,24)$ row has $n=3D$ and is used only for $bd=8$ entries below. A fit for $\tfrac12\le r\le\tfrac32$ is $\epsilon\approx2\,e^{-7.8R/D}$; since $\epsilon$ is quadratic in the discarded kernel, the gapped blocks decay over a sup-norm length of about $D/3.9$. This is the measured version of the range "of order $D/\pi$" in §3.1.

The hard cut is a crude member of the range-$R$ class. The true optimum lies between the floor and the hard cut (Theorem G), and for small $R/D$ it is much nearer the floor (§5.5, last table).

### 5.5 Retained fraction after truncation to range $R=cd$

Definitions. The field is used at the larger height $bd$; $H_1(d,n)$ is exact (§2). With sup-norm range $R=cd$,
$$
\rho(b,d,n,c)=\frac{\Delta_G-\text{loss}}{g_1\log b},\qquad
\rho_{\rm hi}=\frac{\Delta_G-bd\,L_n(cd)}{g_1\log b},\qquad
\rho_{\rm lo}=\rho_{\rm hi}-\frac{\epsilon_{bd,n}(cd)}{g_1\log b}.
$$
$\rho_{\rm hi}$ is a limit for every field of range $cd$ (Lemma 3.3, Remark 3.4). $\rho_{\rm lo}$ is attained by the explicit field (3.3) cut hard at $cd$. The inequalities $\rho_{\rm lo}\le\rho_{\rm best}\le\rho_{\rm hi}$ are PROVED at Gaussian order; the numbers are NUMERIC. Entries "[lo, hi]" give both ends. Entries "≤ hi" give the floor only ($\epsilon$ not computed for that $bd$). For $n=8bd$ and $n=\infty$ the value of $\epsilon$ is taken from the one box computed for that $bd$ (§5.4), which is an ARGUED substitution. "—" means $cd>n/2$.

| $b$ | $d$ | $n$ | $\Delta_G/(g_1\log b)$ | $c=1$ | $c=2$ | $c=3$ | $c=4$ |
|---|---|---|---|---|---|---|---|
| 2 | 1 | 8 | 1.3933 | [1.055, 1.204] | [1.351, 1.355] | [1.389, 1.389] | [1.393, 1.393] |
| 2 | 1 | 16 | 1.4598 | [0.991, 1.140] | [1.320, 1.324] | [1.395, 1.395] | [1.430, 1.430] |
| 2 | 1 | ∞ | 1.5318 | [0.919, 1.069] | [1.253, 1.257] | [1.336, 1.336] | [1.380, 1.380] |
| 2 | 2 | 16 | 1.2071 | [0.695, 0.935] | [1.144, 1.147] | [1.198, 1.198] | [1.207, 1.207] |
| 2 | 2 | 32 | 1.2725 | [0.627, 0.867] | [1.105, 1.108] | [1.195, 1.195] | [1.236, 1.236] |
| 2 | 2 | ∞ | 1.3445 | [0.555, 0.795] | [1.037, 1.040] | [1.134, 1.134] | [1.183, 1.183] |
| 2 | 3 | 24 | 1.1102 | [0.545, 0.802] | [1.039, 1.042] | [1.099, 1.099] | ≤ 1.110 |
| 2 | 3 | 48 | 1.1754 | [0.475, 0.732] | [0.996, 0.999] | [1.093, 1.093] | ≤ 1.136 |
| 2 | 3 | ∞ | 1.2474 | [0.403, 0.660] | [0.928, 0.931] | [1.031, 1.031] | ≤ 1.083 |
| 2 | 4 | 32 | 1.0550 | [0.450, 0.726] | [0.979, 0.982] | ≤ 1.043 | ≤ 1.055 |
| 2 | 4 | 64 | 1.1200 | [0.379, 0.655] | [0.935, 0.938] | ≤ 1.035 | ≤ 1.080 |
| 2 | 4 | ∞ | 1.1922 | [0.307, 0.583] | [0.867, 0.870] | ≤ 0.973 | ≤ 1.026 |
| 2 | 6 | 48 | 0.9954 | ≤ 0.644 | ≤ 0.917 | ≤ 0.982 | ≤ 0.995 |
| 2 | 6 | 96 | 1.0603 | ≤ 0.573 | ≤ 0.872 | ≤ 0.973 | ≤ 1.019 |
| 2 | 6 | ∞ | 1.1333 | ≤ 0.501 | ≤ 0.804 | ≤ 0.911 | ≤ 0.965 |
| 2 | 8 | 64 | 0.9640 | ≤ 0.600 | ≤ 0.883 | ≤ 0.950 | ≤ 0.964 |
| 2 | 8 | 128 | 1.0289 | ≤ 0.529 | ≤ 0.838 | ≤ 0.940 | ≤ 0.986 |
| 2 | 8 | ∞ | 1.1033 | ≤ 0.459 | ≤ 0.771 | ≤ 0.880 | ≤ 0.935 |
| 3 | 1 | 12 | 1.3596 | [0.364, 1.100] | [1.239, 1.268] | [1.325, 1.327] | [1.350, 1.350] |
| 3 | 1 | 24 | 1.4160 | [0.333, 1.069] | [1.217, 1.246] | [1.317, 1.319] | [1.357, 1.357] |
| 3 | 1 | ∞ | 1.4767 | [0.302, 1.038] | [1.188, 1.217] | [1.289, 1.291] | [1.332, 1.333] |
| 3 | 2 | 24 | 1.1805 | [-0.796, 0.841] | [1.034, 1.063] | [1.135, 1.137] | [1.167, 1.167] |
| 3 | 2 | 48 | 1.2365 | [-0.828, 0.808] | [1.009, 1.039] | [1.124, 1.125] | [1.170, 1.170] |
| 3 | 2 | ∞ | 1.2972 | [-0.859, 0.777] | [0.980, 1.009] | [1.096, 1.098] | [1.145, 1.145] |
| 3 | 3 | 36 | 1.0947 | ≤ 0.719 | ≤ 0.967 | ≤ 1.047 | ≤ 1.079 |
| 3 | 3 | 72 | 1.1506 | ≤ 0.686 | ≤ 0.942 | ≤ 1.035 | ≤ 1.081 |
| 3 | 3 | ∞ | 1.2115 | ≤ 0.655 | ≤ 0.912 | ≤ 1.007 | ≤ 1.056 |
| 3 | 4 | 48 | 1.0468 | ≤ 0.651 | ≤ 0.914 | ≤ 0.997 | ≤ 1.031 |
| 3 | 4 | 96 | 1.1026 | ≤ 0.618 | ≤ 0.888 | ≤ 0.984 | ≤ 1.032 |
| 3 | 4 | ∞ | 1.1640 | ≤ 0.588 | ≤ 0.859 | ≤ 0.957 | ≤ 1.007 |
| 3 | 6 | 72 | 0.9956 | ≤ 0.578 | ≤ 0.857 | ≤ 0.944 | ≤ 0.979 |
| 3 | 6 | ∞ | 1.1162 | ≤ 0.518 | ≤ 0.805 | ≤ 0.906 | ≤ 0.957 |
| 3 | 8 | 96 | 0.9688 | ≤ 0.540 | ≤ 0.827 | ≤ 0.916 | ≤ 0.951 |
| 4 | 1 | 16 | 1.3334 | [-1.682, 1.014] | [1.077, 1.198] | [1.258, 1.269] | [1.302, 1.304] |
| 4 | 1 | 32 | 1.3840 | [-1.702, 0.994] | [1.061, 1.181] | [1.248, 1.259] | [1.300, 1.302] |
| 4 | 1 | ∞ | 1.4381 | [-1.721, 0.975] | [1.043, 1.163] | [1.231, 1.242] | [1.284, 1.286] |
| 4 | 2 | 32 | 1.1637 | [-7.246, 0.759] | [0.861, 0.999] | [1.074, 1.086] | [1.126, 1.127] |
| 4 | 2 | 64 | 1.2140 | [-7.267, 0.737] | [0.844, 0.982] | [1.063, 1.075] | [1.122, 1.123] |
| 4 | 2 | ∞ | 1.2683 | [-7.285, 0.719] | [0.826, 0.964] | [1.046, 1.058] | [1.106, 1.107] |
| 4 | 3 | 48 | 1.0854 | ≤ 0.642 | ≤ 0.909 | ≤ 1.003 | ≤ 1.046 |
| 4 | 3 | 96 | 1.1356 | ≤ 0.621 | ≤ 0.892 | ≤ 0.991 | ≤ 1.042 |
| 4 | 3 | ∞ | 1.1903 | ≤ 0.603 | ≤ 0.874 | ≤ 0.974 | ≤ 1.026 |
| 4 | 4 | 64 | 1.0420 | ≤ 0.577 | ≤ 0.860 | ≤ 0.957 | ≤ 1.002 |
| 4 | 4 | 128 | 1.0922 | ≤ 0.556 | ≤ 0.842 | ≤ 0.945 | ≤ 0.997 |
| 4 | 4 | ∞ | 1.1477 | ≤ 0.539 | ≤ 0.825 | ≤ 0.929 | ≤ 0.982 |
| 4 | 6 | 96 | 0.9959 | ≤ 0.508 | ≤ 0.808 | ≤ 0.908 | ≤ 0.954 |

Reading of the table.

- **$c\ge2$.** $\rho_{\rm lo}>2/3$ in every case with both ends computed: $b=2$, $d\le4$; $b=3$, $d\le2$; $b=4$, $d\le2$; $n\in\{4bd,8bd,\infty\}$. The least lower end is $0.826$ ($b=4$, $d=2$, $c=2$, $n=\infty$; this entry uses $\epsilon$ from a box with $n=3bd$). For larger $d$ only the floor end is computed; it stays above $2/3$ through $d=8$ and falls with $d$ (see §5.6 for the limit).
- **$c=1$.** $\rho_{\rm hi}<2/3$, so no field of range $d$ retains $2/3$ at Gaussian order, in these computed cases: $b=2$: $d=3,4,6,8$ at $n=\infty$, $d=4,6,8$ at $n=8bd$, $d=6,8$ at $n=4bd$; $b=3$: $d=3,4,6$ at $n=\infty$, $d=4,6,8$ at $n=4bd$; $b=4$: $d=3,4$ at all three $n$ and $d=6$ at $n=4bd$. The values fall with $d$ toward the limits of §5.6 ($0.46,\ 0.42,\ 0.36$ at $n=4bd$). So the family "range $d$" is decided negative at $d=6$ and $d=8$ for $b=2,3,4$ (NUMERIC), and for larger $d$ by the limit (ARGUED).
- **Intervals that straddle $2/3$** with the hard-cut lower end: $c=1$ at $(b,d)=(2,2)$ for $n\ge32$, $(2,3)$ at $n=4bd,8bd$, $(2,4)$ at $n=4bd$, $(3,1)$, $(3,2)$, $(4,1)$, $(4,2)$. The unresolved term is $\epsilon$: the hard cut of the gapped blocks is not the optimal range-$R$ field. The next table resolves five of these cases by direct optimisation.

Direct optimum over all range-$R$ fields (`optimum.py`, LSMR; the loss of the returned field is evaluated directly from (2.3) in floating point, so each number is the loss of an explicit field and an upper end even where the iteration stopped at its limit):

| $(D,n,R)$ | floor $D\,L_n(R)$ | loss of the LSMR field | hard cut | LSMR status | case $(b,d,c)$ | $\rho$ interval with the LSMR field |
|---|---|---|---|---|---|---|
| (3,12,1) | 0.10577 | 0.14264 | 0.41 | converged | (3,1,1) | [1.010, 1.100] |
| (3,12,2) | 0.03749 | 0.03980 | 0.049 | iteration limit | (3,1,2) | [1.262, 1.268] |
| (4,16,1) | 0.16449 | 0.28296 | 1.54 | iteration limit | (4,1,1) | [0.784, 1.014] |
| (4,16,2) | 0.07001 | 0.08090 | 0.130 | iteration limit | (2,2,1) and (4,1,2) | [0.893, 0.935] and [1.176, 1.198] |
| (6,24,3) | 0.07946 | 0.09440 | 0.146 | iteration limit (1400) | (2,3,1) | [0.744, 0.802] |

So at $d=1$ a field of range 1 retains more than $2/3$ for $b=2,3,4$ at $n=4bd$ ($\rho\ge1.055,\ 1.010,\ 0.784$), at $d=2$, $b=2$, $n=16$ range 2 retains at least $0.893$, and at $d=3$, $b=2$, $n=24$ range 3 retains at least $0.744$. Cases $(2,3,1)$ at $n=48$, $(2,4,1)$ at $n=32$, $(3,2,1)$ and $(4,2,1)$ remain straddling; the optimisation was not run for them (range 2 at $bd=6$ and $bd=8$, and the larger boxes).

### 5.6 The limit $d\to\infty$ (ARGUED from §§5.1–5.4; the inputs are numerical)

Inputs: $\Delta_G/(g_1\log b)\to1$ at $n=\infty$ (§5.1) and $\to1+{\rm off}_b(\alpha)$ at aspect ratio $\alpha$ (§5.2); floor $\to F(c/b,\alpha)$ (§5.3). Then
$$
\rho_{\rm hi}\ \longrightarrow\ 1+{\rm off}_b(\alpha)-\frac{F(c/b,\alpha)}{g_1\log b},\qquad
\rho_{\rm hi}(n=\infty)\ \longrightarrow\ 1-\frac{\kappa_\square}{g_1}\,\frac{b}{c\log b}=1-0.2374\,\frac{b}{c\log b}.
$$

| $b$ | $c$ | $\alpha=4$ | $\alpha=8$ | $\alpha=\infty$ | $\alpha=\infty$ lower end with $\epsilon_*$ (GUESSED) |
|---|---|---|---|---|---|
| 2 | 1 | 0.460 | 0.389 | 0.315 | fails |
| 2 | 2 | 0.774 | 0.727 | 0.658 | 0.655 |
| 2 | 3 | 0.847 | 0.835 | 0.772 | 0.772 |
| 2 | 4 | 0.863 | 0.884 | 0.829 | 0.829 |
| 3 | 1 | 0.417 | 0.387 | 0.352 | fails |
| 3 | 2 | 0.732 | 0.706 | 0.676 | 0.647 |
| 3 | 3 | 0.827 | 0.812 | 0.784 | 0.782 |
| 3 | 4 | 0.864 | 0.864 | 0.838 | 0.838 |
| 4 | 1 | 0.356 | 0.337 | 0.315 | fails |
| 4 | 2 | 0.694 | 0.676 | 0.658 | 0.50 |
| 4 | 3 | 0.802 | 0.789 | 0.772 | 0.760 |
| 4 | 4 | 0.851 | 0.845 | 0.829 | 0.827 |

Consequences.

1. **Certified upper limit for a family (Gaussian order).** In the limit $d\to\infty$, $n\to\infty$, no field of sup-norm range $cd$ retains $2/3$ unless
$$
c>c_*(b)=\frac{3\kappa_\square}{g_1}\,\frac b{\log b}=0.7122\,\frac b{\log b}:\qquad c_*=2.055,\ 1.945,\ 2.055,\ 2.212,\ 2.385,\ 2.740,\ 4.110\ \ (b=2,3,4,5,6,8,16).
$$
For Euclidean range the constant is $0.8568$ ($c_*=2.472$ at $b=2$). The least value over integers is at $b=3$. So $c\le1.94$ fails for every $b$. $c=2$ fails for $b=2$ and $b=4$ by a small margin ($0.658$ against $0.667$) and for $b\ge5$ by more; for $b=3$ its floor end is $0.676$. The inequality behind this is PROVED (Lemma 3.3); the constant $\kappa_\square$ is ARGUED and matches the computed tail to four digits; the limit of $\Delta_G$ is ARGUED from §5.1.
2. **$c=3$ passes** for $b=2,3,4$ in all three columns: floor end $\ge0.772$, and the explicit hard-cut field loses at most a further $0.012$ in these units (GUESSED scaling $\epsilon_*$, §5.4). For $b\ge8$, $c=3$ is no longer enough ($c_*(8)=2.74$ leaves $0.696$ at the floor, and $r=3/8$ is in the range where the hard cut is poor).
3. **$c=2$ depends on the box.** For $b=2$ its floor end is above $2/3$ at $\alpha=4$ and $\alpha=8$ in the limit and at every $d\le8$ computed at $n=\infty$ (lower ends are computed for $d\le4$); it fails only in the double limit. For $b=3$, $\alpha=\infty$ the interval is $[0.647,0.676]$: it straddles $2/3$. The unresolved term is again $\epsilon$ (the optimal treatment of the gapped blocks at $R/D=2/3$).

### 5.7 Allowance for the interacting Wilson error

Unit: the Gaussian value $\Delta_G$ of $H(d)-H(bd)$. The allowance is
$$
a(b,d,n,c)=\frac{\Delta_G-\text{loss}-\tfrac23g_1\log b}{\Delta_G}.
$$
It must cover the sum of two errors, each $O(1/\beta)$ at fixed box and not bounded here: the error of a lower bound for $H(d)$ against $\beta+H_1(d,n)$, and the error of the trial bound $U_V(bd)$ against $\beta+H_1(bd,n)+\text{loss}$. Entries use the hard-cut lower end where it exists; "≤" marks entries where only the floor is known, so the true allowance is not larger.

| $b$ | $d$ | $n$ | $\Delta_G$ | $c=1$ | $c=2$ | $c=3$ | $c=4$ |
|---|---|---|---|---|---|---|---|
| 2 | 1 | 8 | 0.35879 | +0.278 | +0.491 | +0.519 | +0.522 |
| 2 | 1 | 16 | 0.37592 | +0.222 | +0.447 | +0.499 | +0.523 |
| 2 | 1 | ∞ | 0.39447 | +0.165 | +0.383 | +0.437 | +0.465 |
| 2 | 2 | 16 | 0.31083 | +0.023 | +0.396 | +0.440 | +0.448 |
| 2 | 2 | 32 | 0.32768 | -0.031 | +0.344 | +0.415 | +0.447 |
| 2 | 2 | ∞ | 0.34621 | -0.083 | +0.275 | +0.347 | +0.384 |
| 2 | 3 | 24 | 0.28590 | -0.110 | +0.335 | +0.390 | ≤ +0.400 |
| 2 | 3 | 48 | 0.30267 | -0.163 | +0.281 | +0.362 | ≤ +0.400 |
| 2 | 3 | ∞ | 0.32122 | -0.211 | +0.210 | +0.292 | ≤ +0.334 |
| 2 | 4 | 32 | 0.27167 | -0.206 | +0.296 | ≤ +0.357 | ≤ +0.368 |
| 2 | 4 | 64 | 0.28841 | -0.257 | +0.240 | ≤ +0.329 | ≤ +0.369 |
| 2 | 4 | ∞ | 0.30701 | -0.302 | +0.168 | ≤ +0.257 | ≤ +0.302 |
| 2 | 6 | 48 | 0.25633 | ≤ -0.023 | ≤ +0.252 | ≤ +0.317 | ≤ +0.330 |
| 2 | 6 | 96 | 0.27304 | ≤ -0.089 | ≤ +0.194 | ≤ +0.288 | ≤ +0.332 |
| 2 | 6 | ∞ | 0.29183 | ≤ -0.146 | ≤ +0.122 | ≤ +0.216 | ≤ +0.264 |
| 2 | 8 | 64 | 0.24824 | ≤ -0.069 | ≤ +0.225 | ≤ +0.294 | ≤ +0.308 |
| 2 | 8 | 128 | 0.26495 | ≤ -0.134 | ≤ +0.166 | ≤ +0.265 | ≤ +0.311 |
| 2 | 8 | ∞ | 0.28410 | ≤ -0.189 | ≤ +0.095 | ≤ +0.193 | ≤ +0.243 |
| 3 | 1 | 12 | 0.55490 | -0.223 | +0.421 | +0.484 | +0.503 |
| 3 | 1 | 24 | 0.57792 | -0.236 | +0.389 | +0.459 | +0.487 |
| 3 | 1 | ∞ | 0.60270 | -0.247 | +0.353 | +0.422 | +0.451 |
| 3 | 2 | 24 | 0.48181 | -1.239 | +0.311 | +0.397 | +0.424 |
| 3 | 2 | 48 | 0.50466 | -1.209 | +0.277 | +0.370 | +0.407 |
| 3 | 2 | ∞ | 0.52946 | -1.176 | +0.241 | +0.331 | +0.368 |
| 3 | 3 | 36 | 0.44680 | ≤ +0.048 | ≤ +0.274 | ≤ +0.348 | ≤ +0.377 |
| 3 | 3 | 72 | 0.46960 | ≤ +0.017 | ≤ +0.239 | ≤ +0.320 | ≤ +0.360 |
| 3 | 3 | ∞ | 0.49448 | ≤ -0.009 | ≤ +0.203 | ≤ +0.281 | ≤ +0.321 |
| 3 | 4 | 48 | 0.42723 | ≤ -0.015 | ≤ +0.236 | ≤ +0.316 | ≤ +0.348 |
| 3 | 4 | 96 | 0.45001 | ≤ -0.044 | ≤ +0.201 | ≤ +0.288 | ≤ +0.331 |
| 3 | 4 | ∞ | 0.47507 | ≤ -0.068 | ≤ +0.165 | ≤ +0.249 | ≤ +0.292 |
| 3 | 6 | 72 | 0.40635 | ≤ -0.089 | ≤ +0.191 | ≤ +0.279 | ≤ +0.313 |
| 3 | 6 | ∞ | 0.45555 | ≤ -0.133 | ≤ +0.124 | ≤ +0.214 | ≤ +0.260 |
| 3 | 8 | 96 | 0.39541 | ≤ -0.131 | ≤ +0.165 | ≤ +0.258 | ≤ +0.294 |
| 4 | 1 | 16 | 0.68675 | -1.761 | +0.308 | +0.444 | +0.477 |
| 4 | 1 | 32 | 0.71277 | -1.712 | +0.285 | +0.420 | +0.458 |
| 4 | 1 | ∞ | 0.74068 | -1.660 | +0.262 | +0.393 | +0.430 |
| 4 | 2 | 32 | 0.59935 | -6.799 | +0.167 | +0.350 | +0.394 |
| 4 | 2 | 64 | 0.62525 | -6.535 | +0.146 | +0.326 | +0.375 |
| 4 | 2 | ∞ | 0.65323 | -6.270 | +0.125 | +0.299 | +0.346 |
| 4 | 3 | 48 | 0.55900 | ≤ -0.023 | ≤ +0.224 | ≤ +0.310 | ≤ +0.350 |
| 4 | 3 | 96 | 0.58486 | ≤ -0.040 | ≤ +0.198 | ≤ +0.285 | ≤ +0.330 |
| 4 | 3 | ∞ | 0.61305 | ≤ -0.054 | ≤ +0.174 | ≤ +0.258 | ≤ +0.302 |
| 4 | 4 | 64 | 0.53665 | ≤ -0.086 | ≤ +0.186 | ≤ +0.278 | ≤ +0.321 |
| 4 | 4 | 128 | 0.56250 | ≤ -0.101 | ≤ +0.161 | ≤ +0.254 | ≤ +0.302 |
| 4 | 4 | ∞ | 0.59112 | ≤ -0.112 | ≤ +0.138 | ≤ +0.228 | ≤ +0.274 |
| 4 | 6 | 96 | 0.51291 | ≤ -0.159 | ≤ +0.142 | ≤ +0.242 | ≤ +0.289 |

In the limit $d\to\infty$ with $c=3$: $a\to0.105,\ 0.115,\ 0.093$ at $n=\infty$ for $b=2,3,4$ (lower ends with $\epsilon_*$), and about $0.21,\ 0.18,\ 0.14$ at $n=4bd$. In absolute terms $\Delta_G$ is between $0.25$ and $0.74$ in this table, against a classical term $\beta$. So the two interacting errors together must stay below roughly $0.03$ to $0.3$ in absolute stiffness units, uniformly in $d$. Nothing in this note bounds them.

## 6. Comparison with the record

Record files are in the lane folder `library/` of `~/ym4d-lead/clone` (read only). Line numbers are those of the files as read on 2026-12-05.

### 6.1 Row 2060, the two Gaussian designs (`library/gap-engine-screen-astra62.md`)

Quoted: fractions $2/11$ (design I, upper face, reference Coulomb frame) and $8/11$ (design II, opposite faces, moving Coulomb frame) (CITED lines 19, 155–156, 204), from $V_0/N=\frac{c_H}{12\pi^2}\log n+O(1)$ (CITED line 130, eq. (5)).

Recovered on its own geometry:

- The mixed vertex of §1.3 at $r=0$ is row 2060's equation (1) (PROVED by hand here, §1.3).
- NUMERIC (`enginecheck.py`): the lattice sum (3) of that row gives $V_0/N=0.07360,\ 0.11121,\ 0.15337,\ 0.19785$ at $n=8,16,32,64$. The slopes per unit $\log n$ are $0.05427,\ 0.06082,\ 0.06417$. They rise toward the claimed $c_H/(12\pi^2)=0.067547$ ($c_H=8$) and are five percent below it at the last step. This is consistent with (5); it does not confirm the coefficient to better than five percent.
- $2/11$ is then exact arithmetic: $\frac{c_H}{12\pi^2}\big/\frac{11c_H}{24\pi^2}$. $8/11$ is four times that. The factor four (the frame term $r=1$ doubles the mixed bracket) was **not** re-derived here; it is CITED (line 202).

Domain and nature. The geometry is an $n^m\times n$ slab of aspect ratio one with a test on the middle half, and the coefficient is per unit $\log n$. The numbers are projected-variance lower bounds for one chosen current. They contain no direct term and are not net signed responses: with a window of time fraction $w$ the same formula gives $4w(1+r)^2/11$, which is $12/11>1$ at $w=3/4$, $r=1$ (CITED line 188). So $8/11>2/3$ on that geometry does not bear on the two-height question $d\to bd$ at fixed $n\ge4bd$. This note does not use $2/11$ or $8/11$.

### 6.2 Row 2064, the net determinant (`library/gap-net-screen-astra62.md`)

Quoted: the dressed slab class keeps the full one-loop rate, net fraction exactly 1, gain $g_1\log L$ per step (CITED lines 22, 138 eq. (6), 319); with ordinary finite outer walls the net fraction exceeds $35/44$ (CITED lines 173–182, 319).

Recovered on its own geometry (continuum transverse density, charged slab determinant):

- Closed forms for the time-Dirichlet integrals that enter that row's equation (1) were rederived with a computer algebra system (`contsym.py`); for example the spin part is $(K\coth K-1)/(4K^4)$.
- NUMERIC (`contcheck.py`): with $f(x)=x^2g_1^{\rm slab}(x)/(2\pi)$, $f(\infty)=g_1$ to the digits computed, so the Frullani difference with a common cutoff gives $g_1\log L$ in the zero-loss limit. The fraction 1 is recovered.
- The finite-wall loss coefficient is $\lim x\,(g_1-f(x))/g_1=0.80325$, below the bound $9\pi/22=1.285$ used in that row. So its inequality holds with room. With a common sharp cutoff $X=2\pi$ the retained fraction is $0.9078\ (L=2)$, $0.9224\ (L=3)$, $0.9308\ (L=4)$. Row 2064's "$>35/44=0.795$" and row 2082's "$>4199/4928=0.852$" for $L=2$ (CITED `library/gap-p4-band-carbon-check-astra62.md:50`) are valid lower bounds; the value is $0.908$.
- Lattice against continuum: the lattice density $D^{-2}g_D^{\rm lat}(p)$ from (1.2) matches $g_1^{\rm slab}(D|p|)$ within one to nine percent, improving with $D$ (ratios $0.981,1.008,1.024,1.002,1.013$ at $D=16$, $n=128$).

Correction of scope, not of the numbers. The fraction below one at finite cutoff is a property of the sharp transverse cutoff. On the Wilson lattice at $n=\infty$ the same ratio is **above** one at every finite $d$ computed (§5.1: $1.53$ at $d=1$ to $1.10$ at $d=8$). Only the limit 1 is common to both regulators. At finite aspect ratio the lattice ratio drops by an amount that row 2064's continuum density cannot see ($-0.137$ at $n=4bd$, $b=2$; §5.2). Also, the net determinant is an exact Gaussian evaluation; it corresponds to the exact nonlocal field $M=\tfrac12GA_1$. It gives no information on a field of finite range. The finite-range loss $bd\,L_n(R)$ of this note is additional.

### 6.3 Row 2082 §§1–3, wall and regulator conventions (`library/gap-p4-band-carbon-check-astra62.md`)

| convention | row 2082 | this note |
|---|---|---|
| measure | normalized Haar on every free link (CITED line 12) | same (§1.1) |
| frames | a constant frame change at either wall; after temporal gauge removal one Haar relative frame; positive normal Hessian (CITED lines 12, 14) | same: $\bar W$ removed exactly, §1.4 items 1–2 |
| bare start | at $N_t=1$ only temporal squares are differentiated, $H(1)\le\beta$ (CITED line 16) | $H(1)=\beta+H_1(1,n)+O(1/\beta)$, $H_1(1,n)<0$ for every $n\ge2$ computed |
| normalization | field-to-angle factor $D/(nA)$ (CITED line 26) | $D/n^3$ |
| constant sector | common transverse constant sector removed in the finite regulator (CITED line 35) | kept; its size is in §5.2 |
| regulator and limits | continuum spatial density, sharp cutoffs; at fixed $h$ the two limits of the **difference** commute; with both cutoffs fixed and $h\to\infty$ the difference tends to zero (CITED line 48) | lattice at both heights; $\beta\to\infty$ at fixed $(n,d,b)$, then $n$, then $d$ |

The last line of row 2082's column has a lattice counterpart: at fixed $n$ the decrement falls when $bd$ approaches $n$ (§5.2), so the aspect ratio must be stated with every fraction.

### 6.4 Row 1831 against row 2090: three different domains

1. **Fixed-box weak-coupling coefficient** (row 1831, `library/gap-step1-check-opus.md`). The checked statement is $K_{Ln}-K_n\to\frac{11}{8\pi^2}\log L$, "HOLDS as a coefficient statement. Order: g → 0 at fixed n, then n → infinity", and it "does not bound the full step at fixed g" (CITED line 68). Its domain is periodic and twisted tori with their zero-mode valleys, in that row's units; I did not re-derive the unit conversion to $g_1$. The present $H_1(D,n)$ is the same kind of object for the walled slab: $\beta\to\infty$ first at fixed $(n,D)$. §5.1 finds the same number 11 through $g_1=11/(3\pi^2)$.
2. **One-site counterexample** (row 2090, `library/gap-h1w-var-astra62.md`). Domain: $n=1$ only, every $\beta>0$, with the exact identity (1) of that row; $D\to-13/4$ as $\beta\to\infty$; at $\beta=2$ an enclosure $-1/40<D<-1/50$ that is ARGUED there, awaiting a kernel replay (CITED lines 45, 47). The row states that "the one-site torus lies outside the claim" (CITED line 30). This note reproduces $-13/4$ from the Hessian (§4) and adds (NUMERIC) that the Gaussian decrement is still negative at $n=2$ ($-0.2176$) and positive from $n=3$ ($+0.2093$; $+0.3073$ at $n=4$). So the sign failure at weak coupling is a property of boxes with $n\le2$.
3. **Missed trial bound at $n=4$** (row 2090, same file). Domain: $\beta=2$, $n=4$, heights $1\to2$, the two-parameter family "constant ramp plus commutator on the middle links" (range zero), a Monte Carlo guide: least trial upper bound $1.620910$, above $H(a)$ by $0.238687$ with standard error $0.008724$, "even though the measured decrement is positive"; "these estimates apply to this field family on this box" (CITED line 84). The row's RESULT says the inequality on $n\ge4$ "is neither proved nor refuted" (CITED line 169).

   Gaussian counterpart at the same box (NUMERIC; `row2090.py`, `optimum.py`). My reading of the row's commutator fields $C$ and $T$ as linear fields in the lower-wall-frame slice is ARGUED, not checked against that row's code. At $n=4$, heights $1\to2$, the true Gaussian decrement is $+0.30725$. The family $\{C,T\}$ loses $2.525$ and certifies nothing. The least loss over all fields of range 0 is $0.657$ (numerical optimum of a 32-parameter least-squares problem), more than the decrement. The best field of range 1 loses $0.00425$ and certifies $98.6$ percent of the decrement. So the miss at $n=4$ belongs to fields of range zero and to that small family. It is not evidence against range-one fields, and it says nothing about $\beta\to\infty$.

## 7. Lean, machines, provenance

- **Lean.** No Lean file was written and no Lean job was run. The PROVED items (§1, §2, Proposition 3.1, Lemmas 3.2 and 3.3, the first part of Remark 3.4) are hand algebra; none of them uses an exact finite computation as a proof step. Every number in §§4–6 is a floating-point guide. The rational values quoted in §4 ($13/4$, $-7/16$, $-739/3360$, $-1403/2400$) are floats identified with nearby fractions, except $-7/16$ and $13/4$, which also follow by hand ($D=1$ closed form; row 2090's limit).
- **Machines.** All numerics ran on the laptop, `nice`, one BLAS thread, below 2 GB, in the scratch folder beside this file. The Mac mini was not used for computation.
- **Provenance.** One author (Claude Fable 5.2, laptop subagent), one session. The two programs of §4 are different implementations on different data paths (quaternion words in real space against the colour-split Fourier form), but they have the same author; this is not a check by a second party. No other model read this note.
- **Repository.** Nothing was committed, pushed or posted. The record in `~/ym4d-lead/clone` was read and not edited.

Scripts (all in `cmte-slab-fable/`): `slabk.py` (Fourier form (1.1), (1.2)); `realspace.py` (link Hessian); `check4.py` (§4 table); `schur.py` (channels, kernel); `trial.py`, `epsrun.py` (explicit fields, $\epsilon$); `optimum.py` (LSMR optimum); `kernel.py` ($L_n$, $L_\infty$); `table1.py`, `analyze1.py` ($H_1$ tables); `final.py`, `mk_tables.py`, `asym.py` (§5 tables); `row2090.py`, `enginecheck.py`, `contsym.py`, `contcheck.py` (§6). Logs and data: `table1.json`, `Hinf.json`, `tails.json`, `Linf.json`, `eps*.json`, `eps.log`, `eps8.log`, `optimum2.log`, `final.log`, `final_rows.json`.

## 8. Answer to the brief

**Kernel.** In the uniform temporal slice the Hessian is block diagonal at $\theta=0$ between the wall-to-wall holonomy field $w$ and the spatial links $u$. The response field is (3.3): the holonomy field responds through the dipole kernel $\mu(k)=\sin k_s/\lambda(k)$, the same for every height $D$ and every box; the spatial links respond through the gapped time-Dirichlet propagator $g=a_{uu}^{-1}$. Orbital, spin and mixed terms are all inside $A_\theta$ of (1.1). PROVED by hand; verified to $10^{-15}$ mode by mode.

**Finite-case cross-check.** §4: a real-space link-Hessian program with a different slice agrees with the Fourier program to 12 digits for $(D,n)=(1,1),(2,1),(1,2),(2,2),(1,4),(2,4),(3,4),(4,4)$, and reproduces row 2090's one-site limit $-13/4$. A direct least-squares optimum over all range-$R$ fields at $(D,n)=(2,8)$ lies inside the proved bracket (3.5).

**Retained fraction after truncation, with remainder interval and domain.** For a field of sup-norm range $R=cd$ used at height $bd$, at Gaussian order,
$$
\frac{\Delta_G-bd\,L_n(cd)-\epsilon_{bd,n}(cd)}{g_1\log b}\ \le\ \rho_{\rm best}(b,d,n,c)\ \le\ \frac{\Delta_G-bd\,L_n(cd)}{g_1\log b},
$$
with $L_n$ the dipole tail (3.4), $L_\infty(R)\approx0.08819/(R+\tfrac12)$. The remainder interval has width $\epsilon/(g_1\log b)$, about $2e^{-7.8c/b}/(g_1\log b)$ for $c/b\ge\tfrac12$.

- Domain where the interval is above $2/3$ (computed, both ends): $c\ge2$ with $b=2$, $d\le4$; $b=3$, $d\le2$; $b=4$, $d\le2$; $n=4bd$, $8bd$ and the extrapolated $n=\infty$. Example: $b=2$, $c=2$: $[1.351,1.355]$ at $d=1$, $n=8$; $[0.867,0.870]$ at $d=4$, $n=\infty$. Also, with the optimised field of §5.5, $c=1$ at $d=1$ for $b=2,3,4$ at $n=4bd$, and $c=1$, $b=2$ at $(d,n)=(2,16)$ and $(3,24)$.
- Domain where the upper end is below $2/3$ (no field of that range works): $c=1$ at $d=6$ and $d=8$ for $b=2,3,4$ at the computed boxes ($n=4bd$, $8bd$, $\infty$), and at larger $d$ by the ARGUED limit; and, in the limit $d,n\to\infty$, every $c\le0.7122\,b/\log b$ ($c_*=2.055,1.945,2.055$ for $b=2,3,4$).
- Large $d$ with $c=3$, $b=2,3,4$: the interval tends to about $[0.772,0.772]$, $[0.782,0.784]$, $[0.760,0.772]$ at $n=\infty$, and is higher at finite aspect ratio. This uses the ARGUED limit of $\Delta_G$ and the GUESSED scaling of $\epsilon$.

Normalisation. All fractions above are fractions of the benchmark $g_1\log b$. As a fraction of the Gaussian decrement on the same lattice the retained part is $1-\text{loss}/\Delta_G$; the two agree as $d\to\infty$ at $n=\infty$. In the computed tables $\Delta_G>g_1\log b$ whenever $d\le4$, so this second fraction is the smaller one there (for example $b=2$, $d=4$, $c=2$, $n=\infty$: $0.73$ against $0.87$), and it is still above $2/3$ for $c\ge2$ in the two-ended domain except at $b=4$, $d=2$, $c=2$, $n=\infty$ ($0.65$ to $0.76$ against $0.83$ to $0.96$; that entry uses $\epsilon$ from an $n=3bd$ box).

**Allowance for the interacting Wilson error**, in units of $H(d)-H(bd)$ at its Gaussian value: table in §5.7. It is $0.17$ to $0.49$ for $c=2$, $b=2$, $d\le4$; $0.29$ to $0.52$ for $c=3$, $b=2$, $d\le3$; and tends to about $0.10$ ($n=\infty$) or $0.14$ to $0.21$ ($n=4bd$) for $c=3$, $b=2,3,4$ as $d\to\infty$.

**Where the interval straddles $2/3$.** (i) $c=1$ at $(b,d)=(2,4)$ for $n=4bd$, at $(3,2)$ and $(4,2)$, at $(2,2)$ for $n\ge32$ and $(2,3)$ for $n=48$; and at $(3,1)$, $(4,1)$ for $n\ge8bd$, where the optimisation was not run. (ii) $c=2$, $b=3$ in the limit $d,n\to\infty$: $[0.647,0.676]$. In both the unresolved term is $\epsilon$: the loss of the optimal range-$R$ treatment of the gapped spatial-link blocks, which is known only between zero and the hard-cut value. (iii) $c=2$, $b=2$ or $4$ in the double limit sits at $0.658$, below $2/3$ by $0.009$; this rests on the ARGUED limit $\Delta_G/(g_1\log b)\to1$, known numerically to about one percent, so it is not decided at the precision of this note.

**What limits the retained fraction.** The whole unavoidable loss is the $1/R$ dipole tail of the massless holonomy field. It is an infrared effect, its kernel does not depend on the height (the loss is $bd\,L_n(R)$), and no local dressing of the spatial links removes it. GUESSED: a design that treats the block average of the holonomy field at scale $R$ separately (conditioning on it, or a second, coarse response field for it) would remove this term; that is outside this row.

**What this note does not do.** It gives no bound at finite $\beta$. It does not prove the limits $n\to\infty$ and $d\to\infty$. It has no analytic bound for $\epsilon$. The covariance of the fields is ARGUED (§2). The factor four of row 2060's design II, the unit conversion of row 1831 and the mapping of row 2090's fields were not re-derived. The least-squares optimum was run only on five small boxes, $(D,n)=(2,4),(2,8),(3,12),(4,16),(6,24)$, and four of those runs stopped at an iteration limit.

RESULT: Row 2198, Gaussian method test only. PROVED by hand at Gaussian order: the joint SU(2) Wilson-slab quadratic form (1.1) with exact gauge and frame removal; the height-independent response kernel mu(k) = sin k_s / lambda(k) of the wall-to-wall holonomy field; the exact loss bd·L_n(R) of the explicit Schur field; and the floor loss >= bd·L_n(R) for every linear field of sup-norm range R, with L_inf(R) about 0.0882/(R+1/2). NUMERIC, not proved: for range 2d to 4d the retained fraction of g1 log b lies in [0.82, 1.40] over the two-ended domain (b = 2, d <= 4; b = 3 or 4, d <= 2; n = 4bd, 8bd and extrapolated infinity); range 3d tends to about 0.76 to 0.78 for b = 2, 3, 4 as d grows, leaving an allowance of about 0.1 of H(d)-H(bd) for the interacting error; range d fails at d = 6 and 8, and in the limit d, n to infinity every range below 0.712·b/log b times d fails. FAILED or not done: no bound at any finite beta; no Lean job; the limits in n and d and the block-truncation cost epsilon are numerical only; range 2d is undecided in the double limit (0.658 for b = 2, 4; interval [0.647, 0.676] for b = 3, unresolved term epsilon). First unproved step: a proved enclosure, uniform in d and in n >= 4bd, of Delta_G(b,d,n) - bd·L_n(cd) - epsilon, which is now floating-point tables and extrapolation; after it, a lower bound for H(d) and the trial bound at bd in the interacting Wilson measure.
