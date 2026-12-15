# A direct variance proof and the sharp single-link influence for SU(2)

[PR 10133, §2, OL-S1 and OI-6](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/89faef229ff6e6bde42baad15ed8270c2f4087d8/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md#L115-L185) asks for a variance inequality on $0<\kappa\le2/3$ and the covariance step. Both admit direct proofs. This is a repair to an older subproblem. [Alexander Ross Cohen, Theorems 4.1, 4.9 and 6.2](https://aixiv.online/pdf/2611.02636) gives the $9\beta$ estimate and a computer-assisted proof of the exact single-link total-variation threshold, with the maximizing formula in four dimensions for $0\le\beta\le2/15$. The analytic argument below recovers that threshold and gives the maximizing formula for every $\beta\ge0$. No priority claim is made.

For $X$ uniform on $S^3$ tilted by $\exp(\kappa X_1)$ put $R=\mathbb E_\kappa X_1$. By integrating the derivative of $e^{\kappa t}(1-t^2)^{3/2}$ from $-1$ to 1,
$$
 R/\kappa=(1-\mathbb E_\kappa X_1^2)/3.
$$
The right hand side is the variance in each transverse direction. It is decreasing in $\kappa\ge0$. Indeed under the folded law of $u=|X_1|$, the derivative of $\mathbb E_\kappa u^2$ is the covariance of $u^2$ with $u\tanh(\kappa u)$, nonnegative by taking two independent copies and multiplying the ordered differences. Differentiating the left hand side now gives
$$
 \operatorname{Var}_\kappa X_1= R'(\kappa)\le R(\kappa)/\kappa\le1/4
$$
for **every** positive $\kappa$, with equality at zero by symmetry and continuity. The last inequality uses $\mathbb E_0 X_1^2=1/4$. Since $R=I_2/I_1$ by the integral formula, this proves the stated OL-S1. Reflection symmetry in the transverse directions removes off-diagonal covariances.

## From variance to influence

In four dimensions, hold other links fixed in the Wilson law $\exp[(\beta/2)\sum_p \mathrm{tr}(U_p)]$. A single link has the spherical law above in a rotated direction. On the infinite hypercubic lattice or a periodic lattice with side lengths at least three, changing one neighboring link moves the natural parameter by at most $2\beta$, because one of six unit staples changes. There are 18 such neighbors. Along a parameter line of velocity $v$ the TV speed is $\frac12\mathbb E|v\cdot(X-\mathbb EX)|\le |v|/4$ by the variance bound. Thus one neighbor has influence at most $\beta/2$, and the row sum is at most $9\beta$.

## The exact influence

Write the two parameter vectors as $h+(a\pm u)e$, where $e$ is a unit vector along their difference, $h\perp e$, $b=|h|$ and $0<u\le\beta$. The case $u=0$ gives identical laws. By exchanging the endpoints and reflecting the axis take $a\ge0$. Project onto $x=e\cdot X$. The conditional laws given $x$ are identical, so total variation equals that of the marginals. On $(-1,1)$ these have densities proportional to $e^{(a\pm u)x-V_b(x)}$ with
$$
 e^{-V_b(x)}=\sqrt{1-x^2}\,
 \frac{\sinh(b\sqrt{1-x^2})}{b\sqrt{1-x^2}},
$$
using the continuous value at $b=0$. This follows by integrating over the conditional two-sphere, whose normalized axial coordinate is uniform on $[-1,1]$ before tilting.

The key property is that $V_b''$ is even and increasing in $|x|$. By [Euler’s product for the hyperbolic sine, DLMF 4.36.1](https://dlmf.nist.gov/4.36#E1), up to a constant,
$$
 V_b(x)=-\tfrac12\log(1-x^2)-\sum_{k\ge1}\log(1-c_k x^2),
 \qquad c_k=\frac{b^2}{b^2+\pi^2 k^2}.
$$
Each summand has the claimed curvature by its power series, and termwise differentiation on compact subintervals is valid since $\sum c_k<\infty$.

For fixed $b,u$ set $Z(v)=\int_{-1}^1 e^{v x-V_b(x)}dx$ and
$$
 H(x)=e^{a x-V_b(x)},\qquad
 c=\frac{\log Z(a+u)-\log Z(a-u)}{2u},\qquad
 J=\int H(x)\cosh(u(x-c))\,dx .
$$
Extend $H$ by zero. Evenness and convexity of $\log Z$ give $c\ge0$ and $c'=dc/da\ge0$. Also $c<1$ because the derivative of $\log Z$ is a mean strictly below one. The two normalized densities are $H(x)e^{\pm u(x-c)}/J$. Hence
$$
 \int H(x)\sinh(u(x-c))\,dx=0,\qquad
 D=\mathrm{TV}=\frac{\int H(x)|\sinh(u(x-c))|\,dx}{J}.
$$

For $t>0$ put $\Delta(t)=H(c+t)-H(c-t)$. On $0<t<1-c$, the logarithm of the ratio $H(c+t)/H(c-t)$ starts at zero and has second derivative $-V_b''(c+t)+V_b''(c-t)\le0$. For $t\ge1-c$ the first density vanishes. Thus $\Delta$ has at most one sign change from positive to negative, and $\int_0^\infty\Delta(t)\sinh(ut)\,dt=0$.

Differentiating the quotient for $D$ at fixed $u,b$ gives
$$
 J\,\partial_a D=\int_0^\infty\Delta(t)\sinh(ut)
 \left[t\{1-D\coth(ut)\}-u c'\coth(ut)\right]dt .
$$
Indeed differentiating $H$ gives the factor $x$, whose constant part $c$ cancels in the quotient. Differentiating the denominator's hyperbolic cosine through $c$ integrates to zero. The numerator vanishes at the moving crossing point so no boundary term enters. All derivatives are bounded on compact parameter intervals before factoring out $\sinh(ut)$. The bracket is increasing because $0<\coth y-y/\sinh^2 y<1$ for $y>0$, $D\le1$ and $c'\ge0$. The two strict inequalities follow from $\sinh(2y)>2y$ and $1-e^{-2y}<2y$, respectively. Subtract its value at the sign change inside the integral, or use the identically zero case. This proves $\partial_a D\le0$.

At $a=0$ the distance is the mean of $\tanh(u|x|)$ under density proportional to $\cosh(ux)e^{-V_b(x)}$. The extra transverse factor relative to $b=0$ decreases in $|x|$, so the distance is maximized at $b=0$ by the ordered-differences argument. The resulting mean increases strictly with $u$, since the integrand increases and larger $u$ tilts the density toward larger $|x|$ by a monotone likelihood ratio. We obtain the upper bound
$$
 T(\beta)=\frac{\int_0^1\sinh(\beta x)\sqrt{1-x^2}\,dx}
                {\int_0^1\cosh(\beta x)\sqrt{1-x^2}\,dx}.
$$

This bound is attained for each neighbor individually. In the six staples of one link the other three links of each plaquette are disjoint from the other five triples when all sides are at least three. Choose the five unaffected staples to be a cancelling antipodal pair and three unit quaternions at angles $120^\circ$ in one plane. Any desired staple is obtainable by choosing one of its three links, since multiplication by fixed quaternions and inversion are bijections. In the sixth staple vary just the specified neighboring link to give two antipodal values. The natural parameters are then $\pm\beta e$.

Thus the exact single-link Dobrushin row sum is $q=18T(\beta)$. Its critical value is the unique root of $18T(\beta_*)=1$ since $T(0)=0$ and the tilted mass concentrates at $|x|=1$ as $\beta\to\infty$. This is a threshold for this comparison method only.

### Rational enclosure

The root satisfies $0.1310307<\beta_*<0.1310308$. To reproduce the signs write $a_j=\int_0^1x^j\sqrt{1-x^2}\,dx$. Integration by parts gives $a_0=\pi/4$, $a_1=1/3$ and $a_{j+2}=(j+1)a_j/(j+4)$. Sum $a_j\beta^j/j!$ for odd and even $j$ through seven, respectively for numerator and denominator. The omitted positive tails are bounded by twice the first omitted terms by geometric comparison at both endpoints. With $3.1415926<\pi<3.1415927$, the upper bound on $q-1$ at the lower endpoint is below $-5/10^7$, and its lower bound at the upper endpoint exceeds $2/10^7$. The accompanying test evaluates these rational inequalities, including the bound on $\pi$ by the alternating series in Machin's formula.

## Direct finite-volume comparison

Here is the decay step for $0<q<1$. At finite volume pin the links on a set $B$ in two arbitrary ways. Couple the two conditional laws by random single-site heat-bath updates, choosing the same unpinned site uniformly and maximally coupling the two new values. Start with the two conditional laws as marginals so they stay stationary. If $p_i$ is the disagreement probability, the update at $i$ replaces it by at most $\sum_j C_{ij}p_j$, with $C_{ij}=T(\beta)$ for neighbors and zero otherwise, by telescoping over the discrepancies. Average over steps and select a convergent subsequence of the vectors of Cesàro means. The telescoping boundary term vanishes, so the limiting vector satisfies $p_i\le\sum_j C_{ij}p_j$ off $B$, $p_i\le1$ everywhere. For the link graph distance $D(i,B)$, iterate $D(i,B)$ times to obtain $p_i\le q^{D(i,B)}$.

For bounded local $F,G$ on sets $A,B$, comparison of conditional means, followed by averaging the pinned values, gives
$$
 |\operatorname{Cov}(F,G)|\le 2\|F\|_\infty\|G\|_\infty\,|A|q^{D(A,B)} .
$$
Use the nearest periodic distance on the torus. For existence on the infinite lattice take a weak subsequential limit by compactness and use continuity of the local specification. The same update argument in finite boxes with their exterior fixed makes the boundary effect on any fixed $A$ tend to zero, giving uniqueness and the covariance bound in the limit. Each plaquette step changes the link midpoint time by at most one, so a separated pair at time translation $n$ has distance at least $n-O_{A,B}(1)$ before wraparound. On the infinite lattice, given a positive transfer contraction implementing those time shifts in the reconstructed space and a dense span of centered local vectors on the vacuum complement, the spectral theorem puts its complementary spectrum in $[0,q]$. Indeed any vector in that span with positive mass above $q$ violates the covariance bound at sufficiently large integer times. Density removes that spectral projection.

For $\beta=0$ separate links are independent. For positive $\beta<\beta_*$ the last step is a lower mass estimate $-\log(18T(\beta))/a$ for lattice spacing $a$ on the specified sector. The isotropic continuum trajectory eventually leaves this range. No bound on the effective interactions at the crossover scale follows from OL-S1. The checks in [strong.py](../tests/strong.py) cover the derivative identity, the threshold enclosure, exact series coefficients, graph geometry and reversed-sign controls.

## Sharper decay by counting the time displacement

A path to a distant time consumes spatial as well as temporal steps. This gives a stronger spectral estimate than using the row sum alone. Let $h$ be the preceding uniform single-neighbor influence bound, $0<h<1/18$. For the infinite lattice and the same reconstructed sector we obtain, in lattice units,
$$
 \boxed{\displaystyle am\ \ge\
 \operatorname{arcosh}\frac{1-18h+48h^2}{2h+12h^2}
 \ >\ -\log(18h).}                                           \tag{D}
$$
The proof also works with $h=\beta/2$ in its smaller range.

Indeed the pinned comparison above gives $p\le 1_B+C p$. Iterate, let the residual go to zero using $18h<1$, and bound by the sum of all walks to $B$ with weight $h$ per step. This can be done first on large tori. At any fixed number of steps there is no wraparound affecting the terms in the limit, and the discarded tail is bounded by the geometric series. For a target $B$ later by $n+O(1)$, multiply step weights by $\exp(\xi\Delta t)$ using midpoint time, $\xi>0$. They telescope, so the original sum is bounded by $O(e^{-\xi n})$ times the total of the tilted walks. For an earlier target reverse the sign.

Group initial links into time and space orientations in this order. For the tilted sum to arbitrary endpoints the matrix of total outgoing weights is
$$
 h\begin{pmatrix}
  6 & 12\cosh(\xi/2)\\
  4\cosh(\xi/2)&12+2\cosh\xi
 \end{pmatrix}.
$$
A temporal link has six parallel neighbors at the same time and six spatial links at each half-step. A spatial link has twelve spatial neighbors at equal time, two parallel neighbors at offsets $\pm1$ and two time links at each half-step. The spectral radius increases continuously from $18h$ to infinity. Its first crossing of one solves
$$
             1-18h+48h^2-(2h+12h^2)\cosh\xi=0,
$$
by the determinant of identity minus this matrix. For every smaller positive $\xi$ the tilted walk sum converges. The same covariance and spectral argument gives $am\ge\xi$, proving (D) by passage to the endpoint. Both tilted row sums are strictly less than $18h e^\xi$ for positive $\xi$, proving the strict improvement. The endpoint of the coupling interval itself is unchanged. At $18h=1$ this method gives zero.
