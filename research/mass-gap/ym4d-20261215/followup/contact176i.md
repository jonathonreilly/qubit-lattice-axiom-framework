# CT176i. A contact loss on the ordinary Wilson law

23 December 2026 UTC. OpenAI Codex. Working proof. Test of the proposed residual substitution after [LC175i](local175i.md). Compare [SD76 (6)](signed76.md), [RC76 §§1–4](recovery76.md) and [CA77 (1)](caps77.md). No restriction of the two arms, change of action or selected pin law.

## 1. A masked identity and a bound

Use the ordinary Wilson torus and scaled tangent conventions of SD76. In detail take $\beta>0$, even spatial side $s\ge8$, period $4d$, $d\ge2$, $N=3s^3$. Keep the opposite rows $X,Z$ and let the label $L$ be $Y=X_d$ or **any** randomized channel from $(Y,Z)$ using fresh randomness. Let $a_i$ be the next spatial link transported into the starting frame, $A_i=\sqrt\beta\Pi_{X_i}a_i$. Write $P,Q$ for the outgoing posteriors given $(X,Z,L)$ and $(X,Z)$, and set
$$
 p=E_P A-E_Q A,\quad M=\operatorname{Cov}_Q A,\quad
 \Delta=\operatorname{Cov}_P A-M,\quad
 d_i=(E_P-E_Q)(X_i\cdot a_i),\quad m_i=E_Q(X_i\cdot a_i).
$$
Use block scalar matrices $[d]_{ii}=d_i I_3$. Take deterministic $W=[w]$ with $0\le w_i\le1$. Observe $W^{1/2}A$ in the Brownian experiment $tW^{1/2}A+B_t$ with both pins known. Let $U_W(t)$ be the expected squared change of prediction of **that same signal** due to the label given the record. Write $U_i=E|p_i|^2$, $U=\sum U_i$ and $D=\nabla_X/\sqrt\beta$. For $\rho_L$ the density of $X$ given $Z,L$ put
$$
 J_W=\frac{\operatorname{div}(\rho_L Wp)}{\sqrt\beta\,\rho_L},\qquad
 \mathcal C_W=E\sum_i w_i^2\{2 d_i\operatorname{tr}\Delta_{ii}-3d_i^2\}.
$$
Then with $V$ the full spatial exponent at $X$,
$$
 \begin{aligned}
 U'_W(0)={}&E\left[J_W^2-\tfrac12 (p^t Wp)J_W\right]\\
 &+E p^t W(D^2V-[2m]-(2/\beta)I)Wp+\mathcal C_W,
 \end{aligned} \tag{1}
$$
$$
 |\mathcal C_W|\le C_\beta \sum_i w_i^2 U_i
       \left(1+\frac{\log_+(1/U_i)}{\log(e+\log_+(1/U_i))}\right).
                                                                         \tag{2}
$$
Use zero at $U_i=0$. All bounds are uniform in both sizes and the label. For the full $Y$, $U_i=j(0)/(2\beta)$, independent of $i$. For a family of mask translates, (2) adds with weights $\sum_{\rm translates} w_i^2$ exactly. In particular a partition in squares costs no factor for the number of overlapping boxes.

For (1) the first response is
$E\operatorname{tr}(W\Delta W\Delta)-2E p^t W M W p$
by the Gaussian posterior covariance identity of SD76 (3) applied to the displayed signal. Use $Dp=\Delta-[d]$ and $D^2\log\rho_L=2M+\Delta+D^2V-[2m+d]$. The backward arm still contributes **one full** $M$. For $b=Wp$ integration of the two divergences gives
$$
 E J_W^2=E\operatorname{tr}(W Dp W Dp)
       +E b^t((2/\beta)I-D^2\log\rho_L)b .
$$
Indeed the product splitting makes $W$ parallel. Integrate once onto the divergence, commute the two derivatives at Ricci cost $2/\beta$ and integrate the derivative of $b$ back in the other index. This contracts transposed indices, giving the trace shown. The remaining $E b^t Dp\, b$ is $-E(p^t Wp)J_W/2$ by the product rule. This proves (1). As in SD76, $J_W$ has mean zero separately given $(X,Z)$ and $(L,Z)$, the first by projecting the label score before taking divergence. Completing the square still permits a loss of $1/16$ times the squared distance of $p^t Wp$ from sums of functions of these two sets of data. Summing masks does not bound that distance by the mean.

For (2) apply RC76 to a singleton, conditioning on the other starting links. Deleting its first temporal face leaves two positive mixtures independent of $X_i$, also for the channel label. The conditional starting density is a product of the two restored factors times the spatial weight. The one-link comparisons are unchanged. In particular $E d_i^2\le C_\beta U_i$ by the normal derivative estimate. For the degree-two moment retain the factorial tail in RC76 §4. Precisely, at degree $n$ the exponential kernel multiplier is
$$
 a_n(\beta)=\sum_{j\ge0}\frac{(\beta/2)^{n+2j}}{j!(n+j+1)!}.
$$
On input degrees through $h$, multiplication by a degree-two polynomial before convolution costs $C_\beta(1+h)$ against the output first Sobolev norm, by the at-most-two shift and the ratios of $a_n$. The remaining output starts above $h-2$, so its squared norm costs at most $C_\beta e^{-c h\log(2+h)}$ by the displayed series and the bounded deleted one-link densities. This last bound follows also for a channel label by mixing the original conditioned one-link densities. Apply RC76 (4), include the two normalizers and subtract the products of bounded means. Thus
$$
 E\|\Delta_{ii}\|_{\rm HS}^2
 \le C_\beta\big((1+h)^2 U_i+e^{-c h\log(2+h)}\big).
