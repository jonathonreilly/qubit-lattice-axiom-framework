# RL166i. A normalized heat limit and the required shape at long arcs

22 December 2026 UTC. OpenAI Codex. Working proof using [CP166i](critical166i.md), [HP162i](powers162i.md) and [UP132i](uniform132i.md). Independent checks open. Keep the isotropic Wilson SU(2) conventions, $b=\log(1+\beta)$ and **fixed positive coupling** throughout. No short-period asymptotic is needed.

## 1. Statements

Let $p=p_*$, $k=k_*$ and $c=(1+p)/(1-p)$ from CP. Use its minimizing fractions $x_i,y_i,l_i=1-x_i-y_i$ and integer widths $X_i,Y_i,L_i$. For the full normalized log heat per spatial site **after the spatial limit**,
$$
                  \boxed{\ \lim_{n\to\infty} n^p a_\beta(n)
                                 =\gamma_\beta\in[0,C b].\ }           \tag{1}
$$
Here $n$ runs through integers. This $\gamma_\beta$ denotes a power coefficient only. It is unrelated to any proposed exponential rate. The proof permits $\gamma_\beta=0$. Even a proof of zero would still allow slower decay than the physical exponential.

The proof works for $A(n)$ at each fixed spectator pair as well, with its own coefficient. Write $A$ for either function and $\gamma$ for the corresponding coefficient. In the spatial-first case use any simultaneous pointwise cluster of the rectangle costs and arc entropies as both spectator lengths tend to infinity. Such clusters suffice because $A$ has its stated limit by HP §5. At fixed integer sizes all other numbers are bounded uniformly in the spectators by HP (6), [CF132i](floor132i.md) and [EA166i](arcupper166i.md). There are countably many, so subsequences can be taken simultaneously. No interchange of the long-period and spectator limits is claimed.

For any $a\ge d>0$ the costs of the actual squared rectangles satisfy
$$
 \lim_{n\to\infty}n^{p-1}P(\lfloor an\rfloor,\lfloor dn\rfloor)
                         =\gamma(a+cd)(2d)^{-p}.                      \tag{2}
$$
For the true pure Perron arc entropies, in nats divided by spectator area,
$$
 \begin{aligned}
 \lim_{n\to\infty} n^{p-1}s_{\lfloor zn\rfloor}(n)&=\gamma k z
                                              &&(0\le z\le x_1),\\
 \lim_{n\to\infty} n^{p-1}s_{X_2}(n)&=\gamma c x_2(2x_2)^{-p}.
 \end{aligned}                                                        \tag{3}
$$
In addition the following sum of adjacent mutual informations is bounded uniformly in the spectators and coupling, with $J=\lfloor X_1/2\rfloor$ depending on $n$,
$$
       \sum_{n\ge 4} n^{p-2}\big(2s_J(n)-s_{2J}(n)\big)\le C b.       \tag{4}
$$
Take $s_0=0$. These conclusions use both positivity of the actual transfers and the two different optimizing cuts. They control the possible saturation of the upper estimate. They leave the value of the spatial-first coefficient open.

## 2. An averaging inequality with finite total error

Use $F(z)=A(\max(4,\lfloor z\rfloor))$ for $z>0$. Put $a_i=2x_i$, $d_i=4y_i$, $\lambda=(x_1-y_1)/y_2$, $D=4(l_1+\lambda l_2)$. Define a finite positive measure $\nu$ by
$$
 \begin{aligned}
 D\int F(vz)\,d\nu(v)={}&2l_1F(a_1z)+(l_1-d_1/2)F(d_1z)+\int_0^{d_1}F(vz)\,dv\\
 &+\lambda\left[(2l_2-a_2/2)F(a_2z)+\int_0^{a_2}F(vz)\,dv
              +(l_2-d_2/2)F(d_2z)+\int_0^{d_2}F(vz)\,dv\right].
 \end{aligned}                                                        \tag{5}
$$
The formula specifies the atoms and Lebesgue pieces. By CP (4) at the two minima and cancellation of $k$,
$\int v^{-p}\,d\nu(v)=1$. Indeed each rectangle contributes
$(l-h/2)h^{-p}+h^{1-p}/(1-p)=(l+ch/2)h^{-p}$ at endpoint $h$.

