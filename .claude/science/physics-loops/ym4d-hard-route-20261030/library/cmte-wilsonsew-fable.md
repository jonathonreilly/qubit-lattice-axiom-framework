# FINISH row 2218 — Wilson two-cut sewing with a dressed twist (committee probe, Fable lane)

Lane: Claude Fable 5.2, laptop subagent, 2026-12-05. Research text. It grants no status.
Scripts and logs: `cmte-wilsonsew-fable/` next to this file (`oneloop.py`, `drive.py`, `fixedn.py`, `profile.py`, `kmin.py`; logs `run_*.jsonl`, `run_*.log`).
No Lean job was run. No proof step below uses a finite computation, so the kernel has nothing to replay.
Labels follow the process appendix: PROVED, CHECKED (by whom), ARGUED, GUESSED, CITED.
"CHECKED numerically" always means: floating point, by this lane only, a guide and never a proof step.

## 0. What this row returns

1. **PROVED.** The first derivative of the slab mass vanishes pointwise in the far slice for SU(2). It does **not** vanish for U(1), so the brief's sewing formula is special to a connected simple group (§1).
2. **PROVED.** An exact identity for every height $D$, every far slice $z$, every spatial side $n\ge3$ and every $\beta>0$: after one explicit gauge-covariant change of variables (the twist transported along time lines from the twisted wall), the curvature is a direct term, plus a non-Abelian commutator cost on the interior spatial plaquettes, minus the variance of an explicit score (Theorem A, §3). In U(1) the commutator terms vanish identically and $H(D)\le\beta$ follows for every $D$. In SU(2) they do not.
3. **PROVED.** The signed inequality of this row (Theorem B, §4): for every smooth interior response $W$,
$$H(D)=\frac D{n^3}\Big\{\mathbb E[-\tilde A'']-2\,\mathbb E[W\tilde A']-\mathbb E[W\delta_W]\Big\}-\frac D{n^3}\operatorname{Res}(W),\qquad \operatorname{Res}(W)=\mathbb E\big[(J+\delta_{R+W})^2\big]\ge0 .$$
Dropping the residual gives a ceiling for $H(D)$ whose price is a sum of **one-point** expectations of local observables. A floor for $H(D)$ needs an upper bound on the residual, which is the variance of an extensive sum.
4. **CHECKED numerically (this lane).** The Gaussian value of that ceiling with the exact linear response is $\beta+h_1(D,n)$. The table in §5 gives $h_1$ for $1\le D\le32$ at $n=4D$. Successive doubling slopes approach $g_1=11/(3\pi^2)$ from above. In the transported frame the commutator cost and the orbital variance are each of order $D^3$ and cancel to order $D$; the remaining order-$D$ parts cancel against the field-strength variance **and twice the orbital–spin covariance**. Dropping the covariance changes the answer at order $D$.
5. **Not proved: any decrement for $D\ge2$.** The proved range is $d_*(\beta)=1$ (the bare start $H(1)\le\beta$ of row 2082). The net proved gain per log length is zero. The first unproved step is a uniform-in-$n$ evaluation of the local one-point expectations in Theorem B to relative accuracy $o(D^{-3})$ (§6). The power count of the errors of this field in this frame gives $D\lesssim\beta^{1/4}$ up to logarithms (ARGUED), not a proof.
6. **Second cut (§7).** PROVED: a response that keeps the cut fixed is exact for the variance but its gain is the pin average of the same function, so matched pins give no decrement by themselves. ARGUED with exact formulas: the response that does produce the decrement must move the cut, and at the second cut it twists a **rough interface in a transported frame**. The interface commutator term $2\beta\,c(d)\sum_{x,j}X\cdot(\operatorname{Im}\mathsf X\times\operatorname{Im}\mathsf E)$ at the cut, which is identically zero at a flat wall, is the term that no longer satisfies the first-step premise. Its one-loop size is given in §7.
7. **Tests (§8).** U(1) in four dimensions: every gain term of this field vanishes identically; the U(1) decrement is a boundary effect of order $1/D$. Five dimensions: the logarithm becomes $\text{const}+c/D$. Three dimensions: the coefficient is linear in $D$, and the error count (ARGUED) stops this field in this frame at $D\approx\beta^{1/3}$, before $\sqrt\beta$ and far before the exit length of order $\beta$; in 3D U(1) the gain is identically zero, so the field cannot produce a false Abelian exit.

## 1. Conventions, first derivative, sewing

SU(2) is the group of unit quaternions. $\operatorname{Re}q=\frac12\operatorname{tr}q$, $\operatorname{Im}q\in\mathbb R^3$. For imaginary $u,v$: $uv=-u\cdot v+u\times v$.
The spatial torus is $\Lambda=(\mathbb Z/n)^3$, $n\ge3$. Time levels are $t=0,\dots,D$. Spatial links are $U_\mu(x,t)$, $\mu=1,2,3$. Temporal links $U_0(x,t)$ join $(x,t)$ to $(x,t+1)$.
The weight is $\exp(\beta\sum_p\operatorname{Re}U_p)$ against product Haar probability on the free links; this is the brief's weight up to a constant.
Level 0 is the twisted wall: $U_s(x,0)=e^{\theta X}$ for one spatial direction $s$ and a unit imaginary $X$, and $U_j(x,0)=1$ for $j\ne s$. Level $D$ is a prescribed slice $z$; $z=\mathbf 1$ is the flat wall. Spatial plaquettes inside level 0 or level $D$ carry weight $\beta/2$. The level-0 spatial plaquettes equal 1 for every $\theta$.
$k_D(\theta X,z)$ is the integral over the temporal links of all $D$ layers and the spatial links of levels $1,\dots,D-1$.
$$H(D)=\frac D{n^3}\,\partial_\theta^2\big[-\log k_D(\theta X,\mathbf 1)\big]_{\theta=0}.$$
The classical value is $\beta$: $D$ layers, each with $n^3$ time–$s$ plaquettes at angle $\theta/D$.

**Lemma 1 (PROVED).** For every $D\ge1$, every slice $z$ and every $g\in$ SU(2), $k_D(\theta\,gXg^{-1},z)=k_D(\theta X,z)$. Hence $v\mapsto k_D(v,z)$ is a smooth rotation-invariant function of $v\in\mathbb R^3$, $\partial_\theta k_D(0,z)=0$ for every $z$, and $u_D(z):=-k_D''(0,z)/k_D(0,z)=-\partial_\theta^2\log k_D(0,z)$ does not depend on $X$.

*Proof.* $e^{\theta gXg^{-1}}=ge^{\theta X}g^{-1}$. Only layer-0 time plaquettes contain wall links. The time–$s$ plaquette is $\operatorname{Re}(ge^{\theta X}g^{-1}U_0(x+s,0)U_s(x,1)^{-1}U_0(x,0)^{-1})=\operatorname{Re}(e^{\theta X}[g^{-1}U_0(x+s,0)]U_s(x,1)^{-1}[g^{-1}U_0(x,0)]^{-1})$. The time–$j$ plaquette is $\operatorname{Re}(U_0(x+j,0)U_j(x,1)^{-1}U_0(x,0)^{-1})$, which is unchanged when both temporal links are multiplied on the left by $g^{-1}$. For $D=1$ read $z$ for the level-1 links. The substitution $U_0(x,0)\mapsto gU_0(x,0)$ for all $x$ preserves Haar measure and maps one integrand to the other. A smooth rotation-invariant function on $\mathbb R^3$ has zero gradient at the origin and Hessian a multiple of the identity. $\square$

**Remark (PROVED), U(1).** The proof uses conjugation. In U(1) the only symmetry is $k_D(-\theta,z)=k_D(\theta,\bar z)$. Example: $D=1$, $z_s(x)=e^{i\varphi}$ for all $x$, other links 1. Then $k_1(\theta,z)=k_1(\theta-\varphi,\mathbf 1)$. The function $k_1(\cdot,\mathbf 1)$ is even, real analytic and not constant for $\beta>0$ (shift the spins by $\theta x_s$; the twist becomes $n\theta$ on one seam, and the character expansion has a strictly positive coefficient on $\cos n\theta$). Its derivative vanishes only at isolated points, so $\partial_\theta k_1(0,z)=k_1'(-\varphi,\mathbf 1)\ne0$ for all but isolated $\varphi$. So for U(1) the sewing identity must read
$$-\partial_\theta^2\log Z_{bd}=\mathbb E_P\big[-(\log k_d)''\big]-\operatorname{Var}_P\big[(\log k_d)'\big].$$
In SU(2) the second term is absent pointwise because the relative colour rotation of the wall is integrated inside $k_d$. The classical $1/b$ reduction is carried by $\operatorname{Var}_P$ in U(1) and by the wall-rotation average inside $u_d(z)$ in SU(2).

**Lemma 2 (CITED, row 2082 item 2; re-derived).** With $P(dz)\propto k_d(0,z)\,k_{(b-1)d}(z,\mathbf 1)\,dz$ on the cut at height $d$ of the slab of height $bd$ (the two half weights restore the full spatial weight of the cut),
$$H(d)-H(bd)=\frac d{n^3}\big[u_d(\mathbf 1)-b\,\mathbb E_Pu_d(z)\big].$$
Indeed $Z_{bd}(\theta)=\int k_d(\theta,z)k_{(b-1)d}(z,\mathbf1)dz$, only the first kernel depends on $\theta$, and Lemma 1 removes the squared first derivative. The identity is the statement $u_{bd}(\mathbf 1)=\mathbb E_Pu_d(z)$. It carries no sign.

## 2. Score, variance and the variational residual

Fix $D$, $z$ and the law $\mu_z\propto e^{A_0}$ on the free links at $\theta=0$. Write $P_x=U_0(x+s,0)U_s(x,1)^{-1}U_0(x,0)^{-1}$ for the layer-0 time–$s$ plaquette at $\theta=0$. Then $\partial_\theta\operatorname{Re}(e^{\theta X}P_x)=-X\cdot\operatorname{Im}P_x$ and $\partial^2_\theta=-\operatorname{Re}P_x$ at $\theta=0$. So
$$J:=A'(0)=-\beta\sum_xX\cdot\operatorname{Im}P_x,\qquad -A''(0)=\beta\sum_x\operatorname{Re}P_x,\qquad u_D(z)=\beta\sum_x\mathbb E_z\operatorname{Re}P_x-\operatorname{Var}_z(J),$$
with $\mathbb E_zJ=0$ by Lemma 1.

**Divergence convention.** A vector field $V$ gives every free link $\ell$ a left velocity $V_\ell(U)\in\mathbb R^3$: $\frac{d}{d\varepsilon}U_\ell=V_\ell U_\ell$. Let $\partial_\ell^a$ be the derivative along $e^{\varepsilon e_a}U_\ell$. Haar measure is invariant under these flows. Put
$$\operatorname{div}V=\sum_{\ell,a}\partial_\ell^aV_\ell^a,\qquad \delta_V=\operatorname{div}_\mu V:=\operatorname{div}V+V(A_0).$$
For smooth $f$: $\int(Vf+f\delta_V)\,d\mu=0$. Hence $\mathbb E\delta_V=0$, $\mathbb E[f\delta_V]=-\mathbb E[Vf]$ and $\mathbb E[\delta_V^2]=-\mathbb E[V\delta_V]$.

**Lemma 3 (PROVED; the square of row 2090).** For every smooth $V$ and every smooth $J$,
$$\operatorname{Res}(V):=\mathbb E\big[(J-\mathbb EJ+\delta_V)^2\big]=\operatorname{Var}J-2\,\mathbb E[VJ]+\mathbb E[\delta_V^2]\ \ge 0 .$$
*Proof.* Expand the square and use $\mathbb E[(J-\mathbb EJ)\delta_V]=-\mathbb E[VJ]$. $\square$

So with $\mathcal G(V):=2\mathbb E[VJ]-\mathbb E[\delta_V^2]=2\mathbb E[VJ]+\mathbb E[V\delta_V]$:
$$u_D(z)=\beta\sum_x\mathbb E\operatorname{Re}P_x-\mathcal G(V)-\operatorname{Res}(V).$$
Signs. A trial field gives a **lower** bound on the variance and so a **ceiling** on the curvature, with no further input. A **floor** on the curvature needs an upper bound on $\operatorname{Res}(V)$. When $V$ has finite range, $\mathcal G(V)$ is a sum over sites of expectations of local functions, because $\mathbb E[\delta_V^2]=-\mathbb E[V\delta_V]$. $\operatorname{Res}(V)$ is the second moment of an extensive sum and has no such form.

## 3. The transported frame and the exact twist identity

**Frame variables.** For $1\le t\le D$ put $G_x(t)=U_0(x,0)U_0(x,1)\cdots U_0(x,t-1)$, the transport from the twisted wall to level $t$ along the time line at $x$. Put
$$B_\mu(x,t)=G_x(t)\,U_\mu(x,t)\,G_{x+\mu}(t)^{-1}\quad(1\le t\le D-1),\qquad T_x=G_x(D),\qquad B_\mu(x,D)=T_xz_\mu(x)T_{x+\mu}^{-1},$$
and let $B_\mu(x,0)$ be the wall links. Three facts, each by direct substitution.

1. The layer-$t$ time–$\mu$ plaquette has real part $\operatorname{Re}(B_\mu(x,t)B_\mu(x,t+1)^{-1})$, $0\le t\le D-1$. The level-$t$ spatial plaquettes are the plaquettes of $B(\cdot,t)$.
2. The map $(U_0,U_\mu)\mapsto((G_x(t))_{1\le t\le D},(B_\mu(x,t))_{1\le t<D})$ is a bijection that preserves product Haar measure: $G_x(t+1)=G_x(t)U_0(x,t)$ is a left translate of $U_0(x,t)$, and $B$ is a two-sided translate of $U_\mu$. The integrand depends only on $(B,T)$. So $k_D(\theta X,z)=\int e^{A_\theta(B,T)}\,dB\,dT$.
3. Interior gauge transformations leave every $B_\mu(x,t)$ fixed. The wall rotation of Lemma 1 acts by $B\mapsto gBg^{-1}$, $T\mapsto gT$. A left velocity $v$ on $B_\mu(x,t)$ is the left velocity $\operatorname{Ad}_{G_x(t)^{-1}}v$ on $U_\mu(x,t)$. Any function or vector field written in the variables $(B,T)$ is a gauge-covariant object in the original links. The colour frame at $(x,t)$ is the wall frame transported up the time line.

**The twist field.** Let $c(0)=1$, $c(D)=0$, $\Delta_t=c(t)-c(t+1)$. The field $R_c$ gives $B_s(x,t)$ the left velocity $c(t)X$ for $1\le t\le D-1$ and moves nothing else. Its Haar divergence is zero. The linear profile is $c(t)=1-t/D$, $\Delta_t=1/D$.
Write, at $\theta=0$,
$$\mathsf P_{x,t}=B_s(x,t)B_s(x,t+1)^{-1},\qquad \mathsf X_{x,j,t}=B_s(x,t)B_j(x+s,t)B_s(x+j,t)^{-1},\qquad \mathsf E_{x,j,t}=B_j(x,t)\quad(j\ne s).$$
$\mathsf X\mathsf E^{-1}$ is the $(s,j)$ plaquette at $(x,t)$. $\mathsf E_{x,j,t}$ is the holonomy of the $t\times1$ rectangle that stands on the wall under the link $(x,x+j)$ at level $t$.

**Theorem A (PROVED).** For every $D\ge1$, $n\ge3$, $\beta>0$, far slice $z$, unit imaginary $X$ and profile $c$, put
$$\tilde A'=-\beta\sum_{t=0}^{D-1}\Delta_t\sum_xX\cdot\operatorname{Im}\mathsf P_{x,t}\;+\;2\beta\sum_{t=1}^{D-1}c(t)\sum_{x,\,j\ne s}X\cdot(\operatorname{Im}\mathsf X\times\operatorname{Im}\mathsf E),$$
$$-\tilde A''=\beta\sum_{t=0}^{D-1}\Delta_t^2\sum_x\operatorname{Re}\mathsf P_{x,t}\;+\;4\beta\sum_{t=1}^{D-1}c(t)^2\sum_{x,\,j\ne s}\big[\operatorname{Im}\mathsf X\cdot\operatorname{Im}\mathsf E-(X\cdot\operatorname{Im}\mathsf X)(X\cdot\operatorname{Im}\mathsf E)\big].$$
Then (a) $\tilde A'=J+\delta_{R_c}$; (b) $\mathbb E_z\tilde A'=0$; (c)
$$u_D(z)=\mathbb E_z[-\tilde A'']-\operatorname{Var}_z(\tilde A').$$
Averaging (c) over $X\in\{e_1,e_2,e_3\}$, which changes neither side,
$$u_D(z)=\beta\sum_{t}\Delta_t^2\sum_x\mathbb E\operatorname{Re}\mathsf P_{x,t}+\frac{8\beta}3\sum_{t=1}^{D-1}c(t)^2\sum_{x,j\ne s}\mathbb E[\operatorname{Im}\mathsf X\cdot\operatorname{Im}\mathsf E]-\frac13\,\mathbb E|\tilde{\mathbf J}|^2,\qquad \tilde A'=X\cdot\tilde{\mathbf J}.$$

*Proof.* Substitute $B_s(x,t)=e^{\theta c(t)X}B'_s(x,t)$ for $1\le t\le D-1$. Haar measure is preserved. The layer-$t$ time–$s$ plaquette becomes $\operatorname{Re}(e^{\theta c(t)X}B'_s(t)B'_s(t+1)^{-1}e^{-\theta c(t+1)X})=\operatorname{Re}(e^{\theta\Delta_tX}\mathsf P'_{x,t})$ by cyclicity; at $t=0$ the factor $e^{\theta c(0)X}$ is the wall link, and at $t=D-1$ the level-$D$ link is not moved and $c(D)=0$. The $(s,j)$ plaquette at level $t$ becomes $\operatorname{Re}(e^{\varphi X}\mathsf X'e^{-\varphi X}\mathsf E'^{-1})$ with $\varphi=\theta c(t)$, because both $s$-links of the plaquette carry the same factor. Time–$j$ plaquettes and $(j,j')$ plaquettes contain no $s$-link. So $k_D(\theta X,z)=\int e^{\tilde A_\theta}$ with $\tilde A_0=A_0$, and $-\partial_\theta^2\log k_D=\mathbb E[-\partial_\theta^2\tilde A_\theta]-\operatorname{Var}(\partial_\theta\tilde A_\theta)$ at $\theta=0$.
For a unit quaternion $q$: $\partial_\theta\operatorname{Re}(e^{\theta\Delta X}q)=-\Delta X\cdot\operatorname{Im}q$, $\partial_\theta^2=-\Delta^2\operatorname{Re}q$ at 0. Conjugation by $e^{\varphi X}$ rotates $\operatorname{Im}\mathsf X$ about $X$ by the angle $2\varphi$ and fixes $\operatorname{Re}\mathsf X$; $\operatorname{Re}(\mathsf X\mathsf E^{-1})=\operatorname{Re}\mathsf X\operatorname{Re}\mathsf E+\operatorname{Im}\mathsf X\cdot\operatorname{Im}\mathsf E$. So the first $\varphi$-derivative is $2X\cdot(\operatorname{Im}\mathsf X\times\operatorname{Im}\mathsf E)$ and the second is $-4$ times the part of $\operatorname{Im}\mathsf X\cdot\operatorname{Im}\mathsf E$ orthogonal to $X$. This gives the two displays and (c). (a): $\tilde A_\theta=A_\theta\circ\Phi_\theta$ with $\Phi_\theta$ the flow of $R_c$, so $\partial_\theta\tilde A_\theta|_0=J+R_c(A_0)=J+\delta_{R_c}$. (b): $\mathbb E\tilde A'=\partial_\theta\log k_D(0,z)=0$ by Lemma 1. $\square$

**Corollary A1 (PROVED), U(1).** In U(1) with the Wilson weight $\exp(\beta\sum\cos\vartheta_p)$ no frame is needed and the same substitution gives $-\partial_\theta^2\log k_D(0,z)=\beta\sum_t\Delta_t^2\sum_x\mathbb E\cos\vartheta_{x,t}-\operatorname{Var}(\beta\sum_{t,x}\Delta_t\sin\vartheta_{x,t})$ for every $z$. The commutator sums are absent. With the linear profile, for every $D,n\ge1$, $\beta>0$ and every $z$,
$$-\partial_\theta^2\log k^{U(1)}_D(0,z)\le\frac{\beta n^3}{D}\,\bar m_D,\qquad H^{U(1)}(D)\le\beta\,\bar m_D\le\beta,\qquad \bar m_D=\frac1{Dn^3}\sum_{t,x}\mathbb E\cos\vartheta_{x,t}.$$

**Corollary A2 (PROVED), SU(2), twist alone.** For every $D\ge1$,
$$H(D)\ \le\ \beta\,\bar m_D+\frac{8\beta D}{3n^3}\sum_{t=1}^{D-1}c(t)^2\sum_{x,j\ne s}\mathbb E[\operatorname{Im}\mathsf X_{x,j,t}\cdot\operatorname{Im}\mathsf E_{x,j,t}],\qquad \bar m_D=\frac1{Dn^3}\sum_{t,x}\mathbb E\operatorname{Re}\mathsf P_{x,t}.$$
At $D=2$ this is the bound $b_R+M/2$ of row 2090, equation (2). The second term is the non-Abelian price of twisting an interior slice in the transported frame. It is zero at $D=1$ and in U(1). The slack of A2 is exactly $\frac D{n^3}\operatorname{Var}(\tilde A')=\frac D{n^3}\operatorname{Res}(R_c)$.

**CHECKED numerically (this lane), size of the twist-alone residual.** At Gaussian order the second term of A2 equals $T_2(D)$ of §5: $2.46,\ 25.3,\ 217.5,\ 1785$ at $D=2,4,8,16$, about $0.44\,D^3$. The reason is that $\mathbb E|\operatorname{Im}\mathsf E_{x,j,t}|^2$ grows linearly in $t$: the transported frame performs a random walk in colour along the time line. The measured profile is $\beta\,\mathbb E|\operatorname{Im}\mathsf E_{x,j,t}|^2\approx t+0.29$ and seagull density $\approx\frac{16}3t-0.4$ per site (`profile.py`, $D=8,16$). So A2 by itself gives $H(D)\le\beta+0.44D^3$ at leading order. **The twist-alone residual is unbounded in $D$.** A2 does not prove $H(2)\le\beta$. With a sharp local energy bound $\beta\,\mathbb E(1-\operatorname{Re}U_p)\le C$ in the slab law it would give $H(2)\le\beta+C'$; the record has such a bound only on periodic tori (row 1949). §4a proves the weaker uniform ceiling $H(D)\le\beta+\frac83D^2(D^2-1)(9\log\beta+40)$ from A2 and a thermodynamic energy bound.

## 4. The dressed response and the signed inequality

**Theorem B (PROVED).** In the setting of Theorem A let $W$ be any smooth vector field on the variables $(B,T)$. Then
$$u_D(z)=\mathbb E[-\tilde A'']-2\,\mathbb E[W\tilde A']-\mathbb E[W\delta_W]-\operatorname{Res}(W),\qquad \operatorname{Res}(W)=\mathbb E\big[(\tilde A'+\delta_W)^2\big]=\mathbb E\big[(J-\mathbb EJ+\delta_{R_c+W})^2\big]\ge0 .$$
*Proof.* Lemma 3 for the mean-zero function $\tilde A'$ and the field $W$, then Theorem A (a),(c) and the additivity of $V\mapsto\delta_V$. $\square$

So the joint residual of the brief, for the total response $V=R_c+W$ to the wall score $J$, is $\mathbb E[(\tilde A'+\delta_W)^2]$. The normalization is: $H(D)=\frac D{n^3}u_D(\mathbf 1)$, residual enters $H$ as $-\frac D{n^3}\operatorname{Res}$.

**The response $W^\ast$.** Put $a_\ell=\operatorname{Im}B_\ell$ for the frame links $\ell=(\mu,x,t)$, $1\le t\le D$ (level $D$ is the pure-gauge link $T_xT_{x+\mu}^{-1}$ at the flat far wall). Write $B=e^{a}$ and $T_x=e^{\tau_x}$ near the identity. To second order
$$A_0=\text{const}-\frac\beta2\langle\phi,K\phi\rangle,\qquad \langle\phi,K\phi\rangle=\sum_{t=0}^{D-1}\sum_{x,\mu}|a_\mu(x,t)-a_\mu(x,t+1)|^2+\sum_{t=1}^{D-1}\sum_{x,\mu<\nu}|(\operatorname{curl}a)_{\mu\nu}(x,t)|^2,$$
with $a(\cdot,0)=0$, $a_\mu(x,D)=\tau_x-\tau_{x+\mu}$ and $\phi=(a(\cdot,1),\dots,a(\cdot,D-1),\tau)$. $K$ is the slab Hessian in the transported frame. It is positive definite apart from the constant mode of $\tau$, which is the exact symmetry $T\mapsto Tg$ and does not occur in any formula below. The linear part of $\tilde A'$ telescopes to $\frac\beta D\sum_xX\cdot a_s(x,D)$, which vanishes at first order on the flat far wall. The quadratic part is
$$Q=\frac\beta D\sum_{t=1}^{D-1}\sum_xX\cdot\big(a_s(x,t)\times a_s(x,t+1)\big)-\frac\beta D\sum_xX\cdot(\tau_x\times\tau_{x+s})+2\beta\sum_{t=1}^{D-1}c(t)\sum_{x,j\ne s}X\cdot\big((a_s(x)+a_j(x+s)-a_s(x+j))\times a_j(x)\big)_t$$
$=:Q_F+Q_B$. $Q_F$ (first two sums) is weighted by the field strength $1/D$ of the twist; it is the lattice spin-type coupling in this frame. $Q_B$ is weighted by the potential $c(t)$; it is the orbital coupling. Write $Q=\frac\beta2\sum_{\ell,\ell'}\mathsf W_{\ell\ell'}X\cdot(\phi_\ell\times\phi_{\ell'})$ with $\mathsf W$ real antisymmetric. The dressed response is
$$W^\ast_\ell=\sum_{\ell'}M_{\ell\ell'}\,(a_{\ell'}\times X),\qquad M=\tfrac12K^{-1}\mathsf W .$$
It is a globally smooth field (it uses $a=\operatorname{Im}B$, and $\mathsf W\phi$ involves $\tau$ only through $a_s(\cdot,D)$). It rotates the fluctuation at $\ell'$ about the twist axis and carries it to $\ell$ with the Green function of the slab Hessian, all in the transported colour frame. In Gaussian approximation $\delta_{W^\ast}=-Q$ exactly: $KM-M^{\mathsf T}K=\mathsf W$.

**Range of $W^\ast$ (CHECKED numerically, this lane, `kmin.py`).** At spatial momentum $p$ the Hessian $K(p)$ has one soft eigenvalue close to $E(p)/D$, $E(p)=\sum_\mu(2-2\cos p_\mu)$, and all others at least about $(\pi/D)^2$. The soft mode is the wall-to-wall transporter $T_x$: the far wall is flat, so $T\mapsto Tg$ is an exact global symmetry, and slow variation of $T_x$ costs $|\nabla\tau|^2/D$. It is the Goldstone mode of a three-dimensional SU(2) principal chiral field of stiffness $\beta/D$. Consequences. (i) $K^{-1}$ decays at rate of order $1/D$ in every block except $\tau$–$\tau$, where it is $D/E(p)$; $W^\ast$ has range of order $D$ with power-law tails through $\nabla\tau$. (ii) The Dirichlet form of the slab law has no spectral gap of order $\beta/D^2$ uniform in $n$; the gap is at most of order $\beta/(Dn^2)$. A Poincaré inequality cannot bound $\operatorname{Res}$ uniformly in $n$. (iii) $h_1(D,n)$ has power-law finite-size corrections, about $+0.30\,D/n$ (§5).

**Exact Haar divergence (PROVED).** For a left velocity $e_a$ on a unit quaternion $B$, $\partial^a\operatorname{Im}B=\operatorname{Re}B\,e_a+e_a\times\operatorname{Im}B$. Hence $\sum_a\partial^a[(\operatorname{Im}B\times X)^a]=-2X\cdot\operatorname{Im}B$ and $\operatorname{div}W^\ast=-2\sum_\ell M_{\ell\ell}\,X\cdot a_\ell$, a linear term from the curvature of the group (row 2090 found the same term for its field $C$).


## 4a. A crude ceiling that is uniform in the spatial side

**Proposition E (PROVED), energy bound.** Let $D\ge1$, $n\ge3$, $\beta\ge1$, flat walls, $\theta=0$. Let $S=\sum_p(1-\operatorname{Re}U_p)$ over the $3n^3D$ time plaquettes and the $3n^3(D-1)$ spatial plaquettes of levels $1,\dots,D-1$. Then
$$\mathbb E_\beta[S]\ \le\ \frac{n^3D}{\beta}\,(9\log\beta+40).$$

*Proof.* $Z(\beta)=\int e^{-\beta S}\,dB\,dT\le1$ and $f=\log Z$ is convex with $f'=-\mathbb E_\beta S$. So $0\ge f(\beta/2)\ge f(\beta)+\frac\beta2\mathbb E_\beta S$, that is $\mathbb E_\beta S\le-\frac2\beta\log Z(\beta)$.
Lower bound for $Z$. Let $\Omega_r$ be the set where $|B_\ell-1|\le r$ for every frame link of levels $1,\dots,D-1$ and $|T_x-1|\le r$ for every $x$, $0<r\le1$. For unit quaternions $|pq-1|\le|p-1|+|q-1|$, $|q^{-1}-1|=|q-1|$ and $1-\operatorname{Re}q=\frac12|q-1|^2$. On $\Omega_r$ the level-$D$ link $T_xT_{x+\mu}^{-1}$ is within $2r$ of 1, every time plaquette $\mathsf P=B(t)B(t+1)^{-1}$ is within $3r$ of 1, and every spatial plaquette is within $4r$. So $S\le3n^3D\cdot\frac92r^2+3n^3(D-1)\cdot8r^2\le\frac{75}{2}n^3Dr^2$.
The Haar probability of $\{|q-1|\le r\}$ is $\frac1\pi(\psi-\frac12\sin2\psi)$ with $2\sin(\psi/2)=r$. For $0\le\psi\le\pi/3$, the alternating series gives $\psi-\frac12\sin2\psi\ge\frac23\psi^3(1-\psi^2/5)\ge\frac12\psi^3$, and $\psi\ge r$. So the probability is at least $r^3/(2\pi)$. There are $N=3n^3(D-1)+n^3\le3n^3D$ frame links, so
$$Z(\beta)\ \ge\ \Big(\frac{r^3}{2\pi}\Big)^{3n^3D}\exp\!\Big(-\frac{75}2\beta r^2n^3D\Big).$$
Take $r^2=1/(8\beta)$: $-\log Z\le n^3D\,[\tfrac92\log(8\beta)+3\log2\pi+\tfrac{75}{16}]\le n^3D\,[\tfrac92\log\beta+20]$, since $\tfrac92\log8<9.36$, $3\log2\pi<5.52$ and $75/16<4.69$. $\square$

The bound loses a factor $\log\beta$ against equipartition. It is uniform in $n$ and uses no reflection positivity.

**Proposition F (PROVED), uniform ceiling.** For every $D\ge1$, $n\ge3$, $\beta\ge1$,
$$H(D)\ \le\ \beta\,\bar m_D+\frac83D^2(D^2-1)\,(9\log\beta+40)\ \le\ \beta+\frac83D^2(D^2-1)\,(9\log\beta+40).$$
In particular $H(2)\le\beta+288\log\beta+1280$, and $H(D)\le\beta(1+o(1))$ uniformly in $n$ whenever $D^4\log\beta=o(\beta)$.

*Proof.* Use Corollary A2 with the linear profile. For unit quaternions $|\operatorname{Im}q|^2\le2(1-\operatorname{Re}q)$, so $\operatorname{Im}\mathsf X\cdot\operatorname{Im}\mathsf E\le(1-\operatorname{Re}\mathsf X)+(1-\operatorname{Re}\mathsf E)$. $\mathsf X$ is a product of three frame links, so $1-\operatorname{Re}\mathsf X\le3\sum_{i=1}^3(1-\operatorname{Re}B_i)$. Since $B_\mu(x,0)=1$, $B_\mu(x,t)^{-1}=\mathsf P^\mu_{x,0}\mathsf P^\mu_{x,1}\cdots\mathsf P^\mu_{x,t-1}$ with $\mathsf P^\mu_{x,t'}=B_\mu(x,t')B_\mu(x,t'+1)^{-1}$, so
$$1-\operatorname{Re}B_\mu(x,t)\ \le\ t\sum_{t'<t}\big(1-\operatorname{Re}\mathsf P^\mu_{x,t'}\big).$$
Put $\sigma_\mu(t)=\sum_{t'<t}\mathbb E(1-\operatorname{Re}\mathsf P^\mu_{x,t'})$, independent of $x$. Then $\mathbb E[\operatorname{Im}\mathsf X\cdot\operatorname{Im}\mathsf E]_{x,j,t}\le t\,[6\sigma_s(t)+4\sigma_j(t)]$, and the sum over the two $j\ne s$ is at most $12t\sum_\mu\sigma_\mu(D)\le12t\,\mathbb E[S]/n^3\le12tD(9\log\beta+40)/\beta$ by Proposition E. With $\sum_{t=1}^{D-1}(1-t/D)^2t=(D^2-1)/12$ the second term of A2 is at most $\frac{8\beta D}{3}\cdot\frac{12D(9\log\beta+40)}{\beta}\cdot\frac{D^2-1}{12}$. $\square$

Scope. Proposition F is a ceiling near the bare value. It is not a decrement and it does not reach $\beta-\kappa\log D$. It is, as far as this lane could find in the record, the first bound $H(D)\le\beta+o(\beta)$ for $D\ge2$ that is uniform in $n$ (row 2082 has the fixed-box limit only). The exponent $D^4$ is the Stokes-type bound $1-\operatorname{Re}B(t)\le t\sum(\cdot)$; the Gaussian truth is $D^3$ (§3).

## 5. Gaussian value of the dressed ceiling (numerical guide)

**ARGUED.** For a fixed box $(D,n)$ the law at $\theta=0$ concentrates, as $\beta\to\infty$, on the orbit $B=1$, $T=\text{const}$, which is a nondegenerate critical manifold in the frame variables (the only flat configuration with flat walls). The Laplace expansion then gives $H(D)=\beta+h_1(D,n)+O_{D,n}(1/\beta)$, where $h_1$ is the value of Theorem B with $W=W^\ast$ in the Gaussian law of covariance $(\beta K)^{-1}$ and zero residual. This expansion is standard. It is not written out here and it is not uniform in $n$ or $D$. Row 2082 cites the leading term only.

With $C=K^{-1}$ per colour component, Theorem A and §4 give
$$h_1=T_1+T_2-(V_{FF}+V_{BB}+2V_{FB}),$$
$$T_1=-\frac1{2D}\sum_{t}\beta\,\mathbb E_0|a_s(x,t)-a_s(x,t+1)|^2,\quad T_2=8D\sum_{t}c(t)^2\sum_{j\ne s}C\big[a_s(x)+a_j(x+s)-a_s(x+j),\,a_j(x)\big]_t,\quad V_{\bullet\circ}=\frac D{n^3}\operatorname{Cov}_0(Q_\bullet,Q_\circ).$$
$T_1$ is the direct term minus $\beta$. $T_2$ is the commutator (seagull) cost. $V_{BB}$ is the orbital variance, $V_{FF}$ the field-strength (spin-type) variance, $V_{FB}$ the orbital–spin covariance. In spatial Fourier space $\operatorname{Var}_0(Q)=\sum_p\operatorname{tr}(\hat{\mathsf W}C\hat{\mathsf W}^\dagger C)$. `oneloop.py` evaluates these sums in double precision.

**CHECKED numerically (this lane; four anchors, none a proof).**
1. $D=1$ is the SU(2) principal chiral model. The code reproduces the closed formula $h_1(1,n)=-\frac12(1-n^{-3})-\frac1{n^3}\sum_{p\ne0}4\sin^2p_s/E(p)^2$ to $10^{-9}$ ($-0.5845833$ at $n=4$).
2. Row 2090's Monte Carlo at $n=4$ (another lane, another method): $H(1)=7.407$, $H(2)=7.083$ at $\beta=8$ (row 2090 quotes a batch standard error $0.10$ for their difference); the Gaussian values are $8-0.585=7.415$ and $8-0.892=7.108$. At $\beta=4$: $3.398$ and $3.052$ (standard error of the difference $0.05$) against $3.415$ and $3.108$. The differences have the size of an $O(1/\beta)$ term.
3. The doubling slope at $n=4D$ extrapolates to $0.372$–$0.373$ (fit $g+c/D$ on $D=8,10,12$); $g_1=11/(3\pi^2)=0.37151$. A missing or mis-signed term would change the power of $D$, not the third digit.
4. Long tube, $D\gg n$: the spatially constant modes transverse to the twist give $h_1\to\frac45D^3/n^3$ (four oscillators of frequency $2\theta c(t)$; $\int_0^Dc^2\,t(D-t)/D\,dt=D^2/20$). At $n=8$ the ratio of the computed $h_1$ to $\frac45D^3/n^3$ is $0.76,\,0.88,\,0.94$ at $D=32,64,128$.
The $p\to-p$ reduction used for speed agrees with the full momentum sum in four test boxes.

**Table 1. $n=4D$, four dimensions.** $g_1\log2=0.25751$, $\tfrac23g_1\log2=0.17167$.

| $D$ | $T_1$ | $T_2$ | $V_{BB}$ | $T_2-V_{BB}$ | $V_{FF}$ | $2V_{FB}$ | $h_1$ | $h_1(D)-h_1(2D)$ | per $\log2$ | U(1): $T_1/3$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | -0.4922 | 0 | 0 | 0 | 0.0924 | 0 | -0.58458 | 0.4074 | 0.588 | -0.1641 |
| 2 | -0.6404 | 2.458 | 2.085 | 0.3733 | 0.4773 | 0.2476 | -0.99202 | 0.3479 | 0.502 | -0.2135 |
| 3 | -0.6782 | 10.003 | 9.135 | 0.8679 | 0.8450 | 0.5463 | -1.20157 | 0.3218 | 0.464 | -0.2261 |
| 4 | -0.6963 | 25.309 | 23.891 | 1.4184 | 1.1988 | 0.8632 | -1.33991 | 0.3072 | 0.443 | -0.2321 |
| 5 | -0.7071 | 51.046 | 49.047 | 1.9988 | 1.5462 | 1.1878 | -1.44234 | 0.2980 | 0.430 | -0.2357 |
| 6 | -0.7143 | 89.880 | 87.283 | 2.5977 | 1.8903 | 1.5164 | -1.52336 | 0.2917 | 0.421 | -0.2381 |
| 8 | -0.7232 | 217.514 | 213.685 | 3.8292 | 2.5733 | 2.1799 | -1.64715 | 0.2835 | 0.409 | -0.2411 |
| 10 | -0.7286 | 429.549 | 424.460 | 5.0884 | 3.2527 | 2.8474 | -1.74036 | 0.2785 | 0.402 | -0.2429 |
| 12 | -0.7321 | 747.319 | 740.954 | 6.3646 | 3.9304 | 3.5171 | -1.81504 | 0.2751 | 0.397 | -0.2440 |
| 16 | -0.7366 | 1785.405 | 1776.456 | 8.9485 | 5.2829 | 4.8596 | -1.93068 | 0.2708 | 0.391 | -0.2455 |
| 24 | -0.7411 | 6069.107 | 6054.922 | 14.1843 | 7.9834 | 7.5500 | -2.09016 | | | -0.2470 |
| 32 | -0.7433 | 14433.973 | 14414.506 | 19.4665 | 10.6815 | 10.2431 | -2.20149 | | | -0.2478 |

Readings.
- $h_1(D,4D)\approx-g_1\log D-c_0+0.42/D$. The slope per $\log2$ exceeds $g_1$ by about $0.30/D$. At fixed ratio $n/D=4$ every Gaussian doubling decrement is above $g_1\log2$.
- **Orbital–spin structure.** $T_2\approx0.44D^3$ and $V_{BB}\approx0.44D^3$; their difference grows like $0.66D$ (increments between $D=16,24,32$). $V_{FF}$ and $2V_{FB}$ each grow like $0.34D$. The order-$D$ parts cancel in $T_2-V_{BB}-V_{FF}-2V_{FB}=h_1-T_1$, which grows only like $\log D$ ($-0.35,-0.64,-0.92,-1.19,-1.46$ at $D=2,4,8,16,32$). An estimate that keeps $V_{FF}$ and $V_{BB}$ and drops the covariance is wrong by $0.34D$ ($10.2$ at $D=32$, against a total of $-2.2$).
- **Finite side.** $h_1(D,n)-h_1(D,\infty)\approx+0.30\,D/n$ for $D\le n/4$ ($h_1(2,n)=-0.992,-1.029,-1.048$ at $n=8,16,32$). This is the soft wall-to-wall mode of §4.

**Table 2. Two successive doublings in one box, $n=16d$ ($b=2$, $n=4b^2d$).**

| $d$ | $n$ | $h_1(d)-h_1(2d)$ | $h_1(2d)-h_1(4d)$ | second, per $\log 2$ |
|---:|---:|---:|---:|---:|
| 1 | 16 | 0.3759 | 0.3108 | 0.448 |
| 2 | 32 | 0.3277 | 0.2717 | 0.392 |
| 4 | 64 | 0.2884 | 0.2482 | 0.358 |
| 8 | 128 | 0.2650 | 0.2356 | 0.340 |

The fitted law is $g_1\log2+0.208/d-0.019$ for the first and $g_1\log2+0.104/d-0.037$ for the second, with limits $0.239$ and $0.220$ (the $-0.019$ and $-0.037$ are the finite-side term $0.30\,D/n$). Both stay above $\tfrac23g_1\log2=0.1717$. The second falls below $g_1\log2$ from $d=4$ on. **At Gaussian order the net gain per log length on the second sewing is $0.34$ at $d=8$ and tends to $0.318=0.86\,g_1$; the room left for all non-Gaussian errors is $0.048$ per doubling** in the limit, against the requirement $\kappa>\tfrac23g_1$.

**A massive Green function (range $R$) in place of $K^{-1}$.** Take $M_R=\frac12(K+R^{-2})^{-1}\mathsf W$. The Gaussian residual is $\operatorname{Res}_R=\frac{1}{4R^4}\sum_p\operatorname{tr}(\Delta C\Delta^\dagger C)$, $\Delta=G_R\hat{\mathsf W}+\hat{\mathsf W}G_R$. Values of $\frac D{n^3}\operatorname{Res}_R$ (`run_massres.log`):

| $D$ | $R=D$ | $R=2D$ | $R=4D$ | $R=8D$ | $R=16D$ |
|---:|---:|---:|---:|---:|---:|
| 4 | 0.416 | 0.044 | 0.0034 | 0.0002 | 0.0000 |
| 8 | 3.006 | 0.311 | 0.0234 | 0.0016 | 0.0001 |
| 16 | 23.73 | 2.413 | 0.1778 | 0.0117 | 0.0007 |

For $R\gg D$ this is $\approx0.0115\,D^7/R^4$. **A response built from a Green function of range $R$ leaves a Gaussian residual that is unbounded in $D$ unless $R\gtrsim D^{7/4}$.** The cause is the $D^3$ size of the orbital term in the transported frame: the Green function must be right to relative accuracy $D^{-3/2}$.

## 6. From the Gaussian value to a proof: where it stops

**The ceiling (one-sided).** By Theorem B, $H(D)\le\frac D{n^3}\{\mathbb E[-\tilde A'']-2\mathbb E[W^\ast\tilde A']-\mathbb E[W^\ast\delta_{W^\ast}]\}$ for every $\beta$, $n$, $D$. PROVED as an inequality. Its right side is $\beta+h_1(D,n)$ plus the non-Gaussian corrections of finitely many translation-invariant one-point functions: polynomials of degree at most four in $\operatorname{Im}B$, $\operatorname{Re}B$ over a region of spatial size about $D$ (with the power-law tails of §4).

**First unproved step (named).** *Uniform local moments in the transported frame.* For $1\le t<D$, uniformly in $n\ge4D$:
$$\beta\,\mathbb E\big[\operatorname{Im}B_\mu(x,t)\otimes\operatorname{Im}B_\nu(y,t')\big]=C_{(\mu,x,t),(\nu,y,t')}\,\mathbf 1_3\,\big(1+\epsilon\big),\qquad |\epsilon|\,D^3\to0,$$
and the same for the degree-four functions that occur. Already the one-site upper bound $\beta\,\mathbb E|\operatorname{Im}\mathsf E_{x,j,t}|^2\le Ct$ is open in the record: Proposition E gives $CtD\log\beta$ instead, and that loss is the whole distance between Proposition F and the Gaussian value of A2.

**Power count of this field in this frame (ARGUED).** The terms $T_2$ and $V_{BB}$ are each $0.44D^3$. Their non-Gaussian relative corrections are of the order of the squared frame fluctuation, $\mathbb E|\operatorname{Im}\mathsf E_t|^2\approx t/\beta$. So the error of the ceiling is of order $D^4/\beta$, against a gain $g_1\log D$. This count gives $D\lesssim(\beta\log\beta)^{1/4}$. A frame that is smooth in space would have a seagull of order $D^2$ (it cannot be smaller: the lowest eigenvalue of the adjoint covariant Laplacian is of order $1/\beta$ per site, ultraviolet dominated) with relative corrections $1/\beta$; that count gives $D\lesssim\beta^{1/2}$, the exponent bound of the brief. This lane did not construct such a frame. Neither count is a proof.

**The floor (needed for a decrement).** $H(D)\ge\text{ceiling}-\frac D{n^3}\operatorname{Res}(W^\ast)$ needs an upper bound on $\operatorname{Res}(W^\ast)=\mathbb E[(\tilde A'+\delta_{W^\ast})^2]$. At Gaussian order the residual is zero. Beyond it,
$$\tilde A'+\delta_{W^\ast}=\underbrace{-2\sum_\ell M_{\ell\ell}X\cdot a_\ell}_{\text{group curvature}}+\underbrace{(\tilde A'-Q)}_{\text{cubic and higher twist vertices}}+\underbrace{W^\ast(A_0-A_2)+(W^\ast A_2+Q)}_{\text{response on the non-quadratic action}} ,$$
a sum over sites of odd local polynomials with coefficients $\beta c(t)$, $\beta/D$ and the kernel $M$. $\operatorname{Res}$ is the zero-momentum two-point function of this density. No tool in the record bounds it: the law is not log-concave; the Dirichlet form has no uniform gap (§4, soft mode); and $\mathbb E[\delta^2]=-\mathbb E[V\delta]$ does not make $\operatorname{Res}$ local because $\operatorname{Res}$ contains $\operatorname{Var}J$ itself. **For the decrement, the residual of this field is unbounded by anything this lane could prove.**

**What is proved, in the brief's terms.** Proved range for a decrement: $d_*(\beta)=1$, the bare start. Net proved gain per log length: $0$. Proved ceiling for $D\ge2$: Proposition F, $\beta+O(D^4\log\beta)$, uniform in $n$. Gaussian value (guide): Tables 1–2.

## 7. The second cut

**Lemma 4 (PROVED), cut-fixing fields.** In the slab of height $bd$ with flat walls let $\omega_{\rm low}$ be the variables strictly below the cut, $z$ the cut, $\omega_{\rm up}$ the rest. The log density is $A^{\rm low}(\omega_{\rm low};z)+A^{\rm up}(z,\omega_{\rm up})$.
1. $\mathbb E[J\mid z,\omega_{\rm up}]=0$, and $\operatorname{Var}_{bd}(J)=\mathbb E_P\operatorname{Var}_{d,z}(J)$.
2. If $V$ moves only $\omega_{\rm low}$ (its coefficients may depend on everything), then $\delta_V$ in the $bd$-slab law equals $\delta_V$ in the $d$-slab law with far slice $z$, and $\mathcal G_{bd}(V)=\mathbb E[\mathcal G_{d,z}(V)]$, $\operatorname{Res}_{bd}(V)=\mathbb E[\operatorname{Res}_{d,z}(V)]$.
3. For any family $V_z$ of such fields and $\mathcal C_d(V;z):=\beta\sum_x\mathbb E_z\operatorname{Re}P_x-\mathcal G_{d,z}(V)\ \ (\ge u_d(z))$:
$$H(d)-H(bd)=\frac d{n^3}\Big\{\mathcal C_d(V_{\mathbf 1};\mathbf 1)-b\,\mathbb E_P\,\mathcal C_d(V_z;z)\Big\}-\frac d{n^3}\Big\{\operatorname{Res}_{d,\mathbf 1}(V_{\mathbf 1})-b\,\mathbb E_P\operatorname{Res}_{d,z}(V_z)\Big\}.$$

*Proof.* Given $(z,\omega_{\rm up})$ the law of $\omega_{\rm low}$ is the $d$-slab law with far slice $z$, and $J$ is a function of $\omega_{\rm low}$ (and of $z$ if $d=1$). Its conditional mean is $\partial_\theta\log k_d(0,z)=0$ by Lemma 1. This gives 1. $V$ annihilates $A^{\rm up}$, which gives 2. Item 3 is Lemma 2 with Lemma 3 at each $z$. $\square$

Reading of item 3. The first brace is a difference of two ceilings and has no sign. The residual at the **flat** pin enters with the wrong sign and must be bounded above. The residual at the **rough** pins enters with the right sign: any lower bound on it helps, and a lower bound on a residual is again a trial field. If $V_z$ is exact at every pin, both residuals vanish and item 3 is the tautology $u_{bd}(\mathbf 1)=\mathbb E_Pu_d$. This is the one-wall form of row 2067 (4): the matched-pin gain averages to zero.

**The same local field at every pin (exact start, leading value ARGUED).** Take $V_z=R_c+W^\ast$ with $c$ running from 1 at the wall to 0 at the pin. By Theorem A at the far slice $z$ the score $\tilde A'$ now has a linear part that does not telescope to zero:
$$\frac\beta d\,X\cdot\Theta_T(z)+O(2),\qquad \Theta_T(z):=\sum_x\operatorname{Im}\big(T_xz_s(x)T_{x+s}^{-1}\big).$$
$\Theta_T$ is the total twist of the pin seen through the transported frame. It rotates as a vector under $T\mapsto gT$, and it is of second order at the flat pin. A local $W$ does not respond to it: the response would be the rigid rotation of the whole transporter field $T$ with an amplitude that depends on the global quantity $\Theta_T(z)$. Its contribution to the rough-pin residual is $\frac{\beta^2}{3d^2}\mathbb E|\Theta_T|^2\approx\frac{\beta n^3}{d}\frac{b-1}{b}$ in the Gaussian cut law (precision $\beta n^3(\frac1d+\frac1{(b-1)d})$ per component of the mean twist). In item 3 this is $+(b-1)\beta$, and it cancels the first brace $\approx(1-b)(\beta+h_1)$ at order $\beta$. So with matched local fields the decrement is a difference of two quantities of order $\beta$, and its $O(1)$ part needs $\mathbb E_P|\Theta_T|^2$ to relative accuracy $1/\beta$. That quantity is the stiffness of the two slabs again. **The matched-pin route is circular.**

**The cut-moving field.** The field that gives the Gaussian decrements of Table 2 is $R_c+W^\ast$ of the slab of height $bd$. It moves the cut: $c(d)=1-1/b$.

*What the reweighting does to it (PROVED identities).* For any field $V$ on the larger slab let $\bar V(z)=\mathbb E[V_{\rm cut}\mid z]$. Then for every test function $f(z)$, $\mathbb E[f\delta_V]=-\mathbb E_P[\bar Vf]$, so
$$\mathbb E[\delta_V\mid z]=\operatorname{div}\bar V+\bar V\big(\log k_d(0,z)\big)+\bar V\big(\log k_{(b-1)d}(z,\mathbf 1)\big),\qquad \mathbb E[\delta_V^2]\ \ge\ \mathbb E_P\big[\mathbb E[\delta_V\mid z]^2\big].$$
At the next step the cut at height $bd$ has density $\propto k_{bd}(0,z)k_{(b-1)bd}(z,\mathbf 1)$, and the same cut field has its weighted divergence changed by
$$\bar V\Big(\log\frac{k_{bd}(0,z)}{k_d(0,z)}\Big)+\bar V\Big(\log\frac{k_{(b-1)bd}(z,\mathbf 1)}{k_{(b-1)d}(z,\mathbf 1)}\Big).$$
Each term $\bar V(\log k_h(0,z))$ is the conditional mean, in the slab of height $h$ with far slice $z$, of the derivative of its action along $\bar V$: the far-wall score of that slab.
*ARGUED, Gaussian size.* The far-wall score is $-\beta\langle\bar V,S_h\zeta\rangle$ with $S_h$ the Schur complement of the slab Hessian on the cut fluctuation $\zeta$. On a transverse mode of spatial frequency $\omega$ it is $\omega\coth(\omega h)$ up to lattice corrections, so $S_{bd}-S_d=O(\omega e^{-2\omega d})$. **The reweighting changes the response only at wavelengths of order $d$ and longer; the short-wavelength dressing of the first cut is unchanged.** On the twist zero mode $S_h=1/h$: the cut becomes softer by the factor $b$, and the new response has range $bd$.

*The term that fails the first-step premise (exact formula; size CHECKED numerically at Gaussian order).* At the first cut the slice with twist coefficient 1 is the wall. It is flat, the twist is rigid, and the commutator terms of Theorem A vanish there because $B_j(x,0)=1$. At the second cut the lower block is the slab of height $bd$ built in the first step, and the response twists its top slice, the cut at height $bd$ of the slab of height $b^2d$, with coefficient $1-1/b$ **in the frame transported through the block**. Theorem A with $D=b^2d$ shows the terms that are new at that slice:
$$2\beta\Big(1-\frac1b\Big)\sum_{x,j\ne s}X\cdot\big(\operatorname{Im}\mathsf X_{x,j,bd}\times\operatorname{Im}\mathsf E_{x,j,bd}\big)\ \text{ in the score},\qquad 4\beta\Big(1-\frac1b\Big)^2\sum_{x,j\ne s}\big[\operatorname{Im}\mathsf X\cdot\operatorname{Im}\mathsf E\big]_{\perp X}\ \text{ in the direct term},$$
with $\mathsf E_{x,j,bd}=G_x(bd)z_j(x)G_{x+j}(bd)^{-1}$. They are zero if and only if the slice is flat in the transported frame. Their Gaussian size is the seagull density $\frac{16}3t-0.4$ at $t=bd$: the direct term alone adds $b^2d\,(1-\frac1b)^2(\frac{16}3bd-0.4)$ to $H(b^2d)$, of order $d^2$, before the orbital variance cancels it. The upper block also does not see a rigid twist of a flat wall: its wall score is $-\beta\sum_xX_x\cdot\operatorname{Im}P_x$ with the axis field $X_x=\operatorname{Ad}_{G_x(bd)^{-1}}X$, and neighbouring axes differ by the holonomy $\mathsf E$, of mean square $\approx(bd+0.29)/\beta$. So a first-step statement about "a flat wall twisted rigidly" (the function $u_h(\mathbf 1)$ of the brief, Lemma 1's wall rotation, the vanishing commutator at the twisted slice) cannot be applied to the upper block as a black box. **This interface commutator is the explicit term that no longer satisfies the premise.** Theorems A and B themselves hold at every height; what fails is the reuse of a flat-wall bound at a rough interface.

**Two-sided need.** The recurrence $H(bd)\le H(d)-\kappa\log b$ at two successive steps uses the middle height $bd$ twice: its ceiling in the first step and its floor in the second. So it needs $\frac{bd}{n^3}\operatorname{Res}_{bd}(R_c+W^\ast)\le(g_1-\kappa)\log b$ minus the Gaussian shortfalls of Table 2, that is at most $0.048$ for $b=2$, $n=16d$. This is the unbounded residual of §6. The absolute form $H(d)\le\beta-\kappa\log d+C$ avoids the floor but is then no statement about successive decrements of the actual $H$.

## 8. Tests

**U(1), four dimensions.** PROVED: Corollary A1; all commutator terms ($T_2$, $Q_B$, the cross product in $Q_F$, $W^\ast$) vanish identically, so the gain of this field is exactly zero when the bracket vanishes. PROVED: the sewing formula of the brief is false as written for U(1) (Remark, §1); the correct one has $-\operatorname{Var}_P[(\log k_d)']$. CHECKED numerically (Gaussian): the U(1) score has no quadratic part and its linear part telescopes to zero, so its variance is $O(1/\beta)$ and $h_1^{U(1)}(D,4D)=T_1/3\to-\frac14$ (last column of Table 1); the U(1) doubling decrements are $0.049,0.019,0.009,0.004,0.002$ at $D=1,2,4,8,16$, about $0.036/D$, a boundary effect with a finite sum. No U(1) step reaches $\kappa\log2$.

**Five dimensions.** CHECKED numerically (same code, four spatial directions, $n=4D$): $h_1=-0.422,-0.655,-0.745,-0.793,-0.822,-0.843,-0.870$ at $D=1,2,3,4,5,6,8$. Fit: $h_1\approx-0.946+0.615/D$. The decrement $d\to bd$ is $\approx0.615\,(1-1/b)/d$. The scale power changes from $\log b$ to $d^{-1}$: the sum over all steps converges and no fixed $\kappa\log b$ per step exists. The transported-frame terms keep their powers ($T_2\approx0.48D^3$).

**Three dimensions.** CHECKED numerically (two spatial directions, $n=4D$): $h_1=-0.90,-1.96,-3.78,-7.24,-14.05,-27.58,-41.10$ at $D=1,2,4,8,16,32,48$; slope $0.845$ per lattice unit. The Gaussian decrement $d\to2d$ is $0.845\,d$. This lane's frame estimate does **not** claim dimension-independent control: the error count is $D^4/\beta$ in every dimension, against a gain $0.845D$ in three dimensions. The failing term is the non-Gaussian correction to $T_2-V_{BB}$; it overtakes the gain at $D\approx\beta^{1/3}$, before $\sqrt\beta$. The best count of §6 ($D^2/\beta$) would reach $D=\epsilon\beta$, where $H\approx(1-0.845\epsilon)\beta$ is still large; the exit length of order $\beta$ is outside any one-loop statement because all orders of $D/\beta$ are then of the same size. So the three-dimensional version was not pushed beyond $\sqrt\beta$ and no exit is claimed.
On the Abelian comparison: in three-dimensional U(1) (Wilson, and Villain by the same substitution since $-(\log v_\beta)''\le\beta$ for the Villain weight) Corollary A1 gives only $H\le\beta$ at every height, and the gain of this field is identically zero. The field therefore cannot produce an exit at length of order $\beta$ for the Abelian model, as the weak-coupling length cited in the brief (Göpfert–Mack) requires. CITED from the brief only: the linked file was not opened (the server returned an HTML stub to the fetch), so no statement about the paper beyond the brief's sentence is made.

## 9. Later requirements: $d=n$ and the exit

**CHECKED numerically (Gaussian), fixed box.** $h_1(d,n)$ at fixed $n$ is not monotone in $d$:

| $n$ | $h_1$ at $d=n/4$ | $n/2$ | $3n/4$ | $n$ | $2n$ |
|---:|---:|---:|---:|---:|---:|
| 8 | -0.9920 | -1.2711 | | -1.2667 | +1.989 |
| 16 | -1.3399 | -1.5837 | -1.6604 | -1.5792 | +1.590 |
| 32 | -1.6471 | -1.8683 | -1.9388 | -1.8565 | |

The minimum is near $d=0.75\,n$. The last doubling to the cube has a **negative** Gaussian decrement: $h_1(n/2,n)-h_1(n,n)=-0.0044,-0.0044,-0.0118$ at $n=8,16,32$. Beyond the cube $h_1$ is positive and grows like $\frac45d^3/n^3$ (anchor 4 of §5). The cube value is $h_1(n,n)\approx h_1(n,\infty)+0.42$ (offsets $0.4545,0.425,0.419$ at $n=8,16,32$, with $h_1(n,\infty)$ taken as $h_1(n,4n)-0.074$).

**ARGUED (needs the fixed-box expansion of §5).** Consequences for the fixed-box recurrence $H(bd)\le\max\{h_e,H(d)-\kappa\log b\}$ of row 2082, item 5, where the same spatial $B^3$ is used up to height $B$.
1. With $b=2$ it fails at the step $B/2\to B$ for every box far below the exit scale and every large $\beta$: the decrement tends to a negative number while $H\gg h_e$.
2. With $s=13$ the last step $B/13\to B$ has Gaussian decrement $0.843,0.732,0.681$ at $B=13,26,39$ (computed), and $g_1\log13-0.42+0.02=0.56$ in the limit, by the cube offset. The requirement $\kappa\log13>\frac23g_1\log13=0.635$ fails from about $B=65$ to $78$ on; at $B=169$ ($J=2$) the predicted value is $0.585$. The prediction (Table 1 differences, minus the cube offset, plus $0.30/13$) reproduces the computed values at $B=26,39$ to $0.002$. The boxes $B\ge52$ were not computed.
3. The last step needs $(g_1-\kappa)\log s\ge0.42-0.30/s$, that is $s\ge27$ or $28$ as $\eta_0\to0$ and $s\ge88$ or $89$ at $\eta_0=1/12$ (the last unit depends on the third digit of the offset, $0.419$ or $0.42$). With $L=13$ this means $r_0\ge2$.
4. In SU(2), $H(D)\le\beta$ is false at leading order in long boxes ($h_1(2n,n)>0$), while it is a theorem in U(1) (A1). No Wilson ceiling $H\le\beta$ can be uniform in the aspect ratio.
These four items are statements about the Gaussian coefficient. They become statements about $H$ only through the fixed-box Laplace expansion, which this lane did not write out.

**At the exit threshold (ARGUED).** $H\le h_e+\kappa\log b$ means an effective coupling of order one at height $d\approx e^{(\beta-h_e)/g_1}$, far outside $d\le\beta^\gamma$. The dressed field is a Gaussian response; there its residual is the whole stiffness. Clause 2 of the band lemma (once $H_d\le h_e+\Delta$ then $H_{sd}\le h_e$) is a monotonicity statement at order-one stiffness. The twist $e^{\theta X}$ per wall link is a twisted spatial boundary condition for the global wall rotation ($T\mapsto gT$, $B\mapsto gBg^{-1}$). So $H(D)$ is $D/n^3$ times the helicity modulus of that symmetry. Its order-parameter field is the wall-to-wall transporter $T_x$, a three-dimensional SU(2) chiral field of bare stiffness $\beta/D$ per unit cell and dimensionless block stiffness $H(D)$ at block size $D$ (§4). Clause 2 then says: once the block stiffness is below a threshold, the transporter field at the larger block is disordered. That needs a disorder estimate for an effective chiral model with couplings that are not nearest-neighbour and not known to be ferromagnetic. A first weak-coupling improvement of the ceiling leaves both this step and the steps near $d=n$ open, as the brief says.

## 10. Verification record and limits

- Proofs in §§1–4a and Lemma 4 are complete on this page. They use Haar invariance, differentiation under compact integrals and quaternion algebra. No proof step uses a computed number. No Lean file was needed or run. No other model has read this text.
- All numbers are double-precision evaluations by this lane (`oneloop.py`, `profile.py`, `kmin.py`; logs `run_*.jsonl`, `run_massres.log`, `run_profile*.log`). One process, one BLAS thread, under 1 GB. They are guides.
- The Laplace expansion behind "$H=\beta+h_1+O(1/\beta)$" is ARGUED.
- The response $W^\ast$ was evaluated only at Gaussian order. Its non-Gaussian residual was not computed or simulated.
- Only one frame (transport along time lines from the twisted wall) was built. The spatially smooth frame of §6 is a count, not a construction.
- Credit: the variational square is row 2090's (V); the sewing identity and the bare start are rows 2078/2082; the matched-pin identity for symmetric walls is row 2067 (4). The background-field picture of the orbital and spin terms is standard; no source was opened for it.

RESULT: PROVED for SU(2) Wilson at every beta, n >= 3 and height D: the first derivative vanishes pointwise (and does not for U(1)); the exact transported-frame twist identity (Theorem A); the signed inequality with residual (Theorem B: every interior response gives a ceiling, the joint residual is exactly the slack); the uniform ceiling H(D) <= beta + (8/3) D^2 (D^2-1) (9 log beta + 40) for beta >= 1 (Proposition F); the cut-fixing lemma showing matched-pin gains are a tautology (Lemma 4); in U(1) the commutator gain is identically zero and H <= beta. FAILED: no decrement is proved at any height D >= 2, so the proved range is d* = 1 and the proved net gain per log length is 0; the dressed response reaches beta - g1 log D only at Gaussian order (numerical guide: slope 0.372, second-sewing gain 0.34 to 0.318 per log length at n = 16d, negative last doubling at d = n, last-step loss 0.42 in a cube). At the second cut the interface commutator term in the transported frame is the explicit term that fails the flat-wall premise, and the residual of the response is unbounded by any available estimate (no log-concavity, no uniform spectral gap because of the wall-to-wall soft mode, D^3 cancellations that need range above D^(7/4) for a massive Green function). FIRST UNPROVED STEP: uniform-in-n local second and fourth moments of the frame links in the slab law, beta E|Im E_(x,j,t)|^2 = t (1 + o(D^-3)) and companions; already the one-site bound beta E|Im E_(x,j,t)|^2 <= C t is open.
