# TZ88. Vanishing excess on the whole Wilson plane and at opposite pins

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof with [GP88](gaussian88.md) d2566917c0. Independent verification open.

Fix $0<\beta<\infty$. Use isotropic SU(2) Wilson with normalized Haar and $\beta$ times plaquette half traces in the exponent. Heat uses the unit sphere Laplacian for duration $t$, without rescaling. Assume the iid reflection statement [two-slab (708)][two] on the stationary infinite laws used below, including the local limits of tori. We use (733), (895) from that draft for the infinite remote comparison. All three inputs are provisional.

**Whole plane.** In the notation of [EX86 §2](excess86.md) and [RV87 §1](reverse87.md), with the whole spatial limit taken first and no exact exterior,
$$
 \boxed{\displaystyle
       \mathcal Z(t)=2t\mathcal A+o(t),\quad T(t)=o(1),\quad
       0\le M(t)\le h(t)=o(t),\qquad s-r(t)=o(t^2).}               \tag{1}
$$
Here $\mathcal Z$ is the squared prediction error of the clean plane force per base, $\mathcal A$ its full expected derivative square per base, $T$ the integrated posterior covariance square divided by volume and duration, $h$ the gain for that clean prediction from one entire half, and $M$ the remote gain. The statement is at each fixed law.

**Ordinary circle.** In [OP86](opposite86.md) take $s,d\to\infty$ and $t\downarrow0$ in **any joint order**. Here $s$ is the even spatial side, $4d$ the period, $X,Z$ the opposite rows and $U,V$ their independent heat displays. Write $b_*=E[F_o\mid X,Z]$ for the prediction of the full original force at one base of $X$. On any subsequence with local limit $\eta$,
$$
 \boxed{\displaystyle E|b_*-E[b_*\mid U,V]|^2=2t\mathcal A_\eta+o(t).} \tag{2}
$$
Moreover for OP86's $f$, without requiring a specified limit,
$$
 \boxed{\displaystyle
     f(t)\le f(0)+o(t),\qquad
     \int_0^t f(w)\,dw\le t f(0)+o(t^2),
           \qquad f(0)\le C_\beta d^{-1/2}.}                      \tag{3}
$$
Only the positive part of the increment is bounded in (3). The little-oh does not give a period-dependent upper on an interval of fixed positive length.

## 1. How the approximation enters

For (1) alone take $g_n$ from GP88 (1) and smooth plane cylinders $v_n$ from [LC87 §1](local87.md), both converging to $m_o=E[a_o\mid X]$ in value and plane derivative square. The half forces are $a,c$, with $F=a+c$. Translate $u=g_n-v_n$ to each base. The constraint [VL87 (1)](lift87.md) is exact. Its divergence price tends to zero by VL87 (2), so $\limsup(\mathcal Z(t)-2t\mathcal A)/t\le0$. EX86 (6) gives the equality to first order and the assertions for $T$ and $M$. For the stronger statement on $h$, use VL87 (2) for its integral. The loss with a half observed is nondecreasing, and is bounded below by $2t\mathcal A-o(t)$ by the local noise test in §4 below. Subtracting it from $\mathcal Z(t)$ gives $h=o(t)$ directly. Finally use (895).

We give a second argument for the first-order coefficient that also proves (2). It uses two divergences to the **clean** law and avoids the tilted reference of VL87. With the two-sided circle it is important to heat both pins, even when the force being predicted is at just one.

Use $A,C$ for the full forward and backward open arcs between $X,Z$, excluding those two rows. Under the clean law $Q$ they are iid by reflection given $X,Z$. Let $P$ be the law after heating those rows, retaining $A,C$ as they were. Let $R$ have the same display law and the same two one-arc marginals with the displays, joining the arcs independently given the displays. In density formulas use the same coordinates for clean and displayed rows. With $n=s^3$,
$$
             D(R\Vert Q)\le D(P\Vert Q)\le C_\beta nt^2.           \tag{4}
