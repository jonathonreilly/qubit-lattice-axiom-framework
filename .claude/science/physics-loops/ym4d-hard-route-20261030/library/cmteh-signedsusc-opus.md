# FINISH row 2246 (Phase H): the signed off-site sum in the wall residual

Author: Claude Opus 5.5 (laptop subagent). Record read at `~/ym4d-lead/clone` revision `e987aabcf06cdbb52557fefcf175a108140b9465`. `LANE` is `.claude/science/physics-loops/ym4d-hard-route-20261030`. Nobody else has checked this note.

## Answer in brief

1. **PROVED (Theorem 1).** On the window $1\le r\le n\le\beta^{1/400}$ the actual interacting stiffness obeys $|H_r(n)-\beta-F_r(n)|\le\beta^{-4/25}$ for $\beta\ge\beta_*$. Here $\beta_*$ is an absolute constant. I did not compute its value. The whole torus is then one Laplace block. A global density-ratio bound against the Gaussian controls the full square $\mathbb E(J^2)$, with every off-site covariance and its sign included. No pair of sites is estimated separately. The volume factor is absorbed because the volume is at most $\beta^{3/400}$.
2. **PROVED (consequence).** For $64d\le n\le\beta^{1/400}$ the two **actual** stiffnesses at the same $\beta,n$ satisfy $H_d-H_{64d}=G_{d,n}\pm2\beta^{-4/25}$. With the (A) bound on $b_r$ (CITED, author proof), $\xi_d-\xi_{64d}\le 20/K_d+20/K_{64d}+2\beta^{-4/25}$. So (O) holds on this window whenever $G_{d,n}\ge\kappa\log64+40/K_d+40/K_{64d}+2\beta^{-4/25}$. The interacting part of the first two-height test is closed on this window. Only the Gaussian slack is left. Errors do not accumulate over later steps.
3. **Gaussian slack.** It is **not proved** at ratio 64 for all aspects. F1 is a floating-point guide only. The cube-ending limit $1.13437789$ beats $\kappa\log64=1.0500472$ by $0.0843$ (guide). **PROVED from CITED author limits (non-explicit constants):** (i) for every $\kappa'<g_1$ there are $d_0,\rho_0$ such that $H_d-H_{64d}\ge\kappa'\log64$ when $d\ge d_0$ and $64\rho_0d\le n\le\beta^{1/400}$; (ii) for every $\kappa'<g_1$ there is $s_0$ such that, for every integer ratio $s\ge s_0$ (odd ones included), every $d\ge1$ and every $sd\le n\le\beta^{1/400}$, $H_d-H_{sd}\ge\kappa'\log s$. Item (ii) covers the cube end and the initial height $d=1$.
4. **Reach.** The proved heights and sides are at most $\beta^{1/400}$. The target scale is $\exp(c\beta)$. The window is a fraction $\log\beta/(400c\beta)\to0$ of the logarithmic range. (A) reaches every $n$, but only gives a ceiling, at heights $r\le\beta^{1/(2\cdot10^9)}$.
5. **No signed bound for $n>\beta^{c}$.** I did not find one. §4 argues why per-volume pressure bounds cannot give one. Over one period $2\pi/n$, the order-one part of the stiffness changes the per-volume free energy by only $O((1+\log r)/(rn^2))$. That is below the per-volume block error of (A) once $n\gg\beta^{1/2000}$. The missing estimate is a volume-uniform bound on the zero-momentum connected covariance sum of the residual. §4.3 states it. Perturbation theory suggests that no correlation survives (ARGUED). The likely rigorous tool is a multiscale (Balaban-type) conditional-variance recursion. Nobody has built it.
6. **Non-Abelian saving.** Theorem 1 holds word for word for U(1). It also holds for commuting configurations. There the Gaussian gain is bounded: at most $3/2$, and in the guide table at most $0.0358$ for $d\ge2$, ratio 64. In SU(2) the whole logarithmic decrement comes from the commutator insertions $O,S$. In U(1), the layer rotation is a pathwise Ward identity that telescopes the electric flux. In SU(2) the commutator terms break it.

## 0. Setting (CITED)

