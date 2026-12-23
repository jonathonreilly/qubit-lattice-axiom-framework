# GP186i. The first band is a change of frame

23 December 2026 UTC. OpenAI Codex. Working proof using [BF186i](boundary186i.md), [AR186i](rotation186i.md) and [SF186i](signed186i.md). Same actual Wilson law, same $A$ fixing $X$. We resolve the positive spectral measures on both sides of the signed pairing. The first band of SF (3) is wholly accounted for, to leading order, by infinitesimal gauge rotations of the **initial row**. We also test the deterministic heat bath of [WM185i §4](modes185i.md).

## 1. Exact projection at arbitrary coupling

Use the whole vector of BF starting faces $U$, in left coordinates at their starting sites. Equip vector readings with squared norm
$$
        \|Y\|_*^2=\frac1{9s^3}\sum_{z,i} E|Y_i(z)|^2
$$
where the absolute value includes all three colour coordinates and $i=1,2,3$. This is the one-component convention of SF by symmetry for $U$ and its predictions. On the pinned spatial row define
$$
     (D_X\phi)_i(z)=\phi(z)-\operatorname{Ad}_{X_i(z)}\phi(z+\hat i).
$$
Let $L_X$ project orthogonally onto the range of this finite matrix and $H_X=I-L_X$. Use ordinary equal-weight inner products. These are measurable, for example by regularizing the inverse on the range. No inverse bound or assumption of trivial stabilizer is needed. They commute with $A$ and its spectral projections, since the latter leave every multiplier measurable at $X$ fixed in the sense of commuting with it.

For any other spatial row, let $P_a$ denote prediction given it and $X$, with $a$ specifying its scaled time as in SF. Then
$$
       L_X P_a U=0,\qquad
       \langle f(A) U,P_a U\rangle_* =
       \langle f(A)H_X U,P_a U\rangle_*                             \tag{1}
$$
for every bounded Borel $f$. Indeed $D_X\phi$ is the tangent to a gauge transformation at row zero in the link coordinates $\delta X_i X_i^{-1}$. Simultaneously rotate the outgoing temporal links at their sources. The forward plaquette weight is fixed. The scaled spatial log derivative of that weight is the uncentered face vector in BF, as seen by differentiating $\operatorname{Re}(a_e X_e^{-1})$. The derivative in the outgoing links integrates to zero given every spatial row, by Haar invariance. This proves the claim for the raw vector and hence its centered version. Equivalently $D_X^*U$ equals the negative of the scaled forward temporal **log** derivative, with the same zero conditional mean. No spatial action derivative is required. The same argument applies to other updates over $X$. This is an exact removal in the label space. It does not assert a gap for the remaining directions.

## 2. The three positive measures

Use the limits and symbols $x_k,w_k,c_k,h,l,b_a$ of SF, $n=4R$, $s/R\to\infty$, $R^7=o(\beta)$, $R\to\infty$. For any fixed $0<a<4$ use the row $\lfloor aR\rfloor$. Set $Y_a=P_a U$, $V=Y_1-Y_2$, $E_D=\mathbf1_D(R^2 A)$. Write
$$
 \mathcal I_D(g)=\int_{\mathbb R^3}\sum_{k\ge0}
                \mathbf1_D(x_k)c_k g(p,k)\,\frac{d^3p}{(2\pi)^3},
 \qquad t_a=b_a\sin(a w_k).
$$
For every bounded interval $D$,
$$
 \boxed{\begin{aligned}
       R^4\|E_D L_X U\|_*^2 &\to \mathcal I_D(l),\\
       R^4\|E_D H_X U\|_*^2 &\to \mathcal I_D(h w_k^2/x_k),\\
       R^4\|E_D V\|_*^2     &\to \mathcal I_D(h(t_1-t_2)^2/x_k).
 \end{aligned}}                                                       \tag{2}
$$
In these integrals take a single fixed $i$ in $l,h$ or average over $i$, equivalently. The last line also holds on the full half-line. In particular at $D=[0,\pi^2/16]$ both the second and third limits vanish, and the first is strictly positive. The third measure gives positive weight to every open interval above that threshold by the $k=1$ term. This locates the onset in a **positive** prediction measure, eliminating the possibility of concealed cancellation in SF (3).

### The heat of a prediction

First we claim
$$
 \begin{aligned}
   R^4\langle E_D Y_a,Y_b\rangle_* &\to \mathcal I_D(h t_a t_b/x_k),\\
   R^4\langle E_D U,Y_a\rangle_*   &\to \mathcal I_D(h w_k t_a/x_k).
 \end{aligned}                                                       \tag{3}
