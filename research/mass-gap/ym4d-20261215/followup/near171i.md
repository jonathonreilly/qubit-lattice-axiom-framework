# NP171i. A Wilson lower at every neighboring period

22 December 2026 UTC. OpenAI Codex. Working proof. Independent verification open. This uses the ordinary full isotropic Wilson SU(2) transfer with both spatial half weights, gauge projection and temporal integration. No framework axiom or matching input. The earlier balanced lower [ED152i (1)](shift152i.md) requires its short period at most a quarter of its middle one. A first difference of log heat as in [EI152i §4](pins152i.md) can also contain an affine part. Here the separation can be just **two steps**.

## 1. Statement

Use [ER171i §1](erase171i.md) with $G_i=\log\operatorname{Tr}(T/\|T\|)^i$,
$N=3s^3$, $n=2j$, $a=j-k$, $b=j+k$. Take large dyadic $J$, $\beta\ge J^2$, even $s,n\ge64J$, and **every** integer $1\le k\le j/2$. Put $u=\min(k/J,1)$. Constants are absolute. Write $D_a$ for the divergence of the two pins $K_a K_b/e^{G_n}$ against $K_a^2/e^{G_{2a}}$, with pointwise products. Let $w$ be the squared log ratio gradient per link and $\eta_{a|b}$ the per-link conditional divergence after erasing a single color in the duplicate experiment of ER. Then
$$
 \boxed{\begin{aligned}
  \frac{G_{n-2k}+G_{n+2k}-2G_n}{N}
              &\ge D_a/N\ge c J^{-3} u^2 e^{-Cn/J},\\
  \min\{\eta_{a|b},w/\beta\}
              &\ge c J^{-4} u^2 e^{-Cn/J}.
 \end{aligned}}                                                     \tag{1}
$$
The curvature also holds with raw partition functions in the logarithms because the scalar per step cancels. The first line uses **one** of the two directed comparisons in [PC170i](curvature170i.md). At $k=1$ the powers are $J^{-5}$ and $J^{-6}$. At $k=j/2$ when integral, ER (2) gives $j(0)\ge2w$ in the notation of FL64. The letter $j$ alone denotes half the period here.

## 2. A positive test with a short interval available

Use the spatial box, three root fields $D_\alpha$ of [LM152i (8)–(10)](motion152i.md) and the real skew differential operator
$$
 H=\sum_{\alpha=1}^3 b_\alpha D_\alpha+d/2,\qquad
 b_\alpha=(\partial_\alpha F)(Q_{\rm box}),\qquad d=\sum_\alpha D_\alpha b_\alpha
$$
of ED §3. Here $Q_{\rm box}$ is the covariant loop average, $F$ one of the two functions there. We have $|b_\alpha|+|d|\le C$. Each $D_\alpha$ rotates direction-1 links with coefficients fixed by untouched links and has zero Haar divergence. The sum with the half divergence is gauge invariant. For an individual direction below it suffices to work before averaging, in the root frame of the given row.

Use $K_i$ also for the power operator, $Z_n=e^{G_n}$ and put
$$
 L(t)=Z_n^{-1}\operatorname{Tr}(K_{n-t} H K_t H^*).
$$
For a choice of $F$ on this torus,
$$
                     L(a)=L(b)\ge c e^{-Cn/J}.                       \tag{2}
$$
Indeed take $l_0=\delta J$ from [ED (4)](shift152i.md) with its fixed dyadic fraction. The signed trace against multiplication by $F(Q_{\rm box})$ there is bounded by $\sqrt{L(l_0)}$ by spectral Cauchy since the corresponding multiplier square is at most one. Thus $L(l_0)\ge c$. ED (6) with its shorter height gives $L(l_0/2)\le C$. The spectral sum with entries $|H_{ij}|^2$ is symmetric by skewness and log convex. At positive integer powers used here the differentiated kernels are Hilbert–Schmidt. Extrapolate the log secant between those two lengths to $a$. This proves (2) with no assertion about the sign of the original mixed trace at late times.

For $i\ge1$ let
$$
 p_{i,\alpha}=(D_{\alpha,x}\log K_i)(X_0,X_i),\qquad
 P_i=(H_x K_i)(X_0,X_i)/K_i(X_0,X_i)
     =\sum b_\alpha(X_0)p_{i,\alpha}+d(X_0)/2 .
$$
Write $x=X_0,z=X_a$ in the ordinary circle. Use $r=\min(k,J)$ and the mark
$$
                 Y=(H_z K_r)(z,X_{a+r})/K_r(z,X_{a+r}).
$$
The following identities and estimate use only this circle:
$$
         E P_a Y=-L(a),\qquad E P_j Y=L(b),\qquad E Y^2\le C J/r .    \tag{3}
