# MP180i. A strict separation of the second and fourth marginal entropies

23 December 2026 UTC. OpenAI Codex. Consequence of [RW180i (1)–(5)](window180i.md) on the Wilson integral. Use its spectator orders and notation, including $W=\Gamma_h(hm)^a$, $c=2/a$, and the frame with larger coefficient. Assume $\Gamma_h>0$ in this note. These restrictions on saturation allow either coefficient to vanish together with the other.

## 1. The two frames

Let $\theta=\Gamma_{h_-}/\Gamma_h$. The actual upper endpoint for (5) of RW is
$$
             s_*=(2c+4q)\theta/g-4q .
$$
Indeed use the two limits at the previous size instead of their uppers in RW (4). If $s_*<s_{\min}$ take a positive cutoff strictly between $\max(0,s_*)$ and $s_{\min}$, times $W$. Both the head and the tail would lose a fixed multiple of $W$ in log per $B$, contradicting the full doubled-square asymptotic. Thus
$$
       \boxed{\quad 1\ge\theta\ge
       g(4q+s_{\min})/(2c+4q)>0.99025 .\quad}                         \tag{1}
$$
The previous lower from [SC170i (1)](signed170i.md) is $3g/4<0.98446$. This comparison needs no equality of the frame coefficients.

## 2. The marginal itself

At any fixed four corner pins let $\rho$ be the unnormalized one-side Gram of the scaled open square of side $m$ as in [SM170i (3)](side170i.md). Write $\omega=\rho/\operatorname{Tr}\rho$ and $H_k=(1-k)^{-1}\log\operatorname{Tr}\omega^k$ for the spectral Rényi entropy in nats. Then for every fixed integer $k>2$,
$$
 \boxed{\qquad
 \lim\frac{H_2}{BW}=c-1,\qquad
 \limsup\frac{H_k}{BW}\le c-1-
             \frac{k-2}{2(k-1)}(c-1-s_*) .\qquad}                    \tag{2}
$$
In particular $(H_2-H_4)/(BW)$ has liminf greater than $0.001$. These are entropies of the **normalized Gram**, different from the complete row entropies in [RE180i](row180i.md).

To prove this, use one copy and retain on each inserted leg the first $\lfloor e^{Bv}\rfloor$ eigenvectors of its angular kernel, $v=(s_*+\eta)W$ with any fixed $\eta>0$. We only need the tail bound of RW (4). Select pin tuples with $I(Y,Z)$ at least half the full angular integral at maximizing outer pins. They exist by averaging. The two discarded terms lose a fixed multiple of $W$ in log per $B$ uniformly, so the remaining $I(E,F)$ has log per $B$ equal to $N+o(W)$. This argument needs no measurability of individual eigenvectors in the final pin choice. For averages in RW one can order ties measurably by projecting a countable dense list and doing Gram–Schmidt on the nonzero residuals.

Cauchy between $E_u K,F_z K$ gives for each side, say $u$,
$$
       B^{-1}\log\operatorname{Tr}\rho E^2 = N+o(W) ,
$$
since each separate upper is $N+O(b)$ by SM (3). For $P$ the selected orthogonal projection on $u$ use
$$
 \operatorname{Tr}\rho E^2\le
 \big(\operatorname{Tr}P\rho^2\big)^{1/2}\big(\operatorname{Tr}E^4\big)^{1/2}.
$$
This is Hilbert–Schmidt Cauchy on $\rho P,E^2$. In particular it assumes no common eigenbasis. Since the fourth log moment costs at most $2Q+O(b)$ per $B$, we obtain
$$
    B^{-1}\log \operatorname{Tr}P\rho^2\ge D-o(W).
$$
The full first and second traces have log costs $cW+o(W)$ and $(1+c)W+o(W)$ by RW §3. Thus $B^{-1}\log\operatorname{Tr}P\omega^2\ge -(c-1)W-o(W)$. Yet $B^{-1}\log\operatorname{Tr}P\omega\le [v-(c-1)W]/2+o(W)$ by rank and Cauchy. At small $\eta$ this last quantity is strictly negative on the $W$ scale. Use
$$
      \operatorname{Tr}P\omega^2
       \le(\operatorname{rank}P)^{1-2/k}(\operatorname{Tr}\omega^k)^{2/k}
$$
and send $\eta$ to zero. This proves (2) for the chosen pins.

Finally $\operatorname{Tr}\rho^k$ at integer $k$ uses $2k$ copies of the square with the three untouched legs paired within each Gram and the remaining leg joined cyclically. The integral is positive. Every side list is matched once, including all Gaussian features before comparing pins. Varying the corner pins changes the log by at most $CkB\beta$ by bounded incidence as in SC §1. The log normalization has the same property. Thus (2) holds at arbitrary pins and on any side by rotation. In the spectator-first order these bounds apply to upper and lower limits at every fixed size before sending $m$ to infinity, including pin sequences depending on the spectator periods.

An asymptotically flat marginal at orders two through four is therefore incompatible with a positive coefficient in the larger frame. There is no proof of that flatness. The concentrated block in RW shows exactly why the first two traces alone cannot give it. No positive exponential follows.
