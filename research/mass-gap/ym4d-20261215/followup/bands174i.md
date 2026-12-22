# BD174i. Uniform bands in time components and spatial momentum on the full law

22 December 2026 UTC. OpenAI Codex. Working argument on [PA174i §1](path174i.md), [SP174i §§1–3](space174i.md), [PH174i §§1–3](phase174i.md) and [MS174i](mask174i.md). Independent check outstanding. Take the four-coordinate limits of PH, **volume first**. No assumption of a unique state.

## 1. A bound simultaneous in the spatial coefficients

At integer $R\ge1$ write the pair as $f_R(t,x)$ at spatial center $x$. Choose finitely many centers $x_i$ separated by at least $64R$ in maximum norm. Put $F(t)=\sum_i z_i f_R(t,x_i)$ with scalar coefficients and $|z|^2=\sum_i|z_i|^2$. For almost every time component $\omega$, simultaneously for all these choices and $0<t\le R$,
$$
                c |z|^2\,t/R
                   \le E_\omega |F(t)-F(0)|^2
                   \le C |z|^2\,t/R.                                         \tag{1}
$$
Work with real coefficients. Real and imaginary parts give the complex case. Constants do not depend on the number of centers. The corresponding assertion for the full law follows by averaging. We first work at rational data including centers, with a slightly smaller separation threshold $60R$. Bounded observations, path continuity and density give the simultaneous assertion. Throughout, take the cutoff limit for each **fixed finite** combination.

For the lower at $t=R$ repeat MS §3 for each center with the same future multiplier $M$. At the cutoff let $B_{\nu,i}$ be its two combined scores from PH (5). For distinct centers the entire spatial supports including score stencils and touched faces are disjoint. Thus $E M B_{\nu,i}B_{\nu,j}=0$ by integration by parts at $i$ since both $M$ and the score at $j$ are unchanged. Also the score at $i$ pairs to zero with the increments at $j$. Hence for $E M\to b>0$,
$$
 \begin{aligned}
  \limsup\sum_\nu E M\left|\sum_i z_i B_{\nu,i}\right|^2 &\le C b |z|^2,\\
  \liminf\sum_\nu E M \left(\sum_i z_i B_{\nu,i}\right)
                     (F_\nu(0)-F_\nu(\lfloor mR\rfloor/m)) &\ge c b |z|^2 .
 \end{aligned}
$$
The second line uses the per-center lower on $x_m$ in MS and the unshifted initial derivative. Cauchy and approximation of invariant events as in PH prove the conditional lower at $R$. Since the time-zero vectors are in the reflected space, the conditional squared increment is an integral of $2(1-e^{-tE})$ against a finite positive measure. Concavity proves the lower throughout (1).

## 2. A weighted one-step upper

At the lattice let $X_0,X_1$ be successive rows compared in temporal gauge. Take any gauge invariant row weight $0\le g\le1$. Write $F$ for the cutoff version rounded to lattice centers. Uniformly in $g$ we claim
$$
 E g(X_0)g(X_1)|F(1/m)-F(0)|^2
          \le (C/J)|z|^2 E g^2 + o(1/J).                                   \tag{2}
$$
Only the little-oh may depend on the fixed combination. To see this, linearize component $\nu$ with the polynomial in $y$
$$
      p_x(y)=\sum_i z_i\,\nabla F_\nu^{\rm rad}(Q_i(x))
                          \cdot(Q_i(y)-Q_i(x))
$$
where $F_\nu^{\rm rad}$ denotes the scalar radial function in PH. The coefficients are frozen at $x$. The second norm of the difference from the true increment is $O_z(1/J)$ by SP (2) in fourth norm and bounded second derivatives. The increment itself has second norm $O_z(1/\sqrt J)$. Consequently $-p_x(y)p_y(x)$ in expectation against $g(x)g(y)$ gives the squared increment to error $O_z(J^{-3/2})$.