$$
For the first, integrate up to the two pins. The integrand becomes $(H_x K_a)(H_z K_b)$ divided by $Z_n$. Move the skew derivative at $z$ onto the first factor. For the second, replace $P_j$ by the backward first-step mark $H_x g_-/g_-$ at zero. Conditioning on $X_0,X_j$ allows this since the mark $Y$ lies entirely in the forward half, even at $a+r=j$. Now both endpoint derivatives act on the **same** $b$-arc, on disjoint steps, giving $K_a H_x H_z K_b$ in the integral. Equivalently $H_x H_z K_b$ is the kernel of $H K_b H^*$. These operations also work if $r=1$.

For the last bound in (3) use each root direction and spread the starting displacement over the $r$ steps with taper $(1-t/r)_+$ on the height-$J$ axes. Its arc log derivative projects to $D_{\alpha,z}\log K_r$ given the two endpoints. Indeed interior translations have zero integral by Haar substitution and the displacement at the starting row uses just that row. As in [EI §3](pins152i.md), condition also on the whole exterior when an axis reads past $r$. The arc conditional is still its ordinary bridge. This use of the exterior ends before inserting $Y$ in either identity.

The mean absolute second derivative of the log weight for this taper is at most $C J/r$. In [FM171i §3](moment171i.md) the difference of the two parallel generators now has second norm bounded by $C(\epsilon/J)(1/r+\epsilon)$ with $\epsilon=\beta^{-1/2}$, on $O(J^3 r)$ faces. Use the same quadratic and cross terms, $\|1-U_p\|_2\le C\epsilon$, $\epsilon\le 1/J$. Reflect the change at $z$. Twice differentiating the whole constant integral bounds the second moment of the sum of the two scores by $CJ/r$. Their cross term is nonnegative by conditioning on the starting and opposite rows. Projection, the bounded coefficients and the half divergence give (3).

## 3. A single root direction with a variance loss

For each $\alpha$, $p_{i,\alpha}$ is the conditional mean of the outgoing first-step log derivative at $x$ given $X_0,X_i$. For $a<j$, its projection from $i=a$ to $i=j$ is $p_{j,\alpha}$ by the chain property at fixed $X_0$. By (2)–(3) and Cauchy, for at least one $\alpha$,
$$
 A_*:= E(p_{a,\alpha}-p_{j,\alpha})^2
                 \ge c\,u\,e^{-Cn/J}.                               \tag{4}
$$
In fact $E(P_a-P_j)Y=-2L(a)$, and the divergence term cancels. Use that direction in every translated box. Denote its field by $D$, and at the **same pins** put $p=D_x\log K_a(x,z)$, $q=D_x\log K_b(x,z)$. Conditional independence of the two arms and then of the two halves at their opposite pins gives
$$
                    E_Q p(p-q)=A_* .                                \tag{5}
$$
Indeed $E_Q pq$ is the expectation of the product of the two incident first-step derivatives and hence $E p_{j,\alpha}^2$. The variance identity gives (5).

With the full height-$J$ taper, [FM (5)](moment171i.md) and projection on the pins give $\|p\|_4+\|q\|_4\le C$ under $Q$. In particular $A_*\le C$. Also $|D|^2\le C J/\beta$ by the number and lengths of its link velocities. Cauchy in (5) gives
$$
         E_Q|\nabla_{\rm box}\log(K_a/K_b)|^2\ge c(\beta/J)A_*^2 .
$$
Pack $M\ge cN/J^3$ translates at stride $16J$ with margins, keeping the full support of every field, its axes and all affected faces disjoint. Summing proves the $w$ bound. This part only needs second moments of the tapered scores.

## 4. Paying for the signal by the shorter-period divergence

Use the duplicate experiment $\widehat Q$ and ordinary reference $P$ of ER §1. The likelihood ratio $R$ depends on the pins only. In each box let $\mathcal D$ rotate from $x$ along both length-$a$ arms with the common full taper of FM, moving $x$ once. Let $S,T$ be the first and second log derivatives of the **first** arm, $\widetilde S,\widetilde T$ of the second, along this field. The starting spatial weights are half on each arm. In particular
$$
 \mathcal D\log R=q-p,\qquad E_{\widehat Q}(S\mid x,z)=p,\qquad
 E_{\widehat Q}S(p-q)=A_* .
$$
The separate fourth moments of the scores and second moments of their derivatives are bounded by FM. The expected product of the scores of the two copies need not equal that of the original two arms.

Here is a way to use the random score itself as velocity. Fix a smooth cutoff $0\le\chi\le1$, equal to one on $[0,1]$ and zero on $[2,\infty)$. For $0<\tau\le c$ let
$$
 W=(1+S^2+T^2)^{1/2},\qquad v=\tau S\chi(\tau W/\rho)
$$
with fixed sufficiently small $\rho>0$. Move by the flow of $\mathcal D$ for time $v$ computed at the original configuration, separately in every box. Because $\mathcal D$ preserves Haar, the one-box Jacobian is exactly $1+\mathcal D v$ by the rank-one determinant formula after removing the fixed-time differential. We have $|\mathcal D W|\le C W$ since $\mathcal D T$ is bounded by FM. Consequently
$$
 |\mathcal D v|\le C\tau W\mathbf1_{\tau W\le 2\rho}\le 1/2,\qquad
 E_{\widehat Q}|\mathcal D v|^2\le C\tau^2 .
