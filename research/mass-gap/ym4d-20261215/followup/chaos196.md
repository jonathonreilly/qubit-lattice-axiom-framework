# FC196. What a Wilson score restores on an actual gradient

26 December 2026 UTC. Working argument on the ordinary Wilson SU(2) periods of [IR195](isolate195.md) with precisely the common $t_0,\alpha,\xi$ and size assumptions of [HR195 §2](refresh195.md). Use the same scalar witness $F$, $v=\nabla F$, $g=\nabla U$ and $d=4\beta(1-q)/b^2$. All estimates for these fields mean upper limits as the ordinary period $N$ tends to infinity **first**, at fixed parameters, centered invariant row unit and prior wait. Thus $\|g\|^2,\|v\|^2\le d$ in that sense. The following costs are measured against $d$, without assuming that the actual gradient uses a positive part of that budget.

Use the left multiplication frame $e_a x$ on the unit quaternions, with the three unit imaginary coordinate axes $e_a$. Write $v_i$ for the frame coefficients at link $i$, $H_{ji}$ for the blocks of the unscaled action Hessian in these frames, $P_i$ for conditional integration in that link, $Q_i=I-P_i$ and
$$
     a_i=P_i v_i,\quad C_{ji}=\operatorname{Cov}_i(F,\nabla_j^{\rm fr}V),
     \quad \eta=(\alpha/\beta)^2+\beta^{-4}.
$$
Use $i\sim j$ for distinct links sharing a plaquette. Write the conditional density in $x=x_i$ as proportional to $\exp(\kappa_i p_i\cdot x)$, with $s_i$ the norm of the staples, $\kappa_i=\beta s_i$, $p_i$ their unit direction and $m_i=P_i(p_i\cdot x)$. At zero choose an arbitrary pole. Define
$$
 \ell_i(x)=1_{s_i\ge1/48}\,(a_i p_i)\cdot x/m_i
$$
where $a_i p_i$ multiplies the imaginary quaternion with coefficients $a_i$ by $p_i$, and take the entire expression to be zero off the stated event. For complex data extend the real formulas linearly. Then
$$
 \sum_i\|Q_i F-\ell_i\|^2\le C\xi d/\beta ,
 \qquad
 0\le\beta\sum_i\|Q_iF\|^2
       -E\sum_{s_i\ge1/48}\frac{|a_i|^2}{s_i m_i}\le C\xi d .              \tag{1}
$$
Here the first three tangent coordinates use the exact conditional projection. In particular
$$
 \left|\beta\sum_i\|Q_i F\|^2
           - E\sum_{s_i\ge1/48}\frac{|v_i|^2}{s_i}\right|\le C\xi d .
                                                                            \tag{2}
$$
On an ordered adjacent pair write $T_{ji}=1_{s_i\ge1/48}H_{ji}v_i/s_i$ with zero off that event. The actual scores satisfy
$$
 \sum_{j}\sum_{i\sim j}\|\beta C_{ji}-T_{ji}\|^2
                          \le C(\xi+\sqrt\beta\,\eta)d=o(d),               \tag{3}
$$
and the signed sum satisfies the sharper estimate
$$
 \boxed{\displaystyle
 \sum_j\left\|s_j v_j+\sum_{i\sim j}s_i\beta C_{ji}\right\|^2
                           \le C\xi d .}                                    \tag{4}
$$
Thus at the initial witness the signed derivative of the conditional densities, with these rates and the minus sign of [round 195 (2)](sources195.md), can replenish the diagonal derivative lost when a link is updated. This is an additive estimate. It supplies neither scalar contraction nor persistence through a sequence of changed scalars.

## 1. A stronger exclusion near vanishing staples

For each $i$ choose any one neighbor $y=y(i)$. We first show
$$
 \sum_i E1_{\{s_i\le1/16\}}(|v_i|^2+|v_{y(i)}|^2)\le C\eta d .             \tag{5}
$$
In the pair coordinates of [HR195 §1](refresh195.md), $s_i=|a+y|$. For $s_i\le1/12$ the trial directions $(z,z/6)$ for $z\perp x,y$ form a space of dimension at least two on which the unscaled action Hessian is at most $-(1/12)/(1+1/36)$ times the metric. This is [HR195 (3)](refresh195.md)'s trial applied simultaneously. Interlacing gives this upper for the second eigenvalue on any larger patch containing the pair.

