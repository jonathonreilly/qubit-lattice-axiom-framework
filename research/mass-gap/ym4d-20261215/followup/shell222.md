# CT222a. The massless shell at every admitted cyclic tilt

27 December 2026 UTC. Working supplement to [CT222 §5](cycle222.md). Here $A=A_K(\theta)$ with Perron-normalized transfer. [Finite checks](shell222.py) only.

In the independent real oscillator control on the spatial frequency grid, omit the zero oscillator. For one mode let $\rho=e^{-\omega}$, $v_j=1-\rho^{2j}$ and write $P^j$ for its stationary unit-variance autoregression. Work at $u\ge2$, $b=u+1$, $N$ a multiple of $b$, $N\ge2b$. Take $0<\theta\le1/b$. On the shell $c_0/u\le\omega\le C_0/u$ for fixed positive endpoints the cyclic integral $A$ satisfies
$$
              -\log A/(\theta N)\ge c/u .
$$
This tests the entire admissible tilt range.

Write $Q$ for the original periodic precision with quadratic form
$\sum_t(x_{t+1}-\rho x_t)^2/v_1$, let $e_i$ be coordinate vectors modulo $N$, and set $d_{t,j}=e_{t+j}-\rho^j e_t$. The normalized residue density multiplying the path by $\prod_{t\equiv r\bmod b}P^b(x_t,x_{t+b})/P^u(x_{t+1},x_{t+b})$ has precision
$$
 Q_r=Q+\sum_{t\equiv r}\big[
 d_{t,b}d_{t,b}^*/v_b -d_{t+1,u}d_{t+1,u}^*/v_u\big].
$$
It integrates to one by the disjoint bridge argument, so it is positive definite. Weighted Cauchy on the $b$ consecutive increments gives $Q_r\preceq 2Q$. Use the matrix list $Q$ with weight $1-b\theta$ and $Q_r$ with weights $\theta$. The integral of the weighted geometric mean is $A$, hence $-\log A$ is half the Jensen difference of $-\log\det$. Conjugate all precisions by $Q^{-1/2}$. On matrices between zero and $2I$ the second derivative of $-\log\det$ along $H$ is at least $\|H\|_F^2/4$ by diagonalization. Thus $-\log A$ is at least $1/32$ times the mean squared Frobenius distance of two independent draws of conjugated precisions.

For any residue $r$, take $Q_s=Q$ or any other residue except $r,r+1$ modulo $b$. Then for $t\equiv r$,
$$
 (Q_r-Q_s)e_{t+1}=\rho^u d_{t+1,u}/v_u,\qquad
 d_{t+1,u}^*Q^{-1}d_{t+1,u}=v_u .
$$
The second identity follows immediately from the circular covariance $(\rho^j+\rho^{N-j})/(1-\rho^N)$ at distance $j$, obtained by summing images of $\rho^{|j|}$ or multiplying by $Q$. Since $\|Q\|\le(1+\rho)^2/v_1\le Cu$, the squared Frobenius distance is at least
$$
 \frac{\|Q^{-1/2}(Q_r-Q_s)\|_F^2}{\|Q\|}
 \ge\frac{N}{b}\frac{\rho^{2u}}{v_u\|Q\|}\ge cN/(bu).
$$
These ordered pairs have weight $b\theta(1-2\theta)\ge b\theta/3$. This proves the claim. Multiplication across at least $cV/u^3$ real shell modes gives $-\log A_{\rm all}/(\theta NV)\ge c/u^4$, because every other mode has integral at most one. This remains true for the exact trace-root prescription, which only increases the cost. No interchange of the spatial limit and lag limit is required.
