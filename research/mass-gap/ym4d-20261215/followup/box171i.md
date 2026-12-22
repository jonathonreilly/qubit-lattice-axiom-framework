# BX171i. A fixed Wilson neighborhood and the massless comparison by radius

22 December 2026 UTC. OpenAI Codex. Working estimates, independent review open. Use the two experiments and periods of [OL171i](link171i.md), $n=2j$, $a=j-k$, $b=j+k$, $1\le k\le j/2$. Keep the link being tested out of every conditioning record.

## 1. Only the six incident faces

In the ordinary Wilson setting let $\Delta_{\rm star}$ use only the other links of the six incident plaquettes, on the circle with two copies of the $a$-arc. Under [NP171i (1)](near171i.md) with $u=\min(1,k/J)$ we have
$$
 \boxed{\quad \Delta_2\ge\Delta_{\rm star}
      \ge c(J_{a|b}/\beta)^2
      \ge c J^{-8}u^2 e^{-Cn/J} .\quad}                             \tag{1}
$$
Here $J_{a|b}=M_a-M_j$ is the signed quantity in [ER171i §2](erase171i.md), and $J$ alone is the dyadic spatial length. In particular in the range $s\ge n$, $\beta\ge n^2$, large $n$, we get $c k^2 n^{-10}$ uniformly in $k$, by taking the dyadic floor of $n/64$.

For the middle inequality of (1) move just the chosen link by the geodesic map of ER (2) with the first step's starting score on that link. The entire map, reference conditional density and Jacobian are functions of the link and its star. Thus the same entropy inequality uses just $\Delta_{\rm star}$. The linear term averaged under the tilt is $J_{a|b}$ by integration by parts on the full duplicate law and transitivity. The quadratic price is at most $C\beta^2$ times the parameter squared because the first step has its ordinary circle marginal. Use the same parameter as in ER.

For the last inequality use the direction in NP (4). In a box it has squared length at most $CJ/\beta$, and its scalar prediction loss $A_*$ is the mean square of this field applied to the **difference** of the first-step predictors at $a$ and $j$ along the ordinary circle. By conditional projection, the total mean square of that vector difference on the row is $NJ_{a|b}$. Pack disjoint boxes and apply Cauchy in each:
$$
            J_{a|b}/\beta\ge c J^{-4}A_*
                        \ge c J^{-4}u e^{-Cn/J}.
$$
This needs only the second moments in NP §§2–3. No operator inverse or extrapolation of the volume is used. Note the stronger lower at radius $12J$ in OL (2).

## 2. How much can the box help in a massless model?

Use instead the separate real scalar nearest-neighbor lattice of [GF170i](free170i.md), with its mass $s^{-1}$, taking space to infinity first. The site at time zero replaces the tested link, the eight neighbors replace the face star, and all other sites in the maximum-distance box of radius $R$ are observed. The second box, when used, is centered at the same spatial site at time $a$ on the duplicate circle. Write $\delta_R,\delta_R^+$ for these spatial limits. Then for large $j$, all indicated $k$ and all integers $R\ge1$,
$$
 \boxed{\quad \delta_R\asymp \frac{k^2\min(R,j)^4}{j^{10}},
 \qquad \delta_R^+\asymp \frac{k^2\min(R,j)^2}{j^8},
 \qquad \delta_{\rm star}\asymp k^2 j^{-10} .\quad}                 \tag{2}
$$
All comparison constants are absolute. The powers at fixed radius and at radius comparable to the period agree with the **lowers** (1) and OL (2) for one box in the Wilson range $s\ge n,\beta\ge n^2$. No Gaussian approximation to the Wilson distribution is assumed.

### The score as a measured Gaussian vector

Use $P$ for the ordinary $2a$ circle and $Q$ for the duplicate law of the scalar field. In a real orthogonal spatial basis let
$2(\cosh\omega-1)=s^{-2}+4\sum_i\sin^2(\theta_i/2)$.
Use probability measure $d\theta/(2\pi)^3$ in the spatial limit. The covariance comparison
$$
                 \tfrac12 C_P\le C_Q\le\tfrac32 C_P                 \tag{3}
$$
holds on the entire field. For the two endpoints the ratios on normalized sum and difference modes are $1\pm\sinh(k\omega)/\sinh(j\omega)$ in some order, by [GF (1)](free170i.md) with lengths $a,b$. The absolute deviation is at most $k/j\le1/2$. The remaining coordinates are linear interpolations plus independent centered bridge noise of the same covariance under both laws, proving (3).

Let $v$ be the derivative of $\log(dQ/dP)$ at site $(0,0)$, $D$ the observed sites **including** that site for the moment, and $f(y,t)=E_Q[v X_{y,t}]$. For any of these records, the mean conditional divergence at the chosen site is comparable to
$$
 E_Q|E_Q(v\mid X_D)|^2=f_D^T(C_Q)_{DD}^{-1}f_D
       \asymp \min_{g|_D=f_D}\langle g,C_P^{-1}g\rangle .           \tag{4}
