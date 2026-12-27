# TG228. Low Wilson residuals must charge conditional polynomials or a frustrated staple sum

27 December 2026 UTC. Working proof on the pinned boxes and ordinary periodic tori of [PC227](alternate227.md), four-dimensional isotropic pure SU(2) Wilson action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, probability Haar. All incident faces retained. Use $P_i,h_i,H,g_i=h_i f,D,s_i,d_i$ from [AC228](active228.md). This sharpens [FB228](bins228.md) in a particular region. Only three transverse scores are needed when the staple sum is sufficiently strong.

## 1. A uniform signed estimate

For $k=1,2,3$ let $L_i$ be the orthogonal projection, conditional on everything but link $i$, onto the conditionally centered restrictions of polynomials in its four quaternion components of total degree at most $k$. At $k=1$ keep only the three components orthogonal to $S_i$, using the zero projection when $s_i=0$. These tests are gauge covariant. Take
$$
        18^{1/(k+1)}<b<6,\qquad 0\le q_i\le1,\qquad H_q=\sum_i q_i h_i
$$
with deterministic weights. Put
$$
 X=\sum_i q_i^2\|g_i\|^2,\quad
 L=\sum_i q_i^2\|L_i g_i\|^2,\quad
 J=\sum_i q_i^2 E\,1_{s_i<b}|g_i|^2 .
$$
For every $f$ in the entire update band through $1/2$ and all sufficiently large $\beta$,
$$
 \boxed{\quad X\le C_{b,k}\left(\|H_q f\|^2+L+J+\beta^{-p}D(f)\right).\quad}       \tag{1}
$$
Here $p>0$ is as in AC228. No claim that $J$ is small follows from a lower tail at zero. For $k=3$ one can take $b=2.1$. The maximum possible $s_i$ is six.

In particular take the PC227 box of side $6R$ in lattice units with arbitrary pin, $q_i=\sqrt{w_{zi}/w_{\max}}$ and $f$ in the band through $t=A_0/m^2$, at inverse spacing $m\to\infty$, $\beta\asymp\log m$, $R\ge100/\sqrt t$. The cofacial Lipschitz constant is $O(R^{-1/2})$ by the sine formula including its zero extension. Thus [EW227 (4)](localization227.md) gives $\|H_q f\|^2=O(t+R^{-1})D(f)$. Since $M w_{\max}/W$ stays bounded, it suffices for PC227 (2) to bound $L+J$ by a sufficiently small fixed multiple of $D(f)$ on accepted pins. The estimate here permits neither removing $L$ nor replacing the actual field by a Gaussian.

## 2. The actual two-link operator at a strong exterior

Condition off a pair $i\sim j$ as in AC228 §2, with
$\Phi(x,y)=x\cdot y+a\cdot x+c\cdot y$ and $|a|,|c|\le5$. Write $(x_*,y_*)$ for a maximizer on the product of unit three-spheres, $\lambda=|a+y_*|,\ \mu=|c+x_*|$. Fix
$$
                 18^{1/(k+1)}<b_0<b .
$$
Call the exterior strong if some maximizing pair has $\min(\lambda,\mu)\ge b_0$. This is a closed condition. In particular $b_0>2$. There is then a unique maximizer by the exact identity
$$
 \Phi(x,y)-\Phi_*=-\lambda |x-x_*|^2/2-\mu|y-y_*|^2/2+
                              (x-x_*)\cdot(y-y_*).                 \tag{2}
$$
All one-link fields at this exterior have length at least $b_0-2$.

