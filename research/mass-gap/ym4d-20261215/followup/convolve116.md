# CV116. Testing the entire complement in one timelike window

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, matched probe. Working argument at 0d702615d with [MS116](matched116.md), [MC55](mass55.md), [MA63](match63.md) and their hypotheses. Same-family self-check only, no empirical premise, framework axiom or independent verification.

## 1. The full raw space

Use exactly the selected volume-first Wilson construction of MS116 §1, including all buffered gauge-invariant local families of bounded physical support and bounded raw second norm. The simple vacuum on this space comes from MA63. In the moving example take MP112 (1). Subtract the vacuum projection from each reading and let $\nu_F$ be its finite positive-energy spectral measure in physical $(E,p)$, so
$$
 c_F(t,x)=\langle[F]_c,e^{-tH}e^{ix\cdot P}[F]_c\rangle
         =\int e^{-tE+ix\cdot p}\,d\nu_F,\qquad t>0 .
$$
For a nonzero such measure set $m_F$ equal to the infimum of the support of its mass law, with mass $\sqrt{E^2-|p|^2}$. For any two such **local generators**, including unsmoothed rare ones,
$$
 \boxed{\quad
 \nu_F*\nu_G\ \sim\
  1_{\{E>\sqrt{(m_F+m_G)^2+|p|^2}\}}\,dE\,d^3p .
 \quad}                                                            \tag{1}
$$
Here convolution is addition of energy and momentum, and $\sim$ denotes mutual absolute continuity. This is a statement about products of *expectations*, with no spatial clustering premise. On the bounded subsystem §4 realizes the support in the original Hilbert space as well.

In particular take any one continuous nonnegative nonzero compactly supported function $\phi$ inside the open future timelike cone and put
$$
 d_\phi=\frac12\sup_{\phi(E,p)>0}\sqrt{E^2-|p|^2},\qquad
 J_\phi(F)=\int\phi\,d(\nu_F*\nu_F).
$$
Then on the original full completion
$$
 \boxed{\qquad H|_{1^\perp}\ge d_\phi
          \quad\Longleftrightarrow\quad J_\phi(F)=0
           \ \text{for every local generator }F .\qquad}           \tag{2}
$$
Zero vectors contribute zero. Indeed (1) gives $J_\phi(F)>0$ exactly for $m_F<d_\phi$. Every local reading sees mass arbitrarily near its mass infimum at arbitrarily small spatial momentum by the product measure class below, so the energy infimum there is $m_F$. Density gives (2). No assertion that the test vanishes on the actual physical running has been established.

**Recovering the scalar type for all generators.** Translation smoothing as in MS116 §2, with each displacement coordinate in $[0,\epsilon]$, multiplies the spectral vector by
$$
 \frac{1-e^{-\epsilon E}}{\epsilon E}
         \prod_{j=1}^3\frac{e^{i\epsilon p_j}-1}{i\epsilon p_j},
$$
using removable values. Indeed Riemann sums pass in the reflected norm by the uniform bounded-band translation estimates of that section followed by the buffer tail bound. The zero planes are null on the whole completion by the spatial absolute continuity on the smoothed dense system and boundedness of each projection. Hence even one fixed smoothing preserves the measure class of this individual generator. By MC55 applied to the smoothed reading, $\nu_F$ is equivalent in mass and momentum to its mass law times $d^3p$.

**Proof of (1).** At fixed masses $a,b\ge0$, change the two independent momenta to $u,p-u$. Holding their total $p$ fixed, the energy is
$$
 f(u)=\sqrt{a^2+|u|^2}+\sqrt{b^2+|p-u|^2}.
