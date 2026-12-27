# WF230. A fluctuation floor at the slow Wilson update itself

27 December 2026 UTC. Working argument on [WD229 §1](ward229.md)'s isotropic pure SU(2) Wilson boxes or tori, including its band, gauge, window, growth and interior assumptions. Write $m$ for inverse spacing, $\beta\asymp\log m$, $t=A_0/m^2$. Use the unit round metric, probability Haar, density proportional to $e^{-\beta V}$ with $V=\sum_p(1-\operatorname{Tr}U_p/2)$. Keep [CF229](common229.md)'s $X=\sum_i q_i^2\|g_i\|^2$ and $F=\sum_i q_i^2 E(6-s_i)|g_i|^2$, where $g_i=h_i f$. For any sequence with $X\ge cD(f)>0$ for some fixed $c$,
$$
                  \liminf \beta F/X\ \ge\
              2+4(1-\sqrt{3/5})>2.90 .                            \tag{1}
$$
If the unscaled backgrounds of §1 are almost surely flat in every finite-ratio subsequential limit, the lower is **3**. Neither assertion assumes a face tail for the update-weighted law. Both describe necessary costs, not a coercive estimate for the signed form.

## 1. What is stationary when sampled at an update?

It suffices to follow a subsequence with $\beta F/X\to L<\infty$. Write $a_i=q_i b_i/\sqrt{\max(3,s_i)}$ as in WD229, in the left Lie algebra frame. Then
$$
       A=\sum_i E|a_i|^2=X/6+o(X),\qquad G=o(X).
$$
Indeed $F=o(D)$, so WD229 (1),(3) apply and the energy missing from $b_i$ is $o(D)$. Changing the denominator squared to six costs $O(F)$ by projection at link $i$.

Sample the root $i=(x,\nu)$ and its field with measure $|a_i|^2\,d\mu/A$ summed over $i$, retaining the direction $\nu$ and translating $x$ to zero. All fixed neighborhoods fit for sufficiently late terms. These rooted laws are asymptotically invariant in total variation on each fixed neighborhood under every fixed translation of the field, keeping $\nu$. Indeed the sum of squared differences of the norms of the coefficients and their translates by $v$ is at most $|v|_1^2 G$ by telescoping transported differences. Apply Cauchy to the difference of the squared norms. On boxes use the zero extension and any common extension of the field. This argument concerns the rooted field and direction, without marking a coefficient as an extra random variable.

There is also local invariance under a single update. For any prescribed free link $j(i)$ at a fixed offset and orientation relative to the root,
$$
                     \sum_i\|h_{j(i)}a_i\|^2=o(X).                \tag{2}
