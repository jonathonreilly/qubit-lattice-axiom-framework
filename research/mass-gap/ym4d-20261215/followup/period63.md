# PE63. Raw conditional forces on the doubled circle

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period63. Exploratory argument on the supplied action, starting from [8bcde9fa](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/8bcde9fa). Same-family self-check only. No empirical or framework input.

The pressure rate of [FR62](force62.md) is exactly the rate of a squared difference of two **unnoised** forces. Only some links are pinned. A particular order permits integrating every unresolved staple through a separate neighbor. This reduces the one-link Poincaré exponent even on rare prefixes. At small coupling one gets physical separation on *every* prefix. The required large-coupling decay remains open.

## 1. The comparison

Keep [CI62](circle62.md)'s isotropic four-dimensional pure SU(2) Wilson action $\beta\sum_p(1-\tfrac12\operatorname{ReTr}U_p)$, probability Haar, $\beta>0$, even spatial side $s\ge8$, even time period $B\ge4$, $N=3s^3$, $V=Bs^3$. Use the full symmetric positive transfer $T$ with spatial half weights and temporal integration as in [GA30](activation30.md). Set
$$
 G_B=\log\operatorname{Tr}(T/\|T\|)^B,\qquad
 D_B=2G_B-G_{2B}\in[G_B,2G_B].
$$
Let $U$ be the four spatial rows at successive intervals $B/2$ on an ordinary $2B$ circle. Let $P$ use two independent $B$ circles for rows $(0,1)$ and $(2,3)$ respectively. For $K=T^{B/2}$ the two numerators are $K_{01}K_{12}K_{23}K_{30}$ and $K_{01}^2K_{23}^2$. Cyclicity under $U$ cancels the expected logs of all four factors, giving $D(U\Vert P)=D_B$. No unknown ground energy enters this identity.

Order the $4N$ spatial links of these rows in advance. For link $i$ and an exact common prefix let $u,p$ be its two conditional Haar densities and set
$$
 d_i=D(u\Vert p),\quad
 j_i=\int u|\nabla\log u-\nabla\log p|^2,\quad
 J_{s,B}=\frac1{4N}\sum_i E_U j_i .
$$
Both scores are posterior expectations of the **same local function**, the three components in a unit invariant frame of $L_i=\nabla_i(-\beta\sum_{p\ni i}H_p)$, $H_p=1-\tfrac12\operatorname{ReTr}U_p$. Differentiate the unnormalized integral with prefix and current link fixed. The denominator normalizes over the current link so is constant in it. The two posteriors complete the full long circle and the appropriate short one respectively. Earlier pins on the other short circle are immaterial only for the latter. The chain rule gives $D_B=\sum_i E_U d_i$.

Write $A=1+\beta$, $c_*=6-\sqrt{26}$. For the order below let $k_i$ be the number of incident plaquettes whose other three links have not **all** been revealed before $i$. Then for every prefix and $R\ge1$, with absolute constants,
$$
 \boxed{\quad d_i\le C A^3 e^{k_i c_*\beta} j_i,\qquad
 j_i\le C A^2\big[(1+R)^2d_i+e^{-R}\big].\quad}                    \tag{1}
$$
The second holds for any order. For arbitrary orders the first with $C A e^{12\beta}$ in place of the coefficient follows from density oscillation and the ordinary sphere Poincaré inequality. In our order at most $s+2$ links per row have $k_i=6$ and possibly nonzero cost. Hence
$$
 D_B/s^3 \le C A^3 e^{5 c_*\beta}J_{s,B}+96(s+2)\beta/s^3,\qquad
 J_{s,B}\le C A^2[(1+R)^2 D_B/(12s^3)+e^{-R}].                       \tag{2}
$$
For a bound without the additive error replace 5 by 6. Each $d_i\le24\beta$ since any one-link density is a mixture of normalized linear tilts of length at most $6\beta$, hence lies between $e^{-12\beta}$ and $e^{12\beta}$. The oscillation of each density itself is at most $e^{12\beta}$ in ratio.