The setting is in LANE/library/cmteg-longstep-astra62.md, lines 58–64. $N=n^3$. After temporal gauge based at the twisted wall $t=r$, the variables are the interior framed links $b_i(x,t)$ ($1\le t\le r-1$) and the far-wall transporters $w_x$. They have independent normalized Haar references. The far-wall endpoint links are $w_xw_{x+i}^{-1}$. The common right frame of the $w$'s is an exact symmetry. In the harmonic lift, interior links are right-translated by $\exp(\delta_{i1}t\theta X/r)$. This is a Haar-preserving change of variables, so $Z_r(\theta)=\int e^{-\beta S_\theta}$ with no Jacobian. $S_\theta$ is the Wilson action without $\beta$. The far wall's own spatial plaquettes are constant. Put
$$K=\beta\,\partial_\theta^2S_\theta|_0,\qquad J=-\beta\,\partial_\theta S_\theta|_0 .$$
Then $\mathbb E_\beta J=0$. Indeed $Z$ is even: a colour half-turn about an axis orthogonal to $X$ fixes both identity walls and reverses $X$ (LANE/library/cmteg-checktwist-astra62.md, line 17). Differentiating twice gives the exact identity
$$H_r=\frac rN\big(\mathbb E_\beta K-\mathbb E_\beta J^2\big).\tag{0.1}$$
$F_r(n)=\frac r{2N}\operatorname{Tr}(GC-GBGB)$, with $A_\theta$ the Hessian of $S_\theta$ at the flat point, $G=A_0^{-1}$ on the quotient, $B=A_0'$ and $C=A_0''$ (LANE/library/cmte-slabkernel-astra62.md, lines 21–50; LANE/library/cmteg-longstep-astra62.md, lines 9–14).

**PROVED (the starting identity).** From (20) of row 2212, $U_\beta(r,V)=H_r+\sigma_r$. With $b_r=U-\beta-F_r-E_r$ and $\xi_r=\sigma_r-E_r$, this gives $H_r=\beta+F_r+b_r-\xi_r$. This is algebra only. The bound $|b_r|\le20/K_r$ is CITED from (A) and (N) of row 2226 (author proof, not checked by another model). This note does not re-check it.

## 1. Theorem 1: two-sided Laplace control of the actual stiffness on one block

**Theorem 1 (PROVED).** There is an absolute constant $\beta_*$ with the following property. For $\beta\ge\beta_*$ and integers $1\le r\le n\le\beta^{1/400}$,
$$\big|H_r(n;\beta)-\beta-F_r(n)\big|\le\beta^{-4/25}.$$
The flat walls, the far-wall transporter, all mixed (orbital-spin) variations and the $r/n^3$ normalization are kept exactly. The same proof works for U(1).

**Proof.**

*Step 1 (chart and stationarity).* Root the transporters by $w_{\rm root}=1$. This is exact because the integrand is invariant under the common right frame. Write each group variable as $z_j=\exp(x_j)$, $x_j\in\mathbb R^3$, with $|x_j|$ the geodesic distance to 1 on the unit sphere. There are $k=3[3(r-1)N+N-1]\le9rN$ real coordinates. The flat orbit is now the single point $x=0$. For **every** $\theta$ the lifted action has zero gradient at $x=0$. The reasons are as follows. Interior electric forces from adjacent layers cancel. Magnetic plaquettes at the affine background are identities for every $\theta$. The far-wall electric force on $w_x$ is $F-F$ by translation invariance. (Row 2212, line 19, states the same facts. I re-derived them as just given.) Also $S_\theta(0)=rN(1-\cos(\theta/r))$. Hence $J(0)=0$, $\nabla J(0)=0$, $K(0)=\beta N/r$ and $\nabla K(0)=0$. The quadratic Taylor parts are
$$Q_S=\tfrac12x^TA_0x,\qquad Q_K=\tfrac\beta2x^TCx,\qquad Q_J=-\tfrac\beta2x^TBx.$$
For $Q_K,Q_J$ this uses $\operatorname{Hess}_x\partial_\theta^mS_\theta(0)=\partial_\theta^mA_\theta$, which holds because the critical point does not move with $\theta$.

