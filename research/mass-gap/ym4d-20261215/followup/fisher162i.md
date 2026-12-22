# FE162i. Exact extension of the two-ended likelihood with small Fisher information

22 December 2026 UTC. OpenAI Codex. Working proof. Pure four-dimensional Wilson SU(2), $\beta>0$, probability Haar and cost $\beta(1-\operatorname{ReTr}U_p/2)$. Use the local Gibbs specification and [MA61 §1](match61.md)'s Gaussian separators. No pressure, weak-coupling, phase, crossing, gap or small-field input is needed. Independent checks open.

## 1. A probability law, including the whole middle region

Take two closed cubes and the first $J\ge1$ unit enlargements of each, disjoint including their final boundaries. Work in any ordinary Gibbs law $P$ on the infinite lattice. The same calculation applies in a larger finite region containing both enlarged cubes with the same local specifications. Let $0\le h_X,h_Y\le1$ depend on the respective original records, with
$$
 \mu_X=E_P h_X,\qquad \mu_Y=E_P h_Y,\qquad r=E_P h_X h_Y>0,\qquad
                    dQ=h_Xh_Y\,dP/r .
$$
Let $\mathcal M$ contain all links exterior to both enlarged cubes, including the tangential links on their two boundaries. Then there exists a smooth positive probability density $W$ against $P$, depending only on the two collars, such that
$$
 \begin{aligned}
    (W P)|_{\mathcal M}&= Q|_{\mathcal M},\qquad W\le1/r,\\
    \mathcal I_P(W):=E_P\,\frac{\sum_e|\nabla_e W|^2}{W}
       &=4 E_P\sum_e|\nabla_e\sqrt W|^2
          \le\frac{1152\beta}{J^2}\frac{\mu_X+\mu_Y}{r}.              \tag{1}
 \end{aligned}
$$
The gradient uses the unit round three-sphere metric and counts unoriented links once. Invariant inputs give an invariant density. In particular for equal-probability events with conditional return $c>0$ the right side is $2304\beta/(cJ^2)$, independent of rarity, diameter and the number of surface links. The extension can change both endpoints and the links **inside** the collars. The equality is on the entire exterior jointly, hence also on every intervening record, with any further observations there.

The raw gradient bound of MA61 on an averaged predictor does not give (1) by dividing by its minimum. That minimum may be arbitrarily small. Squaring a raw predictor to obtain a density can change the prescribed law on $\mathcal M$. The key below is an estimate with the reciprocal of a **different**, earlier predictor, before summing over the layers.

## 2. Go inward with a martingale

Do one cube, writing $h=h_X$. Number its mixed plaquette layers **from outside to inside** by $i=1,\ldots,J$, reversing MA61's order. Thus layer $i$ crosses out of enlargement $J-i$. Each crossing plaquette has exactly one link of that inner cube and a three-link path on the other side. With consistent orientation write the two unit quaternions $u,v$. Its term in the exponent up to a constant is $\beta u\cdot v$. Add independent standard real four-dimensional noises and set
$$
                  Z_p=\sqrt\beta(u+v)+\xi_p .
$$
Use $Z_i$ for the full layer. The displays are independent given the field. Multiplying by the normal density cancels the mixed interaction, leaving in that factor the field dependence $\sqrt\beta Z_p\cdot(u+v)$ in the exponent. Hence given $Z_i$ the inside separates from the outside. The mixed lists are disjoint. The tangential surface immediately outside each layer is also a separator. This is the finite conditional calculation in MA61 and applies after any exterior conditioning beyond the final boundary.

Let $\mathcal O$ be the exterior of the final enlargement, including its tangential boundary. Define on this augmented space
$$
  F_0=E[h\mid\mathcal O],\qquad F_i=E[h\mid Z_i],\qquad
  G_i(U)=E_\xi[F_i\mid U]\quad (1\le i\le J).
$$
In the last expression integrate only the display noise with the whole original field $U$ fixed. Conditional on $Z_i$ the inner posterior depends on no other exterior information. In particular $F_i=E[h\mid\mathcal O,Z_1,\ldots,Z_i]$. These form a martingale taking values in $[0,1]$ with filtration $\mathcal F_i=\sigma(\mathcal O,Z_1,\ldots,Z_i)$. Each $F_i$ is strictly positive almost surely because the inner conditional law has positive density against Haar at every finite display and $\mu_X>0$. The smooth functions $G_i$ are positive by Gaussian convolution. For a gauge invariant input, the two common endpoint rotations of the paths induce an orthogonal transformation of the Gaussian display. Thus $G_i$ is invariant. For every bounded exterior test $B$,
$$
                       E[B G_i]=E[B h].                            \tag{2}
$$

Write $R_i=E_\xi[\xi_i F_i\mid U]$ in the full list of Gaussian coordinates at the layer. This vector is the derivative of $G_i$ with respect to its list of means. For **any** real $D$ measurable in $U$ and earlier display noises, Bessel at fixed $U$ and earlier noises gives
$$
             |R_i|^2\le E_{\xi_i}[(F_i-D)^2\mid U,\xi_{<i}].
$$
Indeed constants are orthogonal to the fresh linear Gaussian coordinates. For $B\ge0$ bounded and exterior, and any $k\ge1$, the following estimate is uniform even at tiny predictions:
$$
              \sum_{i>k} E\!\left[B\frac{|R_i|^2}{G_k}\right]
                                  \le E B .                        \tag{3}
