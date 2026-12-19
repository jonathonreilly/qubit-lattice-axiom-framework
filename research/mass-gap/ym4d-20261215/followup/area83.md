# AR83. One information loss pays for a whole interval of simultaneous predictions

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round83.md). Working proof, independent review open.

## 1. Estimate on the unrestricted torus

Use the pure isotropic SU(2) Wilson law with exponent $\beta$ times the sum of plaquette half traces and product probability Haar. Take $\beta>0$, even spatial side $s\ge8$, $N=3s^3$ spatial links per row and period $4d=2B$, $d\ge2$. Use [FL64](flow64.md) with rows $X,Y,Z,W$ at $0,d,2d,3d$ and the first step $A$ from $X$ towards $Y$ including its temporal links. Let $a$ be its spatial links transported to the frame of $X$. Put
$$
 \ell_A(x)=V(x)/2+\beta\sum_i x_i\cdot a_i,\qquad D=\nabla/\sqrt\beta,
 \qquad p=E(D\ell_A\mid X,Y,Z)-E(D\ell_A\mid X,Z).
$$
Here $V$ is the spatial exponent and all vector components use the same fixed invariant frames on the unit three-spheres. Set $\delta=I(A;Y\mid X,Z)/N$ in nats. Then $E|p|^2/N=j(0)/(2\beta)$ by FL64 (3).

Display the entire starting row as $X(t)$ after independent sphere heat of generator $\Delta/\beta$ per link and duration $t$, starting at $X(0)=X$. Retain the exact rows $Y,Z$. One can also retain the **entire forward arc** $\mathcal F$ from the first step through $Z$, excluding $X$ itself. Define
$$
 J(t)=N^{-1}E|E(p\mid X(t),\mathcal F,Z)|^2 .
$$
For absolute $c,C>0$ and $0<T\le c$,
$$
 \boxed{\qquad
 \int_0^T J(t)\,dt\le (1+CT)^2\delta,\qquad
 J(T)\le (1+CT)^2\delta/T .\qquad}                                  \tag{1}
$$
This covers any coarsening of the retained data, in particular just $X(t),Y,Z$. The original law and both original posteriors defining $p$ are unchanged. Every predicted component can use the same complete display. The time is in scaled units, so the ordinary heat duration is $t/\beta$. The integrand is the squared prediction of the **clean** score change. Recomputing a density ratio after heat on several pins as in [DP75](display75.md) is a different operation.

In fact choose any set $S$ of starting links, hold every other starting link visible, heat $S$ and charge only the components $p_S$. The same bounds with normalization $N$ hold, even choosing $S$ measurably using $\mathcal F,Z$ before displaying $X$. There is no dependence on its cardinality. The proof also gives a converse estimate for the cost consumed in this interval when retaining one extra sample.

## 2. The conditional density that can be heated

Use the following two extensions of the same ordinary joint law of $X,\mathcal F,Z$. Under $P$ append a draw $A'$ from the first-step posterior given $X,Y,Z$, independently of the rest at those pins. Under $Q$ append a draw using only $X,Z$. Thus
$$
 D_{\rm KL}(P\Vert Q)=N\delta .
