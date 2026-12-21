# OH125i. The order-three-halves integral and the thermal overlap

21 December 2026 UTC. Working proof on the single class of ordinary torus limits of [RP125i §1](project125i.md) at any fixed $0<\beta<\infty$. Use its (1)–(3), [TS73 (5)–(6)](seam73.md) and the plane Markov property there. The additional estimate for the normalized square uses [RA81 (1)](ratio81.md). Independent verification pending.

## 1. Absolute values at the requested tilt

Use the notation of [FR122i (1)](returns122i.md). Condition only on the starting exterior $b$ with law $\mu$. At times $0,j$, $j\ge2$, write $q_b(x,y)$ for the true conditional pair density, $p_b=f_b^2,\tau_b$ for its marginals and $i_b=\log(q_b/(p_b\tau_b))$. Put $V=L^3$, $A=P_L^j$, $D(y)=\int A(x,y)^2dx$, $G=G_{2j,L}=\log\int D$ and $\nu=e^{-G}D$. Define
$$
 \begin{aligned}
 R_b&=\log\int f_b\sqrt D=G/2+\log\int\sqrt{p_b\nu},\\
 F_b&=\log E_{q_b}\exp(i_b/2),\\
 M_b&=\int\left(\int q_b(x,y)^2/p_b(x)\,dx\right)^{1/2}dy .
 \end{aligned}
$$
Use superscript $+$ on $F,M$ for the experiment retaining the **entire** final spatial row. For that row take its conditional marginal as reference in the outer variable. More generally $M$ is unchanged by changing the dominating terminal measure, using the corresponding joint density throughout.

For absolute $C$,
$$
 \boxed{\begin{aligned}
 1\le e^{F_b}\le e^{F_b^+}&\le M_b^+, \qquad 1\le e^{F_b}\le M_b\le M_b^+,\\
 E_\mu[(M_b^+)^2],\quad E_\mu e^{2R_b}
          &\le \exp\{G-s_*V+C\beta j L^2\},\\
 E_\mu e^{-2R_b} &\le \exp\{C\beta j L^2\}.
 \end{aligned}}                                                   \tag{1}
$$
There is no uniform net error or extra, shorter heat in this comparison. Thus for every $j=j(L)\to\infty$ with $j=o(L)$, almost surely on one infinite field and in mean,
$$
 \boxed{\displaystyle
 \frac{F_b}{V},\ \frac{F_b^+}{V},\ \frac{\log M_b^+}{V},\
 \frac{R_b}{V}\longrightarrow0,\qquad
 -\frac{2}{V}\log\int\sqrt{p_b\nu}\longrightarrow s_* .}            \tag{2}
$$
The same limits hold for iterated upper and lower spatial limits followed by $j\to\infty$. This determines the two terms left in [round 122i §2](sources122i.md) relative to the still unknown $s_*$. The overlap consumes the entire half log heat at volume order, even if $s_*>0$.

## 2. Keep the terminal normalization until Cauchy–Schwarz

For any pair law with conditional likelihood $k=q/(p\tau)$ set $m(y)=\int k(x,y)^2p(x)\,dx$. At each terminal reading $\int k p=1$, so Cauchy–Schwarz gives
$$
      \int k^{3/2}p\,dx\le\sqrt{m(y)} .
$$
The average of the right side under $\tau$ is exactly $M$. The lower bound on $F$ follows by Jensen under the product. Dropping terminal data averages $k$ at fixed $x$ under the terminal marginal. Convexity of the power and the triangle inequality in $L^2(p)$ give both comparisons. Using $\int m\,d\tau$ instead of $\int\sqrt m\,d\tau$ would restore the full square.

Write $B=C_0\beta L^2$. In [TS73 (6)](seam73.md) absorb the exterior norm bound into the cost, using a nonnegativity-preserving exterior contraction $K$ on $L^2(\mu)$. Iterating on nonnegative tests and restoring the two amplitudes bounds the joint law at fixed $b$ between $e^{\pm jB}$ times
$$
          f_b(x) A(x,y) f_c(y)\,dx\,dy\,K^j(b,dc),                \tag{3}
