# A short-time obstruction for the original ordinary dense suffix

21 December 2026 UTC. Working result at the [MP112 (1)](match112.md) **phase** calibration. The short-time exclusion in [RT139 §5](rate139.md) treats different projected scores at the **finite** crossing. Here the quantity ruled out is the actual $1/3000$ in [FP136 (2)](prefix136.md), in a restricted range of times. It is still open whether some longer fixed physical interval succeeds. No empirical or framework premise. Independent verification remains open.

## 1. Statement

Take the dyadic refinement, motion threshold $\delta$ and existence inputs of MP112, the size, local comparison and order inputs of FP136 §§1,4 including its vanishing initial cost, and [LC135 (4)](local135.md) on the remaining plaquette closings. In particular retain the growth restriction $\beta_m\log s=o(s^3)$ where used, or MP112 (3a) on its extra inputs. Write $M/m\to A>0$, $s/m\to D>0$, with $s$ even and $8\mid M$. Use the original four-dimensional pure isotropic Wilson SU(2) action, probability Haar, half trace, all time integrations, both spatial halves, gauge invariance and the true Perron normalization of each box. At finite cutoff assume
$$
                 3M/2\le 2^{-17}s .
$$
Write $C^\circ_{\rm rest}$ for the **mean** in FP136 (2). With all earlier values fixed as in that note, we obtain
$$
 \boxed{\quad D>22,\qquad 16e^{-5D/(24576 A)}+(61/100)^{8/A}<\delta
      \quad\Longrightarrow\quad
           \liminf_m C^\circ_{\rm rest}\ge 1/2550>1/3000 .\quad}     \tag{1}
$$
Consequently the [bounded signed suffix](signedwalk139.md) also fails its $1/5000$ test there, since $\mathcal U_A\ge(1-e^{-1})E[1\wedge\sum s_i]$ and the cap projection difference is $o(1)$. This is nonempty for every fixed $\delta>0$ allowed there. For instance with $D>22$ fixed, decrease the fixed positive $A$ until each summand is below $\delta/2$ and both aspect conditions hold. In particular the evidence from the first sparse links cannot extend at all physical times. Failure of this short-time estimate is compatible with a gap.

## 2. Keep both uses of the common flip

Suppose the liminf is smaller. Along a subsequence the right side has a fixed strict margin over the suffix. FP136 (1) adds $o(1)$ in mean for the initial segment, and LC135 (4) gives $o(1)$ summed approximation error on the suffix itself. Clipping the total is one-Lipschitz. Therefore on this subsequence eventually the complete ordinary hidden-flip cost $C_A$ of [NP137](project137.md) is at most $1/2550$. This step would fail if prefixes were redrawn or only each individual error vanished.

On the original spatial cube write $K=R^{M/2}$, $J=P_0K$, $Z=\operatorname{Tr}K^2$, $x=\|J\|_{\rm HS}=\sqrt{1+\theta(M)}$ and $u=\sqrt Z$. Here $P_0$ averages eight flat spatial flips, and $\theta(t)=\operatorname{Tr}P_0 R^t-1$. In this section use $\mathcal A$ for the joint density denoted by $A$ in NP137, and $H$ for the product of its marginals. From NP137 (2) at $t=1/2$, $L=(9/2)/(1-e^{-2})<5.21$, so
$$
 d=\|\sqrt{\mathcal A}-\sqrt H\|_2\le\sqrt{2L/2550}<.064,\quad
 \|\mathcal A-H\|_1\le\sqrt{3L/2550}<.28^2,\quad
 1\le u\le\sqrt8/(1-L/2550)<3 .
$$

Pointwise the eight nonnegative values of the kernel of $K$ at flipped arguments have arithmetic mean $J$ and root mean square $u\sqrt{\mathcal A}$. With $c=1/\sqrt8$,
$$
 c u\sqrt{\mathcal A}\le J\le u\sqrt{\mathcal A},\qquad
 x^2\le(1+c)u\langle J,\sqrt{\mathcal A}\rangle-cu^2
       \le(1+c)u(1+dx)-cu^2 .                                     \tag{2}