Take the upper limit in even $s$ first at each fixed $\beta,B$, then the upper limit of minus the log divided by $B$ along even $B\to\infty$, using $-\log0=+\infty$. Taking $R=B^2$ proves equality of the rates for $J$ and $D_B/s^3$, including infinite rates. This also bounds the average in CI62 (3) from above by (2) divided by $12aB$. No all-row score at noise time zero has been substituted for the prefix scores.

## 2. The reverse estimate with polynomial coupling cost

Take any prefix. For a unit imaginary quaternion $v$ and link value $x$, continue the rotation $e^{tv}x$ to a complex argument $t+ib$. For $|b|\le 1/(32A)$ each linear exponential term in either density has phase bounded in absolute value by $6\beta\sinh |b|<1/2$. Its modulus is at most $e^{6\beta(\cosh b-1)}$ times its real-argument value. The mixtures have positive real part and the principal square roots are holomorphic and periodic in this strip.

Put $f=\sqrt u-\sqrt p$. Then $\int |f|^2\le d_i$ by Jensen on the affinity, and $\int |f(e^{(t+ib)v}x)|^2 dx\le C$ on either edge of the strip. For fixed $x$ expand the rotation in the real angle $t$, with coefficients $f_n(x)$. Contour shift, Parseval and Haar invariance give
$$
 \sum_n e^{|n|/(16A)}\|f_n\|_2^2\le C,\quad
 \sum_n \|f_n\|_2^2=\|f\|_2^2,\quad
 \|\partial_v f\|_2^2=\sum_n n^2\|f_n\|_2^2.
$$
Split at $32AR$. The tail costs $C A^2e^{-R}$ by $y^2e^{-y/16}\le C e^{-y/32}$. Sum over the three quaternion axes. Since
$\sqrt u\,\nabla\log(u/p)=2\nabla f-f\nabla\log p$
and $|\nabla\log p|\le6\beta$, this proves the second half of (1). A uniform lower bound for a rare prefix probability is unnecessary.

## 3. Reveal order and a stronger one-link inequality

Use coordinates $0,\ldots,s-1$ and positive orientations. Within each row first process all nonwrapping layers, by direction $a=1,2,3$, then increasing base coordinate along $a$, then lexicographic transverse coordinates. Finish with the three wrapping layers in direction order, with the same transverse ordering. Rows may be interleaved preserving their own orders.

For each as yet unresolved spatial face in transverse direction $b$, either both $b$ edges are future or both have been read. They belong to the same $b$ layer. In the latter case the parallel opposite link is free, so select it. In the former case select the $b$ edge meeting the initial end of the current link for the first transverse axis, the terminal end for the second axis. For the two temporal faces select both parallel opposite links, which lie on unobserved rows. No two selected links share a plaquette. Parallel opposites have displacements differing by two unit steps. The two transverse families live at different $a$ coordinates. Within one such family the two selected links are collinear. A transverse edge can share a face with a selected parallel opposite only in its own signed face, where the choices are exclusive. Thus each selected link meets the current one just once and can be integrated separately.

If a nonwrapping link has a positive coordinate in an earlier direction, its negative face there is complete except for the link. For direction one all successive links build a forest, hence cost zero. For direction two the remaining case has first coordinate zero. The far endpoint belongs to a line of direction-one links with no direction-two links incident on it yet. Indeed this is the first crossing at the specified third coordinate in this layer, and earlier layers do not reach the far endpoint's line. Put an arbitrary gauge at that endpoint and transport it along the line so every pinned link there stays fixed. This rotates the new link transitively without changing any other earlier pin. Hence $u=p=1$. For direction three one may have both earlier coordinates zero once per nonwrapping layer. Count all $s-1$ such links as exceptional. In a wrapping layer every point except the transverse origin has at least one complete negative face, since its two transverse edges there are nonwrapping. This adds at most three exceptions.

