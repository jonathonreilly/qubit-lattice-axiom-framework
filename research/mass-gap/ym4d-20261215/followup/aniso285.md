# AN285. A local scalar with a simple vacuum and invisible gapless modes

30 December 2026 UTC. Working control for [ST284 (5)](stride284.md), [ES284](escape284.md) and [HC285](corners285.md). Same family, separate contexts. Proof by the comparison contributor, reviewed by the winding contributor and lead. [Finite controls](aniso285.py). No empirical input.

## 1. One distinguished spatial axis

Take one fully observed centered real Gaussian scalar on the infinite mesh $m^{-1}\mathbb Z^4$, $m$ even and tending to infinity. Its precision is
$$
 P=\mu^2+4L^2\sin^2(p_1/2)+4m^2\sum_{i=t,2,3}\sin^2(p_i/2),
 \qquad \mu=1/\log m,\quad L=m^6.
$$
Use product normalized Fourier measure. These are strictly nearest-neighbor couplings with a product temporal kinetic term. Every axis has reflection positivity and exact full-plane Markov conditioning by HC285 §2. The action is **anisotropic**. In the all-family completion of ST284 the vacuum is simple and $g=0$, while every centered normalized raw family on any fixed part of the zero plane has
$$
                 \lim_m\langle z_m,\tau_1 z_m\rangle=0 .                \tag{1}
$$
Thus every such plane probability is concentrated at zero with second inverse moment $\int(1-x)^{-2}d\mu_z=1$. There is even a fixed buffered local future family for which the squared norm missed by predicting on the plane inside radius $R$ instead of the complete plane has a strictly positive limit independent of $R$. This control addresses plane visibility. No assertion about the full eventual loss curve on spacetime cubes is needed.

## 2. Plane correlations

Put $p'=(p_2,p_3)$,
$$
 b^2=\mu^2+4m^2\sum_{i=2,3}\sin^2(p_i/2),\quad
 \lambda^2=b^2+4L^2\sin^2(p_1/2),\quad E=2m\,\mathrm{asinh}(\lambda/(2m)).
$$
At physical lag $s$ in the mesh the covariance is
$$
 W e^{-|s|E},\qquad W=(2m\lambda\sqrt{1+\lambda^2/(4m^2)})^{-1},
$$
by HC285 §2. First take a complex linear plane smear supported in a fixed spatial box. Freeze $p'$ and write its polynomial in $p_1$ as $F$. After an irrelevant translation its coefficients have indices in $[0,C_Rm]$. Normalize $\int W|F|^2\,dp_1/(2\pi)=1$ on each nonzero fiber. As $W\ge c/L^2$, Parseval and Cauchy give
$$
                |F(p_1)-F(0)|\le C_R m^{3/2} L|p_1| .
$$
The part $\lambda\ge\log m$ has vanishing one-unit correlation by the multiplier. Otherwise $b\le\log m$ and $|Lp_1|\le C\log m$. On $2\log m\le Lp_1\le m$ we have $W\ge c/(m Lp_1)$. The normalization, using the preceding variation bound there, gives
$$
               |F(0)|\le C\sqrt{mL/\log m}+C_R m^{5/2}.
$$
The second term is negligible. Meanwhile $\int_{|Lp_1|\le C\log m} W\,dp_1/(2\pi)=O((1+\log\log m)/(mL))$ by $b\ge1/\log m$. The low part therefore has vanishing variance fraction, uniformly in $p'$. Integrate the fibers. On a Gaussian plane Wick degree $d\ge1$ the cross-covariance operator between the two translated boxes is the $d$th tensor power of the linear one. Its linear norm is the above Rayleigh supremum since the compression is positive. This proves (1) for arbitrary degrees and all centered raw unit families by density.

## 3. A fixed future detects the missing directions

At $x_1=0$ take a nonnegative nonzero smooth real smear $\varphi$ supported in $(1,2)\times(-1,1)^2$ in the other three coordinates. Use coefficients $\sqrt{m^3 L}\,m^{-3}\varphi(n/m)$ and call the resulting raw reading $F_m$. For three-dimensional physical momentum $q$ write $D=\mu^2+4m^2\sum_{i=t,2,3}\sin^2(q_i/(2m))$. Integrating $p_1$ gives the density in the new momentum variables
$$
 L\int_{-\pi}^\pi\frac{dp_1}{2\pi(D+4L^2\sin^2(p_1/2))}
 =\frac{L}{\sqrt{D(D+4L^2)}}\ \longrightarrow\ \frac{1}{2|q|}.
