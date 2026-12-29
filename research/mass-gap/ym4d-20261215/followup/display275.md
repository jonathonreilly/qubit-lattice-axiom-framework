# DR275. Recovering the Wilson heat comparison from three noisy circles

29 December 2026 UTC. Conditional working argument on [DC271](critic271.md), [TE274 §1](end274.md) and [PS274](sweep274.md), with [finite controls](display275.py). No phase selection, empirical premise or independent verification.

## 1. A terminal interval of relative width approaching twice the square root of log side over dimension

Take the ordinary isotropic pure SU(2) Wilson action in four dimensions, probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive square. Use the same spatial cube $s=2M$, $8\mid M$, $V=s^3$, $n=12V$ and the same prescribed [UV235](outside235.md) coupling at every period below, $M/m\to A_0\in(0,\infty)$, $\beta\asymp\log m$. Use both spatial halves, integrated temporal links and the true Perron divisor $\lambda$, with $R=T/\lambda$, $Z_j=\operatorname{Tr}R^j$, $G_j=\log Z_j$, $\Delta_j=G_{j-1}-G_j$.

For $8\mid j$ in $[M/2,M]$ use the opposite DC271 crossings on the ordinary $j$-circle. Write $A=X+U$, $B=Y+W$ in their respective temporal frames, $D_t=\sqrt t A+N$, $E_u=\sqrt u B+N'$ with independent standard normal noises. Put $a=\beta e^{-x/\sqrt n}$, $b=\sqrt{\beta/V}$ and
$$
 J_j(x)=\tfrac12\int_b^a\int_b^a
 E_j\|\operatorname{Cov}(A,B\mid D_t,E_u)\|_{\rm HS}^2\,dt\,du .
$$
The alternative $b=\beta^2/\sqrt V$ is available on the additional [CW272](window272.md) inputs of PS274 §2. Use all pairs of links in this **joint** posterior. In the ranges used below DC271 and PS274 give $J_j(x)\le I(D_a;E_a)\le J_j(x)+o(1)$ uniformly by positivity and the two initial strips.

Choose $j_1<j_2<j_3$ in this range with consecutive spacings at least $c s$ for a fixed $c>0$. For example round $M/2$ up to a multiple of eight, take $3M/4$ rounded down to a multiple of eight, and end at $M$. For $0\le x_i=O(\sqrt{\log s})$, a sufficient test is
$$
 \boxed{\begin{gathered}
 J_{j_1}(x_1)=O(s\log s),\qquad J_{j_2}(x_2)=O(\log s),\qquad
 \limsup J_{j_3}(x_3)\le H<\infty,\\
 2\sqrt{\log s}-x_3\longrightarrow+\infty
 \quad\Longrightarrow\quad \limsup G_M\le H .
 \end{gathered}}                                                    \tag{1}
$$
One can use a common $x_i=\sqrt{\alpha\log s}$, $0\le\alpha<4$, or $x_1=x_2=0$. In the latter option one can dispense with $j_1$ altogether if $J_{j_2}(0)=O(\log s)$. With a **fixed** margin $x_3=(2\sqrt{\log s}-u)_+$, $u\ge0$, replace the conclusion by
$$
 \liminf e^{-G_M/2}\ \ge\ e^{-H/2}-2\sqrt{2\Phi(-u/\sqrt2)},            \tag{2}
$$
where $\Phi$ is the standard normal distribution function. For example $H=1/10$ and $u=8$ give a strict lower above $\sqrt{9/10}$, using $\Phi(-r)\le e^{-r^2/2}$ and $e^{-1/20}\ge19/20$. Thus the omitted width can approach $2\beta\sqrt{\log s/n}$ even for a fixed sufficient margin. These estimates compare heat to the retained information. They do not assert that the discarded information itself tends to zero.

## 2. A common predictor for the two arms

Fix the period $j$, set $d=j/2$ and write $\Delta=\Delta_j$. Work with DC271 §2's unprojected half kernel divided by $\sqrt\lambda$,
$$
 K(x,z)=\lambda^{-1/2}e^{-S(x)/2}
 \exp(\sqrt\beta\,x\cdot z-3\beta V)
$$
relative to probability Haar and standard normal measure $\gamma$. Here $S$ is the spatial action. Then $KK^*=R_0$ before gauge averaging. It commutes with the gauge projection $P$ and $R=PR_0=R_0P$, $\|R_0\|=1$ by TE274 §1. Put $Q=K^*PK$. Thus $K^*R^{d-1}K=Q^d$ and $R^{d-1}R_0R^{d-1}=R^{j-1}$. All the following vectors in $L^2(\gamma)$ are nonnegative. Define
$$
 f(x)^2=R^{j-1}(x,x),\qquad
 g_x(w)=\frac{(R^{d-1}K)(x,w)}{f(x)},\qquad
 h_z(w)=\frac{Q^d(z,w)}{\|Q^d(z,\cdot)\|_2}.
