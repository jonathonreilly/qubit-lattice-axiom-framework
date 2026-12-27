# FC215. A finite shift and redraw, and a failed contraction of the wall labels

27 December 2026 UTC. Keep the stationary isotropic four-dimensional Wilson SU(2) law, grid and bins of [SR215](sparse215.md). Let $Y$ be the **finite** display of [PD215](pad215.md) with $j=1$, $M=3V$ and $b<1$. The positive lower below is still sought. One natural attempt to get it by repeating the posterior argument on the surviving labels fails even with arbitrary positive weights.

## 1. Only finite label events are needed

Let $L_0$ choose with equal probability between the following two operations on $Y$.

* Given the current window, sample a compatible stationary history under its conditional law. Read the same window shifted by $R$ or $-R$ with equal probability.
* Given the current window, sample $X_0$ conditionally, then independently fill a stationary history through that row and take its window.

The first joint law is reversible by stationarity and averaging directions, the second by the common row. Let $\lambda_0$ and $\lambda$ be the infima of the centered unit Rayleigh quotients of $I-L_0$ and $I-P^R$. Set $K=1/(1-\theta)$ with PD215's $\theta$. Then
$$
 \boxed{\qquad
  \frac{2\lambda_0}{K+(1+\sqrt{2K})^2+2K\lambda_0}
            \le \lambda\le8\lambda_0 .\qquad}                     \tag{1}
$$

For a centered unit window function $G$ write $D=E\operatorname{Var}(G\mid X_0)$, $S=E|G-G'|^2/2$ with $G'$ on the next window of the same trajectory. Its energy is $(D+S)/2$. Set $u(X_0)=E[G\mid X_0]$. As in SR215 §6,
$$
  \lambda(1-D)\le E|u(X_0)-u(X_R)|^2/2
                \le(\sqrt{2D}+\sqrt S)^2\le 3(D+S).
$$
Use $\lambda\le1$ for the upper in (1). For the other direction take any centered row unit $f$ of energy $d_f$ under $I-P^R$ and $G=E[f(X_0)\mid Y]$. By PD215's variance estimate $E|G-f(X_0)|^2\le Kd_f$, so $D\le Kd_f$, $\|G\|^2\ge1-Kd_f$. By stationarity the same error controls $G'-f(X_R)$. The triangle inequality gives $S\le (1+\sqrt{2K})^2d_f$. The shifted windows have different conditioning information, so the sharper common projection inequality of SR215 §6 need not apply. Taking the infimum proves (1).

For $R=m$, $\alpha=1/m$ and the whole-row padding in PD215, $K=1+O(m^{-2})$ uniformly in the spatial side. It suffices and is necessary to bound the one-step escape flow of $L_0$ below by a uniform multiple of mass on every nonempty event of mass at most half, by [FL215 §3](flags215.md). A sign read deterministically at every grid time with energy $L^{-2}$ in physical units fails this test for either rare or balanced occupancy. The two operations use the true conditional weights, including on very small events. The finite alphabet with this time padding gives no uniform numerical precision guarantee.


### A smaller finite test with a single shared row

One can dispense with the random shift in (1). Let $J$ reverse the padded window about $R/2$, inverting temporal links, and take the unordered reading $Z=\{Y,JY\}$. Generate two **independent** such readings conditional on one shared $X_0$ drawn from $\mu$. Let $\lambda_+$ be the centered Rayleigh gap of this pair. Then
$$
                      \lambda/2\le\lambda_+\le K\lambda .           \tag{1a}
$$
For a centered row unit $f$, reversal gives
$E[f(X_0)\mid Z]=E[(f(X_0)+f(X_R))/2\mid Y]$.
The right member is already reversal invariant. Its squared norm subtracted from one is
$$
    d_f/2+E\operatorname{Var}((f(X_0)+f(X_R))/2\mid Y).
$$
By PD215 the last term is at most $(1+\theta) E\operatorname{Var}(f(X_0)\mid Y)/2\le (1+\theta)K d_f/2$. This bounds the loss between $d_f/2$ and $K d_f$. The common-row pair operator is the product of conditional expectation and its adjoint, so its centered norm equals the squared centered norm of the row-to-record conditional expectation. Taking infima proves (1a). No Markov claim on a sequence of unordered readings enters.