$$
where $c$ is the final exterior. This is a comparison of measures for almost every $b$, by testing also against indicators on the initial exterior. No absolute continuity of the two exteriors against independent copies is needed. Use the positive finite terminal reference $dy\,K^j(b,dc)$ in $M_b^+$. Its mass is finite almost surely by contraction applied to one. The true marginal is equivalent to it by positivity and (3). Dividing the squared joint density by $p_b(x)$ cancels the initial amplitude exactly. With $h(c)=\int f_c(y)\sqrt{D(y)}\,dy$,
$$
       e^{-jB}(K^j h)(b)\le M_b^+\le e^{jB}(K^j h)(b).             \tag{4}
$$
Now $\|K^jh\|_2\le\|h\|_2$ and
$$
   \|h\|_2^2=E_\mu e^{2R_b}
     =\langle\sqrt D,\rho_D\sqrt D\rangle
     \le e^G \|\rho_D\|\le e^{G-s_*V+C\beta L^2}
$$
by RP125i. For the reciprocal integrate the upper side of (3) to one and use $\int A(x,y)f_c(y)\,dy\le\sqrt{D(x)}$ for every unit column. This gives $1\le e^{jB}e^{R_b}(K^j1)(b)$. Square and integrate. This proves (1).

By RP125i (1), $G/V=a(2j)+O(\beta j/L)$. Jensen bounds the means of the nonnegative logs. For $R_b$ use $e^{2|R_b|}\le e^{2R_b}+e^{-2R_b}$. Markov's inequality gives the same upper bounds for the logs with additive $\epsilon V$ except on sets of probability at most $C e^{-2\epsilon V}$. Sum even over all $2\le j\le L$, and take countably many $\epsilon\downarrow0$. This proves (2), including simultaneous choice of lag in that range subject to the indicated limits. By convexity and nonnegativity, the log moment under the true joint law divided by $V$ tends to zero uniformly at all exponents $0\le t\le1/2$ in $E_{q_b}e^{t i_b}$. For the one-row moment use convexity for the upper bound and $R_t\ge-2tjB-2t\log(K^j1)(b)$ for the lower, by the pointwise inequality $f_b(x)\le e^{jB}\sqrt{D(x)}(K^j1)(b)$ from the same marginal calculation.

## 3. Where the square has to live

Take $Z_b=E_{q_b}e^{i_b}$, $S_b=e^{i_b}q_b/Z_b$, and $B_b=\log(D/p_b)$. The two exact negative moments are
$$
       E_{S_b}e^{-i_b/2}=e^{F_b}/Z_b,\qquad
       E_\nu e^{-B_b/2}=e^{R_b-G}.
$$
By [RA81 (1)](ratio81.md) $E_\mu Z_b^{-1}\le e^{CjB-G}$. Thus on the sequences of (2), almost surely, for any $\epsilon>0$,
$$
 \limsup_L V^{-1}\log S_b\{i_b\le(2s_*-\epsilon)V\}
             \le-\epsilon/2 .                                    \tag{5}
$$
Indeed $V^{-1}\log Z_b\ge s_*-o(1)$ by Markov and summability. This also works with the whole terminal row since the second moment can only increase. The same bound holds for $\nu\{B_b\le(2s_*-\epsilon)V\}$, also after averaging over $b$ by (1). For the averaged square bound use $\min(1,u)\le u^{2/3}$ with $u=e^{(s_*-\epsilon/2)V}e^{F_b}/Z_b$, then Hölder with powers $3$ and $3/2$. This gives exponent $-\epsilon/3$ after averaging. In contrast, $q_b\{i_b\ge\epsilon V\}\le e^{F_b-\epsilon V/2}$.

In particular (5) doubles the previously forced threshold $s_*V$ from [SQ81 (2)](square81.md) if $s_*>0$. For $0<\epsilon<s_*$ the set $\{B_b>(2s_*-\epsilon)V\}$ has $\nu$-probability tending to one and $p_b$-probability at most $e^{G-(2s_*-\epsilon)V}$ in that case. Convexity gives no zero residual from a zero log moment through one half. The endpoint at one still has rate $s_*$ by [WS122i (1)](spectrum122i.md) and RA81. The pressure upper of [FR62 (7)](force62.md), its physical rate and a matched continuum construction remain open.