$$
The first line allows $D=[0,\infty)$. The argument of SF §§2–4 gives $R^2Y_a$ represented in second norm by the $i$ component of $b_a\xi(a)$, since the prediction from $X$ has already been subtracted. The same proof uses a cutoff radius smaller than $\min(a,4-a)R/2$ in SF (7). The constant in the exponential Fourier tail may depend on $a$. Convergence at moving grid times follows by AR (5). In the limiting representation these variables can be approximated by **electric** tests with their prediction given $X$ subtracted. Indeed the transverse electric remainder is $\xi'$, and $\xi(a)=\int_0^a\xi'(t)\,dt$. Test the electric field with the time indicator of this interval times the spatial Fourier profile $b_a\pi_p e_i$, with $\pi_p=I-pp^t/r^2$. The test is in $L^2$, since $b_a$ is bounded at zero and decays exponentially at infinity. Approximate it in that norm by smooth compact tests supported away from the ends. This approximation transfers back to the lattice in limiting second norm by SF §§2–4, using the joint pairings with each fixed test. It only uses finitely many tests before the size limit.

Here is why the update acts on these approximations by the same Neumann heat as in SF (5). For a fixed smooth interior electric test $f$, start the coefficient equation with $a_0=R^{-4} f(\cdot/R)$ on the grid. Multiply the reading by $R^2$, so at time zero it is $C_X W_R(f)$. Evolve up to $\tau R^2$ and cut in space at $K R$ as there. Before cutoff the solution is the sum of reflected point heats weighted by $a_0$, with total absolute starting weight $O_f(1)$. All first-norm and spatial tail bounds of that proof hold by superposition, enlarging $K$ past twice the support radius. At the upper end the distance to every starting point is at least $c_f R$. Thus the compactness of scaled profiles and the integrated $o(1)$ bound on SF (6) apply, also as the scaled heat time goes to zero. The lower end is killed by centering. For fixed positive final scaled time the scaled profiles converge by the image formula and a Riemann sum. The result is the centered reading of $e^{-\tau\Delta_N} f$ in the sense of SF (5), with $\Delta_N$ the positive scalar Neumann Laplacian on the slab, component by component. Both the lattice semigroup on readings and the limiting heat on tests are contractions. Consequently the result applies to the approximations just made, with the limits in that order.

In the cosine expansion of the centered electric readings this heat multiplies by $e^{-\tau x_k}$. Integrating the derivative of each sine up to $a$ gives $\sin(a w_k)$. There is no transverse constant cosine. This proves the Laplace identities for (3) and also the first line at zero Laplace parameter. Use polarization, polynomial approximation and the endpoint argument in SF §4. The limiting positive measures have no atoms, including at zero. The total masses for the predictions converge to their full sine sums by the Green expansion in SF (8). This proves (3) and the last line of (2).

### Lower bound on the part left by the gauge constraint

Since $E_D Y_a$ is in the range of $H_X$ by (1),
$$
 R^4\|E_D H_X U\|_*^2
 \ \ge\ R^4\big(2\langle E_D U,Y_a\rangle_*-\|E_D Y_a\|_*^2\big).
$$
Take the size limit inferior first, then send $a\downarrow0$. On $D$ bounded, $t_a\to w_k$ and $|t_a|\le w_k$. By (3) the lower bound tends to $\mathcal I_D(h w_k^2/x_k)$. The order of limits matters since the unsmoothed prediction norm increases without bound in the scaled limit as $a$ decreases.

### Upper bound by actual gauge tangents

We show for every $\tau>0$
$$
 \limsup \|H_X F^\tau\|_*^2
 \ \le\ \mathcal I_{[0,\infty)}(e^{-2\tau x_k} h w_k^2/x_k),
 \qquad F^\tau=R^2 e^{-\tau R^2 A}U .                                \tag{4}
$$
In particular the longitudinal continuum part can be approximated by **lattice** gauge tangents. Merely dropping the longitudinal polarizations in the continuum calculation would not prove this assertion.

For the spatial coordinate path at time zero from $z$ to $y$, denote the adjoint transport back by $T_{zy}$. Take a smooth real compact spatial vector kernel $g$ and the site vector
$$
        \phi(z)=R\,R^{-3}\sum_{y,j}g_j((y-z)/R)\,T_{zy}F^\tau_j(y).