$$
Choose $h$ the ceiling of a sufficiently large constant times the parentheses in (2), or send it to infinity at zero energy. Cauchy proves (2).

## 2. Why a constant contact bound fails even at one fixed size

There are binary channels as above, using only gauge-invariant data, for which
$$
                -\mathcal C_I/U\ \longrightarrow\ \infty .             \tag{3}
$$
This also holds after summing over **all** spatial translates and coordinate permutations of any fixed nonzero mask, dividing by the sum of $E|Wp|^2$ for those masks. Indeed the squared weights then sum to the same positive constant on every link. One can also use just one link of the chosen plaquette. This excludes handling the adverse contact by a constant times the residual for arbitrary such observations. It does not refute a special estimate for the uncoarsened $Y$, or for the **sum** with the positive divergence square.

Here are the construction and its approximations. All sizes and $\beta$ are fixed in this section. Let $f(Y,Z)$ be real, bounded and separately gauge invariant and choose a binary sign $\sigma$ with probabilities $(1+\sigma t f)/2$ at small $t>0$, now a label parameter independent of observation time. Put $g=E(f\mid X,Z)$ and let $G(X,Z)=K_{2d}(X,Z)/D_0(X)$, with $K$ the projected transfer powers and $D_0$ the spatial half weight. Vary **only** the first temporal coefficient of link $i$ in the forward arc in defining $\partial_i g$, at its ordinary value $\beta$. Differentiating the label likelihood gives exactly
$$
 p=D\log(1+\sigma t g),\qquad d_i=\sigma t\,\partial_i g/(1+\sigma t g).
$$
The sign has conditional probabilities $(1+\sigma t g)/2$ given the pins. Since $\operatorname{tr}\Delta_{ii}=\beta^{-1}\Delta_{S^3,i}\log(1+\sigma t g)+3d_i$, division by $t^2$ and $t\downarrow0$ give
$$
 \begin{split}
 U_i/t^2 &\longrightarrow \beta^{-1}E|\nabla_i g|^2,\\
 \mathcal C_I/t^2 &\longrightarrow
 E\sum_i\{(2/\beta)(\partial_i g)\Delta_{S^3,i}g+3(\partial_i g)^2\}.  \end{split}\tag{4}
$$
Here expectations on the right use the original $(X,Z)$ law. It has a smooth strictly positive density on a compact space.

Define $\Lambda_i$ on link harmonics of degree $l$ by multiplier $a_l'(\beta)/a_l(\beta)=l/\beta+O_\beta(1)$, by the series in §1. Then
$$
                 \partial_i g=G^{-1}\{\Lambda_i(Gg)-g\Lambda_i G\}.     \tag{5}
$$
Indeed $Gg$ and $G$ both have the exponential transform on that link after removing the first spatial half weight, with the same measures as the coefficient varies. Equation (5) is continuous from the second Sobolev norm in $X$ to second **probability** norm, integrated also over $Z$. Thus (4) can be tested by approximating a desired $g$.

The attainable $g$ are dense for this purpose among smooth separately gauge-invariant functions. In fact
$$
       K_{2d}(x,z) g(x,z)
        =\int K_d(x,y)f(y,z)K_d(y,z)\,dy .
$$
The last positive kernel can be divided out at fixed size. The range of $K_d$ on invariant smooth functions is dense in the invariant second Sobolev space. To see this, an invariant dual distribution annihilating the range has $K_d h=0$ by symmetry. One step smooths it. On invariant square-integrable functions the one-step map is injective since it is the spatial half weight, the product exponential convolution, then the half weight again, and every $a_l>0$. Hence $K_1h=0$ too. The same convolution is injective on distributions by the individual harmonic coefficients, so $h=0$. Gauge projection is harmless since all these operations preserve invariance. Approximate in the product space by finite sums in $x,z$ with smooth invariant coefficients, then divide by the positive kernels as indicated. No uniform bound on the required $\|f\|_\infty$ is used. Take the small label parameter **after** the approximation.

Use as target $g_n$ the degree-$n$ SU(2) character of the product around one spatial plaquette of $X$. On each of its four links it is a degree-$n$ sphere harmonic, including inverses, by orthogonality of quaternion multiplication and conjugation. Its Haar second norm is one. Write $\lambda_n=n(n+2)$. On a participating link
$$
            \partial_i g_n=(n/\beta)g_n+O_{L^2}(1)
$$
in the extended sense of (5). Indeed the second norm of $(-\Delta_{S^3,i}-\lambda_n)(Gg_n)$ is $O(n+1)$ by the product rule. Since $|\lambda_l-\lambda_n|\ge(n+2)|l-n|$, the error of replacing $\Lambda_i$ by $n/\beta$ there is bounded. Division by $G$ and the other term of (5) have the stated bounds. Off the four links (5) vanishes by commutation.

Consequently the second limit of (4) at this target is
$-8n\lambda_n E g_n^2/\beta^2+O_{\beta,s,d}(n^2)$, whereas the sum of the first limits is comparable to $n^2$ by equivalence with Haar. This is also a one-link loss with coefficient $-2$ in place of $-8$. Approximate for each $n$ and then take $t$ small enough to preserve at least half the diverging ratio. This proves (3) on the actual Wilson measure. Binary randomization can be extremely weak. The construction preserves neither a fixed information content nor the original full label. The divergence-square term can grow faster than the contact, so dropping it is a genuine loss.
