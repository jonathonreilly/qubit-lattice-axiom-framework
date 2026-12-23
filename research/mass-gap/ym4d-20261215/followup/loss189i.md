# LS189i. The cost in total response of increasing the equal-energy window

23 December 2026 UTC. OpenAI Codex. Working proof on [SW189i](window189i.md) and [LW189i](linear189i.md). The energy differences and fields are the ones in those notes, with exactly the same short-period hypothesis. This examines the interval between their two extremal tests.

## 1. Sharp order with a loss constraint

For any limiting measure $\eta$ of SW §1 write
$$
                  m_*=\pi^2/192,\qquad d(\eta)=1-\eta(\mathbb R)/m_* .
$$
Thus $0\le d(\eta)\le1$ by SW (1). Fix **any** sequence of allowed sizes and couplings. Vary the fields and allow subsequential limits along that sequence. With absolute constants,
$$
 \boxed{\quad
 c h(h^2+D)\le\sup_{\eta:\ d(\eta)\le D}\eta([-h,h])
            \le C h(h^2+D),\qquad 0<h\le1,\quad 0\le D\le1 .
 \quad}                                                               \tag{1}
$$
In particular a loss of order $h^2$ in the total weight is the transition scale for this comparison. The loss is measured after the lattice limit. There is no uniform relative asymptotic at windows shrinking with the mesh.

## 2. Extracting the loss from the positive frequency formula

Use the approximate measures in LW (9), with their notation. Let
$$
    p_J=\prod_{j\in J}\operatorname{sech}(2\omega_j),
    \quad u_J=\sum_{j\in J} w_j,\qquad
    L_*=\int\sum_{a,J} p_J\|H_J^a(\xi)\|^2\,d\Lambda(\xi)
$$
where $J$ runs over all ordered lists, retaining repetitions and including the empty one. Their masses are exactly
$$
       m_{\rm part} L_*,\qquad
       m_{\rm part}=4\sum_{j:a_j=a} l_j^2\omega_j^2
                                      \operatorname{sech}(2\omega_j),       \tag{2}
$$
using any one colour on the right. Indeed each off-diagonal term in the squared sum has two distinct **slots** with odd integrands in their signed frequencies. The integrations are independent even when their mode labels agree. Each diagonal term gives (2) after permuting slots. On each fixed annulus the latter sum tends by radial integration to
$$
   2\int_{\rm annulus}(1-p_i^2/|p|_2^2)
                 {|p|_2\over\sinh(2|p|_2)}\,{d^3p\over(2\pi)^3}.
$$
Choose the meshes of LW §5 also to approximate this integral. Exhausting the annuli yields $m_*$. Thus along that approximation $1-L_*\to d(\eta)$, by convergence of masses. In particular
$$
 1-L_*=
 1-\Lambda(\mathbb R)+
 \int\sum_{a,J}(1-p_J)\|H_J^a(\xi)\|^2\,d\Lambda(\xi).                 \tag{3}
$$
Both terms are nonnegative. By the trace bound LW (8) at exponents $\pm1$,
$\int(\cosh\xi-1)d\Lambda\le1-\Lambda(\mathbb R)$.

Apply the weighted Cauchy estimate of LW §5, distinguishing slot zero as there. Keep its actual contribution $w_{j_0}$ to the numerator $w_{j_0}+u_J$. Given the other slots $J$ let $S$ be their signed frequency sum. On the event $|\xi+S+x_0|\le h$,
$$
     w_{j_0}\le C\big(h^2+\min(1,\xi^2)+\min(1,S^2)\big).
$$
LW (10) now costs $C(h+\delta)$ times this last bound plus $C(h+\delta)u_J$, where $\delta$ is mesh width. Integrating the other slots gives their product mass $p_J$ times an average over independent signs. The average of $\min(1,S^2)$ is at most $\min(1,\sum_{j\in J}\omega_j^2)\le u_J$. Since $p_J\le e^{-c u_J}$ we have $p_J u_J\le C(1-p_J)$. Sum against the squared coefficients. Equation (3) bounds the result by
$$
                    C(h+\delta)(h^2+1-L_*) .
$$
Pass to the limit on open intervals and use LW (1) for the endpoints. This proves the upper of (1), including $D=0$. The argument does not require an expansion of an individual Wilson multiplier in the limiting Gaussian field.

## 3. A matching family on the actual rows

Use $V$ from SW §5. Choose the broad direction $W$ in SW §2 with the **same** profile $g$ as for $V$, dilated by $L$ before sampling, and with its separate regularization tending to zero. For each fixed $D$ take
$$
             U=\sqrt{1-D}\,W+\sqrt D\,(W\times V).
$$
This is smooth, covariant and of norm at most one on every row. The adjoint group preserves the cross product and the two terms are perpendicular pointwise.

Take the lattice limit for fixed profile and regularization parameters. The Gaussian statistics for $V$ and $W$ together are independent of both linear predictions by the transverse parity in SW §5. As $L\to\infty$ the standardized broad statistic is also asymptotically independent of the undilated one. Indeed its normalized variance outside any ball about zero momentum tends to zero by the change of variables in SW §2. The undilated variance inside the ball tends to zero as the ball shrinks. Use Cauchy on the two regions at any pair of times. At the same time the two broad vectors, one at each endpoint in a common frame, become identical in second norm since $\rho_{g_L}(\tau)\to1$ by the same domination as at lag two. After removing the regularization their direction is a common independent uniform unit vector $w$. Thus in the limiting lag pairing the dot product has mean
$$
              (1-D)+\tfrac23 D\,E[\Phi_1(N_0)\cdot\Phi_1(N_\tau)]
$$
by $E ww^t=I/3$. Use SW (5)–(7) and the finite-dimensional convergence first, then take a slow diagonal on countably many transform arguments. The uniform exponential moments from SW §4 give a full limiting measure with density
$$
                     (1-D)f+\tfrac23 D F                               \tag{4}
$$
for $f,F$ of SW. Its loss is at most $D$ and at least $D/3$ since $\int F\le m_*$. The $f$ interval integral is bounded below by $c h^3$ on the stated range and the $F$ integral by $c h$ by continuity, positivity at zero and monotonicity of the integral. This proves the lower in (1).

This refinement uses the same inputs as LW. It cannot supply the fixed-coupling time exponent. Independent verification remains open, especially for the compression of the Hermite sum and the order of choices in (4).
