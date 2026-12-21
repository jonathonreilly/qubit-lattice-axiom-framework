# DP135. A bounded Wilson product in one fixed box detects a half-line of masses

21 December 2026 UTC. Working argument on the volume-first phases of [MP112 §§1,4](match112.md) with the reflection, cone, common refinement and simplicity inputs of [MA63](match63.md), [MC55 §§1–5](mass55.md) and [MS116 §§1–2](matched116.md). Pure four-dimensional isotropic Wilson SU(2), probability Haar, plaquette exponent $\beta_m$ times half trace. Use the physical transfers of this law, with time links integrated and both magnetic halves and true Perron division in finite notation. No heat bound, new empirical input or independent verification.

## 1. One placement, all open windows

In the common time-reflected space write $H,P$ for energy and three-momentum, $\Pi$ for their joint spectral projection and $\nu_X$ for the measure of $[X]$. Use **centered, uniformly bounded** gauge-invariant local readings $F,G$ of strictly positive physical time buffer, continuous under physical translation in raw second norm in the common limit. Here require the cutoff modulus as in the rectangular averages of [CQ111 §§2,4](calibrate111.md), so all translated products and reflections use the same limit. Write $x=x_1$. After placement let both supports have $0<t\le W$, $0\le x\le W$ with $W>0$, and transverse coordinates in a common box of widths $W$. Define
$$
 v(r)=[F\,\tau_{r e_1}G],\qquad r>2W,\qquad
 \lambda=\nu_F*\nu_G
$$
with convolution by addition of **all four** energy and momentum coordinates. Use the full measures, with centering making the vacuum weights of the factors zero. For any nonempty open interval $I\subset(2W,\infty)$,

* All but at most countably many $r\in I$ satisfy
$$
       \operatorname{supp}\nu_{F\,\tau_{r e_1}G}
                          \supset \operatorname{supp}\lambda .       \tag{1}
$$
* For every open window $O$ with $\lambda(O)>0$, the vectors $\Pi(O)v(r)$ for $r\in I$ have infinite-dimensional closed span, even restricting $r$ to a dense subset of $I$. This persists on centering the product. It concerns rank in an open window, not spectral multiplicity at a point.
* For every nonempty open interval $J\subset(0,\infty)$ the closed span of $e^{-tH}v(r)$ for $r\in I$, $t\in J$ contains **every** $v(R)$, $R>2W$. Thus one may use bounded spacetime windows of placements even for the whole distant pair family. No common bound on coefficients in this span is asserted.

Take both factors to be the centered calibrated mark of MP112 (1). Its smoothed original has modulus at most one, hence the centered mark has raw second norm at most one. By CQ111 one can take $W=2$, $I=(5,6)$. Put $\mu=\inf\operatorname{supp}(E_*\nu_F)$. Then (1) includes
$$
 \boxed{\quad E\ge\sqrt{4\mu^2+|p|^2},\qquad
                0\le\mu\le\tfrac14\log(2/\delta).\quad}          \tag{2}
$$
In particular a **single** bounded product, centered if desired, sees every open invariant-mass interval meeting $[2\mu,\infty)$, with the mass defined by $\sqrt{E^2-|p|^2}$. The exceptional countable set is not computed. For a deterministic family one can use the rational placements in $I$ together. All these conclusions hold inside the same completion including that of [CF133 §4](contact133.md) on its inputs. They require no identification of arbitrary renormalized fields.

## 2. The two transfers give different information

For $T\ge0$, $y\in\mathbb R^3$, set $A_X=\overline{\theta_0 X}\,\tau_{(T,y)}X$, with linear time reflection $\theta_0$. Put $B=\|F\|_\infty\|G\|_\infty$ using uniform bounds. At fixed physical distances take the common cutoff limit first. Then
$$
 \begin{split}
 \langle v(r), e^{-TH+iy\cdot P}v(r)\rangle
 &= E[A_F\,\tau_{re_1}A_G]\\
 &= E A_F\, E A_G+O\big(B^2 D^2/r^2\big),\qquad
 D=3W+T+2|y|_\infty,\qquad r\ge 2D.                              \tag{3}
 \end{split}