**Recovery correction, 19 December 2026.** The initial argument assigned one constant gauge on a disconnected component. This conjugates its pinned links and can change them. A transported gauge works on a tree. Around a cycle it must commute with the based holonomy. The larger exceptional count above corrects the additive error in (2) and leaves its volume-first implication intact. See [the finite checks](period63.py) and [output](PERIOD63.txt) for the ordering, the obstruction with two imaginary units and the rational endpoint test of §4.

### Integrating the free neighbors

With the short-circle prefix fixed, condition further on all links except $x$ and its $k=k_i$ selected neighbors. Absorb the two fixed sides of each common face and any inversions by orthogonal quaternion changes of the corresponding neighbor. The conditional density of $x$ after those integrations is
$$
 p_0(x)\propto e^{\beta h\cdot x}\prod_{r=1}^k Z(\beta|g_r+x|),
 \quad Z(t)=\int_{S^3}e^{t y_1}dy,\quad |g_r|\le5 .
$$
Here $h$ is the sum of the resolved staples, **common** to all components. Each selected neighbor sees five further plaquettes. The original $p$ is a mixture of the normalized densities $p_0$. The same statement holds for $u$. We prove
$$
 \operatorname{Var}_{p} f\le C A^2 e^{k c_*\beta}\int |\nabla f|^2 p .       \tag{3}
$$

The input from [PF54 (6)](prefix54.md) concerns $G=|g|\le5$, $v=\min(G,1)\hat g$ (zero for $G=0$), $\kappa=5/\sqrt{26}$ and $\delta=2/3$. Put
$$
 C_g=\min_{|x|=1}\{|g+x|-\kappa v\cdot x+\kappa(v\cdot x)^2/4\}.
$$
The inequality there, maximized over the second argument of the difference, says
$$
 |g+y|-C_g\le c_*+\kappa[\delta(v\cdot y-1)+(1-|v|^2)/4]             \tag{4}
$$
for unit $y$, with uniform positive slack when $G\le3$. This scalar estimate and the local net argument are the only PF54 inputs. The projection onto the span of two free fields used there need not work for six.

### A common path for up to six fields

For one component write $F(x)=h\cdot x+\sum_r |g_r+x|$, $W=k\kappa$, $e=k^{-1}\sum v_r$, $b=k^{-1}\sum |v_r|^2$. The following **concave lower bound** depends only on the projections onto $h,e$:
$$
 Q(m)=h\cdot m+\sum_r C_{g_r}+W\left[e\cdot m-\frac{(e\cdot m)^2+b-|e|^2}{4}\right],\quad |m|\le1 .
$$
On the sphere $Q\le F$ since the variance of $v_r\cdot x$ is bounded by $b-|e|^2$. For every unit $y$,
$$
 F(y)-Q(y)\le k[1/2+2(1-\kappa)+\kappa/4]<k c_* .                  \tag{5}
$$
Indeed for $t=\hat g\cdot y$ the chord $\max(1,G)+\min(1,G)t$ lies below $|g+y|$ by at most $1/2$. The difference equals $\max(1,G)(\sqrt{1+r^2+2rt}-1-rt)$ with $r=\min(1,G)/\max(1,G)$ and is at most $\max(1,G)r^2/2$ by the square-root tangent. This bounds $C_g$ below by $\max(1,G)-(1-\kappa)$ and $|g+y|-\kappa v\cdot y$ above by $\max(1,G)+1-\kappa+1/2$. Use $(e\cdot y)^2+b-|e|^2\le1$.

Take two components indexed by $j$ and two arbitrary unit starts $y_j$. For both there exists a common $m$ in the unit ball with
$$
 \Phi_j(m)=h\cdot(y_j-m)+W[\delta(e_j\cdot y_j-1)-e_j\cdot m+
                  (|m|^2+1-|e_j|^2)/4]\le0 .