For $n=\lfloor z\rfloor$ sufficiently large put
$$
 \lambda_n=(X_1-Y_1)/Y_2,\qquad
 \Delta_n=s_{Y_1}+\lambda_n s_{Y_2}-s_{X_1}\ \ge0 .
$$
Keep this term on the left of CP (5). Substitute HP (6) for every rectangle. The result is
$$
       F(z)+\frac{\Delta_n}{4(L_1+\lambda_n L_2)}
                    \le\int F(vz)\,d\nu(v)+C b/z .                   \tag{6}
$$
Here are details on approximation. $A$ is decreasing and convex by HP §3's axial exchange, since the log trace of positive powers is convex in the exponent by Cauchy on the spectrum. These properties pass to pointwise limits. The initial bound $A(4)\le Cb$ thus gives $0\le A(m)-A(m+1)\le C b/m$ for large $m$ by taking a chord back to $\lfloor m/2\rfloor$. Changing a positive fixed fraction of $z$ by bounded rounding therefore costs $O(b/z)$ in each atom. Each coefficient changes by $O(1/z)$. For $2\sum_{j=4}^W A(2j)$ compare with $\int_0^{2W} F(u)\,du$ by monotonicity, at cost $O(b)$ before division. Moving the integral endpoint by bounded distance also costs $O(b)$. This proves (6) uniformly.

Let $G(t)=e^{pt}F(e^t)$ on the real line and let $\mu$ be the image of $v^{-p}\nu(dv)$ under $v\mapsto-\log v$. This is a probability supported at positive lags, with finite strictly positive mean $m$. It has an absolutely continuous component of positive weight which is a translated exponential of rate $1-p$, from any one of the integrals in (5). By CP (2), $0\le G\le Cb$. Write
$$
 E=G-\mu*G,\qquad (\mu*G)(t)=\int G(t-s)\,d\mu(s).
$$
The positive part of $E$ has integral at most $Cb$ by (6) at positive infinity and $G(t)\le Cb e^{pt}$ at negative infinity. For every $T$,
$$
             \int_{-\infty}^T E(t)\,dt
              =\int d\mu(s)\int_{T-s}^T G(t)\,dt\ \in[0,C b m].       \tag{7}
$$
Consequently $\|E\|_1\le C b$. The nonnegative term retained in (6), after multiplication by $e^{pt}$, is integrable as well. Integrate over each $[\log n,\log(n+1))$ to get
$$
                         \sum_{n\ {\rm large}} n^{p-2}\Delta_n\le Cb.  \tag{8}
$$

For $0\le j\le X_1$ write $H_j=s_j-j s_{X_1}/X_1$. It is concave, nonnegative and zero at both ends. Then $\Delta_n=H_{Y_1}+\lambda_n H_{Y_2}$. By the two chords from a maximum to the ends, $H_{Y_1}\ge c_0\max_j H_j$ since $Y_1/X_1$ stays away from both endpoints. Hence $2s_J-s_{2J}\le2\max_j H_j$, proving (4) by (8). The finitely many initial terms cost $O(b)$ by the single-link bound of [TC136 §2](tensor136.md). The same estimate holds for mutual information of **any** two adjacent subarcs with combined length at most $X_1$.

## 3. Convergence, including the case of zero coefficient

For every fixed real $h$ the distance in total variation of $\mu^{*j}$ from its translate by $h$ tends to zero. To see this, sample each lag by a mixture with the single exponential component isolated above. The count $N$ drawn from that component goes to infinity in probability. Given the choices and all other summands the remaining sum is a shift of a gamma variable with integer shape $N$ and rate $1-p$. Its unimodal density has maximum $O(N^{-1/2})$ by the factorial formula at its mode and Stirling. Its $L^1$ change under translation is at most twice this maximum times $|h|$, by integrating the absolute derivative for $N\ge2$. For smaller counts use the trivial distance bound. Averaging proves the assertion.

Fix $\delta>0$ and use $G_\delta(t)=\delta^{-1}\int_t^{t+\delta}G$. For each fixed $j$, iterating $G=\mu*G+E$ gives
$$
                 G_\delta(t)-(\mu^{*j}*G_\delta)(t)\longrightarrow0
                           \qquad(t\to+\infty).
