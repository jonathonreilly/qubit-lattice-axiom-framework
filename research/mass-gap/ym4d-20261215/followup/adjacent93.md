# AJ93. A nonvanishing cost already between the two incident steps

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument after [NP93](period93.md) b84762e27 and [OS93](strip93.md). Independent verification open.

On their finite ordinary Wilson torus fix $\beta>0$. Heat **only** row $X$ to $U$ at duration $t$. Take $A_1,C_1$ to be the spatial rows at times $1,-1$, respectively, each with the intervening temporal links. Neither includes $X$. Use the clean opposite pair $J=(X,Z)$ only to define
$$
 \sigma=N^{-1}E\operatorname{tr}\big(\operatorname{Cov}(a\mid J)^2\big)
$$
for the half force at $X$ on one arm, as in OS93. For $0<t\le1$ and $d\ge t^{-4}$,
$$
 \boxed{\quad
 \left|\frac{I(A_1;C_1\mid U)}{Nt^2}-2\sigma\right|
                       \le C_\beta\rho(1/t),\qquad
             0<c_\beta\le\sigma\le C_\beta .
 \quad}                                                           \tag{1}
$$
Here $\rho$ is NP93's error function. In particular the relative entropy per link of making the two incident steps independent given this one display, using their true conditional marginals and taking divergence **from** the true triple, cannot go to zero at sufficiently small fixed positive duration as the period grows. This is a local contribution even if remote information should vanish.

## 1. Match the bounds on the two strips

Take the stage and $g,v,k,M$ of NP93 §3 at $t$, so $k\le t^{-4/10000}$ and $\mathcal E=e+M^{30}t^{1/4}\le C_\beta\rho(1/t)$ with $M$ the $B$ in OS93. It suffices to take small $t$. For larger $t$ the first-step information per link is bounded by $C_\beta$ since the density of either step conditional on the complement including $X$ and the display is bounded by $e^{C_\beta N}$ against product Haar, by the number of incident plaquettes.

For $z(t)$ in OS93 one also has
$$
                 z(t)\ge 2t(\|Dm\|^2-C_\beta\mathcal E).         \tag{2}
$$
Indeed $z(t)\ge\|m-E[m\mid U,Z]\|^2$. The latter square is twice the integral of the squared displayed derivative of that predictor from zero to $t$ by the heat quotient identity. Test against $Dv$ at the display as in OS93 §4 with $m'=m$. The cross term differs from $(Dm,Dv)$ by $C_\beta M^5\sqrt t$ at most by integration by parts, bounded components, (1) of OS93 and displacement. The displayed score at fixed $Z$ is twice the displayed prediction of $m$, and there is no additional label covariance. The test square changes by at most the same error. Use $\|Dm-Dv\|^2\le C_\beta e$ for (2).

Thus $z_a\ge 2t\sigma-C_\beta t\mathcal E$ in OS93 (7). Subtract its §3 lower bound on $D(R_*\Vert Q)$ from (4) there to get
$$
 I_P(A;C\mid U)/N\le
        2t^2\sigma+C_\beta(t^2\mathcal E+k/d).
$$
The reverse estimate is OS93 (6). Here $A,C$ are the two finite strips ending at depth $k$. The cost $k/(dt^2)$ fits $C_\beta\rho(1/t)$.

## 2. Remove the strips beyond one step

Heat $Q$ itself to $Q_t$ with the same channel. By (3) of OS93 and data processing, $D(P\Vert Q_t)\le C_\beta Nk/d$. Under $Q_t$, given $U,A_1,C_1$, the two continuations are independent with each continuation using only its own first step. This follows by factoring the two outward nearest-neighbor products before integrating the hidden central link row. Thus
$$
 0\le I_P(A;C\mid U)-I_P(A_1;C_1\mid U)
                  \le D(P\Vert Q_t).
$$
For the last inequality expand by the chain rule. With remainders $A',C'$ the difference is the sum of $I_P(A';C_1\mid U,A_1)$, $I_P(C';A_1\mid U,C_1)$ and $I_P(A';C'\mid U,A_1,C_1)$. Those are precisely the projection costs in approximating the conditional remainder distribution by a product of one-side conditional laws, and the particular $Q_t$ adds nonnegative marginal divergences. No independence has been imposed on the true continuation.

Finally each component of the temporal force at one link, with the pin and both adjacent temporal transports to the endpoints of that link fixed, is $\beta$ times a unit real coordinate of the neighboring spatial link. Condition on everything except that spatial link. Its Wilson conditional density is bounded below by $e^{-12\beta}$ relative to Haar. Every such coordinate has Haar variance $1/4$, so minimizing the squared distance to a constant bounds the conditional variance below by $\beta^2 e^{-12\beta}/4$. Removing the extra conditioning preserves this lower bound on the diagonal of $\operatorname{Cov}(a\mid J)$. Squaring the diagonal terms proves the claimed positive lower. The upper follows from [QP93 (2)](quaternion93.md). This proves (1).

Consequently an iteration which restarts the clean comparison under the displayed variable and deletes all new dependence would miss a term of order $Nt^2$. Bounding the part visible to two **remote** labels is a separate problem. This lower bound does not refute the mass gap.
