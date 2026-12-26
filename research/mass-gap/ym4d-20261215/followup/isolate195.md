# IR195. The response to one unstable direction on the actual Wilson transfer

26 December 2026 UTC. This gives a sufficient physical loss test with a **larger derivative penalty** on every strongly unstable patch, including a single negative direction. Its proof uses the transfer prediction, even when the survivor is selected after an arbitrarily long wait. It does not bound the fraction of the gradient of an arbitrary classical eigenfunction there. See [CW195](critic195.md) for the problem with conditional exactness. Working argument, without independent or formal verification.

## 1. What is gained

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, $V=\sum_p(1-\operatorname{ReTr} U_p/2)$, density proportional to $e^{-\beta V}$ and the unit quaternion metric. Let $P$ be the stationary Markov transform of the physical transfer on a spatial torus of side $s$. It uses both spatial halves, the integration over temporal links, and division by the actual Perron value. Use the invariant space of its stationary row law. On ordinary circles of length $N$ use the full scalar operator $A=-\mathscr L$ of [HW194 (1)](force194.md).

Write $L=\log(2+\beta)$. With sufficiently large absolute constants, take
$$
 0<t\le1,\qquad \beta t^3\ge C_* L^4,\qquad
 R=\lceil K L/\sqrt t\rceil,\qquad
 \alpha=K' L^2/t^2,\qquad \varepsilon=\alpha R^2/\beta\le1.
$$
One first fixes $K$ and $K'$ sufficiently large, then $C_*$. Assume $s\ge100R$ and $b\ge R$ an integer. All $N$ below can be taken arbitrarily large at these fixed parameters. At link $i$ let $A_i$ be the event that the principal Hessian of **unscaled** $V$ on the links based within maximum coordinate distance $R$ of its base has minimum eigenvalue $\le-t$. In particular the event can be caused by just one negative direction in a much smaller neighborhood.

For every centered invariant unit row function $f$ set $q=\|P^b f\|^2$, $d=4\beta(1-q)/b^2$. Use the smoothed, averaged bond prediction $U$ from [GD119 (7)](singular119.md), with the **same** stationary functions evaluated on the first $b$ bonds of the ordinary circle. Define
$$
       F=(I+A/\alpha)^{-1}(U-E_N U),\qquad v=\nabla F .
$$
Here $E_N$ is the ordinary periodic expectation. Then
$$
 \begin{split}
 \liminf_{N\to\infty}\|F\|&\ge \sqrt q-\sqrt{d/\alpha},\\
 \limsup_{N\to\infty}\|v\|^2&\le d,\\
 \limsup_{N\to\infty} E_N\sum_i 1_{A_i}|v_i|^2&\le C\varepsilon d .
 \end{split}                                                     \tag{1}
$$
The quantifiers include $f=P^w g/\|P^w g\|$ for every centered $g$, arbitrary integer $w\ge0$ and nonzero denominator. No prior overlap lower or multiplicity factor occurs. At fixed $t$ the new fraction of the **allowed** Dirichlet cost is $O(\log^4(2+\beta)/\beta)$. The actual cost $\|v\|^2$ might be much smaller than $d$.

Consequently one can use the following sufficient lower bound in place of the unweighted long-circle lower in GD119. At inverse spacing $m\to\infty$, $s/m\to\infty$, $\beta\to\infty$, take $b=\lceil mh\rceil$ for fixed $h>0$, with the above scales and $\beta/(\alpha b^2)$ bounded. On arbitrarily long ordinary periods at each fixed cutoff and size, seek a uniform $c>0$ such that every smooth invariant scalar $B$ satisfies
$$
   E_N\sum_i (1+\varepsilon^{-1}1_{A_i}) |\nabla_i B|^2
                  \ \ge\ (c\beta/b^2)\operatorname{Var}_N B.       \tag{2}
$$
This lower remains open. It allows a diverging weight even on **single** unstable directions. Applied to (1) it gives
$$
 \sqrt q\le\left(2\sqrt{\beta/(\alpha b^2)}+2\sqrt{(1+C)/c}\right)\sqrt{1-q}.
$$
This would give a uniform loss on the entire finite vacuum complement. Given a common strongly continuous limit on a total matched family with constants identified, [SP192 §2](spectrum192.md) passes the resulting uniform lower edge and simplicity there. Neither totality nor an interacting nonzero match is established here.

## 2. The same prediction under many slab conditionings

Set $a=P^{\lfloor b/2\rfloor} f$. On a bond, $u_a$ is the Gaussian average of the posterior prediction of $a(X)$ at the noisy midpoint of the transported rows, with noise covariance $I/(4\beta)$ as in GD119. Thus $U=b^{-1}\sum_{j=0}^{b-1}u_a(W_j)$. In the stationary law $E U=0$, $\|U\|^2\ge q$, $\|\nabla U\|^2\le d$ by GD119 (7). At the fixed parameters these moments converge on longer circles by trace-norm Perron convergence on the unused arc. The bond functions are smooth and bounded there, even for $L^2$ inputs by Gaussian smoothing and compactness. Scalar spectral calculus gives $\|v\|^2\le\|\nabla U\|^2$ and $\|F-(U-E_N U)\|^2\le\|\nabla U\|^2/\alpha$. This proves the first two bounds.

