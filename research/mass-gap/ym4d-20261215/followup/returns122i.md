# FR122i. Signed exponential moments under the Wilson conditional square

21 December 2026 UTC. Working argument using [WS122i](spectrum122i.md), [MP122i](path122i.md) and [BE80 (1)](boundary80.md). Independent verification pending. The estimates concern the **actual normalized square** of [SQ81](square81.md), including rare outcomes. No substitution of a typical log inside an exponential.

## 1. Two experiments and the estimate

Use WS122i §1, including $q_b,p_b,\tau_b,U_b,Z_b,P,G_m$, the same fixed positive coupling, one initial exterior $b$ and the two finite cubes. For $j\ge1$ define
$$
 \begin{split}
 i_b&=\log[q_b/(p_b\tau_b)],\qquad S_b=U_b^2/Z_b,\\
 D_m(x)&=P^m(x,x),\quad \nu_m=e^{-G_m}D_m,\qquad
 B_b(x)=\log[D_{2j}(x)/p_b(x)],\\
 F_t(j)&=\log E_{q_b} e^{t i_b},\qquad
 R_t(j)=\log\int p_b(x)^{1-t}D_{2j}(x)^t\,dx .
 \end{split}                                                     \tag{1}
$$
In particular $F_1=\log Z_b$, $R_1=G_{2j}$. Fix any $T\ge2$. The comparison for $1/2\le t\le T$ is between
$$
 \log E_{S_b} e^{(t-1)i_b}=F_t-F_1,\qquad
 \log E_{\nu_{2j}} e^{(t-1)B_b}=R_t-R_1 .                         \tag{2}
$$
The second expectation draws one ordinary thermal row, with $b$ fixed separately. All logs are natural.

Choose $a>0$. Off one set of starting exteriors of $\mu$-probability at most $L e^{-aV}$, use
$$
 d(j)=C_{\beta,a}V\sqrt{(j/L)\log(eL/j)}
$$
for $1\le j\le L$. For all such $j$ and all integers $n\ge2$,
$$
 \boxed{\begin{array}{ll}
 R_t(nj)-C_T[\,n d(j)+\beta V/(n-1)\,]\ \le F_t(j)
                 \le R_t(j)+C_Td(j),&1/2\le t\le1,\\[2pt]
 R_t(j)-C_T d(j)\ \le F_t(j)
                 \le R_t(\lfloor j/2\rfloor)+C_T d(j),&1\le t\le T,\ j\ge2 .
 \end{array}}                                                    \tag{3}
$$
In the upper second line one may use $D_j$ directly in (1) instead of $D_{2\lfloor j/2\rfloor}$. The integer $nj$ can exceed $L$. The comparison to BE80 is made only at $j$.

For a simultaneous version let $M=\lfloor\frac12\log_2 L\rfloor\ge2$, $j_l=2^l$, $1\le l\le M$. Then on the same set
$$
 \boxed{\displaystyle
 \frac1M\sum_{l=1}^M\sup_{-1/2\le z\le T-1}
  \frac1V\left|\log E_{S_b} e^{z i_b}
                -\log E_{\nu_{2j_l}} e^{z B_b}\right|_{j=j_l}
 \le C_{\beta,a,T}\sqrt{\frac{\log(eM)}{M}} .}                    \tag{4}
$$
Here the subscript substitutes the lag throughout. The same bound holds including the whole final plane on the left in the definition of $i_b,S_b$, keeping the right unchanged. Thus simultaneous agreement to fixed tolerance holds except for a vanishing fraction of this list of lags. The restriction to the first half of the logarithmic range is convenient. Any fixed fraction strictly below one works with a changed constant.

## 2. Proof of the finite bounds

Take the intersection of the BE80 events for $j\le L$. With $A=P^j$ on the cube Haar space we have
$$
 e^{-d(j)} A\le U_b\le e^{d(j)} A,\qquad
 |\log(\tau_b/p_b)|\le d(j).
$$
The inequalities on kernels are pointwise. The lower-bound argument concerns many successive draws, all at this **one** lag.

Write $k=q_b/(p_b\tau_b)$ as a kernel with its two marginal probabilities as references. Conditional Jensen on the second coordinate with measure $k(x,y)\tau_b(y)dy$ gives
$$
 e^{F_t(j)} \le
 \int p_b(x)^{1-t}\left(\int U_b(x,y)^2dy\right)^t dx
 \le e^{2t d(j)+R_t(j)}\qquad(0<t\le1).
$$
Both signs reverse for $t\ge1$, using $-2t d(j)$ on the right for the lower bound.

For the other direction at $t\le1$, alternate the true conditional draws from $k$ and its transpose $n$ times, starting with $p_b$. These auxiliary paths need not have the physical time law. Marginals alternate exactly, so every step has the same $M_t=e^{F_t(j)}$ of MP122i. The first and last log density ratios are bounded in absolute value by $C\beta V$ by the Wilson finite Gibbs rule. Indeed each fixed spatial row cube given all other links has log density oscillation bounded by twice $\beta$ times the number of incident plaquettes. Marginalizing over unwanted links preserves those density bounds.

