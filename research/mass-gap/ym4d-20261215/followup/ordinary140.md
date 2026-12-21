# OC140. Ordinary Wilson purity at aspect two

21 December 2026 UTC. Working conditional argument with [P9](plateau9.md), [SC138 §1](single138.md), [PS140 §1](scalar140p.md) and [NF138](match138.md). Independent verification is open. Use ordinary four-dimensional pure isotropic SU(2) with probability Haar and face action $\beta(1-\operatorname{ReTr} U_p/2)$, $0<\beta<\infty$. Both spatial halves, all temporal links and gauge projection enter the physical transfer $R_B$ divided by the ordinary Perron root for each periodic spatial rectangle $B$.

## 1. A single shape with no projection

Define $g(t;B)=\log\operatorname{Tr}R_B^t$, $u(t;B)=\exp(g(t;B))-1$. This time charge **every** centered eigenvalue, including the charged ones. For an integer $M\ge64$ suppose
$$
              u(M;(2M)^3)\le 1/625 .                              \tag{1}
$$
Then for every cube of integer side $l\ge2M$,
$$
               \|R_{l^3}-\Pi_\Omega\|\le \exp[-1/(5M)].            \tag{2}
$$
The ordinary pressure and finite comparison follow below. For even $M$, a sufficient criterion measurable by [CP140 §2](common140p.md)'s two independent whole-circle draws, using only the ordinary law on $M\times(2M)^3$, is
$$
 S=\frac{\operatorname{Tr} R_{(2M)^3}^{2M}}
             {(\operatorname{Tr} R_{(2M)^3}^M)^2}\ \ge\ .997 .       \tag{3}
$$
Indeed the spectral weights sum to one and the largest is $p=e^{-g(M;(2M)^3)}$. As in [EC140 §4](envelope140.md), $S\le p$ and $S\le p^2+(1-p)^2$. At $p=625/626$ the latter bound is strictly below $.997$. Therefore (3) implies (1). The direct proof below allows a larger purity deficit than the ordinary specialization of CP140. The extra charged sectors can make this ordinary test fail even if the projected one passes.

## 2. Enlarge two sites and then take one time step

For fixed spectators use P9's nonnegative decreasing convex ordinary top correction $\kappa$. For $Y\ge y>t\ge4$,
$$
              g(t;Y)\le\frac{Y-t}{y-t}g(t;y).                     \tag{4}
$$
Indeed the ordinary crossed sum $e^{t\kappa(y)}e^{g(t;y)}$ is a positive sum of exponentials in $y$ with top slope $\kappa(t)$, now with coefficient **one**. Hence $y\kappa(t)-t\kappa(y)\le g(t;y)$. For the change from $y$ to $Y$ the upper is $(Y-y)\kappa(t)+t(\kappa(y)-\kappa(Y))$. Use convexity to bound the latter difference by $(Y-y)(\kappa(t)-\kappa(y))/(y-t)$, proving (4).

Write $u_t=u(t;(2t)^3)$ and $a_t=-t^{-1}\log u_t$, with a zero excess understood by a positive limiting bound. For the moment take $u_t\le d=1/625$. Apply (4) separately to all three sides at time $t$ and put $v_t=u(t;(2t+2)^3)$. Then
$$
       g(t;(2t+2)^3)\le(1+2/t)^3\log(1+u_t)<.002 .
$$
For $0<w\le.002$, the logarithmic derivative of $e^w-1$ with respect to $w$ in log scale is $w/(1-e^{-w})\le1.01$. Integrate against $d\log w$ as $w$ goes from $\log(1+u_t)$ to $(1+2/t)^3\log(1+u_t)$. This gives
$$
      \log v_t\le\log u_t+6.06/t,\qquad
      a_{t+1}\ge a_t-6.06/t^2.                                    \tag{5}
$$
The second inequality uses $u_{t+1}\le v_t^{1+1/t}$ on the enlarged fixed box by summing nonnegative powers. The same inequalities give
$$
     \log(u_{t+1}/u_t)\le(-\log625+6.06(1+1/t))/t<0.
$$
Induct starting at $M$. Using $\sum_{t=M}^\infty t^{-2}\le M^{-1}+M^{-2}$,
$$
        a_t\ge[\log625-6.06(1+1/M)]/M>.27/M .
$$
For odd $l=2t+1$ use (4) again with the smaller enlargement. In particular $\log u(t;l^3)\le-.27t/M+6.06/t\le-.17t/M$. To obtain (2) even at the first odd side, use the actual one-site cost $3.03/t$ here, so that $-.27t/M+3.03/t\le-.2t/M$. Taking the $t$th root of each contribution gives (2). The original coefficient $1/4$ of the projected sum would introduce an order-one term inside the growth equation for the *log heat*, invalidating (5) for small excess.

## 3. Physical order and discrimination

For $N=2t$ use $N\kappa(t;t',t')\le2 g(t;N^3)$ at $t'=N$ by the first step of (4) and $\kappa(N)\le\kappa(t)$. [PS140 (2)](scalar140p.md) applied at $s=N/2$ then gives
$$
        0\le N^4[p(N,N,N)-p_*]\le14 g(t;N^3)\le14e^{-.27t/M}.
$$
Here $p$ is the ordinary log top per spatial site and $p_*$ is bulk pressure. At fixed cutoff (1) now implies uniqueness among translation-invariant Gibbs laws on NF138's inputs. Indeed for the open half-cell in the $N^4$ box use NF138 (1) with the neutral excess bounded by the ordinary one and $L=N$. The ordinary four-cube agrees with its stationary cylinder there to $O(u(t;N^3))$ in total variation. For any mark of absolute value at most one supported in the half-cell, use its width-$t$ slab insertion of norm at most one by domination by the unmarked kernel. After taking the Perron term the absolute remaining sum is at most $u(t;N^3)$, and the denominator displacement is bounded by that amount. This step needs no charged dichotomy.

Take dyadic $m\to\infty$, spacing $1/m$, $M/m\to A\in(0,\infty)$, at the [AP138](application138.md) first finite crossing on its motion and coupling upper inputs. If (1) holds eventually, choose $N=m^{12}$ above. The half-cell errors are $O(e^{-c m^{11}})$. The fixed physical window boundary comparison of AP138 costs $e^{O(\beta m^3)}$ with $\beta\le C m^6\log^2(2m)$, preserving exponentially small relative error. Take space first at fixed coupling. Then on AP138's strictly buffered common Gram completion the stationary, finite and limiting Gibbs calculations agree. The centered ratio after any further physical time $T$ is at most $e^{-T/(5A)}$ on every nonzero survivor after any earlier wait. This would give a unique vacuum and a moving state on that completion. Identification as the interacting theory, totality in a larger space and the input (1) are open.

At side $2M$ even the zero-deleted free control with one parity-even level of lattice energy at most $4\pi/(2M)$ has excess at least $e^{-2\pi}>1/625$. The same failure holds for a single level of vanishing physical energy, regardless of its overlap. A massive level passes once $ME\ge\log625$, and a fixed finite list passes with a corresponding multiplicity allowance. Every swap uses fresh fields and the identical ordinary law. CP140's single conditional assignment and its exponential proposal bound apply with no twists. The ratio is not obtained by reusing a field.

**Decision.** Keep (3) as a separate test when the charged levels are accessible. At the same small geometry use the orientation-sensitive criterion of CP140 to allow a surviving charged sector. A failed ordinary estimate says nothing decisive about a projected one. Searches in the branch record for an ordinary seed and unit-coefficient extrapolation found no further input used here. [Exact checks](ordinary140.py) include the one-site change, threshold and failure for the massless level.