*Step 2 (the per-plaquette bounds).* There are at most $6rN$ plaquettes. Each involves at most 4 group variables. The functions $S_p$, $\partial_\theta S_{\theta,p}|_0$ and $\partial^2_\theta S_{\theta,p}|_0$ form a compact family of smooth functions of $x_p\in\mathbb R^{12}$. The family is indexed by plaquette type and by the profile parameter $t/r\in[0,1]$. So one absolute constant $C_1$ bounds all their derivatives of order at most 3 on $|x_j|\le1$. Each variable occurs in at most 6 plaquettes. This holds for $w_x$ because only its 6 far-wall electric plaquettes contain it. Each flat plaquette form is half the square of a signed sum of at most 4 inputs. Hence $Q_S(x)\le12|x|^2$.

*Step 3 (lower bound by distance).* For an interior $b_i(x,t)$, compare it to 1 along its time column to the identity wall. The squared chord is at most $2rS$. For $w_y$, take a taxicab path of at most $3n/2$ distinct edges from the root. Use $|w_aw_{a+i}^{-1}-1|^2\le2r\,S_{\rm column}$ along each edge. This gives a squared chord of at most $3nrS$. The geodesic distance is at most $\pi/2$ times the chord, and $3\pi^2<32$ (Lean `pathConstant`). So
$$\max_j|x_j|^2\le8nr\,S .\tag{1.1}$$
The quadratic limit gives $Q_S(x)\ge|x_j|^2/(8nr)$ for each $j$. For every unit $e\in\mathbb R^3$ this gives $A_0\ge(4nr)^{-1}ee^T$ in slot $j$. Sherman–Morrison then gives $\operatorname{Var}_G(e\cdot x_j)\le4nr/\beta$. Here $\mu_G$ is the Gaussian with density proportional to $e^{-\beta Q_S}$. So $\mathbb E_G|x_j|^2\le12nr/\beta$ and $\mathbb E_G|x_j|^4\le3(12nr/\beta)^2$.

*Step 4 (density ratio on the chart).* Put $\rho=\beta^{-2/5}$ and $\mathcal C=\{\max_j|x_j|\le\rho\}$. Normalized Haar measure has density $(2\pi^2)^{-1}(\sin|x|/|x|)^2$ per variable. On $\mathcal C$ write $e^{-\beta S}\prod(\sin|x_j|/|x_j|)^2=e^{-\beta Q_S+\varepsilon(x)}$. Then
$$\eta:=\sup_{\mathcal C}|\varepsilon|\le6rN\,C_1\beta(4\rho)^3+k\rho^2\le C\,rN\beta^{-1/5}\le C\beta^{-76/400}.$$
Linear parts drop out of the plaquette sum by Step 1, and $rN\le n^4\le\beta^{4/400}$ (Lean `chartErrorExponent`).

*Step 5 (the complement of the chart).* By (1.1), $\beta S\ge\beta\rho^2/(8nr)\ge\beta^{78/400}/8$ off $\mathcal C$. The Gaussian mass satisfies $Z_G=(2\pi^2)^{-k/3}\int e^{-\beta Q_S}\ge(2\pi^2)^{-k/3}(2\pi/(24\beta))^{k/2}\ge\beta^{-k}$, since $A_0\le24I$. The Wilson mass on $\mathcal C$ is at least $e^{-\eta}Z_G\mu_G(\mathcal C)$. So the relative weight of the complement under $\mu_\beta$ is at most $\delta:=2\beta^k\exp(-\beta^{78/400}/8)$. This is less than $\exp(-\beta^{77/400})$ because $k\le9\beta^{4/400}$ (Lean `exclusionExponent`). Componentwise Gaussian tails give $\mu_G(\mathcal C^c)\le2k\exp(-\beta^{1/5}/(24nr))\le\delta$.

*Step 6 (comparison of expectations).* Let $\Phi$ be bounded on the group. Steps 4 and 5 give, for $\eta\le1/4$,
$$|\mathbb E_\beta\Phi-\mathbb E_G[\Phi1_{\mathcal C}]|\le4\eta\,\mathbb E_G[|\Phi|1_{\mathcal C}]+2\delta(\sup|\Phi|+\mathbb E_G|\Phi|).\tag{1.2}$$
The bound is **multiplicative**: the error is $\eta$ times the Gaussian size of $|\Phi|$. So for $\Phi=J^2$, a square of a sum, the off-site terms are never separated. Their signed sum is carried by the single Gaussian expectation. Apply (1.2) to $\Phi_1=K-K(0)$ and $\Phi_2=J^2$. We have $|K|,|J|\le C\beta rN$ everywhere.