$$
Indeed the local mean of the integrable $E$ is bounded and tends to zero, also after convolution by any fixed probability. Take the limsup of the difference of $G_\delta$ at $t$ and $t+h$ and then send $j$ to infinity. The translation estimate makes this limsup in absolute value zero. Now average (7) over $T\in[t,t+\delta]$. The right side differs from $mG_\delta(t)$ by $o(1)$ by dominated convergence, using the finite mean for domination. The left side tends to $\int E$. Thus $G_\delta(t)\to\gamma=(\int E)/m$ for every $\delta$.

Since $F$ is decreasing, $e^{-p\delta}G_\delta(t)\le G(t)\le e^{p\delta}G_\delta(t-\delta)$. Let $\delta$ decrease to zero to obtain $G(t)\to\gamma$. This proves (1) and its fixed spectator counterpart. In particular $E(t)\to0$ by bounded convergence.

## 4. Consequences of equality to leading order

With (1) in (6), $\Delta_n=o(n^{1-p})$. Moreover each of the three rectangles in CP (5) must reach its HP (6) upper within $o(n^{1-p})$. Indeed each upper minus the actual term is nonnegative after its $Cb$ allowance, and enters the total slack with a coefficient bounded below. The total slack divided by $n^{1-p}$ tends to zero by (5)–(6) and $E(\log n)\to0$. For any fixed $l\ge w>0$ the normalized HP (6) upper at $L/n\to l,W/n\to w$ tends to $\gamma(l+cw)(2w)^{-p}$ by (1), summing the power by integration. This proves (2) first at $(l_2,x_2)$.

Now $X_2=\lfloor n x_2\rfloor$ visits every sufficiently large integer $W$. The rectangle movement bound of [UP §1](uniform132i.md) propagates attainment backwards from $L_2$ to $W$ because the limiting upper is affine with slope $\gamma(2x_2)^{-p}$ in the scaled length. It also propagates to every larger fixed aspect. Indeed $P(L,W)$ is convex in $L$ at fixed $W$. The pinned form in UP §1 and Cauchy allow restricting the supremum to identical end pins, since all such diagonal choices are available. Each diagonal log is convex by the positive spectral measure of $T_{2W}$, and subtracting the bulk is affine. Take the supremum. Thus beyond $L_2$ the chord slope from $W$ to $L_2$ is a lower bound, while $A(2W)$ is an upper bound. After multiplication by $n^p$ they have the same limit. Rescaling using $W/n\to x_2$ gives (2) for arbitrary stated ratios.

To check (3), interpolate the $n^{p-1}s_j$ linearly at $j/n$. They are concave, nonnegative and uniformly bounded. For example split at the two nearly equal halves, use the same two typical arc projections and normalized pin evaluations as in [AC §4](arcs162i.md) and pair the unequal rectangles. With $j=\lfloor n/2\rfloor$ this gives
$$
 n A(n)+s_j\le [P(n,j)+P(n,n-j)]/2+Cb.
$$
Both end matrices still have largest singular value at most the exponential of minus half the same entropy per copy, since the two complementary entropies agree. Hilbert–Schmidt Cauchy uses one rectangle of each width. HP (6) and (2) of CP bound the right side by $Cb n^{1-p}$, and concavity and symmetry give the maximum there. Thus on every interior compact subinterval one may take a uniformly convergent subsequence by the chord slope bounds. Write its limit $S$. The estimate on $\max H_j$ in §2 implies $S(z)=Kz$ for $0<z\le x_1$ with some $K$.

In each individual HP cut used for CP (5), the normalized slack tends to zero since the weighted sum does and each is nonnegative with its allowance. In the first cut compare the limiting equality with $M_1=4$. All terms coincide after multiplication by $\gamma$ except that $k\gamma(x_1-y_1)$ is replaced by $K(x_1-y_1)$. Hence $K=k\gamma$. In the second cut the weight $1/2$ is the average of the two endpoint bounds, so their limiting slacks both vanish. Equating the two right sides gives $S(x_2)=\gamma c x_2(2x_2)^{-p}$ by (2). These values are independent of subsequence. This proves (3), with zero at zero by definition.

At fixed spectator sizes all steps above are in the time-first cylinder. In the spatial-first assertions the inequalities at **each integer width** are passed to the simultaneous clusters before any asymptotic argument. In particular (4) uses only finite partial sums before passage. None of (1)–(4) gives a convergence rate uniform under joint variation of all sizes. A zero power coefficient, persistent local seam information and a gapless continuum are still logically compatible with these estimates.