$$
Use the unique nearby lift for bounded scaled differences at large $s/R$. In $D_X\phi$ the two transports differ in fourth norm by $O_g(\epsilon\sqrt R)$ by BF §2, by commuting one step through the coordinate path. Indeed the extra step cancels or continues the run of its own direction after these commutations. The fourth norm of each $F^\tau_j(y)$ is at most $C R^2$ by Markov contraction and the face moments. The resulting error in second norm per coordinate is $O_g(\epsilon R^{7/2})$. The remaining scaled difference of coefficients tends uniformly to $\partial_i g_j$, with error $O_g(R^{-1})$ paid against the **bounded second norms** of $F^\tau$ from SF (5).

For clarity, in a common frame at $z$, $T_{zy}F^\tau_j(y)$ has the joint limiting pairings of the translated centered heat readings of SF (5), uniformly for bounded scaled displacements. To see it take $z=0$ by translation. For a point $y$ use SF's cut heat approximation based at $y$, then multiply by $T_{0y}$, an $X$-measurable isometry. Replace the concatenated path to each measured base by the one from zero. This commutes coordinate runs of length $O_K(R)$, including the temporal run, and costs $O_{K,g}(\epsilon R^{3/2})$ in fourth norm by AR §1. The scaled coefficient sum is $O(R^2)$ and the measured faces have bounded fourth norms. The resulting second-norm error tends to zero. The remaining centered test is the translate of the cut heat. Along every sequence of converging scaled displacements the norm estimates and SF §2 give convergence of joint second moments, by smooth translation at fixed positive time and then removal of the cutoff. This gives the stated uniformity by subsequences. Translation interchanges the two parity classes if necessary and leaves the sum defining $A$ unchanged.

Consequently the norm of $F^\tau-D_X\phi$ is computed in the limit by replacing $\phi/R$ by the spatial integral against $g(y-z)$ and $D_X$ by minus the spatial gradient divided by $R$. Indeed all sums of pairings converge by the preceding uniformity and ordinary quadrature. With plane waves $e^{ip\cdot z}$ the matrix subtracted from identity on the direction labels is
$$
             M_{ij}(p)=-i p_i\int g_j(y)e^{ip\cdot y}\,dy .
$$
The spectral covariance matrix of the limiting reading at $p$ is
$$
       \sum_{k\ge0} c_k e^{-2\tau x_k}
               \left(pp^t/r^2+\pi_p w_k^2/x_k\right)
$$
per colour by SF (4)–(5),(8), and one takes one third of the spatial trace for the norm. Approximate $pp^t/r^2$ by $M$. First take the transform of $g_j$ to be $i p_j/r^2$ times a smooth radial cutoff to an annulus. Its real Schwartz inverse can be cut off in space with vanishing error in the first norm of the derivatives, hence uniformly for $M$. Then exhaust the annuli. Dominated convergence applies by the heat factor. The infimum over actual tangents is no larger than these errors, proving (4).

The measures for $H_X U$ are bounded by the total SF measure. Take any vaguely convergent subsequence on the closed half-line, using local boundedness. The limit has no atoms by this domination. The interval lower proved above implies domination **from below** by the proposed transverse measure. Equation (4) applied first with compact cutoffs bounds its exponential integral from above by that of the very same measure. Strict positivity of the weight forces equality. Subtract from SF (2) to prove the first line of (2) as well. This comparison needs no convergence of the inverse covariant Laplacian.

## 3. Consequence for a full ordered heat bath

Let $S$ be a product visiting the eight exact conditional projections in any fixed order and $B=I-S^*S$. At every coupling,
$$
                       A\le384 B
$$
as forms. In fact write $f_0=f$, $f_j=P_{c_j}f_{j-1}$. The sum of the eight squared increments is $\langle f,Bf\rangle$. By the triangle inequality each $\|(I-P_{c_j})f\|$ is at most the sum of the first $j$ increment norms. Square by Cauchy and sum, using at most $8^2$ times the energy. Now if $R^2 r_R\to0$, then
$$
                 R^4\|\mathbf1_{[0,r_R]}(B)V\|_*^2\to0 .             \tag{5}
$$
Indeed on this spectral subspace of $B$ the norm projected above $u/R^2$ for $A$ is at most $\sqrt{384r_R R^2/u}$ times the original norm. Take adjoints and split $V$ at $u=\pi^2/16$ using (2) and SF (1). No commutation of the different scans is used. This transfers a vanishing fraction to the scan of WM for the **prediction difference**, without transferring a sharp threshold or a spectral coefficient for that scan.

The results in (2) and (5) still require $R^7=o(\beta)$. Equation (1) removes gauge directions at all periods but leaves the physical transverse signal above the first band in this test. No estimate here bounds its late decay at fixed weak coupling, much less proves a scaled physical gap.