Pass the path kernel from its endpoint probability spaces to Haar by multiplying by the square roots of the endpoint densities. Integration over shared marginals gives precisely $U_b U_b^* U_b\cdots$ with $n$ factors, including the correct last marginal for odd $n$. This kernel is bounded below by $e^{-n d(j)}P^{nj}$ since all integrations are positive. Thus $T_{t,1}$ for the path endpoints is at least $e^{-2nt d(j)+R_t(nj)}$. Apply MP122i (1) to prove the first line. The cost in the initial contrast is divided by $n-1$. Taking it on every join would give no estimate in the spatial limit.

For $t\ge1$ the integral for $e^{F_t}$ is
$$
 \iint U_b(x,y)^{1+t}
     [p_b(x)\tau_b(y)]^{(1-t)/2}dx\,dy .
$$
Replace $U_b$ by $A$ and $\tau_b$ by $p_b$ at log cost $C_Td(j)$. Positive semidefiniteness gives $A(x,y)\le\sqrt{D_j(x)D_j(y)}$. Use it on the power $t-1$ only. Cauchy on the two equal marginals of $A^2 dx\,dy$ now bounds the remaining expression by
$$
 \int D_{2j}(x)[D_j(x)/p_b(x)]^{t-1}dx
       \le \int D_j(x)^t p_b(x)^{1-t}dx .
$$
Here $A^2 dx\,dy$ denotes the entrywise square. The diagonal $D_m$ decreases with $m\ge2$ by the positive contraction property, proving (3). For the expanded experiment the extra log likelihood has magnitude at most $4jB$ by WS122i §2. Integrating its exponential under the expanded true law changes $F_t$ by at most $4tjB$, absorbed by $C_Td(j)$ after increasing the constant.

## 3. Loss summed over the time scales

For all $m\ge2$, $|\log D_m|\le C\beta V$. Indeed the normalized one-step kernel is between $e^{\pm C\beta V}$ by its finite action and the norm comparison with the constant test. The normalized positive unit Perron vector has the same bounds with an enlarged constant by its equation and normalization. Its square bounds the diagonal below, and $D_2$ bounds it above. Thus $R_t(j)$ is decreasing in $j$, has magnitude at most $C_T\beta V$ and is Lipschitz in $t$ with constant $C\beta V$ by (1) and the Gibbs bounds. The same magnitude and Lipschitz estimates hold for $F_t$ by the bound on $\log k$.

Take $n=M$ in (3). For fixed $t\le1$ use monotonicity and telescope the nonnegative differences $R_t(j_l)-R_t(2^{\lceil\log_2 M\rceil}j_l)$. Their sum is at most $C_T\beta V\lceil\log_2 M\rceil$. Above one the reverse differences telescope with a single shift. Moreover $M d(j_M)/V\le C_{\beta,a} M L^{-1/4}\sqrt{\log(eL)}$. After averaging and dividing by $V$, (2) has discrepancy at most $C_{\beta,a,T}\log(eM)/M$ for every fixed tilt. Use a grid of $\lceil\sqrt{M/\log(eM)}\rceil$ equal subintervals on the tilt interval. Bound the maximum by the sum at the grid points and use the Lipschitz estimates between them. This proves (4). Averaging over all exteriors also works by the uniform log bounds on the exceptional set.

## 4. Order of limits and the unknown value

At fixed $j$ take upper spatial limits of $V^{-1}E_\mu F_t(j)$ and $V^{-1}E_\mu R_t(j)$, or lower limits for both. Then send $j\to\infty$. The resulting two values agree for each $1/2\le t<\infty$. Indeed the corresponding limit for $R_t$ exists in the lag by monotonicity. In (3) fix $n$ until after the lag limit and then send $n$ to infinity. The order-one subtraction in (2) has the common iterated limit $s_*$ by WS122i and RA81. This statement does not assert equality of the upper and lower spatial limits. The same squeeze holds almost surely for exterior restrictions of one field along the cubes by summability of the exceptions.

In particular at $t=1/2$ the one-row expression is
$$
 R_{1/2}(j)=G_{2j}/2+
       \log\int\sqrt{p_b(x)\nu_{2j}(x)}\,dx .
$$
At $t=2$ it is $2G_{2j}+\log\int \nu_{2j}^2/p_b$. Thus the missing absolute measurement includes the cost of sampling a **thermal row under the initial conditional density**, even at a typical exterior. Agreement of means of logs, or a typical small score, would not give (4). In the other direction (4) does not bound that cost, force it to vanish, or equate individual tail probabilities at a nondifferentiable generating function.

The comparison preserves a common constant at $t=1$. The positive-rate example in SQ81 §3 and the rare-index example of MP122i §2 are separate warnings about extrapolation. Neither example supplies Wilson fields. The physical rate of [FR62 (7)](force62.md), the matching and the vacuum tests stay open.