$$
The minimum $\sqrt{(a+b)^2+|p|^2}$ follows by the Euclidean triangle inequality on four-vectors $(a,u),(b,p-u)$, with equality at proportional splitting when $a+b>0$ and on the segment when both vanish. Off the two endpoints and the line of $p$ the gradient is nonzero, by the unequal velocity vectors. For $p=0$ use any line through zero as the excluded set. Each strictly larger value is taken off that line by moving from a minimizer perpendicularly out to infinity. The excluded set is Lebesgue null. On its complement a countable cover by coordinate charts with $f$ as one coordinate gives equivalence of the pushed Lebesgue measure to Lebesgue measure on the stated open half-line, by change of variables and Fubini. This also removes any threshold atom at zero mass. Integrate over $p$ and both mass laws, using equivalent finite positive-density momentum references if needed. Every total mass strictly above $m_F+m_G$ admits a positive measure of pairs with $a+b$ smaller, and none below does. This proves (1).

## 2. A quantitative bound at a fixed positive window

Suppose $\phi$ is positive at $(T,0)$ with $T>0$, and $0<h<g<T/2$. For a local generator of raw norm at most $b$ with common wedge shift $L$ and enclosing physical width $W$ (increase to at least one), there are $C<\infty$, $0<\theta<1$ depending only on $h,g,\phi,T,L$ such that
$$
 \nu_F\{0<E\le g\}
   \le C_0 b^2(Wh)^2 + C b^{2(1-\theta)}J_\phi(F)^{\theta/2}.      \tag{3}
$$
Here $C_0$ is absolute. No smallness of $J_\phi$ has been used. The second constants can deteriorate as $h\downarrow0$.

To prove this, partition $[0,g]$ in mass into finitely many intervals $I$. In each choose a representative $a_I$ and opposite small momentum cubes $P_I^\pm$ centered at
$$
                \pm\sqrt{T^2/4-a_I^2}\,(1,1,1)/\sqrt3 .