- On $\mathcal C$, Taylor's theorem for the plaquette sum gives $|K-K(0)-Q_K|\le CrN\beta^{-1/5}$ and $|J-Q_J|\le\tau:=CrN\beta^{-1/5}$.
- By Step 3 and Minkowski over plaquettes, $\mathbb E_G|Q_K|\le Cr^2nN$ and $\|Q_J\|_{L^2(G)}\le Cr^2nN$.
- Off $\mathcal C$, use Cauchy–Schwarz with $\mu_G(\mathcal C^c)\le\delta$.

After multiplying by $r/N$:
$$\tfrac rN|\mathbb E_\beta\Phi_1-\mathbb E_GQ_K|\le C(\eta r^3n+r^2\beta^{-1/5})\le C\beta^{-72/400},$$
$$\tfrac rN|\mathbb E_\beta J^2-\mathbb E_GQ_J^2|\le C(\eta r^5n^5+r^4n^4\beta^{-1/5})\le C\beta^{-66/400}.$$
The second term in the last line is $\frac rN\tau(2\|Q_J\|_{L^2(G)}+\tau)$.
The $\delta$-terms are smaller than any power. All exponents are at least $64/400$ (Lean `finalExponents`). Take $\beta_*$ so large that the absolute constants are absorbed, for example $C\beta^{-66/400}\le\tfrac12\beta^{-64/400}$.

*Step 7 (identification).* Wick's theorem gives $\mathbb E_GQ_K=\frac12\operatorname{Tr}(GC)$ and $\operatorname{Var}_GQ_J=\frac12\operatorname{Tr}(GBGB)$. Also $\mathbb E_GQ_J=-\frac12\operatorname{Tr}(GB)=0$, because the colour half-turn preserves $A_0$ and reverses $B$. The traces are invariant under linear changes of chart. Second-order chart changes do not affect quadratic parts, because the gradients vanish. Rooting versus the $\sum\phi=0$ slice gives the same quotient traces, because all forms annihilate the common-frame direction. So $\frac rN(\mathbb E_GQ_K-\mathbb E_GQ_J^2)=F_r(n)$, and (0.1) together with $\frac rNK(0)=\beta$ proves the theorem. $\square$

**Remark (exponent).** I did not optimize $1/400$. Every crude bound loses a polynomial in $n$. Any window of the form $n\le\beta^{c}$ with a small fixed $c$ behaves the same way. No window of the form $n\le\exp(c\beta)$ is reachable this way, because $\eta\propto rN\beta^{-1/5}$.

## 2. The two-height comparison, (O), and the next sewing

**PROVED (actual-stiffness decrement on the window).** Take $d\ge1$, $s\ge2$ and $sd\le n\le\beta^{1/400}$ at the same $\beta,n$. Theorem 1 at both heights gives
$$H_d-H_{sd}=F_d(n)-F_{sd}(n)\pm2\beta^{-4/25}.$$
This compares two actual flat-wall stiffnesses. No variational trial, sewing or pin law enters.

**PROVED ((O) on the window, given CITED (A)).** Take $2\le d$, $64d\le\beta^{1/(2\cdot10^9)}$ and $64d\le n\le\beta^{1/400}$. Theorem 1 gives $|b_r-\xi_r|\le\beta^{-4/25}$. Hence $|\xi_r|\le20/K_r+\beta^{-4/25}$ and
$$\xi_d-\xi_{64d}\le\frac{20}{K_d}+\frac{20}{K_{64d}}+2\beta^{-4/25}.$$
So (O) holds whenever $G_{d,n}\ge\kappa\log64+40/K_d+40/K_{64d}+2\beta^{-4/25}$. Since $K_d\ge(3\cdot10^8)^{1000}$, this is the Gaussian slack plus a negligible amount.

**One more sewing (PROVED on the window).**