$$
They are well defined by positivity. The $g_x$ are unit vectors with inner product $R^{j-1}(x,u)/(f(x)f(u))$. By the complete display law $Q^d(z,w)^2/Z_j$, $h_z$ is the square root of the conditional density of $E_\beta$ given $D_\beta=z$.

Use the auxiliary law $\nu_1$ of $(X,U,z)$ with density
$$
 C^{-1} f(X)K(X,z)K(U,z)f(U),\qquad C=\langle f,R_0 f\rangle .
$$
The actual full-precision law replaces $f(X)f(U)$ by $R^{j-1}(X,U)$ and $C$ by $Z_j$. Therefore $Z_j\le C\le Z_{j-1}$ by Gram and the norm of $R_0$. Under $\nu_1$ the two rows are conditionally iid given $z$. The conditional mean $m_z$ of $g_X$ is a positive multiple of $h_z$, since its numerator is $K^*R^{d-1}K(z,\cdot)$. In particular
$$
 E_{\nu_1}\|m_z\|^2=E_{\nu_1}\langle g_X,g_U\rangle=Z_j/C,\qquad
 E_{\nu_1}\tfrac12\|g_X-h_z\|^2=E_{\nu_1}(1-\|m_z\|)\le1-e^{-\Delta}.     \tag{3}
$$
The same $z$ is required on both arms. The conditional iid assertion refers only to this reference law.

Conditionally on the pair, $z$ has mean $\sqrt\beta(X+U)$ and unit noise covariance in both laws. Denote by $\nu_\rho$ the reference with this noise variance changed to $\rho=e^{x/\sqrt n}\ge1$. In the actual law couple $D=D_\beta$ to $z=D+\sqrt{\rho-1}\,N''$ with fresh standard noise. Then $z/\sqrt\rho$ has precisely the display at $a$ and the actual density of $(X,U,z)$ relative to $\nu_\rho$ is at most $e^\Delta$. This step keeps the ordinary crossing weight, including its residual interaction at reduced precision.

For any real $r$, put
$$
 T_\rho(r)=
 \Pr\left\{\tfrac12[(\rho-1)\chi^2_n-n\log\rho]\ge r\right\}.