$$
Indeed the projected score is the score of the marginal ratio on $D$, hence the derivative of the one-site conditional log ratio. The reference conditional has precision $l=8+s^{-2}$ since all neighbors are present. If $t_0$ is the conditional variance ratio and $d_0$ the conditional mean difference, twice the divergence is $t_0-1-\log t_0+l E_Q d_0^2$ after averaging. The projected score square is $l[(t_0-1)^2/t_0+l E_Q d_0^2]$. By the Schur complement and (3), $t_0\in[1/2,3/2]$. This proves comparability. Linear regression, (3) and the Schur complement give the rest of (4). The energy on the right is the sum of squared nearest-neighbor differences plus $s^{-2}\sum g^2$.

In spatial frequency, at temporal distance $0\le t\le a$ on either arm,
$$
 \widehat f(\theta,t)=
       -\frac{\sinh(t\omega)\sinh(k\omega)}
                     {\sinh(a\omega)\sinh(j\omega)} .                \tag{5}
$$
In fact the endpoint log derivative of the length-$i$ kernel is
$\sinh\omega[-\coth(i\omega)x+\operatorname{csch}(i\omega)z]$ in one mode. Its difference in order $b$ minus $a$ has zero covariance with $x$ under $Q$ by symmetry of the original two directions at $x$. Its covariance with $z$ is $-\sinh(k\omega)/\sinh(j\omega)$ by the original $n$-circle covariances
$\operatorname{Var}(x)=\coth(j\omega)/(2\sinh\omega)$ and
$\operatorname{Cov}(x,z)=\cosh(k\omega)/(2\sinh\omega\,\sinh(j\omega))$.
Interpolate conditionally on $x,z$ to obtain (5). In particular the entire starting row has zero covariance with $v$.

At fixed $j,k,R$ the finite covariance matrices converge by frequency summation. The singularity is at worst $C_j(s^{-2}+|\theta|^2)^{-1}$ by the one-row formulas and (3). The zero frequency has weight $s^{-3}$ and the remaining shells are integrable in three dimensions. Lower eigenvalue bounds for fixed restrictions follow from the bounded reference precision and (3). Thus one may use the finite-torus energy comparisons and then pass to the limit for fixed records and compactly supported trial functions. For the upper with a full record the one-site unprojected score square in the limit is
$$
 \int 2\sinh\omega\,\coth(j\omega)
             \frac{\sinh^2(k\omega)}{\sinh(a\omega)\sinh(b\omega)}
                        \frac{d\theta}{(2\pi)^3}\le C k^2 j^{-6} .   \tag{6}
$$
This is the mode computation of GF (1). Use $\omega\asymp|\theta|$, $k\le j/2$ and rescale by $j$.

### Spatial and temporal extent

For a sufficiently small fixed $c_0>0$ and $1\le R\le c_0 j$, (5) gives on $|t|\le2R$ about zero
$$
 |f(y,t)|\le C k |t| j^{-5},\quad
 |\nabla_t f|\le C k j^{-5},\quad
 |\nabla_y f|\le C k |t| j^{-6}.
$$
On the corresponding box about $a$, the respective bounds are $C k j^{-4}$ and $C k j^{-5}$ for either first difference. Here the differences use adjacent points within these ranges. To see the bounds, put $z_0=j\omega$. For $z_0\le1$ the multiplier near zero is bounded by $C k |t|/j^2$, and near $a$ by $Ck/j$. For $z_0\ge1$ use $\sinh u\le u e^u$ on the two small numerator factors near zero and on the $k$ factor near $a$. The resulting bounds have the same prefactors times a fixed polynomial in $z_0$ times $e^{-c z_0}$. A spatial difference adds at most $Cz_0/j$. A temporal difference replaces $\sinh(t\omega)$ by a difference bounded by $C\omega\exp((|t|+1)\omega)$, using distance to the starting row along the arm. Integration contributes $O(j^{-3})$. At $y=0$ the single sign and the shell $1/2\le z_0\le1$ give the matching absolute lower at $t=R$ and at $t=a$. The spatial difference bounds extend these lowers, with the same negative sign, to $|y|_\infty\le R$ by decreasing $c_0$.

In (4) cut off $f$ separately on the two boxes, equal to one times $f$ inside radius $R$ and zero outside $2R$, with cutoff differences at most $C/R$. The boxes are disjoint. The near energy is $O(R^4 k^2 j^{-10})$ and the far one $O(R^2 k^2 j^{-8})$ by the displayed bounds. For a one-box lower keep the $R$ temporal edges from $0$ to $R$ for each of the order $R^3$ spatial sites. Any extension pays at least $|f(y,R)-f(y,0)|^2/R$ on each such line. A single temporal edge alone proves the star lower, and its upper follows from the unit box.

For a two-box lower average $X_{y,a}$ uniformly over $|y|_\infty\le R$. Its covariance with $v$ has magnitude at least $c k j^{-4}$. Its variance is at most $C/R^2$. Indeed by (3) the spectral density on that row is bounded by $C(|\theta|^{-1}+j^{-1}|\theta|^{-2})$. Integrate directly below frequency $1/R$ and above use the maximum $CR$ times the squared averaging weights summed in space, $O(R^{-3})$, by Parseval. Cauchy for the projection in (4) gives the desired lower. For larger radii use monotonicity at $\lfloor c_0 j\rfloor$ and (6). This proves (2).

This control has positive spectral measure reaching arbitrarily close to zero by the single-site covariance in GF §2. In particular testing only a fixed star, even decay of order $j^{-10}$ at $k=1$ is compatible with masslessness. The conditional rate on the interacting Wilson trajectory is still unknown.
