# PF54. A smaller exponential cost at every Wilson prefix

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, session gap-20261215-newcrit54. Same-family derivation on [6c99a4d5](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6c99a4d5118861822a0bf7469c99fa92b0541c31), following [ND54](new54.md) and [SG34](score34.md). Exploratory, no independent verification or priority claim.

Use the ordinary isotropic four-dimensional Wilson SU(2) stationary chain of ND54 with infinite time first, periodic spatial side $n\ge4$, $\beta\ge1$, probability Haar on the unit quaternion sphere and any fixed ordering. For **every** current link conditional on any prefix of earlier spatial links,
$$
 \operatorname{Var}_{w_i} f\le C\beta^2 e^{L\beta}\int |\nabla f|^2 w_i\,dx,
 \qquad L=16-2\sqrt{26}=5.8019609728\ldots .
 \tag{1}
$$
Thus ND54's squared cost $C(u)$ is at most $C'\beta^4 e^{L\beta}\|u\|^2$ by its local duality and $A_i\preceq36\beta^2 I$. The constants are absolute. This improves the exponential rate in ND54 (4) for actual Wilson conditionals. Use its (5) where stronger. The propagation in ND54 (2) is still unpaid.

## One more temporal layer

In the stationary five-slice law condition on everything except the current link $x$ at time zero and its copies $y_\pm$ at times $\pm1$. The Perron factors sit at times $\pm2$. Each omitted outer link meets four known spatial staples and one further known temporal link. Thus after integrating $y_\pm$, each prefix density is a mixture of normalized components
$$
 p(x)\propto e^{\beta h\cdot x}\prod_{\sigma=\pm} Z(\beta|g_\sigma+x|),
 \qquad |h|\le4,\quad |g_\sigma|\le5,
 \qquad Z(b)=\int_{S^3} e^{b x_1}\,dx.
 \tag{2}
$$
Here $h$ is the sum of the four central staples. The mixing law conditions only on the given prefix. No independence of the fields under that law is used.

## A common point for any two components

Write $G=|g|$, $t=\hat g\cdot x$ with arbitrary axis at zero, $r_G(t)=\sqrt{1+G^2+2Gt}$, and put
$$
 F(x)=h\cdot x+\sum_\sigma r_{G_\sigma}(t_\sigma),\qquad
 d_G(t)=1+G-r_G(t),\qquad c_*=6-\sqrt{26}.
$$
For $0\le G\le5$ take $k=\min(G,1)$ for $G\le3$, otherwise $k=G/\sqrt{1+G^2}$. Then
$$
 \tfrac k2(1-t)\le d_G(t)\le c_* - k t + \tfrac k4 t^2 .
 \tag{3}
$$
On $G\le3$ the upper bound even uses $7/8$ in place of $c_*$. Indeed rationalizing $d_G$ gives the lower bound since $G/(1+G)\ge k/2$. For $G\le3$ subtract the chord $\max(G,1)+kt$ from $r_G$. The difference is at least $k^2(1-t^2)/(2(1+G))$ by squaring and bounding the sum, taking the zero denominator at $G=1,t=-1$ by continuity. Here $k^2/(2(1+G))\le k/4$ and $k-k^2/(2(1+G))\le7/8$. For $G>3$ write $D=\sqrt{1+G^2}$. The tangent excess $D+kt-r_G(t)$ equals $2G^2t^2/[D(D+r_G(t))^2]$, at most $kt^2/4$ since $2G/(2G-1)^2\le6/25$. Finally $1+G-D\le c_*$.

Set $H=|h|$, $a=h+\sum_\sigma k_\sigma\hat g_\sigma$, $D_0=H+\sum_\sigma k_\sigma-|a|$. By the lower bound in (3),
$$
 \max F\le H+\sum_\sigma(1+G_\sigma)-D_0/2 .
$$
For any unit $x\perp a$ one has $\sum_\sigma k_\sigma t_\sigma^2\le2D_0$. In fact take a unit $u$ along $a$, or any unit $u\perp x$ if $a=0$. Then $t_\sigma^2\le2(1-u\cdot\hat g_\sigma)$ and $H-u\cdot h\ge0$. The upper bound in (3) now gives
$$
 \max F-F(x)\le H+2c_*\le L .                                    \tag{4}
$$
There is slack at least $c_*-7/8>0$ if any $G_\sigma\le3$. For **two** components take one unit point $x_*$ perpendicular to both vectors $a$. This proves (4) simultaneously.

## From points to variance