$$
Let $H$ consist of $\mathcal F,Z,A'$ and the unheated starting links. Denote the conditional densities on the remaining starting links by $P_0,Q_0$. With $T_{\rm W}$ the unnormalized symmetric transfer, write $f_y(x)=T_{\rm W}^d(x,y)$ and $G_z(x)=T_{\rm W}^{2d}(x,z)$. Then, up to constants at fixed $H$,
$$
 Q_0=\text{const}\,\exp(\ell_A+\ell_{A'}),\qquad
 P_0/Q_0=\text{const}\,G_z/f_y,\qquad
 D\log(P_0/Q_0)=-p_S .                                               \tag{2}
$$
Indeed the backward arm integrated out of the original law gives $G_z$, which cancels the normalization of the reference draw. In the changed draw the denominator is $f_y$. Differentiation of each transfer mixture gives its posterior mean step score. The formula still holds when retaining all the forward links since these were fixed in the conditional density. There is no true backward step or $W$ in $H$.

Evolve both conditional densities by the same heat on $S$ to $P_t,Q_t$ and write $v_t=D\log(P_t/Q_t)$. In this calculation all derivatives use only $S$. Define $w_t=E_P[v_0\mid X(t),H]$ and $\widehat J(t)=E_P|w_t|^2/N$. By projection $J(t)\le\widehat J(t)$, using the version for $S$. The entropy spent is
$$
 L(T)=\frac{E_{P_H}}{N}
 \left[D_{\rm KL}(P_0\Vert Q_0)-D_{\rm KL}(P_T\Vert Q_T)\right]
 =\frac1N\int_0^T E_P|v_t(X(t))|^2\,dt\le\delta.                     \tag{3}
$$
Differentiate the two terms in the evolving relative entropy and integrate by parts on the product group. The discarded marginal divergence of $H$ is nonnegative. All conditional laws at fixed finite dimensions have positive smooth densities on the active links. The empty set contributes zero.

## 3. Comparing the two different vector fields

We prove
$$
 (1-CT)^2 L(T)\le \int_0^T\widehat J(t)\,dt\le(1+CT)^2 L(T)
 \qquad(CT\le1/2,\ T\le c).                                       \tag{4}
$$
It is important that the reference in (2) still has **two microscopic steps**. No log Hessian estimate on a long marginal transfer is used.

Use frames given by $x_i\mapsto\exp(h e/\sqrt\beta)x_i$ and also the opposite frames $x_i\mapsto x_i\exp(h e/\sqrt\beta)$, denoted by $D_i$ and $\bar D_i$ with individual coordinate indices here. They commute across the two families and with the heat generator $\mathscr L=\sum D_i^2=\sum\bar D_i^2$ by bi-invariance. The families differ pointwise by an orthogonal matrix. Write $q=D\log Q_t$, $\bar q=\bar D\log Q_t$, $M_{ij}=\bar D_j q_i$. Then
$$
 (\partial_t-\mathscr L-2q\cdot D)q=0,\qquad
 (\partial_t-\mathscr L-2q\cdot D)M_{ij}
             =2\sum_k M_{kj}D_k q_i .                              \tag{5}
$$
For the first equation differentiate the scalar heat equation for the log, using $|\bar q|^2$ in its quadratic term and $D_i\bar q_k=\bar D_k q_i$. Its drift in opposite frames represents the same vector field. Differentiate that drift written in $D$ frames by $\bar D_j$ for the second equation.

Initially $\|M\|_{\rm op}\le C_0$ uniformly. Each mixed derivative on a face cancels the action factor $\beta$ by its two scalings and is bounded by an absolute constant by quaternion multiplication. Each link meets a bounded number of faces, giving bounded absolute row and column sums, including repeated differentiation on a single link. Now $(D_k q_i)_{ik}$ has exactly the operator norm of $M$. With $m(t)=\sup_x\|M(t,x)\|_{\rm op}$, scalar comparison for (5), tested between every two fixed unit vectors, gives
$$
                 m(t)\le C_0+2\int_0^t m(u)^2\,du .
$$
Thus $m(t)\le 2C_0$ on a common absolute interval. This also follows by comparison with the scalar Riccati solution, taking $C_0\ge1$.

Put $b=D\log P_t$. Subtract the two first equations of (5) for $b,q$ to get
$$
 (\partial_t-\mathscr L-2b\cdot D)v_t=2(D_k q_i)_{ik}v_t.
$$
The same left side vanishes on $w_t$, since $P_t w_t$ is the heat evolution of $P_0v_0$. In particular, multiplying the difference equation by $P_t$ and using the product rule yields exactly
$$
 v_t(X(t))-w_t=
 2\int_0^t E_P[((D_k q_i)_{ik}v_u)(u,X(u))\mid X(t),H]\,du .
$$
The notation on the right uses the reference score at time $u$. This follows by integrating the inhomogeneous heat equation and using the Markov transition from $u$ to $t$. At each $u$ the conditional expectation contracts the second norm. The time integral from zero to the variable upper limit has $L^2[0,T]$ operator norm at most $T$ by Cauchy. Hence the space-time second norm of $v-w$ is at most $4C_0 T$ times that of $v$. This proves (4). The same argument works conditionally at each $H$. Projection and monotonicity of $J$ under further independent noise give (1).

## 4. A summable physical sequence

Write $G_l^{\rm tr}=\log\operatorname{Tr}(T_{\rm W}/\|T_{\rm W}\|)^l$. For $d=2^n$, $n\ge1$, denote the corresponding function by $J_d$. At every fixed side, [PA66 (3),(4)](pair66.md) gives
$$
 \boxed{\quad
 \sum_{n\ge1} 2^n\int_0^c J_{2^n}(t)\,dt
       \le 8(1+Cc)^2 G_2^{\rm tr}/N\le C_\beta .\quad}              \tag{6}
$$
The same estimate holds for the sum of the termwise lower spatial limits by Fatou. When all fixed-period trace densities converge, use PA66 (3) first with $k=d/2$ and telescope the limiting differences for the upper limits. The fixed-side hypothesis in the first assertion means the **same** side throughout the sum. For example at fixed positive $t\le c$ one gets the corresponding summability for $tJ_d(t)$. Also all disjoint dyadic noise intervals together cost at most (1), whereas integrating the pointwise $1/t$ bound would lose control at zero.

The clean change can still concentrate near $t=0$. Neither summability at positive noise nor (4) gives a uniform lower bound on the duration of survival. These estimates do not prove an exponential period bound, a unique vacuum or a matched continuum limit.
