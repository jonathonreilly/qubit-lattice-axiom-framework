# RT53. Explicit cap rates and global covariance directions

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, read53c. Same-family elaboration of [HC53](hostile53.md) by hostile53 and [OS53](outside53.md) by outside53, using the orbit conditioning suggested by read53a. [Starting handoff](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/29b3d43015b5cd771f594332a80aa457aef812df) and [search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md). No independent or formal check.

Use [CR52 §1](critic52.md), stationary time first, four-dimensional isotropic pure Wilson SU(2), probability Haar, half trace, true raw Perron normalization, projection onto all vertex-gauge invariants alone, even spatial side $n\ge4$, $N=3n^3$, $\beta\ge1$, $\tau=0$, either parity $j\ge3$. Keep the tilted private sum $W=\sqrt\beta(X+\widehat X)$ and $V=W_1$ of HC53. All information comparisons below use its redrawn target and fresh observation. Constants are uniform in period and volume.

## 1. Whole-slice price

For $0<\epsilon<1$, let $r=\epsilon/84$, $d=r/5$, $0<c<d^2/4$. In the two-slice experiment of HC53,
$$
 J\le \left(1+\frac2{3-\epsilon}+\frac2{1-\epsilon}\right)\mathcal L+
 C_{\epsilon,c}\left[N e^{-c\beta}
 +\min\left\{c_j,\ \sqrt{N(e^{c_j}-1)}e^{-c\beta}\right\}\right].       \tag{1}
$$
When the entire private slice is revealed, omit $2/(1-\epsilon)$ and the minimum. The coefficient and rate are sufficient bounds. Even the full-slice estimate leaves the prediction from $V$ and the temporal neighbors unpaid.

**The increment.** Let $\gamma$ be standard normal in $4N$ coordinates. For a signed $L^2(\gamma)$ test $h$, apply Cauchy to $G(W,y)h(V-W)$ and $H(V,y)$ in [HC53 §2](hostile53.md). Under the reference law the increment is independent of $(W,y)$. By [CR52 (3)](critic52.md) the resulting upper on $|E_R h(V-W)|$ is $e^{c_j/2}\|h\|_2$. Thus the increment density against $\gamma$ has squared norm at most $e^{c_j}$ and squared distance from one at most $e^{c_j}-1$. Only $(W,V)$ is needed after redrawing. For the count $M$ of links where $|V_e-W_e|>d\sqrt\beta$, center the count at its reference mean. Under $\gamma$ it is binomial, with success probability $p=(1+d^2\beta/2)e^{-d^2\beta/2}$ by radial integration. Hence
$$
 E_R M\le Np+\sqrt{(e^{c_j}-1)Np(1-p)}.
$$
Also [HC53 (3)](hostile53.md) with $f=d^2\beta M/8$ and Jensen give
$$
 (d^2\beta/8)E_R M\le c_j/2+(N/2)p(e^{d^2\beta/4}-1).
$$
These two bounds pay $\beta E_R M$ at the price in (1).

**The actual slice.** The incident moment $E e^{\beta D_e}\le C\beta^9$ of the [PO52 addendum](postsharp52.md) applies to both parities. Here $D_e$ sums six incident plaquette deficits. For unit quaternions, $|1-P|^2=2(1-\mathrm{Re}\,P)$. With the seam away from $X$, the same identity relates $|X_{1,e}-X_e|^2$ to its temporal deficit, and likewise on the preceding edge. Given the integer slices the original noise $G^V$ is standard by [LB51 §2](labels51.md). For any $0<\lambda<1/4$,
$$
 E_R e^{\lambda\beta |V_e/\sqrt\beta-2X_e|^2}
 \le E_R e^{4\lambda\beta D_e} E e^{2\lambda|G^V_e|^2}
 \le C_\lambda\beta^9 .                                                \tag{2}
$$
Consequently the three actual tests of HC53 §2 with threshold $d$ cost $O_{\epsilon,c}(N e^{-c\beta})$ even after multiplication by $\beta$. In these estimates strict slack in $c$ absorbs powers of $\beta$.

**Geometry.** Write $u_e=V_e/|V_e|$ on passing links. The actual tests imply $|u_e-X_e|\le d$ by the triangle inequality through $V_e/(2\sqrt\beta)$. Then $|X_{-1,e}-u_e|\le2d$, $||V_e|/\sqrt\beta-2|\le d$ and $|1-u_p|\le5d$ when the tests pass around the face. The increment test also gives $|\widehat X_e-u_e|\le3d$. This is inside the radius-$r$ geodesic cap since $3d<2r/\pi$. The expected frozen count in HC53 §3 therefore has its asserted bound at this $c$.

