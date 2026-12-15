# Prediction across a slice in weak isotropic SU(2)

**Written argument, 15 December 2026.** A uniform contraction for a class of observables on the actual Wilson cubes. No blocking hypotheses enter. All distances inside this argument count fine lattice steps. The estimate is insufficient to iterate through the entire transfer space.

## Claim

Use the isotropic fundamental SU(2) Wilson law on a periodic $L^4$ cube, $L\ge4$ even, $V=L^4$, $\beta\ge1$, $\log\beta\le V$, with normalized Haar measure and action $\beta\sum_p h_p$, $h_p=1-\frac12\operatorname{Tr}U_p$. Use one orientation per square. Let $\mathcal B$ contain all links outside the union of the four-edge supports of a sum $F=\sum_p a_p h_p$ and no links inside. For a smaller exterior record the same inequalities hold. Write $\mathcal E(F)=\mathbb E|F-\mathbb E(F\mid\mathcal B)|^2$.

1. For every linear combination,
$$
 c\beta^{-2}\sum_p |a_p|^2\le\mathcal E(F)\le\operatorname{Var} F
         \le C\beta^{-2}\big(\textstyle\sum_p|a_p|\big)^2. \tag{1}
$$
2. Restrict to $yz$ plaquettes on one time slice. Assume $\sum_x a(x,y,z)=0$ for every transverse location $(y,z)$, with support in $R$ consecutive $x$ positions, $2\le R\le L$. The whole transverse area may be used. Then
$$
 \operatorname{Var} F\le C\beta^{-2} R\sum |a|^2,
 \qquad
 \|\mathbb E(F\mid\mathcal B)\|_2^2
                  \le(1-c/R)\|F\|_2^2 .                         \tag{2}
$$
3. For coefficients in a single nonzero $x$ frequency $q=2\pi k/L$, (2) holds with $R$ replaced by $\max(1,|1-e^{iq}|^{-1})$. Constants are absolute and can change at each appearance.

The one-step transfer on the slice, defined by conditional expectation of the next slice given the present one, therefore contracts such inputs by at least $c'/R$ in relative norm. Time reversal identifies its two directions. For a fixed strip of physical width $w$ and spacing $a$, $R=\lceil w/a\rceil$ gives a projected rate $-a^{-1}\log\sqrt{1-c/R}\ge c/(2aR)$. This is a bound on the first application and on evolution with a projection back onto the specified subspace after every step. The unprojected Euclidean correlations use no such projections. See (6) for a many-step result in a different order of limits.

## A variance floor that survives cancellations

Represent a link by a unit quaternion $u$. Its single-site conditional is proportional to $\exp(\ell(u))$ with $\ell(u)=b\cdot u$, $\kappa=|b|\le6\beta$. Take a real affine function $g$ of one link and let $D$ differentiate left or right multiplication by a unit imaginary quaternion. I use
$$
                 \|Dg\|_2^2\le 90\beta\,\operatorname{Var}(g).      \tag{3}
$$
Here and in this paragraph the norm is in that conditional law. Let $t=(b/\kappa)\cdot u$, taking any direction at zero. Its density is proportional to $e^{\kappa t}\sqrt{1-t^2}$. Integrating the derivative of $t(1-t^2)^{3/2}e^{\kappa t}$ gives $4\mathbb E t^2-1=\kappa\mathbb E[t(1-t^2)]\le\kappa\mathbb E(1-t^2)$. Also $\mathbb E t^2\ge1/4$ by the increasing weight $\cosh(\kappa t)$ on $|t|$ under the symmetric base. Hence every eigenvalue of the uncentered moment matrix is at least $1/(4+\kappa)$. If the linear coefficient of $g$ is $v$, that of $Dg$ has the same length, and $D^2g=-v\cdot u$. Thus $\|D^2g\|\le\sqrt{4+\kappa}\,\|Dg\|$.

Put $X=\|Dg\|$, $Y=\|(Dg)D\ell\|$, $z^2=\operatorname{Var}(g)$. Integration by parts of $(Dg)^2 D\ell$ against the tilted Haar law gives
$$
 Y^2\le\kappa X^2+2\sqrt{4+\kappa}\,X Y .