Divide time into intervals of lengths $R$ to $2R$, and let $S$ range over the corresponding time slabs extended by $5R$ on both sides, including all links based there. Use expectation given the exterior of $S$ and put
$$
       V_0=\sum_S\|U-E_N[U\mid S^c]\|^2.
$$
For any such partition,
$$
                    \limsup_N V_0\le C R^2 d/\beta.                \tag{3}
$$
Indeed in stationarity the predictions given either end row of a bond are $Pa$ there. The conditional mean square error averaged over one row is at most $\langle a,P(1-P)a\rangle$ by Jensen on the midpoint, using GD119 (6). Moving that predictor by $j$ rows costs $2\langle Pa,(I-P^j)Pa\rangle\le 2j\langle a,P(1-P)a\rangle$ in squared norm. By the scalar inequality in GD119 (7), $\langle a,P(1-P)a\rangle\le(1-q)/(2b)$. Thus each impacted summand can be replaced by $Pa$ on the same nearby exterior row with squared error at most $C R(1-q)/b$. There are at most $CR$ impacted terms per slab. Leave the untouched terms alone and use Cauchy. At most $C b/R$ slabs meet the prediction, giving (3). At fixed parameters only finitely many relative positions are used, so the convergence applies even with a moving partition. This is an upper via a particular exterior comparison function, without passing conditional kernels to a limit.

## 3. Cutting off the spatial and time components

In all four coordinates use intervals as above. For a cell $B$ let $J$ be the links based within distance $R$ of $B$, $M=[-\lambda_1(D_J)]_+$, $D_J=(\operatorname{Hess}V)_{J,J}$. Write $r_i$ for maximum coordinate distance of the base of link $i$ from the enlarged box of $J$. Choose a scalar
$$
         \chi=\exp[-\kappa(t-M)_+],\qquad \kappa=20 L/t .
$$
In the product metric $|\nabla\chi|\le C\kappa\chi$ almost everywhere by the sparse matrix derivative bound [HC195 (2)](columns195.md) and min-max. We use Lipschitz multipliers in the form domain by approximation. Let $p_i$ be one up to $r_i=R$, decrease linearly to zero at $2R$ and vanish beyond. On each time interval group the spatial cells into a bounded number of colors so their $4R$ enlargements have no common links or adjacent link bases within a color. This follows by bounded degree. Let $W$ run over the resulting groups, with multiplier $w_i=\chi p_i/2$ in each contributing box and zero elsewhere. It acts diagonally on one-form components. Only the corresponding time slab $S$ is used. Put
$$
       X=\sum_W\|Wv\|^2,\qquad Y=\sum_W Q(Wv),\qquad
       Z=\sum_B E_N\chi^2\sum_{R-2\le r_i\le 2R+2}|v_i|^2 ,
$$
where $Q$ is the full one-form Hodge energy. By interlacing $E_N\sum_i1_{A_i}|v_i|^2\le4X$. Multiplicity of all enlarged cells at any component is bounded by an absolute constant.

Write $g=\nabla U$, $D_0=\|g\|^2$. Gradient intertwining gives
$$
                       (\mathcal H+\alpha)v=\alpha g .            \tag{4}
$$
We first show
$$
              Z\le C\left((\alpha/(\beta t))^2+
                                       (2+\beta)^{-8}\right) D_0 . \tag{5}
$$
This step needs the full conditional Hodge positivity, even though the marked matrix reads only a local patch.

For one cell let $z_i=\chi l_i v_i$, with a deterministic cutoff $0\le l_i\le1$ supported at $0<r_i<3R$. By [HC195 (4)](columns195.md), since $|J|\le C R^4$ and $\beta t^3\ge C_*L^4$,
$$
 Q(z)\ge c\beta t\|z\|^2-C\beta t(2+\beta)^{-20}
                       E_N\sum_{r_i\le3R}|v_i|^2.
$$
On $M\ge t/2$ the cost in HC195 is at most $\beta t/4$, and elsewhere $\chi^2\le e^{-\kappa t}$. The conditional form on the complement makes no sign assumption on that complement.

For any real component multiplier $a_i$ the localization identity of [HW194 (2)](force194.md) reads
$$
 Q(av)-\operatorname{Re}\langle a^2v,\mathcal H v\rangle
   = E_N\sum_i|\nabla a_i|^2 |v_i|^2
   -\tfrac\beta2 E_N\sum_{i,j}(a_i-a_j)^2
                     (\operatorname{Hess}V)_{ij}(v_i,v_j).        \tag{6}