$$
Indeed center both blocks, then use the $x$ transfer. The gap is at least $r-D$. Split the intervening power in half and use reflected Cauchy and MA63 (2) in $x$ on each centered block with enclosing width at most $D$ up to rounding. Both centered raw second norms are at most the respective squared supremum bounds. This also gives $v(r)\rightharpoonup0$ as $r\to\infty$ by pairing with any bounded local future test and separating the single centered $G$ from the fixed other factors, then using density in the closed bounded span. The vectors already lie in this span so the weak limit holds in the ambient space too.

The joint measures of $v(r)$ converge weakly to $\lambda$. Their masses converge by (3) at zero. Large energies cost uniformly little by retracting half the common time buffer and using raw contraction, and $|p|\le E$ by MC55. The transforms in (3) determine the measure by Fourier and Laplace uniqueness. Thus every open $O$ with $\lambda(O)>0$ has $\liminf_{r\to\infty}\|\Pi(O)v(r)\|^2\ge\lambda(O)$. The same weak convergence holds for centered products since their means vanish at infinity. For the calibrated pair the limiting squared norm is at least $4\delta^2$ since $e^{-4E}-e^{-8E}\le1/4$. Its limiting four-minus-eight return is at least $\delta^2/4$ by the difference of squares.

## 3. A cut separating just one of the four readings

The required fact is **norm analyticity** of $u(r)=e^{-LH}v(r)$ on $r>2W$, where $L=2W$. The input for the diagonal time $d=(t+x)/\sqrt2$, tangent $q=(x-t)/\sqrt2$, is the continuum positive contraction semigroup with joint spectrum $E_d\ge |p_q|$ of MC55 §2 with the sign of $x$ reversed. Its hypotheses use the raw-continuous translated algebra, diagonal reflection and the original axial reflection interchanging the diagonal coordinates, as in MS116 §2. No rotation by 45 degrees of the Wilson law is assumed.

Fix $r_0>2W$ and put $h=\min(W,r_0-2W)>0$. For real $|s-r_0|\le h/8$ consider the raw four readings in $\langle u(s),u(r)\rangle$. In $t+x$, the future $G$ anchored at $r_*=r_0-h/2$ starts at or above $L+r_*$. The other three end at or below
$$
                 L+2W,\qquad W-L,\qquad s+W-L.
$$
There is a gap of at least $h/2$. Cut diagonally inside this gap. The past slot of this cut contains **three** factors, reflected and conjugated as required for the inner product, the future slot one. The product of their raw second norms is at most $B^2$. Displacing the single $G$ from $r_*$ to $z$ gives the joint multiplier
$$
          \exp\{(z-r_*)(-E_d+i p_q)/\sqrt2\}.
$$
Thus as a function of $r$, the Gram entry extends holomorphically to $|z-r_0|<h/4$ with bound $B^2$ uniformly in $s$, by the cone. All real comparisons here use strict gaps.

For clarity, no simultaneous complex deformation of both slots is needed. Set $b_j=\pi^{-1}\int_0^\pi u(r_0+(h/8)\cos t)\cos(jt)\,dt$. The vector is continuous by raw continuity. With real $s$ in the interval above,
$$
      |\langle u(s), b_j\rangle|\le B^2 2^{-j},\qquad
      \|b_j\|^2\le B^2 2^{-j}.                                   \tag{4}
$$
For the first estimate substitute $(\zeta+\zeta^{-1})/2$ for $\cos t$ and take the Laurent coefficient on $|\zeta|=2$, whose image has modulus at most $5/4$ before scaling by $h/8$. Integrate the other real slot for the second. The series $b_0+2\sum_{j\ge1}b_j\cos(jt)$ now converges in norm for $|\Im t|<(\log2)/2$ and equals the given vector on the real axis by Fourier uniqueness. Inverting cosine near $\pi/2$ proves the assertion at $r_0$.

If a vector annihilates $e^{-tH}v(r)$ on $I\times J$, analytic continuation in $\Re t>0$ gives annihilation at $L$. Norm analyticity extends this assertion in $r$ **at $L$**. To reach time zero, for each fixed $t\ge L$ apply the same continuation to $e^{-(t-L)H}u(r)$ and then use time analyticity and continuity down to zero. This proves the span assertion. For the rank assertion, a finite-dimensional span of $\Pi(O)v(r)$ on $I$ gives a finite-dimensional span of $\Pi(O)u(r)$ there and hence everywhere by analyticity. Injectivity of $e^{-LH}$ preserves linear independence. This contradicts weak vanishing with a positive lower norm in §2. Centering only removes a one-dimensional contribution. For a countable base of open windows with positive $\lambda$ mass the analytic vector $\Pi(O)u(r)$ is nonzero somewhere and so has only isolated zeros. The same holds with the vacuum subtracted. Taking their union proves (1).