$$
By uniform continuity and $g<T/2$ we may choose the intervals short enough and the cubes small enough that every coordinate on these cubes has modulus at least a common $c>0$, and any two shell points of masses in $I$ with momenta respectively in $P_I^+,P_I^-$ sum into $\{\phi\ge c'\}$ for fixed $c'>0$. Therefore
$$
 J_\phi(F)\ge c'\nu_F(I,P_I^+)\nu_F(I,P_I^-).
$$
For each sign use MS116 (5) successively on $h<E\le g$ at mass in $I$, first replacing the smallest absolute momentum by its target interval, then the other two. At the first step $r\ge 2h^2/3$. At subsequent steps $r\ge c^2$ since an earlier coordinate stays in its target. At every step the untouched and target momenta are uniformly bounded and the mass stays fixed. Thus $q=2Ep_j/r$ has a common finite bound on the input and target intervals and the latter have a common positive $q$-length, by $dq/dp_j\ge2/\sqrt r$. As in MS116 §3 take the union over the first coordinate, enlarge the transverse bases to the indicated bounds, and undo the common forward shift only on the initial region. This gives
$$
 \nu_F\{h<E\le g,\ \mathrm{mass}\in I\}
      \le C b^{2(1-\theta)} \nu_F(I,P_I^\pm)^\theta
$$
with common constants, also for unsmoothed readings by approximation. Take the smaller of the two right sides, bounded using the geometric mean and the product estimate. Sum over $I$. MA63 (2) supplies the omitted low tail, by a continuous majorant through energy $2h$ before passing to the limit. This proves (3).

## 3. Access with positive Euclidean delays only

For every $\varepsilon>0$ there are finitely many coefficients and points in **any prescribed nonempty open rectangular box** of $(t,x)$ with $t>0$ such that
$$
 \left|J_\phi(F)-\sum_i a_i c_F(t_i,x_i)^2\right|
                          \le\varepsilon b^4 .                     \tag{4}
$$
These are ordinary squares with the same spatial sign, not squared moduli. To prove it take the closed future cone $C$. The linear span of the characters $e^{-tE+ix\cdot p}$ for points in that box is dense in $C_0(C)$. They vanish at infinity since $|p|\le E$. Any finite complex measure annihilating the span has a real analytic transform on $t>0,x\in\mathbb R^3$ by absolute domination on $\Re t>|\Im x|$. Vanishing on the box implies vanishing throughout by analytic continuation. For each $t>0$ use Fourier uniqueness in $p$ and then Laplace uniqueness in $E$ on each momentum restriction. The measure is zero. Hahn–Banach and the measure representation of the dual prove density. Integrate the approximation against the convolution, whose mass is at most $b^4$. The coefficients can be very large. (4) gives no fixed precision certificate from a few delays. If estimating via draws, two independent Wilson draws give a product of expectations, whereas repeating the same draw can add its self-covariance.

## 4. What can be put on one Wilson field

Let $\mathcal H_b$ be the closed subsystem generated by the uniformly bounded families with their products and translates. Use the same phase and same continuum limit. For this subsystem the support of $\nu_F*\nu_G$ for two bounded centered local families belongs to the **original joint spectrum**. In fact center at the cutoff and use the product $F\,\tau_{Re_1}G$ at fixed physical $R$, then take $R\to\infty$ after refinement. At every fixed time delay and spatial displacement the reflected Gram of this product separates into the two corresponding reflected pairs at distance $R$. The covariance of the two pairs tends to zero. Each pair is a bounded raw reading of fixed physical size for the indicated delay and displacement. Reflect at the midpoint of the separation in direction 1 and use Cauchy with MA63 (2) on the two centered readings, reversing one support. More explicitly place the left reading, reversed into the future of that direction, and the right reading each with one unit of physical buffer. Insert the remaining positive separation between them as a transfer and split it in halves. The resulting absolute bound is $O_{F,G,t,x}((1+R)^{-2})$, uniform in refinement at fixed sufficiently large $R$. Rounding costs vanish by MS116 §2. Hence the product Gram tends to $c_F c_G$. The measures of the product vectors have bounded total mass by the sup bounds. Approximation on the cone exactly as in §3 proves convergence against every $C_0$ test, proving the support inclusion.

Write $m_b$ for the energy infimum on the nonempty bounded complement. By density, (1) and this inclusion, the original spectrum there contains every point with $E>\sqrt{4m_b^2+|p|^2}$ and its closure away from the vacuum. Thus if the bounded subsystem is gapless it has support throughout the future cone. Conversely a missing timelike point of mass $M$ forces $m_b\ge M/2$. Support inclusion does not assert absolute continuity of the original measure on the interior.

For rare readings the uniform raw norm of this separated product can fail even under very rapid spatial mixing. Consider two variance-one centered Gaussian smearings of a massive free scalar, with nonnegative translated bumps and correlation $0<r_R<1$ at every fixed sufficiently large separation. For $F_u=1_{\{X>u\}}/\sqrt{P(X>u)}$, the product with its translated copy has squared raw norm at least
$$
 c_R u^{-2}e^{-u^2/(1+r_R)}/P(X>u)^2\longrightarrow\infty .
$$
Indeed integrate the bivariate density on $[u,u+1/u]^2$, and use $P(X>u)\le C u^{-1}e^{-u^2/2}$. This only defeats a uniform product argument on those representatives. It does not show a surviving rare mode or failure of additivity for Wilson. Formulae (1)–(4) for products of expectations bypass this step and apply to every original local generator.

**Checks and decision.** A single massive shell of mass $a$ has two-copy threshold exactly $2a$ even if there is no corresponding single-copy continuum. A massless shell or any positive sequence of hidden shell weights at masses decreasing to zero gives positive weight in every open timelike window. If the hidden component has coefficient $\epsilon$ in a probability mixture, its self-pair contribution carries $\epsilon^2$, defeating any fixed detection tolerance. A static sign is removed by positive-energy restriction, so use MA63 separately. For comparison with algebraic spectral addition see Dirk Schlingemann [Lemma 4.3 and Proposition 4.2](https://arxiv.org/pdf/hep-th/9512100#page=14), concerning composed interpolating automorphisms, which are not supplied here. Compared MC55, ST54, MA54 and nearby records, and searched indexed main and open PRs for Wilson spectral convolution, with no direct hit in the returned material and an incomplete code search. Next test a signed Euclidean combination in (4) approaching a compact rest window at the MP112 running. The needed vanishing, interaction and unrestricted one-field product argument remain open.