$$
This uses the zeroth geometric Fourier coefficient of HC285 §2. On the rescaled zone the density is bounded by $C/|q|$, and the Fourier polynomial of the discretized smear without the prefactor $\sqrt{m^3 L}$ is bounded by $C_k(1+|q|)^{-k}$ by summation by parts. Dominated convergence gives bounded raw norms and convergence of all reflected translated pairings.

Write $q=(\omega,k)$ with $k\in\mathbb R^2$. The limit density is $\int_{\mathbb R}(\omega^2+|k|^2+\xi^2)^{-1}d\xi/(2\pi)$. The reflected spectral measure is consequently the pushforward under $\ell=(|k|^2+\xi^2)^{1/2}$ of
$$
 \left|\int\varphi(t,x)e^{-t\ell+ik\cdot x}\,dt\,d^2x\right|^2
 \frac{d^2k\,d\xi}{(2\pi)^3\,2\ell}.
$$
It has strictly positive mass arbitrarily near zero, so $g=0$. Its total mass is the limit of $\|\mathbb E[F_m\mid\mathrm{plane}]\|_2^2$ by reflection and complete-plane conditioning. For any centered local plane unit $z_m$ the covariance with $F_m$ is at most $\|F_m\|_2\langle z_m,\tau_2z_m\rangle^{1/2}$ by conditioning one physical unit forward. The second factor tends uniformly to zero in each fixed plane box by (1) and transfer positivity. Thus the local predictor norm vanishes. Subtracting squared norms proves the stated failure of plane prediction. Taking a bounded clipping of $F_m$ at a sufficiently large fixed height retains a strictly positive lower bound on the missed norm, by the uniform Gaussian second-norm tail and contractivity.

## 4. No hidden second vacuum in the all-family completion

For $0<\delta<1$, the fraction of variance of any linear raw reading in a fixed spacetime box carried by spatial modes $\lambda\le\delta$ is $\le C_R\delta$. Here $R$ bounds the physical box. To see this fix $p_1$, put $a^2=\mu^2+4L^2\sin^2(p_1/2)$ and discard $a>\delta$. Write $f(\omega,p')$ for the remaining Fourier polynomial, and $N$ for $\int |f|^2/P$ in the three remaining angles. All angle measures are normalized. The low region requires $|p'|\le C\delta/m$.

We use the following elementary dual bound in dimension $d=2,3$. If a coefficient array is supported in the box and its polynomial is $u$, with weight $Q(y)=A+4m^2\sum_i\sin^2(y_i/2)$, then
$$
 |u(y)|^2\le C_R m^d(A+1+m^2 |y|^2)\int |u|^2/Q .
$$
Take a smooth cutoff $\chi(n/m)$ equal to one on the coefficient support, zero outside a larger fixed box. Pair with the plane wave of frequency $y$ times this cutoff. Weighted Cauchy and Parseval give the displayed bound since its squared $Q$ norm is $A$ times the squared norm plus $m^2$ times the sum of the squared first differences. Each first difference is $O_R(m^{-1}+|y|)$.

On $|m\omega|\le1$ use $d=3$ and $A=a^2$ to bound $|f|^2\le C_Rm^3 N$. The low region then costs at most
$$
 C_R N \int_{|s|\le1,\,|v|\le C\delta}\frac{ds\,d^2 v}{s^2+|v|^2}
 \le C'_R \delta N
$$
in the variance, after rescaling $s=m\omega$, $v=mp'$. On $|m\omega|>1$ freeze $\omega$, take $d=2$ and $A=a^2+4m^2\sin^2(\omega/2)\ge c$. Since $P\ge A$, the low disk of area $O(\delta^2/m^2)$ costs at most $C_R\delta^2$ of the variance at that $\omega$. Integrating gives the claimed fraction.

For two linear readings in such boxes separated by $d$ physical time units, split the cross covariance at $\lambda=\delta$. Low modes cost $C_R\delta$ times the raw norms by Cauchy. On the others use temporal Markov conditioning at the nearest faces in each spatial frequency and $E\ge c\delta$, giving $e^{-c\delta d}$ times those norms. Tensor powers and orthogonality of Gaussian degrees give the same bound for centered nonlinear readings once the sum is below one. It tends to zero by letting first $d\to\infty$ and then $\delta\downarrow0$ after the mesh limit. Apply this to a reflected future and a translate of itself. The zero-energy projection vanishes on the dense centered future span. This gives the claimed simple vacuum.

**Decision.** A nearest-neighbor action, a single observed field, a product temporal kinetic term and reflection positivity across all coordinate axes leave the plane visibility question open without a quantitative relation between the axes. The speed of propagation in direction one here is unbounded in physical units. In the Fourier example permutation symmetry matters in HC285 (2). No Wilson or relativistic identification follows.