Apply the frozen crossing calculation of [AV §1](planar174i.md) with polynomial $g(x)p_x(y)$. On the derivative terms use half the sum of the two squared norms, keeping the common multiplier $g(x)g(y)$. At every positive derivative order the different $i$ have disjoint tensor supports. In the first derivative of $\epsilon Q_i$ the inner words cost at most $C/J$ in squared norm **pointwise** by the loads of SP §2. The outer derivatives have expected squared norm $O(\epsilon^2 J^{7/10})$ by SP (4). Use twice the sum of squares. From SP §2 all higher terms together cost $O(\epsilon^4\sqrt J)$ for $\epsilon Q_i$ before division by $\epsilon^2$. More explicitly the bound on order $k\ge2$ in squared norm there is $C^k J^{k-2}\sqrt J$ and the Gram weight is $\epsilon^{2k}/k!$. After the division the two errors are $o(1/J)$. The gradients in the frozen coefficients are bounded. Thus only $C|z|^2 E g(X_0)g(X_1)/J$ remains to leading order, proving (2). Approximate any measurable $g$ by bounded continuous cylinder weights in row second norm at this cutoff, using the crossing formula first on tori then in the infinite-volume law. For gauge invariant weights one may Haar average each finite approximation. No gradient of the weight is used.

## 3. Propagate the weight before using the one-step cost

Use the raw row Markov operator $P$ of PA §1. It is self-adjoint with spectrum in $[0,1]$. Positivity follows for invariant cylinder functions from the one-crossing Gram with degree zero, then by density. Noninvariant functions reduce to their row gauge averages by separate vertex invariance on the two raw rows. Row functions used below are gauge invariant, so (2) applies equally in raw coordinates.

Fix a continuum future test $0\le M\le1$ with a strict time buffer, continuous in finitely many readings. At the lattice put an additional $L=\lceil a m\rceil$ steps between its origin and the observation, $a>0$. Its prediction at the observation row is $g=P^L G$ where $G$ is the conditional expectation of the unshifted test given its row of origin. Use the Markov property with the intervening rails. Then
$$
           E g^2\le E M^2,\qquad
           E|g(X_1)-g(X_0)|^2
             \le 2\sup_{0\le u\le1}(1-u)u^{2L}\le C/L .
$$
Here and below a cutoff test uses the rounded positions. For $h=\lfloor mt\rfloor$ sandwich the increment between this test placed $L$ steps after $h$ and its mirror $L$ steps before zero. Conditional on the central path the expected product of the tests is $g(X_0)g(X_h)$ by PA and reflection.

Write $g_j=g(X_j)$, $F_j=F(j/m)$ and $N_z=\sum |z_i|$. Since $g_0g_h\le(g_0^2+g_h^2)/2$, we apply $|F_j|\le N_z$ and the squared triangle estimate at each endpoint and average to obtain
$$
 \begin{aligned}
 E g_0g_h|F_h-F_0|^2
 &\le 2 E|g_hF_h-g_0 F_0|^2+2N_z^2 E|g_h-g_0|^2\\
 &\le 2h E|g_1 F_1-g_0 F_0|^2 + C N_z^2 h/L .
 \end{aligned}
$$
The last step is $1-u^h\le h(1-u)$ for $P$. To retain the product weight at one step, split off $\min(g_0,g_1)$ in $g_1F_1-g_0F_0$. Its square is at most $g_0g_1$, and the remainder has norm at most $N_z|g_1-g_0|$. Thus (2) gives
$$
 E g_0g_h|F_h-F_0|^2
      \le C(h/J)|z|^2 E M^2+C N_z^2 h/L+o(1).                               \tag{3}
$$

