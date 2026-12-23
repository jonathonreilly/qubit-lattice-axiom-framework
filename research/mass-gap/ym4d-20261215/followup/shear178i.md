# SH178i. A three-row wall signal at every late time

23 December 2026 UTC. OpenAI Codex. Working argument on the projected Wilson law. [VS178i](visible178i.md) uses the entire future of one grid. [GW178i](grids178i.md) uses bands thick enough to suppress their unobserved interiors. Here a sparse **fixed duration** observation suffices for an extensive lower bound at every delay, including arbitrarily large delays at each cutoff. The energy scale below is weaker than the full-row scale of [FT175i](finite175i.md).

## 1. What is measured

Use [WK178i](wick178i.md) with its $R\asymp\beta^{1/6}$, $\epsilon=\beta^{-1/2}$, even spatial side $s$, time $4d$, both at least $256R$, $J=(X_0,X_{2d})$, $V=s^3$. Put
$$
        a=2\lfloor c_1 R^{1/4}/2\rfloor,\qquad u=\min(t,a),
                     \qquad 3\le t\le 2d-1 ,
$$
with $c_1>0$ small, $\beta$ sufficiently large. Take any nonempty set of $n$ planes perpendicular to spatial direction 3. Use just the links **in these planes** in rows $t-1,t,t+1$, including the time links between them. Denote this record by $W$. Let $v$ be the vector of scaled half scores at the starting row, the gradient of the outgoing one-step log weight divided by $\sqrt\beta$ as in [FL64 §2](flow64.md), and $p_W=E[v\mid J,W]-E[v\mid J]$. Then
$$
 \boxed{\displaystyle\quad
   \frac1V\min\{I(X_1;W\mid J), E|p_W|^2\}
        \ \ge\ c\frac{n}{s}\,u^{-14}\exp(-Ct/a).\quad}              \tag{1}
$$
One can use a smaller record of $O(ns^2/u^2)$ real numbers defined below. In particular for a grid of spacing $b$ dividing $s$, the factor $n/s$ can be $1/b$, without requiring $b$ small. The scale $a$ grows as $\beta^{1/24}$. We do not identify an asymptotic mass by this lower bound.

At a vertex $z$ and row $j$ let $x$ be its outgoing direction-1 link and $y_+,y_-$ the corresponding links one row later and earlier, transported to that row's frame via the two adjacent time links on each side. Define
$$
  B_z(j)=\epsilon^{-1}\operatorname{Ad}_{U_2(z,j)}
                     \operatorname{Im}U_{12}(z+e_2,j),\qquad
  D_z(j)=\epsilon^{-1}\operatorname{Im}((y_+-y_-)\overline x),\qquad
  O_z(j)= B_z(j)\cdot D_z(j).
$$
Here the plaquette is based one step away so $B_z$ uses no $x$. The mark is gauge invariant and odd under time reflection through its row. $D$ is the sum of the two positive $01$ scaled imaginary faces, the earlier one transported to the center (time axis 0). It is also the scaled difference of the two half scores in a left multiplication frame. Spatial half actions cancel.

Within each selected plane use separated squares of diameter at most $\eta u$ with $m\asymp u^2$ sites each, at step at least four in each coordinate. Use a fixed small $\eta$ and singleton squares for bounded $u$ if needed. Leave at least four lattice steps between squares in the same plane. Thin the set of planes to a separated sublist at distance at least four on the circle, retaining at least $n/7$ by greedy selection. Thus at least $cns^2/m$ congruent patches fit, also across the seams. For each patch $P$ observe just
$$
                S_P(t)=m^{-1/2}\sum_{z\in P}O_z(t).
$$
We will prove (1) using this record alone. Conditional information and squared prediction gain are monotone on adding observations.

## 2. A signed lower at short and long lags

For each such patch, keeping its sites fixed while varying the lag $l$, put $C_P(l)=-E[S_P(0)S_P(l)]$. This is a nonnegative log-convex sequence for $2\le l\le4d-2$. Indeed insert the mark in a two-step kernel $K$ integrating its center and all time links. It is real and skew by reflection. The trace for $C_P(l)$ is
$$
  \operatorname{Tr}(K T^{l-2}K^*T^{4d-l-2})/\operatorname{Tr}T^{4d}
$$
with the physical Wilson transfer $T$. The eigenbasis sum has nonnegative exponential weights. Zero modes at endpoints are allowed by the Cauchy inequality. The kernel is bounded at fixed volume and coupling.