Take $n=\lceil10\log_2(2+\beta)\rceil$, $u_k=1/16+(1/12-1/16)k/n$, and radii $r_k=1+kD$ in the plaquette adjacency graph, with large absolute integer $D$. Put
$$
 X_k=\sum_i E1_{\{s_i\le u_k\}}\sum_{\operatorname{dist}(l,i)\le r_k}|v_l|^2 .
$$
For $0\le k<n$, multiply $v$ by a scalar cutoff $\chi_i$ equal to one below $u_k$ in $s_i$, falling linearly to zero at $u_{k+1}$, and a component cutoff $p_l$ equal to one through $r_k$ and falling linearly to zero at $r_{k+1}-1$. Denote the result for this anchor by $z$. The metric gradient of $\chi_i$ is bounded by $Cn$ since the staples use a fixed number of links. The patch has at most $C(1+r_{k+1})^4$ links. The second direction and [HC195 (3)](columns195.md) give $Q(z)\ge c\beta\|z\|^2$ for large $\beta$, where $Q$ is the full one-form Hodge energy. Its error is $O(1+(\beta\log(2+C(1+r_n)^4))^{2/3})=o(\beta)$ at fixed $D$. The link count remains valid if a patch wraps.

Use [IR195 (4),(6)](isolate195.md) with these cutoffs. The source term is bounded above by $c\beta\|z\|^2/2+C\alpha^2\sum_{l:\operatorname{dist}(l,i)\le r_{k+1}}\|g_l\|^2/\beta$. The scalar cutoff error summed over anchors is at most $Cn^2 X_{k+1}$. The mixed-Hessian localization error is at most $C\beta(D-1)^{-2}X_{k+1}$ by the adjacency and mixed-block norm bounds of [HW194 §1](force194.md). Summing and choosing $D$ large and then $\beta$ large gives
$$
 X_k\le \tfrac12 X_{k+1}
       +C(\alpha/\beta)^2(1+k)^4\|g\|^2 .
$$
The power four counts the possible anchors for a given source component. Now $X_n\le C(1+n)^4\|v\|^2$. The geometric sum of the fourth powers is finite. This proves (5) without any spatial volume factor.

Let $h_i=F-E_{i,y(i)}F$ with the exterior of the pair held fixed. In [HR195 (3),(4)](refresh195.md) take 14 cutoff transitions between $1/24$ and $1/16$ and retain the indicator $s_i\le1/16$ on both derivatives at each transition. The residual factor is $C\beta^{-14}\beta^{10}$ times the unlocalized pair derivative cost. By (5), bounded incidence and $\beta^{-4}\le\eta/\beta$ since $\alpha\ge1$,
$$
            \sum_i E1_{\{s_i\le1/24\}}|h_i|^2\le C\eta d/\beta.             \tag{6}
$$
Conditional minimization gives the same upper for $Q_i F$ on that event.

The unweighted score in (3) requires one extra estimate. Use a Lipschitz cutoff $\chi$ equal to one through $1/48$ in $s_i$ and zero from $1/24$. On the support, $|a|$ lies in $[23/24,25/24]$ and $s_i^2=(|a|-1)^2+|a|\,|y+a/|a||^2$. With the other links fixed use the ordinary local three-dimensional Hardy inequality on the $y$ sphere for $\chi h_i\sqrt{\mu}$, where $\mu$ is the density relative to product Haar. The pole is $-a/|a|$. The support is in one small fixed normal chart. In Euclidean coordinates the inequality $\int |u|^2/|z|^2\le4\int|\nabla u|^2$ follows by integration by parts with $z/|z|^2$ and Cauchy, and the metric and volume are uniformly comparable. Conjugating back gives
$$
 \int|\nabla_y(w\sqrt\mu)|^2
 = E\big[|\nabla_y w|^2+
      (\tfrac\beta2\Delta_y V-\tfrac{\beta^2}4|\nabla_y V|^2)|w|^2\big]
 \le E(|\nabla_y w|^2+C\beta |w|^2)
$$
for $w=\chi h_i$, by bounded single-link Laplacian. Thus by (5),(6),
$$
 \sum_i E1_{\{s_i\le1/48\}}|h_i|^2/s_i^2\le C\eta d.