$$
Indeed the difference of divergences is the conditional mutual information under $P$. For the second inequality let $S$ be the sum of link Laplacians of the original density divided by that density over both rows. It is a sum of bounded local functions, centered in total, with bounded derivatives of every fixed order per term. The derivative of the divergence at heat duration $w$ is $E_{P_w}S$ minus relative Fisher information, by integration by parts. The first term has absolute value at most $C_\beta n w$ by applying the heat generator once more to $S$. This proves (4).

For clarity, on the infinite plane the same argument below may instead be run on the strips of [PL75 §1](plane75.md). Use a fixed depth greater than all local supports, and $n=L^3$. Use its periodic comparison $Q$ with the true square-root terminal densities, true heated strip marginal $P$ and the independent join $R$ at the finite displayed cube. The clean comparison has conditional product halves. The same divergence derivative proof starts at $D(P_0\Vert Q)=O_{\beta,k}(L^2)$ and $E_{P_0} S=O_\beta(L^2)$, since interior terms are centered by the full Gibbs rule. Thus (4) holds up to $O_{\beta,k}(L^2)$ for $t\le1$. Always take $L\to\infty$ first. For products of local side functions with the display the expectations under $R$ then converge in the bulk to the whole-display join. In fact each conditional prediction is squeezed in squared norm between those from a fixed centered box and from the whole display. Increasing the box gives convergence in second norm, uniformly away from a fixed sufficiently large rim. The first-step predictions use only the corresponding side within the strip. Take finite sums of products and uniform approximation for other continuous local tests. This convention also applies to tests supported in a fixed neighborhood translated over the plane.

## 2. A local divergence test

Pass to a local limit $\eta$ of the circles, available by compactness, stationary and Gibbs by the finite specification. In the infinite experiment use $\eta$ itself. In formulas involving limits below, take the joint limit in (2) or the spatial-first limit just described. For a fixed smooth local vector field $u(X,A)$ translated to every base of $X$, set
$$
 H=\operatorname{div}_X u+u\cdot F,\qquad
 d_\eta(u)=\lim_{L\to\infty}L^{-3}E_\eta H_{[0,L)^3}^2
  \le E_\eta\|D u_o\|_{\rm HS}^2+C_\beta E_\eta|u_o|^2 .
$$
The cube sum uses unwrapped interactions. The limit and bound are the local weighted divergence computation of VL87 §1, valid without its mean constraint. Each summand has zero expectation given all links except the one differentiated. Its products with disjoint far summands integrate to zero. For the upper, integrating twice gives the cross trace of the squared covariant derivative, plus the Ricci term, minus the log-density Hessian in the vector direction. The last two cost $C_\beta$ times the value square by bounded incidence. The connection correction on each link is skew and the cross trace is at most the ordinary derivative square.

Write $\Delta H=E_P H-E_R H$ with $H$ evaluated at the displayed coordinates. Then
$$
                 \limsup\frac{|\Delta H|}{nt}
                               \le C_\beta\sqrt{d_\eta(u)}.        \tag{5}
$$
To prove this, flow the first row with velocity $u$ keeping the other variables fixed. The clean log density change plus log Haar Jacobian at duration $\lambda t$ equals
$$
       \lambda t H+\tfrac12\lambda^2t^2 u\cdot D H
                                      +O_{u,\lambda,\beta}(nt^3).
$$
Its exponential has clean integral one by substitution. The remainder bound follows by differentiating the local sum twice along the field, which enlarges each support by a fixed amount. In the strip omit a fixed rim of vector components and use the true comparison density in this formula.

