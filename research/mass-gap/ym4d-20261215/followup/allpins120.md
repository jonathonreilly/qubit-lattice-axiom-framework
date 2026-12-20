# AS120. The seven-link star at arbitrary pins, with a weighted defect

20 December 2026 UTC. Same-lineage working proof. Use the exact Wilson path, metrics and exterior conventions of [PS120 §1](pins120.md). Here the open set restriction is dropped at the price of an exponentially small error **per star**. No lower on the collective loss or interacting matching follows.

## 1. Statement

Keep $T$ as there, and enlarge the two moving spatial rows to all links incident on any of the seven sites. Denote these $72$ spatial links by $Y$, and write $W=T\cup Y$. Then for $\beta\ge2$,
$$
 E\operatorname{Var}(U\mid T^c)
 \le \frac C\beta E\sum_{e\in W}|\nabla_e U|^2
                   +Ce^{-c\beta} E\operatorname{Var}(U\mid W^c).       \tag{1}
$$
All constants are absolute. The pin average includes the actual weight of every $Y$. One may first condition on $W^c$. The two adjacent spatial rows must then have their full Wilson weights. Extend a stationary interval on both sides first, preserve its actual Perron factors, or work under a [WW119](window119.md) prefix outside these rows. The same seam convention covers the neutral path. For the pins of PS120, use its zero-defect bound instead.

## 2. Conditional maxima and instability

Freeze the exterior and write $\Phi$ for the sum of the incident Wilson half-traces. At a given $y$ use fixed vertex gauges making all twelve inner spatial links identity, retaining these gauges when differentiating. For the $T$-dependence this gives
$$
               \Phi=K(y)+\sum_a (u+H_a)\cdot x_a ,
$$
with six unit spokes and five exterior staples per spoke. We first determine where a critical point in $T$ can avoid a positive Hessian direction in $W$.

If $x_a$ is antiparallel to a nonzero field, it has an increasing second variation. If $u+H_a=0$, take a unit tangent perpendicular to both $x_a,u$ on the spoke and the same tangent times a small positive constant on $u$. The mixed term is positive to first order in that constant, the diagonal central term only quadratic. Otherwise
$$
  x_a=(u+H_a)/R_a,\qquad R_a=|u+H_a|>0,\quad
  t_a=1/R_a,\quad c_a=u\cdot x_a,\quad
  \sum_a t_a H_a=\ell u,\qquad \ell=\sum_a(c_a-t_a).
$$
The last equality uses central criticality. We prove there is an increasing direction if $\ell\le1/100$.

Take gauges also giving $u=1$. For each imaginary coordinate unit $w$ vary $u$ with velocity $w$ and each $x_a$ with velocity $t_a P_{x_a^\perp}w$. Write $x_a=c+v$ with $v$ imaginary, and suppress the index on $c,t$. The trace over the three choices of $w$ of the $T$ Hessian is
$$
             -3\ell-\sum_a t(1-c^2).
$$
Indeed a spoke contributes $-c+t|P_{x_a^\perp}w|^2$ per direction after combining the mixed and diagonal terms.

For each $w$, let $b$ be the mixed Hessian applied to this velocity, as a vector in the spatial coordinates $Y$. The trace of $|b|^2$ admits the following lower bound, summed over spokes,
$$
    4(1-c^2)+4(c-t)^2+2c^2(1-ct)^2+10t^2(1+c^2).                    \tag{2}
$$
For the two inner edges differentiate the gradients $\operatorname{Im}(u\bar x)$ and $\operatorname{Im}(\bar u x)$ of PS120 §3. The results are
$-w\times v\ \pm[(c-t)w+t v(v\cdot w)]$.
Taking squared norms and summing gives the first three terms. For each of the ten other spatial edges the only mixed face involving $T$ there uses this spoke alone. At fixed other links it pairs the spoke with an orthogonal image of that edge. The projected spoke variation thus loses at most one squared component. Its unprojected trace is $t^2(2+c^2)$, and the loss is at most $t^2$ by the operator norm. This gives the last term.

The spatial Hessian is bounded below by $-15I$. For each face bound the absolute second derivative by the squared sum of its moving speeds. Per spatial edge the two mixed time faces cost $2+1$. A spatial square through the origin has two inner and two outer edges. Charge coefficients $3,3,6,6$ to their squared speeds by weighted Cauchy. A spatial square away from the origin contains at most one of the seven sites, thus at most two moving edges, costing coefficient two. An inner edge meets four squares through the origin and an outer edge at most one. This proves the bound.

Choose spatial velocity $b/15$ for each of the three variations. This adds at least $|b|^2/15$ to its second derivative. Subtract $15t(1-c^2)+4(c-t)$ from (2). The result is $At^2-Bt+D$ with
$$
 A=14+10c^2+2c^4,\qquad B=11+8c-15c^2+4c^3,\qquad D=4+2c^2-4c.