- *Direct form.* The next step $64d\to4096d$ at the same $n$ needs a **floor** on the middle stiffness $H_{64d}$. Equivalently, it needs an upper bound on $\xi_{64d}$, not only $\sigma_{64d}\ge0$. Theorem 1 supplies that floor with the same error. Over $k$ steps the comparison telescopes: $H_d-H_{64^kd}=F_d-F_{64^kd}\pm2\beta^{-4/25}$. The interacting error does not grow with $k$.
- *Sewing form.* By LANE/library/cmteg-checktwist-astra62.md, lines 26–30, $H_{64d}=\frac{64d}N\mathbb E_Pu_d(z)$, with $P$ the cut law at height $d$ (SU(2) has $s(z)=0$). So the bound that a sewing argument would have to reproduce is the rough-pin average $\frac dN\mathbb E_Pu_d(z)=\frac1{64}(\beta+F_{64d})\pm\frac1{64}\beta^{-4/25}$. On the window this now follows from Theorem 1. It also shows the size of the needed cancellation. The average rough-pin curvature is $1/64$ of the flat one, while each fixed-pin classical term is of order $\beta N/d$. A flat-versus-rough estimate built pin by pin would have to reproduce a cancellation of relative size $63/64$. The direct form avoids it.

## 3. The Gaussian slack on the geometries used

Here $G_{d,n}=F_d(n)-F_{64d}(n)$ and $\kappa\log64=\frac23g_1\log64+\frac1{50}=1.0500472$.

**Discrepancy in the record (CHECKED by me, arithmetic).** The F1 threshold of row 2226 is $\frac23g_1\log64+0.01=1.0400472$. The brief's $\kappa$ gives $+0.02$. The F1 values still pass the larger threshold.