$$
Indeed given any probability weights on the pair take $m=E y_j$. By Young's inequality
$E[e_j\cdot(\delta y_j-m)]\le\delta(E|e_j|^2+1)/2-|m|^2/4$,
so $E\Phi_j(m)\le0$. The upper set of achievable pairs is closed by compactness and convex by the two convex functions. Strict separation from zero would give contrary probability weights. Lift this $m$ to a unit $x_*$ by moving perpendicular to $h,e_1,e_2$, possible in four dimensions. From (4) and $(e_j\cdot m)^2\le |m|^2$ one gets
$F_j(y_j)-Q_j(x_*)\le k c_*+\Phi_j(m)\le k c_*$,
with the stated slack if any of that component's fields has length at most three.

For each component interpolate the projections of $y_j,x_*$ onto $\operatorname{span}(h,e_j)$ by a straight segment. Lift to the sphere with residual along one fixed direction in the perpendicular subspace and rotate to the actual endpoints at fixed projections. This subspace has dimension at least two. The lifted segment is a circular arc of length at most $\pi$ and the two rotations together at most $2\pi$. By concavity of $Q_j$, (5) and the endpoint bound, the entire path satisfies $F_j(q)\ge F_j(y_j)-k c_*$, retaining uniform slack in the small-field case.

The sphere polar integral gives $Z(t)\asymp e^t/(1+t)^{3/2}$ by comparing $1-\cos\theta$ to $\theta^2$ and integrating $\sin^2\theta$. For fields longer than three both endpoint and path prefactors are comparable to $A^{-3/2}$. Otherwise the slack absorbs the worst polynomial loss. Thus along either path $p_j(q)\ge c e^{-k c_*\beta}p_j(y_j)$, also within distance $O(1/A)$ since $|\nabla\log p_j|\le6\beta$.

For clarity use a maximal $\epsilon$-net on the sphere, $\epsilon=1/(16A)$, with Haar means on balls of radius $3\epsilon$. Start at any two centers in the two components, follow the paths to the common nearest center to $x_*$, and erase loops. At most $C/\epsilon$ steps of length at most $3\epsilon$ suffice. Adjacent ball means have squared difference at most $C\epsilon^{-1}$ times the Haar gradient energy on the two balls by local Poincaré and their overlap. Cauchy, bounded overlap and the path estimate bound the squared difference from the common final mean by $C\epsilon^{-2} e^{k c_*\beta}\int |\nabla f|^2p_j/p_j(y_j)$ for each start (the denominator is a scalar). Weight centers by the masses of their nearest-center cells, at most $C\epsilon^3p_j(y_j)$, and sum over the two starts. There are $O(\epsilon^{-3})$ centers. The within-ball errors cost only $C\epsilon^2$ times the corresponding gradient energies by density comparability. Average over two independent components using half the squared difference of two independent readings for variance. This gives (3).

Finally $r\log r-r+1\le CA(\sqrt r-1)^2$ for $0<r\le e^{24\beta}$ by continuity at one and the log bound at large $r$. For $r=u/p$ the squared root difference integrates against $p$ to at most $2\operatorname{Var}_p\sqrt r$. Equation (3) applied to $\sqrt r$ proves (1).

## 4. A pointwise physical estimate for small coupling

For **any** order and $0<\beta<2/7$ put $\rho=\operatorname{arcosh}(2/\beta-6)$. For every prefix and every current value,
$$
 |\nabla\log u-\nabla\log p|\le C_\beta e^{-\rho B/2},
 \qquad D_B/s^3\le C_\beta e^{-\rho B}.                              \tag{6}
$$
The first bound concerns arbitrary common pins. [OA60](outside60.md) already covers a larger interval for an ordinary unconditional pressure estimate.

**Single link.** We extend the first bound of [OD57 (5)](outside57.md) from tilt $1.323$ to $12/7$. For a linear tilt $H e$ on the unit sphere, $|e|=1$, the covariance of a real chord 1-Lipschitz $f$ with $v\cdot x$, $|v|=1$, has absolute value at most $1/4$. Here are the details. Let $q_j(H^2)$ be the mean axial coordinate divided by $H$ for that tilt on $S^{j-1}$, continuously extended at zero. As in OD57 the sphere series
$Z_j=\sum_{l\ge0}(H^2/4)^l/[l!(j/2)_l]$
gives $q_j=Z_{j+2}/(jZ_j)=1/(j+H^2q_{j+2})$. Write $c=Hq_4$, and $a=Hq_6$ for the axial mean in the tilted unit four-ball (project the uniform five-sphere). Thus $H=4c+Hca$.