In Euclidean normal coordinates a single factor is $x(t)=u\exp(y+tv)$, with imaginary quaternions $y,v$. Then $|x'|\le |v|$, $|x''|\le |v|^2$, also for the inverse. Indeed the exponential derivative of order $k=1,2$ is $k!$ times the integral of
$e^{s_0 y}v e^{s_1 y}\cdots v e^{s_k y}$ over $s_i\ge0$, $\sum s_i=1$ at $t=0$, with simplex volume $1/k!$. Expand the exponentials and integrate monomials to obtain the series derivative, and use unit norm. For the product $P$ of four oriented factors,
$$
 |P''|\le4\sum_{i=1}^4|v_i|^2,\qquad
 -\mathrm{Re}\,P''=|P'|^2+\langle P-1,P''\rangle
 \ge-20r\sum_{i=1}^4|v_i|^2 .
$$
Here $|1-P|\le5r$ throughout the permitted caps of a face meeting a free link. Frozen entries have $v_i=0$. The four faces per spatial link thus cost at most $80r$ in curvature units of $\beta$. The Hessian of $-u\cdot x=-\cos|y|$ is at least $\cos r$ times identity. The two fields in [HC53 (2)](hostile53.md) consequently give lower bounds $(3-r)\cos r-r$ and $(2-r)\cos r-1$ respectively. The latter uses only unit norm of the private Perron neighbor. Subtract $80r$ and use $\cos r\ge1-r^2/2$ to obtain $3-\epsilon,1-\epsilon$. The negative log Jacobian is convex. The conditional log Sobolev inequality and the exact frozen-value information cost in HC53 §3 now give (1).

**Gaussian control.** In [HC53 §4](hostile53.md), for $0<x<1$, concavity of $\log(1+t)$ and $v_R\ge 2x/(1-x)$ give
$$
 \frac{J}{\mathcal L}\le\max\{1,v_*(2+1/v_R)\}
 \le\frac{1+3x}{1+x+x^2}\le\frac{2\sqrt7-1}3 .
$$
The final constant follows by maximizing the rational function. Thus [DS52 §6](discrimination52.md) supplies summable domination for $jJ$ at each fixed box and positive period. This is consistent with the limiting ratio $J/\mathcal L=4/3$ and $J/I\to0$ even on a single massive mode.

## 2. Four global directions per weakly observed star

Use [OS53 §§1–3](outside53.md), $Z_s=sW+B_s^{\rm noise}$ independent of the original expansion given $W$, $C=\operatorname{Cov}(W\mid Z_s=z)$ and $r_v=\sqrt\beta|z_v|$ on the six-link stars of a single vertex parity. For any fixed $0<c_*<1/576$ and every star,
$$
               R\{|W_v|^2<11\beta\}\le C_*e^{-c_*\beta}.              \tag{3}
$$
This implies OS53 (6) for either parity of the period. Indeed by (2) every one of the six errors $|V_e/\sqrt\beta-2X_e|$ is at most $1/12$ except at the stated price. On the small-norm event $2X_v\cdot\widehat X_v<-1$ because each input has squared norm six. Thus $V_v\cdot\widehat X_v/\sqrt\beta<-1+6/12=-1/2$. Given $V$ and actual slices, the private density is proportional to $h_0(\widehat x)e^{\sqrt\beta V\cdot\widehat x}$. As in OS53 the central flip at the vertex preserves product Haar and $h_0$ and reverses these six links. The density on the last event is at most $e^{-\beta}$ times its flipped value, proving (3).

Let $n,\beta\to\infty$ and at each deterministic precision take
$$
 1\le u=\beta s\le\min\{(\log n)/96,c_*\beta/24\},\qquad
 b=n^{-1/9},\qquad B=\{v:r_v\le b\}.
$$
Uniformly in that choice, with probability tending to one, $B$ satisfies [OS53 (3)](outside53.md) at $\delta=n^{-1/30}$ and the full $C$ has at least
$$
             4\left\lfloor c_1 n^{5/24}/(\log n)^{12}\right\rfloor
             \quad\text{eigenvalues at least }4\beta/9                 \tag{4}
$$
for a fixed $c_1>0$. The lower subspace can be supported on $B$. This is a statement at each chosen precision, without a simultaneous assertion over a continuum.

Indeed, conditional on $W$, the small-ball indicators are independent with probabilities between $p_-=c_2b^{24}u^{-12}e^{-12u}$ and $p_+=C_2 b^{24}u^{-12}$ by the normal density bounds in OS53. Conditional variance gives $|B|\ge n^3 p_-/4$ with high probability, since $n^3p_-\gtrsim n^{5/24}/(\log n)^{12}$. The expected fourth-power sum is $O(n^3 b^{28})=O(n^{-1/9})$, proving admissibility. By (3), the expected sum on $B$ of posterior probabilities of the small-norm event is at most $C_*n^3p_+ e^{-c_*\beta}=o(n^3p_-)$. With high probability all but $o(n^3p_-)$ stars in $B$ thus have posterior probability at most $1/44$ of that event. Each such good star has $E[|W_v|^2\mid z]\ge (43/4)\beta$.