$$
To prove this, for fixed large integer $d$ transport $a_{i'}$ at a parallel translate at distance at least $d$ from $j(i)$ back to the root along a bounded path avoiding $j(i)$. The translate and path are fixed relative to $i$, and can depend on its orientation and $d$. The lattice with one edge removed is connected. The error in summed squared norm is $O_d(G)$. Since the transport does not read $j(i)$, the remaining cost is bounded by $C(t+\Delta_d)D$ using [PC227 (1)](alternate227.md) and the distant coefficient projection in [CT230 (4)](charge230.md). First pass to the sequence limit, then let $d\to\infty$. In (2) only roots in the deterministic window support need be used. In particular one may replace the root weight by $|P_{j(i)}a_i|^2/A$ in any uniformly bounded test with $o(1)$ error by Cauchy, even when $j(i)$ is a cofacial link.

Under this sampling the six incident faces tend to identity. In fact, with $d_i=s_i-\operatorname{Re}(U_i\overline{S_i})$ in quaternion coordinates, the exact identity is
$$
      \sum_{p\ni i}|1-U_p|^2=2(6-s_i+d_i).
$$
The rooted mean of $\beta(6-s_i)$ is bounded by $\beta F/(3A)$. The conditional mean of $\beta d_i$ is uniformly bounded and tends to $3/2$ in rooted mean. The weight omits $U_i$, and $s_i\to6$ in probability. For tilt $k=\beta s_i$ the relevant variable is $k(1-\cos\theta)$. Scale $\theta$ by $\sqrt k$ in the radial density $\sin^2\theta\,e^{k(\cos\theta-1)}$. The Gaussian bound in CT230 §1 gives the limit of this mean as half the three-dimensional Gaussian second moment, with bounded means also for bounded $k$.

Take a joint subsequential weak limit of the unscaled local fields, the root direction and, on all fixed sets, the variables
$$
       Y_p=\sqrt\beta\,\operatorname{Im}U_p\quad(p\text{ containing direction }\nu),
       \qquad Z_j=\sqrt\beta\,\nabla_j V \quad(j\text{ any link}).
$$
Use faces oriented with $\nu$ first. Tightness for $Y$ follows from the preceding bound and translation. For each $Z_j$ use (2) on bounded truncations of its squared norm. Under the replacement weight integrate $j$ exactly. Its conditional second moment is uniformly bounded since $\beta s_j^2\sin^2\theta\le12\beta d_j$. Thus the limiting variables have finite second moments, without a prelimit uniform integrability claim. Use a diagonal subsequence over the countable list. Denote expectations in the limit by $\mathbb E$.

By translation the two incident faces in each plane contribute equally in the limit, and
$$
             \mathbb E\sum_{\mu\ne\nu}|Y_{\nu\mu}(0)|^2
                   \le L+3/2 .                                    \tag{3}
$$
For precision, first truncate the sum over all six incident squared imaginary parts after scaling at any fixed bound. Restricting to $s_i\ge6-\epsilon$ costs $o(1)$ for this bounded test. On this region the rooted contribution from $\beta(6-s_i)$ is at most $\beta F/[(6-\epsilon)A]$ by conditional projection, and $\beta d_i$ contributes at most $3/2+o(1)$. Use $|\operatorname{Im}U_p|^2\le |1-U_p|^2$, then remove the truncation and let $\epsilon\downarrow0$. The factor of two cancels.

In the limiting unscaled field every $\nu$-face is identity by translation, and every force vanishes by tightness of $Z$. There is almost surely a common invariant unit color under all based loop transports. For any finite list of loops, transport $a_i$ around each. The squared errors summed over roots are $O_{\rm list}(G)$. Thus the minimum over unit colors of the sum of squared loop errors tends to zero in rooted mean by testing $a_i/|a_i|$ wherever nonzero. This minimum is continuous in the finitely many links. Exhaust the loops and use nested compact sets of minimizing colors with zero error. Transport the color from zero to each vertex, independently of path by the loop assertion. After vertex rotations the common color is fixed and all links lie in its stabilizer circle. Set the $\nu$-links to identity by further rotations in that circle. The remaining three-dimensional background is constant along $\nu$ by the identity faces. This gauge choice is needed only for a pointwise finite-matrix comparison below.

## 2. The lower covariance forced by the action

Condition in the limit on the entire unscaled field and $\nu$. For any finite lists take $Z$ on the chosen links, $Y$ on the chosen faces. Write $B$ for the principal action Hessian of $V$ and $C$ for the derivative of the imaginary plaquette components with respect to the chosen link velocities, evaluated on the background. Then
$$
                 \mathbb E[ZZ^t\mid U,\nu]=B,\qquad
                 \mathbb E[YZ^t\mid U,\nu]=C.                    \tag{4}
$$
These are second moments. To see this, take a smooth cylinder multiplier in the unscaled field and a smooth compactly supported test $\phi(Z,Y)$ of the finite list. For one selected component $l$ at $j$ replace the root weight by the one omitting $j$ from (2). Integrate the invariant derivative on link $j$ against the actual Wilson density divided in this calculation by the factor $\sqrt\beta$ on the derivative. Its logarithmic drift gives the test times $Z_l$ on the left. On the right differentiation of the multiplier costs $O(\beta^{-1/2})$. The derivatives on $\phi$ give $B_{\cdot l}\cdot\partial_Z\phi+C_{\cdot l}\cdot\partial_Y\phi$ times the multiplier. In invariant frames the first derivative matrix of the force differs from the Hessian by connection terms bounded by a constant times the force at that link, vanishing in the limit. All terms are bounded before passing to the limit, using compact test support and the fixed number of links. Restore the original weight by (2). The arbitrary cylinder multiplier yields the conditional identity by density. Taking coordinate tests with expanding smooth cutoffs gives (4) by the finite limiting second moments and bounded first derivatives of these cutoff tests. This does not differentiate a selected eigenfunction or assume a Gaussian conditional field.

In particular every finite principal block is nonnegative on the limiting background. Whenever $B$ is positive definite,
$$
                   \mathbb E[|Y|^2\mid U,\nu]\ge
                       \operatorname{Tr} C B^{-1} C^t              \tag{5}
$$
by subtracting $C B^{-1}Z$. The trace is unchanged by the vertex rotations in §1, since they rotate the left frames and the plaquette imaginary parts orthogonally at a stationary background. One can evaluate the right side separately at each background, without choosing differentiable gauges.

## 3. Counting the actual spatial Hessian directions

Use $\nu$ as a time coordinate for this calculation only. Let $W$ be a three-dimensional cube of $N^3$ bases and take all three positive spatial links at those bases, in each of $T$ consecutive time slices. Use zero velocities elsewhere. Choose all corresponding temporal faces on the $T+1$ intervening and end layers in (5). In the gauge above
$$
       B=\Delta_T\otimes I+I\otimes B_W,\qquad C^t C=\Delta_T\otimes I ,
$$
where $\Delta_T$ is the tridiagonal matrix with diagonal two and adjacent entries minus one, and $B_W$ is the spatial Wilson Hessian with every incident spatial square kept. Indeed the derivative of each temporal face at identity is the difference of the two spatial velocities in common left frames, and the Hessian on that face is its squared norm. The spatial field is stationary since the other faces give zero force. Nonnegativity in (4) for every $T$ gives $B_W\ge0$ by testing the first sine of eigenvalue $2-2\cos(\pi/(T+1))$ and letting $T$ grow. In particular the chosen $B$ is positive definite.

Divide (5) by $TN^3$, average, use translation invariance conditional on $\nu$ for the left side and send $T\to\infty$. The right side becomes the mean of $N^{-3}\operatorname{Tr} f(B_W)$, where
$$
 f(b)=\frac1\pi\int_0^\pi
     \frac{2-2\cos t}{b+2-2\cos t}\,dt=1-\sqrt{b/(b+4)}
      \qquad (b\ge0).
$$
This follows from the sine eigenvalues by Riemann sums bounded by one, and the tangent half-angle substitution, with $f(0)=1$. The left side tends to the left of (3) since the extra layer costs a factor $1+1/T$. The function $f$ is decreasing and convex by the integral.

Split $B_W$ into the common axis and its two real perpendicular colors. They are orthogonal invariant blocks by global rotations around the axis.

* On the axis the Hessian is the spatial squared curl with face multipliers $\cos\theta_p\le1$. Its trace after applying $f$ is therefore at least the corresponding flat trace by ordered eigenvalue comparison. Per spatial base the latter tends to $3/2$. Indeed switching flat zero extension to periodic spatial boundaries changes at most $O(N^2)$ rows, so the traces of this bounded monotone function differ by $O(N^2)$ by interlacing. At spatial frequency $p$, write $\lambda_a=2-2\cos p_a$. The squared curl symbol is $|w|^2 I-ww^*$ with $w_a=e^{ip_a}-1$, giving the eigenvalues $0,b,b$ with $b=\lambda_1+\lambda_2+\lambda_3$. In the limit the result is $1+2\int \lambda_4/(\lambda_1+\cdots+\lambda_4)=1+2/4$ by normalized uniform integration over four angles and permutation symmetry.
* On the perpendicular colors there are $6N^3$ real coordinates. At least $2(N-2)^3$ eigenvalues vanish for $N\ge3$. Vary the interior vertex gauges in those two colors. The velocities are supported in the chosen links and lie in these colors because all transports preserve them. They are independent since zero velocity would propagate a vertex value to the fixed zero exterior. Gauge invariance at stationarity gives zero on these directions, also seen by differentiating the constant action along the orbit. The trace in this block is at most $24N^3$, as each diagonal per color is the sum of four spatial face cosines. Set aside the indicated zero eigenvalues. Jensen on the remaining entries gives a lower per base tending to $2+4 f(6)$, uniformly in the background.

Average both bounds, then send $N\to\infty$ and combine with (3). The axis contribution cancels the $3/2$ in (3), proving (1). For a flat background every color has the flat trace by path gauge on the infinite lattice. This gives $L+3/2\ge 9/2$, as asserted. The auxiliary sizes $T,N$ were sent to infinity **after** the rooted local limit. Neither is a physical time or a substitute thermodynamic limit.

## 4. Costs that cannot be discarded

Equation (1) obstructs the tempting refinement $F=o(X/\beta)$ for a surviving core share. Even a flat unscaled limit has nonzero fluctuations on this scale. A separate implication of §§1–2 is that if the unscaled limit is nonflat, it must be a stationary spatial Abelian background with nonnegative Hessian, repeated exactly in the fourth direction. Under the input [CU230 (4)](curl230.md) such a background with all principal angles at most $\pi/3-\delta$ for any fixed $\delta>0$ is impossible. Indeed the circle fluxes are closed by the cube test, and their sine is coclosed by stationarity. Apply CU230 (4) with zero force and the $O(R^2)$ outer bound in growing balls to get zero differences. Nonzero constant flux contradicts [FL230 §2](flux230.md). This further exclusion is unnecessary for (1).

As a scale control take the exactly linearized flat Gaussian on a periodic four-cube of side $n$ with three colors, on the complement of the curl kernel and density proportional to $\exp(-\beta\|du\|^2/2)$. For one link the linear force is $d^*du$ there. Its covariance is $6I_3/\beta$, since its full covariance is $d^*d/\beta$ including the null space. The mean sum of incident squared curls times $\beta/2$ is $(9/2)(1-n^{-4})$ by translation and symmetry, since the curl rank is $9(n^4-1)$ and each face counts four times over all links. Subtracting $\beta/12$ times the squared force, exactly the removal of the six-face mean in the quadratic staple deficit, leaves $3-(9/2)n^{-4}$. This is a Gaussian local moment check, with no assertion that this is the rooted law or its spectrum. The massless and massive scalar controls in [PC227 §5](alternate227.md) distinguish the required physical loss. Tensoring a hidden light coordinate with a sector obeying a local fluctuation estimate on its Wilson directions leaves those tests unchanged.

**Decision.** Stop seeking a vanishing inverse-coupling coefficient in the small-deficit branch. Compute the matching signed terms in [CF229 (1)](common229.md), including coefficient variation, connection terms and mixed Hessian terms, against the local limit (4). Their separate errors can exceed the entire scale in (1) and [CT230 (5)](charge230.md). An order-$1/\beta$ positive contribution in just one term is insufficient. The scalar comparison still permits arbitrarily slow transfer and the rooted estimates do not control states outside the indicated low-band hypothesis. Neither PC227 (2), the uniform plain Perron transfer loss after waits, [GA30.5](activation30.md#limits-and-discrimination), a simple vacuum nor a nonzero total match is obtained.

**Checks and search.** [Finite tests](fluctuation230.py) check the time trace, gauge rank, flat deficit and a failed comparison omitting gauge zeros. Reviewed PC227, CF229, WD229, FL230, CU230 and CT230. Main de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PR searches on Wilson staple equipartition returned no matching result. A targeted search on Wilson Haar integration by parts, equipartition and the score covariance inequality supplied no premise used here. Same-lineage proof and critique only. No empirical input, independent verification or formal audit.
