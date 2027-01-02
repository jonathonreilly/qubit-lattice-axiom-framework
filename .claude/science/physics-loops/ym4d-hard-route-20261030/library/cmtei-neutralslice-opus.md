# Row 2271 · Can a finite coarse observation control the neutral Wilson trace?

Author: Claude Opus 5.5 (laptop subagent, FINISH row 2271, committee Phase I probe).
Record read: `~/ym4d-lead/clone` at `d6286d10002cd77fc1e6aca07d882d9e07e710bd`.
`LIB/` below means `.claude/science/physics-loops/ym4d-hard-route-20261030/library/` in that clone.
Scripts and the Lean file are in
`<tmp>

## Summary of the answer

- **PROVED.** The brief's comparison is exact in both directions:
  $1-t\le V\le 1-t^2$, so $\Theta_0\le V/(1-V)$ and $V\le 1-(1+\Theta_0)^{-2}\le 2\Theta_0$.
  $V$ is the mean squared Hellinger distance between the laws of the opposite
  slice given two independent pins. It equals $1-e^{-I_{1/2}}$ for the
  order-1/2 Sibson information of the two antipodal slices.
- **PROVED (new reduction).** For *any* finite observation $B$, with
  $W(B)=\mathbb E\|v_X-\mathbb E(v_X|B)\|^2$ (the brief's first term) and
  $V_\pi$ the same Hellinger quantity computed from the finite matrix of
  joint bin probabilities $\pi(b,c)=\Pr(B(X_0)=b,B(X_h)=c)$,
  $$\sqrt{V_\pi}\ \le\ \sqrt V\ \le\ \sqrt{V_\pi}+2\sqrt2\,\sqrt{W(B)}.$$
  So the variation across bins is priced by the actual bin probabilities.
  The reduction loses only constants: a true entrance makes both terms small.
- **PROVED (symmetry price).** An observation invariant under a spatial
  symmetry group $G$ has $W(B)\ge 1-\operatorname{Tr}(P_GP_0T^D)/Z_0$. One-plaquette
  statistics and every inversion-even observation leave the whole
  non-invariant neutral weight in the "microscopic" term. The odd chair
  reading gives the explicit lower bound $W(B)\ge\langle G,P_0T^DG\rangle/Z_0>0$.
- **PROVED in the Gaussian comparison.** In the free lattice Maxwell field
  (massless, zero modes removed), observing the transverse modes with
  $|n|_\infty\le 11$ gives $W<1/(32\cdot7689)$ at every cutoff (Lean-checked
  arithmetic). The massless failure is then charged entirely to $V_\pi$.
  In the same model, and in a massive free field whose $V$ is uniformly
  small, the single-link telescoped sum behind row 2247's (14) grows like
  $1/a$. The inequality (14) is therefore false in Gaussian form at fixed
  physical mass and side.
- **New Wilson inequality (stated, not proved).** A within-cell,
  second-order form (CS) of the microscopic term. It replaces (14)'s
  supremum of first-order single-link responses by the bridge covariance of
  the two end forces, tested against within-cell increments.
- **Open.** Neither $W(B_\star)$ nor $V_\pi(B_\star)$ is estimated on the
  calibrated family, and no new coupling regime is reached.

## 1. Setting

**CITED.** Slice $X=\mathrm{SU}(2)^E$ with product Haar $dx$. $T$ is the
positive, gauge-projected transfer with half of each spatial plaquette weight
on each adjoining slice. $P_0$ averages over the eight spatial centre flips
and commutes with $T$. The kernel $K_j$ of $P_0T^j$ is continuous, symmetric
and strictly positive, and $K_iK_j=K_{i+j}$. The top neutral eigenvalue
$\lambda_0$ is simple with a strictly positive, normalized eigenfunction $u$.
See `LIB/cmteh-nexitc-astra62.md:111–146`.

Notation. $D=2h$, $Z_0=\int K_D(x,x)\,dx=\operatorname{Tr}(P_0T^D)$,
$g(x)=K_D(x,x)^{1/2}$, $p=g^2/Z_0$, $t=\lambda_0^D/Z_0$,
$\Theta_0=1/t-1$, $v_x(y)=K_h(x,y)/g(x)$, $\rho(x,x')=K_D(x,x')/(g(x)g(x'))$.

**PROVED (the neutral torus pair).** $P(x,y)=K_h(x,y)^2/Z_0$ is a probability
density on $X\times X$. It is symmetric, and both marginals equal $p$, since
$\int K_h(x,y)^2dy=K_D(x,x)$ by symmetry and sewing. On centre-invariant readings it is the law of the two
antipodal slices $(X_0,X_h)$ in the neutral period-$D$ ensemble, each slice
represented with a uniform centre orientation as in
`LIB/cmteh-nexitc-astra62.md:206–224`. That ensemble is the positive mixture
of the eight centre-twisted Wilson tori defining $\operatorname{Tr}(P_0T^D)$. All
readings used below ($v_x$, $B$) are centre-invariant. Write $\mu_x(dy)=K_h(x,y)^2dy/K_D(x,x)$ for
the law of $X_h$ given $X_0=x$, and $\ell(x,y)=P(x,y)/(p(x)p(y))$ for the
symmetric likelihood ratio. Then $v_x=\sqrt{d\mu_x/dy}$ and $\|v_x\|=1$.

## 2. The comparison, checked directly

**PROVED.** $\mathbb E_pv_X=\int g(x)K_h(x,\cdot)dx/Z_0=P_0T^hg/Z_0$, hence
$$
V=\mathbb E_p\|v_X-\mathbb E_pv_X\|^2=1-\frac{\langle g,P_0T^Dg\rangle}{Z_0^2}
 =\mathbb E_{p\otimes p}\,[1-\rho(X,X')].                              \tag{2.1}
$$
The last form uses $\langle v_x,v_{x'}\rangle=\rho(x,x')$, again by sewing.

*Upper bound on $\Theta_0$.* The Rayleigh quotient of the unit vector
$g/\sqrt{Z_0}$ gives $\langle g,P_0T^Dg\rangle\le\lambda_0^DZ_0$. So $1-V\le t$, and
$$
\Theta_0=\frac1t-1\le\frac{V}{1-V}.                                    \tag{2.2}
$$
At $V=1/7689$ this is exactly $1/7688$ (Lean `comparison_margin`). The
brief's allowance is the exact image of $V\le1/7689$.

*Reverse bound.* $P_0T^D$ is positive, trace class, with continuous kernel.
Mercer's expansion $K_D(x,x)=\sum_i\lambda_i^D\varphi_i(x)^2$ gives
$K_D(x,x)\ge\lambda_0^Du(x)^2$. With $u\ge0$ this yields
$\langle u,g\rangle\ge\lambda_0^{D/2}$. Positivity of the spectrum gives
$\langle g,P_0T^Dg\rangle\ge\lambda_0^D\langle u,g\rangle^2\ge\lambda_0^{2D}$. Hence
$$
1-t\le V\le1-t^2,\qquad V\le1-(1+\Theta_0)^{-2}\le2\Theta_0 .           \tag{2.3}
$$
So the test $V\le1/7689$ and the target $\Theta_0\le1/7688$ agree up to a
factor two. The test is not a stronger false target.

**PROVED (information form).** $\rho(x,x')=\int\sqrt{\mu_x\mu_{x'}}$ is the
Bhattacharyya affinity. Thus $V$ is the mean of
$1-\mathrm{BC}(\mu_X,\mu_{X'})$ over two independent pins. Also
$-\log(1-V)=-\log\int(\mathbb E_X\sqrt{\mu_X})^2$ is the Sibson information of
order $1/2$ between $X_0$ and $X_h$. Jensen gives
$D(\mu\|m)\ge-2\log\mathrm{BC}(\mu,m)$. Average over $X$, use Jensen again and
$\langle\mathbb E\sqrt{\mu_X},\sqrt m\rangle\le\|\mathbb E\sqrt{\mu_X}\|$ for the
marginal $m$. This gives
$$
\log(1+\Theta_0)\ \le\ -\log(1-V)\ \le\ \min\{2\log(1+\Theta_0),\ I(X_0;X_h)\}. \tag{2.4}
$$

**PROVED from cited inputs (strong coupling).** The four-pin bound of
`LIB/cmteh-nexitc-astra62.md:313–325` gives $\rho\ge e^{-\Delta_D/2}$
pointwise. Under the two $1/64$ child tests, $e^{\Delta_D/2}-1\le1/7688$,
so $V\le1-e^{-\Delta_D/2}\le1/7689$ for *every* $B$. This includes the regime
$0<\beta\le1/36$, $N\ge64$ of `LIB/cmteh-nexitc-astra62.md:409–420`. It is
where the brief's constant comes from. It is not new.

**Prior work (CHECKED against the record, by the author).** The family of
bounded affinity and Hellinger tests on complete antipodal slices is already
known to be equivalent to PUR-io (row 1602, reported at
`LIB/gap-direction7-astra62.md:18`). Row 1600's Lemma HS puts the affinity of
the two-slice law to its product in $[w_0^{3/2},w_0^{1/2}]$
(`LIB/gap-direction7-astra62.md:17`). So $V$ itself is not new. What follows
uses its Hilbert-space form, which admits an exact split by any observation.

## 3. The exact split for any observation

**PROVED.** Let $B$ take finitely many values $b$, $p(b)=\Pr_p(B=b)>0$.
Conditional expectation is an orthogonal projection, so
$$
V=W(B)+\mathrm{Bt}(B),\quad W(B)=\mathbb E\|v_X-\mathbb E(v_X|B)\|^2,\quad
\mathrm{Bt}(B)=\mathbb E\|\mathbb E(v_X|B)-\mathbb E v_X\|^2 .              \tag{3.1}
$$
In kernel terms $\mathbb E(v|B=b)=P_0T^h(g\mathbf 1_b)/(Z_0p(b))$ and
$$
W(B)=\sum_bp(b)\,[1-\bar\rho_b],\qquad
\bar\rho_b=\frac{\langle g\mathbf1_b,P_0T^Dg\mathbf1_b\rangle}{(\int_bg^2)^2}
          =\mathbb E[\rho(X,X')\mid B(X)=B(X')=b],                        \tag{3.2}
$$
with $X,X'$ independent. In likelihood form,
$W(B)=\sum_bp(b)\int p(y)\operatorname{Var}_{X\sim p|b}\sqrt{\ell(X,y)}\,dy$.

**PROVED (readings).** For $f\in L^2(dy)$ the scalar reading
$\langle f,v_x\rangle=(P_0T^hf)(x)/g(x)$ satisfies, exactly,
$$
\mathbb E\langle f,v_X\rangle^2=\frac{\langle f,P_0T^Df\rangle}{Z_0},\qquad
W(B)\ \ge\ \frac{\mathbb E\operatorname{Var}(\langle f,v_X\rangle\mid B)}{\|f\|_{L^2(dy)}^2}. \tag{3.3}
$$
The first identity is $\int p\,(T^hf)^2/g^2=\|T^hf\|^2/Z_0$. The second is
Cauchy–Schwarz on each bin. This is the reading-and-norm form of every lower
bound below.

**PROVED (scale filtration).** If $\mathcal F_0\subset\cdots\subset\mathcal F_J=\sigma(X)$,
then $W(\mathcal F_0)=\sum_{j<J}\mathbb E\|\mathbb E(v|\mathcal F_{j+1})-\mathbb E(v|\mathcal F_j)\|^2$.
The increments are orthogonal. A multiscale proof would bound one scale at a
time, as a sum of squares and not as an $L^1$ sum over links.

## 4. The variation across bins, priced by bin probabilities

Use the same $B$ on both slices. Put $\pi(b,c)=\Pr(B(X_0)=b,\,B(X_h)=c)$. It
is symmetric with marginal $\pi_X(b)=p(b)$. Put $\pi(c|b)=\pi(b,c)/p(b)$ and
$$
V_\pi=1-\sum_c\Big(\sum_bp(b)\sqrt{\pi(c|b)}\Big)^2
     =\tfrac12\sum_{b,b'}p(b)p(b')\sum_c\big(\sqrt{\pi(c|b)}-\sqrt{\pi(c|b')}\big)^2. \tag{4.1}
$$

**Theorem 4.1 (PROVED).** For every finite observation $B$,
$$
V_\pi\ \le\ V\ \le\ \big(\sqrt{V_\pi}+2\sqrt2\sqrt{W(B)}\big)^2,
\qquad V_\pi\le1-e^{-I(B(X_0);B(X_h))}.                                 \tag{4.2}
$$

*Lemmas.* (a) For $f\ge0$ on a probability space,
$\mathbb E(f-\sqrt{\mathbb Ef^2})^2=2\sqrt{\mathbb Ef^2}\operatorname{Var}f/(\sqrt{\mathbb Ef^2}+\mathbb Ef)\le2\operatorname{Var}f$.
(b) For nonnegative $g_X(Y)$, $\operatorname{Var}_Y\big(\mathbb E_Xg_X(Y)^2\big)^{1/2}\le\mathbb E_X\operatorname{Var}_Yg_X(Y)$.
Expand both sides. The claim reduces to Minkowski's inequality
$\|\mathbb E_Yg_\cdot(Y)\|_{L^2_X}\le\mathbb E_Y\|g_\cdot(Y)\|_{L^2_X}$.
(c) Let $\nu_b$ be the law of $X_h$ given $B(X_0)=b$ and $m=\mathbb E(v|B=b)$. Then
$\|\sqrt{\nu_b}-m\|^2\le W_b:=1-\|m\|^2$. Indeed $0\le m\le\sqrt{\nu_b}$ pointwise
by Jensen. So $\int(\sqrt{\nu_b}-m)^2\le\int(\sqrt{\nu_b}-m)(\sqrt{\nu_b}+m)=1-\|m\|^2$.

*X side.* Write $\psi(x)=\sqrt{\nu_{B(x)}}$ and $\eta=v-\psi$. Then
$V=\frac12\mathbb E\|v_X-v_{X'}\|^2$. Minkowski in $L^2(p\otimes p;L^2(dy))$ gives
$\sqrt V\le\sqrt{V_X}+(\mathbb E\|\eta\|^2)^{1/2}$, with
$V_X=\frac12\sum p(b)p(b')\|\sqrt{\nu_b}-\sqrt{\nu_{b'}}\|^2$. In fact
$\frac12\mathbb E\|\eta(X)-\eta(X')\|^2=\mathbb E\|\eta-\mathbb E\eta\|^2\le\mathbb E\|\eta\|^2$.
Inside a bin, $v_X-m$ has mean zero and $m-\sqrt{\nu_b}$ is constant. By (c),
$\mathbb E\|\eta\|^2=\sum_bp(b)(W_b+\|m-\sqrt{\nu_b}\|^2)\le2W$.

*Y side.* Let $q_c=p\mathbf1_c/p(c)$. For probability vectors the map
$(\pi_c)\mapsto\sigma=\sum_c\pi_cq_c$ satisfies
$\|\sqrt\sigma-\sqrt{\sigma'}\|^2=\sum_c(\sqrt{\pi_c}-\sqrt{\pi'_c})^2$, because the
$q_c$ have disjoint supports. Put $\bar\sigma_b=\sum_c\pi(c|b)q_c$. Then
$V_\pi=\frac12\sum p(b)p(b')\|\sqrt{\bar\sigma_b}-\sqrt{\bar\sigma_{b'}}\|^2$, and
Minkowski gives $\sqrt{V_X}\le\sqrt{V_\pi}+(\sum_bp(b)\|\sqrt{\nu_b}-\sqrt{\bar\sigma_b}\|^2)^{1/2}$.
Here $\nu_b=pF_b$ with $F_b(y)=\mathbb E_{X\sim p|b}\ell(X,y)$, and
$\bar\sigma_b=p\cdot\mathbb E_{Y\sim p|B(y)}F_b(Y)$. By (a) and then (b) with
$g_X=\sqrt{\ell(X,\cdot)}$,
$$
\sum_bp(b)\|\sqrt{\nu_b}-\sqrt{\bar\sigma_b}\|^2
\le2\sum_bp(b)\sum_cp(c)\operatorname{Var}_{Y|c}\sqrt{F_b}
\le2\,\mathbb E_{X\sim p}\sum_cp(c)\operatorname{Var}_{Y|c}\sqrt{\ell(X,Y)}=2W.
$$
The last equality is (3.2) in likelihood form after exchanging the names of
the slices. This uses only $\ell(x,y)=\ell(y,x)$ and the equal marginals.
Together: $\sqrt V\le\sqrt{V_\pi}+2\sqrt{2W}$.

*Lower bound.* $\mathrm{BC}(\mu_x,\mu_{x'})\le\mathrm{BC}(B_*\mu_x,B_*\mu_{x'})$ by
Cauchy–Schwarz on each bin. Then Jensen,
$\mathbb E[\sqrt{\tau_X(c)}\mid b]\le\sqrt{\pi(c|b)}$, gives $1-V\le1-V_\pi$. The
information bound is (2.4) applied to the finite pair. ∎

**Budget (PROVED, Lean `split_budget`).** If $V_\pi\le1/(4\cdot7689)$ and
$W\le1/(32\cdot7689)$, then $V\le1/7689$ and $\Theta_0\le1/7688$. Any pair with
$\sqrt{v}+2\sqrt2\sqrt w\le7689^{-1/2}$ works. The brief's split
$W\le1/(2\cdot7689)$ still needs the bin term $\mathrm{Bt}\le1/(2\cdot7689)$. That
term involves the fine opposite slice. Theorem 4.1 trades it for the finite
matrix $\pi$ at the price of a factor $8$ on $W$. Rare bins cost at most
$2\sum_{\rm rare}p(b)$ in $V_\pi$. Conversely $\Theta_0\le\theta$ forces
$W,V_\pi\le1-(1+\theta)^{-2}$, so no true entrance fails this test.

**GUESSED (guide only).** On 4000 random positive toy kernels with 4–16
states, the largest observed $(\sqrt V-\sqrt{V_\pi})/\sqrt W$ was
$1.0000006$ (`toy_constant.py`, floating point). The constant $2\sqrt2$ may
improve to $1$. The additive form $V\le V_\pi+W$ is false on such toys,
with observed ratio 34 (`toy_constant2.py`). `toy_identities.py` checked
(2.1)–(4.2), (3.3) and Lemma 5.1 on 400 toys to rounding error. None of
these computations is a proof step.

## 5. The price of a symmetric observation

**Lemma 5.1 (PROVED).** Let $G$ be a finite group of measure-preserving
slice maps with $U_gP_0T=P_0TU_g$, $(U_gf)(y)=f(g^{-1}y)$, and $P_G$ the
average of $U_g$. If $B\circ g=B$ for all $g$, then
$$
W(B)\ \ge\ 1-\frac{\operatorname{Tr}(P_GP_0T^D)}{Z_0}
 =\sum_{\rho\ne\rm triv}\frac{\operatorname{Tr}(P_\rho P_0T^D)}{Z_0}. \tag{5.1}
$$
*Proof.* $K_h(gx,y)=K_h(x,g^{-1}y)$ gives $v_{gx}=U_gv_x$, and $p$ is
$G$-invariant. Hence $\mathbb E(v|B=b)=U_g\mathbb E(v|B=b)$ lies in the range of $P_G$.
So $\|v_x-\mathbb E(v|B)\|\ge\|v_x-P_Gv_x\|$. Finally,
$\mathbb E\|P_Gv_X\|^2=\int(P_GP_0T^D)(x,x)dx/Z_0$. ∎

*Consequences.*
1. **One-plaquette statistics.** Binned values of $\sum_pf(U_p)$ are
   invariant under translations and the full cubic group. Their $W$
   contains every neutral state with nonzero momentum, every non-$A_1^+$
   state and every inversion-odd state. These are infrared states, not
   microscopic ones. In a gapped box, a glueball with momentum $2\pi/r$ has
   weight comparable to the one at rest. So a symmetric $B$ never isolates
   ultraviolet information.
2. **Odd chair (PROVED).** Take $G$ from (12) of
   `LIB/cmteh-nexitc-astra62.md:489–511`: neutral, gauge invariant,
   inversion-odd, Haar norm one. If $B$ is invariant under that inversion,
   $\mathbb E(\langle G,v\rangle|B)=0$, and (3.3) gives
   $W(B)\ge\langle G,P_0T^DG\rangle/Z_0$. Spectral Jensen gives
   $\langle G,T^DG\rangle\ge\langle G,TG\rangle^D$. With
   `LIB/cmteh-nexitc-astra62.md:523–537`, this is $\ge(r_\beta^6e^{-2\beta P})^D>0$
   in that file's normalization. The bound is explicit but volume-small. Its
   size on the calibrated family is unknown.
3. **Gauge and centre.** Both act trivially on $v_x$
   ($K^{\rm n}_h(cx,y)=K^{\rm n}_h(x,y)$, and gauge invariance holds in each pin
   separately). Requiring gauge- and centre-invariant readings costs nothing.
   Lemma 5.1 constrains only spatial symmetries. A fixed coarse network breaks
   translations, and it must also break inversion.
4. **Massless Gaussian (PROVED in the model of §6).** Every one-quantum
   state has momentum $k\ne0$. A translation-invariant $B$ therefore has
   $W\ge\sum_{k,\rm pol}e^{-u_k}/(1+\Theta)\ge12e^{-2\pi}/(1+\Theta)$, at every
   cutoff. This is about 340 times the budget $1/(2\cdot7689)$ when
   $\Theta$ is of order $10^{-2}$ (floating-point evaluation).

## 6. Gaussian comparison: massless low modes kept

**Model (definition).** $\mathcal M_0$ is the transverse free lattice Maxwell
field on a slice $\mathbb Z_D^3$ with zero modes removed. Each $k\ne0$ carries two
polarizations, with $\omega_k^2=\sum_i4\sin^2(k_i/2)$ and $k=2\pi n/D$. The
one-step kernel per mode is $\exp\{-[\cosh\tilde\omega(x^2+y^2)-2xy]/2\}$ with
$\cosh\tilde\omega_k=1+\omega_k^2/2$. Put $u_k=D\tilde\omega_k$. **ARGUED:** this
is the quadratic part of the temporal-gauge Wilson transfer. $V$, $W$, $V_\pi$
and $\rho$ are invariant under linear rescaling of coordinates, so the
$\sqrt\beta$ normalization drops out. The flat-holonomy zero modes are
treated in the remark after (G3). $\mathcal M_m$ is the one-component scalar
with $\omega_k^2=\mu^2+\sum_i4\sin^2(k_i/2)$, $\mu=ma$, including $k=0$.

**PROVED (per-mode formulas).** The $j$-step kernel is
$\exp\{-[\alpha_j(x^2+y^2)-2\gamma_jxy]/2\}$ with
$\alpha_j=\sinh\tilde\omega\coth(j\tilde\omega)$ and $\gamma_j=\sinh\tilde\omega/\sinh(j\tilde\omega)$.
This is the one-step case plus the Mehler semigroup law. Hence
$\rho_k(x,x')=\exp[-\gamma_D(x-x')^2/2]$. The law $p$ is centred normal with
$\sigma_k^2=[2\sinh\tilde\omega_k\tanh(u_k/2)]^{-1}$, and
$\gamma_D\sigma_k^2=[4\sinh^2(u_k/2)]^{-1}$. A Gaussian integral gives
$\mathbb E\rho_k=(1-\operatorname{sech}u_k)^{1/2}$. All quantities factor over modes:
$$
V=1-\prod_{k,\rm pol}(1-\operatorname{sech}u_k)^{1/2},\qquad
1+\Theta=\prod_{k,\rm pol}(1-e^{-u_k})^{-1}.
$$

**PROVED (dispersion).** $u_k\ge2|n|_\infty$ at every $D$. Proof:
$\sin(|k_i|/2)\ge|k_i|/\pi$, so $\omega\ge4|n|_\infty/D$. Also
$\operatorname{arcsinh}z\ge z/\sqrt{1+z^2}$ (decreasing integrand) and $\omega/2\le\sqrt3$, so
$\tilde\omega=2\operatorname{arcsinh}(\omega/2)\ge\omega/2$. For $n=\pm e_i$, also
$u\le2\pi$, since $\operatorname{arcsinh}z\le z$.

**(G1) PROVED: the microscopic term is uniform in the cutoff.** Let $B_S$
observe the mode coordinates with $0<|n|_\infty\le n_B$. These are
plane-wave averages of the gauge-invariant transverse field at resolution
$r/(2n_B+1)$. Then $X-X'$ lives on the unobserved modes, and
$$
W(B_S)=1-\prod_{k\notin S}(1-\operatorname{sech}u_k)^{1/2}\le\sum_{k\notin S,\rm pol}\operatorname{sech}u_k
\le4\sum_{m>n_B}(24m^2+2)e^{-2m}.
$$
The shell $|n|_\infty=m$ has at most $24m^2+2$ points. Also
$\operatorname{sech}u\le2e^{-u}$. By $e^2>7$, $24m^2+2\le C2^m$ from $m=M$ onward
(base case and doubling step), and the geometric tail, $W\le4C(7/5)(2/7)^M$.
For $n_B=9$ ($M=10$, $C=3$) this is $<1/(2\cdot7689)$. For $n_B=11$ ($M=12$,
$C=1$) it is $<1/(32\cdot7689)$. All exact arithmetic is Lean-checked
(`e2_partial_sum`, `shell_counts`, `shell_bases`, `shell_step`,
`gauss_budget_half`, `gauss_budget_split`).

*Bins.* Cut each observed coordinate at width $\varepsilon\sigma_k$ on
$[-R\sigma_k,R\sigma_k]$ and add two overflow bins. Use $1-\prod\rho_k\le\sum(1-\rho_k)$,
the product structure and $\operatorname{Var}\le(\text{width})^2/4$. This gives
$$
W\le\sum_{k\notin S}\operatorname{sech}u_k+\sum_{k\in S}\Big[\frac{\varepsilon^2}{16\sinh^2(u_k/2)}+\Pr(|Z|>R)\Big],
$$
again uniform in $D$, with $|S|=2((2n_B+1)^3-1)$ coordinates. The number of
joint cells is finite but astronomically large. It is fixed before the
cutoff varies.

**(G2) Where the massless failure is charged (PROVED in the model).** The
twelve modes $n=\pm e_i$ give $\Theta\ge12e^{-2\pi}$ and $V\ge1-t=\Theta/(1+\Theta)$.
This is far above $1/7689$, so $\mathcal M_0$ fails, as a massless theory must.
By (4.2), $\sqrt{V_\pi}\ge\sqrt V-2\sqrt2\sqrt{W(B_S)}$, and with $n_B\ge9$
the failure sits in the coarse matrix $\pi$. Numerically
$V_\pi\gtrsim0.015$ (floating-point guide). The retained variance is charged
to the finitely many resolved low modes, not to the microscopic term.

**(G3) PROVED in the model: the telescoped single-link route grows like $1/a$.**
Shift slice coordinate $e$ by $\delta$. The far-pin log response
$R_e=[\log K_h(x+\delta1_e,y)-\log K_h(x,y)]-[\cdots y']$ is exactly
$\delta\sum_k\psi_k(e)\gamma_h(k)(y_k-y'_k)$, where $\psi_k$ is the
orthonormal mode profile. For signs $s_e=\operatorname{sgn}\psi_{k_*}(e)$ and
$y,y'$ independent from $p$,
$$
\mathbb E\Big(\sum_e|R_e|\Big)^2\ge\mathbb E\Big(\sum_es_eR_e\Big)^2
\ge\delta^2\|\psi_{k_*}\|_1^2\,\frac{\sinh\tilde\omega_{k_*}}{\sinh^2(\tilde\omega_{k_*}h)\tanh(\tilde\omega_{k_*}h)},
\quad \|\psi\|_1\ge\|\psi\|_\infty^{-1}.
$$
- In $\mathcal M_0$ take $|n|=1$ with $\|\psi\|_\infty\le(2/D^3)^{1/2}$. Then
  $\tilde\omega\ge2/D$ and $\tilde\omega h\le\pi$. The root mean square of
  $\sum_e|R_e|$ is at least $\delta D/\sinh\pi$.
- In $\mathcal M_m$ take $k=0$, where $\|\psi\|_1=D^{3/2}$. Then $D=r/a$,
  $ma\le1$, $\tilde\omega_0\in[2ma/\sqrt5,\,ma]$, and the root mean square
  is at least
  $\delta\,r^{3/2}(2m/\sqrt5)^{1/2}/(a\sinh(mr/2))\to\infty$ as $a\to0$.
  Meanwhile $u_k\ge\max(2mr/\sqrt5,\,2|n|_\infty)$, so
  $V\le2\sum_n\exp[-\max(2mr/\sqrt5,2|n|_\infty)]$, uniformly in $a$.

The analog of (14)'s sum $B_h=\sum_e\sup|R_e|$ is at least
$\sup_{y,y'}\sum_e|R_e|$, which is at least this root mean square. So at fixed
physical $m,r$ the requirement $B_h\le1/64$ fails for small $a$, while $V$
stays uniformly small. The loss is the $L^1$-versus-$L^2$ ratio
$\|\psi\|_1\sim D^{3/2}$ of a delocalized low mode, times its amplitude
$\sim\sqrt{ma}$. **ARGUED:** in weak-coupling Wilson the typical
configurations are near Gaussian, so (14)
(`LIB/cmteh-nexitc-astra62.md:577–599`) fails on the calibrated family at
fixed physical side. That would close the (14) route. This is not proved
for Wilson.

*Zero modes (ARGUED).* In compact U(1) the flat holonomies form rotors
with inertia $\beta N$. At $N=D$ the opposite-slice law of a rotor has angular
width $\beta^{-1/2}$. A fixed bin width then leaves $W$ of order one as
$\beta\to\infty$, and $\Theta$ is also large there. The failure is genuine and
infrared. In the gapped SU(2) target the corresponding neutral sector
(squared winding traces) is expected to be lifted. It must be read by $B$
through even-winding words.

## 7. One explicit coarse observation $B_\star$

All choices are fixed before the cutoff varies (first shape
$\Sigma_0=D^3$, time $D=r/a$, physical side $r$).

1. **Smoothing.** Run three-dimensional Wilson gradient flow of the slice
   links to lattice flow time $\tau=(b/a)^2/8$, with $b=r/M$ and $M=23$
   (the Gaussian guide $n_B=11$ needs $2n_B+1\le M$). **PROVED:** the flow is
   gauge-equivariant and centre-equivariant. A plaquette meets a flipped
   sheet in $0$ or $2$ links, so each staple of a flipped link flips with it,
   and the force is unchanged.
2. **Coarse network.** Use sites $z_j=\lfloor jD/M\rfloor$, $j\in\mathbb Z_M^3$.
   Each coarse link is the ordered product of flowed links along the straight
   segment. This gives $3M^3$ coarse links.
3. **Observation.** $B_\star(x)$ is the cell containing the coarse
   gauge-and-centre orbit of $x$. The cells form a fixed finite measurable
   partition of the compact orbit space $\mathrm{SU}(2)^{3M^3}/(\text{gauge}\times\mathbb Z_2^3)$,
   each of diameter at most $\varepsilon$ in the metric
   $\min_{g,c}\max_\ell|U_\ell-(gcU')_\ell|$, with $\varepsilon$ fixed.
   **CITED:** the traces of single products, pairs and triples of the based
   tree-complement coarse holonomies (finitely many) separate gauge orbits, and centre averaging keeps the even-winding
   words. So $B_\star$ is realized by binning a finite Wilson-loop network
   (`LIB/cmteh-nexito-astra62.md:101–108`). The cells distinguish an orbit
   from its inverted image, so inversion-odd coarse readings such as the
   flowed chair at scale $b$ are included. Lemma 5.1 does not apply.
4. **Shared return paths (PROVED identity, ARGUED use).** For $R$ Haar and
   independent of $a,b$, character orthogonality gives
   $\int\operatorname{tr}(aR)\operatorname{tr}(bR)\,dR=\operatorname{tr}(ab^{-1})/2$. With half-traces
   $x(\cdot)$, $\operatorname{Cov}(x(aR),x(bR))=x(ab^{-1})/4$. Two thin loops that are
   each smoothed in the sense of `LIB/cmteh-nexito-astra62.md:110–137`
   therefore leak the microscopic plaquette $ab^{-1}$ through their joint
   bin. An observation built from thin loops is not coarse, whatever their
   length. In $B_\star$ every word uses flowed coarse links. The leaked word
   is then a flowed scale-$b$ loop, which is coarse.

The finite numbers are $M=23$, the flow time, $\varepsilon$, and the number of
cells $N(M,\varepsilon)<\infty$. No quantity in $B_\star$ depends on $a$
except through the fixed physical $b$.

## 8. The microscopic Wilson inequality

**PROVED (second-order form).** $\log K_D$ is real-analytic on
$X\times X$ at a finite lattice. Its mixed second difference is
$$
L(x,x')=\log\frac{K_D(x,x)K_D(x',x')}{K_D(x,x')^2}
 =\int_0^1\!\!\int_0^1\big\langle\dot\gamma(s),H_D(\gamma(s),\gamma(t))\dot\gamma(t)\big\rangle\,ds\,dt\ \ge0,
$$
for any path $\gamma$ from $x$ to $x'$. Here, for $D\ge2$,
$$
H_D(x,z)_{ee'}=\nabla_{x_e}\nabla_{z_{e'}}\log K_D(x,z)
 =\beta^2\operatorname{Cov}^{\rm n}_{x\to z}\big(J_e,J'_{e'}\big).
$$
$J_e$ is the gradient at $x_e$ of the half-trace of the unique temporal
plaquette at the $x$ end, and $J'_{e'}$ is the same at the $z$ end. The
covariance is in the neutral bridge, with the seam label included. The
spatial half-weights depend on one end only and drop out. Since
$1-\rho=1-e^{-L/2}\le L/2$, and $\rho(x,gx')=\rho(x,x')$ for slice gauges $g$,
$$
W(B)\ \le\ \tfrac12\,\mathbb E\big[L(X,g_*X')\ \big|\ B(X)=B(X')\big]  \tag{CS}
$$
for any measurable gauge alignment $g_*$. In $\mathcal M_0$, $H_D$ is the
constant matrix $\sum_k\gamma_D(k)\psi_k\psi_k^{\sf T}$, and (CS) reproduces (G1).

**The genuinely new Wilson inequality (OPEN).** On $\Sigma_0$, along one
common infinite set of $K$ with $a=L^{-K}$, $\beta=\beta_K$, $D=r/a$:
$$
\tfrac12\,\mathbb E\Big[\int\!\!\int\langle\dot\gamma,\,\beta^2\operatorname{Cov}^{\rm n}_{D}(J_0,J_D)\,\dot\gamma\rangle\ \Big|\ B_\star(X)=B_\star(X')\Big]
\ \le\ \frac1{32\cdot7689},                                            \tag{8.1}
$$
together with the coarse-matrix bound $V_\pi(B_\star)\le1/(4\cdot7689)$.
In words: the end-to-end force covariance of the neutral period-$D$ bridge,
tested on two independent slices that agree at resolution $b=r/23$, is
small.

**How it differs from the cited results (CHECKED by the author against the
primary files).**
- Row 2247 (14) (`LIB/cmteh-nexitc-astra62.md:577–599`): a supremum over all
  pins of a *first-order* single-link far-pin response, summed in $L^1$ over
  $3N^3$ links. Its Gaussian analog grows like $1/a$ (G3). (8.1) is an
  average over pins weighted by $p$. It is *second order* (a covariance) and
  tested only on within-cell increments, so it involves a quadratic form and
  no $L^1$ sum. Its Gaussian analog is uniform in the cutoff (G1). (14) implies
  (8.1) up to constants: $L\le\Delta_D$ pointwise, and row 2247 (8)–(9)
  bound $\Delta_D$ by the two child sums. The converse fails in the
  Gaussian model.
- Row 2252 (9) (`LIB/cmteh-nexito-astra62.md:139–169`): crossing probabilities
  for *all* neutral events, microscopic ones included. It is equivalent to the
  neutral gap only, without multiplicity. Here $V$ includes multiplicity
  ((2.3)), and the microscopic events are isolated in $W$.
- Row 1337 (16) (`LIB/gap-solve44-astra62.md:174–205`): an integral over
  per-link heat-noise time of the squared differences of first-order forces.
  Its local bound grows as $N\beta$. Here the observation is deterministic,
  gauge covariant and spatially coarse, and the split (3.1)/(4.2) is exact
  and finite.

## 9. Mixtures

**ARGUED (coexistence twin).** In the cited two-phase action
(`LIB/cmteh-nexitc-astra62.md:50–61`), the two phase vacua give a
nearly degenerate pair of neutral levels, so $\Theta$ is of order one. Let
$B$ contain one binned slice-averaged plaquette reading. It is coarse, a
single global reading. The two phases differ by at least $1/2$ in its mean,
and it concentrates. So $B$ reads the phase label. If each phase is gapped,
$W(B)$ is the within-phase term, which is small. The failure is charged to
$\pi$: with two equally likely, perfectly correlated labels, (4.1) gives
$V_\pi=1/2$. So passing the microscopic test certifies nothing alone. The
coarse matrix carries the whole coexistence obstruction. This is why the
brief's remark holds: small bin probability or high spectral index does not
price the term across bins. Only (4.2) with the actual $\pi$ does.

## 10. Four shapes, charged sectors, units of the budget

**PROVED.** Sections 2–5 and 8 use only positivity, symmetry, trace class
and sewing of $P_0T$. They hold verbatim on each $\Sigma_i=(2D)^iD^{3-i}$, and
with $P_0$ replaced by $I$ (the unprojected kernel pays all eight sectors
directly). **CITED:** with $\Theta_{\rm n}\le1/7688$ and charged ratio
$\rho\le1/6000$ on each box, $\Theta_{\rm all}<3/10000$, and the four shapes
give $\Phi_2(D)<9/1000$ (`LIB/cmteh-nexitc-astra62.md:334–356`). The
unprojected route needs $V_{\rm all}\le3/10003$ on each box.

In units of the per-shape budget $V\le1/7689$: $W(B_\star)$ costs $8W$ at
leading order plus the cross term $4\sqrt{2V_\pi W}$. $V_\pi$ costs itself.
The split above spends $1/4$ of the budget on each square root. None of the
three terms is bounded on the calibrated family.

## 11. Verification

**CHECKED (Lean kernel).** Lean 4.36.0 (commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) on the Mac mini, folder
`/Volumes/SANDISK SSD/lean-replay/r2271`, reached over `ssh bridger`. Free
memory before the run was 67%. The command `~/.elan/bin/lean -j1 -M 4000
R2271Budget.lean` exited 0. The first attempt failed in `shell_step`, where
`omega` could not handle a product. The proof was rewritten with explicit
expansions and rerun. The file uses core only, with `decide` and elementary
rewriting plus `omega`. There is no `native_decide` and no `sorry`. SHA-256:
`4c076662e6d2d61e993d8ea9a0240a83b03049ac61ad5017677b7bb30af8e260`.
Verbatim axiom output:

```text
'R2271.comparison_margin' does not depend on any axioms
'R2271.split_budget' does not depend on any axioms
'R2271.e2_partial_sum' does not depend on any axioms
'R2271.shell_counts' does not depend on any axioms
'R2271.shell_bases' does not depend on any axioms
'R2271.shell_step' depends on axioms: [propext, Quot.sound]
'R2271.gauss_budget_half' does not depend on any axioms
'R2271.gauss_budget_split' does not depend on any axioms
```

The Lean file checks only exact arithmetic: margins, $e^2>7$ by a partial
sum, shell counts, tail base cases, the doubling step and the two Gaussian
budgets. Everything else is a hand proof by the author. No second agent
checked this note. Floating-point toy computations (`toy_identities.py`,
`toy_constant.py`, `toy_constant2.py`) are guides only.

RESULT: PROVED that the brief's test is exact in both directions ($1-t\le V\le1-t^2$, so $V\le1/7689\Rightarrow\Theta_0\le1/7688$ and $V\le2\Theta_0$); that for any finite observation $\sqrt{V_\pi}\le\sqrt V\le\sqrt{V_\pi}+2\sqrt2\sqrt{W(B)}$, which prices the variation across bins by the actual joint bin probabilities of opposite slices; that a symmetry-invariant observation keeps all non-invariant neutral weight in $W$ (one-plaquette statistics miss the odd chair channel with $W\ge\langle G,P_0T^DG\rangle/Z_0>0$); and, in the free lattice Maxwell comparison with massless modes kept, that observing $|n|_\infty\le11$ gives $W<1/(32\cdot7689)$ at every cutoff while the failure is charged to $V_\pi$, and that row 2247's single-link telescoped quantity (14) grows like $1/a$ even in a massive free field with uniformly small $V$. FAILED/OPEN: no estimate of $W(B_\star)$ or $V_\pi(B_\star)$ for Wilson on the calibrated family and no new coupling regime (strong coupling is only the cited $\beta\le1/36$ control). The first unproved step is the second-order within-cell inequality (8.1), $W(B_\star)\le1/(32\cdot7689)$ through the neutral end-force covariance, on $\Sigma_0=D^3$ at $D=r/a$, $\beta=\beta_K$ for a common infinite set of $K$, followed by $V_\pi(B_\star)\le1/(4\cdot7689)$, then the same on the other three shapes with the charged ratio.