$$
The variable in braces has the law of $\log(d\nu_\rho/d\nu_1)$ under $\nu_\rho$ by the centered Gaussian density ratio. Apply the binary testing bound of Yury Polyanskiy, H. Vincent Poor and Sergio Verdú, [*Dispersion of Gaussian Channels*, (5)–(7)](https://people.lids.mit.edu/yp/homepage/data/gauss_isit.pdf), to the randomized test $\|g_X-h_z\|^2/2\in[0,1]$. Directly, on likelihood below $e^r$ pay $e^r$ times (3) and on the rest pay its probability. Thus under the actual coupling,
$$
 \tfrac12 E\|g_X-h_D\|^2\le e^\Delta-1=:b_1,\qquad
 \tfrac12 E\|g_X-h_z\|^2\le e^r b_1+e^\Delta T_\rho(r)=:b_\rho.         \tag{4}
$$
Here $h_z$ is the **original** predictor evaluated at the noisier argument.

## 3. Transfer the affinity before taking logarithms

For a pair let its affinity be the integral of the square root of its joint density times the square root of its product of marginals. When only $D$ is degraded to $z$, its increase is at most
$$
 \left(E\|h_D-E[h_D\mid z]\|_2^2\right)^{1/2}
 \le (E\|h_D-h_z\|_2^2)^{1/2}\le\sqrt2(\sqrt{b_1}+\sqrt{b_\rho}).
$$
Indeed if the opposite marginal has density $p$, the difference is the average over $z$ of the inner product of $\sqrt p$ with $\sqrt{E[h_D^2\mid z]}-E[h_D\mid z]$. The square of the pointwise difference is bounded by the conditional variance, so Cauchy gives the first estimate. The conditional law here uses the **actual** joint distribution.

For the second degradation exchange the roles. Now the target has already been degraded by a channel $L$. Apply the same argument with conditional vectors and predictors both sent through $h\mapsto\sqrt{L(h^2)}$ using $L$ on densities. This map contracts distances of nonnegative square roots by Cauchy inside the kernel. The marginal coupling of the second display with its new noise is unchanged. Hence the same bound applies again. The full affinity is at most $e^{-G_j/2}$ by DC271 §2 and the degraded affinity is at least $e^{-I(D_a;E_a)/2}$ by Jensen. We get the finite comparison
$$
 e^{-I(D_a;E_a)/2}\le e^{-G_j/2}+2\sqrt2(\sqrt{b_1}+\sqrt{b_\rho}).      \tag{5}
$$
This uses no uniform lower bound on individual overlaps.

## 4. Spending the first two periods

For each of the preliminary periods, [PS274 (2)](sweep274.md) gives
$$
 G_j\le J_j(x)+4x\sqrt{\Delta_j}+2x^2+o(1).
$$
The Taylor error is $O(x^3/\sqrt n)$ in the present range. Log convexity of the trace gives $\Delta_j\le(G_i-G_j)/(j-i)$ for $2\le i<j$. Start at $G_2=O(\beta V)$ by PS274 §2. Then $\Delta_{j_1}=O(s^2\log s)$ and $G_{j_1}=O(s\log s)$. Next $\Delta_{j_2}=O(\log s)$ and $G_{j_2}=O(\log s)$. If $x_2=0$ this last conclusion follows directly. Thus $\Delta_{j_3}=O((\log s)/s)$.

More generally let $\Delta=O((\log L)^2/L)$ with $L\to\infty$, $L\le s$. Use $r=\log L-4\log\log L$, so $e^r b_1=o(1)$. For $x=O(\sqrt{\log L})$ the variable defining $T_\rho$ has mean $x^2/4+o(1)$ and variance $x^2/2+o(1)$ by Taylor expansion. If $2\sqrt{\log L}-x\to+\infty$, the threshold exceeds the mean by a diverging multiple of $1+x$, so $T_\rho(r)\to0$. If $x=2\sqrt{\log L}-u$ for fixed $u$, the standardized threshold tends to $u/\sqrt2$ and the ordinary central limit theorem for the squared normals gives $T_\rho(r)\to\Phi(-u/\sqrt2)$. Use (5) with $L=s$ at $j_3$ and $G_M\le G_{j_3}$ to prove (1)–(2).

The coefficient two is sharp for a transfer using only the reference expectation of a bounded test in (4). The test $\mathbf1_{\{\log(d\nu_\rho/d\nu_1)\ge\log L\}}$ costs at most $1/L$ under $\nu_1$ by Markov. Under $\nu_\rho$ its expectation tends to the same normal tail at fixed $u$ and to one at $x=(2+\epsilon)\sqrt{\log L}$ for fixed $\epsilon>0$. This does not assert sharpness for the particular Wilson predictor.

**Sparse variant.** On the same cube take $k_0+L$ successful distinct admissible periods in arbitrary positions, $k_0=\lceil\log_2\log s\rceil$, $L\to\infty$. Require $J_j(x)\le H$ at each with common $x=O(\sqrt{\log L})$. Through the first $k_0$ iterate PS274 (3) with $D=O(1+\log L)$, giving $G_{j_{k_0}}\le D^2 e^4$. The remaining disjoint increments sum to at most this log heat. One has $\Delta=O((\log L)^2/L)$. Hence (1) and (2) hold with $\log L$ replacing $\log s$ in the terminal width. In particular for any fixed $x$ the price $2x^2$ disappears from the final upper.

## 5. Tests and scope

For $k$ independent replicas at a fixed relative width, $n$, $\Delta$, $G$ and $J$ all multiply by $k$, and $x$ multiplies by $\sqrt k$. The log likelihood in (4) adds over independent noises. The cost cannot be decreased by counting a common display as many independent experiments. The four conditional draws in DC271 §5 still estimate the retained integral at each period. No exact sampler or estimate of that integral is supplied.

An independent reversible bit with eigenratio $e^{-1/m^2}$ contributes $\log 2+o(1)$ to $G_M$ for any positive stationary weights, even when one tends to zero. The six lowest massless oscillators of [CR266](crit266.md) contribute at least $-6\log(1-e^{-\pi})+o(1)>\log(10/9)$. Keep the extra factors as complete positive dual outputs at the two cuts, adding their mutual information separately to the tests. This costs at least their $G_j\ge G_M$ on those factors by DC271 §2. Both controls therefore fail the final sufficient test. Fixed finitely many massive bits of ratios $e^{-c_0/m}$, $c_0>0$, instead add at most twice their summed $\log(1+e^{-c_0 M/(4m)})$, small at large fixed aspect. These controls do not assert Wilson estimates for added channels.

**Decision.** Test (1) first with $x_1=x_2=x_3=(2\sqrt{\log s}-8)_+$ using (2) and $H=1/10$. Keep all the remaining mixed square including precisions of order $m^{-1/2}$. A strict upper $G_M<\log(10/9)$ eventually gives [OR263 (1)](orbit263.md) on its inputs, with $\|R_l^h v\|\le e^{-ch/M}\|v\|$ on every larger cutoff cube $l\ge2M$, all integer waits $h\ge0$ and the entire Perron complement. This includes normalizing again after any prior wait with nonzero image. Space first and then mesh at $h=\lfloor mT\rfloor$ would give $e^{-cT/A_0}$ on a common total matched completion with the corresponding vacuum and centered limits. The actual Wilson upper, nontrivial interacting match, unselected vacuum simplicity and physical edge remain open.
