# A Wilson vacuum estimate in terms of separated returns alone

26 December 2026 UTC. Working proof, same-family review only. Use ordinary four-dimensional isotropic pure SU(2) with probability Haar and plaquette cost $\beta(1-\tfrac12\operatorname{Tr}U_p)$. At each finite cutoff use one jointly translation-ergodic infinite-volume law with the axial and diagonal symmetries, positivity and cone hypotheses of [MA63 §§1–3](match63.md) and [MA53 (2)](match53.md). The normalized cylinder transfer has both spatial halves, time links integrated and its actual Perron divisor. The estimates apply **after** the stated phase selection and volume limit. No pressure bound or empirical input.

## 1. The estimate

Let $I$ consist of time and either two or three spatial axes, $d=|I|$. A centered gauge-invariant reading $f$ has finite raw second norm at the cutoff and lies in $|x_i|<w/2$ for $i\in I$ with even $w$. There is no diameter bound in an omitted coordinate. Use finite supports. Let $\theta_i$ be linear reflection about $x_i=0$, including link reversals. With $V_i f=[\tau_{(w/2)e_i}f]_i$ in the reflected space for axis $i$, put
$$
 A=\sum_{i\in I}\big(\|V_i f\|^2+\|V_i\theta_i f\|^2\big).
$$
These are ordinary reflected two-point functions of separated copies. Write $R_i$ for the positive unit-step transfer and $e_i^*=-\log R_i$ for lattice energy. Then
$$
 \|1_{[0,u]}(w e_0^*)V_0 f\|^2\le C A\min(1,u^{d-2}),\qquad
 \langle V_0 f,R_0^n V_0 f\rangle\le C A(1+n/w)^{-(d-2)}.       \tag{1}
$$
There is **no uniform bound on raw norms**. For a scalar in four directions $A=8\|V_0 f\|^2$. Thus even division by a vanishing separated norm is allowed at this stride. The estimate places no lower bound on the signal after an additional physical delay.

**One parity.** First let $\theta_i f=s_i f$ for each $i\in I$. Write $F$ for the raw translation density at stride $w$ in these $d$ directions with probability Haar convention. Absolute continuity follows from MA63 (1) at this individual cutoff for a larger enclosing even stride in all axes. Indeed a multiple of $w$ works, since the finite covering sending stride $w$ angles to the larger stride carries null sets to null sets, and we can take marginals. There is no uniform use of that earlier raw estimate. The measure $\nu_i(d\lambda,dp)$ of $V_i f$ in $R_i^w$ and the remaining $d-1$ stride momenta is absolutely continuous in $p$ by raw contraction tested on tangential polynomials. Its disintegration against $dp$ is denoted $\nu_i(d\lambda,p)$. It has no mass at $\lambda=1$ by the cone and absolute continuity. Write $E_i$ for averaging over $q_i$ only.

At each nonzero lag $k$ the axial Fourier coefficient on the fiber $p$ is $s_i\int \lambda^{|k|-1}d\nu_i(\lambda,p)$, by placing the two copies as in [MA63 (3)](match63.md). Hence
$$
 F-E_iF=s_i\int H_\lambda(q_i)d\nu_i(\lambda,p),\qquad
 H_\lambda(q)=\frac{2(\cos q-\lambda)}{1-2\lambda\cos q+\lambda^2}. \tag{2}
$$
Indeed $H_\lambda$ has mean zero, minimum $-2/(1+\lambda)$ and first Fourier coefficient one, so its $L^1$ norm is at most four. This justifies integration up to $\lambda\uparrow1$ and Fourier uniqueness. Subtract **only** the constant density $b=\int F=\|f\|_{\rm raw}^2$. For the signed function $G=F-b$,
$$
       \|G\|_1\le\sum_i\|(1-E_i)F\|_1
                    \le4\sum_i\|V_i f\|^2.                         \tag{3}
$$
The first inequality follows by telescoping the commuting averaging operators.

**High angles.** Almost everywhere on $|q_j|\ge\delta$ for any $j\in I$, fixed $\delta>0$,
$$
                         |G(q)|\le C_\delta A.                      \tag{4}