The expectation of $u\cdot D H$ divided by $n$ under either law tends to $-d_\eta(u)$. For the clean law this follows from integration by parts on unwrapped local sums, discarding a vanishing relative rim. For $P$ use locality. For $R$ one must also check the joined law. For any bounded continuous local arc test $w(X,A)$ its clean conditional mean given both pins converges in the following sense to $E_\eta[w\mid X]$. Its squared norm equals the mean of the product with the reflected test by the two iid arcs, and thus tends to the limiting square by (708). For real tests this is literal, and one uses conjugation for complex tests. Mixed products with fixed plane cylinders converge by locality. Consequently any sufficiently accurate smooth cylinder approximation under $\eta$ makes the limiting error small in second norm on the tori as well. Replacing its input by the displays costs $o(1)$ for the fixed cylinder. Conditional on the clean and displayed pins the two arcs remain iid. Thus the difference between the actual and joined expectations of a product of two local tests is a conditional covariance tending to zero in mean. Products suffice by uniform approximation. This also proves the assertion for the strip in the indicated order.

The entropy inequality against the log change, for each sign of $\lambda$ and each of $P,R$, now bounds the upper limit of the absolute expectation of $H$ divided by $nt$ by $C_\beta/|\lambda|+|\lambda|d_\eta(u)/2$. Optimize after the limits, allowing $|\lambda|\to\infty$ when the price is zero. This proves (5).

## 3. Identifying the coefficient

Write $\mathcal O=(U,V)$, $m_*=E[a_o\mid X,Z]=b_*/2$, and
$z_w=E[w_o(U,A)\mid X,Z,\mathcal O]$. In the infinite experiment omit $Z,V$ and use the whole display. For $u=g-v$ as in §1, only $u\cdot c$ contributes to $\Delta H$ since the other terms use a single arc. The plane function $v(U)$ cancels too. Hence
$$
  n^{-1}\Delta H=E\operatorname{tr}\operatorname{Cov}(z_g,z_a\mid\mathcal O). \tag{6}
$$
For the strip this equation is in the spatial limit. In particular the right side uses the **original** conditional arc distribution at the clean pin. With $u=a$ it is the prediction error of $z_a$. Because $E|z_a-m_*|^2\le C_\beta t$, (5) gives
$$
             Z_*:=E|m_*-E[m_*\mid\mathcal O]|^2=O_\beta(t).
$$

For fixed $g=g_n$ in (1) of GP88 we have $E[g\mid X,Z]=m_*$ **exactly** on every sufficiently large torus. Indeed each finite box conditional law used to build $g$ is the same normalized Gibbs integral on that torus if the box and its boundary fit strictly before the opposite pin and do not wrap onto themselves. Given the exterior and both pins, averaging the observations back and then integrating the hidden variables recovers the conditional mean of the original $a$. Translation of the triples and convex combination preserve this identity. No small error in a thermodynamic approximation has been divided by $t$ here.

Put $\xi_j=\operatorname{Im}(U_j X_j^{-1})$ and $B_w=E[D w_o\mid X,Z]$. For $w=g,a$,
$$
       z_w=m_*+B_w\xi+O_{L^2,w}(t).
$$
This is ordinary finite Taylor expansion. The independent rotations have centered imaginary parts with covariance $(1-e^{-8t})I/4$ and fourth chord moment $O(t^2)$ by the linear and quadratic sphere harmonics. Only finitely many columns occur. In limiting second moments of $B_w$ use $B_w^\eta=E_\eta[D w_o\mid X]$ by the two-copy argument of §2. Each such coefficient times $\xi$ can also be replaced by a smooth cylinder coefficient on $U$ with arbitrarily small limiting error after division by $\sqrt t$ in second norm. First approximate at $X$ by that argument and independence, then change to $U$ by smoothness and the fourth moment bound.

Here is the local noise identity needed in (6). For any smooth scalar plane cylinder $v$, any single component $\xi_i$ in a fixed frame, and $b$ a component of $m_*$,
$$
 \frac{E[(b-E[b\mid\mathcal O])v(U)\xi_i]}{2t}
                   \longrightarrow -E_\eta[(D_i m_o)v]            \tag{7}