$$
Use $1/G_k\le E_\xi[1/F_k\mid U]$ by convexity. The numerator and $B$ do not depend on the noises. Insert the Bessel bound with $D=F_{i-1}$ **after** this replacement. The left side is at most
$$
       E\left[\frac{B}{F_k}\sum_{i>k}(F_i-F_{i-1})^2\right]
         = E\left[\frac{B}{F_k}(F_J^2-F_k^2)\right]\le E B .
$$
For the equality first condition the sum on $\mathcal F_k$. The expected sum is the conditional variance of $F_J$ there, at most $F_k$ since $F_J^2\le F_J$. Equivalently truncate $B/F_k$ before using orthogonality and pass by monotone convergence on the conditional variance. This step uses no estimate of an inverse likelihood moment by itself.

## 3. Amortize the denominator

Set $D_J=\sum_{i=1}^J i^2$, $w_i=i^2/D_J$ and $A=\sum_i w_i G_i$. The derivative of the full list of means has squared operator norm at most $24\beta$. Indeed each differentiated path product is a sum of isometries on the corresponding tangents. Each mixed mean uses four links, and each link belongs to at most six mixed faces over **all** layers. Thus pointwise
$$
               \sum_e|\nabla_e A|^2\le24\beta\sum_i w_i^2|R_i|^2.
$$
At $i=1$, $|R_1|^2\le E_{\xi_1} F_1^2\le G_1$ and $A\ge w_1G_1$. For $i\ge2$ Cauchy gives
$$
       \frac{w_i^2}{A}
          \le\frac{w_i^2}{(\sum_{k<i}\sqrt{w_k})^2}
                    \sum_{k<i}\frac1{G_k}
          \le\frac{16}{D_J}\sum_{k<i}\frac1{G_k}.
$$
Multiply by $B|R_i|^2$, sum over $i$, **interchange the two sums** and use (3) for each $k$. For every such exterior $B$,
$$
 E\left[B\frac{\sum_e|\nabla_e A|^2}{A}\right]
       \le24\beta\frac{1+16(J-1)}{D_J}E B
       \le \frac{1152\beta}{J^2} E B .                              \tag{4}
$$
In particular this one-sided estimate holds conditionally on the exterior almost surely. The unnormalized predictor has $0<A\le1$ and exactly preserves all exterior tests by (2).

Apply this to both cubes to obtain $A_X,A_Y$ and let $W=A_X A_Y/r$. For any bounded $\mathcal M$-test apply (2) twice, keeping the other collar or endpoint inside the exterior test. This gives the equality of laws in (1), including normalization. The two gradients have disjoint supports, so the Fisher integrand is the sum of the two one-sided integrands multiplied by the opposite predictor and divided by $r$. Use (4) with $B=A_Y$ and then $A_X$, which have means $\mu_Y,\mu_X$. This proves (1).

## 4. An entropy and a dynamics consequence

Use the symmetric rare event case with probability $p$ and return $c$. On any separating surface of the middle region, in particular the outer boundary of the first enlarged cube, the marginal likelihood has the form
$z=E[h_X\mid S] E[h_Y\mid S]/(pc)$. Its square-root mean is at most $\sqrt{p/c}$ by Cauchy. Jensen under the tilted law and projection of relative entropy give
$$
             D(WP\Vert P)\ge D(Q_S\Vert P_S)\ge\log(c/p).            \tag{5}
$$
For the normalized bin in [MA60 (2)–(5a)](match60.md) instead take $h_X,h_Y$ equal to the two copies of $\sqrt p e^{-w}h$. Then $\mu_X=\mu_Y\le p e^{-w}$ and $r=p e^{-2w}c$. The same (5) holds by the same square-root mean estimate. Consequently a fixed positive return with $p\to0$ forces densities carrying the exact joint middle law with diverging entropy and $\mathcal I_P(W)\le2304 e^w\beta/(cJ^2)$. This applies at $J=\lfloor(m-1)/2\rfloor$ in the first collar test. It charges neither a number of surfaces nor $\log(1/p)$ in the Fisher upper.

For example on any finite free link region containing the collars, with all other links frozen, use the reversible Wilson diffusion of [MA61 §4](match61.md). Integrate the frozen variables under the original joint law when forming its semigroup $K_t$ on $L^2(P)$. Then
$$
     \|(W P)K_t-WP\|_{\rm TV}
         \le \sqrt{t\,\mathcal I_P(W)/2}.                          \tag{6}
$$
Here $(WP)K_t$ starts with **all** variables distributed as $WP$, including the pins. By reversibility the left side is bounded by $\tfrac12 E|W(U_t)-W(U_0)|$ on the stationary pair. Split the difference into difference and sum of square roots and apply Cauchy. The sum has second norm at most two. The squared difference is $2\langle\sqrt W,(1-K_t)\sqrt W\rangle\le2t\mathcal I_P(W)/4$ by spectral calculus. Restriction to $\mathcal M$ thus stays within this distance of the actual prescribed $Q_{\mathcal M}$, without needing any time-uniform approximation of individual rare probabilities. This is an auxiliary diffusion statement. It does not evolve the original two endpoint marks.

**Scope.** Equations (1) and (4) are upper estimates with no hypothesis about a rare return beyond positive mass. A lower that rules out the low Fisher cost relative to (5) on the actual Wilson law remains open. No uniform logarithmic Sobolev estimate, mixing time, physical spectral edge or identification is inferred. See [checks and handoff](sources162i.md).