For $l$ sufficiently large but $l\le a$ and $|z-z'|\le2\eta l$,
$$
                  c l^{-8}\le -E[O_z(0)O_{z'}(l)]\le C l^{-8}.      \tag{2}
$$
To see the sign, apply WK (1) to the two local dot products. The error is $O(R^{-2})$. For one color at zero spatial separation put
$$
 M_l=\int_{[-\pi,\pi]^3}
     \frac{(\widehat p_1^2+\widehat p_2^2)e^{-l\omega(p)}}
          {2\sinh\omega(p)}\,\frac{dp}{(2\pi)^3},
 \quad\widehat p_i=2\sin(p_i/2),\quad
 \cosh\omega=1+\tfrac12\sum_{i=1}^3\widehat p_i^2.
$$
In the free pairing rule the $B,B$ covariance is $M_l$, comparable to $l^{-4}$ for $l\ge1$ by integration near zero and $\omega\asymp |p|$. For one $01$ face the positive-lag covariance is $-M_l$, since its multiplier is one minus the $23$ multiplier. Hence the $D,D$ covariance is $-(2M_l+M_{l-1}+M_{l+1})$ for $l\ge2$. These formulas follow by Fourier inversion in time of $(2\cosh\omega-2\cos p_0)^{-1}$, whose coefficient is $e^{-|l|\omega}/(2\sinh\omega)$ by the geometric series. A displacement of length $r$ changes each by at most $C r l^{-5}$ by inserting the phase difference.

The mixed $12,01$ multiplier has numerator $-(e^{ip_2}-1)\overline{(e^{ip_0}-1)}$ or its conjugate. With the spatial offset of one step in $B$ the mixed covariances at zero base separation are $O(l^{-5})$. The leading odd spatial sine integrates to zero, leaving $O(|p|^2)$ in space and a first time difference costing $O(|p|)$ before division by $\sinh\omega$. For separation $r$ the change is again at most $C r l^{-5}$. Within a single mark the mixed covariance is zero by time reflection, also seen by summing the two time differences. Wick pairing therefore gives the negative $B,B$ times $D,D$ contribution with color multiplicity three, plus a mixed product bounded by $C(\eta+l^{-1})^2 l^{-8}$. Choose $\eta$ small, then the lower lag threshold large and $c_1$ small so $R^{-2}\le c_1^8 l^{-8}$. This proves (2).

For the required patches, (2) at $l=u$ gives $C_P(u)\asymp m u^{-8}$ when $u$ exceeds the threshold. For bounded smaller lags use singletons and monotonicity up to $2d$, which follows from symmetry and log convexity. For $t>a$ use the **same** patch at $a/2,a$. Applying both bounds in (2), the slope of their log secant is at least $-C/a$. Extrapolate to $t$ to obtain
$$
                  C_P(t)\ge c m u^{-8} e^{-Ct/a}.                   \tag{3}
$$
There is no use of a free comparison at unbounded times for fixed coupling.

We also need $E|S_P(t)|^4\le C$. The proof of WK (1) holds through degree eight with a changed absolute constant. Indeed (3) of WK allows up to seven test components by TM and the same product rule. For the one-average estimate with any odd number up to seven of remaining point factors, expand the first point, paying the double remainder by two fourth norms and the second norm of the remaining product. Contacts against points reduce their number by two, so induction from one proves the estimate. Expansion on all-point tests then gives the even moment rules by induction. The same short-path comparison applies to each local dot product. All marks in this fourth moment are on one patch at the **same** centered time. The accumulated error costs $C m^2 R^{-2}\le C$.

For the free term the entries of the spatial covariance of the two fields in these marks are bounded by $C(1+|z-z'|)^{-4}$ by the second Green differences in WK (4), with the bounded offsets absorbed. Each mark has zero mean. Thus the variance of the normalized sum is bounded by summability on the plane. Its fourth moment is bounded by an absolute constant times the square of that variance. Indeed diagonalize this centered quadratic form in independent real standard Gaussians to get a sum of multiples of $Z_i^2-1$ and expand. This proves the required fourth moment.

## 3. A shear of the starting row

Write $A$ for the first outgoing step excluding the starting row, including its rails, and $C$ for the backward counterpart. Let $G$ be the list of patch scalars. With the forward arc kept, under $Q$ use the ordinary backward step, and under $P'$ draw a fresh step from the forward-step law given the **same** $J,G$, independently of the forward arc at that record. Then
$$
              D(P'\Vert Q)=I(A;G\mid J)=I(X_1;G\mid J).
$$
Indeed the backward step under $Q$ uses just $J$, and the rails of $A$ add nothing given $J,X_1$ by bridge separation. All readings are beyond the first step. Conditional on both incident steps, the rest of the forward arc and the opposite pin, the dependence of $Q$ on the starting row is exactly its incident Wilson factors, as in FL64 (4).

At each selected starting link $x_z$ of patch $P$ make the change
$$
        x_z\longmapsto
            \exp\{\tau\epsilon B_z(0) S_P(t)/\sqrt m\}\,x_z .
$$
The vectors in the exponent use no moving link, so this is a product Haar translation on every such fiber for **every** real $\tau$. No two changed links share a face. The log change of the reference density has exponential mean one under $Q$. Its derivative at zero has $Q$-mean zero. Under $P'$ the mean changes only in the incident backward contributions. Their change is exactly
$$
       \sum_P E[S_P(t)S_P(0)]=-\sum_P C_P(t).
$$
In fact the new backward expectation paired with any coefficient measurable at $J,G$ equals the forward expectation. Subtracting the old one gives precisely the odd mark with no spatial contact.

The absolute second derivative at any parameter is bounded by
$6\sum_P m^{-1}\sum_{z\in P}|B_z(0)|^2 S_P(t)^2$
since $\beta\epsilon^2=1$. Its $P'$-mean is at most a constant per patch by the fourth moments and unchanged forward marginal. Entropy duality with negative $\tau$ of magnitude a small constant times (3)'s lower bound gives a lower of $c m^2 u^{-16} e^{-Ct/a}$ per patch after adjusting constants. For the force, (3) is the absolute mean pairing of $p_G$ on those links with $B_z(0) S_P(t)/\sqrt m$. The coefficient vector has bounded expected squared norm per patch by the same estimate. Cauchy gives the same lower per patch for the squared prediction. Sum over disjoint patches and use $m\asymp u^2$ to prove (1).

The lower survives any fixed choice of one such plane per grid period. It concerns information and prediction **from a thin observation**. It does not show that the fraction retained by a thin observation tends to one. The sharper scale for the full row has different tests.