To pass from stars to the full matrix, condition on the orbit under parity rotations as in OS53 §2. On a fixed orbit the uniform star law is $A_v g$ for $g$ uniform on the unit quaternions, where $A_v$ acts by $g w_e$ for outgoing links and $w_e\bar g$ for incoming links of a representative $w$. This is real linear with $A_v^\top A_v=|w_v|^2 I_4$. Its covariance is $Q_v=A_v A_v^\top/4$. The conditional posterior rotations are independent across stars, with each density proportional to $e^{z_v\cdot A_vg}$. On $B$ each such normalized density is at least $\xi=e^{-2\sqrt{24}\,b}$ against Haar. Minimizing squared error over constant predictors gives conditional covariance at least $\xi Q_v$. Total covariance, including the positive semidefinite covariance of conditional means, yields
$$
 C\succeq \xi\,\operatorname{diag}_{v\in B}\overline Q_v ,
 \qquad \overline Q_v=E[Q_v\mid z],
$$
with zeros off $B$. For a good star, $t_v=\operatorname{Tr}\overline Q_v\ge(43/4)\beta$. Every $Q_v$ commutes with the orthogonal star action $R_v(g)$ of a unit quaternion, by invariance of the uniform orbit law. This persists for the average even though the orbit weights depend on $z$. For a unit top eigenvector $h$, the four images $R_v(g)h$ with $g=1,i,j,k$ are orthonormal by the same scaled isometry applied to $h$. They have the same eigenvalue, at least $t_v/24$ by the trace. For sufficiently large $n$, $\xi(43/4)/24>4/9$. The direct sum of these four-dimensional subspaces and the min-max principle prove (4). Large diagonal blocks alone would be insufficient, as perfectly copied scalar signs have covariance of rank one.

More generally take $0<q<12$. Replace $11$ in (3) by $12-q$, the link threshold $1/12$ by $q/12$ and $c_*$ by any number in $(0,q^2/576)$. The flip costs $e^{-q\beta}$, which suffices in that range. At the resulting precisions any fixed coefficient below $(12-q)/24$ is possible in (4) in place of $4/9$, by taking the posterior probability tolerance sufficiently small in place of $1/44$.

## 3. A larger eigenvalue threshold at early precisions

Fix $0<q<24$ and $0<c_*<q/96$. At the precisions
$$
 1\le u\le\min\{(\log n)/96,\ c_*\beta/24,\ \log(j\beta)/24\},
$$
(4) holds with any fixed positive coefficient below $1-q/24$ in place of $4/9$. This uses a bound on the expected number of star failures on the entire slice.

First, $c_j\le\delta_j\le h_1/(j-1)$ by [CR52 §1](critic52.md), since the nonnegative drops decrease. We have $h_1\le C N\log(2+\beta)$. Indeed use the raw transfer of [LB51 §2](labels51.md) omitting its common scalar. Its trace is at most $e^{2\beta N}$ by the diagonal, with $N$ spatial faces and $N$ temporal crossings. Positivity and trace finiteness follow directly by the tensor expansion of each crossing exponential, with the spatial factors multiplying the features. Projection can only decrease the trace. For a lower bound on the actual Perron top use the normalized indicator of the set of slices where every link lies within angle $\beta^{-1/2}$ of the identity. Its Haar mass is at least $(c_0\beta^{-3/2})^N$ by polar integration. Throughout the square of that set the kernel is at least $e^{2\beta N-C N}$ by telescoping each face and crossing. Multiply by the mass for the Rayleigh bound and divide the trace by this lower bound to obtain the claim.

Now $24-|W_v|^2/\beta=\sum_{e\in v}|X_e-\widehat X_e|^2$. A deficit greater than $q$ forces either the actual displacement error in (2) or the increment error $|V_e-W_e|/\sqrt\beta$ to exceed $\sqrt{q/24}$ on some link of the star. Use §1's count argument with this threshold. Summing on one parity,
$$
 \sum_v R\{|W_v|^2<(24-q)\beta\}
 \le C_{q,c_*}\left[N e^{-c_*\beta}+c_j/\beta\right]
 \le C'_{q,c_*}N\left[e^{-c_*\beta}+\frac{\log(2+\beta)}{j\beta}\right].
$$
As in §2 multiply by $p_+$ to bound the sum of posterior probabilities on $B$ in expectation. The loss $p_+/p_-\le C e^{12u}$ is at most $C e^{c_*\beta/2}$ for the first term and at most $C\sqrt{j\beta}$ for the second. The expectation is therefore $o(n^3p_-)$. Taking any sufficiently small fixed posterior probability tolerance, the same covariance argument proves the claim. If $c_j=o(\beta n^{23/8})$, the last precision ceiling may also be omitted, by using the middle bound and $e^{12u}\le n^{1/8}$ on its second term.

**Scope.** The rate in (1) need not pay the normalized $O((t/a)^4 e^{-c\beta})$ cost of HC53 on general logarithmic schedules. Large eigenvalues in (4) can coexist with the cancellation in OS53 (4). The remaining obligations concern total information after temporal conditioning and the covariance along the actual prediction difference on the undeleted set. No uniform physical contraction after arbitrary waits, vacuum simplicity or continuum identification follows. [Finite diagnostics](rate53.py) test the inequalities and adverse substitutions without simulating Wilson fields.