For each component any point $z$ joins $x_*$ by a path of bounded length with $F\ge\min(F(z),F(x_*))$. To see this, project onto $U=\operatorname{span}\{g_+,g_-\}$ of dimension at most two. At fixed projection rotate the remaining vector toward a fixed unit $v\in U^\perp$ aligned with the transverse part of $h$, arbitrary if zero. The transverse sphere is connected when its radius is positive, and a shortest arc increases $F$ weakly. On the resulting graph $y+\sqrt{1-|y|^2}v$, $y\in U$, the function is concave in $y$ by the square-root formulas. Lift the straight segment between the projected endpoints and reverse the other rotation. The lifted segment lies on a semicircle of radius at most one. Total length is at most $3\pi$.

Every path point $q$ satisfies
$$
 p(q)\ge c\,e^{-L\beta}\min(1,p(z)).                            \tag{5}
$$
Indeed the unnormalized density is between $c\beta^{-3}e^{\beta F}$ and $e^{\beta F}$ by $Z(b)\asymp e^b/(1+b)^{3/2}$. If both $G_\sigma>3$, the prefactors are uniformly comparable to $\beta^{-3}$ everywhere and cancel. Otherwise absorb $\beta^{-3}$ using the strict slack in (4) for the comparison to $\max F$, or using $L>0$ for the comparison to $F(z)$. The bound also holds within distance $O(1/\beta)$ of the path with a changed constant, since $\log p$ is $6\beta$-Lipschitz by (2).

