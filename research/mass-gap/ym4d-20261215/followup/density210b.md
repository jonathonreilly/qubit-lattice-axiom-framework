# HD210b. A volume-first lower on normalized Wilson heat from a bounded phase

26 December 2026 UTC. Working argument using [GL210b §§3–4](gauge210b.md), hence [TM138](tails138.md) and [PH138 (2)](path138.md). Use precisely its isotropic Wilson SU(2) model. On every spatial torus of side $s\ge10r$, $r=\lfloor\beta^{1/6}\rfloor$ at sufficiently large $\beta$, for **every even** $B\ge2$,
$$
 \boxed{\quad G_B(s)=\log\operatorname{Tr} P^B
             \ \ge\ c(s/r)^3 \exp(-C B/r) .\quad}                 \tag{1}
$$
Here $P$ is the true stationary transition with both spatial halves, the temporal integrations and division by the actual Perron value. No upper restriction on the time period or assumption on a spatial phase, a continuum limit or its exterior is used. A rank lower on its own would only place the spatial count *inside* the logarithm.

## 1. Wrap the signal before pricing it

Take the nonnegative single-row $F$ of GL210b §3 and $d=v c_r\asymp(\beta r)^{-1/2}$ there. On ordinary long time tori the six Haar-preserving shifts each have image entropy bounded by an absolute constant relative to the original probability. With probability tending to one at least one gives
$$
                        d/3\le F(\text{shift})-F\le 2d .
$$
The upper follows from the same six vector approximation errors $o(d)$ in first norm and the triangle inequality. Hence $U=\exp(iF/d)$ changes by at least $2\sin(1/6)$ for some shift. Its mean conditional variance given the exterior of the spacetime box is bounded below by a positive constant. Otherwise along a sequence $U$ lies within $\sin(1/6)/2$ of its exterior predictor with probability tending to one. Each of the six images has the same property by bounded relative entropy. Since the shifts fix the exterior, this contradicts the stated displacement. The bound is uniform for all sufficiently large $\beta$.

Pass to stationary time at fixed side and coupling. It suffices to retain the lower for prediction from any finite list of **other boxes' row readings**, since this is a coarser observation. For example apply the bound to every continuous predictor first, pass by local weak convergence, then use density. In the stationary law at least one of $\cos(F/d),\sin(F/d)$ has this lower divided by two against the other boxes' full raw row variables. Take disjoint translated boxes with a one-plaquette margin, and choose one component $f_i$ per box. Write $M\ge c(s/r)^3$ for their count. By (5) of GL210b and the Lipschitz constant $1/d$,
$$
 |f_i|\le1,\qquad
 \langle f_i,(1-P)f_i\rangle\le C/r,\qquad
 E\operatorname{Var}(f_i\mid\text{other boxes at time zero})\ge c_0>0. \tag{2}
$$
Only this last conditional variance is needed. Thus the method is insensitive to a common slow or static background which can be predicted by all boxes.

## 2. One circle length, one ordered list

Adapt the private-sign argument of [CR62 §1](critic62.md). Use both raw stationary rows on the **same finite spatial torus** to bound the information directly. On the row $X$ at zero generate independent signs $\xi_i$ given the field, with means $f_i(X)$. Write $Y$ for the row at $u=B/2$, $p_i=E[\xi_i\mid\xi_{<i}]$, and
$$
             D_i(X)=f_i(X)-E[p_i\mid X].
$$
Put $v_i=E|f_i(X)-p_i|^2$. Earlier coins are based only on other boxes, so $c_0\le v_i\le1$. By orthogonal prediction and Jensen, $\|D_i\|^2\le v_i$ and $\langle D_i,f_i\rangle=v_i$. For the projection $Q$ onto eigenvalues of $P$ in $[1-K/r,1]$, (2) gives $\|(1-Q)f_i\|^2\le C/K$. Fix $K$ large enough that this is at most $c_0/4$. Then $\|QD_i\|\ge v_i/2$ by Cauchy. This argument does not bound the energy of the predictor by the energy of the original reading.

By positivity, taking $r>2K$,
$$
  M(c_0^2/4)(1-K/r)^u
  \le\sum_i\langle D_i,P^u D_i\rangle
  =\sum_i E[(\xi_i-p_i)D_i(Y)]
  \le\sqrt{2M\, I(\xi;Y)} .
$$
For the last step condition on $Y,\xi_{<i}$. The squared change of the binary mean is bounded in expectation by twice the conditional information by binary Pinsker. Apply Cauchy and the chain rule. The independent signs are fresh *conditional coins*, not independent field draws. By data processing and Jensen,
$$
 I(\xi;Y)\le I(X;Y)
  \le\log\int P^u(x,y)^2\,d\pi(x)d\pi(y)=G_{2u}(s)
$$
using the transition density in stationary probability $\pi$. This proves (1), with a change of absolute constants.

## 3. Discrimination and decision

At fixed $\beta$ the pressure-density rate $g_\beta$ of [FR62 (5)](force62.md) is at most $C/r$, since $2G_B-G_{2B}\ge G_B$. In particular the *actual Wilson* density test of [HS210b §4](shell210b.md) cannot hold with any common positive physical exponent if $m=o(\beta(m)^{1/6})$. This uses the spatial limit first for each fixed $m$ and then refinement. There is no small-overlap exception and no requirement of a matched massless model on that comparison trajectory. It also defeats [GA30.5](activation30.md#limits-and-discrimination) on that diagonal in the iterated order: at $B/m\sim C_*\log(s/m)$ the power in (1) is at least $3-CC_*m/r$ at fixed $m$. The lower bound remains compatible with a physical gap on a different tuning. At $\beta(m)\asymp\log m$ one has $m/r\to\infty$, so (1) does not decide the desired rate.

The obstacle to extending this control is explicit. The displacement entropy in GL210b already costs order $1+r^3/\sqrt\beta$ in its upper estimate, and the propagated root derivatives cost $r^4/\beta^2$ against $1/(\beta r^2)$. The next step for this line is to reduce **both** costs on a common gauge transport before changing scale. A sharper one-step upper alone does not preserve the conditional variance. [Finite checks](density210b.py) exercise the wrapped displacement, common background, ordered predictors and normalized information bound. No independent verification or continuum existence claim.