## 4. Which masses and which representation

By MC55 (1) the calibrated word has positive-energy measure equivalent in squared mass and momentum to its squared-mass marginal times Lebesgue momentum. Its energy infimum is therefore its mass infimum. Motion $\int(e^{-4E}-e^{-8E})d\nu_F\ge\delta/2$ and total weight at most one give (2)'s bound. The support contains the entire lower mass shell by closure, including its vertex if $\mu=0$. At fixed total momentum $p$ take momenta $p/2\pm k$ on this shell, $k\perp p$. Their total energy is $\sqrt{4\mu^2+|p|^2+4|k|^2}$. Every sum of support points belongs to the convolution support. This proves (2).

The joint spectrum on the **closed bounded span** is additive. Indeed the raw-continuous bounded local families are total there by MS116 §2's reflected approximation with small translation averages. For any two nonvacuum spectral points choose open neighborhoods excluding the vacuum and centered such families with positive weight there, then apply (1) with a sufficiently large common $W$ after spatial placement. Shrink the neighborhoods and use closedness. The vacuum adds zero. This reasoning also holds in any bounded translated product system with the indicated density and closure properties. It does not use a real-time local field algebra.

Under [WT134 §5](totality134.md), each calibrated factor may be replaced by its bounded shell sum, using tolerances tending to zero. Indeed at $r\in(5,6)$ the two enlarged cubes on each side are disjoint, and both future cubes are separated from both past cubes. In the mixed and squared reflected norms replace one factor at a time by that section's exterior estimate. Thus the product vectors themselves agree in the limit. No convergence of any individual walk or fixed coefficient list follows.

## 5. A conditional upgrade to an absolutely continuous component

Here add **two unproved inputs** on the same bounded completion.

1. The centered bounded span has a gap $g>0$. Use it in direction $x$ by the signed axis symmetries. Thus two bounded local blocks at $x$ gap $D>0$ have connected expectation bounded by $e^{-gD}$ times the product of raw second norms, by the $x$ transfer on the centered blocks. One can leave arbitrarily small positive buffers at each face and take them down to zero. There is no diameter factor.
2. Some $F$ as above has positive measure on an isolated mass $a>0$ in its **own** mass law, with an open interval about $a$ containing no other support of that law.

Then the bounded completion contains a reducing translation subspace of countably infinite multiplicity with Lebesgue measure in $(E,p)$ throughout
$$
                 E>\sqrt{4a^2+|p|^2}.                              \tag{5}
$$
This subspace lies in the local span (8) below. One actual bounded product there has a joint absolutely continuous component equivalent to Lebesgue on (5). There is no assumption of a Minkowski local operator creating $F$. This claim only concerns translations.

### Separate the packets using a bounded generator

Write $M=e^{-H}$, $w(k)=\sqrt{a^2+|k|^2}$, $b(k,l)=e^{-w(k)-w(l)}$. Use $\rho(dk)$ for the restriction of $\nu_F$ to this shell in momentum coordinates. It is equivalent to $d^3k$ by MC55 (1). For a fixed rational $c$ take the open domain
$$
       D_c=\{(k,l): b k_1/w(k)<c<b l_1/w(l)\}.
$$
We construct an isometry of $L^2(D_c,\rho\otimes\rho)$ intertwining multiplication by $b,k+l$ with $M,P$. It suffices to use a dense space of finite sums of smooth compactly supported tests $f$ in small rectangular momentum patches $K\times L'\subset D_c$. Fix the two filters below for each patch.

In $K$ choose an interval $A\subset(0,1)$ containing the desired $e^{-w(k)}$ and excluding all other $e^{-E}$ in the support over $K$, with a positive margin $d$ on both sides of the selection. This follows by shrinking the patch at its central momentum using isolation of $a$. Use the analogous choice in $L'$. For an integer $N$ put
$$
      p_N(X)=\sum_{j/N\in A}\binom Nj X^j(1-X)^{N-j}
            =\sum_{i=0}^N p_{Ni}X^i .
