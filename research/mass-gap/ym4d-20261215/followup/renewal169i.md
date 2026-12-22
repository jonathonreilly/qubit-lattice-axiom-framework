# RN169i. A stronger heat power, a limit, and the two costs on the signed square

22 December 2026 UTC. OpenAI Codex. Working argument on [AT169i (1)](transport169i.md), [PS167i (3)](projection167i.md) and [AT168i (1)](angular168i.md). We use the averaging idea of [RL166i §§2–3](limit166i.md) with a different probability law. The rounding, boundedness and saturation arguments below use only the new inequalities. No thermal asymptotic is needed at fixed coupling.

## 1. Main bounds

Let $a$ solve $(7a-2)2^a=8a$ in $(0.8152037,0.8152038)$ and $p=1-a$. The equivalent equation $2/(7a)+(8/7)2^{-a}=1$ is strictly decreasing on the left and the endpoint signs are enclosed in [the arithmetic check](checks169i/scale.py). For $b=\log(1+\beta)$ and every $\beta>0$,
$$
 \boxed{\begin{gathered}
     0\le A_h(n)\le C b n^{-p}\quad(n\ge4),\qquad
     0.1847962<p<0.1847963,\\
     \lim_{m\to\infty}m^p A_h(2m)=\gamma_h\in[0,Cb].
 \end{gathered}}                                                     \tag{1}
$$
The upper is uniform in the two spectator lengths at least four. The limit is at fixed spectator sizes, or **after** taking both to infinity first, with its own coefficient. In the latter order $A_1(n)=a_\beta(n)$ is the full normalized Wilson log heat per spatial site. The coefficient at the previous [ES168i (3)–(4)](split168i.md) exponent is thus zero. The coefficient in (1) might itself vanish.

For even $s,n\ge4$ the full log heat on the periodic spatial cube of side $s$, divided by $s^3$, is at most $Cb\min(s,n)^{-p}$. With the **additional** short-period inputs of [IH168i §5](heat168i.md) the same reasoning there gives, for every $\eta>0$,
$$
     a_\beta(n)\le C_\eta[n^{-3}+(1+\beta)^{-3a/2+\eta}n^{-p}].         \tag{2}
$$
In particular (2) has no inference of an exponential at logarithmic bare running. The true integrated force of [FR62 (7)](force62.md) at even $n$ on $[0,\alpha n]$, $\alpha>0$, has spatial limsup at most $2a_\beta(n)/(3\alpha n)$ by FR (1). A massless law proportional to $n^{-3}$ still passes (1)–(2).

## 2. The averaging law, with rounding

Use $P_m,Q_m,D_m$ from AT169i in one frame. For (1) take $K=1$, $b'=b$. To cover (2) simultaneously, allow a later start $K\ge1$, $b'\ge b$, imposing [IH (3)](heat168i.md) and the plateau $A_h(n)\le Cb'/K$ for $n\ge\max(4,K)$ in both frames. Then
$$
 P_m\le2\sum_{k=4}^m A_h(2k)+Cb,\qquad
 D_m\le Cb'(1+m/K).
$$
The first is PS (3), the second uses the linear preliminary bound of IH §2 (or DC §4 when $K=1$). AT169i gives
$$
     7m A_h(2m)\le D_m+Cb,\qquad
              D_{2m}\le P_{2m}+\lambda D_m+Cb,\quad \lambda=8/7.       \tag{3}