$$
Take $a_i=\chi l_i$. Enlarge the annulus in $Z$ by $jD$ at both edges, $D=\lceil K_0/\sqrt t\rceil$. Take $l$ equal to one on this annulus and falling to zero within $D-2$ further layers. A face changes $r$ by at most one. The second error in (6) is bounded in absolute value by $C\beta D^{-2}$ times the $\chi^2$-weighted energy of $v$ on the next annulus. The first is at most $C\kappa^2\|z\|^2$, absorbed by $c\beta t\|z\|^2/4$. By (4) the source costs at most another $c\beta t\|z\|^2/4+C\alpha^2 D_0(B)/(\beta t)$, where $D_0(B)$ is the sum of the squared norms of $g_i$ within $3R$ of $J$. Choose $K_0$ sufficiently large. Summing gives, for the enlarged versions $Z_j$ of $Z$,
$$
    Z_j\le \tfrac12 Z_{j+1}+
       C\big((\alpha/(\beta t))^2+(2+\beta)^{-20}\big)D_0.
$$
Bounded multiplicity and $\|v\|^2\le D_0$ bound the final annulus by $CD_0$. Choose $K$ sufficiently large after $K_0$ to fit at least $12 L/\log2$ iterations before adding $R/2$ layers. This proves (5).

## 4. Pairing without a spatial volume loss

With $J_0=C(\kappa^2 X+\beta R^{-2} Z)$, (6) gives
$$
              Y+\alpha X\le
              \alpha\sum_W\operatorname{Re}\langle g,W^2 v\rangle+J_0.
$$
In addition,
$$
                        \sum_W Q(W^2v)\le Y+C J_0 .               \tag{7}
$$
Indeed split $Wv$ by the two multipliers $W$ and $(I-W^2)^{1/2}$. Their squares sum to one. The second form is nonnegative. Both derivative costs and adjacent differences of the square root are controlled by those of $w$ since $0\le w\le1/2$. In (6) the common factor $\chi$ at adjacent components in one box leaves only the slope of $p$ on the enlarged annulus. At an edge of support use the same $\chi$ on the zero side. Different active boxes of one color cannot share a face. These facts give (7).

The weighted divergence $\nabla^*W^2v$ has squared norm at most $Q(W^2v)$ and zero mean given $S^c$. The latter follows by testing against all smooth functions of the exterior, since the component support lies in $S$. This holds even if $v$ reads the entire torus. Therefore Cauchy and (3) give the finite bound
$$
        Y+\alpha X\le C\alpha\sqrt{V_0(Y+C J_0)}+J_0.
$$
There are only boundedly many colors per time slab. Taking divergences of **all** the disjoint spatial pieces together is essential. Summing a full slab variance separately for each spatial cell could cost the spatial volume. Young's inequality and $K'$ large enough to absorb $C\kappa^2 X$ give
$$
       X\le C\alpha V_0+C\frac{\beta}{\alpha R^2} Z .
$$
In (5), $\alpha/(\beta t)=\varepsilon/(R^2t)\le\varepsilon$ and $(2+\beta)^{-8}\le\varepsilon^2$. Using (3) proves the last part of (1).

## 5. Scope and adverse tests

This is a bound on the cost of a witness constructed from an actual survivor. A first conditional gradient on the [sheets](critic195.md) can concentrate entirely on the line, and any fixed polynomial penalty can leave its conditional Rayleigh quotient exponentially small. A proof of (2) must therefore use exterior derivatives or the actual unconditional law. There is no inversion of the restricted curvature quotient of [RP194](restrict194.md). On the massive Gaussian comparison of GD119 the marks are absent and (2) holds for $a=A_0/m$ at fixed $A_0>0$ since the lowest precision is $2\beta(\cosh a-1)$. For $ma\to0$ the same test fails and $q\to1$ on the first linear mode. A separate static sign has zero continuous gradient and violates (2). Thus (2) still detects arbitrarily slow or frozen sectors. Neither (1) nor the exclusion of connected islands alone detects them.

For independent Wilson copies take the sum of the actions and the joint invariant row transfer divided by the product of Perron values. The proof uses the same time slabs across **all** copies and the same coloring in each. The conditional complementary form, the degree bounds, the overlap count per link, and the Hermite estimate of GD119 are unchanged. Extra copies cost extra transfer factors and their log heats add. Repeating a measurement on one field does not produce these conditional products. This proof uses no simulation or independent estimator.

Next use the enlarged coefficient in (2) to transport derivatives past isolated saddles, and bound the long weak modes outside their neighborhoods. A lower of the required size on the restricted witness family in (1) would suffice as well. [Finite checks](isolate195.py) test the signed localization error, divergence pairing, disjoint grouping, scale choices and the gapless comparison. They do not verify the Wilson lower or the matching assumptions.