For $D\in\mathcal I$ choose $M$ approximating $\mathbf1_D$ within $\delta$ in the raw second norm by PH §2. Take the cutoff limit in the sandwiched expression at fixed $a,M$. The two remote tests both approximate $\mathbf1_D$ within $\delta$, uniformly in $a$, since the indicator is shift invariant and fixed by reflection by PH §3. Their product has first-norm error at most $2\delta$. Thus (3) bounds the continuum increment weighted by $\mathbf1_D$ with extra costs $C N_z^2(t/a+\delta)$ and $E M^2\le \Pr(D)+2\delta$ in the limit. Send $a$ to infinity and $\delta$ to zero. Disintegrate to get the upper in (1). This does not assume a rate of approach to an ergodic component.

## 4. Band dimension and momentum

Let $v_x$ be the pair of time-zero vectors on the direct sum of two copies of the reconstructed space and use its diagonal time generator. In almost every time component $\|v_x\|^2=1$. There exist absolute $0<A<B$ and $\gamma>0$ such that, with $P_R=\mathbf1_{[A/R,B/R]}(H)$,
$$
          \|P_R v_x\|^2\ge\gamma,\qquad
          \left\|\sum_i z_i P_R v_{x_i}\right\|^2\le C_A |z|^2 .               \tag{4}
$$
Indeed half the single-site increment at lag $R$ is at least $c/2$ by (1). Below $A/R$ its contribution is at most $A$ and above $B/R$ at most $C/(2B(1-e^{-1}))$ by (1) at $R/B$. Choose $A$ sufficiently small and $B$ sufficiently large. On the entire band the factor at lag $R$ is at least $1-e^{-A}$, proving the second bound by (1). For $n$ separated centers the Gram matrix in (4) therefore has trace at least $\gamma n$ and operator norm at most $C_A$. Its rank is at least $\gamma n/C_A$, giving dimension at least $\gamma n/(2C_A)$ for the spectral subspace on a single copy. In particular each such positive-energy band has infinite rank even in almost every time component. Moving all readings a fixed positive time into the future preserves rank on that band.

On the full law spatial translations are unitary by PH. They commute with the time spectral projections. Write $\lambda_R$ for the spatial spectral measure of $P_R v_0$, with convention $e^{i p\cdot x}$. Applying (4) at the grid $x=64R j$, $j\in\mathbb Z^3$, shows that the pushforward by $p\mapsto 64R p\bmod 2\pi$ is bounded by $C_A$ times normalized Lebesgue measure on the three-torus. Indeed (4) integrates each squared trigonometric polynomial against that pushforward and Parseval gives the comparison. Approximate the square root of any nonnegative continuous test uniformly. Restricting to individual fundamental boxes thus gives
$$
                         d\lambda_R(p)\le C'_A R^3\,d^3p .                  \tag{5}
$$
The same argument for the projection on $[A/R,\infty)$ uses the identical upper. The statement is about the spatial marginal on a positive-energy window.

By SP (2) in the limit the squared change of the original pair at displacement $y e_j$ is at most $C |y|/R$ for $|y|\le R/2$. Projection can only decrease it. Average $y$ uniformly from $0$ to $R/D$, $D\ge2$. The multiplier in the integral for that change is $2(1-\sin(p_j R/D)/(p_j R/D))$ after averaging, bounded below by one for $|p_j|\ge 2D/R$. Summing the three bounds gives at most $C/D$ mass outside $|p|_\infty\le 2D/R$. Equation (5) gives at most $C'_A(2d)^3$ inside $|p|_\infty\le d/R$. Thus for absolute $0<d<D'$ the joint spectral measure of the original pair gives mass at least $\gamma/2$ to
$$
             A/R\le E\le B/R,\qquad d/R\le |p|_\infty\le D'/R .              \tag{6}
$$
This shows nonzero momentum at arbitrarily small energy and rules out a spatially constant mode as the sole carrier. It gives no Lorentz dispersion relation. Neither the momentum assertion nor spatial stationarity has been established separately in a time component. There is no identification with the required continuum algebra, nor a conclusion at longer tunings.