$$
The zero set has measure zero on each $y$ fiber. The conditional variance of each score component before multiplication by $\beta$ is bounded by $C/(1+\beta s_i)$ by the one-link cap estimate. Since $s_i$ is independent of $x_i$ and subtracting the pair mean does not change $C_{ji}$, Cauchy first in $x_i$, then in the full joint sum with (6), gives
$$
 \sum_i\sum_{j\sim i}E1_{\{s_i<1/48\}}|\beta C_{ji}|^2
       \le C\beta\sum_i E1_{\{s_i<1/48\}} |h_i|^2/s_i
       \le C\sqrt\beta\,\eta d .                                           \tag{7}
$$
At the common [HR195](refresh195.md) choice, $\sqrt\beta\,\eta=O(\beta^{-1/6}\log^{-4/3}(2+\beta))$.

## 2. Exact tangent projection and the signed sum

For one strong staple $s_i\ge1/48$ put $z_a=(e_a p_i)\cdot x$. Integration by parts in the divergence-free multiplication frame gives
$$
        a_{i,a}=\kappa_i P_i(F z_a),\qquad
        P_i(z_a z_b)=\delta_{ab}m_i/\kappa_i .
$$
For the second equality apply the first identity to $z_b$ and use $P_ix=m_i p_i$. Rotational symmetry gives $P_i z_a=0$ and orthogonality to the pole coordinate. The cap comparison of [CS196](crit196.md) gives $1-m_i\le C/(1+\kappa_i)$ and $P_i(1-p_i\cdot x)^2\le C/(1+\kappa_i)^2$. In particular $m_i$ is bounded below on strong staples for large $\beta$. Thus $\ell_i$ is the orthogonal projection onto the three tangent linear coordinates there. Its conditional squared norm is $|a_i|^2/(\kappa_i m_i)$.

For an upper on its projection error it suffices to try the unnormalized $L_i=(a_i p_i)\cdot x$. Its frame gradient equals $a_i$ at $p_i$, and differs from that vector by at most $C|a_i||x-p_i|$. The strong conditional Poincaré bound of HR195 gives
$$
    P_i|Q_i F-\ell_i|^2
          \le(C/\beta)\left(P_i|v_i-a_i|^2+\beta^{-1}|a_i|^2\right).
$$
Sum using [HR195 (5)](refresh195.md) for the first terms and the gradient bound for the second. On weak staples use (6). This proves (1). The difference between the two energy expressions on strong staples in (1) and (2) costs at most $C(\beta^{-1}\|v\|^2+\sum_i\|Q_i v_i\|^2)$ by conditional orthogonality. This proves (2).

For a single frame component of $\nabla_jV$, the $x_i$-dependent part is $c\cdot x_i$ with $|c|\le1$. Its derivative in the $i$-frame gives the corresponding row of $H_{ji}$. In particular at the pole the row has entries $c\cdot(e_a p_i)$. The exact split on strong staples is
$$
  \beta C_{ji}=\frac{H_{ji}(p_i)a_i}{s_i}
       +\beta(c\cdot p_i)\operatorname{Cov}_i(F,p_i\cdot x_i)                \tag{8}
$$
componentwise. Each pole component has variance at most $C/(1+\kappa_i)^2$. The squared norm of the radial error summed on strong staples is at most $C\sum_i\|Q_i F\|^2\le Cd/\beta$ by HR195 (1). The mixed row changes by $O(|x_i-p_i|)$, so replacing $H_{ji}(p_i)a_i$ by $H_{ji}v_i$ costs at most $C(\xi+\beta^{-1})d$ in summed squared norm. Together with (7) this proves (3).

After multiplication by $s_i$ the weak score error improves to $C\eta d$. Use (6) and $\beta^2s_i^2/(1+\beta s_i)\le C\beta$ on weak staples. The weak gradient terms cost $C\eta d$ by (5). For the diagonal $H_{jj}=s_j(p_j\cdot x_j)I$, replacing it by $s_j I$ on $v_j$ costs $C\xi d$ by the cap comparison on $a_j$, the summed variance of $v_j-a_j$ and (5). The bound $\|Hv\|^2\le C\xi d$ of HR195 (5) and bounded degree now give (4).

If a sequence has $\|v\|^2$ comparable to $d$, (5) makes $\|(s_i v_i)_i\|^2$ comparable to $d$ as well. The score sum in (4) then has this order. No such premise is used in (1)–(4). None of these conclusions provides the needed physical contraction or an interacting total match or simple vacuum. Independent and formal checks remain open.

[Finite controls](chaos196.py) compare two round-sphere quadrature orders for the exact tangent projection, the mixed score including its pole component and the sign in density conjugation. A matrix test removes one of the two mixed directions. These tests do not verify the asymptotic bound or physical scaling.