Let $T$ take centered functions of $x$ to their conditional means given $y$, using the true pair density proportional to $e^{\beta\Phi}$. We detail the uniform limit needed for *operator* control. Pass along an arbitrary sequence of strong exteriors, $\beta\to\infty$, to a subsequence on which the parameters, maximizing points and orthonormal tangent frames converge. In geodesic normal coordinates at the two poles scaled by $\sqrt\beta$, conjugate each marginal space to Lebesgue measure by the square root of its density, extending by zero from the ball of radius $\pi\sqrt\beta$. Include constants first. The kernel is the joint density divided by the square root of the two marginal densities. Before inserting the two square-root Jacobians it is
$$
 {e^{\beta\Phi(x,y)}\over
    \sqrt{\int e^{\beta\Phi(x,y')}dy'\int e^{\beta\Phi(x',y)}dx'}}.
$$
No unknown normalizer remains. For $F(x)=\max_y\Phi(x,y)$ and $G(y)=\max_x\Phi(x,y)$, tilted Haar gives lower bounds $c_1\beta^{-3/2}e^{\beta F(x)}$ and $c_1\beta^{-3/2}e^{\beta G(y)}$ on the respective integrals. Using $y_*,x_*$ as competitors and (2),
$$
 2\Phi-F-G\le -(b_0/2-1)(|x-x_*|^2+|y-y_*|^2).
$$
Each Jacobian relative to Lebesgue measure is at most $C\beta^{-3/2}$. Thus the **squared** kernel in the scaled variables is bounded by a fixed integrable Gaussian since chord is at least $2/\pi$ times angle.

By (2), Taylor expansion and dominated convergence, the normalized joint density in the charts converges to the centered Gaussian of precision
$$
             \begin{pmatrix}\lambda I&-C\\-C^*&\mu I\end{pmatrix},
$$
where on the right the limiting values are used and $C$ is the matrix of pairings between the two limiting tangent frames, of norm at most one. Indeed after taking out the exponential at the maximum and the two Jacobian scales, (2) gives Gaussian domination with all polynomial moments and a positive limiting integral. This also gives pointwise convergence of the marginals, with the same domination. The kernel therefore converges in Hilbert–Schmidt norm by the preceding stronger ratio estimate. Subtracting the product of the two square-root marginal densities gives this convergence also for the centered operator, extended by zero on constants and outside the chart.

In the Gaussian limit, singular value decomposition of $C$ separates three normal pairs. Their correlation moduli are its singular values divided by $\sqrt{\lambda\mu}$. The standardized Hermite generating function gives multiplier $\rho^d$ on degree $d$ for a pair of correlation $\rho$. Products of these orthogonal bases show that the centered norm is at most $b_0^{-1}$ and on the complement of polynomials through degree $k$ it is at most $b_0^{-(k+1)}$. These are facts about the two-link limit, independent of any proposed continuum theory.

## 3. Which part of the negative cross term must be retained?

For all sufficiently large $\beta$ on strong exteriors, $\|T\|$ on centered functions is uniformly below one, by the subsequence argument. Subtract the conditional pair mean of $f$ and write the result as $a_0(x)+c_0(y)+r$ with both functions centered and $r$ orthogonal to both marginal spaces. The sum of the centered marginal spaces is closed since its squared norm on a sum dominates $1-\|T\|$ times the sum of squared norms. Write $A=I-T^*T$, $B=I-TT^*$, $u=A^{1/2}a_0$, $v=B^{1/2}c_0$. Direct expansion and $TA^{1/2}=B^{1/2}T$ give
$$
 \|g_i\|^2=\|r\|^2+\|u\|^2,\quad
 \|g_j\|^2=\|r\|^2+\|v\|^2,\quad
 \langle g_i,g_j\rangle=\|r\|^2-\langle Tu,v\rangle.              \tag{3}
$$
All norms here are conditional on the pair exterior.

Let $V_x$ be the span of the centered monomials of degrees 1 through $k$ in the three tangent components of $\sqrt\beta(x-x_*)$, and $V_y$ the analogous space. Take $P,Q$ projecting onto $A^{1/2}V_x,B^{1/2}V_y$. These projections converge in operator norm in the charts. Indeed the square-root marginal times each centered monomial converges in second norm by the Gaussian domination above. The positive square roots of $I-T^*T$ and $I-TT^*$ converge in norm by polynomial approximation. The limiting Gram matrices are invertible since the centered monomials are independent in a nondegenerate Gaussian and the centered correlation norm is strictly below one. In the limit the square roots preserve each Hermite degree and are invertible there. Thus $P,Q$ limit to the first $k$ nonconstant degrees and
$$
                 \|T-QTP\|\le b_0^{-(k+1)}+o(1).
$$
This is uniform by the arbitrary subsequence choice.

The isometry $z\mapsto h_i A^{-1/2}z$ from the centered $x$ marginal takes $\operatorname{ran}P$ to $h_i V_x$. The $r$ in (3) is orthogonal to that image. Thus for $k\ge2$, $\|Pu\|\le\|L_i g_i\|$. At $k=1$ there is an additional $o(1)\|g_i\|$ on the right. Indeed a unit vector in $h_i V_x$ is $h_i(\sqrt\beta z\cdot x)$ for $|z|\le C$ by the same Gram lower bound. Put $e=(a+y)/s_i$. Dropping its radial component costs at most $C/\sqrt\beta$ in norm since $P_i(1-e\cdot x)^2\le C/(\beta s_i)^2$ by the tilted Haar integral and $s_i\ge b_0-2$. The transverse component belongs to the required conditional space. The $y$ bound follows identically.

Choose any $\alpha$ strictly between $b_0^{-(k+1)}$ and $1/18$. By (3) and the two projection bounds, on every strong exterior for sufficiently large $\beta$,
$$
 \operatorname{Re}\langle g_i,g_j\rangle
 \ge -\alpha\|g_i\|\|g_j\|-\|L_i g_i\|\|L_j g_j\|.                  \tag{4}
$$
The strict margin absorbs the uniform errors, including both radial terms. This comparison uses the same conditional pair on both sides. A pointwise low-temperature approximation at the mode would give no control of (3) for a tail-supported input.

## 4. From exterior to actual charge

If the exterior is not strong, at every sampled pair at least one of
$$
        s_i<b,\quad s_j<b,\quad d_i\ge\delta,\quad d_j\ge\delta
$$
holds, for some fixed $\delta=\delta(b,b_0)>0$. Indeed expand $\Phi_*-\Phi(x,y)$ at the sampled pair. The analogue of (2) uses $s_i,s_j$ and has extra linear coefficients $a+y-s_i x,c+x-s_j y$ of lengths $\sqrt{2s_i d_i},\sqrt{2s_j d_j}$. If none of the four alternatives holds, nonnegativity forces the root sum of the two squared chord distances to the maximizer to be at most $\sqrt{96\delta}/(b-1)$. Choose this smaller than $b-b_0$. Both maximizing strengths then exceed $b_0$, a contradiction.

Sum (4) on ordered strong pairs with factors $q_i q_j$, using Cauchy after conditioning. The two costs are at most $18\alpha X+18L$. On the remaining pairs split by which link is exceptional at the actual sample. Cauchy and degree 18 cost at most
$$
        36\sqrt{X\left(J+\sum_i q_i^2 E\,1_{d_i\ge\delta}|g_i|^2\right)}.
$$
By AC228 the extra sum is $O_\delta(\beta^{-p}D(f))$. Nonneighbors contribute nonnegative mixed squares to $\|H_q f\|^2$. Absorb half the remaining diagonal $(1-18\alpha)X$ by Young's inequality to get (1).

**Controls.** On a single normal pair with positive correlation $\rho$, take $f$ the sum of the two standardized Hermites of degree $k+1$. The two residuals have normalized cross term $-\rho^{k+1}$. The marginal lower-degree components of (3) vanish. This tests the operator truncation, without asserting that all conditional lower-degree projections of these residuals vanish. For the pinned massive or massless Gaussian in PC227 §5 the linear sine has its entire residual in the first conditional score, with $L=X$. The light choice $\mu=m^{-2}$ at $t=m^{-2}$ and $R\ge100m$ violates the required interior smallness, even though the conditional pair fields are uniformly stiff. With $\mu=4/m$ the low update band is empty modulo constants. [Finite checks](tangent228.py) also demonstrate the failure of ignoring the linear term on the limiting pair.

**Decision.** Attack the actual correlations of the three transverse conditional scores. In parallel bound residual mass at $s_i<2.1$ using the degree-three version. The latter event demands a sum of incident face deficits exceeding $3.9$ but can have almost no one-link descent. A proof of either local concentration or low rank alone remains insufficient. The wanted interior loss, GA30 upper, unique vacuum and nontrivial total matching are open. Reused the [source and search record](reading228.md), CS196 for the one-link normalization and PC227 §5 for the Gaussian controls. Same-family derivation and criticism, no independent or formal verification.