$$
Multiply the two nonnegative slacks and integrate. The last bound tests the operator $J$ of norm one on the two marginal roots, then uses Hilbert–Schmidt Cauchy. Maximizing the quadratic gives $x\le1.14(1+.064x)$, so $x<1.23$. Return this to (2). For **every** neutral excited eigenvalue $\lambda$ of $K$, [CB136 (2)](blind136.md) and the same $u$ give
$$
 \theta(M)\le 1.461u-.353u^2-1,\qquad
             \lambda\le\frac{.28u}{2-.28u}.
$$
For $u\le2.7$ the latter is below $.61$. Above $2.7$ the first expression decreases from $.37133<.61^2$, and $\lambda^2\le\theta(M)$. Thus
$$
       \|K(P_0-\Pi_\Omega)\|\le .61,\qquad \theta(3M/2)<1/4.         \tag{3}
$$
For the second conclusion sum $\lambda^3$ using the displayed bounds **before** maximizing over $u$. It suffices that
$.28u(1.461u-.353u^2-.75)<.5$. With $z=u-2.5$ the cubic without $.28$ is
$1.740625-.06375z+(1.461-.353(5+u))z^2\le1.740625-.06375z-.657z^2<1.75$.
This improves the earlier sufficient period $10M$ at this cost. No charged-sector decay or uniform probe overlap has been assumed. Losing the factor $u$ common to the two bounds spoils this particular estimate.

## 3. Compare on the original box

The [SC138 addendum](single138.md) at $3M/2$ supplies $\theta(T)\le.217$ on the full band $[s,4s]^3$ at $T=384M$. Hence [G4 §4](four138.md) applies, since $T\le s/32$ and $8\mid T$. Use the longer time **only for pressure and boundary error**. For $N=2^j s$, G4 gives $N\kappa(N)\le(5/2)e^{-5N/(32T)}$ with any two spectators in $[N,2N]$. Doubling the sides of the cube successively costs at most this number times $(1+1/2+1/4)N^{-4}$ in log top per spatial site: for each change divide the old top correction by the current volume, as in [G6 §4](grid138.md). Sum the dyadic differences. With $d_s$ the log top minus bulk pressure times $s^3$, and $\varepsilon=e^{-5s/(64T)}$,
$$
 0\le s d_s\le(5/2)(1+1/2+1/4)(16/15)\varepsilon^2=(14/3)\varepsilon^2,
 \qquad \theta(s/2)\le\varepsilon^2 .
$$
The second bound is G4 by powering. Thus [NF138 (1)](match138.md) at side and period $s$ compares **any** translation-invariant Gibbs law $\mu$ at this cutoff to the stationary spatial cylinder $\pi_s$ on the open half-cell with TV at most
$\sqrt{17/6}\,\varepsilon+2\varepsilon^2<4\varepsilon$.

In particular take the MP112 phase with $q_m(\mu)\ge\delta$. The bounded motion
$D(F)=(\vartheta F)(\tau_{4m}F-\tau_{8m}F)$ of [CQ111 §§1–2](calibrate111.md) has absolute value at most two, widths below $11m$ and support fitting this cell after translation for all large $m$ by $D>22$. The flat cuts can be placed off its spatial support, so the reflected cylinder vector is neutral, of norm at most one. Its constant part cancels in the motion. On this very cylinder (3) and the positive spectral calculus give
$$
 \pi_s D(F)\le\|R^{4m}(P_0-\Pi_\Omega)\|
                  \le .61^{8m/M} .
$$
Taking the supremum over readings costs no additional error since the TV comparison is simultaneous. Hence $\delta\le16\varepsilon+.61^{8m/M}$, contradicting (1) on passing to the subsequence. No infinite-volume limit was exchanged with a growing delay. On a passed cube, for any prior wait $w$ the same relative bound $.61$ at $M/2$ holds on every normalized nonzero $R^w(P_0-\Pi_\Omega)f$. Estimates on a fixed probe would not justify this step.

**Decision.** Retain the full signed tests at longer intervals. The quantitative exclusion (1) concerns the phase calibration and requires its local inputs. The separate finite calibration retains [CC139](crossing139.md) and RT139, and a passing seed there does not identify it with the first phase crossing. The [finite controls](interval139.js) check the scalar margins. No interacting total construction or general-group result follows.
