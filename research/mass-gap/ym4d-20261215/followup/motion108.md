# HM108. Which momentum tests can see collective motion?

20 December 2026 UTC. Working continuation of [HM107 (1)–(2)](flow107.md), same family, independent verification open. Same pure isotropic SU(2) Wilson law, finite periodic side $n\ge8$, infinite stationary time first, true Perron normalization, $d(f)=\langle f,(I-P)f\rangle$. No empirical input.

## 1. Obstruction for a variational lower bound

On finitely many active spacetime links with frozen exterior and conditional law $\mu$, take the Hamiltonian flow of HM107. Write $A$ for the skew generator on the invariant law including the momenta. Average over an independent exponential time $s$ of mean $T$. For real $F=f(X_0)$ the half mean square displacement is
$$
 D_T=\langle F,(-A^2)(T^{-2}-A^2)^{-1}F\rangle
    =\sup_h\frac{|\langle F,Ah\rangle|^2}{T^{-2}\|h\|^2+\|Ah\|^2}.     \tag{1}
$$
Use the spectral theorem on the unitary flow for the first identity and Hilbert space duality on the generator domain for the second, omitting zero denominators. Norms may include the stationary exterior.

For $h=p\cdot W$ with smooth vector field $W$ in the active links, put $S=\operatorname{sym}\nabla W$ using the product round metric and $\operatorname{div}_\mu W=\operatorname{div}W+W\log\mu$. Then
$$
 E_p Ah=\beta^{-1/2}\operatorname{div}_\mu W,\qquad
 \|Ah\|^2=\beta^{-1}(\|\operatorname{div}_\mu W\|^2+2\|S\|^2).        \tag{2}
$$
The centered term is the centered quadratic form of $S$ in a standard Gaussian. In left-multiplication coordinates the connection term in the symmetric derivative vanishes by antisymmetry.

Let $I$ contain the vertices with all eight incident links active. For gauge invariant $F$, average a linear test over gauges at $I$. The numerator is unchanged and the denominator cannot increase, since the gauge is isometric and commutes with the flow including the transformed momenta. Thus it suffices to take equivariant $W$. At a fixed link configuration let $V$ map infinitesimal gauges $\xi$ on $I$ to edge fields $(V\xi)_{xy}=\xi_x-\operatorname{Ad}(U_{xy})\xi_y$ with zero extension. Then $\|V\|^2\le16$. Equivariance says $W$ commutes with these generating fields. Therefore the Lie derivative of the metric gives
$$
 (2V^* S V)_{xy}=-D_W\operatorname{Ad}(U_{xy}),\qquad x,y\in I
$$
for neighbors with link oriented $xy$, by differentiating the off-diagonal block of $V^*V$. Its squared Frobenius norm is $8|W_{xy}|^2$ since the imaginary quaternion bracket is twice the cross product. Counting both orientations bounds $\sum_{xy\subset I}|W_{xy}|^2\le64|S|^2$, pointwise.

Use [HM107 §1](flow107.md)'s smoothed average $B_M f$ with $M=\lceil\sqrt\beta\rceil$. Require that both endpoints of **every** edge on which it depends belong to $I$, for example by activating all edges incident to rows $-1$ through $M$. Integrating by parts in (2) gives
$$
 |\langle F,Ah\rangle|
 \le\|F-B_M f\|\|Ah\|+\beta^{-1/2}\|\nabla B_M f\|\,\|W_{II}\|
 \le C(\sqrt M+\sqrt{\beta/M})\sqrt{d(f)}\|Ah\|.
$$
Thus the entire linear momentum class and its graph closure in (1) give at most $C\sqrt\beta\,d(f)$, **independent of $T$**. If $\sqrt\beta=o(j)$ even a massive band with $d(f)=O(1/j)$ defeats this proposed lower-bound method. The argument does not upper-bound actual motion by that quantity. Higher momentum terms can change the cost. It does not cover a truncated active region missing the indicated support.

## 2. A positive bound on complete independent colors

Instead take any finite set of active links no two on a common face. Their conditional law is a product of spheres tilted by $\kappa_i t_i$, $\kappa_i=\beta|\text{staple sum}_i|$, $t_i$ axial cosine with arbitrary axis at zero tilt. Let $L=-\operatorname{div}_\mu\nabla$ on the product. For smooth $u$ with $V_i=\nabla_i u$, integration by parts and commuting two covariant derivatives give
$$
 \|Lu\|^2=\|\nabla^2u\|^2+\sum_i E(2+\kappa_i t_i)|V_i|^2 .