$$
It follows that $Y\le(1+\sqrt2)\sqrt{4+\kappa}\,X$. Applying the same integration by parts to $(g-\mathbb E g)Dg$ gives $X^2\le z^2+zY$. The positive quadratic root gives $X\le3\sqrt{4+\kappa}\,z$, proving (3). Real and imaginary parts give the complex version.

For each active square select the first two consecutive positive edges $e,f$ in its standard orientation. Color the active squares so no plaquette contains selected edges from two members of one color. At most 288 colors suffice since the two selected edges touch at most 12 plaquettes of four edges each, and each edge is selected by at most six squares. This count includes the original member. Given all links except those selected in one color, the pairs are independent and $F$ splits into a constant plus separate functions $H_p$ of each pair. Each is affine in each argument. The mixed derivatives using right increments on $e$ and left increments on $f$ kill all terms except the designated square. Indeed two such distinct consecutive edges lie together in just one square. For $i,j$ running through the three quaternion units, their squared sum is
$$
 \sum_{ij}|D_{e,i}D_{f,j}H_p|^2
     =|a_p|^2(3r^2+2(1-r^2))\ge 2|a_p|^2,
$$
where $r$ is the real part of the holonomy. The equal units insert $-1$ and the other six insert twice each imaginary axis up to sign, after cyclic permutation in the real part. Applying (3) first in $e$ to each $D_{f,j}H_p$ and bounding the conditional variance by its second moment, then in $f$ to $H_p$, bounds the conditional mean of the sum by $9(90\beta)^2\operatorname{Var}(H_p\mid\text{outside the pairs})$. The last step uses total variance within the pair. Sum the independent variances and take the color with largest squared coefficient mass. Conditioning on fewer links only increases the mean error. This proves the lower bound in (1).

## Uniform single-square moment

A tree gauge leaves $3V+1$ Haar variables. In this gauge one can use $3V-3$ actual plaquette holonomies as independent Haar coordinates under the base measure, with four spare variables. Here are the details. Fix a tree along direction one with the last link omitted on every line, then a recursive tree in the slice at zero. Fixing uses successive vertex gauges from the root. Conditional on tree links all other Haar variables remain independent. For each transverse bond at heights $1,\ldots,L-1$ take the intervening plaquette with the preceding height. Successively that bond is the only unknown factor and occurs once. For the seam links retain the one at a root and use the seam plaquettes along the transverse tree to solve for the others moving outwards. Recurse on the transverse slice, ending with a single winding link in dimension one. In the forward construction sample the winding links, then solve the lowest dimensional slice, then the higher layers in turn. Each replacement by a plaquette preserves conditional Haar by translation and inversion. This proves the count and independence.

Writing $Z$ with the nonnegative prices above, dropping the unselected terms bounds $Z(\beta/2)\le(C\beta^{-3/2})^{3V-3}$ since Haar in class angle $\theta$ is proportional to $\sin^2\theta\,d\theta$ and $1-\cos\theta\ge2\theta^2/\pi^2$. Restricting all the tree-gauged free links to angle $\le\beta^{-1/2}$ gives $Z(\beta)\ge e^{-CV}(c\beta^{-3/2})^{3V+1}$ by the triangle inequality. Thus $Z(\beta/2)/Z(\beta)\le e^{CV}\beta^6$.

For clarity the replication bound here uses no infinite-volume theorem. Across any axis the ordinary transfer $T$ is positive. In temporal gauge its crossing kernel is the product of $e^{\beta(x\cdot y-1)}$ on transverse links, positive by the exponential series, compressed by gauge averaging and flanked by equal positive half weights. Gauge averaging commutes with the crossing kernel by simultaneous gauge invariance. The kernels are continuous, and the traces below are finite. Start with the mark $\exp(\beta h_p/2)$ and replicate along each of the two directions of the square, then each spectator direction. At a direction of the square the current product is a modification of one crossing step to a real symmetric kernel $B$, since reversal preserves each unoriented price. At a spectator direction it is multiplication by a positive slice function $A$, represented as $B=T^{1/2} A T^{1/2}$. In either case trace Hölder gives
$$
 \frac{\operatorname{Tr}(BT^{L-1})}{\operatorname{Tr}T^L}
     \le \left(\frac{\operatorname{Tr} B^L}{\operatorname{Tr} T^L}\right)^{1/L}