$$
Indeed $\int d\nu_i(\lambda,p)=|\int e^{iq_i}G(q)dq_i|\le E_i|G|$. For $i\ne j$ the cone gives $|\sin(q_j/2)|\le\sinh((-\log\lambda)/2)$, so $\lambda\le\rho_\delta<1$. Thus $|G|\le C_\delta E_i|G|$ by (2). For $i=j$ this same bound holds since $H_\lambda(q_j)$ is bounded there even without a cone restriction. Apply the inequalities for $i\ne j$ successively, keeping $q_j$ fixed, then use the last inequality under those integrals and (3). This proves (4) without assuming that the constant-subtracted density is positive.

**Two angles in one fiber.** With $i=0$, take $q_0$ in $[\pi/3,\pi/2]$ and $q'_0$ in $[2\pi/3,5\pi/6]$. For $D_\lambda(q)=1-2\lambda\cos q+\lambda^2$,
$$
 H_\lambda(q_0)-H_\lambda(q'_0)
 =\frac{2(1-\lambda^2)(\cos q_0-\cos q'_0)}
       {D_\lambda(q_0)D_\lambda(q'_0)}\ge c(1-\lambda).
$$
Subtract (2) at the two angles, averaging over the arcs to avoid exceptional points. By (4), $\int(1-\lambda)d\nu_0(\lambda,p)\le C A$ for almost all $p$. On the shell $u/2<-\log\lambda\le u\le1$ the factor is at least $cu$ while the cone confines $p$ to volume $O(u^{d-1})$. The shell costs $C A u^{d-2}$. Sum dyadically. For arbitrary $f$, resolve the $2^d$ simultaneous axial parities and apply Cauchy in the temporal reflected space. By finite Fourier orthogonality the sum of $\|V_i f_s\|^2$ over parity pieces is exactly $(\|V_i f\|^2+\|V_i\theta_i f\|^2)/2$, since the other reflections act tangentially. This proves the projection estimate. Integrate it against the exponential kernel for $n>0$ and use the original norm at $n=0$.

## 2. Consequences for matching

Take inverse spacings $m\to\infty$, $w=O(m)$, $A=O(1)$, with constants depending on the reading. For a common strongly continuous match of the centered reflected Gram entries at fixed physical lags, (1) kills the time-invariant projection on every matched centered reading, by sending physical time to infinity **after** refinement. A positive shift of the whole reading only contracts. The same conclusion holds if bounds on $A$ are available only after choosing a larger enclosing stride of order $m$ for a reading already matched closer to the plane. The increase just delays the temporal return by a bounded physical time. Bound later integer returns by monotonicity and (1). Thus matching finite separated returns for both orientations of the rotated readings suffices. Products can be treated as whole readings. The result gives a simple vacuum when the centered span is total off the chosen constant.

One can also construct such a completion. At each cutoff take **all** these sequences $V_0 f$ with an additional positive physical time buffer, together with the constant, their translates and finite linear combinations. Use a single free ultralimit of reflected Gram entries, quotient the null space and complete. A countable selection instead admits a common subsequence for rational shifts. Above physical energy $K$, the buffer gives a squared norm tail at most $A e^{-c K}$ for sufficiently large $m$, and on the lower band every one-step momentum is $O(K/m)$ by MA53. Thus rounding shifts has vanishing cost and translations and the positive time semigroup are strongly continuous by the band split and density. Their time vacuum is simple by (1). For $d=3$ the support can extend arbitrarily far along one spatial direction. The two other spatial directions and time must still have the stated separated estimates. No bound on the ambient raw translation representation of this enlarged class has been used.

For nontriviality, take [MP112 (1)](match112.md) on its phase-selection and packet hypotheses. It supplies on one law at each cutoff a bounded reading in a physical box with the difference of returns at physical delays four and eight bounded below by $\delta/2$. Centering leaves the difference unchanged. Its separated estimates are bounded by raw contraction. Moving it farther forward to fit a common enclosing stride and adding a fixed buffer retains positive norm. Indeed its centered squared norm is uniformly bounded, the earlier return is at least $\delta/2$, and Jensen on its spectral measure gives a positive lower at every larger fixed delay. Thus the same calibration gives a nontrivial enlarged completion. MP112 allows a wide coupling range. This gives no such witness at a prescribed logarithmic running. Identifying the completion with the interacting local field space, checking totality there and proving a positive physical edge remain open. An additional static sign in a mixture evades (3) through an atom at the common origin.

## 3. A stronger power outside two symmetry classes

Let the signed permutations of the $d$ chosen directions act about the same center, with the swaps and their translated diagonal reflection tests on this law. If both the group average of $f$ and its group average weighted by the determinant vanish, then (1) holds with power $d$. The determinant condition matters to the argument when the raw norms diverge.

For mixed axial signs, (2) is monotone increasing in $\cos q_i$ on each even fiber and decreasing on each odd one. Thus (4) bounds $G$ from below by moving an even coordinate into $[2\pi/3,\pi]$ when all angles are small, and from above by moving an odd one. Therefore $|G|\le CA$ everywhere up to null sets.

For a pure axial parity, all $s_i=s$, suppose that one swap $i,j$ acts by $-s$. By the preceding one-sided comparison $sG\ge-CA$. Push $sG$ forward to $t=q_i-q_j$, $p=(q_i+q_j,q_{\ne i,j})$. Its density $H(t,p)$ is the average over two preimages. For almost all $p$, the nonzero Fourier coefficients in $t$ are real nonpositive. Indeed test each positive lag $l$ against squared translation polynomials in the tangential coordinates. Reflection across $x_i-x_j=lw$ maps the reading to its translate by $lw(e_i-e_j)$ times $-s$, commutes with those translations and separates the supports. The constant subtracted from $F$ does not affect this test. Hence the sign by diagonal positivity. Negative lags follow by conjugation.

For $|t|\ge\pi/3$, (4) bounds $|H|$ because at least one angle has magnitude $\ge\pi/6$. On the complementary arc $H\ge-CA$ and $\cos t\ge1/2$. Thus $\int H\cos t\,dt\le0$ bounds $\int|H|\,dt\le CA$, with probability Haar throughout. The Fejér means at zero are bounded below by $-CA$. Using the signs and taking their order to infinity shows that the absolute sum of the nonconstant coefficients is at most $CA$. Therefore $|H|\le CA$. The lower bound on both values being averaged now gives $|G|\le CA$. For a general pure axial parity with the two averages zero, write it as the average of $f-\chi(g)gf$ over permutations, using $\chi=1$ for $s=1$ and permutation sign for $s=-1$. Telescope a word for $g$ by successive left multiplications. Each summand has the required swap sign, preserves axial parity and has its own separated cost at most $4A$ by symmetry and Cauchy. The group size is bounded. Use reflected Cauchy to sum the estimates on these pieces.

Finally for any piece with $|G|\le CA$, the order-$k$ Fejér mean in the temporal angle at zero minus its constant coefficient is bounded by $2CA$. Its absolute value by (2) is
$$
 2\int\sum_{l=1}^k(1-l/(k+1))\lambda^{l-1}d\nu_0(\lambda,p).
$$
Take $k=\lceil1/u\rceil$ for $u\le1$. On the band the inner sum is at least $c/u$. The cone volume supplies the remaining $u^{d-1}$. This proves the stated improvement. With the raw bound, [MT200 (1)](match200.md) already has power four in four dimensions for all nonscalars. Without it the signed density here could have a negative singularity for the determinant component.

## 4. Why the third direction matters

Equations (2)–(4) and §3 still work for $d=2$, giving power two **with both symmetry exclusions**. Without those exclusions the general shell estimate costs a constant per shell. This failure occurs for shrinking physical supports in a massless comparison.

Use the centered Gaussian field on $\mathbb Z^4$ of covariance density $[4\sum_i\sin^2(p_i/2)]^{-1}$, probability Haar. It is mixing by Fourier decay and Gaussian pairing. Its axial covariance at lag $n$ has spatial Fourier density
$$
 \frac{e^{-|n|E(p)}}{2\sinh E(p)},\qquad
 \sinh^2(E(p)/2)=\sum_{i=1}^3\sin^2(p_i/2),
$$
by geometric summation. This gives positivity and the cone on the linear fields. Wick products give the same properties on the Gaussian Hilbert space by tensor powers, using subadditivity of $|\sin(p/2)|$ and superadditivity of $\sinh$ on the positive half-line. The diagonal reflections are positive as well. First add a positive mass on finite symmetric boxes with zero boundary. Given the sites on a swap plane the two sides are independent reflected copies, since no nearest-neighbor edge jumps across it. Send the box to infinity at fixed positive mass by the convergent nearest-neighbor walk expansion of the inverse and then decrease the mass to zero by integrability. The argument also applies to translated planes.

Measure only axes 0 and 1. Use the point field multiplied by $m$ and acted on by a real polynomial $P$ of the positive transverse lattice Laplacian multiplied by $m^2$ on axes 2 and 3. For fixed $P$ its return at separation $\lfloor am\rfloor$ along either measured axis, $a>0$, converges to
$$
 \int_{\mathbb R^2}|P(|q|^2)|^2 W_a(q)\,\frac{dq}{(2\pi)^3},\qquad
 W_a(q)=\int_{\mathbb R}\frac{e^{-a\sqrt{v^2+|q|^2}}}{2\sqrt{v^2+|q|^2}}\,dv.
$$
Indeed rescale $p=(v,q)/m$ and dominate by a polynomial times $e^{-ca|(v,q)|}/|(v,q)|$ using the comparable lattice dispersion on the principal cube.

For integer $j\to\infty$ take the disk indicator $|q|\le e^{-j}$ normalized to unit norm in the displayed measure at $a=1$. Its squared norm is $1+O(\log j/j)$ throughout $1/j\le a\le j$. Indeed $W_1(q)\ge c\log(1/|q|)$ near zero by integrating $|q|\le v\le1$, and $|\partial_a W_a|\le1/a$. Approximate the normalized indicator to $1/j$ in the measure at $a=1/j$ in second norm by $P_j(|q|^2)$. Polynomials in $q$ are dense since the measure has an exponential moment. For a function orthogonal to all polynomials the transform of the corresponding signed density is analytic near real frequencies by Cauchy and has all derivatives zero at zero. Fourier uniqueness finishes. Average over the orthogonal group to get a polynomial in $|q|^2$. Compare Marcel de Jeu [p. 5, Theorem 2.3](https://arxiv.org/pdf/math/0111019#page=5) for a more general density criterion.

Choose $m_j$ sufficiently large for convergence within $1/j$ at both delays $1/j,j$ and $\deg P_j/m_j\le1/j$. The supports shrink in physical units. Monotonicity in the measured directions gives limiting return one at **every** positive physical separation along either axis, including both orientations. After a fixed positive time buffer the centered limiting vector is a nonzero time invariant. A scalar under the two measured directions has thus escaped. The unused rotated returns cannot stay bounded at fixed positive separation in a third direction by (1). This is a control of the reflection argument alone and supplies no Wilson field or rate.

**Search, scope and verification.** On the branch compare MA63 §§2–4, [MT200 §§2–4](match200.md), [CB204 §5](critics204b.md) and [MS116 §1](matched116.md). Code searches on main for separated returns, simple vacuum and contact subtraction and the open PR search for vacuum simplicity returned no matches. Compare Jürg Fröhlich, Robert Israel, Elliott H. Lieb and Barry Simon [p. 27, Theorem 4.6](https://www.math.caltech.edu/SimonPapers/93.pdf#page=27) on infrared bounds via Gaussian domination for difference interactions. Here only the reflected spectra and cone enter. Arshid Shabir, Bobby Eka Gunara and Mir Faizal [(M.120)–(M.126)](https://arxiv.org/pdf/2612.30552#page=373) use full density and a common exponential on a centered core. The projection argument for simplicity here uses a power bound, which still admits a massless scalar. Independent and formal verification open.

[Exact diagnostics](vacuum205b.py) check the two-angle difference with an arbitrarily large constant in the examples, the parity sum for asymmetric orientations and dyadic shell weights in three and four directions. The same examples detect omitting a normal orientation and trying to remove the factor $1-\lambda$ uniformly in that two-angle extraction.
