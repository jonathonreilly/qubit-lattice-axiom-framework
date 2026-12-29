# CM275. A larger mobility and the local price of conditioning

29 December 2026 UTC. Supplement to [MD275 (1)–(2)](motion275.md), with [finite tests](metric275.py). Use its ordinary isotropic pure SU(2) Wilson model and exact normalization throughout §1. No change in physical time. Same-family exploratory argument.

## 1. Enlarging the matrix without changing the time budget

Use $g_x,m_z,H_z,\pi_z,\Sigma_z,\alpha_z,p$ of MD275. Write $B_z=(I+\Sigma_z)^{-1}$. The matrix in the second estimate of MD275 (1) can be increased to
$$
 A_z=\theta_z B_z,\qquad
 \theta_z=\frac{\alpha_z\log(1/\alpha_z)}{1-\alpha_z},\qquad
 \theta_z=1\ \text{if }\alpha_z=1.                                      \tag{1}
$$
Indeed $\alpha_z\le\theta_z\le1$ by the logarithm inequalities. The Hilbert–Schmidt calculation there gives the pointwise cost in $B_z$ at most $(1-\alpha_z)/\alpha_z$. Multiplying by $\theta_z$ gives at most $-\log\alpha_z$, which integrates to at most $\Delta_j$ by MD275 (2). This larger coefficient preserves the same implications of MD275 and [LT275](tail275.md) with the corresponding evolved density. An upper on information for one variable coefficient has not been assumed to persist for the other.

A second choice uses the normalized posterior given the opposite display. At fixed $z$ set $U=\sqrt\beta X$, $\mu=E_{\pi_z}U$ and
$$
 d\pi_{zw}(x)=\frac{g_x(w)}{m_z(w)}d\pi_z(x),\qquad
 d_w=E_{\pi_{zw}}U-\mu,\qquad
 \Lambda(v)=\log E_{\pi_z}e^{v\cdot(U-\mu)} .
$$
Use the law $H_z(w)^2\,d\gamma(w)$ for $w$, denoting its average by $E_w$. Directly
$$
 E_w D(\pi_{zw}\Vert\pi_z)
 \le \log E_w E_{\pi_z}\left[\left(\frac{g_X(w)}{m_z(w)}\right)^2\right]
 =-\log\alpha_z .                                                     \tag{2}
$$
The inequality is Jensen under the joint $w,\pi_{zw}$ law. The equality uses $\|g_X\|_2=1$. Moreover $\nabla_z\log H_z(w)=d_w-E_w d_w$ by differentiation of the normalized mean. All derivatives here use bounded $U$ at each cutoff.

Let $S=E_w d_w^\top B_z d_w$. Take the largest $t_z\in[0,1]$ with
$$
                 E_w\Lambda(t_z B_z d_w)\le t_z S/2 .                \tag{3}
$$
This is measurable by convexity and continuity in the scalar and testing rationals. If $S=0$ take one. Otherwise $t_z>0$ by Taylor expansion at zero, since the first derivative vanishes and $U,d_w$ are bounded. Applying the entropy inequality with $v=t_z B_z d_w$ separately for each $w$ gives
$$
 -\log\alpha_z\ge t_z S-E_w\Lambda(t_z B_z d_w)\ge t_z S/2.
$$
Centering the score only reduces the second moment in $B_z$. Consequently one can use
$$
                 A_z=\max\{\theta_z,t_z/2\}\, B_z                     \tag{4}
$$
in the same bound as (1), since each choice costs at most the **same pointwise** $-\log\alpha_z$. No global bound on exponential moments in arbitrary directions is needed for this comparison. Though (4) need only be measurable, it is bounded above and uniformly positive at each fixed cutoff by (1) and the fixed-size bounds in MD275. Its form norm with the squared function norm added is equivalent to the ordinary first Sobolev norm under the smooth marginal at that size. Thus closure and the conservative Markov property used there still hold. The time and replication costs of MD275 apply with this choice per experiment.

## 2. Why the full covariance inverse cannot be justified pointwise by this argument

For a test of the general half-kernel argument take $k$ orthogonal row values $e_i$, counting measure and $K_i(z)$ proportional to $e^{\sqrt\beta z_i-\beta}$ under standard $k$-dimensional Gaussian probability. Take the same constant for every row, normalizing $KK^*$ to norm one. There is no gauge or Wilson spatial action. With $J$ the all-ones matrix,
$$
 R=KK^* = rI+(1-r)J/k,\qquad
 r=\frac{1-e^{-\beta}}{1+(k-1)e^{-\beta}} .
$$
Indeed before the common division the diagonal entries are one and the others $e^{-\beta}$. For a fixed even $j\ge8$ the diagonal of $R^{j-1}$ is constant. At $z=0$ the posterior is uniform. Put $a=r^{j-1}$. Then $f^2=(1+(k-1)a)/k$ and
$$
 \alpha_0=\frac1{1+(k-1)a},\quad
 \Sigma_0=\frac{\beta}{k}(I-J/k),\quad
 \|\nabla H_0\|_{{\rm HS},B_0}^2
         =(k-1)a\frac{\beta}{k+\beta}.                               \tag{5}
$$
Indeed $\langle g_i,g_l\rangle=(R^{j-1})_{il}/f^2$. On a direction $v$ orthogonal to constants the derivative of the mean is $\sqrt\beta\sum_i v_i g_i/k$, orthogonal to the mean by the constant row sum. Normalize by $\sqrt{\alpha_0}$ and sum over an orthonormal basis, multiplying by $k/(k+\beta)$. The constant direction contributes zero. This proves (5).

At $\beta=k^2$ the right side is asymptotic to $k$ whereas $-\log\alpha_0\sim\log k$. The order $\log k/k$ in (1) is therefore sharp for a universal scalar multiplier depending on $\alpha$ along these examples under this pointwise entropy budget. By continuity even a neighborhood violates any proposed fixed constant for the unscaled matrix when $k$ is large. The neighborhood can have very small marginal probability. This does **not** refute an integrated estimate or a stronger statement using the Wilson action.

**Decision.** Retain LT275 (1) with the identity matrix as the first test. For its longer time one may use (4). To remove all scalar multipliers seek a lower on (3)'s admissible $t_z$ where the derivative cost is large, or integrate that cost on the exceptional set under the actual marginal. MD275 already gives $e^{\Delta_j}-1$ in the unscaled matrix. The gain needed here concerns large decrements. Neither these comparisons nor the control settle the Wilson information upper, nontrivial total interacting match, vacuum or physical gap.