For an event $C$ let $u_C(x)=\Pr(Z\in C\mid X_0=x)$ and $p_C=E u_C$. The precise remaining target is
$$
 \inf_{0<p_C\le1/2}\frac{E[u_C(1-u_C)]}{p_C}\ \ge\ c_*>0            \tag{1b}
$$
with common $c_*$ in the iterated spatial then cutoff limit. The cut proof of FL215 gives $\lambda\ge c_*^2/(2K)$ under this hypothesis. Conversely $\lambda>0$ gives the cut ratio at least $\lambda/4$. The finite display identifies no vacuum by itself.

## 2. A uniform-influence argument fails on the actual displayed law

Let $c_{uv}$ be the worst conditional total variation distance between the laws of one wall label at link $u$, when the remaining window labels are fixed and only label $v$ is changed. All positive-volume bin arrays have positive probability by the finite-passage Wilson density. For $\beta$ sufficiently large, $d$ as in SR215, the matrix on the labels has
$$
       \inf_{w_i>0}\max_u\sum_{v\ne u}c_{uv}w_v/w_u
                    \ \ge\ 3(1-Ce^{-c'\beta}).                   \tag{2}
$$
Here $c',C>0$ are absolute. The displayed variable at a link is its bin index. The matrix in (2) is for the **unconditioned law of these indices**. The small matrix in SR215 (5) is for the residual continuous positions **after** specifying all those indices.

Choose a unit spatial square on grid time zero inside a second grid hyperplane normal to the third spatial coordinate. Its four links are in both planes, so every incident plaquette of each sits entirely in at least one of those planes. All the other links of those faces are displayed, including the temporal neighbors on both sides since $k\ge1$. Fix different links $u,v$ of the square. Only one of the six incident plaquettes of $u$ contains $v$. Put the other labels in bins within $2d$ of identity, and compare the bin at $v$ near identity with one within $2d$ of a fixed pure imaginary unit quaternion $i$. Such bins exist by covering and positive mass of the radius-$d$ caps.

Given all other true links, the law at $u$ has density proportional to $\exp(\beta z\cdot U_u)$ against Haar. Its staple vector $z$ differs by at most $36d$ from respectively $6\mathbf1$ and $5\mathbf1\pm i$, by telescoping the three factors of each staple. This applies before integrating out any undisplayed values. The two limiting unit directions have angle $\arctan(1/5)$ and the vector norms stay above four. Choose disjoint caps around the directions with radius one quarter that angle. In each experiment the wrong side of its cap has probability at most $Ce^{-c'\beta}$ by lower-bounding the normalizer on the cap of half radius and comparing the exponents, for sufficiently small $d$. This bound is uniform under the conditional mixtures. The union of all bins meeting the first cap misses the second. Hence all twelve off-diagonal influences on this four-link set are at least $1-Ce^{-c'\beta}$. Take the index of least weight on that set to prove (2).

The obstruction is to this sufficient criterion, **not** to mixing of the physical transfer. For instance a function of a single raw link with mean zero can be almost determined by the other wall links but has exactly zero nonzero-lag autocorrelation. The latter follows by integrating a vertex gauge acting at just one time. For the former take the first real quaternion coordinate and predict by the corresponding coordinate of one three-link staple using bin representatives. Its squared error is bounded by $4E(1-F_p)+18d^2=O(1/\beta+d^2)$ by the chord triangle inequality and [TM138 (1)](tails138.md) at $1/4$, while the raw variance is $1/4$ by gauge invariance. Replacing the target by the coordinate of its own bin representative adds $O(d^2)$ in the squared-error bound up to constants. Thus high one-site predictability holds even without worst-case pins. A proof of (1)'s needed loss must use more than that local test.

**Decision.** Retire the second application of single-label Dobrushin contraction. Attack simultaneous changes of gauge-invariant data across a shared grid plane under the common-row pair in (1b). [Finite checks](cuts215.py) verify the algebra and the local obstruction. The lower on $\lambda_0$, matching, and physical gap remain open.

