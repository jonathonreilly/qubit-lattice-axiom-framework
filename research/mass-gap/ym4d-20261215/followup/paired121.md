# UP121. Loss under alternating Wilson slabs without row prefixes

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, slab121. Working argument, no independent verification. Use [round 120 §1](sources120-slow.md)'s supplied isotropic pure Wilson SU(2) transfer and its ordinary or neutral circle throughout, including both magnetic halves, time transports, center variables when present and the same Perron division. Set $h=L/(2d)$ even. We need only $h\ge4$.

## 1. The actual information loss

Take the rows at multiples of $d$. Start $R_0$ with the odd rows of a true path and keep $Y=X_0$ as a private record. Draw $R_1$ as the even rows given $R_0$ alone, $R_2$ as odd given $R_1$ alone, and continue. Each new row between $u,v$ has independent conditional density $K_d(u,x)K_d(x,v)/K_{2d}(u,v)$. Neither $Y$ nor any prefix enters these transitions. For $D_i=I(Y;R_i)$ and $0\le i<n=h-1$,
$$
 D_i-D_{i+1}=I(Y;R_i\mid R_{i+1}),\qquad
 G_L\le D_n\le D_0\le 2G_{2d}+2G_{L-d}-3G_L.                 \tag{1}
$$

The loss identity follows by the chain rule. In $R_n$ the antipode has its original joint law with $Y$. Apply the alternating conditional expectations backwards to an antipode test. At stage $j=1,\ldots,n$ its current support has radius at most $(j-1)d$ about the antipode. Only redraw the sites in that support, using the independent conditionals. This smaller conditional expectation fixes every function of $Y$ on the left in the actual path inner product and grows the radius by at most $d$. [HB120 §1](tensor120.md) bounds the original antipodal information below by $G_L$.

Write $H=(U,V)=(X_{-d},X_d)$. Then $D_0=I(Y;H)$. With $r(x)=K_{L-d}(x,x)/Z_{L-d}$ compare the three-row density $p$ to
$$
 q=r(y)\sqrt{r(u)}K_{L-2d}(u,v)\sqrt{r(v)}.
$$
This product across $Y,H$ has mass at most one by contraction. Hence
$$
 D_0\le E\log(p/q)=2E\log\frac{K_d(Y,U)}{\sqrt{r(Y)r(U)}}-G_L.
$$
The pair density is $K_d K_{L-d}/Z_L$ and kernel Cauchy gives $K_{L-d}(y,u)\le Z_{L-d}\sqrt{r(y)r(u)}$. Apply Jensen and $\int K_d^2=Z_{2d}$ to obtain (1). Convexity gives $G_{L-d}-G_L\le G_d-G_{2d}$, improving the initial bound of round 120 also for its pinned test by multiplying (1)'s upper by two. This uses $2d$ after averaging only.

For the first loss let $W=(X_{-2d},X_{2d})$ and let $Y'$ be the new center. Then
$$
 D_0-D_1=I(Y;H\mid W)-I(Y;Y'\mid W).
$$
Indeed $Y,Y'$ are iid given $H$, independent of $W$ there. The joint law of $Y,R_1$ can be drawn by taking the original even rows as $R_1$ and making $Y$ the fresh redraw. Given $W$ the exterior is independent of the interior so only $W,Y'$ in $R_1$ matter.

On the mesh of round 120 take $d=m$, $S=s/m$, $s=m^{12}$, $L/m\sim C\log S$. For polynomially bounded coupling $D_0$ is polynomial by [RC113](robust113.md). If $D_n>S^\delta$, a fixed fractional loss on a fixed positive fraction of steps would force $D_n\le D_0e^{-c n}$. For constants uniform in the chosen large multiplier this gives a contradiction at sufficiently large fixed $C$. The required loss on this particular information profile remains open. No uniform assertion over inputs to the channel is needed.

## 2. A coding obstruction outside Wilson theory

Take $M=\lfloor S^3\rfloor$ independent symmetric transfer signs with eigenvalue $0<r<1$ per $d$. Then $G_L=M\log(1+r^{2h})\to0$ for sufficiently large $C$. One missing sign has conditional mean $a$ times the sum of its neighbors with $a=r/(1+r^2)$. Each forecast $E[Y_1\mid R_i]$ is the sum of two translates of the preceding forecast times $a$, starting from the sign at step $-1$. This follows by linearity and stationarity. Binary information is the expected value at this forecast of $f(x)=\sum_{k\ge1}x^{2k}/(2k(2k-1))$, by expanding the fair binary divergence. Convexity and $f(2ax)\le(2a)^2 f(x)$ give $D_{i+1}\le(2a)^2D_i$ by additivity.

Yet [round 120 (2)](sources120-slow.md) can fail badly on this same law. Reveal relative signs in disjoint odd blocks of size $b\sim A\log M$, then the first sign in each. [CM121 §1](moment121.md) gives a lower bound $\lfloor M/b\rfloor(1-8e^{-br^2/2}/\alpha)$ on its left side for every fixed $\alpha>0$ by the same proof with $b$ replacing the block size there. This exceeds every power $S^\delta$ with $\delta<3$. The massless gas of [GA30](activation30.md#limits-and-discrimination) has $G_L\gtrsim(S/\log S)^3$, excluding the proposed loss for $\delta<3$ at large $C$. A single rate $S^{-2}$ sign still passes an early positive-power budget. The late test and interacting match remain necessary. [Finite controls](paired121.py).

For comparison [Yury Polyanskiy and Yihong Wu, Theorem 4](https://arxiv.org/pdf/1508.06025#page=7) take a supremum over auxiliary inputs for fixed nondegenerate channel law and positive finite input information. Here we use only the one auxiliary $Y$. No coefficient estimate is imported. Repository code and open PR searches for paired slab and alternating projections yielded no relevant matches. The tests use exact rational laws and binary64 entropy diagnostics. With $h=4$ the antipode equality fails at step five in all six controls.