$$
Each map is a diffeomorphism by compactness, positive determinant and degree one through the time homotopy. The disjoint Jacobians multiply.

The log reference density change plus log Jacobian has exponential mean one under $P$. Per box its $\widehat Q$ expectation is at least
$$
 E_{\widehat Q}\{v(S+\widetilde S)+\mathcal D v\}-C\tau^2
                = E_{\widehat Q}v(p-q)-C\tau^2
                \ge \tau A_*-C'\tau^2.                              \tag{6}
$$
Indeed Taylor's action loss is at most
$C[v^2(|T|+|\widetilde T|)+|v|^3]$ by FM, with mean $O(\tau^2)$ by Hölder. The log Jacobian costs the derivative square. The equality is integration by parts on the tilted law. Finally $\Pr_{\widehat Q}(\tau W>\rho)\le C\tau^2$. Use Cauchy and the fourth moments of $S,p,q$ to remove the cutoff in the linear term. This is why an uncontrolled second variation at rare configurations would be a problem.

The full divergence is $D_a$. Sum (6), use entropy duality and take $\tau=c' A_*$ for small fixed $c'>0$. This proves the first line of (1). In fact the same lower applies to the conditional divergence divided by $N$ if **only** the active links of the two tapers including the common start are erased. The substitution preserves all other coordinates and works separately on each fiber.

## 5. Pay only at the start

Split $D$ at the starting row into its two transverse parities $D_0,D_1$ within direction 1. One parity, say $\nu$, gives
$$
 E_{\widehat Q} S\,D_\nu\log(K_a/K_b)\ge A_*/2 .
$$
Choose the same relative parity in every translated box. The stride is even. Keep $S$ from the **full** first taper but move only by the starting field $D_\nu$, for time $v=\tau S$. This time no cutoff is necessary. Indeed
$$
             |D_\nu S|\le C J,\qquad \|D_\nu S\|_2\le C .             \tag{7}
$$
For the deterministic bound count $O(J^3)$ incident faces with two derivatives costing $C\beta(\epsilon/J)^2$ each. For the second norm the two fields commute, since both rotate about the same axes and read only untouched links for their coefficients. After transport to a common base the two tapered generators are $V,W$ with $\|V-W\|_2\le C\epsilon/J^2$ by FM. A face meeting the color has just one moved link of this parity. In the product $\exp(-rW)\exp(rV)$ the extra color rotation is at one end, commuting with its own generator. Its derivative followed by the $r$ derivative has norm bounded by $C(\epsilon/J)|V-W|$. The same estimate holds if one generator is zero. Multiply by $\beta$ and sum the second norms over the incident faces, proving (7). No derivative of a random axis enters.

For $0<\tau\le c/J$ the Jacobian is $1+\tau D_\nu S\ge1/2$ with expected log remainder $O(\tau^2)$. The reference second derivative along the starting field alone is at most $CJ$ in absolute value at every time by bounded incidence. Thus the expected action loss is at most $C J\tau^2 E_{\widehat Q} S^2$. Apply the substitution conditionally on everything outside that color and integrate by parts just as in (6). This gives
$$
                  N\eta_{a|b}\ge M(\tau A_*/2-C J\tau^2).
$$
Use $\tau=c' A_*/J$ and (4). This proves the remaining bound. The random velocity may depend on the erased links. Dropping its Jacobian would lose the cancellation with the ordinary reference.

## 6. Consequences and reach

In particular for $k=1$ put $r_*=\min(s,n,\sqrt\beta)$ sufficiently large. Take the dyadic floor of $r_*/64$. We obtain
$$
 \frac{\kappa_n}{N}\ge c r_*^{-5}e^{-Cn/r_*},\qquad
 \min\{\eta_{j-1|j+1},w/\beta\}\ge c r_*^{-6}e^{-Cn/r_*}.             \tag{8}
$$
There is no block average or requirement that a chosen pair of sizes divide a third. A purported upper with exponent per period $\gamma_\beta$ on any joint growing sequence at each sufficiently large fixed coupling must have $\gamma_\beta\le C/\sqrt\beta$ for each of these quantities. The power lower holds also for the two-step curvature after space first. With $s\ge n$ and $\beta\ge n^2$ the powers coincide with the massless powers of [GF170i (2)](free170i.md) for curvature and normalized force. That comparison is of exponents only.

The estimate still permits an arbitrarily small positive lattice rate at each fixed coupling. It does not extrapolate the massless lower to $n\gg\sqrt\beta$ without the exponential factor. A positive physical rate on a fixed interacting match, a total system with a surviving field and uniqueness of the vacuum remain open.