In the ball write $x=te+y$, with $y\perp e$, and $p_b(t)\propto e^{Ht}(1-t^2)^{3/2}$. Put $p_b(t)\tau(t)=\int_t^1(z-a)p_b(z)dz$. The useful sharper bound is
$$
 0\le\tau(t)\le K(1-t^2),\qquad K=(1+H/6)/5.
$$
Indeed $[p_b(K(1-t^2)-\tau)]'/p_b=HK(1-t^2)-(H/6)t-a$ is concave, nonnegative at $-1$ since $a\le H/6$, and nonpositive at $1$. It changes sign at most once in the interior. The primitive vanishes at both ends, and the case $H=0$ follows directly.

Extend $f$ to a chord 1-Lipschitz function on the ball by the infimum of its boundary values plus distance. Smooth by ordinary convolution after the same extension to all of space and pass to the uniform limit. For smooth extensions integration by parts at fixed $y/\sqrt{1-t^2}$ gives
$E_b[(t-a)f]=E_b[\tau(e-ty/(1-t^2))\cdot\nabla f]$,
where $E_b$ uses the tilted ball. The ratio of tilted volume to tilted area integrals of one is $q_4$ by divergence along $e$. Applying divergence to $e^{Ht} f (v-c(v\cdot e)x)$ and using $H=4c+Hca$ therefore gives the sphere covariance as
$$
 q_4 E_b[(v-c(v\cdot e)U_b)\cdot\nabla f],\qquad
 U_b=x+H\tau(e-ty/(1-t^2)).
$$
The axial mean of $U_b$ is at least $a$, its transverse mean zero and $|U_b|^2\le1+H^2K^2$ by maximizing at $|y|^2=1-t^2$. Since
$2a\ge2H/(6+H^2/8)\ge(H/4)(1+H^2K^2)\ge c(1+H^2K^2)$
for $H\le12/7$ (check the middle inequality at the upper endpoint), the vector multiplying $\nabla f$ has second moment at most one. This proves the claimed bound. Integrating the tilt derivative along segments and using Wasserstein duality on the compact sphere bounds the conditional chord transport cost by one quarter of the tilt-vector change.

**Common strip.** Center time at the current row, $d=B/2-1$. Condition additionally on the temporal links and on all spatial links outside $|t|<d$ in each circle. The two exterior draws may differ arbitrarily. In each interior strip change vertex frames by products of temporal links, starting from identity at the central row. This removes the temporal links there, rotates the two boundary rows and leaves every interior pin unchanged. No other marked row lies in the strip. In these variables each free link sees four spatial staples and two direct temporal neighbors. Every spatial staple is chord 1-Lipschitz in each of its three factors. Each tilt has length at most $6\beta\le12/7$.

Couple the two interior laws by updating one uniform free link at a time with an optimal conditional coupling, starting with any coupling of the correct laws. Each marginal stays fixed. An updated mean distance is bounded by $\beta/4$ times the sum of the twelve same-layer and two adjoining distances, counting fixed links as zero discrepancy and the exterior as at most two. This follows also with arbitrarily small additive error by a finite partition into small cells, coupling cell masses by a finite transportation program and then sampling within cells, followed by sending the mesh to zero. The barrier $w_t=2\cosh(\rho t)/\cosh(\rho d)$ equals two at the boundary and satisfies the interior equality since $(\beta/4)(12+2\cosh\rho)=1$. For $l>0$ free links the positive maximum excess of expected distances over this barrier contracts per random scan step by at least the fraction $(1-14\beta/4)/l$ (up to the mesh error). Thus the local mean differences can be bounded with $w_t$ by arbitrarily long scans. With no free links the exterior estimate suffices directly.