$$
The Ricci term is two on each unit three-sphere and $\nabla^2 t=-t I$. For each diagonal Hessian block complete the square with $a\,dt\otimes V_i$, $a=\kappa(2-t)/6$. The integrated remaining coefficient, using $\Delta t=-3t$, is
$$
 2+(\kappa-3a)t+(a'+\kappa a-a^2)(1-t^2)
 \ge 2+\kappa t^2/2+(5\kappa^2/36-\kappa/6)(1-t^2)
 \ge (1+\kappa)/2 .
$$
The last inequality follows by checking $t^2=0,1$. Cross blocks are nonnegative. Consequently $\sum E(1+\kappa_i)|V_i|^2\le2\|Lu\|^2$ and $\|\nabla^2u\|^2\le3\|Lu\|^2$ by the original identity. Solve $Lu=F-E_\mu F$ on the compact connected product, by the inverse on mean-zero smooth functions, then approximate in second norm. Test (1) with $p\cdot\nabla u$ using (2). At each exterior the result is
$$
                D_T\ge\frac{\operatorname{Var}_\mu F}
                   {7+2\beta/(T^2(1+\min_i\kappa_i))}.             \tag{3}
$$
One may average these conditional half-displacements. This has no loss with the number of active links. At $T=\sqrt\beta$ it holds even for cancelling staples. When only a row-zero color is active, the mean conditional variance is already at most $2d(f)$ by the frozen next row. This cannot prove collective motion.

## 3. Changing the lift without changing the stationary law

Take any smooth active tangent field $b$ of norm at most one, fixed throughout this auxiliary flow, and one independent standard normal $p$. Use
$$
 A_b=\beta^{-1/2}(p\,b\cdot\nabla+(\operatorname{div}_\mu b)\partial_p).
$$
The two weighted divergences cancel. At fixed exterior $\dot p$ is bounded on the compact link space so the flow is complete. Its instantaneous velocity covariance is bounded by $I/\beta$. The HM107 smoothing proof gives $E|F_s-F|^2\le C(M+s^2/M)d(f)$, hence $D_T\le CTd(f)$ for $T\ge1$ by $M=\lceil T\rceil$. There is no active support requirement for this upper. For a smooth signed multiplier $R$, (1) with $h=pR$ gives
$$
 D_T\ge\frac{|\langle F,\operatorname{div}_\mu(R b)\rangle|^2}
 {\beta T^{-2}\|R\|^2+\|\operatorname{div}_\mu(R b)\|^2+2\|b\cdot\nabla R\|^2}. \tag{4}
$$
Indeed the centered term is $(p^2-1)b\cdot\nabla R$. The full metric strain is absent.

Here is a discriminating test **outside** Wilson dynamics. Take one separate SU(2) square per row, with holonomy angle $\theta_k=\pi/2+\arctan x_k$ where $x$ is a stationary variance-one Gaussian chain of correlation $e^{-E/j}$ per step. Draw independent conditional Haar fibers at the specified angles. Invariant row readings are functions of $x_0$, with exact centered norm $e^{-E}$ at power $j$ by Hermites. Set $T=\beta=j$ as auxiliary units. Given the endpoints $x_{\pm j}$, the interior has the decomposition $x=\text{mean}+aY+Z$ with $Y=(x_0-\text{mean}_0)/\sqrt{\tanh E}$ standard Gaussian independent of the residual $Z$. This follows by the two-end Gaussian covariance inverse. Each $|a_k|\le1$, so $\sum a_k^2\le2j$. Move the first link of each interior square along its unit angular gradient with coefficient $a_k/(\sqrt{2j}(1+x_k^2))$. In angular-radial coordinates of the holonomy and the other three links this gives $b\cdot\nabla=\partial_Y/\sqrt{2j}$ and $\operatorname{div}_\mu b=-Y/\sqrt{2j}$. Thus the flow is an exact rotation of $Y,p$ at speed $1/(\sqrt2 j)$ on this full-measure chart.

For any centered unit invariant $F$, write the conditional Hermite expansion of $F-E[F\mid x_{\pm j}]=\sum_{l\ge1}r_l H_l(Y)$, with orthonormal Hermites. Its squared norm $V$ is at least $\tanh E$ by the Gaussian regression correlation squared $1-\tanh E$ and the Hermite powers. Put $R=\sqrt{2j}\sum r_l H_{l-1}/\sqrt l$. Its weighted divergence in (4) is the negative residual by the Hermite recurrence, and $\|R\|^2\le2jV,\ \|b\cdot\nabla R\|^2\le V$. Truncate the series and pass in graph norm. The quotient is at least $V/5$. Conversely no invariant update fixing both ends can have half-displacement above $2V$ for $F=x_0$, with $V=\tanh E\to0$ for a collapsing rate. In independent products a component of amplitude $\delta$ at rate $E<1$ dominates one at rate one after a physical wait much larger than $\log(1/\delta)/(1-E)$. The comparison thus retains sensitivity to the slowest normalized signal.

On the true Wilson law seek such a field with a controlled directional derivative for a conditional collective displacement across the slab. A lower bound on the entire unit sphere at $T\asymp j$ would yield a physical loss by HM107's upper. Neither the field nor a lower after conditioning on both ends is supplied here.

## Sources and limits

Eberle and Lörler, [Lemma 22, Theorem 23 proof and Remark 24](https://arxiv.org/pdf/2402.05041#page=22), pp. 22–24, use a linear velocity test and a Gaussian fourth-moment calculation. Yi-An Ma, Tianqi Chen and Emily B. Fox, [Theorem 1 (3)–(5) and supplement A](https://arxiv.org/pdf/1506.04696#page=3), pp. 3, 10, combine Euclidean skew drift and divergence. We verify stationarity directly with product Haar here. For a single-link comparison see Deep Bhattacharjee, Ushashi Bhattacharya and James Montgomery Lockwood, [Lemma 122 and Appendix J](https://hexagonmath.org/pdf/2610.00341v4#page=63), pp. 63, 66, using spherical harmonics and Barta's inequality. No conclusion on tuning or other proof in that text is used. Searches of main for hypocoercivity, Hamiltonian gauge, Korn and Gauss law and of open mass-gap PRs yielded no result used here.