**CHECKED (guide, floating point; row 2226's numbers).** At the cube end $n=64d$ the gains are $1.3217$ ($d=2$), $1.2348$ ($d=4$), $1.1862$, $1.1607$, $1.1477$, $1.1410$ and $1.1377$ ($d=128$). The limiting-shape value is $1.13437789$. So the guide margin over $1.0500$ is about $0.084$. At $n=256d$ the gains are between $1.50$ and $1.66$. These are not certified. Under the process rules they cannot serve as a proof step.

**PROVED from CITED author results (row 2212, not checked by another model).**

- (i) *Wide regime.* $F_h(\infty)=-g_1\log h+C_\infty+o(1)$, and $F_h(n)-F_h(\infty)\to0$ as $h\to\infty$ with $n/h\to\infty$ (LANE/library/cmte-slabkernel-astra62.md, lines 225–228). So for every $\epsilon>0$ there are $d_0,\rho_0$ with $G_{d,n}\ge g_1\log64-\epsilon$ for $d\ge d_0$ and $n\ge64\rho_0d$. The wide margin over $\kappa\log64$ is $\frac13g_1\log64-\frac1{50}=0.4950$.
- (ii) *Long ratio, all aspects.* $|F_h(n)+g_1\log h|\le C_{\rm W}$ for $n\ge h\ge1$ (same file, (7), lines 109–113). So $G^{(s)}_{d,n}=F_d-F_{sd}\ge g_1\log s-2C_{\rm W}$ for every $n\ge sd$. We have $g_1-\kappa\ge0.117$ (Lean `piSqLtTen`, `slopeGap`, using $\pi<22/7$ and $\log64>4$). So any integer ratio $s\ge s_0:=\exp[(2C_{\rm W}+1)/0.117]$ gives $H_d-H_{sd}\ge\kappa\log s+1-2\beta^{-4/25}$. This holds for every $d\ge1$ and every $sd\le n\le\beta^{1/400}$, including the cube end and $d=1$. Odd ratios $s=L^{r_0}$ are allowed. For any $\kappa'<g_1$ the same holds with a larger $s_0$.
- $C_{\rm W},d_0,\rho_0$ are existence constants. No explicit value is proved. The cube-ending ratio-64 slack at aspects $1\le n/(64d)\le\rho_0$ is **open**. Closing it needs an explicit error bound for the finite sums (row 2212 (9)–(11), (16b)), with the margin $0.084$ to spend.

## 4. Beyond the window: what an all-$n$ signed bound needs

**4.1 ARGUED (why per-volume pressure bounds stop near one block).** The comparison needs $H_r$ to an absolute accuracy of about $0.01$. The exact periodicity $Z_r(\theta-2\pi/n)=Z_r(\theta)$ (LANE/library/cmteg-longstep-astra62.md, line 228) confines all information to $|\theta|\le\pi/n$. There, by Taylor's formula at 0, the part of $\Psi_n(\theta)=-N^{-1}\log Z_r(\theta)$ that carries $H_r-\beta$ has size about $(|H_r-\beta|+1)\theta^2/(2r)\lesssim(1+\log r)/(rn^2)$. The block method of (A) has per-volume errors at least of order $K^3\log\beta/R$, with $R=\beta^{1/1000}$. These errors exceed that signal once $n\gg\beta^{1/2000}$. A first derivative in an auxiliary *extensive* tilt is still accessible by convexity: this gives the ceiling $U$. The stiffness floor contains $\frac rN\operatorname{Var}(\sum_xA_x)$, the second cumulant of a sum. Convex pressure bounds with additive per-volume error never fix a second derivative.

**4.2 PROVED decomposition, ARGUED assessment (conditioning does not remove it).** Use the spatial Markov property of the slab, i.e. the positive transfer operator of LANE/library/cmteg-framerect-astra62.md, (1)–(2). Condition on the boundary layers of blocks of side $R$:
$$\operatorname{Var}\sum_xA_x=\mathbb E\operatorname{Var}\Big(\sum_xA_x\,\Big|\,\partial\Big)+\operatorname{Var}\sum_B\mathbb E[A_B\mid\partial B].$$
The first term is a sum of conditionally independent block variances. Theorem 1's method could reach it, given rough-boundary Laplace bounds. The second term is again the zero-momentum variance of a sum of local functions, one scale up. Closing this recursion is a multiscale (Balaban-type) estimate. It is not on file. I did not build it.

**4.3 The precise missing estimate.** Write $F=J+\delta_\beta V_r=\sum_xA_x$, with $A_x$ the site densities of row 2225 (18a). For $n>\beta^{1/400}$ one needs a bound
$$r\sum_{y}\big[\operatorname{Cov}_\beta(A_0,A_y)-\operatorname{Cov}_G(A^{(2)}_0,A^{(2)}_y)\big]\le\text{slack},$$
uniform in $n$, with the sign kept.

**ARGUED (no surviving correlation in perturbation theory).** All zero-momentum interior modes have Dirichlet mass, $\lambda_1\ge4/r^2$ up to the $\sin$ factor. The wall zero mode is removed with the common frame. The only massless field is the far-wall transporter, with propagator $r/u(p)$. It enters through differences $w_xw_y^{-1}$. The resulting composites have zero-momentum convolutions $\int d^3q\,(r/q^2)^2q^{2j}$ with $j\ge1$. These are infrared-finite in three dimensions. The odd order $\beta^{-1/2}$ vanishes by parity. So each order gives $\xi_r=O_r(\beta^{-1})$ uniformly in $n$. Thus I found no specific correlation that makes the proposed argument fail. What is missing is a non-perturbative, volume-uniform version. In the calibrated geometry $n\sim e^{c\beta}$, large-field regions also occur with positive density.

**4.4 Which saving is non-Abelian (PROVED on the window, given the CITED U(1) bound).**

- Theorem 1 holds word for word for U(1). Row 2226 F2 / row 2212 give $F^{U(1)}_h\in[-3/2,0]$. So on the window $|H^{U(1)}_d-H^{U(1)}_{sd}|\le3/2+2\beta^{-4/25}$. This is below $\kappa\log s$ for $s\ge e^{6}$. At ratio 64 the guide gains are $0.0358$ ($d=2$) down to $0.00055$ ($d=128$), far below $1.05$. The same holds for SU(2) restricted to commuting configurations: the twist derivatives of the spatial plaquettes vanish identically there.
- In both cases the score is the electric flux alone. The uniform rotation of one layer leaves the magnetic plaquettes invariant. This gives the pathwise Ward identity $\sum_p\phi_p\in2\pi\mathbb Z$ (walls fixed). It removes the zero-momentum tadpole in $\operatorname{Var}\sum_p\sin\phi_p$.
- In SU(2) the same layer rotation changes the spatial plaquettes by exactly the commutator vertices $b_{xjt}=2\beta c_tX\cdot(\operatorname{Im}L\times\operatorname{Im}E)$ (row 2225, line 218). These vertices produce the orbital and spin matrices $O,S$ of row 2225 (15). They are the whole source of $g_1\log$ and of the residual price $E_r$.
- So the saving is non-Abelian, and it sits in the Gaussian coefficient. The transfer to the actual stiffness (Theorem 1) is not selective, as a weak-coupling transfer should be. The 5D control (F3: decrements tend to 0) is selective in the same way.

## 5. Reach relative to $\exp(c\beta)$

On the window, $H_r\ge\beta-g_1\log r-C_{\rm W}-\beta^{-4/25}\ge\beta-\frac{g_1}{400}\log\beta-C_{\rm W}-1$. This is still essentially $\beta$. Bringing $H$ to order one needs $\log r\approx\beta/g_1$. The proved range covers $\log r\le\frac1{400}\log\beta$, a fraction $g_1\log\beta/(400\beta)$ of it. So the result is a statement about the very first, perturbative scales. It says nothing about the calibrated geometry $n\sim e^{c\beta}$.

## 6. Verification record

- Lean 4.36.0 (commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) on the Mac mini, folder `r2246` on the SSD, `lean -j1 -M 4000 SignedSusc2246.lean`, exit 0. The free memory before the run was 67%. Source SHA-256 `1108a612f4bab77a4e208cd65834b6c982a07db7df2dc1a4d902da0490fdff83`. The file uses plain `decide` on Nat only. It checks the exponent bookkeeping and the rational constants used above. It does not check the analytic proof. Output verbatim:

```text
'SignedSusc2246.chartErrorExponent' does not depend on any axioms
'SignedSusc2246.exclusionExponent' does not depend on any axioms
'SignedSusc2246.finalExponents' does not depend on any axioms
'SignedSusc2246.pathConstant' does not depend on any axioms
'SignedSusc2246.piSqLtTen' does not depend on any axioms
'SignedSusc2246.slopeGap' does not depend on any axioms
```

- No new numerics were run. The numbers in §3 and §4.4 are row 2226's F1 and F2 guides (`LANE/ym4d-cmteg-longstep/finite-guide.csv`). Theorem 1 is an author proof by Claude Opus 5.5. No other model has checked it. Its absolute constants $C_1$ and $\beta_*$ come from compactness and are not computed.
- Inputs used and their status:
  - $F_r=\frac r{2N}\operatorname{Tr}(GC-GBGB)$ as a definition: CITED from row 2212 / row 2226.
  - The sewing identity: CITED from row 2228, checked by Codex.
  - (A) $|b_r|\le20/K_r$: CITED, author only.
  - (7) and the density limits of row 2212: CITED, author only.

RESULT: PROVED (author proof, unchecked; Lean checks the exponent arithmetic, no axioms) that on the window $1\le r\le n\le\beta^{1/400}$, $\beta\ge\beta_*$, the actual stiffness satisfies $|H_r-\beta-F_r(n)|\le\beta^{-4/25}$. The whole torus is one Laplace block, and a multiplicative density-ratio bound carries the signed off-site sum. So two actual stiffnesses at the same $\beta,n$ obey $H_d-H_{sd}=F_d-F_{sd}\pm2\beta^{-4/25}$, with no accumulation over steps, and (O) on $64d\le n\le\beta^{1/400}$ reduces to the Gaussian slack. With CITED author limits, the decrement $\kappa'\log s$ for any $\kappa'<g_1$ holds for wide aspects at large $d$ (ratio 64), and for all aspects and $d\ge1$ at ratios $s\ge s_0$, with non-explicit $d_0,\rho_0,s_0$. FAILED or not attempted: (1) an explicit Gaussian slack at ratio 64 for cube-ending aspects (F1 guide margin 0.084 only); (2) any signed bound for $n>\beta^{c}$. Per-volume pressure bounds cannot fix the zero-momentum second cumulant there, and conditioning only moves it one scale up (both ARGUED). Perturbatively no correlation survives (ARGUED). The proved heights reach $\beta^{1/400}$, against the target $\exp(c\beta)$. First unproved step: a volume-uniform bound on $r\sum_y[\operatorname{Cov}_\beta(A_0,A_y)-\operatorname{Cov}_G(A^{(2)}_0,A^{(2)}_y)]$ for $n>\beta^{c}$; on the window, an explicit lower bound $G_{d,n}>1.0501$ for $n=64d$.