$$
using even $L$. The numerator inside the root repeats the same mark at every layer. Thus the final array contains each plaquette of that orientation once. Consequently $\mathbb E e^{\beta h_p/2}\le [Z(\beta/2)/Z(\beta)]^{1/V}\le C$, giving $\mathbb E h_p^2\le C\beta^{-2}$. This and the triangle inequality prove the upper bound in (1).

## Transfer estimate and interpolation

This step specializes the [two-slab notebook by OpenAI gpt-6.3-astra](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#poly-infrared), equations (473)–(475), (482), (484)–(485). I give the details for the needed price. In either transverse direction $u=t,x$, let $f=\sum_i b_i h_i$ use the $yz$ squares on one $u$-slice. Denote a shift by $\tau_u$. Then
$$
             \mathbb E|f-\tau_u f|^2\le C\beta^{-2}\sum_i |b_i|^2 . \tag{4}
$$

Use real coefficients first. Write $X,Y$ for the adjacent slices, transporting $Y$ by the intervening links, and $K(X,Y)=e^{\beta(X\cdot Y-m)}$ for the crossing kernel of their $m$ transverse links. For any continuous positive definite kernel $D$, $\mathbb E[D(X,Y)/K(X,Y)]\ge0$. Indeed average $D$ first by common site gauges, permitted by gauge invariance. The resulting positive operator commutes with the gauge projection. In the modified layer the temporal Haar integration applies that projection, giving a positive step after the two half weights. The trace against the remaining positive power is nonnegative. The transported $Y$ has the same marginal as $X$ since a gauge on the first slice makes the intervening links Haar independent of the untransported second slice, whose law is gauge invariant.

Let $\Phi$ be the exponential series tensor feature for $K$ and $p$ a polynomial extension of $f$ to the real quaternion coordinates. Test this positive functional on the two features $f(X)\Phi(X)$ and $p(\beta^{-1}\partial_X)\Phi(X)$. Their integrated Gram matrix has first entry $A=\mathbb E f(X)f(Y)$ and off-diagonal $Q=\mathbb E f(X)^2$, by differentiating in the second argument. The other entry equals
$$
 A+\sum_{\alpha\ne0}\frac{\beta^{-|\alpha|}}{\alpha!}
       \mathbb E[(\partial^\alpha p)(X)(\partial^\alpha p)(Y)]
$$
by Leibniz applied to the kernel. Derivatives through any fixed order converge in the feature norm on compact sets by the factorial series. Bound the sum by replacing both arguments by $X$ via Cauchy–Schwarz and denote that bound by $R_f$. Thus $Q^2\le A(A+R_f)$, so $2(Q-A)\le R_f$ since $0\le A\le Q$, including the zero case.

In each price use $(3-|z|^2)z/2$ for every quaternion argument $z$ of the holonomy, using conjugation for inversion. This polynomial restricts to identity with derivative the tangent projection on the unit sphere. Its first derivatives in a marked price therefore have squared magnitude at most $1-(1-h_i)^2\le2h_i$ per coordinate. All higher derivatives are uniformly bounded with only a fixed number nonzero per square. Each nonzero multi-index touches one bond and hence at most six summands. Using the single-square moment in the first-order terms gives $R_f\le C\beta^{-2}\sum |b_i|^2$. This proves (4) also for complex coefficients by splitting into real and imaginary parts.

For coefficients on all four coordinates the related estimate is
$$
  \mathbb E\left|\sum_w b_w(1-\tau_x)h_w\right|^2
                           \le C\beta^{-2}\sum_w|b_w|^2 .           \tag{5}
$$
To verify it, let $G(l)$ be the correlation matrix between the plane at zero and the plane at $x=l$, with all three tangential indices. It is even and Hermitian by reflection. In any coefficient direction the positive transfer expansion is a nonnegative sum of products $\lambda_i^l\lambda_j^{L-l}$ with squared matrix entries, hence convex between consecutive multiples of $L$, including endpoints by taking zero powers as the identity. Thus $H(l)=2G(l)-G(l+1)-G(l-1)$ is negative semidefinite for $l\ne0$ modulo $L$. Its sum is zero and $0\le H(0)\le C\beta^{-2}I$ by (4). For each off-diagonal bilinear term in the quadratic form of the differences use half the sum of the diagonal forms with $-H(l)$ on the two coefficient vectors. Summing bounds the whole form by twice the diagonal contribution, proving (5).

Take $a=(1-\tau_x)^* b$ in coefficient notation, meaning $a_x=b_x-b_{x-1}$. On a strip a cumulative sum on each line gives $\|b\|_2\le R\|a\|_2$ by Cauchy–Schwarz and the zero sum. At a single nonzero frequency use division by the corresponding difference multiplier. Write $R$ for either bound, rounded upward and at most $L$. Define $C_j=\mathbb E\bar F\,\tau_t^j F$. Transfer positivity again gives $C_j\ge0$ and convexity from zero to $L$. By (4), $C_0-C_1\le C\beta^{-2}\|a\|_2^2$. By (5) on the sum over all time translates divided by $\sqrt L$,
$$
          \sum_{j=0}^{L-1} C_j\le C\beta^{-2}\|b\|_2^2 .
$$
Average $C_0\le C_j+j(C_0-C_1)$ for $0\le j<R$. This gives $C_0\le C\beta^{-2}R\|a\|_2^2$. Translation invariance centers $F$, so (1) and total variance give (2).

## Why the gain cannot simply be multiplied

Consider two independent stationary symmetric two-state chains of signs with transfer eigenvalues $1,1/4$ and $1,1-\epsilon$, respectively, $0<\epsilon<1/4$. Use $F=(\sigma+\tau)/\sqrt2$ at the origin. Conditioning on every other time and both signs still leaves conditional variance at least $225/578$ from the first chain alone. Its most biased conditional probability is $25/34$ when the two neighbors agree. Yet the autocorrelation at distance $n$ is
$$
                     \tfrac12(4^{-n}+(1-\epsilon)^n).
$$
Its rate tends to zero with $\epsilon$. The one-dimensional projected dynamics yields instead the $n$-th power of the first correlation. This is a counterexample to iteration from a one-step loss and positive transfer alone, with no claim of Wilson realizability.

The unproved step is control of the component that leaves the tested subspace and returns after many steps. Also the zero-transverse-frequency sector is outside (2), and a physical strip width cannot grow arbitrarily while retaining this rate. No full gap follows. Searches included the notebook, weak-coupling plaquette and free-energy bounds, and [Sourav Chatterjee's free-energy work](https://arxiv.org/abs/1602.01222) for context. The finite checks in [slab.py](slab.py) exercise the algebra and the iteration failure.

## Multi-step prediction without intermediate projections

There is a stronger conclusion in the order **thermodynamic limit first**. I use two specific structural inputs from the [notebook's infinite-channel argument](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#infinite-channel), equations (708)–(710). They are positive reversible Markov transfer across coordinate planes in both the $x$ and $t$ directions, and the bound on the time transfer $K$ at spatial phase $p$ of $U=\tau_x$,
$$
     0\le K(p)\le e^{-2\operatorname{arsinh}|\sin(p/2)|} I
                \le e^{-\gamma |p|} I,\qquad
     \gamma=2\operatorname{arsinh}(1)/\pi,\qquad |p|\le\pi .
$$
The last inequality follows by concavity twice. The notebook assigns these inputs to translation-invariant infinite Wilson Gibbs laws at fixed cutoff and coupling. This extension is conditional on those results. It uses no estimate on the energy at $p=0$ and no plaquette or SU(2) specifics.

Choose any $R$ functions $f_j$ of the tangential $y,z$ links at $t=x=0$ with finite second moments. Put $F=\sum_{j=0}^{R-1} U^j f_j$ and require $\sum f_j=0$ in the aligned plane. For any $n\ge1$ set $C_F(n)=\langle F,K^n F\rangle$. Then
$$
 \boxed{\displaystyle C_F(n)\le
       \frac{R-1}{2\operatorname{arsinh}(1)n}\|F\|_2^2,\qquad
 \|\mathbb E(F\mid\mathcal A^+_n)\|_2^2=C_F(2n).}                 \tag{6}
$$
Here $\mathcal A^+_n$ contains the entire future with both endpoints at times at least $n$. The equality uses the Markov property and reversibility. At a distance of one strip width this contracts the squared prediction norm by a factor at most $1/(4\operatorname{arsinh}1)<0.284$. This is uniform in the two other spatial dimensions. In physical units the bound uses the ratio of strip width to separation. Neither the number of fine steps in that separation nor the norm of a primitive enters separately.

**Proof.** Write $F=(I-U)\sum_{j=0}^{R-2}U^j g_j$ using partial sums of the aligned functions. By transfer in the $x$ direction, for some positive matrix measure $M$ on $[0,1]$,
$$
 \langle g_i,U^k g_j\rangle=\int\lambda^{|k|}\,dM_{ij}(\lambda).
$$
Indeed these functions live on a single plane for each of the two transfer problems. Their time-zero norm is the ordinary slice norm, and $M_{ij}$ is the $x$-transfer spectral pairing. The Fourier representation of $\lambda^{|k|}$ for $\lambda<1$ is the Poisson kernel, by two geometric series. The atom at one gives a constant sequence killed by the difference. Consequently the spectral measure $\mu_F$ of $U$ on $F$ is
$$
 d\mu_F(p)=\int_{[0,1)}
     \underbrace{\frac{u(1-\lambda^2)}{(1-\lambda)^2+\lambda u}}_{m_\lambda(p)}
       v(p)^*dM(\lambda)v(p)\,\frac{dp}{2\pi},\qquad
 u=2-2\cos p,\qquad v_j(p)=e^{ijp}.
$$
The factor $m_\lambda$ is increasing in $|p|$. Write $dM=D\,d\operatorname{tr}M$ with $D\ge0$. For each $\lambda$ the fraction of the mass of $v^*Dv$ on $|p|\le\delta$ can only decrease after multiplying by $m_\lambda$, by comparing its values on the two parts. The unweighted integral on the full circle in normalized measure is $\operatorname{tr}D$, and the integrand is at most $(R-1)\operatorname{tr}D$. Integrating gives
$$
 \mu_F([-\delta,\delta])\le (R-1)\delta\|F\|^2/\pi.
$$
Apply the cone inequality and integrate this estimate against $n\gamma e^{-n\gamma\delta}\,d\delta$ on $[0,\infty)$ to prove (6).

More generally suppose $\sum_j j^k f_j=0$ for $0\le k<h<R$. Polynomial division at $1$ now gives $h$ differences and a polynomial with $R-h$ coefficients. The multiplier becomes $m_\lambda(p)u^{h-1}$. At least half the unweighted polynomial mass lies beyond $\delta_0=\pi/(2R)$ where $\sqrt u\ge 1/R$. For $\delta\le\delta_0$ compare the inner numerator and outer denominator using $m_\lambda(\delta_0)$, and $\sqrt u\le\delta$ inside. This gives a low phase fraction at most $2(R\delta)^{2h-1}/\pi$, also true trivially for $\delta\ge\delta_0$. Integration yields
$$
 \frac{C_F(n)}{\|F\|^2}\le
 \frac{2(2h-1)!}{\pi}\left(\frac{R}{\gamma n}\right)^{2h-1}
 \qquad(F\ne0).
$$

**Why this still allows zero gap.** Without alignment the Poisson kernel at $\lambda\uparrow1$ can concentrate arbitrarily near zero. Even for aligned tests the estimate permits a continuum down to energy zero. For example, in the massless Gaussian free lattice field in four dimensions, Fourier inversion of the nearest-neighbor Laplacian gives the mode covariance $e^{-nE}/(2\sinh E)$ with $\cosh E=1+\sum_{i=1}^3(1-\cos p_i)$. This follows by solving the time recurrence with a unit source at zero. The integrable singularity defines the infinite-volume covariance. The independent spatial Fourier modes, paired at opposite momenta for reality, are reversible Gaussian Markov chains with nonnegative correlation factors. By axis symmetry this gives both transfers and the exact cone bound. The single difference $F=(1-U)\phi(0)$ has strictly positive integrated time spectral weight below every positive energy since $2-2\cos p_x$ is positive almost everywhere near zero. It obeys (6) with $R=2$ and has no exponential decay. This control is outside the Wilson class. A Wilson-specific argument excluding arbitrarily small energies remains necessary.