$$
Here $4AD-B^2=88c^5-177c^4-8c^3+538c^2-400c+103\ge21$ on $[-1,1]$. To check it, on each half-unit interval put $c=(i+x)/2$ for $i=-2,-1,0,1$. The degree-five Bernstein coefficients are all at least $1687/80$ by [the rational expansion](allpins120.py). Explicitly, coefficient $k$ is $\sum_{j\le k} a_j\binom{k}{j}/\binom{5}{j}$ for ordinary coefficients $a_j$ in $x$. Thus the quadratic exceeds $1/5$ since $A\le26$. The total trace after the spatial variations exceeds
$$
               (4/15-3)\ell+6/75>0\qquad(\ell\le1/100).
$$
This test uses the actual two spatial rows. For the seven time links alone the trace can be negative.

## 3. Localization and restoring the conditional variance

At any critical configuration of the aligned form with $\ell\ge1/100$ the conditional maximizer in $T$ is unique. For unit $u'$,
$$
 \sum_a |u'+H_a|\le \sum_a R_a+\ell u\cdot(u'-u)
                    =\sum_a R_a-\tfrac12\ell|u'-u|^2
$$
by concavity of the square root on its affine argument $1+|H_a|^2+2H_a\cdot u'$. Each $t_a\le6$ since their sum is at most six. The spoke Hessian is uniformly negative, and the central Schur complement on a unit tangent $w$ equals $-\ell-\sum_a t_a(x_a\cdot w)^2$. Thus the entire $T$ Hessian is uniformly negative there by compactness. The critical centers in this range, including their pins, form a compact set.

At every pin with such a center take a fixed small normal ball about it in $T$. Its conditional complement has mass at most $Ce^{-c\beta}$ by uniform strict separation from the maximum and the lower bound on the mass integral in a smaller ball. Inside, the conditional Poincaré cost is $C/\beta$. Indeed in normal coordinates the radial derivative of $\Phi$ is at most $-c t$ at radius $t$. Apply the cap argument of PS120 §2 in dimension 21, replacing the radial volume factor by one comparable to $t^{20}$. The same ratio estimate follows by absorbing the twentieth power into the Gaussian decrease for radii starting at $1/(2\sqrt\beta)$. For bounded $\beta$ use product Haar comparison.

Call all remaining points bad, including all $T$ values at pins without such a center. Every point in the closure of the bad set has either a nonzero $T$ derivative or a positive second variation in $W$. Indeed an aligned critical center with $\ell>1/100$ persists smoothly for nearby pins by the invertible conditional Hessian, so it is outside that closure. Equality is covered by §2. The relevant exterior and $W$ variables belong to a fixed finite compact product.

Here are details of the error estimate. Use finitely many product coordinate boxes covering that closure, including the exterior as parameters. In each choose one fixed coordinate direction in $W$ such that on a slightly larger box either the first derivative is bounded below by a positive constant or the second derivative is. Use geodesic normal coordinates at the original point of each chart to transfer the Hessian assertion. In the second case choose one of the two signs at each starting point so the initial derivative is nonnegative. Along straight segments of uniform length $a>0$ in these charts, $\Phi(z_s)\ge\Phi(z)+c s^2$ for $0\le s\le a$. The map at each $s$ consists of at most two translations per chart with bounded density change for the volume element. Thus for any $f$,
$$
 \|1_{\rm bad}f\|_2\le C e^{-c'\beta}\|f\|_2+
        C\int_0^a e^{-c'\beta s^2}ds\,\|\nabla_W f\|_2 .
$$
This follows by writing the value as the endpoint value minus the integrated derivative and applying Minkowski in the original weighted law. The finite cover and chart constants are uniform in the exterior.

Take $f=U-E[U\mid W^c]$. At a pin with a ball subtract its conditional ball mean. The contribution inside is bounded by the local Poincaré estimate. Outside it costs at most twice the bad squared norm plus $Ce^{-c\beta}$ times the full squared norm, by Cauchy on the conditional ball and the mass ratio. At pins with no ball use zero as comparison. Squaring the last display proves (1).

## 4. How much is left to pay

For a sequence of gated or full star projections, let $a_T$ denote the sum of their original squared residuals as in PS120 §5. For one visit per translated star, (1) gives
$$
 a_T\le C\mathcal E(U)/\beta+Ce^{-c\beta}\sum_T E\operatorname{Var}(U\mid W_T^c).
$$
A direct replacement of every conditional variance by $\|U\|^2$ pays the number of stars. The projection estimate allows the displayed costs times the maximal visit count in arbitrary order. The upper bound does not imply that these updates actually contract the survivors. The polynomial auxiliary control of [PA120 §1](pair120.md) would absorb the defect if available uniformly for $W$ in place of the pair. Its connected-superlevel argument uses a two-dimensional projected disk and does not supply this larger-block assertion. The derivative test in §2 alone does not determine connectivity of the maximizing configurations of the full block. No running of $\beta$ or compensation for the number of stars is assumed.

[Python 3 checks](allpins120.py) test the polynomial, incidence and mixed derivatives. They do not verify the global lower or its scaling.
