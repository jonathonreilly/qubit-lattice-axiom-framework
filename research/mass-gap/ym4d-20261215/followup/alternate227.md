# PC227. How much of a slow Wilson mode reaches the inside of a pinned box?

27 December 2026 UTC. Same-family working argument. Use [KB190](critic190.md)'s ordinary four-dimensional isotropic pure Wilson SU(2) torus, probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ and $\beta\ge1$. The proposed test permits arbitrarily many slow boundary modes if their update cost lies sufficiently far from the interior. It also permits discarding some exteriors with a cost measured on the surviving states themselves.

## 1. The distant mixed squares

Let $P_i$ average over positively oriented link $i$ given every other link, $h_i=I-P_i$, $H=\sum h_i$, $D(f)=\langle f,Hf\rangle$. The same notation on a pinned box uses only its internal links and keeps every incident face. Use the maximum distance $d$ between link bases, periodic on tori.

For an integer $n\ge2$, translate the product of four copies of the unit second-norm sine $\sqrt{2/(n+1)}\sin(\pi k/(n+1))$, $1\le k\le n$, zero elsewhere. Use the same weight $w_{zi}$ on all orientations at a base. Put $H_z^w=\sum_i w_{zi}h_i$, $\Delta_n=18\pi^2/(n+1)^2$. Use periods greater than $2n+2$, or all translates on the infinite grid with $h_i=0$ off a finite pinned box. Then
$$
 \sum_z\|H_z^w f\|^2+
 \sum_{d(i,j)\ge n}\|h_j h_i f\|^2
 \le \|Hf\|^2+\Delta_nD(f).                                     \tag{1}