At fixed current link the force varies by at most $\beta$ times this same incident sum, by tangent projection. Its two conditional means differ by at most $4w_0$. Average over the two exterior laws after the comparison. Squaring, summing and using (1) proves (6). The argument contains no contraction assertion at $\beta\ge2/7$.

## 5. Replication and the decision

Choose a link uniformly among the $4N$ positions of the fixed order and draw an ordinary doubled history. Retain the prefix and current value. With these pins draw two fresh independent pairs of posterior completions, one long and one relevant short circle in each. For the two force differences $Z_1,Z_2$, the scalar $Z_1\cdot Z_2$ has expectation $J_{s,B}$ and absolute value at most $144\beta^2$. The same pair used twice would add conditional variances. Redrawing the pins separately would square the unconditional mean instead. No normalization by a tiny prefix probability is made in the statistic.

Under independent Haar and uniform draws with real weight tests, fill unpinned links by Haar, accepting with the full shifted Wilson weight. As there are six faces per site and $0\le H_p\le2$, the mean number of weight tests per trial is bounded by
$3e^{24\beta V}+2e^{12\beta V}$,
each with $O(V)$ work, even conditionally on the retained data for the posterior draws. With independent full trials $\lceil(144\beta^2)^2/(\eta\epsilon^2)\rceil$ suffice for absolute error $\epsilon$ at failure probability $\eta$ by Chebyshev. For comparison, revealing all $4N$ positions on the same outer history with fresh posterior pairs would cost one initial long draw plus $4N$ times two long and two short draws. Such readings at different positions share the outer history. They do not supply $4N$ independent trials.

**Decision.** At each fixed coupling try
$$
 \limsup_{s\to\infty} J_{s,B}\le e^{-(\gamma_\beta-o(1))B}
 \quad\text{along an unbounded sequence of even }B.                   \tag{7}
$$
By (2) every strictly smaller rate than the FR62 pressure rate is attainable in this test, and conversely (7) implies that pressure rate is at least $\gamma_\beta$. By [FR62 (6)](force62.md) with its [CR62](critic62.md) and [ET54](tail54.md) assumptions this would exclude all lattice energies below $\gamma_\beta$ on the centered local completion of each specified translation-ergodic volume-first law. On a common nontrivial matching with inverse spacings $m_\beta\to\infty$, convergent centered reflected Grams at each fixed physical time, totality and strong continuity, a positive lower limit $g=\liminf m_\beta\gamma_\beta$ gives a norm factor $\le e^{-g\tau}$ on that whole complement for every increment $\tau>0$, also on each nonzero normalized output after arbitrary waiting. Indeed use the lattice bound on that subspace, pass at fixed times and extend by density before taking long waits. The coupling cost in (2) can be large and cannot simply be discarded in simultaneous limits.

An ordinary Bose mode of energy $E$ contributes $\log[(1+e^{-BE})/(1-e^{-BE})]$ to $D_B$. For nonzero momenta $2\pi j/s$ in three dimensions the massless annulus $1/(2B)\le |p|\le1/B$ alone gives limiting density at least $c B^{-3}$. For $E=\sqrt{g^2+|p|^2}$ with $g>0$, $E\ge g-\epsilon+c_\epsilon |p|$ gives density $O_\epsilon(B^{-3}e^{-(g-\epsilon)B})$ by the geometric series for $0<\epsilon<g$. These are controls on the required pressure, without Wilson's one-link assumptions. A single independent collapsing two-state level can contribute at most $\log 2$, yet its normalized return ratio tends to one. An arbitrary extra vacuum cannot be excluded by a pressure density. Conversely a fixed positive lattice rate along a refining sequence would kill all centered correlations at positive physical times and would obstruct a nontrivial strongly continuous match.

Next compare the integrated central forces when the two **remote boundary laws** on the strip in §4 are drawn with their actual earlier pins. The pointwise transport estimate has exhausted its row-sum argument at $2/7$. The large-coupling average, scale selection, nontriviality and identification remain open.