$$
Here $0\le j\le N$. On $[0,1]$ the polynomial is between zero and one, its coefficient absolute sum is at most $3^N$, and on the indicated support it differs from the shell indicator by at most $2e^{-2Nd^2}$. For the latter view it as a binomial probability. The centered Bernoulli log moment generating function has second derivative at most $1/4$ by the tilted variance. Exponential Markov at $\pm4d$ for the sum gives the bound. Write $q_N$ for the other filter and for $t\ge1$ use
$$
         N_f(t)=\lfloor C\log(2+t)\rfloor
$$
with $C$ fixed on each patch large enough that $2Cd^2>6$ for both margins. Write $N(t)$ when the patch is clear.

Define the actual map and the comparison in $L^2(\nu_F\otimes\nu_F)$ by
$$
 \begin{split}
 J_N(f)&=\iint\check f(y,z)
 \sum_{i,j}p_{Ni}q_{Nj}
       [\tau_{(i,y)} F\,\tau_{(j,z)} F],dy\,dz,\\
 j_N(f)&=f(k,l)p_N(e^{-E_1})q_N(e^{-E_2}).
 \end{split}                                                     \tag{6}
$$
The convention is $f(k,l)=\int\check f(y,z)e^{i(k\cdot y+l\cdot z)}dy\,dz$. These are norm integrals by raw continuity, uniform boundedness at each fixed $N$ and smooth compact momentum support. First take the Wilson continuum limit at every fixed placement. The following $t$ is an auxiliary real parameter in that limit.