$$
Indeed the overlap $\sum_z w_{zi}w_{zj}$ is one on the diagonal and zero at the displayed distances. For distinct links on one face its deficit from one is at most $1-\cos^2(\pi/(n+1))$, since at most two base coordinates differ by one. Charge its product with $|\langle h_i f,h_j f\rangle|$ by the half sum of squared norms. There are at most 18 neighbors per link. All remaining distinct pairs commute by conditional independence and give the nonnegative square in (1). All pairs are ordered. This keeps a term in the translated-square comparison of [Marius Lemm and David Xiang, (3.4)–(3.9)](https://arxiv.org/pdf/2112.07756#page=9) and KB190 §2. No finite-spin assumption is used.

## 2. A condition on a whole local spectral space

Take $R\ge4$, torus periods $>14R+8$. Let $B_z$ consist of all internal links of the vertices $z+\{0,\ldots,6R\}^4$. Center the weights with $n=4R$ on bases $z+\{R,\ldots,5R-1\}^4$, and write $I_z$ for those links in all orientations. Put
$$
 M=6R(6R+1)^3,\qquad W=\sum_z w_{zi}
 =\left[\sqrt{2/(4R+1)}\cot\frac{\pi}{2(4R+1)}\right]^4.
$$
Each link occurs in $M$ boxes. In particular $w_{zi}/W$ is a probability on translates at fixed link. For a pin $\xi$ outside $B_z$ call the box good if, in its conditional law, every $u$ in $1_{[0,t]}(H_{B_z})$ invariant under the strictly interior vertex gauges satisfies
$$
 D_z^w(u):=\sum_i w_{zi}\|h_i u\|^2
                \le \gamma(W/M)D_{B_z}(u).                       \tag{2}
$$
Here $t>0$ and $0<\gamma<1$. Take any exterior-measurable $0\le b_z\le1$ vanishing off good pins. The spectral test is measurable by projecting a countable dense family of averaged polynomials and using bounded Borel functional calculus, since the finite conditional densities are strictly positive and continuous.

For every invariant $f$ on the **ordinary torus** with $D(f)>0$ and $\|Hf\|^2\le sD(f)$, in particular any nonzero $f\in1_{(0,s]}(H)$ in this sector, form
$$
 a_f=\frac{\sum_{z,i} w_{zi}E[b_z|h_i f|^2]}{W D(f)}.
 \qquad
 \boxed{\quad (a_f-\sqrt{\gamma a_f})_+^2
          \le {M(s+\Delta_{4R})\over t W^2} .\quad}              \tag{3}
$$
To prove it, split $f$ at each fixed exterior by the local spectral projection through $t$, writing $f=u+v$. This respects the stated interior gauges. Pair $H_z^w f$ with $u$ and $v$ separately. After weighting by $b_z$, integrating and summing, the $u$ terms cost at most
$\sqrt{\gamma W D(f)}\sqrt{a_f W D(f)}$
by (2), Cauchy in the weighted form and $\sum_z E D_{B_z}(f)=M D(f)$. The $v$ terms cost at most
$\sqrt{M D(f)/t}\sqrt{(s+\Delta_{4R})D(f)}$
by $\|v\|^2\le D_{B_z}(f)/t$ and (1). Their sum is $a_f W D(f)$, giving (3). This avoids rank bounds, selected readings and a lower bound at rejected pins.

For example put $t=A/m^2$ at inverse spacing $m$, $A>0$ fixed, $s=t/1000$, $\gamma=1/8$, $R\ge100/\sqrt t$. A lower $a_f\ge1/2$ for every such $f$ is impossible for large $m$ unless the whole indicated band is empty. Indeed $W^2/M\to (64/\pi^4)^2(2/3)^4>0.08$, while $(s+\Delta_{4R})/t<0.0022$. Thus a proof of this lower would give a gap at least $s$ for $H$ on invariants. Its kernel consists of constants by equivalence to product Haar.

Suppose this gap holds on arbitrarily long circles at each fixed large spatial side. Use [KB190 §5](critic190.md). One may use 19 independent-link color classes by the degree bound. On gauge invariants the sweep $S$ has centered squared norm at most $q=18^2/(18^2+s)$ by counting changes after each projection as in [MS196 (3)](multi196.md). A polynomial of degree $k$ in $S^*S$, equal to one at one, leaves the pairing of centered row readings at distance $j>38k$ unchanged when both arcs exceed $38k$. Each layer extends support by at most one. Links outside the current support act trivially and every remaining projection can be moved onto the untouched opposite reading in the pairing. The rescaled Chebyshev polynomial $T_k(2x/q-1)/T_k(2/q-1)$ gives the bound $2e^{-k\operatorname{arcosh}(1+2s/18^2)}$ times the two norms. Take the outer arc to infinity first using the Perron projection, then $j\to\infty$. Testing a second transfer eigenvector gives
$$
 -\log r_1\ge\operatorname{arcosh}(1+2s/18^2)/38.                 \tag{4}
$$
This uses the true transfer with both spatial half weights, integration of time links and its own Perron divisor. Thus for every centered $g$ with $T^w g\ne0$ and any integers $w,h\ge0$, the normalized transfer obeys $\|T^{w+h}g\|/\|T^w g\|\le r_1^h$. The spatial size must accommodate $R$ before refinement. As in [SP192 §2](spectrum192.md) a common strongly continuous total match with constants identified would then inherit the positive edge and simple vacuum. The operator norm alone supplies neither [GA30.5](activation30.md#limits-and-discrimination) nor a nonzero match.

## 3. Redrawing the pins under the actual surviving weights

The estimate here works for any exterior function $0\le b_z\le1$, independently of (2). Let $C_z$ be the exterior links on faces meeting $B_z$. In the **unconditioned** torus law choose a deterministic sequence of conditional redraws on $C_z$ visiting each link at most $K$ times. It can vary with $z$ or use independent randomization. Write $T_z b_z$ for the resulting expected value given the starting field. Define $\widetilde a_f$ by substituting $T_z b_z$ in $a_f$. Then
$$
 |\sqrt{\widetilde a_f}-\sqrt{a_f}|
     \le \sqrt{4K c_R(s+\Delta_R)},\qquad
 c_R=12\tan\frac{\pi}{2(4R+1)} < 5/R.                            \tag{5}
$$
In particular with $b_z$ supported on good pins and $K=o(R/t)$ the test above can use $\widetilde a_f\ge3/4$. One sufficient finite input is
$\inf_{i,U} W^{-1}\sum_z w_{zi}(T_z b_z)(U)\ge3/4$.
The refreshed value can depend on the inside. Only the original $b_z$ can be used in the conditional proof of (3).

For the stationary start and finish $X,Y$ and a function $g$,
$$
 E|g(Y)-g(X)|^2 \le 4K\sum_{j\in C_z}\|h_jg\|^2.
$$
Indeed the left side equals $2\operatorname{Re}\langle g,(I-T_z)g\rangle$. Telescope the projections, pairing each step with $h_jg$. Cauchy costs the square root of the sum on the right without the four and the square root of $\|g\|^2-\|T_z g\|^2$, bounded by the square root of the left side. Use this before randomizing. Compare $h_i f(X)$ and $h_i f(Y)$ with common multiplier $\sqrt{b_z(Y)}$ in the weighted direct sum. For fixed $i,j$ the share of $w_{zi}/W$ with $j\in C_z$ is at most $c_R$. Indeed one base coordinate of $j-z$ lies in $\{-1,6R,6R+1\}$. Under this product weight any specified value of any one coordinate costs at most the reciprocal sine sum, $\tan(\pi/(2(4R+1)))$. Whenever charged, $d(i,j)\ge R$. Use (1) again with $n=R$ to obtain (5).

**Actual cancellation test.** Along the edge of [CH190 §1](chain190.md), take the direction-2 links out of the corner of each transverse slice. Their two transverse-wall staples are unit quaternions $a,b$. In each fourth slice redraw just the exterior parallel mate determining $a$ as in [CL190 §1](collar190.md). These links share no face. At every starting field their new conditional laws are independent tilted Haar with tilt at most $6\beta$. Each density is at most $C\beta^{3/2}$, by integrating over a ball of radius $\beta^{-1/2}$ at the maximum. Thus $|a+b|\le c_0/\beta$ costs at most $C_{c_0}\beta^{-3/2}$, by the isometry from that mate to $a$ and the volume of the cap. Any run of $l$ consecutive cancellations after this update has probability at most
$$
                   (6R+1)(C_{c_0}\beta^{-3/2})^{\lfloor l/4\rfloor}
                                                                    \tag{6}
$$
for large $\beta$. Stationarity under the redraw gives the same upper in the ordinary torus marginal. By (5), applied to this event alone, the original weighted share is $o(1)$ for $l=\lceil8\log R/\log\beta\rceil$, $\beta\asymp\log m$ and the above scales. This excludes extended cancellations of that accuracy. Isolated cancellations and less accurate coherent pins still matter.

## 4. Boundary rotations on the true local band

At a boundary vertex $p$ let $G_p$ condition on the orbit obtained by rotating its incident internal links, with the actual normalized law on that orbit. At **every** pin and for all $u\in1_{[0,t]}(H_B)$,
$$
 \boxed{\qquad \sum_{p\in\partial B}\sum_{i\in I}
 \|(I-G_p)h_i u\|^2\le 2(1+48\beta)(t+\Delta_R)D_B(u).\qquad}       \tag{7}
$$
To see this, for the internal star $J$ put $A_j=\nabla_j^*\nabla_j$, $A_J=\sum_{j\in J} A_j$ in unit round metrics, with adjoints in the pinned law. Use the two integrations by parts of [Alexander Ross Cohen, Lemma 3.1, (5), pp. 7–8](https://www.alphaxiv.org/abs/2612.anisotropic-su2-yang-mills-langevin-gap.pdf#page=7). They give, on distinct links, the mixed derivative square plus the mixed action Hessian paired against the gradients. Indeed commute $\nabla_i$ past $A_j$, differentiating the drift once. Each shared face gives a pairing of two quaternion velocities with operator norm at most $\beta$. Thus
$\sum_{j\in J}\|A_j v\|^2\le\|A_Jv\|^2+18\beta\langle v,A_Jv\rangle$.
As in [MS196 (2)](multi196.md), put $v=(A_J+18\beta)^{-1}g$ with nonstar links fixed. Pair each $A_jv$ with $h_jg$ and apply Cauchy. This yields $H_J\ge A_J/(A_J+18\beta)$, first for smooth data and then by density.

All internal faces are unchanged by the rotation. Each remaining incident face has only one internal link. Hence the orbit law is a linear tilt of Haar on one unit three-sphere, with gap at least three by [LK212c (3)](link212c.md). The orbit disintegration follows by Haar averaging on the star with its density retained. Each of at most eight moving links is an isometric function of the rotation, so $A_J\ge (3/8)(I-G_p)$ in form order by Cauchy. Resolvent order now gives
$H_J\ge (1+48\beta)^{-1}(I-G_p)$.
Apply this to $h_i u$ and sum. Each star link is counted at most twice and is at distance at least $R$ from each core link. Equation (1) on the pinned box proves (7).

At exact cancellation of all the incident exterior fields the rotation preserves the law, $G_p$ is Haar averaging and commutes with $H_B$. The entire orthogonal sector is excluded below $(1+48\beta)^{-1}$, including its possible mixing with other readings. For general pins let $\Pi=1_{[0,\delta]}(\sum_{p\in\partial B}(I-G_p))$, $\delta>0$. The projections $G_p$ need not commute with each other. Each commutes with every core $h_i$ since its rotation and orbit weights involve only the star and exterior, disjoint from the core conditional law. By (7),
$$
 D_z^w((I-\Pi)u)\le \frac{2\max_i w_{zi}(1+48\beta)(t+\Delta_R)}{\delta}\,D_B(u).
                                                                    \tag{8}
$$
Since $M\max_i w_{zi}/W=O(1)$, at $\beta\asymp\log m$ and the above scales take $\delta=\sqrt{\beta t}$. It suffices to verify (2) with $D_z^w(\Pi u)$ on the left, a fixed smaller $\gamma$ and the **original** $D_B(u)$ on the right, by the triangle inequality. This keeps the lowest collective orbit directions.

## 5. Discrimination and sources

For independent sign pairs with $E[xy]=\rho$ and fair marginals the two-link heat-bath sum has eigenvectors $x+y,x-y,xy-\rho$ with levels $1-\rho,1+\rho,2$, by direct conditioning. Put $k$ such pairs outside the core with $0<k(1-\rho)<t<1$ and independent remaining sites. At least $2^k$ levels are through $t$ and all low vectors have zero core cost. Moving one pair to two central maxima violates (2) for that pair's sum. These are conditional box controls.

For a scalar Gaussian with precision $(8+\mu^2)I-\mathrm{Adj}$ use $6R$ sites per axis, the central $4R$ sine window and $M=(6R)^4$. At any pins the lowest linear heat-bath eigenvalue is
$1-8\cos(\pi/(6R+1))/(8+\mu^2)$ by the Dirichlet sine. Higher Gaussian degrees cannot lower it. Conditional expectation onto a Gaussian linear subspace is its orthogonal projection $P$ raised to tensor power $k$ on degree $k$ by the Hermite generating function, and $I-P^{\otimes k}\ge (I-P)\otimes I^{\otimes(k-1)}$. At $t=m^{-2}$ and $R\ge100m$ the mass $\mu=4/m$ passes (2). For $\mu=m^{-2}$ the first linear vector lies inside the band and its quotient in (2) divided by $W/M$ is at least one. Indeed the residual energies are proportional to squared sine coefficients. In each coordinate these and the core weights increase towards the center, so the weighted mean dominates the ordinary one by pairing differences. With volume first at each cutoff the lowest physical energy of this Gaussian is $2m\operatorname{arsinh}(\mu/2)$ by the single-mode time recurrence. Thus $\mu=m^{-2}$ is a massless physical control, with strictly positive precision on each finite torus. A product with even one such hidden field still fails. An independent static variable untouched by every update would violate the constant-kernel step.

[Finite controls](alternate227.py) check the distant squares, collar cost and a failed zero-cost substitution on a dependent spin ring by rational arithmetic, and the geometry and Gaussian thresholds numerically. All projections use the actual conditional densities. No nonlinear coordinate comparison is used. Cohen's Theorems 1–2 concern free boxes with small transverse couplings and are not inputs. His metric uses $i\sigma_a/2$ and a half Dirichlet form, together one eighth of the present form, with coupling $\beta/4$. The local projections here differ from [ML212c](martingale212c.md)'s stationary intervals and [HT212c](heat212c.md)'s stationary pair heat, which use true Perron endpoints. [LK212c (1)](link212c.md) tests a signed differential form at every pin. Here the low interior cost is needed only on sufficiently many placements under the weights of (3). **Next** estimate (2) with the projection of (8) on pins retained in (5), including all orbit-invariant directions. The weighted coverage, physical contraction, vacuum simplicity and nontrivial total construction remain open. Main searches for Wilson conditional projection exterior, heat bath Knabe and Wilson boundary spectral gap supplied no matching bound. Open PRs #10114 and #10133 were not used as inputs. No independent or formal verification.
