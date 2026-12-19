# RS80. Predicting the remote field after rotating an extensive list of links

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [MH80 §§3–4](holes80.md), [NS75 §1](noise75.md), [FD79 (2)](fold79.md), the local gauge symmetry and [two-slab][two] (708). Related score tests include [FL64](flow64.md) on a circle and [PR75](predict75.md) on a noisy plane. Independent checks pending.

## 1. Estimate in total squared angle

Keep the infinite stationary Wilson law and either experiment of MH80. Thus $X$ is a whole spatial plane, $Z$ is the remote exterior $Y_R$ or the full plane $X_j$ at distance $j\ge2$. Write $Q_X$ for the conditional probability of $Z$ given $X$. On any finite list $S$ of positive spatial links define $g_t X$ by left multiplying each entry $i$ by $\exp(t\theta_i)$ in unit quaternions. The imaginary quaternion vectors $\theta_i$ are **deterministic**. Keep the other entries unchanged. In the exterior experiment require both ends of each selected link in radius $R/8$, $R\ge64$. Set
$$
 u=\beta\sum_{i\in S}|\theta_i|^2,\qquad
 d=\begin{cases}
          \min(1,\beta/R) & (Y_R),\\
          \min(1,a(2j)-J_\eta(j),J_\eta(j-1)-J_\eta(j)) & (X_j).
    \end{cases}
$$
For any $p>2$ with an absolute $C$ we obtain
$$
 \boxed{\begin{split}
 E\left|\left.\partial_t\log\frac{dQ_{g_tX}}{dQ_X}(Z)
                              \right|_{t=0}\right|^2
      &\le C u\sqrt d,\\
 E_X\,\chi^2(Q_X\Vert Q_{g_1 X})+
 E_X\,\chi^2(Q_{g_1 X}\Vert Q_X)
      &\le C u\, e^{C p u}\,d^{1/2-1/p}.
 \end{split}}                                                     \tag{1}
$$
The convention is $\chi^2(P\Vert Q)=\int(dP/dQ-1)^2dQ$. No support size occurs in (1). The two predictions are evaluated at the same unaltered part of the plane. The means are in the original law, including in the second direction.

For example at fixed coupling one may rotate **every internal spatial link** of a cube of side comparable with $R$ inside the stated region through angles of order $R^{-3/2}$ simultaneously. The second bound then decays as any fixed power below $1/2$. Even $u=o(\log R)$ is allowed with a fixed power loss. For a nonzero fixed angle per link one pays an exponential in their number again. A direction adapted to the sampled gauge field is not covered by the estimate uniform over deterministic choices.

## 2. One link before summing the directions

For a single link $i$ of $S$ use the round gradient in the three left-multiplication directions. With $\ell_\pm$ the two half log weights of MH80 set $a_\pm=\nabla_i\ell_\pm$. Define
$$
          v_i^\pm= E(a_\pm\mid X,Z)-E(a_\pm\mid X).
$$
The score of $Q_X$ at $i$ is $v_i^++v_i^-$. Indeed the derivative of the finite conditional log density on the link is the posterior mean of the full incident derivative, by differentiating the finite Gibbs mixture. Subtract the formula without $Z$ by Bayes. The same calculation for several links will be used in §3.

We show
$$
                     E|v_i^\pm|^2\le C\beta\sqrt d .               \tag{2}
$$
Replace $H-1$ in MH80 by the centered test on a single shared link
$$
        H_i=\Delta_i(\ell_++\ell_-)+|a_++a_-|^2 .
$$
It is the Laplacian of the full conditional density divided by that density, with zero conditional mean in the reference. The two half Laplacians and two separate squares have their original expectations in the joined law. For the cross term, two independent forward copies conditioned on $X,Z$ give a gain of exactly $2 E|v_i^+|^2$ over the true law. Here the original two sides are independent and identically distributed after reversal given $X$. The trial expectation with a larger list is at least this gain by projection. For finite endpoint lists tending to the two planes, use convergence of the projected bounded vector as in MH80 §3.