Here are details to avoid any point-evaluation assumption for a Sobolev function. Use a common maximal $\epsilon$-separated net on $S^3$, $\epsilon=1/(16\beta)$, with balls of radius $3\epsilon$ and Haar means $m_z$ of $f$ on those balls. They have bounded overlap. Two centers at distance at most $3\epsilon$ have squared mean difference bounded by
$$
 C\epsilon^{-1}\int_{B_z\cup B_{z'}}|\nabla f|^2\,dx .
$$
Their intersection contains a ball of radius $\epsilon$, and the local Haar Poincaré cost is $C\epsilon^2$ by normal coordinates. From a center $z$, sample its path at arclength intervals at most $\epsilon$ using $O(\epsilon^{-1})$ points and take nearest centers, ending at a common one for $x_*$. Erase loops. By Cauchy, bounded overlap and (5) the squared difference from $m_z$ to that final mean $m_*$ is bounded by
$$
 C\epsilon^{-2}e^{L\beta}(1+p(z)^{-1})\int|\nabla f|^2p\,dx .
$$
Integrate on each starting ball and sum. Its $p$-mass is comparable to $\epsilon^3 p(z)$, and there are $O(\epsilon^{-3})$ balls. Local fluctuations about $m_z$ cost $C\epsilon^2$ by the same local inequality and density comparability. This gives $\int|f-m_*|^2p\,dx$ at the cost in (1) for each of the two components with the **same** mean. For two independent draws of components, bound the squared difference of the two readings through that mean, then average the resulting inequality without the common mean. No measurability of a path choice is needed. This proves (1).

## Controls and scope

The rate is sharp up to powers of $\beta$ for **arbitrary mixtures** in (2). With equal signs $s=\pm1$ of probability $1/2$ set $h=4s e_1$, $g_+=g_-=5s e_1$. At $x=s e_1$ the exponent $F$ is $16$, at the equator it is $2\sqrt{26}$. The normalization is at least $c\beta^{-9/2}e^{16\beta}$ by a cap of angular radius $\beta^{-1/2}$. On $|x_1|\le1/\beta$ each unnormalized density is at most $C\beta^{-3}e^{2\sqrt{26}\beta}$. Hence the odd clipped test $f=\max(-1,\min(1,\beta x_1))$ has variance tending to one and energy at most $C\beta^{5/2}e^{-L\beta}$.

This example also tests the posterior covariance price of ND54 in the enlarged class. Restore $y_\pm$ independently given $s,x$ with fields $\beta(5s e_1+x)$, and put $V=\beta(4s e_1+y_++y_-)$. In the belt both signs have posterior probabilities bounded below by symmetry and the Lipschitz bound in (2). For tangent $b$ the two conditional means of $b\cdot V$ differ by at least $8\beta|b\cdot e_1|$, since each $y$ has mean a nonnegative multiple of $5s e_1+x$. Thus $b^\top\operatorname{Cov}(V\mid x)b\ge c\beta^2|b\cdot e_1|^2$ there. For any solution of $\delta_w b=f$, pair with $f$ and apply Cauchy on the belt to get a covariance price at least $c\beta^{-1/2} e^{L\beta}$.

For a check in the opposite direction take $h=g_\pm=0$. The density is exactly Haar for every $\beta$. The two-point law above is an adversary for the enlarged class only. At finite Wilson cutoff the omitted configurations have positive smooth conditional densities and the full aligned extrema do not carry atoms. [PX54](prefixplus54.md) shows a further strict exponential saving for actual Wilson prefixes by keeping another link free. The optimal rate remains open. Neither a bound for the inverse in ND54 (2) nor matched physical contraction follows here.

## Refinement when some spatial staples are known

If $h=h_0+b$ with $h_0$ common to the mixture and $|b|\le J$, one can replace $L$ in (1) by
$$
 L_J=J+12-2\sqrt{26}.
$$
Take $J$ equal to the number of spatial staples not fixed by the prefix. In particular the final class in ND54 admits $L_0=1.80196097\ldots$ even at $h_0=0$. The proof below also recovers the initial bound with $J=4$.

Write $\kappa=5/\sqrt{26}$, $\delta=2/3$, $d=\kappa\delta$, and $v=\min(G,1)\hat g$. For unit $x,y$ one has
$$
 |g+y|-|g+x|\le c_*+\kappa\left[\delta(v\cdot y-1)-v\cdot x+
 \tfrac14\big((v\cdot x)^2+1-|v|^2\big)\right].                  \tag{6}
$$
There is uniform positive slack for $G\le3$. For $G\ge2$, $d_G(t)\ge d(1-t)$ and $d_G(t)\le d_5(t)$ by monotonicity in $G$. Apply (3) at five. The upper bound is strict for $2\le G\le3$ by strict monotonicity for $-1<t<1$ and strictness of the quadratic bound at the endpoints, hence uniform by compactness.

For the other cases set $u=\min(G,1)$, $M=\max_t(r_G(t)-dut)$, $N=\min_t(r_G(t)-\kappa ut+\kappa u^2t^2/4)$. It suffices to bound $M-N+d-\kappa(1-u^2)/4$ by $c_*$. For $G\le1$, the square-root tangent at radical value $1/d$ gives $M\le d(1+G^2)/2+1/(2d)$. The chord estimate in (3) gives $N\ge1-(1-\kappa)G+\kappa G^2/4$. The resulting bound increases to less than $0.847$. For $1\le G\le2$ the tangent at radical value $G/d$ and the chord give
$$
 M\le d(G+1/G)/2+G/(2d),\qquad
 N\ge G-(1-\kappa)+\min(\kappa/4,1/(2(1+G))).
$$
The resulting bound is convex as the maximum of two convex functions, using $d/G^3\ge1/(1+G)^3$. Both endpoint values are below $0.854$. This proves (6).

For $J>0$ the term $b\cdot(y-x)$ satisfies the same inequality with $c_*$ replaced by $J$, $\kappa$ by $J$ and $v=b/J$, directly since $v\cdot y\le1$. Omit it for $J=0$. Average the vectors $v$ in the three terms with weights $\kappa,\kappa,J$, writing $e$ for their weighted mean and $W=2\kappa+J$. The corresponding average of $(v\cdot x)^2+1-|v|^2$ is at most $(e\cdot x)^2+1-|e|^2$ by projection onto $x^\perp$.

For two components $j=1,2$ let $y_j$ maximize $F_j$. For any $m$ in the closed unit ball lift to a unit $x$ by moving along a direction orthogonal to $h_0,e_1,e_2$, possible in four dimensions. The two losses $F_j(y_j)-F_j(x)$ are then at most $L_J+\Phi_j(m)$ with
$$
 \Phi_j(m)= h_0\cdot(y_j-m)+W\left[\delta(e_j\cdot y_j-1)-e_j\cdot m+
 (|m|^2+1-|e_j|^2)/4\right].
$$
Here $e_j$ indexes component means, with $|e_j\cdot x|=|e_j\cdot m|\le |m|$. Both $\Phi_j$ are convex. For any probabilities on the two components take $m=E y_j$. Then $E\Phi_j(m)\le0$ by
$$
 E[e_j\cdot(\delta y_j-m)]
 \le \tfrac\delta2 E|e_j|^2+\tfrac1{2\delta}E|\delta y_j-m|^2
 =\tfrac\delta2(E|e_j|^2+1)-|m|^2/4 .
$$
Consequently some common $m$ has both $\Phi_j(m)\le0$. Otherwise the closed convex upper set of achievable pairs plus the nonnegative quadrant separates strictly from zero with a nonnegative normal, contradicting the probability test. Lift that $m$. This gives the common point in (4) with $L_J$, preserving the slack in (6) for either component with a small field. The proof from (5) onward applies unchanged. With $h_0=0$ and $0\le J\le4$ the sign controls above with $4s e_1$ replaced by $Js e_1$ give the same sharp exponential rate $L_J$ for the Poincaré bound in this enlarged class.

[Scalar and belt diagnostic](prefix54.py) · [output](PREFIX54.txt). These floating tests also exercise the rounded inequalities of PX54. They do not certify continuous inequalities.