$$
Define the decreasing function
$F(z)=K A_h(2\max(4,\lceil K\rceil,\lfloor Kz\rfloor))$ for $z>0$.
Thus $0\le F\le Cb'$ and $P_m\le2\int_0^{m/K}F(v)\,dv+Cb'$ by the short sum and monotonicity. For large $z$ take $r=\lfloor(\log_2 z)/2\rfloor$, $m'=2^r\lfloor Kz/2^r\rfloor$. Then
$$
 7zF(z)\le D_{m'}+O(b'\sqrt z)
 \le \sum_{j=0}^{r-1}\lambda^j P_{m'/2^j}
                         +O(b' z^\sigma),\qquad
             \sigma=(1+\log_2\lambda)/2<0.6 .
$$
In the first comparison shorten the period and use $Kz-m'<2^r$ with the plateau. The second retains the initial cost at $m'/2^r$ and sums the allowances. Majorize the rectangles by integrals, increasing the endpoints to $z/2^j$, and extend the nonnegative integrals to all $j$. This yields
$$
 F(z)\le \int_0^1 F(vz)\,d\nu(v)+Cb'z^{\sigma-1},\qquad
 d\nu(v)=\frac27\sum_{j\ge0}\lambda^j{\bf1}_{0<v\le2^{-j}}\,dv .       \tag{4}
$$
This proof never shortens a corner trace by monotonicity. Only $A_h$ is shortened.

## 3. Endpoint power and convergence

The image of $v^{-p}d\nu(v)$ by $v\mapsto-\log v$ is a probability $\mu$, since its mass is
$2/[7a(1-\lambda2^{-a})]=1$. It is the law of the sum of an exponential variable of rate $a$ and an independent nonnegative geometric variable times $\log 2$, with successive mass ratio $\lambda2^{-a}$. Its mean $M$ is finite and positive. Set
$$
 G(t)=e^{pt}F(e^t),\qquad E=G-\mu*G,\qquad
 (\mu*G)(t)=\int G(t-u)\,d\mu(u).
$$
By (4) and the crude bound at $-\infty$, $\int E_+\le C b'$ since $a>\sigma$. At every finite $T$, integration and translation give
$$
       0\le\int_{-\infty}^T E(t)\,dt
                 =\int d\mu(u)\int_{T-u}^T G(t)\,dt\le Cb'.           \tag{5}
$$
All terms on the truncated half-line are integrable by $G(t)\le Cb'e^{pt}$. In particular $\|E\|_1\le Cb'$. On $[T-1,T]$ monotonicity gives $G(t)\ge e^{-p}G(T)$ and $\mu[1,\infty)>0$. Thus (5) gives $G\le Cb'$ without a prior bound at the endpoint power.

For completeness average $G$ on $[t,t+\delta]$, obtaining $G_\delta$ for fixed $\delta>0$. For every fixed integer $j\ge1$,
$G_\delta-\mu^{*j}*G_\delta\to0$ at $+\infty$ by iterating the identity for $E$, since its local mean is bounded and tends to zero. The first-norm distance from $\mu^{*j}$ to its translate by fixed $h$ tends to zero. Its gamma summand has shape $j$, rate $a$, and the integral of the absolute derivative of that density for $j\ge2$ is twice its maximum, $O(j^{-1/2})$ by Stirling. Convolution with the geometric sum cannot increase the distance. Letting $j$ grow after taking the limsup shows $G_\delta(t+h)-G_\delta(t)\to0$. Average (5) in $T$ over $[t,t+\delta]$. By dominated convergence with the finite first moment, its middle term differs from $M G_\delta(t)$ by $o(1)$. Hence $G_\delta(t)\to\int E/M$. Squeezing between $e^{-p\delta}G_\delta(t)$ and $e^{p\delta}G_\delta(t-\delta)$ and sending $\delta$ to zero proves convergence of $G$.

This proves (1) at even periods and gives $A_h(n)\le Cb' K^{p-1}n^{-p}$ for $n\ge\max(4,K)$, using the plateau near the start. Interpolate odd periods by monotonicity. Spatial-first limits of the axial pressures are as in [HP162i §5](powers162i.md). For the tilted ones use positive transfer in the unchanged spectator axes on each fixed tilted torus as in [SV168i §5](signed168i.md), then PS §1. Equivalently every length limit of log partition per site is an infimum by positive transfer, so the successive infima commute. For auxiliary costs take simultaneous pointwise subsequences over integer sides using the finite fixed-size bounds of DC and PS. Thus (3)–(5) pass before the late limit. There is no claim of uniform convergence of the coefficient under a joint limit. The cube bound follows by the four-square or four-rectangle Cauchy estimate in [DP167i §3](power167i.md), followed by PS (3) and summing (1). For (2) take $K=\lfloor\beta^{1/2-e}\rfloor^3$, $0<e<1/12$, $b'=b\log(2K)$ at large coupling under the additional short-period hypotheses in IH §5. The same power summation there applies since $0<p<1$, taking $3e a<\eta$.

## 4. The two costs on the signed square

Take $K=1$. Suppress the spectator dependence or use a simultaneous spatial-first cluster as above. Let $H_m=m A_h(2m)$, and abbreviate $\gamma_h=\gamma$. On each sequence $m=d\,2^l$, fixed integer $d\ge4$, the limiting costs are
$$
 m^{-a}H_m\to\gamma,\quad
 m^{-a}D_m\to7\gamma,\quad
 m^{-a}P_m\to2\gamma/a,\quad
 m^{-a}Q_m\to4\,2^{-a}\gamma.                                        \tag{6}
$$
Indeed iterate (3) down to $d$. The first bound on $P_m$ gives limsup of its scaled value at most $2\gamma/a$ and a uniform bound $Cb$ at all sizes. The weighted sum of these upper bounds for $D_m$ has limsup at most $(2\gamma/a)/(1-\lambda2^{-a})=7\gamma$ by geometric domination. The first inequality of (3) forces equality, including for the first $P_m$ term. This gives (6) by $D_m=P_m+2Q_m$.

For fixed corner arrays in the positive integral $\|K_\omega\|_2^2$ changing the four arrays costs at most $C\beta B$ in log by bounded incidence after matching. Thus $\bar P_m$ from [OP169i (2)](opposite169i.md) has the same scaled limit. Set $g_h=j^a\gamma_{\bar h}$, $j=1,2$ in the axial and diagonal frames respectively. On the next turned sequence AT168i (1) gives $Q_{\bar h}(jm)\le4 Q_m/3+Cb$. Turning back gives
$$
                  \tfrac34 2^a\gamma\le g_h\le\tfrac43\gamma .         \tag{7}
$$

The periodic square of period $2m$ in frame $h$ can be tiled by **two** squares of side $jm$ in the other frame. Indeed the period vectors have coordinates $(jm,-jm),(jm,jm)$ up to signs and exchange in that frame. The two parity classes of tiles each occur once. All edges go between classes and the two occurrences of each vertex class on either tile use identical pins. Conditional on those two arrays, apply Cauchy to the two four-list amplitudes with the required side permutation and reversals. Each list is integrated once and each pin gets four quarters. This gives
$$
           2H_m\le\Delta_m\le P_{\bar h}(jm,jm)                       \tag{8}
$$
where the lower uses the Perron contribution to $Z_m$. In particular at each fixed coupling, on the sequences of (6),
$$
 \boxed{\begin{aligned}
 2\gamma\ &\le\liminf m^{-a}\Delta_m\le\limsup m^{-a}\Delta_m
                                      \le 2g_h/a,\\
 \frac{4\gamma-2g_h}{a}\ &\le\liminf m^{-a}J_m
             \le\limsup m^{-a}J_m\le (4/a-2)\gamma .
 \end{aligned}}                                                       \tag{9}
$$
The lower in the second line is at least $4\gamma/(3a)$. Thus a nonzero limiting heat coefficient forces **both** the loss and what survives it to grow on the same scale. The signed difference $\Delta_m-\Delta_{2m}/4$ then grows on this scale as well by [SD167i (3)](difference167i.md), and equals $4V_m$ in the diagonal frame. When $\gamma=0$, the independent estimate OP still forces a positive floor for $J_m$ but gives no such floor for the signed difference. Neither alternative establishes a matched gap.
