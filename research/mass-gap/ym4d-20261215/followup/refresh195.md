# HR195. Simultaneous resampling of the weak Wilson modes

26 December 2026 UTC. Working argument in [IR195](isolate195.md)'s pure isotropic four-dimensional Wilson SU(2) theory. All unconditional estimates here are on the ordinary periodic law with all periods at least four, density proportional to $e^{-\beta V}$ in probability Haar, product unit round metrics, $V$ the sum of one minus each plaquette half trace, $\beta\ge1$. We compare a full sweep of single-link resampling with the gradient form and then test the **derivative** of a transfer prediction. No claim that the sweep itself mixes on the required scale.

## 1. A comparison including arbitrarily weak staples

For any smooth scalar or finite-dimensional Hilbert-valued $f$, let $P_e f$ be its conditional mean over link $e$ given every other link. Then
$$
        \boxed{\displaystyle\sum_e\|(I-P_e)f\|^2
                     \le (C/\beta) E|\nabla f|^2.}               \tag{1}
$$
There is no order-$\beta$ one-link gap uniform over all frozen exteriors. Six staples can sum to zero and leave Haar. The extra integration used in (1) is only over **one neighboring link per term**. Fix for each $e$ any other link $e'$ on a common plaquette. In fact the following holds conditionally on every exterior of that pair,
$$
 E_{e,e'}|f-P_e f|^2\le (C/\beta) E_{e,e'}(|\nabla_e f|^2+|\nabla_{e'} f|^2).
                                                                    \tag{2}
$$
The pair need not itself have a gap of order $\beta$. The incidence count and integration give (1), with no invariance assumption on $f$.

**Pair geometry.** Separate the single common face. After two round isometries, including inversion if needed, the conditional log density divided by $\beta$, up to a constant, is
$$
       U(x,y)=x\cdot y+a\cdot x+b\cdot y,\qquad x,y\in S^3,
                    \quad |a|,|b|\le5.
$$
Indeed the shared face gives an orthogonal pairing of unit quaternions and all other incident faces are linear. Set $s=|a+y|$. On $s\le1/12$ the pair Hessian of $-U$ has a negative eigenvalue bounded away from zero. For any unit $z\perp x,y$ the trial vector $(z,z/6)$ has quadratic value
$\le s+6/36-2/6\le-1/12$. Thus for any scalar $u$ supported in this region the conditional square [HC195 (1)](columns195.md) gives, for large enough absolute $\beta$,
$$
          \|u\|^2\le(C/\beta)E_{e,e'}|\nabla u|^2 .              \tag{3}
$$
All norms in the proof of (2) use the normalized conditional law unless explicitly specified.

**A polynomial bound to start the iteration.** Uniformly over $a,b$,
$$
                  \operatorname{Var}_{e,e'} f
                   \le C\beta^{10} E_{e,e'}|\nabla f|^2 .         \tag{4}
$$
To see this, every starting pair has a path to the same maximizer on which $U$ never falls below its starting value. First rotate $y$ to maximize at the given $x$, along an arc on which the dot product does not decrease. The optimized function is $a\cdot x+|x+b|$. It depends on the projection $z$ of $x$ onto a two-plane containing $a,b$ and there equals
$a\cdot z+\sqrt{1+|b|^2+2b\cdot z}$. This is concave on the unit disk. Follow the segment to a fixed maximizer there, lifting to $x=z+\sqrt{1-|z|^2}\,u$ for a fixed unit perpendicular $u$ consistent with the starting point. The residual circle is connected, so one can rotate on the final fiber to the same endpoint for every start. Keep $y=(x+b)/|x+b|$ when defined. A zero requires $|b|=1$ and $z=-b$ on the disk boundary. At such an endpoint one may rotate $y$ freely. Along a nonconstant incident segment the one-sided optimal direction has a limit by the displayed lift. A constant segment at the zero allows any $y$ throughout. Thus no continuity assumption on a global maximizer map is needed.

For detail, use a maximal $r$-separated net containing that common maximizer on the six-dimensional product, $r=c/\beta$ with small fixed $c$. There are $M\le C r^{-6}$ centers. Balls of radius $r$ cover. Balls of radius $6r$ have uniformly bounded overlap. Each center can be joined to the common center in at most $M$ steps of length $3r$, all visited center heights at least the starting height minus $Cr$, by following the path, rounding, and deleting loops. All these estimates use the uniform Lipschitz bound for $U$ and ordinary small-ball volume bounds. Write $m_i$ for the conditional mean on ball $i$ of radius $r$. For neighboring centers $j,k$,
$$
    |m_j-m_k|^2\le \frac{Cr^2}{\mu(B_j(r))}
                          \int_{B_j(6r)} |\nabla f|^2\,d\mu .
$$
Indeed compare both means to the mean on the enlarged ball by Cauchy and the ball Poincaré inequality. In normal coordinates the metric and density ratios there are uniformly bounded, so the ordinary Euclidean ball inequality scales by $Cr^2$. Along the path from $i$ every ball mass is at least $c'\mu(B_i(r))$. Sum the differences by Cauchy along the path and then over $i$, using bounded overlap within each simple path. Together with the same ball inequality inside each starting ball this bounds the squared distance to the common mean by $CM^2r^2 E|\nabla f|^2$, proving (4).

**Removing the polynomial.** Put $h=f-E_{e,e'} f$. Take 13 successive cutoff transitions between fixed levels $1/48$ and $1/12$ of $s$, each equal to one below its starting level and zero above its ending level. All gradients are bounded by absolute constants. If $T_j=E_{e,e'}1_{s\le s_j}|h|^2$ at the ordered 14 levels, (3) applied to each cutoff times $h$ yields
$$
                T_j\le (C/\beta)(E_{e,e'}|\nabla f|^2+T_{j+1}).
$$
Iterate and use (4). This gives $T_0\le(C'/\beta)E_{e,e'}|\nabla f|^2$. For bounded $\beta$ simply enlarge the constant using (4). As $s$ reads only $y$, minimizing over functions of $y$ shows this pays the entire conditional variance contribution of $s\le1/48$.

**The strong part.** At fixed $y$ rotate the one-link law to $e^{\kappa x_0}$ times normalized round measure, $\kappa=\beta s$. Its Poincaré constant is at most $C/(1+\kappa)$. For bounded $\kappa$ use density comparison. For $\kappa\ge128$, the constant-coefficient square [IS194 (3)](star194.md) gives
$$
 E|\nabla u|^2\ge \kappa E\big[(\kappa(1-x_0^2)/4-3x_0/2)|u|^2\big].
$$
Outside the cap $1-x_0\le32/\kappa$ the bracket is at least $3/4$, by splitting at $x_0=-1/2$. Everywhere it is at least $-3/2$. Subtract the conditional cap mean from $f$ to define $u$. The integral on the cap is at most $C/\kappa$ times its Dirichlet integral by normal coordinates, bounded density ratio $e^{32}$ and cap radius $O(\kappa^{-1/2})$. The square pays the rest. This proves (2) on adding the two parts. Componentwise summation handles the Hilbert-valued case.

## 2. One witness on every curvature scale

Use the ordinary periods, stationary survivor, $U,d,q$ and $F,v$ of [IR195 (1)](isolate195.md), now with
$$
  L=\log(2+\beta),\quad t_0=(C_* L^4/\beta)^{1/3}\le1,
  \qquad \alpha=K'L^2/t_0^2,\quad \xi=t_0 L .
$$
Take sufficiently large $\beta$ and the size assumptions there at $t_0$. All limits in $N$ are first at fixed cutoff, spatial side, coupling and prediction. Then
$$
 \limsup_N E\left(\beta^{-1}|\nabla v|^2+
                |(\operatorname{Hess}V)v|^2\right)\le C\xi d,
 \qquad
 \limsup_N\sum_e E|v^{\rm fr}-P_e v^{\rm fr}|^2\le C\xi d .     \tag{5}
$$
Here $v^{\rm fr}$ lists **all** coefficients of $v$ in invariant link frames. The first derivative in (5) is covariant. In particular $\xi\to0$. The denominator is the allowed cost $d$, not a presumed comparable lower on $\|v\|^2$.

Keep $\alpha$ fixed and use thresholds $t_j=4^jt_0\le1$, $R_j=\lceil K L/\sqrt{t_j}\rceil$. In IR195 (3)–(7) one only needs $\alpha\ge K'L^2/t_j^2$, $\varepsilon_j=\alpha R_j^2/\beta\le1$, $\varepsilon_j\ge(2+\beta)^{-4}$. Thus for the **same** $v$ the marked energies have upper $C(t_0/t_j)d$ in limsup. All scales are finite at each fixed cutoff.

At each field split the component array by the squared partition of [NP194 (3)](patch194.md) at radius $\lfloor R_0/4\rfloor$. Each piece whose principal minimum is above $-t_0$ has loss at most $t_0$ times its squared norm in the unscaled Hessian. Split only the other pieces again at radius $\lfloor R_1/4\rfloor$, and continue up the thresholds. For each piece use the full support box of its most recent partition factor for the principal minimum. If it fails, the entire piece is supported at links in the corresponding event $A_i(t_j)$ by inclusion. Incoming squared weights sum to at most one per component, including when the decision depends on the field. The error per split at level $j$ is $O(R_j^{-2})$ times incoming squared mass by the deterministic mixed-block estimate. There are no configuration derivatives in this step. For $j>0$ both this error and the good-piece loss are bounded in expectation in limsup by $Ct_j(t_0/t_{j-1})d$. At the last level use $\|\operatorname{Hess}V\|\le24$ on the remaining bad pieces and $t_{\rm last}>1/4$. The number of levels is $O(L)$. This gives $\liminf_N E\langle v,(\operatorname{Hess}V)v\rangle\ge-C\xi d$.

By (4) of IR195, $\|\mathcal H v\|\le \alpha\|\nabla U\|$, $Q(v)\le\alpha\|\nabla U\|^2$. Thus the Hodge identity bounds $\limsup_N E|\nabla v|^2/\beta$ by $C\xi d$. To get the **squared** response let $H=\operatorname{Hess} V$ and pair the Hodge equation with $Hv$. In the connection term, $\nabla(Hv)=H\nabla v+(\nabla H)v$. The squared norm of $(\nabla H)v$ summed over derivative directions is at most $C|v|^2$ by HC195 (2) and the product connection. Hence
$$
 \beta E|Hv|^2\le C\big[(1+\alpha)\|\nabla U\|^2+E|\nabla v|^2\big].
$$
This proves the first bound of (5). The squared ordinary derivative of the coefficients costs at most $C(|\nabla v|^2+|v|^2)$ by the product connection. Applying (1) gives the second.

## 3. What survives a full update

In stationarity, update every link once by its exact conditional law in **any deterministic order**. For a vector of coefficients $u$,
$$
         E|u(X_{\rm end})-u(X_{\rm start})|^2
                         \le 4\sum_e\|(I-P_e)u\|^2 .              \tag{6}
$$
Indeed apply the projections successively starting with the rightmost operator in the product for the correlation and denote their successive vectors by $u_j$, $u_0=u$. The sum of squared steps is $\|u\|^2-\|u_{\rm last}\|^2$. Each step is orthogonal to the range of its projection. Thus $a=\|u\|^2-\operatorname{Re}\langle u,u_{\rm last}\rangle$ is at most the square root of this sum times $(\sum_e\|(I-P_e)u\|^2)^{1/2}$. The sum of squared steps is at most $2a$ by completing the square, proving (6). Repeating a sweep $k$ times costs at most $k$ times the bound by the same argument with repetitions. Distinct links sharing no face may be refreshed independently given the rest. Independent **fields** require separate full actions and product Perron values. On such products (1)–(6) still apply at the joint budget. Observing the same refresh twice is not a new conditional draw.

Consequently the scalar $F$ moves by at most $C d/\beta$ in mean square over a whole sweep in limsup, and its entire gradient array by $C\xi d$. A lower $c/b^2$ for the single-link resampling form in (1) relative to variance on all invariant scalars on arbitrarily long circles would imply the required classical lower by (1). This is still open. In a Gaussian nearest-neighbor chain with precision diagonal $2\beta\cosh a$ and off-diagonal $-\beta$, the constant linear gradient does not move at all. Its sum-mode scalar has resampling Rayleigh quotient $1-1/\cosh a$, of order $m^{-2}$ for $a=A/m$, $A>0$ fixed, and $o(m^{-2})$ for $ma\to0$. Thus even simultaneous stability of the gradient and small Hessian response permit the massless control.

## 4. A lower from the actual gauge action

For any equivariant link vector $v$ in the full law, in left multiplication velocity coordinates,
$$
            \sum_e\|(I-P_e)v^{\rm fr}\|^2\ge(c/\beta)\|v\|^2.      \tag{7}
$$
In particular no nonzero constant gradient such as the Gaussian one is available. At a vertex rotate by $\exp(\theta u)$ for one of the three imaginary unit axes, $\theta=\beta^{-1/2}$. This is a prescribed left or right multiplication on each of eight incident links. For the eight initial directional derivatives of $V$, the sum is zero by gauge invariance. Perform the individual moves with all nonpositive derivatives first. Every prefix has nonpositive sum of initial directional derivatives. Its total change of action is at most $C\theta^2$ by Taylor on the simultaneous geodesic in that subset, using $\|H\|\le24$. The intermediate fields are therefore dominated in law by $C\mu$ for the full probability $\mu$. Indeed partition by the chosen order, at most $8!$ choices. Each prescribed prefix preserves Haar and costs at most $e^{C\beta\theta^2}$ in the density.

For $u_0=v^{\rm fr}$, each consecutive pair of fields differs on only one link $e$, so subtract $P_e u_0$ at both. It takes the same value at the two fields, and domination pays at most $C\|(I-P_e)u_0\|^2$ in integrated squared difference, summing over the finitely many orders. Sum along the eight steps by Cauchy. The final change is adjoint rotation on every outgoing component, trivial on incoming components in these frames. Summing over the three axes gives exactly $8\sin^2\theta$ times outgoing squared length. Sum over vertices, counting each updated link twice. This proves (7). For general measurable fields use full-measure versions and domination.

In fact for the **coefficient array**, a whole resampling sweep $S$ in any deterministic order satisfies
$$
              \|S v^{\rm fr}\|^2\le (1+c'/\beta)^{-1}\|v\|^2 .    \tag{8}
$$
Use the proof of [Anurag Anshu, Itai Arad and Thomas Vidick, Lemma 2, (2) and the proof on pp. 3–4](https://arxiv.org/pdf/1602.01210#page=3). For clarity the finite product argument also works in this infinite-dimensional Hilbert space. Conditional projections of links sharing no plaquette commute, by their conditional product law. Each projection preserves equivariance, since the full law and the conditioning are covariant and the induced rotations of coefficient indices are field independent. It need not preserve exact gradients. Set $Q_i=I-P_i$, write $x_j$ for successive projected vectors starting with $x_0=v^{\rm fr}$ and ending at $x_*=Sx_0$, and $d_j=\|x_j-x_{j-1}\|$. Immediately after projection at $i$ the $Q_i$ component vanishes. Later commuting projections cannot increase its norm, and each other projection increases it by at most $d_j$. Cauchy and degree at most 18 give
$$
            \sum_i\|Q_i x_*\|^2\le18^2\sum_j d_j^2
                       =18^2(\|x_0\|^2-\|x_*\|^2).
$$
Apply (7) at the output. This proves (8), and hence a uniform loss for this array in $O(\beta)$ sweeps. This is an estimate on the conditional expected output given the initial configuration.

The order $1/\beta$ in (7) must be compared to $\xi$, not to a physical eigenvalue. Since $\beta\xi$ grows, (5) and (7) do **not** contradict one another. The next task is to bound the **scalar** response to many updates after quotienting out this gauge motion. In particular, for $k=\lceil b^2\rceil$ a fixed positive lower on the mean squared displacement of $F$ relative to its variance at the end of $k$ sweeps would suffice. Indeed (1) and (6) give the upper $Ck d/\beta$ and IR195 (1) controls its variance from below. No claim of reversibility of a deterministic sweep is needed.

Targeted main and open PR searches on Wilson heat bath resampling, weak staple Poincaré and pair Langevin found no matching construction. A literature search on one-link and heat-bath comparisons supplied no weak-coupling four-dimensional estimate used here. The compact pair path and all comparisons above are derived directly. [Finite checks](refresh195.py) test pair geometry, the cap, projection order, curvature scales, the gauge cost and the massless control. No independent or formal verification.