By NS75 (2), the conditional log moment of the sum on $m$ separated links is at most $C m\beta^2\lambda^2$ for $|\lambda|\beta\le c$. Indeed the one-link conditional density is proportional to $\exp(h\cdot x)$ with $|h|\le6\beta$, and the active links share no plaquette. For trial divergence $K$ the entropy bound on their mean is therefore $C\beta(\sqrt{K/m}+K/m)$. Apply the one-layer averaging and packing of MH80 (7) with $m\ge cL^3$ and $K\le C\beta L^2$ for the exterior. For the two plane endpoints apply the two trials of FD79 (2) at the same positive packing density in the spatial limit. The reflected negative contribution has the same bound for $Y_R$ and vanishes for $X_j$. For clipping, the full score has second moment $O(\beta)$ by the one-link Gibbs integration by parts. Each $v_i^\pm$ is a difference of projections of this full score, since the opposite half receives no further information when conditioning on $X$ and just the specified open half of $Z$. This proves (2) also when the unclipped cost is large.

Write $v_i=v_i^++v_i^-$. For two different base vertices, $E[v_i v_k^t]=0$. A gauge at the first base rotates the left derivative by its adjoint action, leaves the other left derivative unchanged even if the other link ends there, and preserves the observation fields as sigma algebras and the Gibbs law. The adjoint rotation has zero Haar mean. This argument applies to the projected derivatives as well by equivariance of conditional expectation. Each base has only three outgoing spatial links. Sum the variances by base and use Cauchy within each base. This proves the first line of (1) for the directional score $S_\theta=\sum_i\theta_i\cdot v_i$. It is important here that the coefficients are fixed before sampling.

## 3. The price of a displaced starting law

Put $B=X_{S^c}$, $x=X_S$, and let $f(x)$ be the conditional Haar density given $B,Z$ and $h(x)$ the density given $B$. Both have positive smooth versions for fixed $S$ by the Gibbs rule. Conditional on $B$, $Q_X$ has density $f(x)/h(x)$ relative to the law of $Z$ given $B$. In particular a common dominating measure is available even when some remote readings are themselves in $B$.

For $l=f,h$, let $R_{l,t}=l(g_t x)/l(x)$. For $|t|\le1$ and every real $k$,
$$
            E R_{l,t}^k\le e^{C(|k|+k^2)u},
            \qquad E |S_\theta|^4\le C u^2 .                       \tag{3}
$$
For a full exterior of $S$ let $U$ be the incident log weight. Along $g_t$, $|U''|\le C u$ at **every** real $t$. Each face contributes at most $\beta$ times the squared sum of its participating angle lengths, and each link meets six faces. Consequently
$$
       k[U(g_t x)-U(x)]\le U(g_{kt}x)-U(x)+C(|k|+k^2)u .
$$
Integrate the exponential against the conditional law, using Haar invariance. The coarser ratios are conditional means of this full ratio given $X,Z$ or $X$, as in MH80 §2. Apply Jensen for $k\ge1$ and $k\le0$, and concavity with mean one for $0<k<1$. Likewise $k U'(0)\le U(g_k x)-U(x)+C k^2 u$. This gives an exponential moment at most $e^{C k^2 u}$ for the derivative and each conditional projection, hence a fourth moment $O(u^2)$ for their difference. All projections condition down from the genuine exterior of $S$, since $Z$ reads no selected link.

## 4. Follow the whole rotation

At the true $(X,Z)$ write $L=\log(R_{f,1}/R_{h,1})$. By integrating the derivative, $L^2\le\int_0^1 |S_\theta(g_t X,Z)|^2dt$. The first chi-squared divergence averaged in (1) is $E(e^{-L}+e^L-2)$, using $E e^L=1$. The second is $E(e^L-1)^2$. Their sum is at most
$$
               C\int_0^1 E[(e^{2L}+e^{-2L})
                              |S_\theta(g_t X,Z)|^2]\,dt .
$$
In this expectation change variables to the input $g_t X$ and rename it $X$. The new density factor is $R_{f,-t}$ since the joint law holds $B,Z$ fixed. The changed $e^L$ is
$$
         \frac{R_{f,1-t} R_{h,-t}}{R_{f,-t}R_{h,1-t}} .
$$
By (3) and Hölder the full positive multiplier has $L^p$ norm at most $C e^{C p u}$, uniformly over $t$. For $p'=p/(p-1)$, interpolation gives
$$
  \||S_\theta|^2\|_{p'}
       \le (E|S_\theta|^2)^{1-2/p}
                        (E|S_\theta|^4)^{1/p}
       \le C u\,d^{1/2-1/p}.
$$
Apply Hölder once more. This proves (1). The comparison controls how much the whole remote prediction changes under a finite total squared rotation. Drawing a fresh typical cube conditional on its exterior might require motion on a much larger scale, and the proof does not permit selecting the direction from the posterior. It gives no exponential upper on the pressure.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