For $f_t=e^{-itb}f$, $h_t=e^{-itb}h$ on any such two patches, integers $N=N_f(t)+O(1)$, $N'=N_h(t)+O(1)$ and $u,v\in\{0,1\}$,
$$
 \langle M^u J_N(f_t), M^v J_{N'}(h_t)\rangle
   =\langle X^u j_N(f_t), X^v j_{N'}(h_t)\rangle+O_A(t^{-A}),
 \qquad X=e^{-E_1-E_2},                                         \tag{7}
$$
for every finite $A>0$. Each side uses its own patch filters. To justify the error, keep first the placements
$$
                   y_1<(c-\eta)t,\qquad z_1>(c+\eta)t
$$
with $\eta>0$ fixed small enough for both compact supports. Outside these placements the phase $-t b-k\cdot y-l\cdot z$ has gradient bounded below in length by $c_f(t+|y|+|z|)$ on the support. This follows from $-\nabla_k b=b k/w(k)$ and the analogous formula for $l$, with the large-radius bound by the triangle inequality. Repeated integration by parts with the gradient divided by $i$ times its squared length gives decay of every order in $t+|y|+|z|$ there. Each derivative of the vector coefficient is $O((t+|y|+|z|)^{-1})$ by smoothness on compact support and that lower bound. The full first norm of the transform is $O((1+t)^6)$ by the same argument at large radius and the trivial bound inside it.

The degree is logarithmic so the coefficient cost is only polynomial. Now the omitted tails after summation cost $O_A(t^{-A})$. For retained placements on both sides, separate the two left readings from the two right readings by the $x$ transfer. The gap is at least $2\eta t-W$. The connected error of this step costs at most
$$
       C_{f,h}(1+t)^{12} 3^{2N+2N'}e^{-g(2\eta t-W)} .
$$
In each disconnected pairing the common forward shifts $u,v$ add to the separate delays $i,i'$ or $j,j'$. Restoring all placements in those pairings costs the same tail bound. Spatial Fourier transformation now gives precisely (7). This step would fail with only (3)'s power estimate.

### Convergence and the joint measure

At each continuity interval of $N(t)$ differentiate
$$
           Z_t(f)=e^{itM}J_{N(t)}(f_t).
$$
The norm of its derivative is $\|M J_N(f_t)-J_N(b f_t)\|$. Squaring and applying (7) to all terms gives $\|(X-b)j_N(f_t)\|^2+O_A(t^{-A})$. On the selected pair of shells the first multiplier vanishes. Else at least one filter is $O((2+t)^{-6})$. Hence the derivative norm is integrable. At a jump, use (7) with the two neighboring degrees to compare the squared difference with $\|j_{N+1}(f_t)-j_N(f_t)\|^2$, again giving a norm $O((2+t)^{-6})$. The jump times grow geometrically. The resulting limit $Z(f)$ exists in norm.

For finite sums keep the patch labels until applying (7). The limit inner product is exactly $\int\bar f h\,d(\rho\otimes\rho)$ since the phases cancel and the two filters of each side tend to the same shell selections where their test is nonzero. This proves independence of decomposition and the isometry by density. Spatial shifts act by $e^{iy\cdot(k+l)}$ by (6). The derivative estimate without differentiation gives $M Z(f)=Z(b f)$ by taking limits. The range reduces the spatial group and the bounded self-adjoint $M$, hence also $H$ by spectral calculus. There is no scattering completeness assertion.

Finally set $p=k+l$, $E=w(k)+w(l)$. At fixed $p,k_2,k_3$ the derivative in $k_1$ is $k_1/w(k)-l_1/w(l)<0$ on $D_c$. Thus $(E,p,k_2,k_3)$ are smooth local coordinates. To see that the images in $(E,p)$ cover (5) as $c$ varies, take $k=p/2-r e_1$, $l=p/2+r e_1$ with $r>0$. The total energy increases strictly from the boundary to infinity by strict convexity, and a rational $c$ fits between the two velocities multiplied by $b$. Cover (5) by countably many open coordinate boxes in the image, each with a fixed smaller open two-dimensional fiber box lying in one chart over the whole base box. Restrict to disjoint successive base differences. Their spatial-energy ranges in the target are orthogonal even if different $c$ were used. On each chart the measure is equivalent to Lebesgue by the Jacobian and MC55, so changing density gives a Lebesgue copy times the infinite-dimensional separable fiber. This proves (5).

### The subspace is generated inside a fixed physical box

Take $G=F$ and the products
$$
         e^{-sH+iy\cdot P}[F\,\tau_{(t,z)}F],\qquad
         0<s,t<1,\quad |y|_\infty<1,\quad
         2W+1<z_1<2W+2,\quad |z_2|,|z_3|<1 .                 \tag{8}
$$
Their joint closed span $\mathcal L$ reduces translations. Indeed $E\ge |p|$ makes common translations holomorphic for $\Re s>|\Im y|$ in the time representation. Test against an orthogonal vector, continue in each real variable and let $s\downarrow0$. This includes all common shifts of each indicated pair, so the closed span is invariant under the spatial group and all self-adjoint semigroup elements.

First $\mathcal L$ contains $[F\,\tau_{(t,z)}F]$ for all $t\ge0$, $z_1>2W$. Use §3 on $e^{-2WH}[F\,\tau_{(t,z)}F]$ for $t>0$ and $z_1>2W$. The diagonal gap at the real center only increases with $t$, since the single late mark moves up while its mirror moves down. The two transverse coordinates do not enter the gap. The diagonal cone also gives $E_d\ge |p_2|,|p_3|$ on the single slot. Indeed by MC55 (6), translated into its strict wedge, this slot's diagonal squared-mass measure has the time null sets and hence no negative squared mass. Translation into the wedge preserves null sets by the strictly positive normal multiplier. Thus for a small complex change of **any one** of $t,z_1,z_2,z_3$ in the moving slot one can first retract it a small distance in the diagonal normal while still leaving a strict gap. The reserved real normal distance dominates the magnitude of the complex change times the sum of the corresponding coordinate projections. The spectral multiplier has modulus at most one, uniformly in the other real slot nearby. Equation (4)'s proof with a smaller radius gives separate norm analyticity in these four variables. Continue one real variable at a time from (8). Since $\mathcal L$ reduces $e^{-2WH}$, its injectivity removes the extra shift. Continuity gives $t=0$.

For fixed $i\ge0$ and $z_1>2W+i$, the pairs $[\tau_{(i,0)}F\,\tau_{(j,z)}F]$ are now in $\mathcal L$ for $j>i$ by common translation. After the same extra shift $2W$, the diagonal argument applies for **all** $j>0$ because the future left mark's $t+x$ upper bound increases by only $i$. Continue in $j$, remove the extra shift and take $j$ to zero by continuity. Thus $\mathcal L$ contains these pairs at arbitrary $j\ge0$.

All retained packets in (7) belong to $\mathcal L$ for large $t$, since their spatial separation $2\eta t$ exceeds $2W+N(t)$. The discarded part of (6) tends to zero in norm by the same first-norm tail bound. The unitaries $e^{itM}$ preserve $\mathcal L$. Thus the whole subspace in (5) lies in $\mathcal L$. Density of rational placements follows by raw continuity. This is a closed **linear span**, with potentially very large coefficients.

### A single product with an absolutely continuous component

Project $e^{-2WH}[F\,\tau_{(t,z)}F]$ into the copy of $L^2(\text{region (5)},dE\,dp;\ell^2)$ just constructed. For rational $t,z$ from the relative intervals in (8), the union of the sets where these projected functions are nonzero has full Lebesgue measure in (5). Otherwise a positive-measure complement would support vectors orthogonal to all of (8), since common translation multiplies by nowhere-zero scalar functions and the copy reduces translations. This contradicts containment in $\mathcal L$.

To retain that union with a single choice, use separate norm analyticity. A real analytic map of one interval into this $L^2$ has representatives analytic pointwise in that variable off one null set in $(E,p)$. Indeed take countably many inner Taylor intervals covering the parameter interval. On each, the sum of pointwise coefficient norms times the corresponding radius powers is in $L^2$ by absolute norm convergence. The series agree on overlaps outside a common null set by first comparing on a countable dense set. Wherever the function is nonzero at some rational parameter, its parameter zeros are isolated. Fubini therefore gives, for almost every parameter, a nonzero set covering the whole rational union modulo null sets. Apply this first in $t$ for all countably many rational remaining tuples at once. Fix such a $t$, then proceed in $z_1,z_2,z_3$ in turn. For the resulting pair the squared projected norm density is positive almost everywhere in (5). Any common placement in (8) preserves this. This proves the one-product claim and permits additional singular parts.

## 6. Controls and sources

* Norm analyticity, weak vanishing and convergence of spectral measures alone cannot upgrade (1) to (5). On an orthonormal basis $e_{n,j}$ with energies $1+j/n$, $1\le j\le n$, $n\ge1$, put
$$
    v(r)= e^{-r^2/2}\sum_{n\ge1}\frac{r^{n-1}}{\sqrt{(n-1)!}}\,
                       n^{-1/2}\sum_{j=1}^n e_{n,j}.
$$
The series is entire by local norm convergence. At real $r$ it has norm one and tends weakly to zero as $r\to\infty$ by the coordinate test. The measures converge to uniform measure on $[1,2]$ by Riemann sums and escape of the Poisson index. Every actual measure remains pure point. This is an abstract control. A direct sum of isolated positive masses with no product states could obey the single-word support rule of MC55 but fails (1) if there are missing intervals above the pair threshold.
* A gapless free scalar and a gapped free scalar both have full two-particle support above their respective thresholds. Neither a continuous part nor (1) establishes interactions. No equality with a physical scattering operator, completeness, gap, or exclusion of a slower rare sector of [PR127 §2](period127.md) follows. For raw second-norm inputs the products in (3) need not have controlled raw second norms. Even in the bounded case (3)'s power cannot pay the logarithmic-degree coefficient losses in (7). The next tests are a positive bounded-sector rate and isolation of an occupied mass, or a replacement for both giving summable errors in (7).
* Compared the branch index, MA63, MC55, MS116, MP112, MC98, PM129, RM130, CF133 and WT134. Main code and open PR searches for Wilson multiparticle, Haag Ruelle, Wilson Minkowski sum and additivity spectrum found no pertinent construction in the inspected results. Sven Bachmann, Wojciech Dybalski and Pieter Naaijkens, [Theorem 4.8 proof (4.30), pp. 19–20 and Proposition 5.3 proof (5.13)–(5.16), p. 26](https://arxiv.org/pdf/1412.2970#page=19), separate velocities and integrate a derivative after commuting it to the vacuum, and use energy-momentum transfer plus clustering for additivity in quantum spin systems. Here the analytic step uses a single diagonal cut, and (7) estimates the squared derivative from two Euclidean pairings after a time polynomial. Their locality and real-time operator estimates are not assumed. [Exact finite diagnostics](matching135.py) test geometry, filters, displaced pair moments and wrong alternatives. They do not test a Wilson asymptotic estimate.