$$
with the matching output component on the right. Indeed the unsubtracted term tends after division to $E_\eta[m_o D_i v]$ by Taylor expansion. For the subtracted term condition first on all original links except that link and all observations. The noise quaternion $q$ there has its heat law tilted by the single-link Gibbs density at $q^{-1}U_i$. Its imaginary component has mean $-2t F_i$ with $O_\beta(t^{3/2})$ error in first norm, replacing the force at the display by that at the original link. This follows by Taylor expansion of the bounded positive density to first order with a bounded quadratic remainder and the third absolute noise moment. Only the other links are held at their original values in this step. Thus the subtraction adds $E_\eta[m_o v F_i]$ in the limit, since $E[b\mid\mathcal O]-b$ tends to zero in second norm and the mixed products converge as in §2. Integration by parts proves (7).

In particular the conditional projection of a smooth display coefficient times $\xi_i$ has second norm $O_v(t)$, by the bounded density derivative or the same calculation before the force replacement. Combining (6) and (7) gives
$$
 \frac{\Delta H}{nt}
   =\frac{Z_*}{t}+2E_\eta\left[
       \langle B_g^\eta,B_a^\eta\rangle-
       \langle Dm_o,B_g^\eta+B_a^\eta\rangle\right]+o_g(1).        \tag{8}
$$
The brackets contract all derivative components. The Taylor remainders times the centered $m_*$ cost $O_g(t^{3/2})$ by the crude bound. Take the limit with each pair $g_n,v_n$ fixed. Then $B_{g_n}^\eta\to Dm_o$ in the full derivative norm by GP88, while $d_\eta(g_n-v_n)\to0$. By (5) and (8),
$$
                     Z_*/t\longrightarrow2 E_\eta\|D m_o\|^2 .
$$
Multiplication by four proves (2) and recovers the first assertion of (1) by the strip version. The second proof uses neither a posterior Hessian tail estimate nor a choice of spatial side as a function of noise.

## 4. Adding remote labels

Let $b'=E[F_o\mid X,Z,Y,W]$ in the clean circle of OP86. Here $Y,W$ denote the two intervening exact rows. Write $\mathcal O'=(U,V,Y,W)$. By [FL64 (1)–(3)](flow64.md) and conditional independence,
$$
           E|b'-b_*|^2=3f(0)\le C_\beta d^{-1/2}.
$$
The factor three is for the three links at a base. For any smooth plane cylinder array $v$ with finitely many derivative columns, (7) holds with $b'$ in place of $b$ and the enlarged record in place of $\mathcal O$, with limiting target $2m_o$. In fact the unsubtracted Taylor calculation only needs boundedness and clean mixed products. For the subtracted one $E[b'\mid\mathcal O']$ approaches $b_*$ in second norm by contraction and (2). The conditional noise calculation given the remaining clean links is unchanged because the added labels are off the heated row. There is no required rate comparing $d^{-1}$ to $t$.

Test the squared prediction error of $b'$ against $-v(U)\xi$, using $|x|^2\ge 2x\cdot y-|y|^2$. After division by $2t$ its lower limit is at least
$$
        2E_\eta\langle D(2m_o),v\rangle-E_\eta\|v\|^2 .
$$
Increase the finite columns and approximate in second norm to obtain $\mathcal A_\eta$. The same test in the infinite experiment with $b'=2m_o$ and the whole first half added gives the asserted lower bound for the loss with that half supplied. Finally by projection on the circle,
$$
  3(f(t)-f(0))
   =E|b_*-E[b_*\mid\mathcal O]|^2-E|b'-E[b'\mid\mathcal O']|^2 .
$$
This gives (3) along every local limit and therefore along every joint sequence by compactness. Integrate using the uniform joint little-oh for all $0<w\le t$. In particular the upper spatial limit followed by the upper long-period limit of the integral is $o(t^2)$ as $t\downarrow0$. The result does not imply that this upper limit is zero at any given $t>0$.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
